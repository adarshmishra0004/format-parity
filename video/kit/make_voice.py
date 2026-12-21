"""Draft narration with the local Kokoro voice (no API calls, nothing leaves the Mac).

Reads the narration lines from SCRIPT.md (the four-space-indented lines, one per scene), records each sentence on its own,
trims it, and joins the sentences of a line with a fixed pause, so every sentence start is known exactly.
Writes <out>/line-NN.wav (24 kHz mono) and <out>/voice.json (durations and sentence offsets).

    taskpolicy -b <venv python> -I make_voice.py <SCRIPT.md> <out-dir> --models <dir> [--voice af_heart] [--speed 0.9]
    (kit/make.py runs it with the series' settings)

Runs on two CPU threads at background priority, so it stays light while a study run is going.
Sentences already recorded with the same voice, speed and text are reused from <out>/cache.
"""
import argparse
import hashlib
import json
import re
import sys
import wave
from pathlib import Path

import numpy as np
import onnxruntime as rt
from kokoro_onnx import Kokoro

SR = 24000
PAUSE = 0.36          # seconds between sentences of one line


def read_lines(script):
    lines = [l[4:].rstrip("\n") for l in open(script, encoding="utf-8") if l.startswith("    ")]
    assert lines, f"no narration lines (four-space-indented) in {script}"
    return lines


def sentences(line):
    """Split after . ? ! followed by a space; keeps the colon inside its sentence."""
    return [s for s in re.split(r"(?<=[.?!])\s+", line.strip()) if s]


def trim(a, thresh=0.004, pad=0.03):
    idx = np.where(np.abs(a) > thresh)[0]
    if not len(idx):
        return a
    s = max(0, idx[0] - int(pad * SR))
    e = min(len(a), idx[-1] + int(pad * SR))
    return a[s:e]


def write_wav(path, a):
    a = np.clip(a, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((a * 32767).astype("<i2").tobytes())


def read_wav(path):
    with wave.open(str(path), "rb") as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32767


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("out")
    ap.add_argument("--voice", default="af_heart")
    ap.add_argument("--speed", type=float, default=0.9)
    ap.add_argument("--models", default=str(Path.home() / ".cache/samebits-video/models"),
                    help="folder with kokoro-v1.0.onnx and voices-v1.0.bin")
    ap.add_argument("--phonemes", action="store_true", help="print the phonemes of every sentence and stop")
    args = ap.parse_args()

    out = Path(args.out)
    cache = out / "cache"
    cache.mkdir(parents=True, exist_ok=True)

    opts = rt.SessionOptions()
    opts.intra_op_num_threads = 2
    opts.inter_op_num_threads = 1
    models = Path(args.models).expanduser()
    sess = rt.InferenceSession(str(models / "kokoro-v1.0.onnx"), opts, providers=["CPUExecutionProvider"])
    k = Kokoro.from_session(sess, str(models / "voices-v1.0.bin"))

    lines = read_lines(args.script)
    if args.phonemes:
        for line in lines:
            for s in sentences(line):
                print(f"{s}\n    {k.tokenizer.phonemize(s, 'en-us')}")
        return

    meta = {"voice": args.voice, "speed": args.speed, "sample_rate": SR, "pause": PAUSE, "lines": []}
    for i, line in enumerate(lines, 1):
        parts, offsets, t = [], [], 0.0
        for s in sentences(line):
            key = hashlib.sha256(f"{args.voice}|{args.speed}|{s}".encode()).hexdigest()[:16]
            cp = cache / f"{key}.wav"
            if cp.exists():
                a = read_wav(cp)
            else:
                a, sr = k.create(s, voice=args.voice, speed=args.speed, lang="en-us")
                assert sr == SR
                a = trim(np.asarray(a, dtype=np.float32))
                write_wav(cp, a)
            if parts:
                parts.append(np.zeros(int(PAUSE * SR), dtype=np.float32))
                t += PAUSE
            offsets.append({"text": s, "start": round(t, 3), "dur": round(len(a) / SR, 3)})
            parts.append(a)
            t += len(a) / SR
        audio = np.concatenate(parts)
        peak = float(np.max(np.abs(audio)))
        audio = audio * (0.89 / peak)              # same peak on every line; loudness is set in the mix
        write_wav(out / f"line-{i:02d}.wav", audio)
        meta["lines"].append({"n": i, "text": line, "file": f"line-{i:02d}.wav", "dur": round(len(audio) / SR, 3),
                              "sentences": offsets})
        print(f"line {i}: {len(audio) / SR:5.2f} s  {line[:60]}", flush=True)
    (out / "voice.json").write_text(json.dumps(meta, indent=1))
    print("total speech", round(sum(l["dur"] for l in meta["lines"]), 2), "s")


if __name__ == "__main__":
    sys.exit(main())
