"""filmkit: a narrated, captioned explainer video as a HyperFrames composition, generated from Python.

A video folder holds:
  SCRIPT.md     the narration: each four-space-indented line is one scene's voice-over (make_voice.py reads them)
  scenes.py     one function per scene: it returns the scene's SVG and places every animation on the word it belongs to
  build/        voice clips, cues.json, captions.srt / captions.vtt (generated)
  hyperframes/  the composition (generated): index.html, with burned-in captions
                (build/clean.html is the same film without them; make.py render puts it in the project only while it renders,
                because a project with two root pages confuses the player)

The series folder above it holds series.py: palette, fonts, the author watermark, the caption style, the caption
replacements and the heavy-work guard. Every video of a series shares it, so the films look and sound like one set.

Timing: each scene lasts lead + narration + tail. A sentence's start is exact (make_voice.py records the sentences
one by one); a word inside a sentence is placed by its character position (Film.cue).

    python3 -I kit/make.py <video dir> video        (the usual way: make.py runs every step)
"""
import html
import json
import sys

# ---------------------------------------------------------------- svg helpers


def esc(s):
    return html.escape(s, quote=True)


def r2(v):
    return round(v, 2)


def attrs(d):
    return " ".join(f'{k}="{v}"' for k, v in d.items())


def text(x, y, s, size, fam, fill, anchor="start", weight=400, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}" {extra}>{esc(s)}</text>')


def g(pid, body, extra=""):
    return f'<g id="{pid}" {extra}>{body}</g>'


def ttext(pid, x, y, s, size, fam, fill, anchor="start", weight=400):
    """A text element that Film.type() types out (its letters are added at build time from data-text)."""
    return (f'<text id="{pid}" x="{x}" y="{y}" font-family="{esc(fam)}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}" style="white-space:pre" data-text="{esc(s)}"></text>')


def words_text(prefix, x, y, s, size, fam, fill, anchor="middle", weight=400, extra=""):
    """A line whose words can appear one by one (tspans #prefix0, #prefix1, ...)."""
    ws = s.split()
    spans = "".join(f'<tspan id="{prefix}{k}" opacity="0">{esc(w)}{" " if k < len(ws) - 1 else ""}</tspan>' for k, w in enumerate(ws))
    return (f'<text x="{x}" y="{y}" font-family="{esc(fam)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" style="white-space:pre" {extra}>{spans}</text>')


def say_words(f, i, si, prefix, s, lead=0.05):
    """Fade each word in as the narrator says it (sentence si of line i)."""
    sent = f.v["lines"][i]["sentences"][si]["text"]
    pos = 0
    for k, w in enumerate(s.split()):
        pos = sent.find(w, pos)
        tw = f.cue(i, sent[pos:])
        pos += len(w)
        f.fromTo(f"#{prefix}{k}", {"opacity": 0}, {"opacity": 1, "duration": 0.35, "ease": "power1.out"}, tw - lead)


# ---------------------------------------------------------------- the film: timing, timeline, sound cues
class Film:
    def __init__(self, voice, lead, tail):
        assert len(lead) == len(tail) == len(voice["lines"]), \
            f"{len(voice['lines'])} narration lines, but LEAD has {len(lead)} and TAIL {len(tail)}"
        self.v, self.lead = voice, lead
        self.S, t = [], 0.0
        for i, line in enumerate(voice["lines"]):
            self.S.append(round(t, 3))
            t += lead[i] + line["dur"] + tail[i]
        self.total = round(t, 3)
        self.js, self.sfx, self.keys = [], [], []
        self._first_opacity = {}  # id -> the opacity its first tween starts from (see fromTo)

    # -------- time
    def vo_start(self, i):
        return self.S[i] + self.lead[i]

    def vo_end(self, i):
        return self.vo_start(i) + self.v["lines"][i]["dur"]

    def end(self, i):
        return self.S[i + 1] if i + 1 < len(self.S) else self.total

    def cue(self, i, phrase, after=False):
        """Global time of `phrase` in narration line i (start of the phrase, or its end with after=True)."""
        for s in self.v["lines"][i]["sentences"]:
            k = s["text"].find(phrase)
            if k >= 0:
                frac = (k + (len(phrase) if after else 0)) / len(s["text"])
                return round(self.vo_start(i) + s["start"] + 0.03 + frac * (s["dur"] - 0.06), 3)
        raise KeyError(f"line {i + 1}: {phrase!r}")

    # -------- timeline (one paused GSAP timeline; the first tween on a property is a fromTo, so seeking is safe)
    def _tw(self, kind, sel, *vars_, t):
        self.js.append(f"tl.{kind}({json.dumps(sel)},{','.join(json.dumps(v) for v in vars_)},{t:.3f});")

    def fromTo(self, sel, a, b, t):
        # GSAP renders a fromTo's start values as soon as the timeline is built. A second fromTo whose start opacity
        # is above 0, on an element that began hidden, therefore shows it from the start of the film: use to().
        if "opacity" in a and isinstance(sel, str):
            for one in (x.strip() for x in sel.split(",")):
                first = self._first_opacity.setdefault(one, a["opacity"])
                if first == 0 and a["opacity"] > 0 and (one, t) not in getattr(self, "_warned", set()):
                    self._warned = getattr(self, "_warned", set()) | {(one, t)}
                    print(f"⚠ second fromTo on {one} starts at opacity {a['opacity']} (t={t:.2f}): it would show the "
                          f"element before its cue; use Film.to() for a later change", file=sys.stderr)
        self._tw("fromTo", sel, a, b, t=t)

    def to(self, sel, b, t):
        self._tw("to", sel, b, t=t)

    def set(self, sel, b, t):
        self._tw("set", sel, b, t=t)

    def appear(self, sel, t, d=0.55, y=24, ease="power3.out"):
        self.fromTo(sel, {"opacity": 0, "y": y}, {"opacity": 1, "y": 0, "duration": d, "ease": ease}, t)

    def fade_in(self, sel, t, d=0.4):
        self.fromTo(sel, {"opacity": 0}, {"opacity": 1, "duration": d, "ease": "power1.out"}, t)

    def fade_out(self, sel, t, d=0.35):
        self.to(sel, {"opacity": 0, "duration": d, "ease": "power1.in"}, t)

    def pop(self, sel, t, d=0.45, s=0.7):
        self.fromTo(sel, {"opacity": 0, "scale": s, "transformOrigin": "50% 50%"},
                    {"opacity": 1, "scale": 1, "duration": d, "ease": "power3.out"}, t)

    def draw(self, sel, t, d=0.6, ease="power2.inOut"):
        """Draw a stroke on (its length is read in the page, after the fonts load)."""
        self.js.append(f"draw({json.dumps(sel)},{t:.3f},{d},{json.dumps(ease)});")

    def type(self, sel, t, s, cps, caret=None, keys=True):
        """Type the text of `sel` (its data-text) from t at cps characters a second; returns the end time."""
        self.js.append(f"typeText({json.dumps(sel)},{t:.3f},{cps},{json.dumps(caret)});")
        if keys:
            self.keys += [round(t + k / cps, 3) for k, ch in enumerate(s) if ch != " "]
        return t + len(s) / cps

    def sound(self, name, t, gain=1.0):
        """A sound effect from make_audio.py's bank at time t (see the bank for the names)."""
        self.sfx.append([name, round(t, 3), gain])

    def morph_to(self, pid, geom, t, d, ease="power3.inOut"):
        """Tween the attributes of several parts at once: geom = {part: {attr: value}} for elements #pid-part."""
        for part, a in geom.items():
            self.to(f"#{pid}-{part}", {"attr": a, "duration": d, "ease": ease}, t)

    suitcase_to = morph_to


# ---------------------------------------------------------------- captions
def display(s, pairs):
    """What the narrator says -> what the captions show (spelled-out names and amounts)."""
    for a, b in pairs:
        s = s.replace(a, b)
    return s


CONJ = {"and", "but", "so", "or", "than", "which", "that", "because", "until"}


def read_floor(words):
    """Shortest time a caption of `words` words may stay up: 75% of 0.5 s + 0.3 s a word (HyperFrames' line_unread)."""
    return 0.75 * (0.5 + 0.3 * words)


def chunks(sentence, limit, pairs=(), dur=None):
    """Caption pieces of one sentence, each at most `limit` characters as shown, with balanced lengths.

    A small dynamic programme: every piece costs its unused room squared (so one long line and a two-word stub
    lose to two even lines), plus a cost for where it breaks (nothing after , : ; a little before a conjunction,
    more anywhere else), plus a steep cost for each tenth of a second it would stay up for less than it takes to
    read (`dur` is the sentence's spoken length). A sentence that fits stays one piece."""
    for spoken, _ in pairs:                       # a spoken name or amount is never split ("two hundred and twelve dollars")
        sentence = sentence.replace(spoken, spoken.replace(" ", "\u00a0"))
    words = sentence.split(" ")
    n = len(words)

    def brk(j):                                   # cost of breaking after word j
        if words[j][-1:] in ",:;":
            return 0
        return 120 if words[j + 1].lower().strip(",.") in CONJ else 900

    best = {n: (0, [])}
    for i in range(n - 1, -1, -1):
        opts = []
        for j in range(i + 1, n + 1):
            piece = " ".join(words[i:j]).replace("\u00a0", " ")
            size = len(display(piece, pairs))
            if size > limit and j > i + 1:
                break
            cost = max(0, limit - size) ** 2 + (brk(j - 1) if j < n else 0) + best[j][0]
            if dur:                                # time on screen: its share of the sentence (to the next piece's
                up = dur * len(piece) / len(sentence) + (0.33 if j == n else -0.02)   # lead-in); the last gets 0.33 s more
                cost += 3000 * max(0.0, read_floor(j - i) - up)
            opts.append((cost, [piece] + best[j][1]))
        best[i] = min(opts, key=lambda o: o[0])
    return best[0][1]


def caption_events(f, pairs, skip=(), limit=56):
    """Caption events [start, end, text], each timed to the words it shows. `skip` holds (line, sentence) indexes
    whose words are already on screen as a headline."""
    caps = []
    for i, line in enumerate(f.v["lines"]):
        for si, s in enumerate(line["sentences"]):
            if (i, si) in skip:
                continue
            pos = 0
            for ch in chunks(s["text"], limit, pairs, s["dur"]):
                k = s["text"].find(ch, pos)
                a = f.vo_start(i) + s["start"] + k / len(s["text"]) * s["dur"]
                e = f.vo_start(i) + s["start"] + (k + len(ch)) / len(s["text"]) * s["dur"]
                pos = k + len(ch)
                caps.append([a - 0.08, e + 0.25, display(ch, pairs)])
    for k in range(len(caps) - 1):           # never overlap the next caption; bridge short gaps
        nxt = caps[k + 1][0]
        caps[k][1] = nxt - 0.02 if caps[k][1] > nxt - 0.02 or nxt - caps[k][1] < 0.35 else caps[k][1]
    return [[round(a, 3), round(e, 3), s] for a, e, s in caps]


def _ts(t, sep):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}{sep}{ms % 1000:03d}"


def srt(caps):
    return "\n".join(f"{k + 1}\n{_ts(a, ',')} --> {_ts(e, ',')}\n{s}\n" for k, (a, e, s) in enumerate(caps))


def vtt(caps):
    return "WEBVTT\n\n" + "\n".join(f"{_ts(a, '.')} --> {_ts(e, '.')}\n{s}\n" for a, e, s in caps)


# ---------------------------------------------------------------- page
JS_HELPERS = """
const NS = 'http://www.w3.org/2000/svg';
const tl = gsap.timeline({ paused: true });
function fitLines() {
  // an underline as wide as its text, measured once the fonts are in (before any draw() reads its length)
  document.querySelectorAll('line[data-fit]').forEach((ln) => {
    const t = document.getElementById(ln.getAttribute('data-fit'));
    ln.setAttribute('x2', (parseFloat(ln.getAttribute('x1')) + t.getComputedTextLength()).toFixed(1));
  });
  // the watermark's svg as wide as its name
  const wt = document.getElementById('wm-t');
  if (wt) document.getElementById('wm-svg').setAttribute('width', (wt.getComputedTextLength() + 4).toFixed(1));
}
function draw(sel, t, d, ease) {
  document.querySelectorAll(sel).forEach((el) => {
    const L = el.getTotalLength();
    el.setAttribute('stroke-dasharray', L + ' ' + L);
    tl.fromTo(el, { attr: { 'stroke-dashoffset': L } }, { attr: { 'stroke-dashoffset': 0 }, duration: d, ease: ease }, t);
  });
}
function typeText(sel, t, cps, caretSel) {
  const el = document.querySelector(sel);
  const full = el.getAttribute('data-text');
  const caret = caretSel ? document.querySelector(caretSel) : null;
  const x0 = parseFloat(el.getAttribute('x'));
  el.textContent = '';
  const spans = Array.from(full).map((ch) => {
    const s = document.createElementNS(NS, 'tspan');
    s.textContent = ch;
    el.appendChild(s);
    return s;
  });
  // caret positions from canvas text metrics, so they do not depend on the clip being laid out yet
  const ctx = document.createElement('canvas').getContext('2d');
  ctx.font = (el.getAttribute('font-weight') || '400') + ' ' + el.getAttribute('font-size') + 'px ' + el.getAttribute('font-family');
  const widths = spans.map((_, k) => ctx.measureText(full.slice(0, k + 1)).width);
  spans.forEach((s) => s.setAttribute('opacity', '0'));
  spans.forEach((s, k) => {
    const tk = t + k / cps;
    tl.set(s, { opacity: 1 }, tk);
    if (caret) tl.set(caret, { attr: { x: x0 + widths[k] + 4 } }, tk);
  });
}
"""


def css(P):
    c, w = P["caption"], P["watermark"]
    border = f"border: {c['border']};" if c.get("border") else ""
    return f"""
html, body {{ margin: 0; background: {P['bg']}; }}
#root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: {P['bg']}; }}
.scene {{ position: absolute; inset: 0; }}
.scene svg {{ position: absolute; inset: 0; width: 100%; height: 100%; display: block; }}
.cap {{ position: absolute; left: 0; right: 0; bottom: {c['bottom']}px; display: flex; justify-content: center; }}
.cap span {{ display: block; max-width: {c['max_width']}px; padding: {c['padding']}; border-radius: {c['radius']}px; background: {c['bg']};
            {border} color: {c['color']}; font-family: {c['font']}; font-size: {c['size']}px; font-weight: {c['weight']};
            line-height: {c['line_height']}; letter-spacing: {c.get('letter_spacing', 'normal')}; text-align: center; }}
.wm {{ position: absolute; right: {w['right']}px; bottom: {w['bottom']}px; display: flex; align-items: center; gap: {w['gap']}px; }}
.wm i {{ display: block; width: {w['rule_width']}px; height: 1.5px; background: {w['rule']}; }}
.wm svg {{ display: block; overflow: visible; }}
"""


def page(sc, P, f, bodies, caps, captions):
    """The composition: scenes as clips on tracks 1 and 2, captions on 3, the mix on 4, the watermark on 5."""
    n = len(bodies)
    overlap = {"slide": getattr(sc, "SLIDE", 0.75), "fade": getattr(sc, "SLIDE", 0.75), "push": 0.15, "match": 0.0, "cut": 0.0}
    hold = set(getattr(sc, "HOLD", ()))
    W, H = getattr(sc, "SIZE", (1920, 1080))           # 16:9 unless the film asks for another frame (9:16, 1:1)
    out = ["<!doctype html>", f'<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width={W}, height={H}">',
           f"<title>{esc(sc.TITLE)}</title>", '<script src="assets/gsap.min.js"></script>', f"<style>{css(P)}</style></head><body>",
           f'<div id="root" data-composition-id="main" data-start="0" data-width="{W}" data-height="{H}" data-duration="{f.total}" data-fps="30">']
    for k, body in enumerate(bodies):
        start = f.S[k]
        nxt = f.end(k) + (overlap[sc.SEAM[k + 1]] if k + 1 < n else 0)
        out.append(f'<section id="s{k + 1}" class="scene clip"{" data-hold" if k in hold else ""} data-start="{start}" '
                   f'data-duration="{round(nxt - start, 3)}" data-track-index="{1 + k % 2}"><svg viewBox="0 0 {W} {H}" '
                   f'xmlns="http://www.w3.org/2000/svg"><g id="s{k + 1}-stage">{body}</g></svg></section>')
    cap_js = []
    if captions:
        for k, (a, e, s) in enumerate(caps):
            out.append(f'<div id="cap{k:02d}" class="cap clip" data-start="{a}" data-duration="{round(e - a, 3)}" data-track-index="3">'
                       f'<span id="cap{k:02d}-t">{esc(s)}</span></div>')
            cap_js.append(f'tl.fromTo("#cap{k:02d}-t",{{"opacity": 0, "y": 6}},{{"opacity": 1, "y": 0, "duration": 0.16, '
                          f'"ease": "power1.out"}},{a:.3f});')
    out.append(f'<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="{f.total}" data-track-index="4" data-volume="1"></audio>')
    w = P["watermark"]
    if w.get("text"):
        h = round(w["size"] * 1.3)
        out.append(f'<div id="wm" class="wm clip" data-start="0" data-duration="{f.total}" data-track-index="5" data-layout-ignore>'
                   f'<i></i><svg id="wm-svg" width="{len(w["text"]) * w["size"] * 0.5:.0f}" height="{h}" xmlns="http://www.w3.org/2000/svg">'
                   f'<text id="wm-t" x="1" y="{round(h * 0.76)}" font-family="{esc(w["font"])}" font-size="{w["size"]}" '
                   f'font-style="{w["style"]}" fill="{w["color"]}">{esc(w["text"])}</text></svg></div>')
    out.append("</div>")
    out.append("<script>" + JS_HELPERS + "document.fonts.ready.then(() => {\nfitLines();\n" + "\n".join(f.js + cap_js)
               + '\nwindow.__timelines["main"] = tl;\n});</script></body></html>')
    return "\n".join(out)


def page_style(base, override=None):
    """The series' caption and watermark style, with a film's own changes on top (a vertical film moves its watermark
    above the phone apps' buttons, say). `override` is a dict of the same shape; nested dicts are merged key by key."""
    P = {k: dict(v) if isinstance(v, dict) else v for k, v in base.items()}
    for k, v in (override or {}).items():
        P[k] = {**P[k], **v} if isinstance(v, dict) and isinstance(P.get(k), dict) else v
    return P


def build(video, sc, series):
    """Write hyperframes/index.html (burned-in captions), build/clean.html (none), build/cues.json and the
    caption files. `sc` is the video's scenes module, `series` the series module."""
    voice = json.loads((video / "build/voice/voice.json").read_text())
    n = len(sc.SCENES)
    assert len(voice["lines"]) == n == len(sc.SEAM), \
        f"SCRIPT.md has {len(voice['lines'])} narration lines; scenes.py has {n} scenes and {len(sc.SEAM)} seams"
    f = Film(voice, sc.LEAD, sc.TAIL)
    bodies = [fn(f) for fn in sc.SCENES]

    slide = getattr(sc, "SLIDE", 0.75)
    for k in range(1, n):                   # generic seams; "push" and "match" are drawn inside the scenes
        t = f.S[k]
        if sc.SEAM[k] == "slide":
            f.to(f"#s{k}-stage", {"x": -180, "opacity": 0, "duration": slide, "ease": "power2.inOut"}, t)
            f.fromTo(f"#s{k + 1}-stage", {"x": 180, "opacity": 0}, {"x": 0, "opacity": 1, "duration": slide, "ease": "power2.inOut"}, t)
            f.sound("whoosh", t, 0.55)
        elif sc.SEAM[k] == "fade":
            f.to(f"#s{k}-stage", {"opacity": 0, "duration": slide, "ease": "power1.inOut"}, t)
            f.fromTo(f"#s{k + 1}-stage", {"opacity": 0}, {"opacity": 1, "duration": slide, "ease": "power1.inOut"}, t)
    f.sound("music_end", f.total, 0)

    P = page_style(series.PAGE, getattr(sc, "PAGE", None))
    pairs = list(getattr(sc, "DISPLAY", [])) + list(getattr(series, "DISPLAY", []))
    skip = set(getattr(sc, "NO_CAPTION", ()))
    caps = caption_events(f, pairs, skip, P["caption"]["limit"])          # burned in: lines already on screen are left out
    every = {(k, si) for k, l in enumerate(f.v["lines"]) for si in range(len(l["sentences"]))}
    # the subtitle track and .srt/.vtt carry every spoken word (accessibility), unless every line is on-screen type
    track = caps if every <= skip else caption_events(f, pairs, (), P["caption"]["limit"])
    proj = video / "hyperframes"
    (proj / "assets").mkdir(parents=True, exist_ok=True)
    (proj / "index.html").write_text(page(sc, P, f, bodies, caps, True), encoding="utf-8")
    (video / "build/clean.html").write_text(page(sc, P, f, bodies, caps, False), encoding="utf-8")   # see make.py render
    cues = {"total": f.total, "scenes": [{"n": k + 1, "start": f.S[k], "end": f.end(k)} for k in range(n)],
            "voice": [{"file": l["file"], "at": round(f.vo_start(k), 3), "dur": l["dur"]} for k, l in enumerate(voice["lines"])],
            "sfx": sorted(f.sfx, key=lambda x: x[1]), "keys": sorted(f.keys)}
    (video / "build/cues.json").write_text(json.dumps(cues, indent=1))
    (video / "build/captions.srt").write_text(srt(track), encoding="utf-8")
    (video / "build/captions.vtt").write_text(vtt(track), encoding="utf-8")
    longest = max((len(s) for _, _, s in caps), default=0)
    print(f"total {f.total} s; scenes start at {f.S}; {len(f.js)} timeline calls; {len(f.sfx)} effects; "
          f"{len(caps)} captions (longest {longest} characters)")
    return f, caps
