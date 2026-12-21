"""E3, "GGUF and MLX: two ways to pack": seven scenes, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I kit/make.py e3-two-ways video   (or any other step; see kit/make.py)
The key picture (plan doc, E3): two suitcases slide into two engines. The two formats always get the same size,
height and treatment (brand.md). Every fact on screen is in claims-register.csv (C029 onward). No study result
appears or is hinted at; the study question is asked, never answered.
"""
from filmkit import g, say_words, text, words_text
from series import (CODE, FAINT, GGUF, INK, LINE, MLX, MONO, MUTED, PANEL, RULE, SANS, SERIF, credit, dots, kicker,
                    sc_geom, sc_svg, tag_g)

TITLE = "Format Parity · Terms made simple · E3 · GGUF and MLX: two ways to pack"

LEAD = [0.7, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6]             # scene start -> narration start
TAIL = [1.1, 1.4, 1.5, 2.8, 1.8, 2.2, 4.6]             # narration end -> next scene (scene 4 holds; scene 7 is the end card)
SEAM = ["cut", "slide", "slide", "slide", "slide", "slide", "slide"]
HOLD = {3}                                              # the suitcases have gone into their engines
NO_CAPTION = {(0, 0), (0, 1), (5, 1)}                   # these sentences are on screen as headlines
DISPLAY = [("llama dot C P P", "llama.cpp")]

COL = {"GGUF": 660, "MLX": 1260}                        # the two formats: same size, same height, mirrored places
ENGINE = {"GGUF": ("llama.cpp", "commit 1715275"), "MLX": ("MLX", "mlx 0.32.5 · mlx-lm 0.32.2")}   # PREREGISTRATION §3.2
COLOUR = {"GGUF": GGUF, "MLX": MLX}


# ---------------------------------------------------------------- helpers
def pill(pid, cx, cy, label, w, size=30, stroke=RULE, hidden=True, weight=500):
    op = 'opacity="0"' if hidden else ""
    return g(pid, f'<rect id="{pid}-r" x="{cx - w / 2}" y="{cy - 32}" width="{w}" height="64" rx="32" fill="{PANEL}" stroke="{stroke}" stroke-width="2"/>'
             + text(cx, cy + size * 0.36, label, size, SANS, INK, "middle", weight), op)


def file_icon(cx, cy, w, h, stroke=INK, sw=4, fold=34):
    x, y = cx - w / 2, cy - h / 2
    return (f'<path d="M{x} {y} H{x + w - fold} L{x + w} {y + fold} V{y + h} H{x} Z" fill="{PANEL}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
            f'<path d="M{x + w - fold} {y} V{y + fold} H{x + w}" fill="none" stroke="{stroke}" stroke-width="{sw * 0.75}" stroke-linejoin="round"/>')


def arrow(pid, x1, y1, x2, y2, color=INK, sw=4, curve=0):
    """A line with a head at (x2, y2); curve bends it vertically through its middle."""
    mx = (x1 + x2) / 2
    d = f"M{x1} {y1} C{mx} {y1 + curve} {mx} {y2 - curve} {x2 - 14} {y2}" if curve else f"M{x1} {y1} L{x2 - 14} {y2}"
    return (f'<path id="{pid}" d="{d} M{x2 - 30} {y2 - 14} L{x2 - 12} {y2} L{x2 - 30} {y2 + 14}" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')


# ---------------------------------------------------------------- 1 · the question
def scene1(f):
    i, S = 0, f.S[0]
    sub = "What are they, and how are they different?"
    b = [g("s1-kicker", kicker(960, 330, "Terms made simple · Episode 3", MUTED, "middle"), 'opacity="0"'),
         words_text("s1-q", 960, 486, "GGUF and MLX", 112, SERIF, INK),
         words_text("s1-sub", 960, 584, sub, 44, SANS, MUTED),
         f'<line id="s1-rule" x1="810" y1="652" x2="1110" y2="652" stroke="{RULE}" stroke-width="2"/>']
    f.appear("#s1-kicker", S + 0.1, 0.5, 12)
    f.sound("rise", S + 0.05, 0.6)
    for k, phrase in enumerate(("G-G-U-F", "and M-L-X", "M-L-X")):   # the title is spelled, the narrator spells it out
        f.fromTo(f"#s1-q{k}", {"opacity": 0}, {"opacity": 1, "duration": 0.35, "ease": "power1.out"}, f.cue(i, phrase) - 0.05)
    f.sound("glow", f.cue(i, "G-G-U-F"), 0.5)
    say_words(f, i, 1, "s1-sub", sub)
    f.draw("#s1-rule", f.vo_end(i) - 0.3, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 2 · one song, two kinds of file, two players
def note_icon(cx, cy, stroke=INK):
    return (f'<ellipse cx="{cx - 34}" cy="{cy + 44}" rx="22" ry="16" transform="rotate(-20 {cx - 34} {cy + 44})" fill="{stroke}"/>'
            f'<ellipse cx="{cx + 34}" cy="{cy + 30}" rx="22" ry="16" transform="rotate(-20 {cx + 34} {cy + 30})" fill="{stroke}"/>'
            f'<line x1="{cx - 14}" y1="{cy + 40}" x2="{cx - 14}" y2="{cy - 44}" stroke="{stroke}" stroke-width="6"/>'
            f'<line x1="{cx + 54}" y1="{cy + 26}" x2="{cx + 54}" y2="{cy - 58}" stroke="{stroke}" stroke-width="6"/>'
            f'<path d="M{cx - 17} {cy - 44} L{cx + 57} {cy - 58} L{cx + 57} {cy - 40} L{cx - 17} {cy - 26} Z" fill="{stroke}"/>')


def player(pid, cx, cy, label):
    x, y = cx - 200, cy - 80
    return g(pid, f'<rect x="{x}" y="{y}" width="400" height="160" rx="14" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
             + kicker(x + 32, y + 44, label)
             + f'<circle cx="{x + 62}" cy="{y + 104}" r="28" fill="none" stroke="{INK}" stroke-width="3"/>'
             + f'<path d="M{x + 54} {y + 90} L{x + 76} {y + 104} L{x + 54} {y + 118} Z" fill="{INK}"/>'
             + f'<rect x="{x + 112}" y="{y + 100}" width="252" height="8" rx="4" fill="{LINE}"/>'
             + f'<rect id="{pid}-bar" x="{x + 112}" y="{y + 100}" width="0" height="8" rx="4" fill="{INK}"/>', 'opacity="0"')


def scene2(f):
    i, S = 1, f.S[1]
    rows = {"A": 330, "B": 650}
    b = [g("s2-song", f'<rect x="150" y="330" width="300" height="300" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + note_icon(296, 450) + kicker(300, 594, "One song", MUTED, "middle"), 'opacity="0"')]
    for k, (name, cy) in enumerate(rows.items()):
        b.append(arrow(f"s2-split{name}", 470, 480, 770, cy, FAINT, 3, curve=0))
        b.append(g(f"s2-file{name}", file_icon(860, cy, 120, 150) + text(856, cy + 22, name, 56, SERIF, INK, "middle"), 'opacity="0"'))
        b.append(g(f"s2-fk{name}", kicker(860, cy + 112, f"File type {name}", MUTED, "middle"), 'opacity="0"'))
        b.append(arrow(f"s2-to{name}", 950, cy, 1220, cy, INK, 4))
        b.append(player(f"s2-pl{name}", 1440, cy, f"Player {name}"))

    c = f.cue(i, "Think of a song")
    f.appear("#s2-song", c - 0.2, 0.55, 30)
    f.sound("rise", c - 0.2, 0.5)
    c = f.cue(i, "two different kinds of file")
    for k, name in enumerate(rows):                      # both kinds arrive together
        f.draw(f"#s2-split{name}", c - 0.2, 0.45, "power2.out")
        f.pop(f"#s2-file{name}", c + 0.15, 0.45, 0.8)
        f.appear(f"#s2-fk{name}", c + 0.35, 0.4, 8)
    f.sound("pop", c + 0.15, 0.7)
    c = f.cue(i, "each kind plays")
    for name in rows:
        f.draw(f"#s2-to{name}", c - 0.1, 0.4, "power2.out")
        f.appear(f"#s2-pl{name}", c + 0.15, 0.5, 20)
    f.sound("open", c + 0.1, 0.7)
    c = f.cue(i, "its own music player")
    for name in rows:
        f.fromTo(f"#s2-pl{name}-bar", {"attr": {"width": 0}}, {"attr": {"width": 252}, "duration": 2.4, "ease": "none"}, c)
    f.sound("tap", c, 0.8)
    return "".join(b)


# ---------------------------------------------------------------- 3 · the same weights, packed two ways
def scene3(f):
    i, S = 2, f.S[2]
    b = [g("s3-src", f'<rect x="700" y="160" width="520" height="230" rx="14" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + kicker(960, 206, "Qwen3.5 4B · the weights", MUTED, "middle"), 'opacity="0"'),
         dots("s3-dsrc", 960, 300, 240, 150)]
    for fmt, cx in COL.items():
        b.append(f'<path id="s3-line{fmt}" d="M960 392 C960 450 {cx} 440 {cx} 500" fill="none" stroke="{FAINT}" stroke-width="3" stroke-linecap="round"/>')
        b.append(g(f"s3-case{fmt}", sc_svg(f"s3-c{fmt}", sc_geom(cx, 620, 240, 150), COLOUR[fmt]) + dots(f"s3-d{fmt}", cx, 620, 240, 150), 'opacity="0"'))
        b.append(tag_g(f"s3-tag{fmt}", cx, 772, fmt, 170, 60, 32))

    c = f.cue(i, "works the same way")
    f.appear("#s3-src", c - 0.3, 0.55, 24)
    f.fromTo(".s3-dsrc-d", {"opacity": 0}, {"opacity": 1, "duration": 0.3, "stagger": 0.04}, c)
    f.sound("rise", c - 0.3, 0.5)
    c = f.cue(i, "The same weights")
    f.fromTo("#s3-dsrc", {"scale": 1, "transformOrigin": "50% 50%"},
             {"scale": 1.08, "transformOrigin": "50% 50%", "duration": 0.25, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, c)
    f.sound("glow", c, 0.6)
    c = f.cue(i, "can be packed")
    for fmt in COL:                                       # both files are made at once, the same way
        f.draw(f"#s3-line{fmt}", c - 0.1, 0.5, "power2.out")
        f.appear(f"#s3-case{fmt}", c + 0.25, 0.55, 30)
        f.fromTo(f".s3-d{fmt}-d", {"opacity": 0}, {"opacity": 1, "duration": 0.3, "stagger": 0.03}, c + 0.5)
    f.sound("open", c + 0.25, 0.8)
    for fmt, phrase in (("GGUF", "a G-G-U-F file"), ("MLX", "an M-L-X file")):
        t = f.cue(i, phrase) + 0.1
        f.pop(f"#s3-tag{fmt}", t, 0.4, 0.8)
        f.sound("pop", t, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 4 · each file runs on its own engine (held)
def engine(pid, cx, fmt):
    name, pin = ENGINE[fmt]
    return g(pid, f'<rect id="{pid}-r" x="{cx - 270}" y="540" width="540" height="230" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
             + f'<rect x="{cx - 110}" y="530" width="220" height="20" rx="6" fill="{INK}"/>'
             + kicker(cx, 608, "Engine", MUTED, "middle")
             + text(cx, 678, name, 52, SANS, INK, "middle", 600)
             + text(cx, 734, pin, 28, MONO, MUTED, "middle"), 'opacity="0"')


def scene4(f):
    i, S = 3, f.S[3]
    b = [g("s4-k", kicker(960, 176, "Engine: the program that runs the model", INK, "middle"), 'opacity="0"')]
    for fmt, cx in COL.items():
        b.append(tag_g(f"s4-tag{fmt}", cx, 262, fmt, 170, 60, 32))
        b.append(g(f"s4-case{fmt}", sc_svg(f"s4-c{fmt}", sc_geom(cx, 410, 200, 125), COLOUR[fmt]) + dots(f"s4-d{fmt}", cx, 410, 200, 125), 'opacity="0"'))
        b.append(engine(f"s4-e{fmt}", cx, fmt))

    for fmt in COL:
        f.pop(f"#s4-tag{fmt}", S + 0.1, 0.4, 0.8)
        f.appear(f"#s4-case{fmt}", S + 0.15, 0.5, 20)
        f.set(f".s4-d{fmt}-d", {"opacity": 1}, S)
    f.sound("rise", S + 0.1, 0.5)
    c = f.cue(i, "its own engine")
    f.appear("#s4-k", c - 0.2, 0.45, 10)
    for fmt in COL:
        f.appear(f"#s4-e{fmt}", c, 0.55, 30)
    f.sound("land", c + 0.2, 0.6)
    for fmt, phrase in (("GGUF", "G-G-U-F files run"), ("MLX", "M-L-X files run")):   # the same move for both
        t = f.cue(i, phrase)
        f.to(f"#s4-case{fmt}", {"y": 120, "duration": 0.7, "ease": "power2.in"}, t)   # half into the slot: the engine is drawn on top
        f.to(f"#s4-tag{fmt}", {"y": 130, "duration": 0.7, "ease": "power2.in"}, t)
        f.fromTo(f"#s4-e{fmt}-r", {"stroke": INK, "strokeWidth": 3}, {"stroke": COLOUR[fmt], "strokeWidth": 6, "duration": 0.3}, t + 0.7)
        f.sound("drop", t + 0.7, 0.8)
        f.sound("glow", t + 0.8, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 5 · inside: one file, or a folder
MLX_FILES = ["model.safetensors", "config.json", "tokenizer.json", "tokenizer_config.json", "chat_template.jinja",
             "model.safetensors.index.json", "README.md"]      # the 4B 4bit-gs32 folder (its manifest)
PANEL_X = {"GGUF": 190, "MLX": 1030}


def scene5(f):
    i, S = 4, f.S[4]
    b = []
    for fmt, x in PANEL_X.items():
        b.append(g(f"s5-p{fmt}", f'<rect x="{x}" y="300" width="700" height="480" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>', 'opacity="0"'))
        b.append(tag_g(f"s5-tag{fmt}", x + 350, 246, fmt, 170, 60, 32))
    b.append(g("s5-k" + "GGUF", kicker(540, 832, "One file", MUTED, "middle"), 'opacity="0"'))
    b.append(g("s5-k" + "MLX", kicker(1380, 832, "A folder of 7 files", MUTED, "middle"), 'opacity="0"'))
    # GGUF: one file holding everything (the 4B Q4_K_M file; its header lists the tokenizer and chat template)
    b.append(g("s5-file", file_icon(540, 504, 300, 330, INK, 4, 44), 'opacity="0"'))
    for k, (label, y, h) in enumerate((("Weights", 386, 150), ("Settings", 550, 56), ("Word list", 618, 56))):
        b.append(g(f"s5-band{k}", f'<rect x="416" y="{y}" width="236" height="{h}" rx="8" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
                   + text(534, y + h / 2 + 10, label, 28, SANS, INK, "middle", 500), 'opacity="0"'))
    b.append(g("s5-gname", text(540, 728, "qwen35-4b-Q4_K_M.gguf", 28, MONO, INK, "middle"), 'opacity="0"'))
    # MLX: a folder
    folder = (f'<path d="M1080 330 H1150 L1166 344 H1236 V384 H1080 Z" fill="{CODE}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
              + text(1256, 370, "qwen35-4b-4bit-gs32/", 28, MONO, INK))
    b.append(g("s5-folder", folder, 'opacity="0"'))
    for k, name in enumerate(MLX_FILES):
        y = 428 + k * 50
        b.append(g(f"s5-row{k}", f'<rect id="s5-rowr{k}" x="1080" y="{y - 22}" width="600" height="44" rx="8" fill="{PANEL}" stroke="{PANEL}" stroke-width="2"/>'
                   + file_icon(1110, y, 22, 28, MUTED, 2.5, 8) + text(1140, y + 10, name, 28, MONO, INK), 'opacity="0"'))
    b.append(g("s5-wk", text(1452, 438, "← the weights", 28, SANS, INK, "start", 600), 'opacity="0"'))

    c = f.cue(i, "pack differently")
    for fmt in PANEL_X:
        f.appear(f"#s5-p{fmt}", c - 0.4, 0.5, 24)
        f.pop(f"#s5-tag{fmt}", c - 0.3, 0.4, 0.8)
    f.sound("rise", c - 0.4, 0.5)
    c = f.cue(i, "holds everything in one piece")
    f.pop("#s5-file", c, 0.45, 0.85)
    f.fade_in("#s5-gname", c + 0.3, 0.4)
    f.appear("#s5-kGGUF", c + 0.4, 0.4, 8)
    f.sound("pop", c, 0.6)
    for k, phrase in enumerate(("the weights,", "the settings", "the word list")):
        t = f.cue(i, phrase)
        f.appear(f"#s5-band{k}", t - 0.05, 0.35, 10)
        f.sound("tick", t, 0.6)
    c = f.cue(i, "keeps a folder")
    f.appear("#s5-folder", c - 0.1, 0.45, 12)
    f.sound("open", c, 0.6)
    for k in range(len(MLX_FILES)):
        f.appear(f"#s5-row{k}", c + 0.2 + k * 0.09, 0.35, 10)
        f.sound("tick", c + 0.2 + k * 0.09, 0.35)
    f.appear("#s5-kMLX", c + 0.9, 0.4, 8)
    c = f.cue(i, "weights in one file")
    f.fromTo("#s5-rowr0", {"fill": PANEL, "stroke": PANEL}, {"fill": CODE, "stroke": INK, "duration": 0.3}, c)
    f.fromTo("#s5-wk", {"opacity": 0, "x": 16}, {"opacity": 1, "x": 0, "duration": 0.35, "ease": "power2.out"}, c + 0.1)
    f.sound("glow", c, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 6 · one Mac, one source: the study's question
def scene6(f):
    i, S = 5, f.S[5]
    q1, q2 = "At the same size, does the format change", "how well the agent works?"
    b = [g("s6-mac", f'<rect x="560" y="160" width="800" height="400" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
           f'<path d="M500 560 H1420 L1460 594 H460 Z" fill="{CODE}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>', 'opacity="0"'),
         g("s6-src", kicker(960, 222, "The same original model", MUTED, "middle")
           + text(960, 268, "Qwen/Qwen3.5-4B · revision 851bf6e", 28, MONO, INK, "middle"), 'opacity="0"')]
    for fmt, cx in COL.items():
        x = 760 if fmt == "GGUF" else 1160
        name = ENGINE[fmt][0]
        b.append(tag_g(f"s6-tag{fmt}", x, 350, fmt, 150, 52, 28))
        b.append(g(f"s6-e{fmt}", f'<rect x="{x - 150}" y="394" width="300" height="110" rx="12" fill="{PANEL}" stroke="{COLOUR[fmt]}" stroke-width="4"/>'
                   + text(x, 462, name, 40, SANS, INK, "middle", 600), 'opacity="0"'))
    b += [g("s6-k", kicker(960, 668, "Our study asks", INK, "middle"), 'opacity="0"'),
          words_text("s6-a", 960, 742, q1, 52, SERIF, INK),
          words_text("s6-b", 960, 806, q2, 52, SERIF, INK)]

    c = f.cue(i, "Both run on the same Mac")
    f.appear("#s6-mac", c - 0.3, 0.6, 30)
    f.sound("rise", c - 0.3, 0.5)
    for fmt in COL:
        f.pop(f"#s6-tag{fmt}", c + 0.2, 0.4, 0.8)
        f.appear(f"#s6-e{fmt}", c + 0.25, 0.45, 14)
    f.sound("pop", c + 0.2, 0.6)
    c = f.cue(i, "the same original model")
    f.appear("#s6-src", c, 0.45, 10)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "So our study asks")
    f.appear("#s6-k", c, 0.4, 8)
    f.to("#s6-mac, #s6-src, #s6-tagGGUF, #s6-tagMLX, #s6-eGGUF, #s6-eMLX", {"opacity": 0.45, "duration": 0.5, "ease": "power1.inOut"}, c)
    sent = f.v["lines"][i]["sentences"][1]["text"]
    low = sent.lower()
    pos = low.find("at the same size")
    for prefix, line in (("s6-a", q1), ("s6-b", q2)):    # the question appears word by word, as it is said
        for k, w in enumerate(line.split()):
            pos = low.find(w.lower(), pos)
            f.fromTo(f"#{prefix}{k}", {"opacity": 0}, {"opacity": 1, "duration": 0.35, "ease": "power1.out"}, f.cue(i, sent[pos:]) - 0.05)
            pos += len(w)
    f.sound("glow", f.cue(i, "how well the agent works"), 0.7)
    return "".join(b)


# ---------------------------------------------------------------- 7 · next time, and the end card
def packet(cx, cy):
    return (f'<path d="M{cx - 90} {cy - 100} L{cx - 80} {cy - 120} H{cx + 80} L{cx + 90} {cy - 100} V{cy + 100} H{cx - 90} Z" '
            f'fill="{PANEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<line x1="{cx - 90}" y1="{cy - 92}" x2="{cx + 90}" y2="{cy - 92}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'
            + text(cx, cy + 20, "500 g", 44, SANS, INK, "middle", 600))


def scene7(f):
    i, S = 6, f.S[6]
    b = [g("s7-packs", packet(800, 400) + packet(1120, 400), 'opacity="0"'),
         g("s7-next", kicker(960, 612, "Next episode", MUTED, "middle")
           + text(960, 690, "“Same size” is trickier than it sounds", 60, SERIF, INK, "middle"), 'opacity="0"'),
         g("s7-logo", text(960, 404, "Format Parity", 124, SERIF, INK, "middle"), 'opacity="0"'),
         g("s7-series", text(960, 470, "Terms made simple · Episode 3", 40, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"'),
         f'<line id="s7-rule" x1="790" y1="530" x2="1130" y2="530" stroke="{RULE}" stroke-width="2"/>',
         credit("s7-credit", 960, 790)]
    c = f.cue(i, "Next time")
    f.appear("#s7-packs", c - 0.1, 0.55, 30)
    f.sound("rise", c - 0.1, 0.5)
    c = f.cue(i, "the same size")
    f.appear("#s7-next", c - 0.1, 0.55, 16)
    f.sound("pop", c, 0.6)
    t = f.vo_end(i) + 0.45
    f.fade_out("#s7-packs", t - 0.35, 0.35)
    f.appear("#s7-logo", t, 0.8, 24)
    f.sound("logo", t, 1.0)
    f.appear("#s7-series", t + 0.4, 0.6, 12)
    f.draw("#s7-rule", t + 0.6, 0.6)
    f.fade_out("#wm", t + 0.6, 0.6)                       # the corner watermark hands over to the full credit
    f.appear("#s7-credit", t + 0.8, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7]
