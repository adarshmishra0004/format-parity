"""Build one explainer video, step by step.

    python3 -I kit/make.py <video dir> [steps...]            (default steps: voice video audio check)

Steps, in the order they depend on each other:
  phonemes  print how the voice will pronounce every sentence (check spelled-out names before recording)
  voice     record the narration from SCRIPT.md with the local Kokoro voice -> build/voice/
  video     generate the composition from scenes.py -> hyperframes/index.html (captions) and build/clean.html (none),
            build/cues.json, build/captions.srt and .vtt
  audio     mix narration, music bed and effects -> hyperframes/assets/mix.wav (about -16 LUFS)
  check     HyperFrames' checks: runtime errors, layout, motion, contrast, audio
  render    two renders -> renders/<name>.mp4 (clean picture, with a subtitle track viewers switch on or off),
            renders/<name>-captioned.mp4 (captions burned in, for feeds that autoplay muted),
            renders/<name>.srt and .vtt (to upload as closed captions)
  sheet     a contact sheet of the captioned render -> build/review/sheet.png, plus full frames with --at

Heavy steps (phonemes, voice, check, render, sheet) refuse to start while a guard pattern (series.GUARD, or any line of
~/.config/explainer-film/guard) matches a
running process, or while the Mac is on battery (a study run measures speed with nothing else running; ALLOW_BATTERY=1 lifts
the battery check).
The series folder (the video folder's parent) holds series.py; the kit folder holds this file.
"""
import argparse
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
HEAVY = {"phonemes", "voice", "check", "render", "sheet"}


def load(video):
    sys.path[:0] = [str(KIT), str(video.parent), str(video)]
    series = importlib.import_module("series")
    scenes = importlib.import_module("scenes") if (video / "scenes.py").exists() else None   # voice can come first
    return series, scenes


def tool(series, name):
    return str(Path(series.TOOLS[name]).expanduser())


MACHINE_GUARD = Path("~/.config/explainer-film/guard").expanduser()   # one pattern per line; every series obeys it


def guard_patterns(series):
    pats = [getattr(series, "GUARD", "")]
    if MACHINE_GUARD.exists():
        pats += [l.strip() for l in MACHINE_GUARD.read_text().splitlines() if l.strip() and not l.lstrip().startswith("#")]
    return [p for p in pats if p]


def guard(series):
    """Refuse heavy work while a guarded process runs (series.GUARD or the machine-wide guard file) or on battery."""
    for pattern in guard_patterns(series):
        r = subprocess.run(["pgrep", "-fl", pattern], capture_output=True, text=True)
        busy = [l for l in r.stdout.splitlines() if l.strip()]
        if busy:
            sys.exit("not now: a guarded process is running (heavy work would disturb it):\n  " + "\n  ".join(busy))
    if os.environ.get("ALLOW_BATTERY") == "1":
        return  # the user allowed renders on battery (2026-12-22); the study runs are over
    batt = subprocess.run(["pmset", "-g", "batt"], capture_output=True, text=True).stdout
    if batt and "AC Power" not in batt:
        sys.exit("not now: the Mac is on battery; plug it in first, or set ALLOW_BATTERY=1")


def run(cmd, **kw):
    print("$", " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run([str(c) for c in cmd], **kw)
    if r.returncode:
        sys.exit(f"failed ({r.returncode}): {Path(str(cmd[0])).name} {' '.join(str(c) for c in cmd[1:3])} - see its output above")


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name,width,height,r_frame_rate",
                        "-of", "json", str(path)], capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    streams = ", ".join(f"{s['codec_type']}/{s['codec_name']}" + (f" {s['width']}x{s['height']}@{s['r_frame_rate']}" if s.get("width") else "")
                        for s in d["streams"])
    return f"{float(d['format']['duration']):.2f} s; {streams}"


def lufs(path):
    err = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])


def subtitles_off(path):
    """Clear the 'enabled' flag of every subtitle track, in place, so players start with subtitles off.

    ffmpeg's MP4 writer enables the first subtitle track whenever none is marked default, whatever -disposition says;
    an enabled text track shows by itself in some players. A disabled one stays listed for the viewer to switch on.
    """
    import struct

    def boxes(buf, start, end):
        i = start
        while i + 8 <= end:
            size, kind = struct.unpack(">I4s", buf[i:i + 8])
            head = 8
            if size == 1:
                size, head = struct.unpack(">Q", buf[i + 8:i + 16])[0], 16
            elif size == 0:
                size = end - i
            yield kind, i, i + head, i + size
            i += size

    with open(path, "r+b") as fh:
        buf = bytearray(fh.read())
        changed = 0
        for kind, _, body, end in boxes(buf, 0, len(buf)):
            if kind != b"moov":
                continue
            for k2, _, b2, e2 in boxes(buf, body, end):
                if k2 != b"trak":
                    continue
                kids = {k: (s, b) for k, s, b, _ in boxes(buf, b2, e2)}
                mdia = next(((b, e) for k, _, b, e in boxes(buf, b2, e2) if k == b"mdia"), None)
                hdlr = next((b for k, _, b, _ in boxes(buf, *mdia) if k == b"hdlr"), None) if mdia else None
                if hdlr is None or bytes(buf[hdlr + 8:hdlr + 12]) not in (b"sbtl", b"text", b"subt"):
                    continue
                tk = kids[b"tkhd"][1]                     # version (1 byte), then 3 flag bytes; bit 0 = enabled
                buf[tk + 3] &= 0xFE
                changed += 1
        fh.seek(0)
        fh.write(buf)
    if not changed:
        sys.exit(f"no subtitle track found in {path}")


def step_render(video, series):
    hf, proj, name = tool(series, "hyperframes"), video / "hyperframes", video.name
    out = video / "renders"
    out.mkdir(exist_ok=True)
    shutil.copy(tool(series, "gsap"), proj / "assets/gsap.min.js")
    cap_mp4, clean_mp4 = video / "build/render-captioned.mp4", video / "build/render-clean.mp4"
    if not (video / "build/captions.srt").read_text().strip():
        # every spoken line is already on screen (NO_CAPTION), so there is one picture: no subtitle track, no second copy
        run([hf, "render", proj, "--quality", "delivery", "--output", clean_mp4])
        run(["ffmpeg", "-v", "error", "-y", "-i", clean_mp4, "-c", "copy", "-movflags", "+faststart", out / f"{name}.mp4"])
        (out / f"{name}-captioned.mp4").unlink(missing_ok=True)
        shutil.copy(video / "build/captions.vtt", out / f"{name}.vtt")
        write_player(out / f"{name}.html", f"{name}.mp4", (video / "build/captions.vtt").read_text(), series)
        print(f"{name}.mp4: {probe(out / f'{name}.mp4')}; {lufs(out / f'{name}.mp4'):.1f} LUFS (no captions: every line is on screen)")
        return
    run([hf, "render", proj, "--quality", "delivery", "--output", cap_mp4])
    clean = proj / "clean.html"                     # only while it renders: two root pages would confuse the player
    shutil.copy(video / "build/clean.html", clean)
    try:
        run([hf, "render", proj, "--composition", "clean.html", "--quality", "delivery", "--output", clean_mp4])
    finally:
        clean.unlink(missing_ok=True)
    # the clean picture plus an English subtitle track, off until the viewer switches it on
    run(["ffmpeg", "-v", "error", "-y", "-i", clean_mp4, "-i", video / "build/captions.srt", "-map", "0:v", "-map", "0:a", "-map", "1:0",
         "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text", "-metadata:s:s:0", "language=eng", "-metadata:s:s:0", "handler_name=English",
         "-disposition:s:0", "0", "-movflags", "+faststart", out / f"{name}.mp4"])
    subtitles_off(out / f"{name}.mp4")
    shutil.copy(cap_mp4, out / f"{name}-captioned.mp4")
    shutil.copy(video / "build/captions.srt", out / f"{name}.srt")
    shutil.copy(video / "build/captions.vtt", out / f"{name}.vtt")
    write_player(out / f"{name}.html", f"{name}.mp4", (video / "build/captions.vtt").read_text(), series)
    for f in (out / f"{name}.mp4", out / f"{name}-captioned.mp4"):
        print(f"{f.name}: {probe(f)}; {lufs(f):.1f} LUFS")


PLAYER = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
  html, body { margin: 0; background: __BG__; font-family: -apple-system, 'SF Pro Text', 'Helvetica Neue', Arial, sans-serif; color: __INK__; }
  main { max-width: 1280px; margin: 32px auto; padding: 0 24px; }
  video { width: 100%; max-height: 86vh; display: block; border-radius: 10px; border: 1px solid __LINE__; background: #000; }
  video::cue { background: rgba(255, 255, 255, 0.94); color: __INK__; font-weight: 500; font-size: 0.9em; line-height: 1.3; }
  .bar { display: flex; gap: 12px; align-items: center; margin-top: 14px; font-size: 15px; color: __MUTED__; }
  button { font: inherit; font-weight: 600; letter-spacing: 0.08em; padding: 8px 16px; border-radius: 18px; cursor: pointer;
           border: 1.5px solid __INK__; background: __INK__; color: #fff; }
  button[aria-pressed="false"] { background: #fff; color: __INK__; }
</style></head><body><main>
<video id="v" controls preload="metadata" src="__MP4__"></video>
<div class="bar"><button id="cc" aria-pressed="true">CC</button><span id="state">Subtitles on</span></div>
</main><script>
// the subtitles are inlined, so the page also works opened straight from disk (browsers refuse file:// tracks)
const VTT = __VTT__;
const v = document.getElementById('v');
const tr = document.createElement('track');
Object.assign(tr, { kind: 'subtitles', srclang: 'en', label: 'English', default: true,
                    src: URL.createObjectURL(new Blob([VTT], { type: 'text/vtt' })) });
v.appendChild(tr);
const cc = document.getElementById('cc'), state = document.getElementById('state');
function set(on) {
  v.textTracks[0].mode = on ? 'showing' : 'hidden';
  cc.setAttribute('aria-pressed', on); state.textContent = on ? 'Subtitles on' : 'Subtitles off';
}
cc.onclick = () => set(cc.getAttribute('aria-pressed') !== 'true');
v.addEventListener('loadedmetadata', () => set(true));
</script></body></html>
"""


def write_player(path, mp4, vtt_text, series):
    """A small offline page: the clean film with a CC button (subtitles styled like the burned-in ones)."""
    rep = {"__TITLE__": path.stem, "__MP4__": mp4, "__VTT__": json.dumps(vtt_text),
           "__BG__": series.BG, "__INK__": series.INK, "__LINE__": series.LINE, "__MUTED__": series.MUTED}
    page = PLAYER
    for k, val in rep.items():
        page = page.replace(k, val)
    path.write_text(page, encoding="utf-8")


def step_sheet(video, step, at, cols=4):
    src = video / "renders" / f"{video.name}-captioned.mp4"
    if not src.exists():                            # a film without captions has only the one render
        src = video / "renders" / f"{video.name}.mp4"
    rev = video / "build/review"
    shutil.rmtree(rev, ignore_errors=True)
    (rev / "f").mkdir(parents=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)],
                               capture_output=True, text=True, check=True).stdout)
    times, t = [], 0.5
    while t < dur:
        times.append(round(t, 2))
        t += step
    for k, t in enumerate(times):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(src), "-frames:v", "1", "-vf", "scale=640:-1",
                        str(rev / "f" / f"{k:03d}.png")], check=True)
    rows = (len(times) + cols - 1) // cols
    subprocess.run(["ffmpeg", "-v", "error", "-framerate", "1", "-i", str(rev / "f/%03d.png"), "-vf",
                    f"tile={cols}x{rows}:padding=6:color=white", "-frames:v", "1", str(rev / "sheet.png")], check=True)
    (rev / "times.txt").write_text("\n".join(f"{k} {t}" for k, t in enumerate(times)) + "\n")
    for t in at:
        subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(src), "-frames:v", "1", str(rev / f"at-{t:06.2f}.png")], check=True)
    print(f"{len(times)} frames every {step} s -> {rev / 'sheet.png'} (tile order: left to right, top to bottom; times.txt)"
          + (f"; full frames at {at}" if at else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("steps", nargs="*", default=["voice", "video", "audio", "check"])
    ap.add_argument("--step", type=float, default=3.5, help="seconds between contact-sheet frames")
    ap.add_argument("--at", default="", help="comma-separated times for full-size frames (sheet)")
    args = ap.parse_args()
    video = Path(args.video).resolve()
    series, scenes = load(video)
    py = tool(series, "python")
    for s in args.steps:
        if s in HEAVY:
            guard(series)
        if s in ("phonemes", "voice"):
            v = getattr(scenes, "VOICE", None) or series.VOICE
            run(["taskpolicy", "-b", py, "-I", KIT / "make_voice.py", video / "SCRIPT.md", video / "build/voice",
                 "--models", tool(series, "models"), "--voice", v["voice"], "--speed", v["speed"]]
                + (["--phonemes"] if s == "phonemes" else []))
        elif s == "video":
            if scenes is None:
                sys.exit(f"no scenes.py in {video}")
            import filmkit
            filmkit.build(video, scenes, series)
        elif s == "audio":
            run(["taskpolicy", "-b", py, "-I", KIT / "make_audio.py", video])
        elif s == "check":
            shutil.copy(tool(series, "gsap"), video / "hyperframes/assets/gsap.min.js")
            run([tool(series, "hyperframes"), "check", video / "hyperframes"])
        elif s == "render":
            step_render(video, series)
        elif s == "sheet":
            step_sheet(video, args.step, [float(x) for x in args.at.split(",") if x])
        else:
            sys.exit(f"unknown step {s!r}")


if __name__ == "__main__":
    main()
