"""Results, everyday cut: thirteen scenes, one per narration line in SCRIPT.md (storyboard: STORYBOARD.md).

Built by the kit:  python3 -I kit/make.py results-impact video   (or any other step; see kit/make.py)
Every number on screen is read from ../../data/claims.json through ../results.py (n() for text, est() for geometry);
none is typed here. Each findings scene carries a chip saying how strongly its claim may be put (docs/STORY.md).
"""
from filmkit import g, r2, text, words_text, say_words
from series import (BAND, CODE, FAINT, GGUF, INK, MLX, MUTED, PANEL, REF, RULE, SANS, SERIF, MONO, agent, arrow,
                    check_mark, credit, kicker, tag, tool_icon, tw)
from starthere import cloud, envelope, icon, laptop, rail, seal, terminal
from results import C, cfg, display, est, n, verdict
from resultsdraw import grow_y, head as _head, show_head

TITLE = "Format Parity · What we found: it's not the format, it's the bits (everyday cut)"

N = 13
LEAD = [0.7] + [0.6] * 12
TAIL = [1.2, 1.2, 2.6, 1.3, 1.3, 1.3, 1.3, 1.2, 1.3, 1.4, 1.2, 1.2, 5.0]
SEAM = ["cut"] + ["fade"] * 12
HOLD = {2}
NO_CAPTION = {(0, 3), (2, 1), (2, 2), (10, 0), (12, 0), (12, 1)}
DISPLAY = sorted(display("results-impact") + [
    ("Kwen three point five", "Qwen3.5"), ("about five real bits", "about 5 real bits"), ("four-bit", "4-bit"),
    ("four bits", "4 bits"), ("three exams", "3 exams"), ("three sizes", "3 sizes"),
    ("on a Mac, pick by real size", "on a Mac, pick by real size"),   # kept whole, so the caption breaks after it
], key=lambda p: -len(p[0]))

def head(p, k, s, chip=None):
    return _head(p, N, k, s, chip)


def ret(size, rt, q, bench):
    return est(f"retention/{cfg(size, rt, q)}/{bench}")


# ---------------------------------------------------------------- 1 · the choice
def scene1(f):
    i, S = 0, f.S[0]
    q = "Does that choice change how well your agent does its job?"
    tools = "".join(f'<g transform="translate({x} 452) scale(0.55)">{tool_icon(k, 0, 0)}</g>'
                    for x, k in ((820, "search"), (960, "form"), (1100, "calendar")))
    b = [head("s1", 0, "Running an AI agent on your own Mac"),
         g("s1-lap", laptop(960, 560, 560), 'opacity="0"'),
         agent("s1-ag", 960, 330, INK),
         g("s1-tools", tools, 'opacity="0"'),
         g("s1-cloud", cloud(1520, 340, crossed=False), 'opacity="0"'),
         f'<line id="s1-x" x1="1446" y1="392" x2="1598" y2="270" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>',
         g("s1-cl", text(1520, 440, "nothing sent", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s1-files", tag(800, 680, "MLX", 170, 60, 32) + tag(1120, 680, "GGUF", 170, 60, 32), 'opacity="0"'),
         g("s1-same", text(960, 752, "the same model, packed two ways", 30, SANS, MUTED, "middle", 500), 'opacity="0"'),
         words_text("s1-q", 960, 840, q, 50, SERIF, INK)]
    c = f.cue(i, "Your laptop")
    show_head(f, "s1", S + 0.1, chip=False)
    f.fade_in("#s1-lap", c, 0.5)
    f.sound("rise", S + 0.05, 0.5)
    c = f.cue(i, "an AI agent")
    f.pop("#s1-ag", c, 0.45)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "searches")
    f.fromTo("#s1-tools", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0, "duration": 0.45, "ease": "power3.out"}, c)
    f.fromTo("#s1-ag", {"y": 0}, {"y": -40, "duration": 0.45, "ease": "power2.inOut"}, c)
    f.sound("tick", c, 0.4)
    c = f.cue(i, "with nothing sent to the cloud")
    f.appear("#s1-cloud", c - 0.2, 0.4, 10)
    f.draw("#s1-x", c + 0.7, 0.4)
    f.appear("#s1-cl", c + 0.8, 0.4, 6)
    f.sound("strike", c + 0.8, 0.5)
    c = f.cue(i, "M-L-X, or G-G-U-F")
    f.appear("#s1-files", c, 0.45, 16)
    f.sound("drop", c, 0.6)
    c = f.cue(i, "Same model, packed two ways")
    f.appear("#s1-same", c, 0.45, 8)
    say_words(f, i, 3, "s1-q", q)
    return "".join(b)


# ---------------------------------------------------------------- 2 · how we found out
def scene2(f):
    i, S = 1, f.S[1]
    exams = "".join(icon(k, x, 650, 0.34) for k, x in (("paper", 1190), ("wheel", 1330), ("sign", 1470)))
    b = [head("s2", 1, "How we found out"),
         g("s2-env", envelope(250, 300, 330, 210, 5), 'opacity="0"'),
         g("s2-seal", seal(415, 412, 34), 'opacity="0"'),
         g("s2-sealt", text(415, 570, "Rules and tests sealed", 32, SANS, INK, "middle", 600)
           + text(415, 612, "before the first result", 30, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s2-num", text(1290, 380, n("graded"), 128, SERIF, INK, "middle"), 'opacity="0"'),
         g("s2-numl", text(1290, 440, "graded attempts", 34, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s2-files", text(900, 650, n("files"), 72, SERIF, INK, "middle") + text(900, 700, "model files", 30, SANS, MUTED, "middle", 500),
           'opacity="0"'),
         g("s2-exams", exams + text(1330, 740, f"3 exams", 30, SANS, MUTED, "middle", 500), 'opacity="0"'),
         ]
    parts = ["One Mac (M5 Pro, 24 GB)", "Qwen3.5 2B, 4B, 9B", "pinned engine versions"]
    ws = [tw(t, 32) + 64 for t in parts]
    x = 960 - (sum(ws) + 24 * (len(ws) - 1)) / 2
    for k, (t, w) in enumerate(zip(parts, ws)):
        b.append(g(f"s2-sc{k}", f'<rect x="{r2(x)}" y="790" width="{r2(w)}" height="76" rx="38" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
                   + text(r2(x + w / 2), 839, t, 32, SANS, INK, "middle", 600), 'opacity="0"'))
        x += w + 24
    c = f.cue(i, "We found out the slow way")
    show_head(f, "s2", c - 0.2, chip=False)
    c = f.cue(i, "We sealed")
    f.appear("#s2-env", c, 0.45, 14)
    f.pop("#s2-seal", f.cue(i, "before the first result") - 0.3, 0.4, 1.6)
    f.sound("land", f.cue(i, "before the first result") - 0.2, 0.6)
    f.appear("#s2-sealt", f.cue(i, "before the first result"), 0.45, 8)
    c = f.cue(i, "thirteen thousand")
    f.pop("#s2-num", c, 0.5, 0.8)
    f.appear("#s2-numl", c + 0.5, 0.4, 6)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "thirty-three model files")
    f.appear("#s2-files", c, 0.45, 10)
    f.sound("pop", c, 0.4)
    c = f.cue(i, "on three exams")
    f.appear("#s2-exams", c, 0.45, 10)
    f.sound("pop", c, 0.4)
    for k, phrase in enumerate(("All on one Mac", "Kwen three point five", "on pinned versions")):
        c = f.cue(i, phrase)
        f.appear(f"#s2-sc{k}", c, 0.45, 10)
        f.sound("glow" if k == 0 else "tick", c, 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 3 · the answer (held)
def scene3(f):
    i, S = 2, f.S[2]
    b = [head("s3", 2, "What we found"),
         words_text("s3-a", 960, 430, "It's not the format.", 112, SERIF, INK),
         words_text("s3-b", 960, 610, "It's the bits.", 140, SERIF, INK, "middle", 600),
         f'<line id="s3-u1" x1="560" y1="660" x2="960" y2="660" stroke="{GGUF}" stroke-width="10" stroke-linecap="round"/>',
         f'<line id="s3-u2" x1="960" y1="660" x2="1360" y2="660" stroke="{MLX}" stroke-width="10" stroke-linecap="round"/>']
    show_head(f, "s3", f.cue(i, "Here's what we found") - 0.1, chip=False)
    say_words(f, i, 1, "s3-a", "It's not the format.")
    say_words(f, i, 2, "s3-b", "It's the bits.")
    c = f.cue(i, "It's the bits", after=True)
    f.draw("#s3-u1", c, 0.5)
    f.draw("#s3-u2", c + 0.15, 0.5)
    f.sound("glow", c, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 4 · the head-to-head
CELL_LABEL = {"bfcl": "tool calls", "tau2": "customer chats", "statecarry": "long chats"}


def scene4(f):
    i, S = 3, f.S[3]
    cells = [(s, bn) for s in ("2B", "4B", "9B") for bn in ("bfcl", "tau2", "statecarry") if f"H1/{s}/{bn}" in C]
    b = [head("s4", 3, "Head to head, at the same size", "reg"),
         agent("s4-g", 780, 312, GGUF), agent("s4-m", 1140, 312, MLX),
         f'<line id="s4-beam" x1="640" y1="392" x2="1280" y2="392" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>',
         g("s4-ful", f'<path d="M960 396 L928 444 L992 444 Z" fill="{INK}"/>', 'opacity="0"')]
    tiles = []
    for k, (s, bn) in enumerate(cells):
        x, y = 175 + (k % 4) * 400, 488 + (k // 4) * 118
        tiles.append(g(f"s4-t{k}", f'<rect x="{x}" y="{y}" width="370" height="96" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                       + text(x + 24, y + 58, f"{s} · {CELL_LABEL[bn]}", 28, SANS, INK, "start", 600), 'opacity="0"'))
        if verdict(f"H1/{s}/{bn}") == "not supported":
            tiles.append(g(f"s4-c{k}", check_mark(x + 340, y + 48, 18), 'opacity="0"'))
    b += tiles
    b.append(g("s4-leg", check_mark(560, 772, 18) + text(592, 782, "no gap bigger than run-to-run luck", 30, SANS, MUTED, "start", 500),
               'opacity="0"'))
    b.append(g("s4-twins", text(960, 850, f"At full size: the two engines agree in {n('h0_holds')} of {n('h0_cells')} checks, within luck", 32, SANS, INK,
                                "middle", 600), 'opacity="0"'))
    c = f.cue(i, "Packed to nearly the same real size")
    show_head(f, "s4", c - 0.3)
    f.pop("#s4-g", c, 0.45)
    f.pop("#s4-m", c + 0.15, 0.45)
    f.draw("#s4-beam", c + 0.4, 0.5)
    f.fade_in("#s4-ful", c + 0.6, 0.3)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "eight head-to-head comparisons")
    f.fromTo(",".join(f"#s4-t{k}" for k in range(len(cells))), {"opacity": 0, "y": 12},
             {"opacity": 1, "y": 0, "duration": 0.35, "stagger": 0.08, "ease": "power2.out"}, c)
    f.sound("drag", c, 0.4)
    c = f.cue(i, "None found a gap")
    f.fromTo(",".join(f"#s4-c{k}" for k in range(len(cells))), {"opacity": 0, "scale": 0.5, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.3, "stagger": 0.12, "ease": "back.out(2)"}, c)
    f.appear("#s4-leg", c + 0.4, 0.4, 6)
    f.sound("success", c + 0.5, 0.4)
    c = f.cue(i, "six checks out of six")
    f.appear("#s4-twins", f.cue(i, "the two engines agreed") - 0.2, 0.45, 8)
    f.sound("glow", c, 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 5 · the label is loose
BPW_FILES = [("mxfp4", "mlx", "mxfp4", "MXFP4"), ("gs64", "mlx", "4bit-gs64", "MLX groups of 64"),
             ("gs32", "mlx", "4bit-gs32", "MLX groups of 32"), ("Q4_K_M", "gguf", "Q4_K_M", "GGUF Q4_K_M")]


def scene5(f):
    i, S = 4, f.S[4]
    x0, x1, lo, hi = 300, 1620, 4.0, 5.5
    X = lambda v: r2(x0 + (v - lo) / (hi - lo) * (x1 - x0))
    ax = [f'<line x1="{x0}" y1="640" x2="{x1}" y2="640" stroke="{INK}" stroke-width="3"/>']
    for v in (4.0, 4.5, 5.0, 5.5):
        ax.append(f'<line x1="{X(v)}" y1="630" x2="{X(v)}" y2="652" stroke="{INK}" stroke-width="3"/>' + text(X(v), 690, f"{v:.1f}", 28, SANS, MUTED, "middle", 500))
    ax.append(text(960, 740, "bits per weight, measured · Qwen3.5-4B", 30, SANS, MUTED, "middle", 500))
    b = [head("s5", 4, "What does change an agent · 1", "meas"), g("s5-ax", "".join(ax), 'opacity="0"')]
    vals = []
    for k, (key, rt, q, name) in enumerate(BPW_FILES):
        v = est(f"bpw/{cfg('4B', rt, q)}")
        vals.append(v)
        cx, cy = X(v), (520 if k % 2 == 0 else 400)
        start = 450 + k * 340
        col = GGUF if rt == "gguf" else MLX
        body = (f'<line x1="{cx}" y1="{cy + 44}" x2="{cx}" y2="636" stroke="{col}" stroke-width="3" stroke-dasharray="6 6"/>'
                f'<rect x="{cx - 130}" y="{cy - 44}" width="260" height="88" rx="14" fill="{PANEL}" stroke="{col}" stroke-width="4"/>'
                + text(cx, cy - 6, name, 28, SANS, INK, "middle", 600))
        b.append(g(f"s5-f{k}", body + g(f"s5-l{k}", text(cx, cy + 32, "“4-bit”", 28, SANS, MUTED, "middle", 600))
                   + g(f"s5-v{k}", text(cx, cy + 32, n(f"bpw_4b_{key}"), 30, SANS, INK, "middle", 700), 'opacity="0"'),
                   f'data-dx="{r2(start - cx)}" opacity="0"'))
    xa, xb = X(min(vals)), X(max(vals))
    b.append(f'<path id="s5-brp" d="M{xa} 782 v-14 H{xb} v14" fill="none" stroke="{INK}" stroke-width="3"/>')
    b.append(g("s5-br", text(r2((xa + xb) / 2), 832, f"same label: {n('bpw_4bit_min')} to {n('bpw_4bit_max')} bits per weight", 30, SANS, INK,
                      "middle", 600), 'opacity="0"'))
    c = f.cue(i, "So what does change an agent")
    show_head(f, "s5", c)
    c = f.cue(i, "files sold as four-bit")
    for k, (key, rt, q, name) in enumerate(BPW_FILES):
        dx = r2(450 + k * 340 - X(vals[k]))
        dy = r2(300 - (520 if k % 2 == 0 else 400))
        f.fromTo(f"#s5-f{k}", {"opacity": 0, "x": dx, "y": dy + 16}, {"opacity": 1, "x": dx, "y": dy, "duration": 0.4, "ease": "power2.out"},
                 c + k * 0.12)
    f.sound("drag", c, 0.4)
    c = f.cue(i, "really keep")
    f.fade_in("#s5-ax", c - 0.3, 0.4)
    for k in range(len(BPW_FILES)):
        f.to(f"#s5-f{k}", {"x": 0, "y": 0, "duration": 0.9, "ease": "power3.inOut"}, c + k * 0.15)
        f.to(f"#s5-l{k}", {"opacity": 0, "duration": 0.25}, c + 0.6 + k * 0.15)
        f.fromTo(f"#s5-v{k}", {"opacity": 0}, {"opacity": 1, "duration": 0.3}, c + 0.8 + k * 0.15)
    f.sound("morph", c, 0.6)
    lo_k, hi_k = vals.index(min(vals)), vals.index(max(vals))
    for k, phrase in ((lo_k, "four point two five to"), (hi_k, "five point one nine bits")):
        c = f.cue(i, phrase)
        f.fromTo(f"#s5-v{k}", {"scale": 1, "transformOrigin": "50% 50%"}, {"scale": 1.2, "duration": 0.25, "yoyo": True, "repeat": 1}, c)
        f.sound("tap", c, 0.4)
    f.draw("#s5-brp", f.cue(i, "for each number inside"), 0.8)
    c = f.cue(i, "Compare two files with the same label")
    f.appear("#s5-br", c, 0.45, 8)
    f.sound("glow", f.cue(i, "comparing sizes"), 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 6 · the blind spot
PLAIN = [("Q4_K_M", "gguf", "Q4_K_M", "GGUF Q4_K_M"), ("gs32", "mlx", "4bit-gs32", "MLX gs32"), ("gs64", "mlx", "4bit-gs64", "MLX gs64")]


def bars_panel(p, x, bench, title):
    base, top = 800, 420            # 0% and 100%
    Y = lambda r: r2(base - r * (base - top))
    out = [text(x + 330, 300, title, 32, SANS, INK, "middle", 600),
           f'<line x1="{x}" y1="{base}" x2="{x + 660}" y2="{base}" stroke="{INK}" stroke-width="3"/>',
           g(f"{p}-ref", f'<line x1="{x}" y1="{top}" x2="{x + 660}" y2="{top}" stroke="{REF}" stroke-width="3" stroke-dasharray="10 8"/>'
             + text(x + 660, 356, "original = 100%", 28, SANS, MUTED, "end", 500), 'opacity="0"' if bench == "bfcl" else "")]
    bars = []
    for k, (key, rt, q, name) in enumerate(PLAIN):
        r = ret("4B", rt, q, bench)
        bx = x + 70 + k * 200
        col = GGUF if rt == "gguf" else MLX
        bars.append(g(f"{p}-b{k}", f'<rect x="{bx}" y="{Y(r)}" width="120" height="{r2(base - Y(r))}" rx="6" fill="{col}"/>'
                      + g(f"{p}-v{k}", text(bx + 60, r2(Y(r) + 40), n(f"ret_4b_{key}_{bench}"), 28, SANS,
                                            "#ffffff" if rt == "gguf" else INK, "middle", 700)), 'opacity="0"'))
        out.append(text(bx + 60, 842, name, 28, SANS, MUTED, "middle", 500))
    return out, bars, Y


def scene6(f):
    i, S = 5, f.S[5]
    lp, lbars, _ = bars_panel("s6l", 160, "bfcl", "Calling tools (BFCL)")
    rp, rbars, Y = bars_panel("s6r", 1000, "statecarry", "Keeping track in a long chat (StateCarry)")
    r64 = ret("4B", "mlx", "4bit-gs64", "statecarry")
    bx = 1000 + 70 + 2 * 200
    b = [head("s6", 5, "What does change an agent · 2", "meas"),
         g("s6-sub", text(960, 252, "Qwen3.5-4B, its three common 4-bit files", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s6-lp", "".join(lp), 'opacity="0"'), *lbars, g("s6-rp", "".join(rp), 'opacity="0"'), *rbars,
         g("s6-lost", f'<pattern id="s6-hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
           f'<line x1="0" y1="0" x2="0" y2="14" stroke="{INK}" stroke-width="3"/></pattern>'
           f'<rect x="{bx}" y="{Y(1)}" width="120" height="{r2(Y(r64) - Y(1))}" fill="url(#s6-hatch)" stroke="{INK}" stroke-width="2"/>'
           + text(bx - 16, r2((Y(1) + Y(r64)) / 2 + 10), "lost", 30, SANS, INK, "end", 700), 'opacity="0"')]
    c = f.cue(i, "Second, a popular test")
    show_head(f, "s6", c)
    c = f.cue(i, "With its three common")
    f.appear("#s6-sub", c, 0.4, 6)
    f.fade_in("#s6-lp", c + 0.3, 0.4)
    c = f.cue(i, "called tools")
    f.fromTo(",".join(f"#s6l-b{k}" for k in range(3)), {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": 0.45, "stagger": 0.12,
                                                                                 "ease": "power3.out"}, c)
    f.sound("rise", c, 0.4)
    f.fade_in("#s6l-ref", f.cue(i, "as well as the original"), 0.4)
    c = f.cue(i, "ninety-six to a hundred and two percent")
    f.fromTo(",".join(f"#s6l-v{k}" for k in range(3)), {"scale": 1, "transformOrigin": "50% 50%"},
             {"scale": 1.18, "duration": 0.22, "yoyo": True, "repeat": 1, "stagger": 0.1}, c)
    f.sound("tick", c, 0.4)
    c = f.cue(i, "keeping track of details")
    f.fade_in("#s6-rp", c, 0.4)
    f.fromTo(",".join(f"#s6r-b{k}" for k in range(3)), {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": 0.45, "stagger": 0.12,
                                                                                 "ease": "power3.out"}, c + 0.4)
    f.sound("rise", c + 0.4, 0.4)
    c = f.cue(i, "One file kept just")
    f.to("#s6r-b0,#s6r-b1", {"opacity": 0.35, "duration": 0.4}, c)
    f.fromTo("#s6r-v2", {"scale": 1, "transformOrigin": "50% 50%"}, {"scale": 1.2, "duration": 0.25, "yoyo": True, "repeat": 1}, c + 0.4)
    f.sound("tap", c + 0.4, 0.4)
    c = f.cue(i, "About a quarter, gone")
    f.fade_in("#s6-lost", c - 0.2, 0.4)
    f.sound("strike", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 7 · careful shrinking
CAL = {"gguf": ("Q4_K_M", "Q4_K_M-imat"), "mlx": ("4bit-gs32", "dwq-4bit-gs32")}
BENCH_WORD = {"bfcl": "tool calls", "statecarry": "long chats"}


def scene7(f):
    i, S = 6, f.S[6]
    b = [head("s7", 6, "What does change an agent · 3", "pat")]
    cells, big = [], None
    for s in ("2B", "4B"):
        for rt in ("gguf", "mlx"):
            for bn in ("bfcl", "statecarry"):
                cells.append((s, rt, bn))
    for k, (s, rt, bn) in enumerate(cells):
        x, y = 130 + (k % 4) * 215, 262 + (k // 4) * 250
        pl, ca = ret(s, rt, CAL[rt][0], bn), ret(s, rt, CAL[rt][1], bn)
        col = GGUF if rt == "gguf" else MLX
        base = y + 196
        hp, hc = r2(min(pl, 1.1) * 110), r2(min(ca, 1.1) * 110)
        b.append(g(f"s7-c{k}", f'<rect x="{x}" y="{y}" width="200" height="232" rx="12" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + text(x + 16, y + 36, f"{s} {'GGUF' if rt == 'gguf' else 'MLX'}", 28, SANS, INK, "start", 600)
                   + text(x + 16, y + 68, BENCH_WORD[bn], 28, SANS, MUTED, "start", 500)
                   + f'<rect x="{x + 40}" y="{r2(base - hp)}" width="50" height="{hp}" fill="{PANEL}" stroke="{col}" stroke-width="3"/>'
                   + f'<rect x="{x + 110}" y="{r2(base - hc)}" width="50" height="{hc}" fill="{col}"/>', 'opacity="0"'))
        if ca > pl:
            b.append(g(f"s7-k{k}", check_mark(x + 178, y + 26, 15), 'opacity="0"'))
        if big is None or ca - pl > big[0]:
            big = (ca - pl, s, rt, bn, pl, ca)
    b.append(g("s7-leg", f'<rect x="300" y="790" width="34" height="34" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + text(346, 816, "plain", 28, SANS, MUTED, "start", 500)
               + f'<rect x="460" y="790" width="34" height="34" fill="{INK}"/>' + text(506, 816, "calibrated", 28, SANS, MUTED, "start", 500)
               + text(560, 866, "skill kept, against the original", 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    _, s, rt, bn, pl, ca = big
    base, top, x = 770, 370, 1100
    Y = lambda r: r2(base - r * (base - top))
    col = GGUF if rt == "gguf" else MLX
    b.append(g("s7-big", text(1430, 288, f"Qwen3.5-{s} · {'GGUF' if rt == 'gguf' else 'MLX'} · long-chat memory", 30, SANS, INK, "middle", 600)
               + f'<line x1="{x}" y1="{base}" x2="{x + 660}" y2="{base}" stroke="{INK}" stroke-width="3"/>'
               + f'<line x1="{x}" y1="{top}" x2="{x + 660}" y2="{top}" stroke="{REF}" stroke-width="3" stroke-dasharray="10 8"/>'
               + text(x + 660, top - 12, "original = 100%", 28, SANS, MUTED, "end", 500)
               + f'<rect id="s7-bp" x="{x + 110}" y="{Y(pl)}" width="160" height="{r2(base - Y(pl))}" fill="{PANEL}" stroke="{col}" stroke-width="4"/>'
               + g("s7-bpv", text(x + 190, r2(Y(pl) - 16), n("cal_big_plain"), 34, SANS, INK, "middle", 700), 'opacity="0"')
               + f'<rect id="s7-bc" x="{x + 390}" y="{Y(ca)}" width="160" height="{r2(base - Y(ca))}" fill="{col}"/>'
               + g("s7-bcv", text(x + 470, r2(Y(ca) - 16), n("cal_big_cal"), 34, SANS, INK, "middle", 700), 'opacity="0"')
               + text(x + 190, 812, "plain", 28, SANS, MUTED, "middle", 500)
               + text(x + 470, 812, "calibrated", 28, SANS, MUTED, "middle", 500)
               + text(1430, 862, f"same size on disk: {n('cal_big_bpw')} bits per weight", 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    c = f.cue(i, "Third, careful shrinking")
    show_head(f, "s7", c)
    c = f.cue(i, "Files made with a calibration step")
    f.fromTo(",".join(f"#s7-c{k}" for k in range(8)), {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0, "duration": 0.35, "stagger": 0.08,
                                                                              "ease": "power2.out"}, c)
    f.appear("#s7-leg", c + 0.6, 0.4, 6)
    f.sound("drag", c, 0.4)
    c = f.cue(i, "in all eight")
    f.fromTo(",".join(f"#s7-k{k}" for k in range(8) if f'id="s7-k{k}"' in "".join(b)),
             {"opacity": 0, "scale": 0.5, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.3, "stagger": 0.1, "ease": "back.out(2)"}, c)
    f.sound("success", c + 0.4, 0.4)
    c = f.cue(i, "In the biggest case")
    f.to(",".join(f"#s7-c{k}" for k in range(8)) + ",#s7-leg," + ",".join(f"#s7-k{k}" for k in range(8) if f'id="s7-k{k}"' in "".join(b)),
         {"opacity": 0.3, "duration": 0.4}, c - 0.2)
    f.appear("#s7-big", c, 0.5, 14)
    c = f.cue(i, "kept seventy-one percent")
    grow_y(f, "#s7-bc", c, 0.6)
    f.fade_in("#s7-bcv", c + 0.45, 0.3)
    f.sound("rise", c, 0.5)
    c = f.cue(i, "instead of thirty-eight")
    grow_y(f, "#s7-bp", c, 0.6)
    f.fade_in("#s7-bpv", c + 0.45, 0.3)
    f.sound("tap", c, 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 8 · speed
def scene8(f):
    i, S = 7, f.S[7]
    dm, dg = est(f"cost/decode_tps/{cfg('4B', 'mlx', '4bit-gs32')}/bfcl/median"), est(f"cost/decode_tps/{cfg('4B', 'gguf', 'Q4_K_M')}/bfcl/median")
    pm, pg = est(f"cost/prefill_tps/{cfg('4B', 'mlx', '4bit-gs32')}/bfcl/median"), est(f"cost/prefill_tps/{cfg('4B', 'gguf', 'Q4_K_M')}/bfcl/median")
    x0 = 420
    W = lambda v, top: r2(v / top * 980)
    top_d, top_p = max(dm, dg), max(pm, pg)

    def lane(p, y, fmt, v, top, label):
        col = GGUF if fmt == "GGUF" else MLX
        return (tag(300, y, fmt, 150, 52, 28)
                + g(p, f'<rect x="{x0}" y="{y - 24}" width="{W(v, top)}" height="48" rx="8" fill="{col}"/>'
                    + text(r2(x0 + W(v, top) + 20), y + 10, label, 30, SANS, INK, "start", 700), 'opacity="0"'))
    b = [head("s8", 7, "What does change an agent · 4", "meas"),
         g("s8-badge", text(960, 262, "Qwen3.5-4B · nearly the same size · median, tool-calling runs", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s8-t1", text(x0, 330, "Writing: word pieces a second", 30, SANS, INK, "start", 600), 'opacity="0"'),
         g("s8-l1", lane("s8-m1", 390, "MLX", dm, top_d, n("decode_4B_mlx")) + lane("s8-g1", 460, "GGUF", dg, top_d, n("decode_4B_gguf")),
           'opacity="0"'),
         g("s8-t2", text(x0, 560, "Reading the prompt: word pieces a second", 30, SANS, INK, "start", 600), 'opacity="0"'),
         g("s8-l2", lane("s8-m2", 620, "MLX", pm, top_p, f"{pm:,.0f}") + lane("s8-g2", 690, "GGUF", pg, top_p, f"{pg:,.0f}"),
           'opacity="0"'),
         g("s8-gain", f'<rect x="{r2(x0 + W(pm, top_p) + 150)}" y="590" width="230" height="60" rx="30" fill="{INK}"/>'
           + text(r2(x0 + W(pm, top_p) + 265), 630, f"{n('prefill_gain_4B')} faster", 30, SANS, "#ffffff", "middle", 700), 'opacity="0"'),
         g("s8-loop", f'<path d="M760 800 a34 34 0 1 1 0 2" fill="none" stroke="{INK}" stroke-width="5"/>'
           + f'<path d="M752 772 l10 -10 l4 14 z" fill="{INK}"/>'
           + text(852, 812, "every step rereads the prompt", 32, SANS, INK, "start", 600), 'opacity="0"')]
    c = f.cue(i, "Fourth, on our Mac")
    show_head(f, "s8", c)
    f.appear("#s8-badge", f.cue(i, "The mid-sized"), 0.4, 6)
    c = f.cue(i, "wrote eighty-six")
    f.fade_in("#s8-t1", c - 0.3, 0.3)
    f.fade_in("#s8-l1", c - 0.3, 0.3)
    f.fromTo("#s8-m1", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1, "duration": 0.7, "ease": "power2.out"}, c)
    f.fromTo("#s8-g1", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1, "duration": 0.7, "ease": "power2.out"},
             f.cue(i, "against sixty-nine"))
    f.sound("whoosh", c, 0.4)
    c = f.cue(i, "read its prompts")
    f.fade_in("#s8-t2", c - 0.2, 0.3)
    f.fade_in("#s8-l2", c - 0.2, 0.3)
    f.fromTo("#s8-m2", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1, "duration": 0.6, "ease": "power2.out"}, c)
    f.fromTo("#s8-g2", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1, "duration": 0.9, "ease": "power2.out"}, c)
    f.pop("#s8-gain", f.cue(i, "sixty-one percent faster"), 0.4)
    f.sound("pop", f.cue(i, "sixty-one percent faster"), 0.5)
    c = f.cue(i, "Our agents reread the whole prompt")
    f.appear("#s8-loop", c, 0.45, 8)
    f.sound("glow", c, 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 9 · luck
def grid(p, x, y, lit, size=20, gap=5):
    """A 10 × 10 grid of answers; the lit ones are separate rects ({p}-l<k>) that light up on cue."""
    out = []
    for k in range(100):
        cx, cy = x + (k % 10) * (size + gap), y + (k // 10) * (size + gap)
        out.append(f'<rect x="{cx}" y="{cy}" width="{size}" height="{size}" rx="3" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>')
        if k in lit:
            out.append(f'<rect id="{p}-l{k}" x="{cx}" y="{cy}" width="{size}" height="{size}" rx="3" fill="{INK}" opacity="0"/>')
    return "".join(out)


def scene9(f):
    i, S = 8, f.S[8]
    lit_a = {3, 17, 22, 38, 41, 56, 64, 79, 85, 92}                   # an illustration of about 1 in 10
    lit_b = lit_a | {8, 33, 70, 97}                                    # an illustration of a similar share
    b = [head("s9", 8, "What does change an agent · 5", "meas"),
         g("s9-a", text(520, 268, "Same model, new random seed", 30, SANS, INK, "middle", 600) + grid("s9-ga", 397, 296, lit_a), 'opacity="0"'),
         g("s9-at", text(520, 594, f"{n('flip_base_lo')}–{n('flip_base_hi')} of tool-calling answers changed", 28, SANS, INK, "middle", 600),
           'opacity="0"'),
         g("s9-b", text(1400, 268, "Same model, squeezed to 4 bits", 30, SANS, INK, "middle", 600) + grid("s9-gb", 1277, 296, lit_b), 'opacity="0"'),
         g("s9-bt", text(1400, 594, f"{n('flip_q4_lo')}–{n('flip_q4_hi')} changed", 28, SANS, INK, "middle", 600), 'opacity="0"'),
         g("s9-ill", text(960, 420, "illustration", 28, SANS, MUTED, "middle", 500), 'opacity="0"')]
    ya, yb, x0 = 700, 780, 520
    b.append(g("s9-band", f'<rect x="{x0 + 52 * 12}" y="{ya - 40}" width="{16 * 12}" height="{yb - ya + 80}" rx="10" fill="{BAND}" opacity="0.85"/>'
               + text(x0 + 70 * 12, 752, "can be pure luck", 32, SANS, INK, "start", 700), 'opacity="0"'))
    b.append(g("s9-lb", kicker(x0, 664, "Example scores", MUTED)
               + text(x0 - 20, ya + 12, "Agent A", 30, SANS, INK, "end", 600) + f'<rect x="{x0}" y="{ya - 24}" width="{61 * 12}" height="48" rx="8" fill="{REF}"/>'
               + text(x0 + 61 * 12 + 16, ya + 10, "61", 30, SANS, INK, "start", 700)
               + text(x0 - 20, yb + 12, "Agent B", 30, SANS, INK, "end", 600) + f'<rect x="{x0}" y="{yb - 24}" width="{58 * 12}" height="48" rx="8" fill="{REF}"/>'
               + text(x0 + 58 * 12 + 16, yb + 10, "58", 30, SANS, INK, "start", 700), 'opacity="0"'))
    c = f.cue(i, "Fifth, luck")
    show_head(f, "s9", c)
    c = f.cue(i, "Run the very same full-size model again")
    f.appear("#s9-a", c, 0.45, 10)
    f.fade_in("#s9-ill", c + 0.6, 0.4)
    c = f.cue(i, "about one tool-calling answer in ten")
    f.fromTo(",".join(f"#s9-ga-l{k}" for k in sorted(lit_a)), {"opacity": 0}, {"opacity": 1, "duration": 0.15, "stagger": 0.09}, c)
    f.appear("#s9-at", c + 0.9, 0.4, 6)
    f.sound("tap", c, 0.5)
    c = f.cue(i, "Squeezing it to four bits")
    f.appear("#s9-b", c, 0.45, 10)
    c = f.cue(i, "changes about as many")
    f.fromTo(",".join(f"#s9-gb-l{k}" for k in sorted(lit_b)), {"opacity": 0}, {"opacity": 1, "duration": 0.15, "stagger": 0.07}, c)
    f.appear("#s9-bt", c + 0.9, 0.4, 6)
    f.sound("tap", c, 0.5)
    c = f.cue(i, "So when two agents")
    f.appear("#s9-lb", c, 0.45, 10)
    f.fade_in("#s9-band", f.cue(i, "the gap can be pure luck") - 0.3, 0.4)
    f.sound("glow", f.cue(i, "the gap can be pure luck"), 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 10 · inside the model (H3)
TOKENS = [("Sure,", False), ("I'll", False), ("book", False), ("it:", False), ("book_flight", True), ("(date=", False),
          ("2027-02-01", True), (")", False)]


def scene10(f):
    i, S = 9, f.S[9]
    b = [head("s10", 9, "Inside the model", "reg"),
         g("s10-ex", kicker(200, 262, "Example reply, word by word", MUTED), 'opacity="0"')]
    x = 200
    for k, (w, dec) in enumerate(TOKENS):
        fam, size = (MONO, 30) if ("_" in w or "=" in w or w[0].isdigit() or w == ")") else (SANS, 32)
        wd = tw(w, size, fam) + 36
        b.append(g(f"s10-t{k}", f'<rect class="{"s10-dec" if dec else "s10-pro"}" x="{r2(x)}" y="296" width="{r2(wd)}" height="70" rx="10" '
                   f'fill="{PANEL}" stroke="{INK if dec else RULE}" stroke-width="{4 if dec else 2}"/>'
                   + text(r2(x + wd / 2), 342, w, size, fam, INK, "middle", 600 if dec else 400), 'opacity="0"'))
        x += wd + 14
    b.append(g("s10-dl", text(200, 410, "decision words: which tool, which value", 28, SANS, INK, "start", 600), 'opacity="0"'))
    b.append(g("s10-mag", f'<circle cx="220" cy="331" r="56" fill="none" stroke="{INK}" stroke-width="5"/>'
               f'<line x1="260" y1="371" x2="300" y2="411" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>', 'opacity="0"'))
    sizes = ("2B", "4B", "9B")
    cols = []
    for k, s in enumerate(sizes):
        cx = 560 + k * 400
        ok = verdict(f"H3/{s}") == "supported"
        passed = sum(verdict(f"H3/matched/{s}/{rt}") == "supported" for rt in ("gguf", "mlx"))
        word = {2: "yes, in both formats", 1: "no: one format of two"}.get(passed, "no")
        cols.append(g(f"s10-c{k}", f'<rect x="{cx - 180}" y="520" width="360" height="190" rx="16" fill="{PANEL}" stroke="{INK if ok else RULE}" '
                      f'stroke-width="{4 if ok else 2}"/>' + text(cx, 584, f"Qwen3.5-{s}", 34, SERIF, INK, "middle")
                      + text(cx, 640, word, 30 if ok else 28, SANS, INK if ok else MUTED, "middle", 700 if ok else 500)
                      + (check_mark(cx, 680, 16) if ok else ""), 'opacity="0"'))
    b += cols
    nsup = sum(verdict(f"H3/{s}") == "supported" for s in sizes)
    b.append(g("s10-all", text(960, 480, f"Overall: no · {nsup} of 3 sizes (the bar set in advance: 2)", 34, SANS, INK, "middle", 700), 'opacity="0"'))
    b.append(g("s10-small", f'<rect x="460" y="760" width="1000" height="70" rx="35" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
               + text(960, 806, "not a story about one format", 34, SANS, INK, "middle", 700), 'opacity="0"'))
    c = f.cue(i, "One last test")
    show_head(f, "s10", c)
    c = f.cue(i, "word by word")
    f.appear("#s10-ex", c - 0.3, 0.4, 6)
    f.fromTo(",".join(f"#s10-t{k}" for k in range(len(TOKENS))), {"opacity": 0, "y": 10},
             {"opacity": 1, "y": 0, "duration": 0.3, "stagger": 0.07, "ease": "power2.out"}, c - 0.2)
    f.fromTo("#s10-mag", {"opacity": 0, "x": 0}, {"opacity": 1, "x": 0, "duration": 0.3}, c + 0.6)
    f.to("#s10-mag", {"x": x - 260, "duration": 2.4, "ease": "power1.inOut"}, c + 0.9)
    f.sound("drag", c + 0.9, 0.3)
    c = f.cue(i, "on decisions")
    f.fade_out("#s10-mag", c - 0.4, 0.3)
    f.appear("#s10-dl", c, 0.4, 6)
    f.sound("pop", c, 0.4)
    for k, phrase in ((4, "like a tool's name"), (6, "or a date")):
        c = f.cue(i, phrase)
        f.fromTo(f"#s10-t{k}", {"scale": 1, "transformOrigin": "50% 50%"}, {"scale": 1.12, "duration": 0.25, "yoyo": True, "repeat": 1}, c)
        f.sound("tap", c, 0.4)
    c = f.cue(i, "than on ordinary words")
    f.to(",".join(f"#s10-t{k}" for k, (_, dec) in enumerate(TOKENS) if not dec), {"y": -8, "duration": 0.22, "yoyo": True, "repeat": 1,
                                                                                   "stagger": 0.05}, c)
    c = f.cue(i, "Overall, no")
    f.appear("#s10-all", c - 0.1, 0.45, 8)
    f.fromTo(",".join(f"#s10-c{k}" for k in range(3)), {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0, "duration": 0.4, "stagger": 0.12,
                                                                               "ease": "power2.out"}, c + 0.3)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "In the smallest model")
    f.fromTo("#s10-c0", {"scale": 1, "transformOrigin": "50% 50%"}, {"scale": 1.06, "duration": 0.35, "ease": "power2.out"}, c)
    f.sound("glow", c, 0.4)
    c = f.cue(i, "In the larger ones")
    f.to("#s10-c0", {"scale": 1, "duration": 0.3}, c)
    f.fromTo("#s10-c1,#s10-c2", {"scale": 1, "transformOrigin": "50% 50%"}, {"scale": 1.05, "duration": 0.35, "stagger": 0.15, "ease": "power2.out"}, c + 0.1)
    f.sound("tick", c, 0.4)
    c = f.cue(i, "So it isn't a story")
    f.appear("#s10-small", c, 0.45, 8)
    return "".join(b)


# ---------------------------------------------------------------- 11 · for businesses
def scene11(f):
    i, S = 10, f.S[10]
    lock = (f'<rect x="372" y="404" width="96" height="76" rx="12" fill="{INK}"/>'
            f'<path d="M388 404 v-24 a32 32 0 0 1 64 0 v24" fill="none" stroke="{INK}" stroke-width="10"/>')
    rows = [("s11-r0", "A 4B model file: under 3 GB", f"{n('disk_4b_mlx')} GB (MLX) · {n('disk_4b_gguf')} GB (GGUF)", "is a file of under three gigabytes"),
            ("s11-r1", "Pick a calibrated file, about 5 real bits", f"kept {n('cal_4b_lo')}–{n('cal_4b_hi')} on our tool and memory exams", "calibrated file"),
            ("s11-r2", "Use MLX for speed", "faster at every size on our Mac", "Use M-L-X for speed"),
            ("s11-r3", "Test it on long, multi-step tasks like yours", "and run them more than once", "test it on long")]
    b = [head("s11", 10, "For businesses running AI privately"),
         words_text("s11-q", 960, 238, "What can you do with this?", 52, SERIF, INK),
         g("s11-lap", laptop(420, 560, 420) + lock + text(420, 660, "stays on your Mac", 30, SANS, MUTED, "middle", 500), 'opacity="0"')]
    for k, (pid, main, sub, _) in enumerate(rows):
        y = 300 + k * 135
        b.append(g(pid, check_mark(800, y, 22) + text(845, y + 12, main, 36, SANS, INK, "start", 600)
                   + text(845, y + 56, sub, 28, SANS, MUTED, "start", 500), 'opacity="0"'))
    c = f.cue(i, "What can you do with this")
    show_head(f, "s11", c, chip=False)
    say_words(f, i, 0, "s11-q", "What can you do with this?")
    c = f.cue(i, "If your business runs AI privately")
    f.appear("#s11-lap", c, 0.45, 12)
    for k, (pid, _, _, phrase) in enumerate(rows):
        t = f.cue(i, phrase)
        f.appear(f"#{pid}", t - 0.1, 0.4, 8)
        f.sound("tick", t, 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 12 · for app makers, and everyone
def scene12(f):
    i, S = 11, f.S[11]
    x, y = 180, 300
    plain, cal = n("bpw_4b_gs64"), n("cal_4b_bpw_lo")
    b = [head("s12", 11, "For app makers, and everyone"),
         g("s12-pick", kicker(x, y - 26, "Example model picker", MUTED)
           + f'<rect x="{x}" y="{y}" width="760" height="380" rx="18" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + f'<rect x="{x}" y="{y}" width="760" height="70" rx="18" fill="{CODE}"/>'
           + text(x + 30, y + 46, "Choose a model file", 30, SANS, INK, "start", 600)
           + f'<rect x="{x + 30}" y="{y + 100}" width="700" height="110" rx="12" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + text(x + 56, y + 148, "Qwen3.5-4B · MLX", 30, SANS, INK, "start", 600)
           + f'<rect x="{x + 30}" y="{y + 236}" width="700" height="110" rx="12" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + text(x + 56, y + 284, "Qwen3.5-4B · MLX", 30, SANS, INK, "start", 600), 'opacity="0"'),
         g("s12-old", text(x + 56, y + 190, "4-bit", 28, SANS, MUTED, "start", 500) + text(x + 56, y + 326, "4-bit", 28, SANS, MUTED, "start", 500),
           'opacity="0"'),
         g("s12-new", text(x + 56, y + 190, f"{cal} bits per weight · calibrated", 28, SANS, INK, "start", 700)
           + text(x + 56, y + 326, f"{plain} bits per weight · plain", 28, SANS, MUTED, "start", 500), 'opacity="0"'),
         g("s12-rec", f'<rect x="{x + 494}" y="{y + 112}" width="222" height="46" rx="23" fill="{INK}"/>'
           + text(x + 605, y + 145, "Recommended", 28, SANS, "#ffffff", "middle", 600), 'opacity="0"')]
    hb, hs = est(f"bpw/{cfg('4B', 'gguf', 'Q4_K_M')}"), est(f"bpw/{cfg('4B', 'mlx', '4bit-gs64')}")
    for k, (v, key, col, cx) in enumerate(((hs, "bpw_4b_gs64", MLX, 1270), (hb, "bpw_4b_Q4_K_M", GGUF, 1590))):
        h = r2(v * 60)
        b.append(g(f"s12-bag{k}", f'<rect x="{cx - 110}" y="{r2(700 - h)}" width="220" height="{h}" rx="18" fill="{PANEL}" stroke="{col}" stroke-width="5"/>'
                   + g(f"s12-bl{k}", text(cx, r2(700 - h / 2 + 10), "“4-bit”", 34, SANS, MUTED, "middle", 600))
                   + g(f"s12-bv{k}", text(cx, r2(700 - h / 2 + 10), f"{n(key)} bits", 34, SANS, INK, "middle", 700), 'opacity="0"'), 'opacity="0"'))
    b.append(g("s12-t", text(1430, 300, "Pick by real size, not by the label", 34, SANS, INK, "middle", 600)
               + text(1430, 760, "MLX default 4-bit · GGUF Q4_K_M (Qwen3.5-4B)", 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    c = f.cue(i, "If you make AI apps")
    show_head(f, "s12", c - 0.2, chip=False)
    f.appear("#s12-pick", c, 0.45, 12)
    f.fade_in("#s12-old", c + 0.3, 0.3)
    c = f.cue(i, "show each file's real bits")
    f.to("#s12-old", {"opacity": 0, "duration": 0.3}, c)
    f.fade_in("#s12-new", c + 0.2, 0.4)
    f.sound("morph", c, 0.5)
    c = f.cue(i, "offer calibrated files first")
    f.pop("#s12-rec", c, 0.4)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "And if you simply use AI")
    f.appear("#s12-t", c, 0.4, 8)
    f.fromTo("#s12-bag0,#s12-bag1", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0, "duration": 0.45, "stagger": 0.15, "ease": "power3.out"}, c + 0.2)
    c = f.cue(i, "pick by real size")
    f.to("#s12-bl0,#s12-bl1", {"opacity": 0, "duration": 0.3}, c)
    f.fromTo("#s12-bv0,#s12-bv1", {"opacity": 0}, {"opacity": 1, "duration": 0.35}, c + 0.25)
    f.sound("pop", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 13 · close
def scene13(f):
    i, S = 12, f.S[12]
    b = [head("s13", 12, "What we found"),
         words_text("s13-a", 960, 330, "It's not the format.", 96, SERIF, INK),
         words_text("s13-b", 960, 470, "It's the bits.", 120, SERIF, INK, "middle", 600),
         g("s13-seal", seal(620, 640, 34) + text(620, 730, "rules sealed in advance", 30, SANS, INK, "middle", 600), 'opacity="0"'),
         g("s13-term", kicker(1300, 560, "Example", MUTED, "middle") + terminal(1300, 650, 420, 140), 'opacity="0"'),
         g("s13-end", text(960, 404, "Format Parity", 124, SERIF, INK, "middle")
           + text(960, 470, "What we found", 40, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"'),
         f'<line id="s13-rule" x1="790" y1="530" x2="1130" y2="530" stroke="{RULE}" stroke-width="2"/>',
         credit("s13-credit", 960, 790)]
    show_head(f, "s13", S + 0.1, chip=False)
    say_words(f, i, 0, "s13-a", "It's not the format.")
    say_words(f, i, 1, "s13-b", "It's the bits.")
    c = f.cue(i, "rules we sealed in advance")
    f.appear("#s13-seal", c - 0.2, 0.45, 10)
    f.sound("land", c, 0.5)
    c = f.cue(i, "rebuild it with one command")
    f.appear("#s13-term", c - 0.2, 0.45, 10)
    f.sound("tap", c, 0.4)
    c = f.cue(i, "This was Format Parity")
    f.to(",".join(f"#s13-a{k}" for k in range(4)) + "," + ",".join(f"#s13-b{k}" for k in range(3)) + ",#s13-seal,#s13-term,#s13-k,#s13-rail",
         {"opacity": 0, "duration": 0.4}, c - 0.4)
    f.appear("#s13-end", c, 0.8, 20)
    f.sound("logo", c, 1.0)
    f.draw("#s13-rule", c + 0.5, 0.6)
    f.fade_out("#wm", c + 0.6, 0.6)
    f.appear("#s13-credit", c + 0.8, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13]
