"""E2, "What is quantization?": eight scenes, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I ../kit/make.py e2-quantization video   (or any other step; see kit/make.py)
The key picture (plan doc, E2): numbers round in place, and each weight shrinks from 16 bits to about 5.
Every number on screen is in claims-register.csv (C019 onward). Sizes are said so they hold for GGUF and MLX alike.
No study result appears or is hinted at.
"""
import math
import random
import struct

from filmkit import g, say_words, text, words_text
from series import (BG, CODE, FAINT, GGUF, INK, MLX, MONO, MUTED, PANEL, RULE, SANS, SERIF, credit, dots,
                    kicker, sc_geom, sc_svg, tag_g)

TITLE = "Format Parity · Terms made simple · E2 · What is quantization?"

LEAD = [0.7, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6]        # scene start -> narration start
TAIL = [1.1, 1.4, 1.6, 1.5, 2.8, 1.7, 1.7, 4.6]        # narration end -> next scene (scene 5 holds; scene 8 is the end card)
SEAM = ["cut", "slide", "slide", "slide", "slide", "slide", "slide", "slide"]
HOLD = {4}                                              # the key picture lands on a still frame
NO_CAPTION = {(0, 0), (0, 1), (7, 1)}                   # these sentences are on screen as headlines
DISPLAY = [("eight and a half gigabytes", "8.5 GB"), ("three gigabytes", "3 GB"), ("more than four billion", "more than 4 billion")]


# ---------------------------------------------------------------- helpers
def pill(pid, cx, cy, label, w, size=30, stroke=RULE, hidden=True, weight=500):
    op = 'opacity="0"' if hidden else ""
    return g(pid, f'<rect id="{pid}-r" x="{cx - w / 2}" y="{cy - 32}" width="{w}" height="64" rx="32" fill="{PANEL}" stroke="{stroke}" stroke-width="2"/>'
             + text(cx, cy + size * 0.36, label, size, SANS, INK, "middle", weight), op)


def check(pid, x, y, sw=5, color=INK):
    return f'<path id="{pid}" d="M{x} {y} l12 12 l24 -26" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def bf16_bits(x):
    """The 16 bits a BF16 file stores for x (round to nearest even, as the converters do)."""
    b = struct.unpack(">I", struct.pack(">f", x))[0]
    return format(((b + 0x7FFF + ((b >> 16) & 1)) >> 16) & 0xFFFF, "016b")


WEIGHT = 0.0273
BITS = bf16_bits(WEIGHT)                                # "0011110011100000" (claims-register C021)
assert BITS == "0011110011100000"


# ---------------------------------------------------------------- 1 · the question
def scene1(f):
    i, S = 0, f.S[0]
    q, sub = "What is quantization?", "And how does a big AI fit on a laptop?"
    b = [g("s1-kicker", kicker(960, 330, "Terms made simple · Episode 2", MUTED, "middle"), 'opacity="0"'),
         words_text("s1-q", 960, 486, q, 112, SERIF, INK),
         words_text("s1-sub", 960, 584, sub, 44, SANS, MUTED),
         f'<line id="s1-rule" x1="810" y1="652" x2="1110" y2="652" stroke="{RULE}" stroke-width="2"/>']
    f.appear("#s1-kicker", S + 0.1, 0.5, 12)
    f.sound("rise", S + 0.05, 0.6)
    say_words(f, i, 0, "s1-q", q)
    f.sound("glow", f.cue(i, "What"), 0.5)
    say_words(f, i, 1, "s1-sub", sub)
    f.draw("#s1-rule", f.vo_end(i) - 0.3, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 2 · made of numbers: weights, billions of them
GRID_C, GRID_R = 6, 5


def grid_values():
    rnd = random.Random(2)
    vals = [f"{rnd.gauss(0, 0.7):.4f}" for _ in range(GRID_C * GRID_R)]
    vals[2 * GRID_C + 2] = f"{WEIGHT:.4f}"              # the weight scene 3 picks up
    return vals


def scene2(f):
    i, S = 1, f.S[1]
    vals = grid_values()
    cells = []
    for k, v in enumerate(vals):
        r, c = divmod(k, GRID_C)
        x, y = 960 + (c - 2.5) * 200, 262 + r * 80
        cells.append(text(x, y, v, 34, MONO, INK, "middle", 400, f'id="s2-n{k}" opacity="0"'))
    dots_ = []
    for r in range(24):                                   # the zoom-out: every number becomes a dot
        for c in range(64):
            dots_.append(f'<circle class="s2-dot" cx="{400 + c * 17.6:.1f}" cy="{216 + r * 16.4:.1f}" r="3.2" fill="{FAINT}" opacity="0"/>')
    b = [g("s2-nums", "".join(cells)),
         g("s2-dots", "".join(dots_)),
         pill("s2-chip", 960, 690, "Each number is a weight", 460),
         g("s2-big", text(960, 716, "More than 4 billion weights", 60, SERIF, INK, "middle"), 'opacity="0"'),
         g("s2-k", kicker(960, 784, "Qwen3.5 4B · one model in our study", MUTED, "middle"), 'opacity="0"')]

    order = list(range(len(vals)))
    random.Random(5).shuffle(order)
    c = f.cue(i, "made of numbers")
    f.sound("rise", c - 0.2, 0.5)
    for n, k in enumerate(order):
        f.fromTo(f"#s2-n{k}", {"opacity": 0, "y": 10},
                 {"opacity": 1, "y": 0, "duration": 0.35, "ease": "power2.out"}, c - 0.1 + n * 0.035)
        if n % 5 == 0:
            f.sound("tick", c - 0.1 + n * 0.035, 0.35)
    c = f.cue(i, "called weights")
    f.pop("#s2-chip", c, 0.45, 0.85)
    f.sound("pop", c, 0.7)
    c = f.cue(i, "more than four billion")
    f.fromTo("#s2-nums", {"opacity": 1, "scale": 1, "transformOrigin": "50% 50%"},
             {"opacity": 0, "scale": 0.35, "duration": 0.9, "ease": "power2.inOut"}, c - 0.5)
    f.fromTo(".s2-dot", {"opacity": 0}, {"opacity": 1, "duration": 0.3, "ease": "power1.out",
                                           "stagger": {"each": 0.0009, "from": "center", "grid": [24, 64]}}, c - 0.2)
    f.sound("whoosh", c - 0.4, 0.8)
    f.fade_out("#s2-chip", c - 0.3, 0.3)
    f.appear("#s2-big", c + 0.2, 0.6, 16)
    f.appear("#s2-k", c + 0.5, 0.5, 10)
    f.sound("glow", c + 0.2, 0.7)
    return "".join(b)


# ---------------------------------------------------------------- 3 · sixteen bits each, and the file it makes
TX0, TSTEP = 288, 84                                    # the 16 switches: x of the first, step


def toggle(k, bit):
    x = TX0 + k * TSTEP
    return (g(f"s3-t{k}", f'<rect id="s3-tr{k}" x="{x}" y="422" width="64" height="36" rx="18" fill="{PANEL}" stroke="{FAINT}" stroke-width="2.5"/>'
              f'<circle id="s3-tk{k}" cx="{x + 18}" cy="440" r="11" fill="{FAINT}"/>', 'opacity="0"')
            + text(x + 32, 512, bit, 30, MONO, MUTED, "middle", 500, f'id="s3-d{k}" opacity="0"'))


def scene3(f):
    i, S = 2, f.S[2]
    b = [g("s3-head", kicker(960, 214, "One weight", MUTED, "middle")
           + text(960, 330, f"{WEIGHT:.4f}", 96, MONO, INK, "middle", 500), 'opacity="0"')]
    b += [toggle(k, bit) for k, bit in enumerate(BITS)]
    b.append(g("s3-16", kicker(960, 572, "16 bits · 16 on-off switches", INK, "middle"), 'opacity="0"'))
    b.append(g("s3-file", text(TX0, 664, "The whole model, full size", 30, SANS, MUTED)
               + f'<rect id="s3-bar" x="{TX0}" y="690" width="1000" height="76" rx="10" fill="{CODE}" stroke="{INK}" stroke-width="3"/>'
               + text(TX0 + 1030, 744, "about 8.5 GB", 48, SERIF, INK), 'opacity="0"'))

    f.appear("#s3-head", S + 0.1, 0.55, 24)
    f.sound("rise", S + 0.1, 0.5)
    c = f.cue(i, "16 bits")
    for k in range(16):
        f.pop(f"#s3-t{k}", c + k * 0.035, 0.35, 0.6)
    f.sound("land", c + 0.1, 0.5)
    c = f.cue(i, "on-off switches")
    ons = [k for k, bit in enumerate(BITS) if bit == "1"]
    for n, k in enumerate(range(16)):
        t = c - 0.15 + n * 0.05
        f.fade_in(f"#s3-d{k}", t, 0.25)
        if k in ons:
            x = TX0 + k * TSTEP
            f.fromTo(f"#s3-tr{k}", {"fill": PANEL, "stroke": FAINT}, {"fill": INK, "stroke": INK, "duration": 0.18}, t)
            f.fromTo(f"#s3-tk{k}", {"attr": {"cx": x + 18}, "fill": FAINT}, {"attr": {"cx": x + 46}, "fill": PANEL, "duration": 0.18, "ease": "power2.out"}, t)
            f.sound("click", t, 0.5)
    f.appear("#s3-16", c + 0.6, 0.45, 10)
    c = f.cue(i, "All together")
    f.appear("#s3-file", c, 0.5, 16)
    f.fromTo("#s3-bar", {"attr": {"width": 0}}, {"attr": {"width": 1000}, "duration": 1.4, "ease": "power2.inOut"}, c + 0.1)
    f.sound("drag", c + 0.1, 0.6)
    f.sound("land", f.cue(i, "eight and a half"), 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 4 · quantization means rounding: a price tag
def scene4(f):
    i, S = 3, f.S[3]
    tag = (f'<path d="M300 330 H1060 V610 H300 L230 470 Z" fill="{PANEL}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
           f'<circle cx="300" cy="470" r="15" fill="{BG}" stroke="{INK}" stroke-width="3"/>')
    b = [g("s4-def", f'<rect x="690" y="168" width="540" height="72" rx="36" fill="{INK}"/>'
           + text(960, 216, "QUANTIZATION = ROUNDING", 30, SANS, "#ffffff", "middle", 700, 'letter-spacing="3"'), 'opacity="0"'),
         g("s4-tag", tag + kicker(340, 390, "Price"), 'opacity="0"'),
         text(690, 516, "₹199.99", 120, SANS, INK, "middle", 600, 'id="s4-a" opacity="0"'),
         text(690, 516, "₹200", 120, SANS, INK, "middle", 600, 'id="s4-b" opacity="0"'),
         g("s4-p1", f'<rect x="1180" y="340" width="480" height="72" rx="36" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>'
           + check("s4-c1", 1218, 376) + text(1440, 386, "Close enough", 32, SANS, INK, "middle", 600), 'opacity="0"'),
         g("s4-p2", f'<rect x="1180" y="456" width="480" height="72" rx="36" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + text(1420, 502, "7 characters → 4", 32, SANS, INK, "middle", 500), 'opacity="0"'),
         g("s4-k", kicker(1420, 584, "Shorter to write", MUTED, "middle"), 'opacity="0"')]

    c = f.cue(i, "Quantization means")
    f.pop("#s4-def", c, 0.45, 0.85)
    f.sound("pop", c, 0.7)
    f.appear("#s4-tag", f.cue(i, "rounding those numbers") - 0.1, 0.55, 30)   # the tag first, then its price
    f.sound("land", f.cue(i, "rounding those numbers"), 0.4)
    c = f.cue(i, "like a price")
    f.fromTo("#s4-a", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": 0.55, "ease": "power3.out"}, c - 0.1)
    f.sound("land", c, 0.5)
    c = f.cue(i, "becoming 200")
    f.to("#s4-a", {"opacity": 0, "y": -14, "duration": 0.22, "ease": "power1.in"}, c)
    f.fromTo("#s4-b", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0, "duration": 0.3, "ease": "power2.out"}, c + 0.18)
    f.sound("morph", c + 0.15, 0.8)
    c = f.cue(i, "Close enough")
    f.pop("#s4-p1", c, 0.45, 0.85)
    f.draw("#s4-c1", c + 0.25, 0.3, "power2.out")
    f.sound("success", c + 0.25, 0.7)
    c = f.cue(i, "shorter to write")
    f.pop("#s4-p2", c - 0.1, 0.45, 0.85)
    f.appear("#s4-k", c + 0.2, 0.4, 8)
    f.sound("pop", c - 0.1, 0.6)
    return "".join(b)



# ---------------------------------------------------------------- 5 · the key picture: round every weight (held)
NUMS = [("0.0273", "0.03"), ("-1.4062", "-1.41"), ("0.5871", "0.59"), ("-0.0918", "-0.09"), ("1.2207", "1.22")]
X0 = 520                                                 # left edge of the three rows
BAR_W, SMALL = 900, 0.32                                 # 16 bits -> about 5: under a third (2.65/8.43, 2.82/8.67)


def scene5(f):
    i, S = 4, f.S[4]
    b = [text(180, 312, "Each weight", 30, SANS, MUTED, extra='id="s5-l0" opacity="0"'),
         text(180, 492, "Bits per weight", 30, SANS, MUTED, extra='id="s5-l1" opacity="0"'),
         text(180, 672, "The whole file", 30, SANS, MUTED, extra='id="s5-l2" opacity="0"')]
    for k, (a, r) in enumerate(NUMS):
        cx = 600 + k * 184
        b.append(g(f"s5-n{k}", f'<rect x="{cx - 80}" y="264" width="160" height="72" rx="8" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
                   + text(cx, 312, a, 30, MONO, INK, "middle", 500, f'id="s5-a{k}"')
                   + text(cx, 312, r, 30, MONO, INK, "middle", 600, f'id="s5-r{k}" opacity="0"'),
                   'opacity="0" data-layout-allow-overlap'))   # each number cross-fades into its rounded value
    cells = "".join(f'<rect class="s5-c" id="s5-c{k}" x="{X0 + k * 56}" y="456" width="48" height="56" rx="6" '
                    f'fill="{INK if bit == "1" else PANEL}" stroke="{INK}" stroke-width="2"/>' for k, bit in enumerate(BITS))
    b.append(g("s5-cells", cells, 'opacity="0"'))
    b.append(text(X0 + 16 * 56 + 24, 498, "16 bits", 36, SANS, INK, "start", 600, 'id="s5-b16" opacity="0"'))
    b.append(text(X0 + 5 * 56 + 24, 498, "about 5 bits", 36, SANS, INK, "start", 600, 'id="s5-b5" opacity="0"'))
    b.append(g("s5-file", f'<rect id="s5-ghost" x="{X0}" y="634" width="{BAR_W}" height="76" rx="10" fill="none" stroke="{FAINT}" stroke-width="2.5" stroke-dasharray="10 8"/>'
               + f'<rect id="s5-bar" x="{X0}" y="634" width="{BAR_W}" height="76" rx="10" fill="{CODE}" stroke="{INK}" stroke-width="3"/>'
               + text(X0 + BAR_W + 24, 686, "about 8.5 GB", 36, SANS, MUTED, extra='id="s5-g8"'), 'opacity="0"'))
    b.append(text(X0 + BAR_W * SMALL + 24, 686, "under 3 GB", 40, SANS, INK, "start", 700, 'id="s5-g3" opacity="0"'))
    b.append(g("s5-same", kicker(X0 + BAR_W * SMALL + 24, 760, "The same model", INK), 'opacity="0"'))

    f.sound("rise", S + 0.1, 0.5)
    for k in range(3):
        f.fade_in(f"#s5-l{k}", S + 0.1 + k * 0.1, 0.4)
    for k in range(5):
        f.appear(f"#s5-n{k}", S + 0.15 + k * 0.06, 0.45, 16)
    f.fade_in("#s5-cells", S + 0.3, 0.4)
    f.fade_in("#s5-b16", S + 0.35, 0.4)
    f.fade_in("#s5-file", S + 0.4, 0.4)
    c = f.cue(i, "Round every weight")
    for k in range(5):                                    # the numbers round in place
        t = c + 0.1 + k * 0.12
        f.to(f"#s5-a{k}", {"opacity": 0, "y": -10, "duration": 0.2, "ease": "power1.in"}, t)
        f.fromTo(f"#s5-r{k}", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0, "duration": 0.25, "ease": "power2.out"}, t + 0.15)
        f.sound("tick", t + 0.15, 0.6)
    c = f.cue(i, "about 5 instead of 16")
    for n, k in enumerate(range(15, 4, -1)):               # eleven switches go; five stay
        f.to(f"#s5-c{k}", {"opacity": 0, "scale": 0.6, "transformOrigin": "50% 50%", "duration": 0.22, "ease": "power1.in"}, c - 0.1 + n * 0.05)
    f.fade_out("#s5-b16", c - 0.1, 0.25)
    f.fromTo("#s5-b5", {"opacity": 0, "x": 40}, {"opacity": 1, "x": 0, "duration": 0.45, "ease": "power3.out"}, c + 0.5)
    f.sound("fold", c, 0.8)
    c = f.cue(i, "fits in under three")
    f.fromTo("#s5-bar", {"attr": {"width": BAR_W}}, {"attr": {"width": BAR_W * SMALL}, "duration": 0.8, "ease": "power3.inOut"}, c - 0.4)
    f.to("#s5-g8", {"fill": FAINT, "duration": 0.4}, c - 0.4)
    f.sound("fold", c - 0.4, 0.7)
    f.fromTo("#s5-g3", {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0, "duration": 0.45, "ease": "power3.out"}, c + 0.3)
    f.appear("#s5-same", c + 0.5, 0.45, 10)
    f.sound("glow", c + 0.3, 0.9)
    return "".join(b)


# ---------------------------------------------------------------- 6 · the cost: a photo saved smaller
PW, PH = 620, 388
SKY_T, SKY_H, SUN, HILL_B, HILL_F = (238, 242, 246), (214, 224, 234), (240, 207, 122), (169, 191, 165), (122, 152, 124)


def back_hill(u):
    return 0.58 - 0.12 * math.sin(math.pi * (u * 1.25 + 0.05))


def front_hill(u):
    return 0.74 - 0.10 * math.sin(math.pi * (u * 1.1 - 0.4))


def colour(u, v):
    if v > front_hill(u):
        return HILL_F
    if v > back_hill(u):
        return HILL_B
    if (u - 0.73) ** 2 + ((v - 0.27) * PH / PW) ** 2 < 0.085 ** 2:
        return SUN
    return tuple(a + (b - a) * v for a, b in zip(SKY_T, SKY_H))


def hill_path(x0, y0, fn):
    pts = " ".join(f"L{x0 + PW * u / 40:.1f} {y0 + PH * fn(u / 40):.1f}" for u in range(41))
    return f"M{x0} {y0 + PH} {pts} L{x0 + PW} {y0 + PH} Z"


def photo_sharp(x0, y0):
    return (f'<defs><linearGradient id="s6-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgb{SKY_T}"/>'
            f'<stop offset="1" stop-color="rgb{SKY_H}"/></linearGradient>'
            f'<clipPath id="s6-clipa"><rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" rx="10"/></clipPath></defs>'
            f'<g clip-path="url(#s6-clipa)"><rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="url(#s6-sky)"/>'
            f'<circle cx="{x0 + 0.73 * PW:.1f}" cy="{y0 + 0.27 * PH:.1f}" r="{0.085 * PW:.1f}" fill="rgb{SUN}"/>'
            f'<path d="{hill_path(x0, y0, back_hill)}" fill="rgb{HILL_B}"/><path d="{hill_path(x0, y0, front_hill)}" fill="rgb{HILL_F}"/></g>'
            f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" rx="10" fill="none" stroke="{RULE}" stroke-width="2"/>')


def photo_blocks(x0, y0, nx=16, ny=10, sub=6):
    out = [f'<defs><clipPath id="s6-clipb"><rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" rx="10"/></clipPath></defs><g clip-path="url(#s6-clipb)">']
    w, h = PW / nx, PH / ny
    for r in range(ny):
        for c in range(nx):
            cols = [colour((c + (a + 0.5) / sub) / nx, (r + (q + 0.5) / sub) / ny) for a in range(sub) for q in range(sub)]
            rgb = tuple(round(sum(col[k] for col in cols) / len(cols)) for k in range(3))
            out.append(f'<rect x="{x0 + c * w:.2f}" y="{y0 + r * h:.2f}" width="{w + 0.6:.2f}" height="{h + 0.6:.2f}" fill="rgb{rgb}"/>')
    return "".join(out) + f'</g><rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" rx="10" fill="none" stroke="{RULE}" stroke-width="2"/>'


def scene6(f):
    i, S = 5, f.S[5]
    ax, bx, y0 = 240, 1060, 230
    b = [g("s6-a", photo_sharp(ax, y0) + kicker(ax + PW / 2, y0 + PH + 56, "Original", MUTED, "middle"), 'opacity="0"'),
         f'<path id="s6-arrow" d="M{ax + PW + 40} {y0 + PH / 2} H{bx - 40} M{bx - 58} {y0 + PH / 2 - 16} L{bx - 38} {y0 + PH / 2} L{bx - 58} {y0 + PH / 2 + 16}" '
         f'fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
         g("s6-b", photo_blocks(bx, y0) + kicker(bx + PW / 2, y0 + PH + 56, "Saved smaller", MUTED, "middle"), 'opacity="0"'),
         pill("s6-same", 960, 770, "Still the same picture, less sharp", 620, 30, INK)]
    c = f.cue(i, "But rounding")
    f.appear("#s6-a", c - 0.3, 0.55, 30)
    f.sound("rise", c - 0.3, 0.5)
    c = f.cue(i, "saving a photo smaller")
    f.draw("#s6-arrow", c - 0.1, 0.45, "power2.out")
    f.fromTo("#s6-b", {"opacity": 0, "scale": 0.6, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.6, "ease": "power3.out"}, c + 0.2)
    f.sound("fold", c + 0.2, 0.7)
    c = f.cue(i, "still there")
    f.pop("#s6-same", c - 0.1, 0.45, 0.85)
    f.sound("pop", c - 0.1, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 7 · more than one way to round: GGUF and MLX recipes
RECIPES = {"GGUF": ["Q8_0", "Q6_K", "Q5_K_M", "Q4_K_M", "IQ4_XS-imat", "Q3_K_M-imat"],      # configs/grid.yaml
           "MLX": ["8bit", "6bit", "5bit", "4bit-gs32", "mxfp4", "3bit-gs64"]}


def scene7(f):
    i, S = 6, f.S[6]
    b = [g("s7-k", kicker(960, 196, "More than one way to round", INK, "middle"), 'opacity="0"')]
    cols = {"GGUF": 600, "MLX": 1320}
    for fmt, cx in cols.items():
        b.append(tag_g(f"s7-tag{fmt}", cx, 292, fmt, 200, 64, 34))
        chips = []
        for k, name in enumerate(RECIPES[fmt]):
            x, y = cx + (k % 2 - 0.5) * 270, 400 + (k // 2) * 84
            chips.append(f'<g class="s7-chip{fmt}" opacity="0"><rect x="{x - 125}" y="{y - 32}" width="250" height="64" rx="10" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                         + text(x, y + 10, name, 28, MONO, INK, "middle", 500) + "</g>")
        b.append(g(f"s7-chips{fmt}", "".join(chips)))
        b.append(g(f"s7-rk{fmt}", kicker(cx, 640, f"{fmt} recipes in our study", MUTED, "middle"), 'opacity="0"'))
        side = -1 if fmt == "GGUF" else 1               # to the pill's left or right end
        b.append(f'<path id="s7-line{fmt}" d="M{cx} 664 C{cx} 740 {960 + side * 260} 778 {960 + side * 154} 778" '
                 f'fill="none" stroke="{FAINT}" stroke-width="3" stroke-linecap="round"/>')
    b.append(pill("s7-same", 960, 778, "The same model", 300, 30, INK, weight=600))

    f.appear("#s7-k", S + 0.1, 0.45, 10)
    f.sound("rise", S + 0.1, 0.5)
    c = f.cue(i, "G-G-U-F and M-L-X")
    for fmt in cols:                                       # both formats arrive together, the same way
        f.pop(f"#s7-tag{fmt}", c - 0.1, 0.45, 0.8)
    f.sound("pop", c - 0.1, 0.7)
    c = f.cue(i, "their own recipes")
    for fmt in cols:
        f.fromTo(f".s7-chip{fmt}", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0, "duration": 0.35, "ease": "power2.out", "stagger": 0.07}, c - 0.1)
        f.fade_in(f"#s7-rk{fmt}", c + 0.4, 0.4)
    for k in range(6):
        f.sound("tick", c - 0.1 + k * 0.07, 0.4)
    c = f.cue(i, "on the same model")
    for fmt in cols:
        f.draw(f"#s7-line{fmt}", c - 0.4, 0.5, "power2.out")
    f.pop("#s7-same", c, 0.45, 0.85)
    f.sound("glow", c, 0.8)
    return "".join(b)


# ---------------------------------------------------------------- 8 · next time, and the end card
def scene8(f):
    i, S = 7, f.S[7]
    ga, gb = sc_geom(760, 380, 240, 150), sc_geom(1160, 380, 240, 150)
    b = [g("s8-cases", sc_svg("s8-ca", ga, GGUF) + dots("s8-da", 760, 380, 240, 150)
           + sc_svg("s8-cb", gb, MLX) + dots("s8-db", 1160, 380, 240, 150), 'opacity="0"'),
         tag_g("s8-ta", 760, 516, "GGUF", 150, 52, 28), tag_g("s8-tb", 1160, 516, "MLX", 150, 52, 28),
         g("s8-next", kicker(960, 612, "Next episode", MUTED, "middle")
           + text(960, 690, "GGUF and MLX: two ways to pack", 60, SERIF, INK, "middle"), 'opacity="0"'),
         g("s8-logo", text(960, 404, "Format Parity", 124, SERIF, INK, "middle"), 'opacity="0"'),
         g("s8-series", text(960, 470, "Terms made simple · Episode 2", 40, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"'),
         f'<line id="s8-rule" x1="790" y1="530" x2="1130" y2="530" stroke="{RULE}" stroke-width="2"/>',
         credit("s8-credit", 960, 790)]
    c = f.cue(i, "two ways to pack")
    f.appear("#s8-cases", c - 0.3, 0.55, 30)
    f.fromTo(".s8-da-d, .s8-db-d", {"opacity": 0}, {"opacity": 1, "duration": 0.3, "stagger": 0.03}, c + 0.1)
    f.sound("rise", c - 0.3, 0.5)
    c = f.cue(i, "G-G-U-F and M-L-X")
    f.pop("#s8-ta", c - 0.1, 0.4, 0.8)
    f.pop("#s8-tb", c - 0.1, 0.4, 0.8)
    f.appear("#s8-next", c - 0.1, 0.55, 16)
    f.sound("pop", c, 0.6)
    t = f.vo_end(i) + 0.45
    f.fade_out("#s8-cases, #s8-ta, #s8-tb", t - 0.35, 0.35)
    f.appear("#s8-logo", t, 0.8, 24)
    f.sound("logo", t, 1.0)
    f.appear("#s8-series", t + 0.4, 0.6, 12)
    f.draw("#s8-rule", t + 0.6, 0.6)
    f.fade_out("#wm", t + 0.6, 0.6)                       # the corner watermark hands over to the full credit
    f.appear("#s8-credit", t + 0.8, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
