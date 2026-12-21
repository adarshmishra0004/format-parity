"""A video series: brand, page settings and the drawing vocabulary every episode shares.

The kit (filmkit.py, make.py) reads PAGE, DISPLAY, VOICE, GUARD and TOOLS from here; each scenes.py imports the
palette and the shared drawings. Edit the palette and AUTHOR first; keep the caption and watermark settings unless a
review says otherwise (their reasons are in the skill's references/craft.md).
"""
from filmkit import esc, g, r2, attrs, text  # noqa: F401  (re-exported for scenes.py)

# ---------------------------------------------------------------- who made it (the watermark and the end-card credit)
AUTHOR = "__AUTHOR__"

# ---------------------------------------------------------------- palette and type (a light, editorial default)
BG, PANEL, INK, MUTED, FAINT, LINE, RULE = "#fbfaf7", "#ffffff", "#1c1e23", "#5b626d", "#8a9099", "#e4e0d7", "#cbc5b9"
ACCENT, ACCENT2, BAND, CODE = "#1d6fd8", "#e8710a", "#e5e7eb", "#f2efe8"   # accents: fills and strokes; text only if 4.5:1
SERIF = "'Iowan Old Style', Charter, Georgia, serif"
SANS = "-apple-system, 'SF Pro Text', 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, monospace"

# ---------------------------------------------------------------- page: captions and watermark
# Captions sit in the bottom 17% band that every scene keeps empty, set like the film (white panel, hairline, ink),
# one line of at most 56 characters. The watermark is the author's name, small and quiet, bottom right in the same
# band, centred on the caption line; the end card hands it over to a full credit (series.credit + fade "#wm").
PAGE = {
    "bg": BG,
    "caption": {"limit": 56, "bottom": 56, "max_width": 1240, "padding": "13px 30px 15px", "radius": 10,
                "bg": "rgba(255, 255, 255, 0.94)", "border": f"1.5px solid {LINE}", "color": INK,
                "font": "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Helvetica Neue', Arial, sans-serif",
                "size": 38, "weight": 500, "line_height": 1.3, "letter_spacing": "0.005em"},
    "watermark": {"text": AUTHOR, "font": SERIF, "size": 26, "style": "italic", "color": "#7d838c",   # 3.7:1, large text
                  "rule": RULE, "rule_width": 28, "gap": 12, "right": 96, "bottom": 83},
}

# What the narrator says -> what the captions show, for every episode (spelled-out names, amounts)
DISPLAY = []

# ---------------------------------------------------------------- tools and the heavy-work guard
VOICE = {"voice": "af_heart", "speed": 0.9}      # Kokoro draft voice
TOOLS = {
    "python": "~/.cache/samebits-video/venv/bin/python",
    "hyperframes": "~/.cache/samebits-video/hf/node_modules/.bin/hyperframes",
    "gsap": "~/.cache/samebits-video/hf/node_modules/hyperframes/dist/vendor/npm/gsap@3.14.2/dist/gsap.min.js",
    "models": "~/.cache/samebits-video/models",
}
# Command-line pattern of processes that must run alone (benchmarks, experiments). Voice, checks, renders and frame
# grabs refuse to start while one is alive. Empty: no guard.
GUARD = ""


# ---------------------------------------------------------------- shared drawings
def kicker(x, y, s, fill=MUTED, anchor="start", size=28):
    """Small uppercase label above a title (28 px is the floor a phone can read)."""
    return text(x, y, s.upper(), size, SANS, fill, anchor, 600, 'letter-spacing="3"')


def pill(pid, cx, cy, label, w, size=30, stroke=RULE, hidden=True):
    op = 'opacity="0"' if hidden else ""
    return g(pid, f'<rect id="{pid}-r" x="{cx - w / 2}" y="{cy - 32}" width="{w}" height="64" rx="32" fill="{PANEL}" stroke="{stroke}" stroke-width="2"/>'
             + text(cx, cy + size * 0.36, label, size, SANS, INK, "middle", 500), op)


def check(pid, x, y, sw=6, color=INK):
    return (f'<path id="{pid}" d="M{x} {y} l14 14 l28 -30" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def credit(pid, cx, y, size=30):
    """The end-card credit line (the corner watermark fades out as this comes in)."""
    return g(pid, text(cx, y, f"By {AUTHOR}", size, SANS, MUTED, "middle", 500), 'opacity="0"')
