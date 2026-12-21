"""V0, the teaser, square (1:1). The drawing and the timing live in ../v0-teaser/teaser.py; the narration is the vertical
film's, copied from ../v0-teaser/build/voice (SCRIPT.md here is a copy of ../v0-teaser/SCRIPT.md).

Built by the kit:  python3 -I kit/make.py v0-teaser-square video   (or any other step; see kit/make.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "v0-teaser"))
from teaser import make  # noqa: E402

TITLE = "Format Parity · Teaser · Same AI. Packed two ways. (1:1)"
globals().update(make(1080, 1080))
