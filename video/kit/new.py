"""Start a video series, or add a video to one.

    python3 <kit>/new.py <series dir> <slug> [--title "What is X?"] [--author "Name"]

Copies this kit into <series dir>/kit if it is not there yet, writes <series dir>/series.py from the template if it is
missing, and makes <series dir>/<slug>/ with SCRIPT.md and scenes.py from the templates (a working three-scene
starter). Never overwrites an existing file.
"""
import argparse
import shutil
from pathlib import Path

KIT = Path(__file__).resolve().parent
TPL = KIT / "templates"


def put(src, dst, rep):
    if dst.exists():
        print(f"kept    {dst}")
        return
    text = src.read_text()
    for k, v in rep.items():
        text = text.replace(k, v)
    dst.write_text(text)
    print(f"wrote   {dst}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("series")
    ap.add_argument("slug")
    ap.add_argument("--title", default="Untitled explainer")
    ap.add_argument("--author", default="Your Name")
    a = ap.parse_args()
    series = Path(a.series).resolve()
    series.mkdir(parents=True, exist_ok=True)
    kit = series / "kit"
    if kit.resolve() != KIT and not kit.exists():
        shutil.copytree(KIT, kit, ignore=shutil.ignore_patterns("__pycache__"))
        print(f"copied  kit -> {kit}")
    put(TPL / "series.py", series / "series.py", {"__AUTHOR__": a.author})
    video = series / a.slug
    (video / "build").mkdir(parents=True, exist_ok=True)
    for name in ("SCRIPT.md", "scenes.py"):
        put(TPL / name, video / name, {"__TITLE__": a.title})
    print(f"next:   python3 -I {kit / 'make.py'} {video} phonemes voice video audio check")


if __name__ == "__main__":
    main()
