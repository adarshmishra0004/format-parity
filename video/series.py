"""The Format Parity video series: brand, page settings and the drawing vocabulary every episode shares.

Colour values come from site/publication/assets/style.css (brand.md has the rules). The kit (kit/filmkit.py) reads
PAGE, DISPLAY, VOICE, GUARD and TOOLS from here; scenes.py files import the palette and the shared drawings.
"""
from filmkit import esc, g, r2, attrs, text  # noqa: F401  (re-exported for scenes.py)

# ---------------------------------------------------------------- who made it
AUTHOR = "Adarsh Mishra"        # PREREGISTRATION.md author line; the user asked for it as the watermark (2026-12-11)

# ---------------------------------------------------------------- palette and type (light theme)
BG, PANEL, INK, MUTED, FAINT, LINE, RULE = "#fbfaf7", "#ffffff", "#1c1e23", "#5b626d", "#8a9099", "#e4e0d7", "#cbc5b9"
GGUF, MLX, REF, BAND, CODE = "#1d6fd8", "#e8710a", "#6b7280", "#e5e7eb", "#f2efe8"
SERIF = "'Iowan Old Style', Charter, Georgia, serif"
SANS = "-apple-system, 'SF Pro Text', 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, monospace"

# ---------------------------------------------------------------- page: captions and watermark
# Captions sit in the bottom 17% band that every scene keeps empty, so they never cover a diagram. They are set
# like the rest of the film (a white panel, a 1.5 px hairline, ink text) instead of a dark TV box, and stay one
# line of at most 56 characters, broken at commas and kept up long enough to read. The watermark is the author's name, small and quiet, in the same band at the
# bottom right, centred on the caption line; the end card hands it over to a full credit.
PAGE = {
    "bg": BG,
    "caption": {"limit": 56, "bottom": 56, "max_width": 1240, "padding": "13px 30px 15px", "radius": 10,
                "bg": "rgba(255, 255, 255, 0.94)", "border": f"1.5px solid {LINE}", "color": INK,
                "font": "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Helvetica Neue', Arial, sans-serif",
                "size": 38, "weight": 500, "line_height": 1.3, "letter_spacing": "0.005em"},
    "watermark": {"text": AUTHOR, "font": SERIF, "size": 26, "style": "italic", "color": "#7d838c",   # 3.7:1, large text
                  "rule": RULE, "rule_width": 28, "gap": 12, "right": 96, "bottom": 83},
}

# What the narrator says -> what the captions show, for every episode
DISPLAY = [("G-G-U-F", "GGUF"), ("M-L-X", "MLX"), ("format parity verify", "formatparity verify")]

# ---------------------------------------------------------------- tools and the heavy-work guard
VOICE = {"voice": "af_heart", "speed": 0.9}      # draft voice (Kokoro); the final voice is still the user's call
TOOLS = {
    "python": "~/.cache/samebits-video/venv/bin/python",
    "hyperframes": "~/.cache/samebits-video/hf/node_modules/.bin/hyperframes",
    "gsap": "~/.cache/samebits-video/hf/node_modules/hyperframes/dist/vendor/npm/gsap@3.14.2/dist/gsap.min.js",
    "models": "~/.cache/samebits-video/models",
}
# Voice, checks, renders and frame grabs refuse to start while a process matches GUARD (full command lines).
# 2026-12-11: the user decided video work may run alongside study runs, so the study pattern is kept here, off.
# STUDY_GUARD = r"(/Format Parity|Format Parity\.cli) run |llama-server|mlx_lm|samebits-proxy|Format Parity\.artifacts"
GUARD = ""

# ---------------------------------------------------------------- the study's recipes (configs/grid.yaml)
GGUF_RECIPES = ["BF16", "Q8_0", "Q6_K", "Q5_K_M", "Q4_K_M", "Q4_K_M-imat", "IQ4_XS-imat", "Q3_K_M-imat"]
MLX_RECIPES = ["bf16", "8bit", "6bit", "5bit", "4bit-gs64", "4bit-gs32", "mixed_4_6", "dwq-4bit-gs32", "mxfp4", "3bit-gs64",
               "4bit-gs64-fp32head"]


# ---------------------------------------------------------------- shared drawings
def kicker(x, y, s, fill=MUTED, anchor="start", size=28):
    """Small uppercase label above a title (28 px is the floor a phone can read)."""
    return text(x, y, s.upper(), size, SANS, fill, anchor, 600, 'letter-spacing="3"')


def tag(cx, cy, fmt, w=170, h=60, size=32):
    """The GGUF or MLX tag: blue with white text, or orange with ink text. Always the same size for both."""
    fill, color = (GGUF, "#ffffff") if fmt == "GGUF" else (MLX, INK)
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{fill}"/>'
            + text(cx, cy + size * 0.36, fmt, size, SANS, color, "middle", 700, 'letter-spacing="2"'))


def tag_g(pid, cx, cy, fmt, w=170, h=60, size=32, hidden=True):
    op = ' opacity="0"' if hidden else ""
    return f'<g id="{pid}"{op}>{tag(cx, cy, fmt, w, h, size)}</g>'


def sc_geom(cx, cy, w, h):
    """The suitcase (a packed model) as attribute sets for its four parts, so it can morph with Film.morph_to."""
    x, y = cx - w / 2, cy - h / 2
    hw, hh = w * 0.28, h * 0.16
    return {"handle": {"x": r2(x + (w - hw) / 2), "y": r2(y - hh), "width": r2(hw), "height": r2(hh + 8), "rx": r2(hh / 2)},
            "body": {"x": r2(x), "y": r2(y), "width": r2(w), "height": r2(h), "rx": r2(min(w, h) * 0.09)},
            "s1": {"x1": r2(x + w * 0.22), "y1": r2(y), "x2": r2(x + w * 0.22), "y2": r2(y + h)},
            "s2": {"x1": r2(x + w * 0.78), "y1": r2(y), "x2": r2(x + w * 0.78), "y2": r2(y + h)}}


def sc_svg(pid, geom, stroke=INK, sw=4, fill=PANEL, dash="", hidden_parts=()):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    op = lambda p: ' opacity="0"' if p in hidden_parts else ""
    return (f'<g id="{pid}">'
            f'<rect id="{pid}-handle" {attrs(geom["handle"])} fill="none" stroke="{stroke}" stroke-width="{sw}"{da}{op("handle")}/>'
            f'<rect id="{pid}-body" {attrs(geom["body"])} fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}{op("body")}/>'
            f'<line id="{pid}-s1" {attrs(geom["s1"])} stroke="{stroke}" stroke-width="{r2(sw * 0.6)}"{da}{op("s1")}/>'
            f'<line id="{pid}-s2" {attrs(geom["s2"])} stroke="{stroke}" stroke-width="{r2(sw * 0.6)}"{da}{op("s2")}/>'
            "</g>")


def dots(pid, cx, cy, w, h):
    """The same AI inside: an identical dot pattern for a suitcase."""
    x, y = cx - w / 2, cy - h / 2
    out = [f'<g id="{pid}">']
    for i in range(4):
        for j in range(2):
            out.append(f'<circle class="{pid}-d" cx="{r2(x + w * (0.34 + i * 0.105))}" cy="{r2(y + h * (0.36 + j * 0.3))}" '
                       f'r="{r2(min(w, h) * 0.035)}" fill="{FAINT}" opacity="0"/>')
    return "".join(out) + "</g>"


def agent(pid, cx, cy, color):
    """An agent: a rounded card with three bullet lines, its outline in the format's colour."""
    return g(pid, f'<rect x="{cx - 64}" y="{cy - 64}" width="128" height="128" rx="30" fill="{PANEL}" stroke="{color}" stroke-width="6"/>'
             + "".join(f'<circle cx="{cx - 30}" cy="{cy - 28 + k * 28}" r="6" fill="{color}"/>'
                       f'<line x1="{cx - 12}" y1="{cy - 28 + k * 28}" x2="{cx + 36}" y2="{cy - 28 + k * 28}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
                       for k in range(3)), 'opacity="0"')


def tool_icon(kind, cx, cy, stroke=INK):
    """Line icons for tools: search, form, ticket, calendar."""
    if kind == "search":
        return (f'<circle cx="{cx - 12}" cy="{cy - 12}" r="44" fill="none" stroke="{stroke}" stroke-width="5"/>'
                f'<line x1="{cx + 20}" y1="{cy + 20}" x2="{cx + 58}" y2="{cy + 58}" stroke="{stroke}" stroke-width="7" stroke-linecap="round"/>')
    if kind == "form":
        return (f'<rect x="{cx - 56}" y="{cy - 64}" width="112" height="128" rx="8" fill="none" stroke="{stroke}" stroke-width="5"/>'
                + "".join(f'<line x1="{cx - 34}" y1="{cy - 30 + k * 30}" x2="{cx + 34}" y2="{cy - 30 + k * 30}" stroke="{stroke}" stroke-width="4"/>' for k in range(3)))
    if kind == "calendar":
        return (f'<rect x="{cx - 62}" y="{cy - 52}" width="124" height="112" rx="10" fill="none" stroke="{stroke}" stroke-width="5"/>'
                f'<line x1="{cx - 62}" y1="{cy - 20}" x2="{cx + 62}" y2="{cy - 20}" stroke="{stroke}" stroke-width="4"/>'
                f'<line x1="{cx - 30}" y1="{cy - 66}" x2="{cx - 30}" y2="{cy - 40}" stroke="{stroke}" stroke-width="5" stroke-linecap="round"/>'
                f'<line x1="{cx + 30}" y1="{cy - 66}" x2="{cx + 30}" y2="{cy - 40}" stroke="{stroke}" stroke-width="5" stroke-linecap="round"/>'
                + "".join(f'<rect x="{cx - 40 + c * 30}" y="{cy - 4 + r * 26}" width="18" height="14" rx="3" fill="{stroke}" opacity="0.55"/>'
                          for r in range(2) for c in range(3)))
    return (f'<path d="M{cx - 90} {cy - 46} h180 v30 a16 16 0 0 0 0 32 v30 h-180 v-30 a16 16 0 0 0 0 -32 Z" fill="none" stroke="{stroke}" stroke-width="5"/>'
            f'<line x1="{cx + 30}" y1="{cy - 40}" x2="{cx + 30}" y2="{cy + 40}" stroke="{stroke}" stroke-width="3" stroke-dasharray="6 6"/>')


def credit(pid, cx, y, size=30):
    """The end-card credit line (the corner watermark fades out as this comes in)."""
    return g(pid, text(cx, y, f"A study by {AUTHOR}", size, SANS, MUTED, "middle", 500), 'opacity="0"')


# ---------------------------------------------------------------- shared drawings added for E6 to E8 and the Start here films
import math  # noqa: E402

ENGINE_NAME = {"GGUF": "llama.cpp", "MLX": "MLX"}


def tw(s, size, fam=SANS):
    """Rough text width, for laying out chips."""
    return len(s) * size * (0.6 if fam == MONO else 0.52)


def arrow(x1, y1, x2, y2, stroke=INK, sw=3, head=14):
    """A straight arrow from (x1, y1) to (x2, y2)."""
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.5), y2 - head * math.sin(a - 0.5))
    p2 = (x2 - head * math.cos(a + 0.5), y2 - head * math.sin(a + 0.5))
    return (f'<line x1="{x1}" y1="{y1}" x2="{r2(x2 - 4 * math.cos(a))}" y2="{r2(y2 - 4 * math.sin(a))}" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linecap="round"/>'
            f'<path d="M{r2(p1[0])} {r2(p1[1])} L{x2} {y2} L{r2(p2[0])} {r2(p2[1])}" fill="none" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')


def label_box(pid, x, y, w, h, title, sub="", tsize=44, stroke=INK, sw=3, hidden=True):
    """A panel with a serif title and, under it, an optional small muted line."""
    cy = y + h / 2
    body = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{PANEL}" stroke="{stroke}" stroke-width="{sw}"/>'
            + (text(x + w / 2, cy + (tsize * 0.36 if not sub else -6), title, tsize, SERIF, INK, "middle") if title else ""))
    if sub:
        body += text(x + w / 2, cy + 40, sub, 28, SANS, MUTED, "middle", 500)
    return g(pid, body, 'opacity="0"' if hidden else "")


def code_chip(pid, x, cy, w, s, size=30, fam=SANS, h=64, hidden=True, weight=400):
    """A chip on the code-panel colour, holding one short label."""
    return g(pid, f'<rect x="{x}" y="{cy - h / 2}" width="{w}" height="{h}" rx="12" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
             + text(x + w / 2, cy + size * 0.36, s, size, fam, INK, "middle", weight), 'opacity="0"' if hidden else "")


def check_mark(cx, cy, r=22, fill=INK):
    """A filled round tick (ink: a check passed, never a format winning)."""
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>'
            f'<path d="M{r2(cx - r * 0.45)} {r2(cy + r * 0.02)} L{r2(cx - r * 0.1)} {r2(cy + r * 0.38)} L{r2(cx + r * 0.5)} {r2(cy - r * 0.35)}" '
            f'fill="none" stroke="#ffffff" stroke-width="{r2(r * 0.2)}" stroke-linecap="round" stroke-linejoin="round"/>')


def engine_card(pid, x, y, w, h, fmt, left=False, hidden=True):
    """An engine: its format tag and, under it, the engine's name. Both engines are always drawn at the same size."""
    cx = x + (110 if left else w / 2)
    body = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
            + tag(cx, y + h / 2 - 20, fmt, 150, 52, 28)
            + text(cx, y + h / 2 + 42, ENGINE_NAME[fmt], 28, SANS, MUTED, "middle", 500))
    return g(pid, body, 'opacity="0"' if hidden else "")


def end_card(f, i, p, episode, t):
    """The series end card from time t: logo, series line, rule and credit; the corner watermark hands over."""
    f.appear(f"#{p}-logo", t, 0.8, 24)
    f.sound("logo", t, 1.0)
    f.appear(f"#{p}-series", t + 0.4, 0.6, 12)
    f.draw(f"#{p}-rule", t + 0.6, 0.6)
    f.fade_out("#wm", t + 0.6, 0.6)
    f.appear(f"#{p}-credit", t + 0.8, 0.6, 8)


def end_card_svg(p, series_line):
    return (g(f"{p}-logo", text(960, 404, "Format Parity", 124, SERIF, INK, "middle"), 'opacity="0"')
            + g(f"{p}-series", text(960, 470, series_line, 40, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"')
            + f'<line id="{p}-rule" x1="790" y1="530" x2="1130" y2="530" stroke="{RULE}" stroke-width="2"/>'
            + credit(f"{p}-credit", 960, 790))
