"""E4, "'Same size' is trickier than it sounds": seven scenes, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I kit/make.py e4-same-size video   (or any other step; see kit/make.py)
The key picture (plan doc, E4): a scale reads the real weight under each label. Scene 4 (held) shows where each
file's bits go; scene 5 matches the files by what they weigh. The two formats always get the same size, height and
treatment (brand.md). Every fact on screen is in claims-register.csv (C038 onward). No study result appears or is hinted at.
"""
import re

from filmkit import g, say_words, text, words_text
from series import (BAND, CODE, FAINT, INK, MUTED, PANEL, RULE, SANS, SERIF, MONO, credit, kicker, tag_g)

TITLE = "Format Parity · Terms made simple · E4 · “Same size” is trickier than it sounds"

LEAD = [0.7, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6]             # scene start -> narration start
TAIL = [1.1, 1.4, 1.6, 2.8, 1.6, 1.8, 4.6]             # narration end -> next scene (scene 4 holds; scene 7 is the end card)
SEAM = ["cut", "slide", "slide", "slide", "slide", "slide", "slide"]
HOLD = {3}                                              # where the bits go
NO_CAPTION = {(0, 0), (0, 1)}                           # both sentences of line 1 are on screen as headlines
DISPLAY = []

COL = {"GGUF": 660, "MLX": 1260}                        # same places as E3: GGUF left, MLX right
NAME = {"GGUF": "Q4_K_M", "MLX": "4bit-gs64"}           # the two files both called 4-bit (4B manifests)
READ = {"GGUF": "5.19", "MLX": "4.50"}                  # bpw_all 5.186668 and 4.502632 (C039)
SCALE_TOP = 540

# the bars of scenes 4 and 5: x of 0 bits, pixels per bit, rows
X0, U, BAR_H = 300, 260, 90
ROW = {"GGUF": 330, "MLX": 560}
SEG = {"base": 4.0, "notes": 0.5, "high": 5.187 - 4.5}  # 4 bits + group scales (0.5) + GGUF's Q6_K parts (to 5.19)


def bx(bits):
    return round(X0 + bits * U, 1)


# ---------------------------------------------------------------- helpers
def reveal(f, i, si, prefix, shown):
    """Fade in each shown word as it is said; quotes and other marks on screen are ignored when matching."""
    sent = f.v["lines"][i]["sentences"][si]["text"]
    low, pos = sent.lower(), 0
    for k, w in enumerate(shown.split()):
        key = re.sub(r"[^\w'.-]", "", w).lower()
        pos = low.find(key, pos)
        f.fromTo(f"#{prefix}{k}", {"opacity": 0}, {"opacity": 1, "duration": 0.35, "ease": "power1.out"}, f.cue(i, sent[pos:]) - 0.05)
        pos += len(key)


def kscale(pid, cx, top=SCALE_TOP):
    """A kitchen scale: platform, body and a reading window (the reading is drawn separately)."""
    return g(pid, f'<rect x="{cx - 190}" y="{top}" width="380" height="22" rx="8" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="{cx - 30}" y="{top + 22}" width="60" height="14" fill="{INK}"/>'
             f'<rect x="{cx - 180}" y="{top + 36}" width="360" height="150" rx="22" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="{cx - 120}" y="{top + 66}" width="240" height="84" rx="10" fill="{CODE}" stroke="{INK}" stroke-width="2"/>',
             'opacity="0"')


def file_icon(cx, cy, w, h, stroke=INK, sw=4, fold=40):
    x, y = cx - w / 2, cy - h / 2
    return (f'<path d="M{x} {y} H{x + w - fold} L{x + w} {y + fold} V{y + h} H{x} Z" fill="{PANEL}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
            f'<path d="M{x + w - fold} {y} V{y + fold} H{x + w}" fill="none" stroke="{stroke}" stroke-width="{sw * 0.75}" stroke-linejoin="round"/>')


def settle(f, sel, t):
    """A small bounce as something lands on a scale."""
    f.to(sel, {"y": 6, "duration": 0.14, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, t)


def grow(f, sel, w, t, d=0.8):
    f.fromTo(sel, {"attr": {"width": 0}}, {"attr": {"width": w}, "duration": d, "ease": "power2.out"}, t)


def axis(pid):
    y = 740
    out = [f'<line x1="{X0}" y1="{y}" x2="{bx(5.5)}" y2="{y}" stroke="{INK}" stroke-width="2"/>']
    for k in range(6):
        out.append(f'<line x1="{bx(k)}" y1="{y}" x2="{bx(k)}" y2="{y + 12}" stroke="{INK}" stroke-width="2"/>')
        out.append(text(bx(k), y + 48, str(k), 28, SANS, MUTED, "middle"))
    out.append(kicker(bx(5.5), y + 96, "bits per weight", MUTED, "end"))
    return g(pid, "".join(out))


def bars(p, hidden=True):
    """The two rows of scenes 4 and 5. With hidden=False they are drawn complete (scene 5 opens on them)."""
    op = 'opacity="0"' if hidden else ""
    b = []
    for fmt, y in ROW.items():
        cy = y + BAR_H / 2
        b.append(tag_g(f"{p}-tag{fmt}", 180, cy, fmt, 170, 60, 32, hidden))
        base_w = 0 if hidden else SEG["base"] * U
        note_w = 0 if hidden else SEG["notes"] * U
        b.append(f'<rect id="{p}-base{fmt}" x="{X0}" y="{y}" width="{base_w}" height="{BAR_H}" rx="6" fill="{CODE}" stroke="{INK}" stroke-width="2"/>')
        b.append(g(f"{p}-bl{fmt}", text(X0 + 24, cy + 10, "4 bits: the rounded number", 28, SANS, INK, "start", 500), op))
        b.append(f'<rect id="{p}-note{fmt}" x="{bx(4)}" y="{y}" width="{note_w}" height="{BAR_H}" rx="6" fill="{BAND}" stroke="{INK}" stroke-width="2"/>')
        b.append(g(f"{p}-nl{fmt}", text(bx(4.25), cy + 10, "Notes", 28, SANS, INK, "middle", 600), op))
    gy, gc = ROW["GGUF"], ROW["GGUF"] + BAR_H / 2
    high_w = 0 if hidden else round(SEG["high"] * U, 1)
    b.append(f'<rect id="{p}-high" x="{bx(4.5)}" y="{gy}" width="{high_w}" height="{BAR_H}" rx="6" fill="{RULE}" stroke="{INK}" stroke-width="2"/>')
    b.append(g(f"{p}-totGGUF", text(bx(5.187) + 22, gc + 16, READ["GGUF"], 44, MONO, INK, "start", 600), op))
    b.append(g(f"{p}-totMLX", text(bx(4.5) + 22, ROW["MLX"] + BAR_H / 2 + 16, READ["MLX"], 44, MONO, INK, "start", 600), op))
    return b


# ---------------------------------------------------------------- 1 · the question
def scene1(f):
    i, S = 0, f.S[0]
    title, sub = "“Same size” is trickier than it sounds", "Why isn't the label enough?"
    b = [g("s1-kicker", kicker(960, 330, "Terms made simple · Episode 4", MUTED, "middle"), 'opacity="0"'),
         words_text("s1-q", 960, 486, title, 84, SERIF, INK),
         words_text("s1-sub", 960, 584, sub, 44, SANS, MUTED),
         f'<line id="s1-rule" x1="810" y1="652" x2="1110" y2="652" stroke="{RULE}" stroke-width="2"/>']
    f.appear("#s1-kicker", S + 0.1, 0.5, 12)
    f.sound("rise", S + 0.05, 0.6)
    reveal(f, i, 0, "s1-q", title)
    f.sound("glow", f.cue(i, "Same size"), 0.5)
    say_words(f, i, 1, "s1-sub", sub)
    f.draw("#s1-rule", f.vo_end(i) - 0.3, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 2 · two bags labelled 500 g; the scale reads 520 and 500
def packet(pid, cx, bottom=SCALE_TOP, w=240, h=290):
    top, x = bottom - h, cx - w / 2
    return g(pid, f'<path d="M{x} {top + 26} L{x + 12} {top} H{x + w - 12} L{x + w} {top + 26} V{bottom} H{x} Z" '
             f'fill="{PANEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
             f'<line x1="{x}" y1="{top + 36}" x2="{x + w}" y2="{top + 36}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'
             + kicker(cx, top + 106, "Rice", MUTED, "middle")
             + g(f"{pid}-lab", f'<rect x="{cx - 92}" y="{top + 140}" width="184" height="80" rx="10" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
                 + text(cx, top + 199, "500 g", 52, SANS, INK, "middle", 600), 'opacity="0"'),
             'opacity="0"')


def scene2(f):
    i, S = 1, f.S[1]
    b = []
    for k, cx in enumerate(COL.values()):
        b.append(kscale(f"s2-sc{k}", cx))
        b.append(packet(f"s2-bag{k}", cx))
        b.append(f'<text id="s2-n{k}" x="{cx + 40}" y="{SCALE_TOP + 124}" font-family="{MONO}" font-size="52" fill="{INK}" '
                 f'text-anchor="end" font-weight="600" opacity="0">0</text>')
        b.append(g(f"s2-u{k}", text(cx + 54, SCALE_TOP + 124, "g", 40, MONO, MUTED), 'opacity="0"'))

    c = f.cue(i, "Picture two bags")
    for k in range(2):
        f.appear(f"#s2-bag{k}", c - 0.2, 0.55, 30)
    f.sound("rise", c - 0.2, 0.5)
    c = f.cue(i, "labelled 500 grams")
    for k in range(2):
        f.pop(f"#s2-bag{k}-lab", c + 0.1, 0.4, 0.8)
    f.sound("pop", c + 0.1, 0.7)
    c = f.cue(i, "On a scale")
    for k in range(2):
        f.appear(f"#s2-sc{k}", c - 0.15, 0.45, 20)
        f.fade_in(f"#s2-n{k}, #s2-u{k}", c + 0.2, 0.3)
        settle(f, f"#s2-bag{k}", c + 0.3)
    f.sound("land", c + 0.3, 0.7)
    for k, (phrase, grams) in enumerate((("one weighs 520", 520), ("the other 500", 500))):
        t = f.cue(i, phrase)
        f.fromTo(f"#s2-n{k}", {"textContent": 0}, {"textContent": grams, "snap": {"textContent": 1}, "duration": 0.9, "ease": "power2.out"}, t)
        f.sound("tick", t + 0.9, 0.7)
    return "".join(b)


# ---------------------------------------------------------------- 3 · two files called 4-bit; the scale reads 5.19 and 4.50
def scene3(f):
    i, S = 2, f.S[2]
    b = [g("s3-k", kicker(960, 112, "Qwen3.5 4B · two files", MUTED, "middle"), 'opacity="0"')]
    for fmt, cx in COL.items():
        b.append(tag_g(f"s3-tag{fmt}", cx, 200, fmt, 170, 60, 32))
        b.append(g(f"s3-file{fmt}", file_icon(cx, SCALE_TOP - 140, 220, 280)
                   + text(cx, SCALE_TOP - 70, NAME[fmt], 28, MONO, MUTED, "middle"), 'opacity="0"'))
        b.append(g(f"s3-lb{fmt}", text(cx, SCALE_TOP - 136, "4-bit", 64, SERIF, INK, "middle"), 'opacity="0"'))
        b.append(kscale(f"s3-sc{fmt}", cx))
        b.append(g(f"s3-ph{fmt}", text(cx, SCALE_TOP + 124, "–.––", 52, MONO, MUTED, "middle", 600), 'opacity="0"'))
        b.append(g(f"s3-v{fmt}", text(cx, SCALE_TOP + 124, READ[fmt], 52, MONO, INK, "middle", 600), 'opacity="0"'))
        b.append(g(f"s3-unit{fmt}", kicker(cx, SCALE_TOP + 236, "bits per weight", MUTED, "middle"), 'opacity="0"'))

    c = f.cue(i, "Model files carry labels")
    f.appear("#s3-k", c - 0.3, 0.45, 10)
    for fmt in COL:
        f.pop(f"#s3-tag{fmt}", c - 0.1, 0.4, 0.8)
        f.appear(f"#s3-file{fmt}", c, 0.55, 30)
    f.sound("rise", c - 0.1, 0.5)
    c = f.cue(i, "both called 4-bit")
    for fmt in COL:
        f.pop(f"#s3-lb{fmt}", c + 0.25, 0.4, 0.8)
    f.sound("pop", c + 0.25, 0.7)
    c = f.cue(i, "But weigh them")
    for fmt in COL:
        f.appear(f"#s3-sc{fmt}", c - 0.1, 0.45, 20)
        f.fade_in(f"#s3-ph{fmt}", c + 0.25, 0.3)
        settle(f, f"#s3-file{fmt}, #s3-lb{fmt}", c + 0.35)
    f.sound("land", c + 0.35, 0.7)
    c = f.cue(i, "in bits per weight")
    for fmt in COL:
        f.appear(f"#s3-unit{fmt}", c, 0.4, 8)
    f.sound("tick", c, 0.5)
    for fmt, phrase in (("GGUF", "measures 5.19"), ("MLX", "measures 4.5")):   # the same move for both
        t = f.cue(i, phrase) + 0.15
        f.fade_out(f"#s3-ph{fmt}", t, 0.15)
        f.pop(f"#s3-v{fmt}", t + 0.1, 0.4, 0.85)
        f.sound("tick", t + 0.1, 0.8)
    return "".join(b)


# ---------------------------------------------------------------- 4 · where the bits go (held)
def scene4(f):
    i, S = 3, f.S[3]
    b = [g("s4-k", kicker(960, 176, "Where the bits go", INK, "middle"), 'opacity="0"'),
         g("s4-axis", axis("s4-ax"), 'opacity="0"')]
    b += bars("s4")
    for fmt, y in ROW.items():
        b.append(g(f"s4-nm{fmt}", text(180, y + BAR_H / 2 + 72, NAME[fmt], 28, MONO, MUTED, "middle"), 'opacity="0"'))
    b.append(g("s4-hl", text(bx(5.187), ROW["GGUF"] - 20, "Some parts at higher precision", 28, SANS, INK, "end", 600), 'opacity="0"'))

    t0 = S + 0.45                                         # after scene 3 has slid out
    f.appear("#s4-k", t0, 0.45, 10)
    f.fade_in("#s4-axis", t0, 0.5)
    for fmt in ROW:
        f.pop(f"#s4-tag{fmt}", t0 + 0.05, 0.4, 0.8)
        f.fade_in(f"#s4-nm{fmt}", t0 + 0.2, 0.4)
    f.sound("rise", t0, 0.5)
    c = f.cue(i, "Why the difference")
    for fmt in ROW:
        grow(f, f"#s4-base{fmt}", SEG["base"] * U, c, 0.9)
        f.fade_in(f"#s4-bl{fmt}", c + 0.6, 0.4)
    f.sound("open", c, 0.6)
    c = f.cue(i, "small notes")
    for fmt in ROW:
        grow(f, f"#s4-note{fmt}", SEG["notes"] * U, c, 0.5)
        f.fade_in(f"#s4-nl{fmt}", c + 0.35, 0.3)
    f.sound("pop", c, 0.7)
    c = f.cue(i, "one for each small group")
    f.to("#s4-noteGGUF, #s4-noteMLX", {"attr": {"stroke-width": 5}, "duration": 0.25, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, c)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "keeps some parts")
    grow(f, "#s4-high", round(SEG["high"] * U, 1), c, 0.6)
    f.fade_in("#s4-hl", c + 0.3, 0.4)
    f.sound("glow", c, 0.6)
    t = f.cue(i, "at higher precision", after=True) + 0.3
    for fmt in ROW:                                       # both totals at once
        f.pop(f"#s4-tot{fmt}", t, 0.4, 0.85)
    f.sound("tick", t, 0.8)
    return "".join(b)


# ---------------------------------------------------------------- 5 · matched by what they weigh
def scene5(f):
    i, S = 4, f.S[4]
    mc = ROW["MLX"] + BAR_H / 2
    b = [g("s5-k", kicker(960, 176, "Matched by measured size", INK, "middle"), 'opacity="0"'),
         axis("s5-axis")]
    b += bars("s5", hidden=False)
    b.append(g("s5-nmGGUF", text(180, ROW["GGUF"] + BAR_H / 2 + 72, NAME["GGUF"], 28, MONO, MUTED, "middle")))
    b.append(g("s5-nm64", text(180, mc + 72, "4bit-gs64", 28, MONO, MUTED, "middle")))
    b.append(g("s5-nm32", text(180, mc + 72, "4bit-gs32", 28, MONO, INK, "middle", 600), 'opacity="0"'))
    b.append(g("s5-tot500", text(bx(5.187) + 22, mc + 16, "5.00", 44, MONO, INK, "start", 600), 'opacity="0"'))   # in the column of 5.19
    b.append(g("s5-groups", text(bx(4.5), mc + 98, "Groups of 32 weights, not 64", 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    gy = ROW["GGUF"] - 40
    b.append(g("s5-gap", f'<line x1="{bx(5.0)}" y1="{gy}" x2="{bx(5.187)}" y2="{gy}" stroke="{INK}" stroke-width="3"/>'
               + text(bx(5.187) + 14, gy + 10, "0.19", 28, MONO, INK, "start", 600), 'opacity="0"'))
    for k, bits in enumerate((5.0, 5.187)):
        b.append(f'<line id="s5-m{k}" x1="{bx(bits)}" y1="{ROW["GGUF"] - 24}" x2="{bx(bits)}" y2="{ROW["MLX"] + BAR_H + 10}" '
                 f'stroke="{INK}" stroke-width="2" stroke-dasharray="6 6"/>')

    c = f.cue(i, "pairs files by what they weigh")
    f.appear("#s5-k", c - 0.2, 0.45, 10)
    f.sound("rise", c - 0.2, 0.5)
    c = f.cue(i, "Give M-L-X smaller groups")
    f.fromTo("#s5-noteMLX", {"attr": {"width": SEG["notes"] * U}}, {"attr": {"width": U}, "duration": 0.9, "ease": "power2.inOut"}, c + 0.2)
    f.fromTo("#s5-nlMLX", {"x": 0}, {"x": SEG["notes"] * U / 2, "duration": 0.9, "ease": "power2.inOut"}, c + 0.2)
    f.fade_out("#s5-totMLX", c + 0.1, 0.25)
    f.fade_out("#s5-nm64", c + 0.2, 0.25)
    f.fade_in("#s5-nm32", c + 0.45, 0.3)
    f.appear("#s5-groups", c + 0.5, 0.4, 8)
    f.sound("morph", c + 0.2, 0.7)
    t = f.cue(i, "it measures 5 bits")
    f.pop("#s5-tot500", t + 0.2, 0.4, 0.85)
    f.sound("tick", t + 0.2, 0.8)
    c = f.cue(i, "the closest match")
    for k in range(2):
        f.draw(f"#s5-m{k}", c, 0.5)
    f.sound("glow", c, 0.6)
    t = f.cue(i, "match to 5.19")
    f.appear("#s5-gap", t, 0.4, 8)
    f.sound("tick", t, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 6 · the gap is reported; the famous pairing is labelled
def pair_row(p, y, mlx_name, mlx_read):
    return (tag_g(f"{p}-tg", 380, y, "GGUF", 170, 60, 32, False)
            + text(490, y + 11, "Q4_K_M", 32, MONO, INK) + g(f"{p}-rg", text(880, y + 16, READ["GGUF"], 44, MONO, INK, "end", 600))
            + text(960, y + 11, "vs", 32, SANS, MUTED, "middle")
            + tag_g(f"{p}-tm", 1100, y, "MLX", 170, 60, 32, False)
            + text(1210, y + 11, mlx_name, 32, MONO, INK) + g(f"{p}-rm", text(1600, y + 16, mlx_read, 44, MONO, INK, "end", 600)))


def scene6(f):
    i, S = 5, f.S[5]
    b = [g("s6-A", f'<rect x="260" y="180" width="1400" height="270" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + kicker(300, 238, "Main test · matched by measured size", INK)
           + pair_row("s6-a", 330, "4bit-gs32", "5.00"), 'opacity="0"'),
         g("s6-gap", text(300, 412, "The gap that is left, 0.19 bits per weight, is reported", 28, SANS, MUTED, "start", 500), 'opacity="0"'),
         g("s6-B", f'<rect x="260" y="500" width="1400" height="220" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + pair_row("s6-b", 650, "4bit-gs64", "4.50"), 'opacity="0"'),
         g("s6-Bk", kicker(300, 558, "Also tested · two default recipes, not equal sizes", MUTED), 'opacity="0"')]

    f.appear("#s6-A", S + 0.1, 0.55, 24)
    f.sound("rise", S + 0.1, 0.5)
    c = f.cue(i, "The small gap")
    f.appear("#s6-gap", c + 0.1, 0.4, 8)
    f.sound("tick", c + 0.1, 0.6)
    c = f.cue(i, "the famous pairing")
    f.appear("#s6-B", c - 0.1, 0.55, 24)
    f.sound("pop", c, 0.6)
    c = f.cue(i, "labelled as two default recipes")
    f.appear("#s6-Bk", c, 0.4, 8)
    f.sound("tick", c, 0.6)
    c = f.cue(i, "not two equal sizes")
    f.fromTo("#s6-b-rg, #s6-b-rm", {"scale": 1, "transformOrigin": "50% 50%"},
             {"scale": 1.12, "transformOrigin": "50% 50%", "duration": 0.25, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, c)
    f.sound("tap", c, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 7 · next time, and the end card
def exam(cx, cy):
    x, y = cx - 100, cy - 125
    rows = "".join(f'<rect x="{x + 28}" y="{y + 70 + k * 52}" width="24" height="24" rx="4" fill="none" stroke="{INK}" stroke-width="3"/>'
                   f'<line x1="{x + 68}" y1="{y + 82 + k * 52}" x2="{x + 172}" y2="{y + 82 + k * 52}" stroke="{FAINT}" stroke-width="6" stroke-linecap="round"/>'
                   for k in range(3))
    return (f'<rect x="{x}" y="{y}" width="200" height="250" rx="12" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
            f'<line x1="{x + 28}" y1="{y + 38}" x2="{x + 120}" y2="{y + 38}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' + rows)


def scene7(f):
    i, S = 6, f.S[6]
    b = [g("s7-exams", exam(700, 400) + exam(960, 400) + exam(1220, 400), 'opacity="0"'),
         g("s7-next", kicker(960, 612, "Next episode", MUTED, "middle")
           + text(960, 690, "How do you test an agent?", 60, SERIF, INK, "middle"), 'opacity="0"'),
         g("s7-logo", text(960, 404, "Format Parity", 124, SERIF, INK, "middle"), 'opacity="0"'),
         g("s7-series", text(960, 470, "Terms made simple · Episode 4", 40, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"'),
         f'<line id="s7-rule" x1="790" y1="530" x2="1130" y2="530" stroke="{RULE}" stroke-width="2"/>',
         credit("s7-credit", 960, 790)]
    c = f.cue(i, "Next time")
    f.appear("#s7-exams", c - 0.1, 0.55, 30)
    f.sound("rise", c - 0.1, 0.5)
    c = f.cue(i, "how do you test")
    f.appear("#s7-next", c - 0.1, 0.55, 16)
    f.sound("pop", c, 0.6)
    t = f.vo_end(i) + 0.45
    f.fade_out("#s7-exams", t - 0.35, 0.35)
    f.appear("#s7-logo", t, 0.8, 24)
    f.sound("logo", t, 1.0)
    f.appear("#s7-series", t + 0.4, 0.6, 12)
    f.draw("#s7-rule", t + 0.6, 0.6)
    f.fade_out("#wm", t + 0.6, 0.6)                       # the corner watermark hands over to the full credit
    f.appear("#s7-credit", t + 0.8, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7]
