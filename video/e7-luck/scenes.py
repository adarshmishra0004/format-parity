"""E7, "Luck or a real difference?": eight scenes, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I kit/make.py e7-luck video   (or any other step; see kit/make.py)
The key picture (plan doc, E7): a shaded noise band; example dots inside it fade, dots outside it are ringed (scene 5,
held). Every coin, bar, dot and the shape of the re-draws is a labelled example, not a study number. No dot is GGUF or
MLX: they are differences between packings, in ink, on both sides of zero.
"""
from filmkit import g, r2, text, words_text, say_words
from series import (BAND, FAINT, INK, MUTED, PANEL, REF, RULE, SANS, SERIF, arrow, check_mark, code_chip, end_card,
                    end_card_svg, kicker, label_box, tag)

TITLE = "Format Parity · Terms made simple · E7 · Luck or a real difference?"

LEAD = [0.7, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6]        # scene start -> narration start
TAIL = [1.4, 1.5, 1.6, 1.4, 2.6, 1.6, 1.8, 4.6]        # narration end -> next scene (scene 5 holds; scene 8 is the end card)
SEAM = ["cut", "slide", "slide", "slide", "fade", "slide", "slide", "slide"]
HOLD = {4}                                              # the noise band and its dots
NO_CAPTION = {(0, 0)}                                   # the question is on screen as the title
DISPLAY = [("ten thousand", "10,000"), ("ten more times", "10 more times"), ("ten times", "10 times"),
           ("six heads", "6 heads"), ("get four", "get 4"), ("the four full-size", "the 4 full-size")]

AXIS_Y, ZERO, BAND_X = 520, 960, (760, 1160)            # the difference axis shared by scenes 4 to 6


def coin(cx, cy, s, r=38):
    filled = s == "H"
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK if filled else PANEL}" stroke="{INK}" stroke-width="4"/>'
            + text(cx, cy + r * 0.34, s, round(r * 0.95), SERIF, "#ffffff" if filled else INK, "middle", 600))


def axis(p, band=True, label=True):
    """The difference axis: zero in the middle, the noise band around it."""
    out = []
    if band:
        out.append(f'<rect id="{p}-band" x="{BAND_X[0]}" y="{AXIS_Y - 100}" width="{BAND_X[1] - BAND_X[0]}" height="200" rx="10" fill="{BAND}"/>')
    out.append(f'<line x1="260" y1="{AXIS_Y}" x2="1660" y2="{AXIS_Y}" stroke="{INK}" stroke-width="3"/>'
               f'<line x1="{ZERO}" y1="{AXIS_Y - 22}" x2="{ZERO}" y2="{AXIS_Y + 22}" stroke="{INK}" stroke-width="4"/>')
    if label:
        out.append(text(ZERO, AXIS_Y + 66, "0 · no difference", 28, SANS, MUTED, "middle", 500))
    return "".join(out)


# ---------------------------------------------------------------- 1 · luck, or a real difference?
FLIPS = ["HTHHTHTHHT", "THTTHTTHTH"]                    # 6 heads, then 4 heads (an example)


def scene1(f):
    i, S = 0, f.S[0]
    q = "Luck, or a real difference?"
    b = [g("s1-kicker", kicker(960, 150, "Terms made simple · Episode 7", MUTED, "middle"), 'opacity="0"'),
         words_text("s1-q", 960, 262, q, 84, SERIF, INK),
         f'<line id="s1-rule" x1="800" y1="310" x2="1120" y2="310" stroke="{RULE}" stroke-width="2"/>']
    for r, seq in enumerate(FLIPS):
        y = 450 + r * 130
        b.append(g(f"s1-lab{r}", text(300, y + 11, ("First 10 flips", "Next 10 flips")[r], 30, SANS, MUTED, "start", 500), 'opacity="0"'))
        b += [g(f"s1-c{r}-{k}", coin(560 + k * 92, y, s), 'opacity="0"') for k, s in enumerate(seq)]
        b.append(g(f"s1-n{r}", text(1480, y + 13, f"{seq.count('H')} heads", 36, SANS, INK, "start", 700), 'opacity="0"'))
    b.append(g("s1-gap", f'<path d="M1650 432 h16 v156 h-16" fill="none" stroke="{INK}" stroke-width="3"/>'
               + text(1684, 525, "luck", 32, SANS, INK, "start", 600), 'opacity="0"'))
    b.append(code_chip("s1-same0", 700, 770, 230, "Same coin", 30, weight=600))
    b.append(code_chip("s1-same1", 990, 770, 230, "Same hand", 30, weight=600))

    f.appear("#s1-kicker", S + 0.1, 0.5, 12)
    f.sound("rise", S + 0.05, 0.6)
    say_words(f, i, 0, "s1-q", q)
    f.draw("#s1-rule", f.cue(i, "Flip a coin") - 0.3, 0.5)
    for r, (start, count) in enumerate((("Flip a coin ten times", "six heads"), ("Flip it ten more times", "get four"))):
        t = f.cue(i, start)
        f.fade_in(f"#s1-lab{r}", t - 0.1, 0.35)
        for k in range(10):
            f.pop(f"#s1-c{r}-{k}", t + k * 0.11, 0.3, 0.5)
        f.sound("tick", t, 0.5)
        c = f.cue(i, count)
        f.appear(f"#s1-n{r}", c, 0.4, 8)
        f.sound("pop", c, 0.55)
    c = f.cue(i, "Same coin")
    f.pop("#s1-same0", c, 0.4, 0.85)
    f.pop("#s1-same1", f.cue(i, "same hand"), 0.4, 0.85)
    f.sound("tap", c, 0.45)
    c = f.cue(i, "The gap is just luck")
    f.appear("#s1-gap", c, 0.45, 8)
    f.sound("glow", c + 0.2, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 2 · agents have luck in them too
OPTIONS = [("cheapest", 520), ("earliest", 330), ("first", 150)]


def scene2(f):
    i, S = 1, f.S[1]
    b = [g("s2-k", kicker(960, 140, "Agents have a little luck in them too", MUTED, "middle"), 'opacity="0"'),
         g("s2-ex", kicker(300, 214, "Example", MUTED), 'opacity="0"'),
         g("s2-sent", text(770, 300, "Book the", 60, SERIF, INK, "end")
           + f'<line x1="800" y1="308" x2="1120" y2="308" stroke="{INK}" stroke-width="3"/>'
           + text(1150, 300, "flight", 60, SERIF, INK, "start"), 'opacity="0"'),
         g("s2-w0", text(960, 296, "cheapest", 56, SERIF, INK, "middle", 600), 'opacity="0"'),
         g("s2-w1", text(960, 296, "earliest", 56, SERIF, INK, "middle", 600), 'opacity="0"'),
         g("s2-ok", kicker(560, 400, "Likely next words", MUTED), 'opacity="0"')]
    for k, (w, bw) in enumerate(OPTIONS):
        y = 450 + k * 64
        b.append(g(f"s2-o{k}", text(560, y + 11, w, 32, SANS, INK, "start", 500)
                   + f'<rect x="760" y="{y - 15}" width="{bw}" height="30" rx="6" fill="{REF}"/>', 'opacity="0"'))
    b.append(g("s2-ring", f'<rect x="540" y="{450 - 28}" width="780" height="56" rx="12" fill="none" stroke="{INK}" stroke-width="3"/>',
               'opacity="0"'))
    for k, (x0, w) in enumerate(((390, "cheapest"), (1010, "earliest"))):
        sw = (440, 380)[k]
        b.append(g(f"s2-run{k}", f'<rect x="{x0}" y="664" width="520" height="150" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + text(x0 + 34, 716, f"Run {k + 1} picks:", 30, SANS, MUTED, "start", 500)
                   + text(x0 + 250, 716, w, 32, SERIF, INK, "start", 600)
                   + text(x0 + 34, 780, "Score", 28, SANS, MUTED, "start", 500), 'opacity="0"'))
        b.append(f'<line id="s2-sc{k}" x1="{x0 + 130}" y1="770" x2="{x0 + 130 + sw - 120}" y2="770" stroke="{REF}" stroke-width="24"/>')

    f.appear("#s2-k", S + 0.35, 0.45, 10)
    c = f.cue(i, "Whenever it chooses its next word")
    f.appear("#s2-ex", c - 0.2, 0.4, 8)
    f.appear("#s2-sent", c - 0.1, 0.5, 14)
    f.appear("#s2-ok", c + 0.3, 0.4, 8)
    for k in range(3):
        f.appear(f"#s2-o{k}", c + 0.4 + k * 0.1, 0.4, 10)
    f.sound("rise", c, 0.45)
    c = f.cue(i, "a small random choice")
    f.fade_in("#s2-ring", c - 0.1, 0.25)
    f.fromTo("#s2-ring", {"y": 0}, {"y": 128, "duration": 0.22, "ease": "power1.inOut"}, c + 0.2)
    f.to("#s2-ring", {"y": 64, "duration": 0.22, "ease": "power1.inOut"}, c + 0.5)
    f.to("#s2-ring", {"y": 0, "duration": 0.22, "ease": "power1.inOut"}, c + 0.8)
    f.sound("tick", c + 0.2, 0.45)
    f.sound("tick", c + 0.5, 0.45)
    f.sound("tick", c + 0.8, 0.45)
    c = f.cue(i, "So the same model")
    f.appear("#s2-run0", c, 0.45, 14)
    f.fade_in("#s2-w0", c + 0.1, 0.3)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "run twice")
    f.to("#s2-ring", {"y": 64, "duration": 0.3, "ease": "power2.inOut"}, c - 0.1)
    f.fade_out("#s2-w0", c, 0.2)
    f.fade_in("#s2-w1", c + 0.2, 0.3)
    f.appear("#s2-run1", c + 0.1, 0.45, 14)
    f.sound("pop", c + 0.1, 0.5)
    c = f.cue(i, "can score a bit differently")
    f.draw("#s2-sc0", c, 0.6)
    f.draw("#s2-sc1", c + 0.1, 0.6)
    f.sound("tick", c + 0.3, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 3 · measuring the luck
REFS = [("2B", "GGUF"), ("2B", "MLX"), ("4B", "GGUF"), ("4B", "MLX")]


def scene3(f):
    i, S = 2, f.S[2]
    b = [g("s3-k", kicker(960, 140, "So we measure the luck itself", MUTED, "middle"), 'opacity="0"'),
         g("s3-rk", kicker(960, 214, "The four full-size models", MUTED, "middle"), 'opacity="0"')]
    for k, (size, fmt) in enumerate(REFS):
        cx = 480 + k * 320
        b.append(g(f"s3-ref{k}", f'<rect x="{cx - 140}" y="240" width="280" height="110" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + text(cx - 70, 310, size, 44, SERIF, INK, "middle") + tag(cx + 52, 295, fmt, 130, 48, 28), 'opacity="0"'))
    b.append(label_box("s3-run1", 420, 410, 480, 120, "Run 1", "the main run", 40))
    b.append(label_box("s3-run2", 1020, 410, 480, 120, "Run 2", "new random draws", 40))
    b.append(code_chip("s3-half", 700, 590, 520, "On the same half of the questions", 30, weight=600))
    b.append(g("s3-ex", kicker(530, 664, "Example scores", MUTED), 'opacity="0"'))
    for k, (y, w) in enumerate(((700, 700), (760, 640))):
        b.append(g(f"s3-bl{k}", text(500, y + 10, f"Run {k + 1}", 28, SANS, MUTED, "end", 500), 'opacity="0"'))
        b.append(f'<line id="s3-b{k}" x1="530" y1="{y}" x2="{530 + w}" y2="{y}" stroke="{REF}" stroke-width="28"/>')
    b.append(g("s3-gap", f'<line x1="1170" y1="690" x2="1170" y2="820" stroke="{INK}" stroke-width="2" stroke-dasharray="5 5"/>'
               f'<line x1="1230" y1="690" x2="1230" y2="820" stroke="{INK}" stroke-width="2" stroke-dasharray="5 5"/>'
               f'<path d="M1170 820 H1230" stroke="{INK}" stroke-width="3"/>'
               + text(1256, 828, "how far apart", 30, SANS, INK, "start", 600), 'opacity="0"'))

    f.appear("#s3-k", S + 0.35, 0.45, 10)
    c = f.cue(i, "We run the four full-size models")
    f.appear("#s3-rk", c - 0.1, 0.4, 8)
    for k in range(4):
        f.appear(f"#s3-ref{k}", c + k * 0.1, 0.45, 14)
    f.sound("rise", c, 0.45)
    c = f.cue(i, "a second time")
    f.pop("#s3-run1", c - 0.1, 0.45, 0.85)
    f.pop("#s3-run2", c + 0.1, 0.45, 0.85)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "with new random draws")
    f.to("#s3-run2", {"y": -8, "duration": 0.22, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, c)
    f.sound("tick", c, 0.45)
    c = f.cue(i, "on half of the questions")
    f.pop("#s3-half", c, 0.4, 0.85)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "how far apart")
    f.fade_in("#s3-ex, #s3-bl0, #s3-bl1", c - 0.6, 0.35)
    f.draw("#s3-b0", c - 0.5, 0.6)
    f.draw("#s3-b1", c - 0.4, 0.6)
    f.appear("#s3-gap", c + 0.2, 0.4, 6)
    f.sound("tick", c + 0.2, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 4 · the noise floor
def scene4(f):
    i, S = 3, f.S[3]
    b = [g("s4-k", kicker(960, 140, "The noise floor", MUTED, "middle"), 'opacity="0"'),
         f'<rect id="s4-band" x="{BAND_X[0]}" y="{AXIS_Y - 100}" width="{BAND_X[1] - BAND_X[0]}" height="200" rx="10" fill="{BAND}"/>',
         g("s4-axis", axis("s4", band=False), 'opacity="0"'),
         g("s4-bl", kicker(ZERO, AXIS_Y - 124, "Noise floor", INK, "middle"), 'opacity="0"'),
         g("s4-line", text(960, 730, "How much a score can move by luck alone", 44, SERIF, INK, "middle"), 'opacity="0"')]
    f.appear("#s4-k", S + 0.3, 0.45, 10)
    f.fade_in("#s4-axis", S + 0.35, 0.45)
    c = f.cue(i, "the noise floor")
    f.fromTo("#s4-band", {"scaleX": 0, "opacity": 0, "transformOrigin": "50% 50%"},
             {"scaleX": 1, "opacity": 1, "duration": 0.7, "ease": "power3.out"}, c - 0.2)
    f.appear("#s4-bl", c, 0.4, 8)
    f.sound("glow", c, 0.55)
    c = f.cue(i, "how much a score")
    f.appear("#s4-line", c, 0.5, 12)
    return "".join(b)


# ---------------------------------------------------------------- 5 · when a difference counts (held)
INSIDE, OUTSIDE = (850, 925, 1010, 1095), (520, 1420)


def scene5(f):
    i, S = 4, f.S[4]
    b = [g("s5-k", kicker(960, 140, "When does a difference count?", MUTED, "middle"), 'opacity="0"'),
         g("s5-ex", kicker(260, 226, "Example: differences between two packings", MUTED), 'opacity="0"'),
         axis("s5"),
         g("s5-bl", kicker(ZERO, AXIS_Y - 124, "Noise floor", INK, "middle"))]
    for k, x in enumerate(INSIDE):
        b.append(f'<circle id="s5-in{k}" cx="{x}" cy="{AXIS_Y}" r="17" fill="{INK}" opacity="0"/>')
    for k, x in enumerate(OUTSIDE):
        b.append(f'<circle id="s5-out{k}" cx="{x}" cy="{AXIS_Y}" r="17" fill="{INK}" opacity="0"/>')
        b.append(f'<circle id="s5-ring{k}" cx="{x}" cy="{AXIS_Y}" r="32" fill="none" stroke="{INK}" stroke-width="3" opacity="0"/>')
        b.append(g(f"s5-ol{k}", text(x, AXIS_Y + 120, "Counts", 32, SANS, INK, "middle", 700), 'opacity="0"'))
    b.append(g("s5-il", text(ZERO, AXIS_Y + 150, "Could be luck", 32, SANS, MUTED, "middle", 600), 'opacity="0"'))

    t0 = S + 0.5
    f.fade_in("#s5-k, #s5-ex", t0, 0.4)
    for k in range(len(INSIDE)):
        f.pop(f"#s5-in{k}", t0 + 0.2 + k * 0.08, 0.35, 0.5)
    for k in range(len(OUTSIDE)):
        f.pop(f"#s5-out{k}", t0 + 0.5 + k * 0.08, 0.35, 0.5)
    f.sound("tick", t0 + 0.2, 0.45)
    c = f.cue(i, "outside that band")
    f.pop("#s5-ring0, #s5-ring1", c, 0.45, 0.6)
    f.appear("#s5-ol0, #s5-ol1", c + 0.1, 0.4, 8)
    f.sound("glow", c, 0.6)
    c = f.cue(i, "could be luck")
    f.to(", ".join(f"#s5-in{k}" for k in range(len(INSIDE))), {"opacity": 0.3, "duration": 0.5, "ease": "power1.out"}, c - 0.3)
    f.appear("#s5-il", c - 0.2, 0.4, 8)
    f.sound("tap", c, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 6 · a second check: re-draws
COLS = [1, 2, 3, 5, 7, 8, 9, 8, 7, 5, 3, 2, 1]          # an example shape for the re-draws


def scene6(f):
    i, S = 5, f.S[5]
    b = [g("s6-k", kicker(960, 140, "A second check", MUTED, "middle"), 'opacity="0"'),
         axis("s6"),
         f'<line id="s6-zero" x1="{ZERO}" y1="300" x2="{ZERO}" y2="{AXIS_Y}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7" opacity="0"/>',
         g("s6-zl", text(ZERO, 286, "zero", 28, SANS, INK, "middle", 600), 'opacity="0"'),
         f'<circle id="s6-dot" cx="1420" cy="{AXIS_Y}" r="17" fill="{INK}"/>',
         g("s6-rk", kicker(1420, 236, "10,000 re-draws · example shape", MUTED, "middle"), 'opacity="0"')]
    dots = []
    x0 = 1420 - (len(COLS) - 1) * 13
    for c, n in enumerate(COLS):
        for r in range(n):
            dots.append(f'<circle class="s6-rd" cx="{r2(x0 + c * 26)}" cy="{AXIS_Y - 36 - r * 19}" r="7.5" fill="{FAINT}" opacity="0"/>')
    b.append("".join(dots))
    b.append(g("s6-ok", f'<rect x="1150" y="660" width="540" height="96" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + check_mark(1200, 708, 22) + text(1240, 719, "Clear of zero", 34, SANS, INK, "start", 700), 'opacity="0"'))
    b.append(g("s6-note", text(1420, 800, "almost every re-draw on one side", 28, SANS, MUTED, "middle", 500), 'opacity="0"'))

    f.appear("#s6-k", S + 0.35, 0.45, 10)
    c = f.cue(i, "We re-draw the questions")
    f.appear("#s6-rk", c - 0.1, 0.4, 8)
    f.fromTo(".s6-rd", {"opacity": 0, "scale": 0.3, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.25, "stagger": 0.022, "ease": "power2.out"}, c)
    f.sound("drag", c, 0.4)
    c = f.cue(i, "the same side of zero")
    f.fade_in("#s6-zero", c - 0.5, 0.35)
    f.fade_in("#s6-zl", c - 0.5, 0.35)
    f.pop("#s6-ok", c, 0.45, 0.85)
    f.appear("#s6-note", c + 0.2, 0.4, 6)
    f.sound("success", c + 0.1, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 7 · reported either way
def scene7(f):
    i, S = 6, f.S[6]
    b = [g("s7-k", kicker(960, 140, "Reported either way", MUTED, "middle"), 'opacity="0"')]
    for k, (cx, head, lines) in enumerate(((600, "Clears both checks", ["A difference"]),
                                           (1320, "Misses either check", ["No difference", "beyond luck"]))):
        body = (f'<rect x="{cx - 320}" y="270" width="640" height="380" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                + kicker(cx, 350, head, MUTED, "middle"))
        top = 500 if len(lines) == 1 else 470
        body += "".join(text(cx, top + j * 76, s, 60, SERIF, INK, "middle") for j, s in enumerate(lines))
        b.append(g(f"s7-c{k}", body, 'opacity="0"'))
    b.append(g("s7-same", text(960, 760, "Both answers are reported the same way", 32, SANS, MUTED, "middle", 500), 'opacity="0"'))
    f.appear("#s7-k", S + 0.35, 0.45, 10)
    f.appear("#s7-c0", S + 0.5, 0.5, 18)
    f.sound("rise", S + 0.5, 0.45)
    c = f.cue(i, "misses either check")
    f.appear("#s7-c1", c - 0.1, 0.5, 18)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "as no difference beyond luck")
    f.to("#s7-c1", {"y": -10, "duration": 0.25, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, c)
    f.appear("#s7-same", c + 0.3, 0.45, 8)
    f.sound("glow", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 8 · next time, and the end card
def scene8(f):
    i, S = 7, f.S[7]
    env = (f'<rect x="830" y="300" width="260" height="170" rx="10" fill="{PANEL}" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M830 304 L960 400 L1090 304" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    b = [g("s8-env", env + g("s8-date", f'<rect x="990" y="418" width="120" height="44" rx="6" fill="{PANEL}" stroke="{INK}" stroke-width="3" '
                             f'transform="rotate(-8 1050 440)"/>'
                             + text(1050, 450, "DATED", 24 + 4, SANS, INK, "middle", 700, 'transform="rotate(-8 1050 440)"'),
                             'opacity="0"'), 'opacity="0"'),
         g("s8-next", kicker(960, 560, "Next episode", MUTED, "middle")
           + text(960, 640, "Calling our shot", 64, SERIF, INK, "middle"), 'opacity="0"'),
         end_card_svg("s8", "Terms made simple · Episode 7")]
    c = f.cue(i, "Next time")
    f.appear("#s8-env", c - 0.1, 0.55, 30)
    f.sound("rise", c - 0.1, 0.5)
    c = f.cue(i, "calling our shot")
    f.appear("#s8-next", c - 0.1, 0.55, 16)
    f.sound("pop", c, 0.6)
    c = f.cue(i, "the rules came first")
    f.pop("#s8-date", c, 0.4, 0.6)
    f.sound("strike", c, 0.45)
    t = f.vo_end(i) + 0.45
    f.fade_out("#s8-env", t - 0.35, 0.35)
    f.fade_out("#s8-next", t - 0.35, 0.35)
    end_card(f, i, "s8", "", t)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
