# Downloads used to build Video 1

**Status (2026-12-11):** the user approved all five items in chat ("You can download it now") and they are
installed: HyperFrames 0.10.32 in `~/.cache/samebits-video/hf`, its render browser (chrome-headless-shell
158.0.8127.107, HyperFrames' pinned build) in `~/.cache/hyperframes/chrome`, the Kokoro model and voices in
`~/.cache/samebits-video/models`, and the Python packages in `~/.cache/samebits-video/venv` (Python 3.12).
Anything not on this list still needs its own OK (samebits/CLAUDE.md, rule 1).
Sizes were checked on 2026-12-11 from npm, GitHub, PyPI and Google's Chrome for Testing index.

| # | What it is for | File or package | Source | Size | Licence |
|---|---|---|---|---|---|
| 1 | Turns the HTML frames into an MP4 | `hyperframes` 0.10.32 (npm CLI, run with `npx`) | npmjs.com/package/hyperframes | 28.2 MB unpacked, 805 files, plus 18 npm dependencies (esbuild, puppeteer-core and others; total not measured) | Apache-2.0 |
| 2 | The browser HyperFrames renders frames in, pinned for identical output on every run | `chrome-headless-shell-mac-arm64.zip` | storage.googleapis.com/chrome-for-testing-public (Google) | 105.8 MB for the current stable build, 159.0.8154.59. HyperFrames pins its own build, so the size may differ slightly. | Chrome for Testing terms |
| 3 | Draft voice-over on this Mac, with no API calls | `kokoro-v1.0.onnx` (the voice model; the file HyperFrames' `tts` command looks for) | github.com/thewh1teagle/kokoro-onnx, release `model-files-v1.0` | 325.5 MB | Apache-2.0 (Kokoro-82M weights) |
| 4 | The 54 voices for item 3 | `voices-v1.0.bin` | Same release as item 3 | 28.2 MB | Apache-2.0 |
| 5 | Runs items 3 and 4 | Python packages `kokoro-onnx` 0.6.1, `onnxruntime` 1.32.0, `phonemizer`, `espeakng-loader`, `numpy` | pypi.org | `onnxruntime` wheel 22.5 MB; the others are small | MIT (kokoro-onnx), MIT (onnxruntime) |

**Total:** about 510 MB plus the npm dependencies. The disk has 412 GB free.

## Where they go

- HyperFrames and its browser: the npx cache and `~/.cache` (HyperFrames' own choice). Nothing in the repo.
- The voice model and Python packages: their own environment at `~/.cache/samebits-video/venv`.
  Never the study's `.venv` or `.venv-convert`, whose versions are pinned for the study.
- The build folder `video/v1-hook/hyperframes/` holds only the composition. `video/.gitignore` already keeps
  `node_modules`, caches and media out of git.

## Not on this list, on purpose

- **The final voice (Gemini TTS, voice Vindemiatrix):** an API call, not a download. It uses the Vadersh project key,
  never the study's Gemini key. The hook needs 9 lines, about 9 requests.
- **Manim:** not needed for Video 1. Ask again before the terms series (Videos 2–7) if a diagram needs it.
- **A Whisper model for word timings:** not needed. Captions take their times from `SCRIPT.md`, and the
  demo-film kit's transcript check covers the voice.
- **A HeyGen account:** not needed. HyperFrames renders on this Mac.

## Option to save space

Item 3 also comes as `kokoro-v1.0.int8.onnx` (92.4 MB), a smaller build that sounds slightly rougher.
HyperFrames' `tts` command expects the full file, so the small one would need a short script of our own.
The draft voice is thrown away once the final voice is recorded, so either is fine.
