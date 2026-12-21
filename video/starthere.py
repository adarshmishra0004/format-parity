"""Drawings shared by the two Start here films (start-here-impact, start-here-technical).

Both films are long summaries, so each scene carries a row of chapter dots at the top: the scene seams are fades, and
the dots, drawn in the same place in every scene, read as one progress line whose current dot moves on.
"""
from filmkit import g, r2, text
from series import (BAND, FAINT, INK, MUTED, PANEL, RULE, SANS, SERIF, MONO, arrow, engine_card, kicker, label_box, tag)


def rail(p, n, k, y=56, gap=30):
    """n chapter dots, the k-th current (larger), the ones before it filled, the ones after it pale."""
    x0 = 960 - (n - 1) * gap / 2
    out = []
    for j in range(n):
        x = r2(x0 + j * gap)
        if j == k:
            out.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>')
        else:
            out.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{INK if j < k else RULE}"/>')
    return g(f"{p}-rail", "".join(out))


def flight_card(pid, x, y, code, when, price, w=520, h=170, hidden=True):
    """A search result: flight code, departure time and price (the parity fixture's two flights)."""
    body = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
            + f'<path d="M{x + 40} {y + 62} l46 -14 l10 -18 l8 2 l-4 20 l22 -6 l8 -12 l6 2 l-2 14 l-2 6 l-90 30 z" fill="{INK}"/>'
            + text(x + 150, y + 74, code, 34, MONO, INK, "start", 700)
            + text(x + 150, y + 124, f"departs {when}", 28, SANS, MUTED, "start", 500)
            + text(x + w - 36, y + 104, price, 56, SERIF, INK, "end"))
    return g(pid, body, 'opacity="0"' if hidden else "")


def laptop(cx, cy, w=560, stroke=INK):
    h = w * 0.6
    return (f'<rect x="{r2(cx - w / 2)}" y="{r2(cy - h)}" width="{w}" height="{r2(h)}" rx="18" fill="{PANEL}" stroke="{stroke}" stroke-width="6"/>'
            f'<path d="M{r2(cx - w / 2 - 50)} {cy + 8} h{w + 100} l-30 34 h{-(w + 40)} z" fill="{PANEL}" stroke="{stroke}" stroke-width="6" stroke-linejoin="round"/>')


def cloud(cx, cy, crossed=True):
    body = (f'<path d="M{cx - 60} {cy + 30} a34 34 0 0 1 6 -66 a46 46 0 0 1 86 -6 a32 32 0 0 1 30 72 z" fill="{PANEL}" '
            f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    if crossed:
        body += f'<line x1="{cx - 74}" y1="{cy + 52}" x2="{cx + 78}" y2="{cy - 70}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    return body


def paper(cx, cy):
    """The theory paper (as in E5)."""
    x, y = cx - 100, cy - 125
    rows = "".join(f'<rect x="{x + 28}" y="{y + 70 + k * 52}" width="24" height="24" rx="4" fill="none" stroke="{INK}" stroke-width="3"/>'
                   f'<line x1="{x + 68}" y1="{y + 82 + k * 52}" x2="{x + 172}" y2="{y + 82 + k * 52}" stroke="{MUTED}" stroke-width="6" stroke-linecap="round"/>'
                   for k in range(3))
    return (f'<rect x="{x}" y="{y}" width="200" height="250" rx="12" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
            f'<line x1="{x + 28}" y1="{y + 38}" x2="{x + 120}" y2="{y + 38}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' + rows)


def wheel(cx, cy):
    """The real drive (as in E5)."""
    r = 105
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="12"/>'
            f'<circle cx="{cx}" cy="{cy}" r="28" fill="{INK}"/>'
            f'<line x1="{cx - r}" y1="{cy - 6}" x2="{cx + r}" y2="{cy - 6}" stroke="{INK}" stroke-width="12"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy + r}" stroke="{INK}" stroke-width="12"/>')


def sign(cx, cy):
    """The long trip whose directions change (as in E5)."""
    pts = [(-72, -70), (-30, -100), (-30, -83), (72, -83), (72, -57), (-30, -57), (-30, -40)]
    return (f'<line x1="{cx}" y1="{cy - 30}" x2="{cx}" y2="{cy + 125}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="{cx - 112}" y="{cy - 118}" width="224" height="96" rx="12" fill="{PANEL}" stroke="{INK}" stroke-width="5"/>'
            f'<polygon points="{" ".join(f"{cx - x},{cy + y}" for x, y in pts)}" fill="{INK}"/>')


ICON = {"paper": paper, "wheel": wheel, "sign": sign}


def icon(kind, x, y, s=0.5):
    return f'<g transform="translate({x} {y}) scale({s})">{ICON[kind](0, 0)}</g>'


def coin(cx, cy, s, r=34):
    filled = s == "H"
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK if filled else PANEL}" stroke="{INK}" stroke-width="4"/>'
            + text(cx, r2(cy + r * 0.34), s, round(r * 0.95), SERIF, "#ffffff" if filled else INK, "middle", 600))


def band_axis(p, y=520, x0=300, x1=1620, band=(760, 1160)):
    """A difference axis with zero in the middle and the noise band around it (as in E7)."""
    zero = (x0 + x1) / 2
    return (f'<rect id="{p}-band" x="{band[0]}" y="{y - 90}" width="{band[1] - band[0]}" height="180" rx="10" fill="{BAND}"/>'
            f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{zero}" y1="{y - 20}" x2="{zero}" y2="{y + 20}" stroke="{INK}" stroke-width="4"/>'
            + text(zero, y + 60, "0 · no difference", 28, SANS, MUTED, "middle", 500)
            + kicker(zero, y - 112, "Noise floor", INK, "middle"))


def fair_picture(p, y=430, sub=True):
    """E6's key picture, smaller: request -> proxy -> the two engines -> one checker -> verdict.
    Returns the markup and the ids in the order they should appear."""
    parts = [(f"{p}-req", f'<rect x="130" y="{y - 40}" width="230" height="80" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
              + text(245, y + 11, "Request", 32, SANS, INK, "middle", 600)),
             (f"{p}-a0", arrow(370, y, 448, y)),
             (f"{p}-proxy", None),
             (f"{p}-a1", arrow(730, y - 25, 818, y - 110) + arrow(730, y + 25, 818, y + 110)),
             (f"{p}-eng", None),
             (f"{p}-a2", arrow(1120, y - 110, 1208, y - 25) + arrow(1120, y + 110, 1208, y + 25)),
             (f"{p}-check", None),
             (f"{p}-a3", arrow(1490, y, 1558, y)),
             (f"{p}-verdict", f'<rect x="1570" y="{y - 40}" width="220" height="80" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
              + text(1680, y + 11, "Verdict", 32, SANS, INK, "middle", 600))]
    out = []
    for pid, body in parts:
        if pid.endswith("-proxy"):
            out.append(label_box(pid, 460, y - 80, 260, 160, "Proxy", "same pieces in" if sub else ""))
        elif pid.endswith("-eng"):
            out.append(g(pid, engine_card(f"{pid}-g", 830, y - 175, 280, 130, "GGUF", hidden=False)
                         + engine_card(f"{pid}-m", 830, y + 45, 280, 130, "MLX", hidden=False), 'opacity="0"'))
        elif pid.endswith("-check"):
            out.append(label_box(pid, 1220, y - 80, 260, 160, "Checker", "one referee" if sub else ""))
        else:
            out.append(g(pid, body, 'opacity="0"'))
    return "".join(out), [pid for pid, _ in parts]


def squares(cls, x, cy, n, filled, size=40, gap=10):
    """A row of n squares, the first `filled` solid ink: one per test prompt."""
    return "".join(f'<rect class="{cls}" x="{x + k * (size + gap)}" y="{cy - size / 2}" width="{size}" height="{size}" rx="6" '
                   + (f'fill="{INK}"' if k < filled else f'fill="{PANEL}" stroke="{INK}" stroke-width="3"') + ' opacity="0"/>'
                   for k in range(n))


def seal(cx, cy, r=28):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 9}" fill="none" stroke="#ffffff" stroke-width="2.5"/>')


def envelope(x, y, w=240, h=150, sw=4):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{PANEL}" stroke="{INK}" stroke-width="{sw}"/>'
            f'<path d="M{x} {y + 4} L{x + w / 2} {y + h * 0.52} L{x + w} {y + 4}" fill="none" stroke="{INK}" '
            f'stroke-width="{sw}" stroke-linejoin="round"/>')


def receipts(cx, cy):
    """Three receipts joined by short links: a run sealed as it happens."""
    out = "".join(f'<rect x="{cx - 150 + j * 110}" y="{cy - 60}" width="80" height="120" rx="8" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                  + "".join(f'<line x1="{cx - 136 + j * 110}" y1="{cy - 30 + k * 26}" x2="{cx - 84 + j * 110}" y2="{cy - 30 + k * 26}" '
                            f'stroke="{RULE}" stroke-width="7" stroke-linecap="round"/>' for k in range(3))
                  for j in range(3))
    return out + "".join(f'<line x1="{cx - 70 + j * 110}" y1="{cy}" x2="{cx - 40 + j * 110}" y2="{cy}" stroke="{INK}" stroke-width="4"/>'
                         for j in range(2))


def terminal(cx, cy, w=340, h=140):
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="12" fill="{INK}"/>'
            + text(cx - w / 2 + 30, cy - 14, "$ formatparity verify", 28, MONO, "#ffffff", "start", 600)
            + text(cx - w / 2 + 30, cy + 38, "VERIFIED", 28, MONO, "#ffffff", "start", 700))


def end_logo(p, line):
    return (g(f"{p}-logo", text(960, 404, "Format Parity", 124, SERIF, INK, "middle"), 'opacity="0"')
            + g(f"{p}-series", text(960, 470, line, 40, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"')
            + f'<line id="{p}-rule" x1="790" y1="530" x2="1130" y2="530" stroke="{RULE}" stroke-width="2"/>')


FAINT_ = FAINT
TAGS = tag
