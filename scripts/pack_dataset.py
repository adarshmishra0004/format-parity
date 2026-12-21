"""Stage the study's data set for release: run records, scored items, claims, with a card and checksums.

    python3 -I scripts/pack_dataset.py [--out release/dataset] [--name samebits] [--repo-url URL]

What goes in (CONTRACTS §8): runs/ (every run folder, trace.jsonl.zst, results.jsonl, run.json, logs, the
batch log and the API spend ledger) and data/ (items.parquet, claims.json, claims_api_ledger.jsonl, mechanism/,
statecarry/). Lock files are left out. Files are APFS clones (cp -c), so staging costs no disk space.

Nothing is uploaded. Copy the staged folder into a clone of the repository and run
`formatparity verify --release` (or `samebits verify --release`): it must print VERIFIED.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_SUFFIXES = (".lock",)

CARD = """---
license: cc-by-4.0
pretty_name: "{name}: run records of a pre-registered MLX vs GGUF agent study"
language:
- en
tags:
- quantization
- mlx
- gguf
- llama.cpp
- agents
- tool-use
- apple-silicon
- pre-registered
size_categories:
- 10K<n<100K
---

# {name}: run records

The raw records behind **{name}**, a pre-registered study of whether MLX and GGUF quantizations of the same
Qwen3.5 checkpoint (2B, 4B, 9B) behave differently as tool-using agents on Apple Silicon (BFCL v4, τ²-bench and
StateCarry; one Mac, pinned runtimes). Code, pre-registration and report: {repo_url}

## What is here

| Path | What |
|---|---|
| `runs/<run_id>/` | one folder per run: `run.json` (config, pins, manifest hashes), `trace.jsonl.zst` (every model call, hash-chained: prompt token ids, output token ids, parsed tool calls, timings), `results.jsonl` (one line per episode), `proxy.log`, the benchmark adapter's logs |
| `runs/_batch.log`, `runs/_replay/` | the main batch log; the replay audit's sample |
| `runs/api_ledger.jsonl` | every paid simulator call (model, tokens, cost); no prompts, no keys |
| `data/items.parquet` | scored items ({n_rows} rows), rebuilt from `runs/` by the frozen scorer |
| `data/claims.json` | every number in the report, by claim id |
| `data/mechanism/`, `data/statecarry/` | the mechanism study's measurements; the StateCarry item sets |
| `SHA256SUMS` | a checksum for every file |

## Check it

Clone the code repository at its main branch, copy `runs/` and `data/` from here into the clone, set up the
environment as its README says, then run:

```bash
formatparity verify --release      # the same command as `samebits verify --release`
```

It checks every hash chain against `LEDGER.md`, rescores every item from the traces, rebuilds `claims.json`, and
fails on any difference. It needs no GPU and takes about ten minutes.

## Notes

- Paths in some logs show the author's home folder (a path under `/Users/`). They are left as recorded, because
  the records are hash-chained.
- τ²-bench conversations use the benchmark's synthetic customers; no real person's data is in them. The simulated
  customer is a pinned Gemini model (`gemini-3.5-flash-lite`).
- No API key, token or e-mail address is in any file (scanned before release).

## Licence

CC BY 4.0, credit Adarsh Mishra. Benchmark items keep their own licences: BFCL (Apache 2.0) and τ²-bench (MIT).
The code is MIT.

## Cite

Mishra, A. (2026). *It's Not the Format, It's the Bits: MLX vs GGUF quantization for local tool-using agents on
Apple Silicon.* Pre-registered study. {repo_url}
"""


def clone(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if subprocess.run(["cp", "-c", str(src), str(dst)], capture_output=True).returncode:
        shutil.copy2(src, dst)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=ROOT / "release" / "dataset")
    ap.add_argument("--name", default="Format Parity")
    ap.add_argument("--repo-url", default="https://github.com/adarshmishra0004/format-parity")
    a = ap.parse_args()

    out = a.out.resolve()
    if out.exists():
        shutil.rmtree(out)
    files = 0
    for top in ("runs", "data"):
        for dp, _, fn in os.walk(ROOT / top):
            for f in fn:
                if f.endswith(SKIP_SUFFIXES) or f == ".DS_Store":
                    continue
                src = Path(dp) / f
                clone(src, out / src.relative_to(ROOT))
                files += 1

    n_rows = "13,396"
    try:
        import json
        n_rows = f"{json.loads((ROOT / 'data/claims.json').read_text())['items']['n_rows']:,}"
    except Exception:
        pass
    (out / "README.md").write_text(CARD.format(name=a.name, repo_url=a.repo_url, n_rows=n_rows), encoding="utf-8")

    lines = []
    for p in sorted(out.rglob("*")):
        if p.is_file() and p.name != "SHA256SUMS":
            h = hashlib.sha256()
            with open(p, "rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 20), b""):
                    h.update(chunk)
            lines.append(f"{h.hexdigest()}  {p.relative_to(out).as_posix()}")
    (out / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")
    size = sum(p.stat().st_size for p in out.rglob("*") if p.is_file())
    print(f"staged {files} data files + README.md + SHA256SUMS in {out} ({size / 1e9:.2f} GB)")


if __name__ == "__main__":
    main()
