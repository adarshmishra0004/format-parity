"""Cut one real patch of weights out of the study's own Qwen3.5-4B files, for the front page's weight field.

For every weight in the patch it stores the original BF16 value and, for each of the matched pair (GGUF Q4_K_M and
MLX 4bit-gs32), the 4-bit code and the group's scale and offset, so the page can rebuild both rounded values and
draw each group's 16 allowed values. Both formats group 32 neighbouring weights along a row, so the groups line up.

Reads a few rows of three files with plain file reads; loads no model and needs no GPU. No study result is read.

    .venv-convert/bin/python site/publication/tools/weight_patch.py            # writes data/weights-4b.{bin,json}

The patch is picked, among a few layers and row windows, as the one where the two files' copies differ visibly most
often (a symmetric test: it does not favour either format). The page says that the patch was picked.
"""
from __future__ import annotations

import hashlib
import json
import struct
import sys
from pathlib import Path

import numpy as np
from gguf import GGUFReader, GGMLQuantizationType

ROOT = Path.home() / "llm-models" / "samebits"
HF = ROOT / "hf" / "Qwen3.5-4B"
GGUF = ROOT / "gguf" / "qwen35-4b-Q4_K_M.gguf"
MLX = ROOT / "mlx" / "qwen35-4b-4bit-gs32" / "model.safetensors"
OUT = Path(__file__).resolve().parents[1] / "data"

LAYERS = [6, 12, 18, 24]
ROWS, COLS = 72, 160           # the patch; COLS is a multiple of 32
GS = 32


def st_header(path: Path):
    with open(path, "rb") as f:
        n = struct.unpack("<Q", f.read(8))[0]
        return json.loads(f.read(n)), 8 + n


def st_rows(path: Path, name: str, r0: int, r1: int) -> np.ndarray:
    """Rows r0:r1 of one tensor in a safetensors file, as raw uint16 (BF16) or uint32."""
    head, base = st_header(path)
    t = head[name]
    dt = {"BF16": np.uint16, "U32": np.uint32}[t["dtype"]]
    rows, cols = t["shape"]
    item = np.dtype(dt).itemsize
    start = base + t["data_offsets"][0] + r0 * cols * item
    with open(path, "rb") as f:
        f.seek(start)
        return np.frombuffer(f.read((r1 - r0) * cols * item), dtype=dt).reshape(r1 - r0, cols)


def bf16(u: np.ndarray) -> np.ndarray:
    return (u.astype(np.uint32) << 16).view(np.float32)


def hf_file(name: str) -> Path:
    index = json.loads((HF / "model.safetensors.index.json").read_text())
    return HF / index["weight_map"][name]


def q4k_rows(tensor, r0: int, r1: int):
    """Codes, per-32 scale and per-32 offset of rows r0:r1 of a Q4_K tensor: value = scale * code - offset."""
    blocks = np.asarray(tensor.data)[r0:r1]                      # (rows, bytes per row)
    n_rows = blocks.shape[0]
    b = blocks.reshape(-1, 144)
    d = b[:, 0:2].copy().view(np.float16).astype(np.float32)
    dmin = b[:, 2:4].copy().view(np.float16).astype(np.float32)
    s = b[:, 4:16].reshape(-1, 3, 4)
    dd, mm, md = s[:, 0], s[:, 1], s[:, 2]
    sc = np.concatenate([dd & 0x3F, (md & 0x0F) | ((dd >> 2) & 0x30)], axis=-1).astype(np.float32)
    mn = np.concatenate([mm & 0x3F, (md >> 4) | ((mm >> 2) & 0x30)], axis=-1).astype(np.float32)
    qs = b[:, 16:].reshape(-1, 4, 1, 32) >> np.array([0, 4], dtype=np.uint8).reshape(1, 1, 2, 1)
    codes = (qs & 0x0F).reshape(n_rows, -1)
    scale = (d * sc).reshape(n_rows, -1)
    offset = (dmin * mn).reshape(n_rows, -1)
    return codes, scale, offset


def mlx_rows(prefix: str, r0: int, r1: int):
    """Codes, per-32 scale and per-32 bias of rows r0:r1 of an MLX affine 4-bit tensor: value = scale * code + bias."""
    w = st_rows(MLX, prefix + ".weight", r0, r1)
    codes = ((w[:, :, None] >> (4 * np.arange(8, dtype=np.uint32))) & 0xF).reshape(w.shape[0], -1).astype(np.uint8)
    return codes, bf16(st_rows(MLX, prefix + ".scales", r0, r1)), bf16(st_rows(MLX, prefix + ".biases", r0, r1))



def main() -> int:
    reader = GGUFReader(GGUF)
    tensors = {t.name: t for t in reader.tensors}
    best = None
    for layer in LAYERS:
        gt = tensors[f"blk.{layer}.ffn_up.weight"]
        if gt.tensor_type != GGMLQuantizationType.Q4_K:
            print(f"layer {layer}: GGUF type {gt.tensor_type.name}, skipped")
            continue
        name = f"model.language_model.layers.{layer}.mlp.up_proj.weight"
        n_rows = 9216
        for r0 in range(0, n_rows - ROWS, 512):
            r1 = r0 + ROWS
            orig = bf16(st_rows(hf_file(name), name, r0, r1))
            gc, gsc, gof = q4k_rows(gt, r0, r1)
            mc, msc, mbi = mlx_rows(f"language_model.model.layers.{layer}.mlp.up_proj", r0, r1)
            g = np.repeat(gsc, GS, 1) * gc - np.repeat(gof, GS, 1)
            m = np.repeat(msc, GS, 1) * mc + np.repeat(mbi, GS, 1)
            if not (np.corrcoef(orig.ravel(), g.ravel())[0, 1] > 0.98 and np.corrcoef(orig.ravel(), m.ravel())[0, 1] > 0.98):
                print(f"layer {layer} rows {r0}: layouts do not line up, skipped")
                continue
            step = (np.repeat(gsc, GS, 1) + np.repeat(msc, GS, 1)) / 2
            for c0 in range(0, orig.shape[1] - COLS + 1, 256):
                sl = np.s_[:, c0:c0 + COLS]
                differ = np.abs(g[sl] - m[sl]) >= 0.5 * step[sl]
                score = differ.mean()
                if best is None or score > best[0]:
                    best = (score, layer, r0, c0, orig[sl], gc[sl], gsc[:, c0 // GS:(c0 + COLS) // GS],
                            gof[:, c0 // GS:(c0 + COLS) // GS], mc[sl], msc[:, c0 // GS:(c0 + COLS) // GS],
                            mbi[:, c0 // GS:(c0 + COLS) // GS], g[sl], m[sl])
    if best is None:
        print("no usable patch")
        return 1
    score, layer, r0, c0, orig, gc, gsc, gof, mc, msc, mbi, g, m = best
    OUT.mkdir(exist_ok=True)
    orig_u16 = (np.ascontiguousarray(orig).view(np.uint32) >> 16).astype(np.uint16)
    parts = [gsc.astype("<f4"), gof.astype("<f4"), msc.astype("<f4"), mbi.astype("<f4"),
             orig_u16.astype("<u2"), gc.astype(np.uint8), mc.astype(np.uint8)]
    blob = b"".join(np.ascontiguousarray(p).tobytes() for p in parts)
    (OUT / "weights-4b.bin").write_bytes(blob)
    meta = {
        "about": "One real patch of weights from the study's Qwen3.5-4B files, cut by tools/weight_patch.py. "
                 "GGUF value = gguf_scale * gguf_code - gguf_offset; MLX value = mlx_scale * mlx_code + mlx_bias; "
                 "one scale and offset per 32 weights along a row in both files.",
        "tensor": f"model.language_model.layers.{layer}.mlp.up_proj.weight",
        "layer": layer, "row0": r0, "col0": c0, "rows": ROWS, "cols": COLS, "group": GS,
        "files": {
            "original": f"Qwen/Qwen3.5-4B (BF16), revision {(HF / '.samebits_revision').read_text().strip()}",
            "gguf": f"{GGUF.name} (llama.cpp Q4_K_M), tensor blk.{layer}.ffn_up.weight, type Q4_K",
            "mlx": f"{MLX.parent.name} (MLX affine 4-bit, group size 32)",
        },
        "picked": "the layer, row window and column window (of those tried) where the two copies differ by at least "
                  "half a step most often",
        "layout": ["gguf_scale f32[rows*cols/32]", "gguf_offset f32[...]", "mlx_scale f32[...]", "mlx_bias f32[...]",
                   "original bf16 as u16[rows*cols]", "gguf_code u8[rows*cols]", "mlx_code u8[rows*cols]"],
        "bytes": len(blob),
        "sha256": hashlib.sha256(blob).hexdigest(),
    }
    (OUT / "weights-4b.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(f"layer {layer}, rows {r0}-{r0 + ROWS}, cols {c0}-{c0 + COLS}; {len(blob)} bytes")
    print(f"share differing by >= half a step: {score:.3f}")
    print(f"max |orig - gguf| {np.abs(orig - g).max():.5f}, max |orig - mlx| {np.abs(orig - m).max():.5f}")
    print(f"|orig| p50 {np.median(np.abs(orig)):.5f} p99 {np.percentile(np.abs(orig), 99):.5f} max {np.abs(orig).max():.5f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
