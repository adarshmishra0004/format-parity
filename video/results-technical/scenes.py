"""Results, builder cut: sixteen scenes, one per narration line in SCRIPT.md (storyboard: STORYBOARD.md).

Built by the kit:  python3 -I kit/make.py results-technical video   (or any other step; see kit/make.py)
Every number on screen is read from ../../data/claims.json through ../results.py (n() for text, est()/ci() and the
claim records for geometry); none is typed here. Each findings scene carries a chip saying how strongly its claim
may be put (docs/STORY.md).
"""
from filmkit import g, r2, text, words_text, say_words
from series import BAND, CODE, GGUF, INK, MLX, MONO, MUTED, PANEL, REF, RULE, SANS, SERIF, check_mark, credit, kicker, tag, tw
from starthere import laptop, seal, terminal
from results import C, CHART_IDS, SIZES, _cells, cfg, ci, display, est, n, verdict
from resultsdraw import grow_x, grow_y, head as _head, show_head

TITLE = "Format Parity · What we found: it's not the format, it's the bits (builder cut)"

N = 16
LEAD = [0.7] + [0.6] * 15
TAIL = [1.2, 1.2, 1.3, 1.4, 2.6, 1.6, 1.3, 1.4, 1.4, 1.3, 1.4, 1.3, 1.6, 1.2, 1.2, 5.0]
SEAM = ["cut"] + ["fade"] * 15
HOLD = {4}
NO_CAPTION = {(0, 1), (4, 1), (4, 2), (13, 0), (15, 0), (15, 1)}
DISPLAY = sorted(display("results-technical") + [
    ("Kwen three point five", "Qwen3.5"), ("an M five Pro", "an M5 Pro"), ("twenty-four gigabytes", "24 gigabytes"),
    ("two, four and nine billion weights", "2, 4 and 9 billion weights"), ("llama dot C P P", "llama.cpp"),
    ("Q four K M", "Q4_K_M"), ("M-X-F-P four", "MXFP4"), ("group size thirty-two", "group size 32"),
    ("group size sixty-four", "group size 64"), ("for sixty-four", "for 64"), ("eight-bit", "8-bit"), ("four-bit", "4-bit"),
    ("B-F-C-L", "BFCL"), ("Tau two bench", "τ²-bench"), ("State Carry", "StateCarry"), ("ninety-five percent", "95%"),
    ("twelve tests", "12 tests"), ("Eye-matrix", "imatrix"), ("D-W-Q", "DWQ"), ("H zero", "H0"),
    ("four k to sixty-four k tokens", "4k to 64k tokens"), ("thirty-two k", "32k"), ("a hundred percent", "100%"),
    ("two of three sizes", "2 of 3 sizes"), ("five real bits", "5 real bits"), ("two B", "2B"), ("four B", "4B"), ("nine B", "9B"),
], key=lambda p: -len(p[0]))

BNAME = {"bfcl": "BFCL", "tau2": "τ²-bench", "statecarry": "StateCarry"}
FCOL = {"gguf": GGUF, "mlx": MLX}
FNAME = {"gguf": "GGUF", "mlx": "MLX"}


def head(p, k, s, chip=None):
    return _head(p, N, k, s, chip)


def pulse(f, sel, t, s=1.15):
    f.fromTo(sel, {"scale": 1, "transformOrigin": "50% 50%"}, {"scale": s, "duration": 0.24, "yoyo": True, "repeat": 1}, t)


# ---------------------------------------------------------------- 1 · the question
def scene1(f):
    i = 0
    q = "At the same real size, does that choice change how well the agent works?"
    cur = f'<path d="M0 0 L0 34 L9 26 L15 40 L21 37 L15 24 L27 24 Z" fill="{INK}" stroke="#ffffff" stroke-width="2"/>'
    b = [head("s1", 0, "Shipping an agent on a Mac"),
         g("s1-win", kicker(460, 236, "Example", MUTED)
           + f'<rect x="460" y="252" width="1000" height="420" rx="18" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + f'<path d="M478 252 H1442 a18 18 0 0 1 18 18 V306 H460 V270 a18 18 0 0 1 18 -18 Z" fill="{CODE}"/>'
           + "".join(f'<circle cx="{x}" cy="279" r="8" fill="{RULE}"/>' for x in (494, 520, 546))
           + text(580, 290, "agent setup", 28, SANS, MUTED, "start", 500)
           + text(520, 384, "model file:", 30, MONO, INK, "start", 500), 'opacity="0"'),
         g("s1-tabs", tag(760, 482, "MLX", 240, 76, 36) + tag(1160, 482, "GGUF", 240, 76, 36), 'opacity="0"'),
         g("s1-cur", f'<g transform="translate(950 520)">{cur}</g>', 'opacity="0"'),
         g("s1-eq", f'<rect x="620" y="424" width="280" height="116" rx="14" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>'
           + f'<rect x="1020" y="424" width="280" height="116" rx="14" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>'
           + text(960, 610, "same real size", 30, SANS, INK, "middle", 600), 'opacity="0"'),
         g("s1-seal", seal(1640, 340, 40) + text(1640, 430, "sealed 5 Dec 2026", 28, SANS, INK, "middle", 600)
           + text(1640, 468, "prereg-v1", 28, MONO, MUTED, "middle", 500), 'opacity="0"'),
         words_text("s1-q", 960, 790, q, 40, SERIF, INK)]
    show_head(f, "s1", f.S[i] + 0.1, chip=False)
    c = f.cue(i, "If you ship an agent")
    f.fade_in("#s1-win", c, 0.5)
    f.sound("open", c, 0.4)
    c = f.cue(i, "you choose a file format")
    f.appear("#s1-tabs", c, 0.45, 12)
    f.sound("drop", c, 0.5)
    c = f.cue(i, "M-L-X or G-G-U-F")
    f.fromTo("#s1-cur", {"opacity": 0, "x": 0}, {"opacity": 1, "x": -180, "duration": 0.6, "ease": "power2.inOut"}, c - 0.2)
    f.to("#s1-cur", {"x": 220, "duration": 0.7, "ease": "power2.inOut"}, c + 0.7)
    f.to("#s1-cur", {"x": 20, "duration": 0.6, "ease": "power2.inOut"}, c + 1.6)
    f.sound("tick", c + 0.5, 0.3)
    c = f.cue(i, "At the same real size")
    f.appear("#s1-eq", c, 0.45, 6)
    f.sound("glow", c, 0.4)
    say_words(f, i, 1, "s1-q", q)
    c = f.cue(i, "before we saw a single result")
    f.pop("#s1-seal", c, 0.45, 1.5)
    f.sound("land", c, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 2 · the setup
def scene2(f):
    i = 1
    lines = ["Apple M5 Pro · 24 GB", "Qwen3.5 · 2B · 4B · 9B", "llama.cpp 1715275 · mlx 0.32.5 · mlx-lm 0.32.2"]
    b = [head("s2", 1, "The setup"),
         g("s2-card", f'<rect x="460" y="250" width="1000" height="380" rx="18" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>', 'opacity="0"')]
    for k, s in enumerate(lines):
        b.append(g(f"s2-l{k}", text(510, 350 + k * 100, s, 32, MONO, INK, "start", 500), 'opacity="0"'))
    b.append(g("s2-n", text(960, 770, n("graded"), 96, SERIF, INK, "middle"), 'opacity="0"'))
    b.append(g("s2-nl", text(960, 826, "graded attempts", 30, SANS, MUTED, "middle", 500), 'opacity="0"'))
    c = f.cue(i, "The setup")
    show_head(f, "s2", c - 0.1, chip=False)
    f.fade_in("#s2-card", c, 0.4)
    for k, phrase in enumerate(("one Mac, an M five Pro", "One model family", "Pinned versions")):
        t = f.cue(i, phrase)
        f.fromTo(f"#s2-l{k}", {"opacity": 0, "x": -16}, {"opacity": 1, "x": 0, "duration": 0.4, "ease": "power2.out"}, t)
        f.sound("tap", t, 0.4)
    c = f.cue(i, "In all")
    f.pop("#s2-n", c + 0.3, 0.5, 0.8)
    f.appear("#s2-nl", c + 0.8, 0.4, 6)
    f.sound("rise", c + 0.3, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 3 · the primary pair
def scene3(f):
    i = 2
    x0, per = 420, 200                                   # 0 bits at x0, 200 px a bit
    X = lambda v: r2(x0 + v * per)
    vg, vm = est(f"bpw/{cfg('4B', 'gguf', 'Q4_K_M')}"), est(f"bpw/{cfg('4B', 'mlx', '4bit-gs32')}")
    ax = [f'<line x1="{x0}" y1="490" x2="{X(6)}" y2="490" stroke="{INK}" stroke-width="3"/>']
    for v in range(7):
        ax.append(f'<line x1="{X(v)}" y1="480" x2="{X(v)}" y2="500" stroke="{INK}" stroke-width="3"/>' + text(X(v), 534, str(v), 28, SANS, MUTED, "middle", 500))
    ax.append(text(960, 578, "bits per weight, measured · Qwen3.5-4B", 30, SANS, MUTED, "middle", 500))
    b = [head("s3", 2, "The primary pair"), g("s3-ax", "".join(ax), 'opacity="0"')]
    for k, (rt, name, v, key, y) in enumerate((("gguf", "GGUF Q4_K_M", vg, "bpw_4b_Q4_K_M", 330),
                                               ("mlx", "MLX 4bit-gs32", vm, "bpw_4b_gs32", 420))):
        b.append(g(f"s3-n{k}", text(x0 - 20, y + 10, name, 30, SANS, INK, "end", 600), 'opacity="0"'))
        b.append(f'<rect id="s3-b{k}" x="{x0}" y="{y - 28}" width="{r2(v * per)}" height="56" rx="8" fill="{FCOL[rt]}" opacity="0"/>')
        b.append(g(f"s3-v{k}", text(r2(X(v) + 18), y + 11, n(key), 32, SANS, INK, "start", 700), 'opacity="0"'))
    for k, (rt, label, cx) in enumerate((("gguf", "GGUF reference: BF16", 700), ("mlx", "MLX reference: bf16", 1220))):
        b.append(g(f"s3-r{k}", f'<rect x="{cx - 220}" y="640" width="440" height="88" rx="14" fill="{PANEL}" stroke="{FCOL[rt]}" stroke-width="4"/>'
                   + text(cx, 695, label, 30, SANS, INK, "middle", 600), 'opacity="0"'))
    b.append(g("s3-9b", text(960, 800, "9B: each engine's 8-bit copy (Q8_0 · MLX 8-bit)", 30, SANS, MUTED, "middle", 500), 'opacity="0"'))
    c = f.cue(i, "The primary pair")
    show_head(f, "s3", c - 0.1, chip=False)
    f.fade_in("#s3-ax", c + 0.3, 0.4)
    for k, phrase in enumerate(("Q four K M against", "M-L-X four-bit, group size thirty-two")):
        t = f.cue(i, phrase)
        f.fade_in(f"#s3-n{k}", t, 0.3)
        grow_x(f, f"#s3-b{k}", t, 0.8)
        f.fade_in(f"#s3-v{k}", t + 0.7, 0.3)
        f.sound("whoosh", t, 0.35)
    c = f.cue(i, "On the four B")
    pulse(f, "#s3-v0", c + 0.6)
    pulse(f, "#s3-v1", c + 1.6)
    c = f.cue(i, "Each file is judged against its own engine's reference")
    f.fromTo("#s3-r0,#s3-r1", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0, "duration": 0.45, "stagger": 0.2, "ease": "power3.out"}, c)
    f.sound("drop", c, 0.5)
    c = f.cue(i, "the nine B's is its eight-bit copy")
    f.appear("#s3-9b", c, 0.4, 6)
    return "".join(b)


# ---------------------------------------------------------------- 4 · the rule
def scene4(f):
    i = 3
    cards = [("BFCL", "tool calls"), ("τ²-bench", "customer-service chats"), ("StateCarry", "facts that change mid-chat")]
    b = [head("s4", 3, "The rule, sealed in advance")]
    for k, (t, sub) in enumerate(cards):
        cx = 440 + k * 520
        b.append(g(f"s4-c{k}", f'<rect x="{cx - 230}" y="246" width="460" height="116" rx="14" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                   + text(cx, 294, t, 32, SANS, INK, "middle", 700) + text(cx, 338, sub, 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    b.append(g("s4-eq", text(960, 446, "effect = MLX file's loss − GGUF file's loss", 40, SERIF, INK, "middle"), 'opacity="0"'))
    b.append(g("s4-eqs", text(960, 490, "each loss measured against its own engine's reference", 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    b.append(g("s4-band", f'<rect x="840" y="578" width="240" height="64" rx="8" fill="{BAND}"/>'
               + text(960, 566, "noise floor", 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    b.append(g("s4-ax", f'<line x1="460" y1="610" x2="1460" y2="610" stroke="{INK}" stroke-width="3"/>'
               + f'<line x1="960" y1="596" x2="960" y2="624" stroke="{INK}" stroke-width="3"/>' + text(960, 664, "0", 28, SANS, MUTED, "middle", 500),
               'opacity="0"'))
    b.append(g("s4-ex", kicker(1270, 566, "Example", MUTED, "middle")
               + f'<line x1="1150" y1="610" x2="1390" y2="610" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
               + f'<circle cx="1270" cy="610" r="12" fill="{INK}"/>', 'opacity="0"'))
    for k, t in enumerate(("CI excludes 0", "clears the floor", "Holm across 12 tests")):
        w = tw(t, 30) + 96
        cx = 520 + k * 440
        b.append(g(f"s4-p{k}", f'<rect x="{r2(cx - w / 2)}" y="704" width="{r2(w)}" height="64" rx="32" fill="{PANEL}" stroke="{INK}" stroke-width="2.5"/>'
                   + check_mark(r2(cx - w / 2 + 34), 736, 16) + text(r2(cx - w / 2 + 62), 746, t, 30, SANS, INK, "start", 600), 'opacity="0"'))
    show_head(f, "s4", f.cue(i, "Three benchmarks") - 0.1, chip=False)
    for k, phrase in enumerate(("B-F-C-L for tool calls", "Tau two bench for customer-service chats", "State Carry for facts")):
        t = f.cue(i, phrase)
        f.appear(f"#s4-c{k}", t, 0.4, 12)
        f.sound("tap", t, 0.4)
    c = f.cue(i, "The effect is a difference of damage")
    f.appear("#s4-eq", c, 0.45, 8)
    f.appear("#s4-eqs", f.cue(i, "the M-L-X file's loss, minus"), 0.4, 6)
    c = f.cue(i, "ninety-five percent interval excludes zero")
    f.fade_in("#s4-ax", c - 0.4, 0.3)
    f.fromTo("#s4-ex", {"opacity": 0, "x": -60}, {"opacity": 1, "x": 0, "duration": 0.6, "ease": "power3.out"}, c - 0.2)
    f.appear("#s4-p0", c + 0.6, 0.4, 8)
    f.sound("tick", c + 0.6, 0.4)
    c = f.cue(i, "clears a measured noise floor")
    f.fade_in("#s4-band", c, 0.4)
    f.appear("#s4-p1", c + 0.4, 0.4, 8)
    f.sound("tick", c + 0.4, 0.4)
    c = f.cue(i, "survives Holm correction")
    f.appear("#s4-p2", c + 0.2, 0.4, 8)
    f.sound("success", c + 0.3, 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 5 · the answer (held)
def scene5(f):
    i = 4
    b = [head("s5", 4, "What we found"),
         words_text("s5-a", 960, 430, "It's not the format.", 112, SERIF, INK),
         words_text("s5-b", 960, 610, "It's the bits.", 140, SERIF, INK, "middle", 600),
         f'<line id="s5-u1" x1="560" y1="660" x2="960" y2="660" stroke="{GGUF}" stroke-width="10" stroke-linecap="round"/>',
         f'<line id="s5-u2" x1="960" y1="660" x2="1360" y2="660" stroke="{MLX}" stroke-width="10" stroke-linecap="round"/>']
    show_head(f, "s5", f.cue(i, "The answer, in one line") - 0.1, chip=False)
    say_words(f, i, 1, "s5-a", "It's not the format.")
    say_words(f, i, 2, "s5-b", "It's the bits.")
    c = f.cue(i, "It's the bits", after=True)
    f.draw("#s5-u1", c, 0.5)
    f.draw("#s5-u2", c + 0.15, 0.5)
    f.sound("glow", c, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 6 · H1 and H0: the forest plot
def scene6(f):
    i = 5
    cells = _cells()
    X = lambda pp: r2(1100 + pp * 1000 / 120)           # −60 … +60 points over x 600 … 1600
    y0, dy = 270, 44
    ax = [f'<line x1="1100" y1="246" x2="1100" y2="{y0 + dy * (len(cells) - 1) + 22}" stroke="{REF}" stroke-width="2" stroke-dasharray="6 6"/>',
          f'<line x1="600" y1="614" x2="1600" y2="614" stroke="{INK}" stroke-width="3"/>']
    for v in (-60, -30, 0, 30, 60):
        ax.append(f'<line x1="{X(v)}" y1="604" x2="{X(v)}" y2="624" stroke="{INK}" stroke-width="3"/>' + text(X(v), 656, f"{v:+d}".replace("-", "−") if v else "0", 28, SANS, MUTED, "middle", 500))
    ax.append(text(1100, 698, "MLX damage − GGUF damage, in points · grey: each cell's noise floor", 28, SANS, MUTED, "middle", 500))
    b = [head("s6", 5, "H1 · a format effect?", "reg"), g("s6-ax", "".join(ax), 'opacity="0"')]
    hl = None
    for k, (s, bn) in enumerate(cells):
        x = C[f"H1/{s}/{bn}"]
        y = y0 + k * dy
        fl, (lo, hi), e = 100 * x["floor"], (100 * v for v in x["ci"]), 100 * x["estimate"]
        b.append(g(f"s6-r{k}", text(570, y + 10, f"{s} · {BNAME[bn]}", 28, SANS, INK, "end", 600)
                   + f'<rect x="{X(-fl)}" y="{y - 15}" width="{r2(X(fl) - X(-fl))}" height="30" rx="4" fill="{BAND}"/>'
                   + f'<line x1="{X(lo)}" y1="{y}" x2="{X(hi)}" y2="{y}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
                   + f'<circle cx="{X(e)}" cy="{y}" r="8" fill="{INK}"/>', 'opacity="0"'))
        if bn == "bfcl":
            b.append(g(f"s6-u{s}", text(r2(X(hi) + 14), y + 10, n(f"h1_bfcl_upper_{s}"), 28, SANS, INK, "start", 700), 'opacity="0"'))
        if (s, bn) == ("9B", "statecarry"):
            hl = y
    b.append(g("s6-hl", f'<rect x="330" y="{hl - 22}" width="1340" height="44" rx="10" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 7"/>',
               'opacity="0"'))
    b.append(g("s6-note", text(960, 760, f"9B · StateCarry: {n('h1_9b_sc_est')}, under its {n('h1_9b_sc_floor')} floor · Holm p = {n('h1_9b_sc_p')}",
                               30, SANS, INK, "middle", 600), 'opacity="0"'))
    h0 = f"H0: the two full-size references agree in {n('h0_holds')} of {n('h0_cells')} cells"
    w = tw(h0, 30) + 110
    b.append(g("s6-h0", f'<rect x="{r2(960 - w / 2)}" y="800" width="{r2(w)}" height="64" rx="32" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
               + check_mark(r2(960 - w / 2 + 38), 832, 17) + text(r2(960 - w / 2 + 70), 842, h0, 30, SANS, INK, "start", 600), 'opacity="0"'))
    c = f.cue(i, "H1, a format effect")
    show_head(f, "s6", c - 0.1)
    f.fade_in("#s6-ax", c + 0.3, 0.5)
    c = f.cue(i, "all eight cells sit inside")
    f.fromTo(",".join(f"#s6-r{k}" for k in range(len(cells))), {"opacity": 0, "x": -12},
             {"opacity": 1, "x": 0, "duration": 0.35, "stagger": 0.4, "ease": "power2.out"}, c - 0.2)
    f.sound("drag", c, 0.4)
    others = ",".join(f"#s6-r{k}" for k, (_, bn) in enumerate(cells) if bn != "bfcl")
    f.to(others, {"opacity": 0.35, "duration": 0.4}, f.cue(i, "rule out an M-L-X penalty"))
    for s, phrase in (("2B", "eleven point four points at two B"), ("4B", "five point eight at four B"), ("9B", "three point seven at nine B")):
        t = f.cue(i, phrase)
        f.appear(f"#s6-u{s}", t, 0.35, 6)
        f.sound("tap", t, 0.35)
    c = f.cue(i, "three point seven at nine B", after=True)
    pulse(f, "#s6-u2B,#s6-u4B,#s6-u9B", c + 0.1, 1.12)
    f.to(others, {"opacity": 1, "duration": 0.5}, c + 1.9)
    c = f.cue(i, "One cell leaned")
    f.fade_in("#s6-hl", c, 0.4)
    f.appear("#s6-note", f.cue(i, "It stayed under"), 0.45, 8)
    f.sound("pop", c, 0.4)
    c = f.cue(i, "And H zero holds")
    f.appear("#s6-h0", c, 0.45, 8)
    f.sound("success", c + 0.4, 0.4)
    pulse(f, "#s6-h0", f.cue(i, "six of six cells"), 1.05)
    return "".join(b)


# ---------------------------------------------------------------- 7 · four-bit is not one size
RULER = [("Q4_K_M", "gguf", "Q4_K_M", "Q4_K_M", "Q four K M keeps"), ("gs64", "mlx", "4bit-gs64", "4bit-gs64", "M-L-X's default four-bit"),
         ("gs32", "mlx", "4bit-gs32", "4bit-gs32", "group size thirty-two, five point oh oh"), ("mxfp4", "mlx", "mxfp4", "mxfp4", "M-X-F-P four")]


def scene7(f):
    i = 6
    x0, x1, lo, hi = 300, 1620, 4.0, 5.5
    X = lambda v: r2(x0 + (v - lo) / (hi - lo) * (x1 - x0))
    ax = [f'<line x1="{x0}" y1="640" x2="{x1}" y2="640" stroke="{INK}" stroke-width="3"/>']
    for v in (4.0, 4.5, 5.0, 5.5):
        ax.append(f'<line x1="{X(v)}" y1="630" x2="{X(v)}" y2="652" stroke="{INK}" stroke-width="3"/>' + text(X(v), 690, f"{v:.1f}", 28, SANS, MUTED, "middle", 500))
    b = [head("s7", 6, "Finding 2 · 4-bit is not one size", "meas"), g("s7-ax", "".join(ax), 'opacity="0"'),
         g("s7-axl", text(960, 738, "bits per weight, measured · Qwen3.5-4B · every file sold as “4-bit”", 30, SANS, MUTED, "middle", 500),
           'opacity="0"')]
    order = sorted(RULER, key=lambda r: est(f"bpw/{cfg('4B', r[1], r[2])}"))
    pos = {}
    for rank, (key, rt, q, name, _) in enumerate(order):
        v = est(f"bpw/{cfg('4B', rt, q)}")
        cx, cy = X(v), (520 if rank % 2 == 0 else 400)
        pos[key] = cx
        b.append(g(f"s7-f{key}", f'<line x1="{cx}" y1="{cy + 44}" x2="{cx}" y2="636" stroke="{FCOL[rt]}" stroke-width="3" stroke-dasharray="6 6"/>'
                   + f'<rect x="{cx - 120}" y="{cy - 44}" width="240" height="88" rx="14" fill="{PANEL}" stroke="{FCOL[rt]}" stroke-width="4"/>'
                   + text(cx, cy - 6, name, 28, MONO, INK, "middle", 600)
                   + g(f"s7-v{key}", text(cx, cy + 32, n(f"bpw_4b_{key}"), 30, SANS, INK, "middle", 700)),
                   'opacity="0"'))
    xa, xb = pos["gs64"], pos["Q4_K_M"]
    b.append(f'<path id="s7-brp" d="M{xa} 782 v-14 H{xb} v14" fill="none" stroke="{INK}" stroke-width="3"/>')
    b.append(g("s7-br", text(r2((xa + xb) / 2), 830, "default vs default: different sizes", 30, SANS, INK, "middle", 700), 'opacity="0"'))
    c = f.cue(i, "Finding two")
    show_head(f, "s7", c - 0.1)
    f.fade_in("#s7-ax", c + 0.4, 0.4)
    for key, _, _, _, phrase in RULER:
        t = f.cue(i, phrase)
        f.appear(f"#s7-f{key}", t, 0.45, 16)
        f.sound("drop", t, 0.45)
    for key, phrase in (("Q4_K_M", "five point one nine bits"), ("gs64", "four point five oh"), ("mxfp4", "four point two five")):
        pulse(f, f"#s7-v{key}", f.cue(i, phrase), 1.2)
    c = f.cue(i, "four point two five", after=True)
    f.appear("#s7-axl", c + 0.2, 0.4, 6)
    pulse(f, ",".join(f"#s7-f{key}" for key, *_ in RULER), c + 1.6, 1.04)
    c = f.cue(i, "Pit the two defaults")
    f.draw("#s7-brp", c, 0.7)
    f.appear("#s7-br", c + 0.5, 0.4, 6)
    pulse(f, "#s7-fgs64,#s7-fQ4_K_M", c + 0.2, 1.06)
    f.sound("glow", c + 0.5, 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 8 · the blind spot
PLAIN = [("Q4_K_M", "gguf", "Q4_K_M", "GGUF Q4_K_M"), ("gs32", "mlx", "4bit-gs32", "MLX gs32"), ("gs64", "mlx", "4bit-gs64", "MLX gs64")]


def scene8(f):
    i = 7
    base, per = 760, 360                                  # 0% at y 760, 100% at y 400
    Y = lambda r: r2(base - r * per)
    b = [head("s8", 7, "Finding 3 · the blind spot", "meas"),
         g("s8-frame", f'<line x1="380" y1="{base}" x2="1540" y2="{base}" stroke="{INK}" stroke-width="3"/>'
           + f'<line x1="380" y1="{Y(1)}" x2="1540" y2="{Y(1)}" stroke="{REF}" stroke-width="3" stroke-dasharray="10 8"/>'
           + text(1556, Y(1) + 10, "100% = original", 28, SANS, MUTED, "start", 500)
           + f'<rect x="540" y="272" width="34" height="34" rx="4" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + text(588, 299, "BFCL: tool calls", 28, SANS, INK, "start", 500)
           + f'<rect x="1000" y="272" width="34" height="34" rx="4" fill="{INK}"/>'
           + text(1048, 299, "StateCarry: long chats", 28, SANS, INK, "start", 500), 'opacity="0"')]
    hi_ix = []
    for k, (key, rt, q, name) in enumerate(PLAIN):
        cx = 560 + k * 400
        b.append(g(f"s8-name{k}", text(cx, 846, name, 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
        for j, bench in enumerate(("bfcl", "statecarry")):
            cid = f"retention/{cfg('4B', rt, q)}/{bench}"
            r, (lo, hi) = est(cid), ci(cid)
            bx = cx - 120 if j == 0 else cx + 10
            col = FCOL[rt]
            fill = f'fill="{PANEL}" stroke="{col}" stroke-width="4"' if j == 0 else f'fill="{col}"'
            b.append(f'<rect id="s8-b{k}{j}" x="{bx}" y="{Y(r)}" width="110" height="{r2(base - Y(r))}" rx="6" {fill} opacity="0"/>')
            wx = bx + 55
            b.append(g(f"s8-w{k}{j}", f'<line x1="{wx}" y1="{Y(lo)}" x2="{wx}" y2="{Y(hi)}" stroke="{MUTED}" stroke-width="3"/>'
                       + f'<line x1="{wx - 12}" y1="{Y(hi)}" x2="{wx + 12}" y2="{Y(hi)}" stroke="{MUTED}" stroke-width="3"/>'
                       + f'<line x1="{wx - 12}" y1="{Y(lo)}" x2="{wx + 12}" y2="{Y(lo)}" stroke="{MUTED}" stroke-width="3"/>', 'opacity="0"'))
            b.append(g(f"s8-v{k}{j}", text(wx, 798, n(f"ret_4b_{key}_{bench}"), 28, SANS, INK, "middle", 700), 'opacity="0"'))
            if bench == "statecarry" and key in ("gs32", "gs64"):
                hi_ix.append((k, j))
                b.append(g(f"s8-h{k}{j}", f'<line x1="{wx}" y1="{Y(lo)}" x2="{wx}" y2="{Y(hi)}" stroke="{INK}" stroke-width="5"/>'
                           + f'<line x1="{wx - 14}" y1="{Y(hi)}" x2="{wx + 14}" y2="{Y(hi)}" stroke="{INK}" stroke-width="5"/>'
                           + text(wx + 24, Y(hi) + 10, f"upper {n(f'ret_4b_{key}_statecarry_hi')}", 28, SANS, INK, "start", 700), 'opacity="0"'))
    c = f.cue(i, "Finding three")
    show_head(f, "s8", c - 0.1)
    f.fade_in("#s8-frame", c + 0.4, 0.4)
    f.fade_in(",".join(f"#s8-name{k}" for k in range(3)), c + 0.6, 0.4)
    for j, phrase in ((0, "plain four-bit files kept"), (1, "On State Carry")):
        t = f.cue(i, phrase)
        grow_y(f, ",".join(f"#s8-b{k}{j}" for k in range(3)), t, 0.6, 0.15)
        f.fade_in(",".join(f"#s8-w{k}{j}" for k in range(3)), t + 0.6, 0.4)
        f.sound("rise", t, 0.4)
    f.fromTo("#s8-v00,#s8-v10,#s8-v20", {"opacity": 0}, {"opacity": 1, "duration": 0.35, "stagger": 0.25},
             f.cue(i, "ninety-six to a hundred and two percent"))
    for k, phrase in enumerate(("ninety-one point two", "eighty-six point two", "seventy-five point five percent")):
        f.appear(f"#s8-v{k}1", f.cue(i, phrase), 0.35, 6)
    c = f.cue(i, "where the last two intervals exclude")
    f.fromTo(",".join(f"#s8-h{k}{j}" for k, j in hi_ix), {"opacity": 0}, {"opacity": 1, "duration": 0.4, "stagger": 0.3}, c)
    f.sound("strike", c + 0.3, 0.4)
    c = f.cue(i, "Test the skill your agent needs")
    f.to("#s8-b00,#s8-b10,#s8-b20,#s8-w00,#s8-w10,#s8-w20", {"opacity": 0.35, "duration": 0.4}, c)
    return "".join(b)


# ---------------------------------------------------------------- 9 · calibration
CAL = {"gguf": ("Q4_K_M", "Q4_K_M-imat"), "mlx": ("4bit-gs32", "dwq-4bit-gs32")}
BWORD = {"bfcl": "tool calls", "statecarry": "long chats"}


def scene9(f):
    i = 8
    big = C[n("cal_big_which")]
    big_key = (big["size"], "gguf" if "/gguf/" in big["id"] else "mlx", big["bench"])
    b = [head("s9", 8, "Finding 4 · calibration", "pat")]
    cells = [(s, rt, bn) for s in ("2B", "4B") for rt in ("gguf", "mlx") for bn in ("bfcl", "statecarry")]
    ticks, hk = [], None
    for k, (s, rt, bn) in enumerate(cells):
        x, y = 175 + (k % 4) * 395, 262 + (k // 4) * 252
        pl = est(f"retention/{cfg(s, rt, CAL[rt][0])}/{bn}")
        ca = est(f"retention/{cfg(s, rt, CAL[rt][1])}/{bn}")
        Yc = lambda r: r2(y + 215 - (min(max(r, 0.3), 1.1) - 0.3) / 0.8 * 125)
        col = FCOL[rt]
        b.append(g(f"s9-c{k}", f'<rect x="{x}" y="{y}" width="375" height="232" rx="12" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + text(x + 16, y + 36, f"{s} {FNAME[rt]}", 28, SANS, INK, "start", 600)
                   + text(x + 16, y + 68, BWORD[bn], 28, SANS, MUTED, "start", 500)
                   + f'<line x1="{x + 100}" y1="{Yc(pl)}" x2="{x + 290}" y2="{Yc(ca)}" stroke="{col}" stroke-width="4"/>'
                   + f'<circle cx="{x + 100}" cy="{Yc(pl)}" r="9" fill="{PANEL}" stroke="{col}" stroke-width="3"/>'
                   + f'<circle cx="{x + 290}" cy="{Yc(ca)}" r="9" fill="{col}"/>', 'opacity="0"'))
        if ca > pl:
            ticks.append(k)
            b.append(g(f"s9-k{k}", check_mark(x + 345, y + 30, 15), 'opacity="0"'))
        if (s, rt, bn) == big_key:
            hk = k
            b.append(g("s9-hl", f'<rect x="{x - 4}" y="{y - 4}" width="383" height="240" rx="14" fill="none" stroke="{INK}" stroke-width="4"/>'
                       , 'opacity="0"'))
            b.append(g("s9-hp", text(x + 100, Yc(pl) - 20, n("cal_big_plain"), 28, SANS, INK, "middle", 700), 'opacity="0"'))
            b.append(g("s9-hc", text(x + 290, Yc(ca) - 18, n("cal_big_cal"), 28, SANS, INK, "middle", 700), 'opacity="0"'))
    leg = "plain → calibrated, same size on disk · most single gaps within noise"
    w = tw(leg, 28) + 90
    lx = 960 - w / 2
    b.append(g("s9-leg", f'<circle cx="{r2(lx + 14)}" cy="806" r="9" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + f'<circle cx="{r2(lx + 44)}" cy="806" r="9" fill="{INK}"/>' + text(r2(lx + 70), 816, leg, 28, SANS, INK, "start", 500), 'opacity="0"'))
    b.append(g("s9-big", text(960, 816, f"Largest gap: 2B GGUF StateCarry, {n('cal_big_plain')} → {n('cal_big_cal')}, both {n('cal_big_bpw')} bits per weight",
                              28, SANS, INK, "middle", 600), 'opacity="0"'))
    h2 = f"H2, the registered calibration test: {n('h2_verdict')} · its trigger, an H1 gap, never happened"
    w2 = tw(h2, 28) + 60
    b.append(g("s9-h2", f'<rect x="{r2(960 - w2 / 2)}" y="778" width="{r2(w2)}" height="60" rx="30" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
               + text(960, 818, h2, 28, SANS, INK, "middle", 600), 'opacity="0"'))
    c = f.cue(i, "Finding four")
    show_head(f, "s9", c - 0.1)
    c = f.cue(i, "Eye-matrix for G-G-U-F")
    f.fromTo(",".join(f"#s9-c{k}" for k in range(8)), {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0, "duration": 0.35, "stagger": 0.1,
                                                                              "ease": "power2.out"}, c)
    f.sound("drag", c, 0.4)
    f.appear("#s9-leg", f.cue(i, "At the same size on disk"), 0.4, 6)
    pulse(f, "#s9-leg", f.cue(i, "Most single gaps sit within noise"), 1.04)
    c = f.cue(i, "eight of eight comparisons")
    f.fromTo(",".join(f"#s9-k{k}" for k in ticks), {"opacity": 0, "scale": 0.5, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.3, "stagger": 0.1, "ease": "back.out(2)"}, c)
    f.sound("success", c + 0.5, 0.4)
    c = f.cue(i, "The largest gap")
    f.to(",".join(f"#s9-c{k}" for k in range(8) if k != hk) + "," + ",".join(f"#s9-k{k}" for k in ticks if k != hk), {"opacity": 0.3, "duration": 0.4}, c)
    f.fade_in("#s9-hl", c, 0.4)
    f.fade_out("#s9-leg", c, 0.3)
    f.appear("#s9-big", c + 0.3, 0.4, 6)
    f.sound("rise", c, 0.4)
    f.appear("#s9-hc", f.cue(i, "seventy point six percent"), 0.35, 6)
    f.appear("#s9-hp", f.cue(i, "thirty-eight point two"), 0.35, 6)
    c = f.cue(i, "H2, the registered calibration test")
    f.fade_out("#s9-big", c - 0.2, 0.3)
    f.appear("#s9-h2", c + 0.1, 0.45, 8)
    f.sound("tick", c, 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 10 · speed
def scene10(f):
    i = 9
    x0 = 440
    pairs = [("4B", "decode", "4B · writing (decode), tokens a second", "Median decode on the four B"),
             ("4B", "prefill", "4B · reading the prompt (prefill), tokens a second", "Prefill:"),
             ("9B", "decode", "9B · writing (decode), tokens a second", "On the nine B, decode")]
    b = [head("s10", 9, "Finding 5 · speed", "meas")]
    for k, (s, kind, title, _) in enumerate(pairs):
        y = 290 + k * 190
        q = {rt: {m: est(f"cost/{kind}_tps/{cfg(s, rt, qq)}/bfcl/{m}") for m in ("median", "q25", "q75")}
             for rt, qq in (("mlx", "4bit-gs32"), ("gguf", "Q4_K_M"))}
        top = max(q[rt]["q75"] for rt in q) * 1.12
        W = lambda v: r2(v / top * 1000)
        body = text(x0, y, title, 30, SANS, INK, "start", 600)
        b.append(g(f"s10-t{k}", body, 'opacity="0"'))
        for j, rt in enumerate(("mlx", "gguf")):
            yy = y + 50 + j * 62
            m = q[rt]
            shown = f"{int(n(f'{kind}_{s}_{rt}')):,}"
            b.append(g(f"s10-g{k}{j}", tag(330, yy, FNAME[rt], 150, 48, 28), 'opacity="0"'))
            b.append(f'<rect id="s10-b{k}{j}" x="{x0}" y="{yy - 22}" width="{W(m["median"])}" height="44" rx="8" fill="{FCOL[rt]}" opacity="0"/>')
            b.append(g(f"s10-w{k}{j}", f'<line x1="{r2(x0 + W(m["q25"]))}" y1="{yy}" x2="{r2(x0 + W(m["q75"]))}" y2="{yy}" stroke="{INK}" stroke-width="3"/>'
                       + f'<line x1="{r2(x0 + W(m["q25"]))}" y1="{yy - 12}" x2="{r2(x0 + W(m["q25"]))}" y2="{yy + 12}" stroke="{INK}" stroke-width="3"/>'
                       + f'<line x1="{r2(x0 + W(m["q75"]))}" y1="{yy - 12}" x2="{r2(x0 + W(m["q75"]))}" y2="{yy + 12}" stroke="{INK}" stroke-width="3"/>'
                       + g(f"s10-v{k}{j}", text(r2(x0 + W(m["q75"]) + 16), yy + 10, shown, 30, SANS, INK, "start", 700), 'opacity="0"'), 'opacity="0"'))
    b.append(g("s10-note", text(960, 862, "bar: median · whiskers: middle half of BFCL runs · matched pair, equal size, no H1 effect",
                                28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    c = f.cue(i, "Finding five")
    show_head(f, "s10", c - 0.1)
    f.fade_in("#s10-note", f.cue(i, "at matched size"), 0.4)
    for k, (_, _, _, phrase) in enumerate(pairs):
        t = f.cue(i, phrase)
        f.appear(f"#s10-t{k}", t - 0.2, 0.35, 6)
        f.fade_in(f"#s10-g{k}0,#s10-g{k}1", t - 0.1, 0.3)
        grow_x(f, f"#s10-b{k}0", t + 0.2, 0.8)
        grow_x(f, f"#s10-b{k}1", t + 0.5, 0.8)
        f.fade_in(f"#s10-w{k}0,#s10-w{k}1", t + 1.1, 0.35)
        f.sound("whoosh", t + 0.2, 0.35)
    for sel, phrase in (("#s10-v00", "eighty-six tokens a second"), ("#s10-v01", "against sixty-nine"),
                        ("#s10-v10", "two thousand four hundred and eighty-three"), ("#s10-v11", "one thousand five hundred and forty-one"),
                        ("#s10-v20", "fifty against"), ("#s10-v21", "against forty-four")):
        f.appear(sel, max(f.cue(i, phrase), 0) + 0.1, 0.3, 6)
    return "".join(b)


# ---------------------------------------------------------------- 11 · noise
def scene11(f):
    i = 10
    X = lambda frac: r2(360 + frac * 100 * 48)           # 0 … 25 % over x 360 … 1560
    flips = CHART_IDS["flips (RI S9, RT S11)"]
    base = [c for c in flips if c.startswith("flip_rate_baseline/")]
    quant = [c for c in flips if c.startswith("flip_rate/")]
    blo, bhi = min(est(c) for c in base), max(est(c) for c in base)
    ax = [f'<line x1="360" y1="664" x2="1560" y2="664" stroke="{INK}" stroke-width="3"/>']
    for v in range(0, 30, 5):
        ax.append(f'<line x1="{X(v / 100)}" y1="654" x2="{X(v / 100)}" y2="674" stroke="{INK}" stroke-width="3"/>' + text(X(v / 100), 708, f"{v}%", 28, SANS, MUTED, "middle", 500))
    b = [head("s11", 10, "Finding 6 · noise", "meas"),
         g("s11-axl", text(960, 752, "share of BFCL items whose outcome changed", 30, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s11-band", f'<rect x="{X(blo)}" y="394" width="{r2(X(bhi) - X(blo))}" height="52" rx="8" fill="{BAND}"/>'
           + f'<rect x="{X(blo)}" y="552" width="{r2(X(bhi) - X(blo))}" height="58" rx="8" fill="{BAND}"/>', 'opacity="0"'),
         g("s11-ax", "".join(ax), 'opacity="0"'),
         g("s11-la", text(360, 372, "A second seed of the same full-size reference", 30, SANS, INK, "start", 600), 'opacity="0"'),
         g("s11-lb", text(360, 534, "Its 4-bit files: Q4_K_M, 4bit-gs32, 4bit-gs64 at each size", 30, SANS, INK, "start", 600), 'opacity="0"')]
    for k, cid in enumerate(base):
        b.append(f'<circle id="s11-a{k}" cx="{X(est(cid))}" cy="{420 + (k % 2) * 12 - 6}" r="11" fill="{REF}" opacity="0"/>')
    for k, cid in enumerate(quant):
        rt = "gguf" if "/gguf/" in cid else "mlx"
        b.append(f'<circle id="s11-q{k}" cx="{X(est(cid))}" cy="{582 + (k % 3) * 10 - 10}" r="11" fill="{FCOL[rt]}" opacity="0"/>')
    b.append(g("s11-ra", text(r2((X(blo) + X(bhi)) / 2), 474, f"{n('flip_base_lo')}–{n('flip_base_hi')}", 28, SANS, INK, "middle", 700), 'opacity="0"'))
    qlo, qhi = min(est(c) for c in quant), max(est(c) for c in quant)
    b.append(g("s11-rb", text(r2((X(qlo) + X(qhi)) / 2), 636, f"{n('flip_q4_lo')}–{n('flip_q4_hi')}", 28, SANS, INK, "middle", 700), 'opacity="0"'))
    c = f.cue(i, "Finding six")
    show_head(f, "s11", c - 0.1)
    f.fade_in("#s11-ax", c + 0.4, 0.4)
    c = f.cue(i, "A second seed of the same full-size reference")
    f.appear("#s11-la", c, 0.4, 6)
    f.fromTo(",".join(f"#s11-a{k}" for k in range(len(base))), {"opacity": 0, "scale": 0.4, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.3, "stagger": 0.15, "ease": "back.out(2)"}, c + 0.4)
    f.sound("tap", c + 0.4, 0.4)
    f.appear("#s11-ra", f.cue(i, "nine point six to thirteen point one percent"), 0.35, 6)
    f.appear("#s11-axl", f.cue(i, "of B-F-C-L items"), 0.4, 6)
    c = f.cue(i, "the four-bit files changed")
    f.appear("#s11-lb", c - 0.2, 0.4, 6)
    f.fromTo(",".join(f"#s11-q{k}" for k in range(len(quant))), {"opacity": 0, "scale": 0.4, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.25, "stagger": 0.1, "ease": "back.out(2)"}, c + 0.2)
    f.sound("tap", c + 0.2, 0.4)
    f.appear("#s11-rb", f.cue(i, "ten point six to seventeen point nine percent"), 0.35, 6)
    c = f.cue(i, "That's why every gap had to clear")
    f.fade_in("#s11-band", c, 0.5)
    f.sound("glow", c, 0.4)
    c = f.cue(i, "a single-run gap of a few points")
    pulse(f, "#s11-band", c, 1.03)
    return "".join(b)


# ---------------------------------------------------------------- 12 · H4 and H5
def scene12(f):
    i = 11
    b = [head("s12", 11, "Two more registered tests", "reg"),
         g("s12-lt", text(520, 296, "H4 · does the gap grow with context?", 32, SANS, INK, "middle", 700), 'opacity="0"'),
         g("s12-rt", text(1390, 296, "H5 · is bigger steadily safer?", 32, SANS, INK, "middle", 700), 'opacity="0"')]
    for k, s in enumerate(SIZES):
        y = 400 + k * 110
        span = "4k → 32k" if s == "9B" else "4k → 64k"
        v = verdict(f"H4/{s}")
        w = tw(v, 28) + 40
        b.append(g(f"s12-h4{k}", f'<rect x="150" y="{y - 46}" width="750" height="80" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + text(180, y + 6, f"Qwen3.5-{s}", 30, SERIF, INK, "start")
                   + g(f"s12-sp{k}", text(430, y + 6, span, 28, MONO, INK, "start", 500))
                   + f'<rect x="{r2(880 - w)}" y="{y - 26}" width="{r2(w)}" height="44" rx="22" fill="{CODE}"/>'
                   + text(r2(880 - w / 2), y + 6, v, 28, SANS, INK, "middle", 600), 'opacity="0"'))
    base, per = 700, 2000                                # damage (fraction) to px: 10 points = 200 px
    ax = [f'<line x1="1060" y1="{base}" x2="1730" y2="{base}" stroke="{INK}" stroke-width="3"/>',
          text(1060, 352, "damage: points lost against the reference", 28, SANS, MUTED, "start", 500)]
    for v in (0, 5, 10, 15):
        y = r2(base - v / 100 * per)
        ax.append(f'<line x1="1050" y1="{y}" x2="1060" y2="{y}" stroke="{INK}" stroke-width="3"/>' + text(1040, y + 10, str(v), 28, SANS, MUTED, "end", 500))
    b.append(g("s12-ax", "".join(ax), 'opacity="0"'))
    bars = []
    for k, s in enumerate(SIZES):
        cx = 1170 + k * 240
        for j, rt in enumerate(("gguf", "mlx")):
            d = max(0.0, est(f"H5/damage/{rt}/{s}"))
            bx = cx - 74 if j == 0 else cx + 6
            bars.append(f"#s12-b{k}{j}")
            b.append(f'<rect id="s12-b{k}{j}" x="{bx}" y="{r2(base - d * per)}" width="68" height="{r2(d * per)}" rx="6" fill="{FCOL[rt]}" opacity="0"/>')
        b.append(g(f"s12-s{k}", text(cx, base + 40, s, 30, SANS, INK, "middle", 600), 'opacity="0"'))
    k4 = SIZES.index("4B")
    b.append(g("s12-hl", f'<rect x="{1170 + k4 * 240 - 94}" y="440" width="188" height="{base - 430}" rx="12" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 7"/>',
               'opacity="0"'))
    b.append(g("s12-leg", f'<rect x="1120" y="772" width="30" height="30" rx="4" fill="{GGUF}"/>' + text(1162, 797, "GGUF", 28, SANS, INK, "start", 500)
               + f'<rect x="1290" y="772" width="30" height="30" rx="4" fill="{MLX}"/>' + text(1332, 797, "MLX", 28, SANS, INK, "start", 500), 'opacity="0"'))
    h5 = f"H5: {verdict('H5')} · the 4B lost least, in both formats"
    w5 = tw(h5, 28) + 50
    b.append(g("s12-h5", f'<rect x="{r2(1390 - w5 / 2)}" y="826" width="{r2(w5)}" height="56" rx="28" fill="{INK}"/>'
               + text(1390, 864, h5, 28, SANS, "#ffffff", "middle", 600), 'opacity="0"'))
    c = f.cue(i, "Two more registered tests came back null")
    show_head(f, "s12", c - 0.1)
    c = f.cue(i, "H4:")
    f.appear("#s12-lt", c - 0.2, 0.4, 6)
    f.fromTo(",".join(f"#s12-h4{k}" for k in range(3)), {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0, "duration": 0.4, "stagger": 0.18,
                                                                                "ease": "power2.out"}, c + 0.3)
    f.sound("tick", c + 0.3, 0.4)
    pulse(f, f"#s12-sp{SIZES.index('9B')}", f.cue(i, "thirty-two k on the nine B"), 1.12)
    c = f.cue(i, "H5:")
    f.appear("#s12-rt", c - 0.2, 0.4, 6)
    f.fade_in("#s12-ax,#s12-leg," + ",".join(f"#s12-s{k}" for k in range(3)), c, 0.4)
    grow_y(f, ",".join(bars), c + 0.3, 0.5, 0.08)
    f.sound("rise", c + 0.3, 0.4)
    c = f.cue(i, "the four B lost least")
    f.fade_in("#s12-hl", c, 0.4)
    f.appear("#s12-h5", c + 0.3, 0.4, 6)
    f.sound("glow", c, 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 13 · H3, inside the model
TOKENS = [("Sure,", False), ("I'll", False), ("book", False), ("it:", False), ("book_flight", True), ("(date=", False),
          ("2027-02-01", True), (")", False)]


def scene13(f):
    i = 12
    b = [head("s13", 12, "H3 · inside the model", "reg"), g("s13-ex", kicker(200, 254, "Example reply, token by token", MUTED), 'opacity="0"')]
    x = 200
    for k, (w, dec) in enumerate(TOKENS):
        fam = MONO if ("_" in w or "=" in w or w[0].isdigit() or w == ")") else SANS
        wd = tw(w, 28, fam) + 30
        b.append(g(f"s13-t{k}", f'<rect x="{r2(x)}" y="272" width="{r2(wd)}" height="58" rx="10" fill="{PANEL}" stroke="{INK if dec else RULE}" '
                   f'stroke-width="{4 if dec else 2}"/>' + text(r2(x + wd / 2), 311, w, 28, fam, INK, "middle", 700 if dec else 400), 'opacity="0"'))
        x += wd + 12
    b.append(g("s13-dl", text(r2(x + 10), 311, "outlined: decision tokens", 28, SANS, INK, "start", 600), 'opacity="0"'))
    cells = {(s, rt): C[f"H3/matched/{s}/{rt}"] for s in SIZES for rt in ("gguf", "mlx")}
    lo = min(0.0, min(100 * c["ci"][0] for c in cells.values()))
    hi = max(100 * c["ci"][1] for c in cells.values())
    pad = 0.08 * (hi - lo)
    lo, hi = lo - pad, hi + pad
    cols = {s: 760 + k * 390 for k, s in enumerate(SIZES)}
    rows = {"gguf": 410, "mlx": 566}
    b.append(g("s13-grid", "".join(text(cx, 392, s, 30, SANS, INK, "middle", 700) for s, cx in cols.items())
               + tag(450, rows["gguf"] + 66, "GGUF", 150, 52, 28) + tag(450, rows["mlx"] + 66, "MLX", 150, 52, 28), 'opacity="0"'))
    for (s, rt), c in cells.items():
        cx, y = cols[s], rows[rt]
        x0, x1 = cx - 150, cx + 150
        X = lambda pp: r2(x0 + (pp - lo) / (hi - lo) * (x1 - x0))
        e, (a, z), fl = 100 * c["estimate"], (100 * v for v in c["ci"]), 100 * c["floor"]
        ok = c["verdict"] == "supported"
        my = y + 52
        body = (f'<rect x="{cx - 180}" y="{y}" width="360" height="140" rx="14" fill="{PANEL}" stroke="{INK if ok else RULE}" stroke-width="{3 if ok else 2}"/>'
                + f'<rect x="{X(0)}" y="{my - 14}" width="{r2(X(fl) - X(0))}" height="28" fill="{BAND}"/>'
                + f'<line x1="{X(0)}" y1="{my - 24}" x2="{X(0)}" y2="{my + 24}" stroke="{REF}" stroke-width="2" stroke-dasharray="5 5"/>'
                + f'<line x1="{X(a)}" y1="{my}" x2="{X(z)}" y2="{my}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
                + f'<circle cx="{X(e)}" cy="{my}" r="8" fill="{INK}"/>'
                + (g(f"s13-k{s}{rt}", check_mark(cx + 150, y + 24, 14), 'opacity="0"' if s == "2B" else "") if ok else ""))
        if s == "2B":
            dtxt, ctxt = n(f"h3_D_{s}_{rt}"), f"CI {n(f'h3_lo_{s}_{rt}')}–{n(f'h3_hi_{s}_{rt}')}"
            wd, wc = tw(dtxt, 28), tw(ctxt, 28)
            sx = cx - (wd + 16 + wc) / 2
            body += g(f"s13-n{s}{rt}", text(r2(sx), y + 116, dtxt, 28, SANS, INK, "start", 600), 'opacity="0"')
            body += g(f"s13-i{s}{rt}", text(r2(sx + wd + 16), y + 116, ctxt, 28, SANS, INK, "start", 500), 'opacity="0"')
        else:
            body += text(cx, y + 116, "passed" if ok else "did not pass", 28, SANS, INK if ok else MUTED, "middle", 600 if ok else 500)
        b.append(g(f"s13-c{s}{rt}", body, 'opacity="0"'))
    b.append(g("s13-diff", text(960, 756, f"MLX − GGUF difference in D: within noise at every size ({n('h3_fmt_diff_in_noise')})",
                                30, SANS, INK, "middle", 600), 'opacity="0"'))
    nsup = sum(verdict(f"H3/{s}") == "supported" for s in SIZES)
    v = f"H3: {n('h3_verdict')} · holds at {nsup} of 3 sizes ({n('h3_sizes_supported')}); the rule needs 2"
    w = tw(v, 30) + 60
    b.append(g("s13-v", f'<rect x="{r2(960 - w / 2)}" y="800" width="{r2(w)}" height="62" rx="31" fill="{INK}"/>'
               + text(960, 842, v, 30, SANS, "#ffffff", "middle", 700), 'opacity="0"'))
    c = f.cue(i, "H3 looked inside the model")
    show_head(f, "s13", c - 0.1)
    c = f.cue(i, "token by token")
    f.appear("#s13-ex", c - 0.3, 0.4, 6)
    f.fromTo(",".join(f"#s13-t{k}" for k in range(len(TOKENS))), {"opacity": 0, "y": 10},
             {"opacity": 1, "y": 0, "duration": 0.3, "stagger": 0.07, "ease": "power2.out"}, c - 0.2)
    f.sound("drag", c, 0.3)
    c = f.cue(i, "on decision tokens")
    f.appear("#s13-dl", c, 0.4, 6)
    for k, (_, dec) in enumerate(TOKENS):
        if dec:
            pulse(f, f"#s13-t{k}", c + 0.2, 1.1)
    f.sound("tap", c, 0.4)
    c = f.cue(i, "than on prose the reference was equally sure of")
    f.to(",".join(f"#s13-t{k}" for k, (_, dec) in enumerate(TOKENS) if not dec), {"y": -8, "duration": 0.22, "yoyo": True, "repeat": 1,
                                                                                    "stagger": 0.05}, c)
    c = f.cue(i, "At two B, yes")
    f.fade_in("#s13-grid", c - 0.3, 0.4)
    f.fromTo("#s13-c2Bgguf,#s13-c2Bmlx", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0, "duration": 0.4, "stagger": 0.15, "ease": "power2.out"}, c)
    f.sound("success", c + 0.3, 0.4)
    f.appear("#s13-n2Bgguf", f.cue(i, "by zero point six five points"), 0.35, 6)
    f.appear("#s13-i2Bgguf", f.cue(i, "interval zero point oh two to"), 0.35, 6)
    f.appear("#s13-n2Bmlx", f.cue(i, "and zero point nine two for M-L-X"), 0.35, 6)
    f.appear("#s13-i2Bmlx", f.cue(i, "interval zero point three three"), 0.35, 6)
    c = f.cue(i, "interval zero point three three") + 1.8
    f.fromTo("#s13-k2Bgguf,#s13-k2Bmlx", {"opacity": 0, "scale": 0.5, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.3, "stagger": 0.15, "ease": "back.out(2)"}, c)
    f.sound("success", c, 0.4)
    f.to(",".join(f"#s13-t{k}" for k in range(len(TOKENS))) + ",#s13-ex,#s13-dl", {"opacity": 0.35, "duration": 0.5}, c + 1.5)
    c = f.cue(i, "At four B only the M-L-X file passed")
    f.fromTo("#s13-c4Bgguf,#s13-c4Bmlx", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0, "duration": 0.4, "stagger": 0.15, "ease": "power2.out"}, c)
    f.sound("tick", c, 0.4)
    c = f.cue(i, "at nine B, neither")
    f.fromTo("#s13-c9Bgguf,#s13-c9Bmlx", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0, "duration": 0.4, "stagger": 0.15, "ease": "power2.out"}, c)
    f.sound("tick", c, 0.4)
    c = f.cue(i, "and the M-L-X minus G-G-U-F difference")
    f.appear("#s13-diff", c, 0.4, 6)
    c = f.cue(i, "The rule needs two of three sizes")
    f.appear("#s13-v", c, 0.45, 8)
    f.sound("land", c + 0.3, 0.5)
    pulse(f, "#s13-v", f.cue(i, "so H3 is not supported"), 1.04)
    return "".join(b)


# ---------------------------------------------------------------- 14 · for the people who ship files
def scene14(f):
    i = 13
    cards = [("App makers", ["Show real bits per weight,", "not just “4-bit”."], ["For a 4B agent: about 5", "real bits or more,", "calibrated where you can."],
              [f"4bit-gs64: {n('bpw_4b_gs64')} bits", f"4bit-gs32: {n('bpw_4b_gs32')} bits", "findings 2, 3 and 4"], "App makers:", "For a four B agent, aim for"),
             ("Model publishers", ["Print measured bits per", "weight beside every file."], ["Ship calibrated variants."], ["findings 2 and 4"],
              "Model publishers:", "ship calibrated variants"),
             ("Benchmark makers", ["A tool-calling test can", "miss state damage."], ["Single runs sit inside", "the noise."], ["findings 3 and 6"],
              "Benchmark makers:", "single runs sit inside the noise")]
    b = [head("s14", 13, "For the people who ship files"), words_text("s14-q", 960, 222, "What to do with it.", 46, SERIF, INK)]
    for k, (title, l1, l2, grey, _, _) in enumerate(cards):
        x, y = 165 + k * 545, 262
        frame = (f'<rect x="{x}" y="{y}" width="500" height="548" rx="18" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                 + text(x + 32, y + 62, title, 36, SANS, INK, "start", 700))
        first = "".join(text(x + 32, y + 132 + j * 42, s, 30, SANS, INK, "start", 500) for j, s in enumerate(l1))
        second = "".join(text(x + 32, y + 244 + j * 42, s, 30, SANS, INK, "start", 500) for j, s in enumerate(l2))
        low = "".join(text(x + 32, y + 430 + j * 40, s, 28, SANS, MUTED, "start", 500) for j, s in enumerate(grey))
        b.append(g(f"s14-c{k}", frame + first + low, 'opacity="0"'))
        b.append(g(f"s14-d{k}", second, 'opacity="0"'))
    c = f.cue(i, "What to do with it")
    show_head(f, "s14", c - 0.1, chip=False)
    say_words(f, i, 0, "s14-q", "What to do with it.")
    for k, (*_, p1, p2) in enumerate(cards):
        t = f.cue(i, p1)
        f.appear(f"#s14-c{k}", t, 0.45, 14)
        f.sound("drop", t, 0.4)
        f.appear(f"#s14-d{k}", f.cue(i, p2), 0.4, 8)
    return "".join(b)


# ---------------------------------------------------------------- 15 · for teams running agents
def scene15(f):
    i = 14
    lock = (f'<rect x="372" y="404" width="96" height="76" rx="12" fill="{INK}"/>'
            f'<path d="M388 404 v-24 a32 32 0 0 1 64 0 v24" fill="none" stroke="{INK}" stroke-width="10"/>')
    rows = [("A 4B file: under 3 GB", f"{n('disk_4b_mlx')} GB (MLX) · {n('disk_4b_gguf')} GB (GGUF)", "a four B is a file of under three gigabytes"),
            ("A calibrated file near 5 real bits", f"{n('cal_4b_bpw_lo')}–{n('cal_4b_bpw_hi')} bits per weight, kept {n('cal_4b_lo')}–{n('cal_4b_hi')}",
             "Pick a calibrated file"),
            ("MLX for speed", "faster prefill and decode at every size", "use M-L-X for speed"),
            ("Test your own long tasks, more than once", "single runs sit inside the noise", "test your own long tasks")]
    b = [head("s15", 14, "For teams running agents privately on Macs"),
         g("s15-lap", laptop(420, 560, 420) + lock + text(420, 660, "stays on your Mac", 30, SANS, MUTED, "middle", 500), 'opacity="0"')]
    for k, (main, sub, _) in enumerate(rows):
        y = 300 + k * 135
        b.append(g(f"s15-r{k}", check_mark(800, y, 22) + text(845, y + 12, main, 36, SANS, INK, "start", 600)
                   + text(845, y + 56, sub, 28, SANS, MUTED, "start", 500), 'opacity="0"'))
    c = f.cue(i, "Teams running agents privately")
    show_head(f, "s15", c - 0.1, chip=False)
    f.appear("#s15-lap", c, 0.45, 12)
    for k, (_, _, phrase) in enumerate(rows):
        t = f.cue(i, phrase)
        f.appear(f"#s15-r{k}", t - 0.1, 0.4, 8)
        f.sound("tick", t, 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 16 · close
def scene16(f):
    i = 15
    chain = "".join(f'<rect x="{865 + k * 55}" y="600" width="70" height="40" rx="20" fill="none" stroke="{INK}" stroke-width="5"/>' for k in range(3))
    b = [head("s16", 15, "What we found"),
         words_text("s16-a", 960, 300, "It's not the format.", 96, SERIF, INK),
         words_text("s16-b", 960, 430, "It's the bits.", 120, SERIF, INK, "middle", 600),
         g("s16-r0", seal(480, 620, 40) + text(480, 712, "pre-registration", 30, SANS, INK, "middle", 600)
           + text(480, 750, "sealed 5 Dec 2026", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s16-r1", chain + text(955, 712, "hash-chained traces", 30, SANS, INK, "middle", 600), 'opacity="0"'),
         g("s16-r2", kicker(1440, 556, "Example", MUTED, "middle") + terminal(1440, 640, 420, 140)
           + text(1440, 750, "one-command verify", 30, SANS, INK, "middle", 600), 'opacity="0"'),
         g("s16-end", text(960, 404, "Format Parity", 124, SERIF, INK, "middle")
           + text(960, 470, "What we found · for builders", 40, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"'),
         f'<line id="s16-rule" x1="790" y1="530" x2="1130" y2="530" stroke="{RULE}" stroke-width="2"/>',
         credit("s16-credit", 960, 790)]
    show_head(f, "s16", f.S[i] + 0.1, chip=False)
    say_words(f, i, 0, "s16-a", "It's not the format.")
    say_words(f, i, 1, "s16-b", "It's the bits.")
    for k, phrase in enumerate(("The pre-registration", "hash-chained traces", "one-command verify")):
        t = f.cue(i, phrase)
        f.appear(f"#s16-r{k}", t, 0.45, 10)
        f.sound("land" if k == 0 else "tap", t, 0.45)
    c = f.cue(i, "Every number here rebuilds")
    pulse(f, "#s16-r2", c, 1.05)
    c = f.cue(i, "This was Format Parity")
    f.to(",".join(f"#s16-a{k}" for k in range(4)) + "," + ",".join(f"#s16-b{k}" for k in range(3))
         + ",#s16-r0,#s16-r1,#s16-r2,#s16-k,#s16-rail", {"opacity": 0, "duration": 0.4}, c - 0.4)
    f.appear("#s16-end", c, 0.8, 20)
    f.sound("logo", c, 1.0)
    f.draw("#s16-rule", c + 0.5, 0.6)
    f.fade_out("#wm", c + 0.6, 0.6)
    f.appear("#s16-credit", c + 0.8, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13, scene14, scene15,
          scene16]
