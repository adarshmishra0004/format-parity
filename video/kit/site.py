#!/usr/bin/env python3
"""Build one viewing page for every rendered video in a series folder.

    python3 -I kit/site.py <series-folder> [--poster-at 5.6] [--default <video folder>]

Writes <series-folder>/site/index.html and site/posters/<video>.jpg. The page plays each clean film
(<video>/renders/<video>.mp4) with a captions button, so viewers can switch subtitles on or off without
downloading the file: in-app and browser previews of an MP4 do not show the subtitle track stored inside it.
The subtitles are inlined from renders/<video>.vtt. Publish index.html, the posters and the clean MP4s side by side.
Prints the publish list (served path -> file on disk) as JSON on the last line.
"""
import argparse
import html
import json
import re
import subprocess
import sys
from pathlib import Path


def probe_duration(f):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                         capture_output=True, text=True, check=True).stdout
    return float(out)


def video_title(scenes):
    m = re.search(r'^TITLE\s*=\s*"([^"]+)"', scenes.read_text(encoding="utf-8"), re.M)
    parts = [p.strip() for p in (m.group(1) if m else scenes.parent.name).split("·")]
    code = next((p for p in parts if re.fullmatch(r"(E|V)\d+|Video \d+|Episode \d+|Teaser|Trailer|Start here", p)), "")
    code = re.sub(r"^E(\d+)$", r"Episode \1", re.sub(r"^V(\d+)$", r"Video \1", code))
    name = parts[-1]
    return code, name[:1].upper() + name[1:]


def order_key(d):
    """Start here films first, then the results films, then the teaser and hook (v0, v1), then the episodes, then anything else."""
    if d.name.startswith("start-here"):
        return (-2, d.name)
    if d.name.startswith("results"):
        return (-1, d.name)
    m = re.match(r"([ve])(\d+)", d.name)
    return (0 if m and m.group(1) == "v" and m.group(2) in ("0", "1") else 1, d.name) if m else (2, d.name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("series", type=Path)
    ap.add_argument("--poster-at", type=float, default=5.6)
    ap.add_argument("--default", default="", help="the film shown first (its folder name); default: the last film")
    a = ap.parse_args()
    root = a.series.resolve()
    sys.path[:0] = [str(root), str(Path(__file__).resolve().parent)]
    import series  # noqa: E402  the series palette

    site = root / "site"
    (site / "posters").mkdir(parents=True, exist_ok=True)
    films, files = [], {"index.html": str(site / "index.html")}
    for d in sorted((p for p in root.iterdir() if (p / "scenes.py").exists()), key=order_key):
        mp4, vtt = d / "renders" / f"{d.name}.mp4", d / "renders" / f"{d.name}.vtt"
        if not (mp4.exists() and vtt.exists()):
            continue
        poster = site / "posters" / f"{d.name}.jpg"
        # every poster is 640x360: a vertical or square film sits in the middle on the series' paper colour
        fit = f"scale=640:360:force_original_aspect_ratio=decrease,pad=640:360:(ow-iw)/2:(oh-ih)/2:color=0x{series.BG.lstrip('#')}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a.poster_at), "-i", str(mp4), "-frames:v", "1",
                        "-vf", fit, "-q:v", "4", str(poster)], check=True)
        code, name = video_title(d / "scenes.py")
        films.append({"id": d.name, "code": code, "title": name, "dur": round(probe_duration(mp4)),
                      "src": f"{d.name}.mp4", "poster": f"posters/{d.name}.jpg", "vtt": vtt.read_text(encoding="utf-8")})
        files[f"{d.name}.mp4"] = str(mp4)
        files[f"posters/{d.name}.jpg"] = str(poster)
    if not films:
        sys.exit("no rendered videos found")
    page = PAGE
    for k, v in {"__FILMS__": json.dumps(films).replace("</", "<\\/"), "__DEFAULT__": json.dumps(a.default), "__BG__": series.BG, "__INK__": series.INK,
                 "__MUTED__": series.MUTED, "__LINE__": series.LINE, "__PANEL__": series.PANEL,
                 "__SERIF__": series.SERIF, "__SANS__": series.SANS,
                 "__AUTHOR__": html.escape(getattr(series, "AUTHOR", ""))}.items():
        page = page.replace(k, v)
    (site / "index.html").write_text(page, encoding="utf-8")
    print(f"{len(films)} films -> {site / 'index.html'}")
    print(json.dumps(files))


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Format Parity explainer films</title>
<meta name="claude:search" content="A viewing page for the Format Parity explainer films, short narrated animations that explain the terms behind a study of AI model file formats. Pick a film from the list to play it; a captions button switches the subtitles on or off. Looks like a quiet video library: one large player above a row of episode cards.">
<style>
/* VOICE  calm, plain, like the films themselves
   IDEA   a small screening room: one screen, a shelf of episodes under it
   PICTURE the film itself, large, at the top
   COLOUR and TYPE  the series palette: warm paper, ink, a serif for titles
   LAYOUT  player, its title bar with the captions switch, then the episode cards */
:root{color-scheme:light dark;--bg:light-dark(__BG__,#16181c);--ink:light-dark(__INK__,#ece8e0);--muted:light-dark(__MUTED__,#a3a8b0);
  --line:light-dark(__LINE__,#2d3036);--panel:light-dark(__PANEL__,#1e2126)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 __SANS__;overflow-x:clip}
main{max-width:1180px;margin:0 auto;padding:clamp(20px,3.5vw,48px) max(4vw,16px) 56px}
header{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:4px 16px;margin-bottom:18px}
h1{font:600 clamp(26px,3.4vw,36px)/1.08 __SERIF__;margin:0;text-wrap:balance}
header p{margin:0;color:var(--muted);font-size:15px}
.screen{position:relative;aspect-ratio:16/9;background:#000;border-radius:12px;overflow:hidden;border:1px solid var(--line)}
video{position:absolute;inset:0;width:100%;height:100%;display:block}
video::cue{background:rgba(255,255,255,.94);color:#1c1e23;font-weight:500;line-height:1.3}
.bar{display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px;padding:16px 2px 6px}
.now{flex:1 1 320px}
.now small{display:block;color:var(--muted);font-size:14px}
.now h2{font:600 clamp(22px,2.6vw,28px)/1.15 __SERIF__;margin:2px 0 0;text-wrap:balance}
.cc{display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:0 18px 0 12px;border-radius:22px;cursor:pointer;
  font:600 15px/1 __SANS__;border:1.5px solid var(--ink);background:var(--ink);color:var(--bg)}
.cc[aria-pressed=false]{background:transparent;color:var(--ink)}
.cc:disabled{opacity:.55;cursor:default}
.cc b{font-size:12px;letter-spacing:.06em;border:1.5px solid currentColor;border-radius:4px;padding:3px 5px}
.cc:focus-visible,.card:focus-visible{outline:3px solid var(--muted);outline-offset:3px}
.hint{flex-basis:100%;color:var(--muted);font-size:13px;margin:0}
h3{font:600 15px/1.3 __SANS__;color:var(--muted);margin:34px 0 12px}
.shelf{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px}
.card{display:block;text-align:left;padding:0;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--ink);
  cursor:pointer;overflow:hidden;font:inherit}
.card img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:var(--line)}
.card span{display:block;padding:10px 12px 12px}
.card small{display:flex;justify-content:space-between;gap:8px;color:var(--muted);font-size:13px}
.card em,.card i{font-style:normal}
.card strong{display:block;font:600 16px/1.3 __SERIF__;margin-top:3px}
.card[aria-current=true]{border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
footer{margin-top:40px;color:var(--muted);font-size:13px}
@media(max-width:600px){.bar{padding-top:12px}.cc{order:-1}}
</style></head><body><main>
<header><h1>Format Parity explainer films</h1><p>Short films on the words behind the study</p></header>
<div class="screen"><video id="v" controls playsinline preload="metadata"></video></div>
<div class="bar">
  <div class="now"><small id="code"></small><h2 id="title"></h2></div>
  <button class="cc" id="cc" type="button" aria-pressed="true"><b>CC</b><span id="ccl">Captions on</span></button>
  <p class="hint">Press C to switch captions. The choice is kept for every film.</p>
</div>
<h3>All films</h3>
<div class="shelf" id="shelf"></div>
<footer>By __AUTHOR__</footer>
</main>
<script>
{
const FILMS = __FILMS__;
const v = document.getElementById('v'), cc = document.getElementById('cc'), ccl = document.getElementById('ccl');
const shelf = document.getElementById('shelf');
let on = true, track = null, current = null;
try { on = localStorage.getItem('format-parity-cc') !== 'off'; } catch (e) {}
const mmss = s => Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
shelf.innerHTML = FILMS.map((f, i) => '<button class="card" type="button" data-i="' + i + '"><img alt="" loading="lazy"><span><small><em></em><i></i></small><strong></strong></span></button>').join('');
shelf.querySelectorAll('.card').forEach((b, i) => {
  const f = FILMS[i];
  b.querySelector('img').src = f.poster;
  b.querySelector('em').textContent = f.code;
  b.querySelector('i').textContent = mmss(f.dur);
  b.querySelector('strong').textContent = f.title;
  b.setAttribute('aria-label', (f.code ? f.code + ': ' : '') + f.title);
  b.addEventListener('click', () => { load(i, true); v.scrollIntoView({ behavior: 'smooth', block: 'center' }); });
});
function showCaptions() {
  const has = current !== null && /-->/.test(FILMS[current].vtt);   // a film whose words are all on screen has no captions
  if (track && track.track) track.track.mode = on && has ? 'showing' : 'hidden';
  cc.disabled = !has;
  cc.setAttribute('aria-pressed', on && has);
  ccl.textContent = !has ? 'Words on screen' : on ? 'Captions on' : 'Captions off';
}
function load(i, fromClick) {
  const f = FILMS[i];
  if (current === i) return;
  current = i;
  v.pause();
  if (track) { URL.revokeObjectURL(track.src); track.remove(); }
  v.poster = f.poster; v.src = f.src;
  track = document.createElement('track');
  Object.assign(track, { kind: 'subtitles', srclang: 'en', label: 'English', default: true,
    src: URL.createObjectURL(new Blob([f.vtt], { type: 'text/vtt' })) });
  v.appendChild(track);
  track.addEventListener('load', showCaptions);
  showCaptions();
  document.getElementById('code').textContent = f.code;
  document.getElementById('title').textContent = f.title;
  shelf.querySelectorAll('.card').forEach((b, k) => b.setAttribute('aria-current', k === i));
  if (fromClick && location.hash !== '#' + f.id) history.replaceState(null, '', '#' + f.id);
}
function fromHash() {
  const i = FILMS.findIndex(f => '#' + f.id === location.hash);
  const d = FILMS.findIndex(f => f.id === __DEFAULT__);
  load(i >= 0 ? i : d >= 0 ? d : FILMS.length - 1, false);
}
cc.addEventListener('click', () => {
  if (cc.disabled) return;
  on = !on; showCaptions();
  try { localStorage.setItem('format-parity-cc', on ? 'on' : 'off'); } catch (e) {}
});
v.addEventListener('loadedmetadata', showCaptions);
document.addEventListener('keydown', e => {
  if (e.key.toLowerCase() === 'c' && !e.metaKey && !e.ctrlKey && !e.altKey && !/INPUT|TEXTAREA/.test(e.target.tagName)) cc.click();
});
window.addEventListener('hashchange', fromHash);
fromHash();
}
</script></body></html>
"""

if __name__ == "__main__":
    main()
