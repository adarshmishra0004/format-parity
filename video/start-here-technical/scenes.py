"""Start here, technical cut: fourteen scenes, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I kit/make.py start-here-technical video   (or any other step; see kit/make.py)
The storyline is the Claude Duet draft's, with the fixes in ../duet-films-review.md. The held frame is the decision
rule (scene 12). Every fact is in claims-register.csv; the tool call, the weight values and the interval are
labelled examples. The parity fixture's prompt and flights are the study's own (C004 to C006).
"""
from filmkit import esc, g, r2, text, ttext, words_text, say_words
from series import (CODE, FAINT, GGUF_RECIPES, INK, MLX_RECIPES, MUTED, PANEL, REF, RULE, SANS, SERIF, MONO, arrow,
                    check_mark, code_chip, credit, kicker, tag)
from starthere import band_axis, end_logo, fair_picture, flight_card, icon, rail, receipts, squares

TITLE = "Format Parity · Start here · Same model, two formats (technical cut)"

N = 14
LEAD = [0.7] + [0.6] * 13
TAIL = [1.3] * 11 + [2.6, 1.3, 4.6]
SEAM = ["cut"] + ["fade"] * 13
HOLD = {11}
NO_CAPTION = {(1, 0), (5, 0), (13, 1)}
DISPLAY = [("a hundred and eighty-nine dollars", "$189"), ("two hundred and twelve dollars", "$212"),
           ("two hundred and twelve dollar", "$212"), ("Kwen three point five", "Qwen3.5"),
           ("two, four and nine billion", "2, 4 and 9 billion"), ("over four billion", "over 4 billion"),
           ("sixteen bits per weight", "16 bits per weight"), ("eight and a half gigabytes", "8.5 gigabytes"),
           ("about five bits per weight", "about 5 bits per weight"), ("it's under three", "it's under 3"),
           ("five point two bits", "5.2 bits"), ("four point five", "4.5"), ("five point oh", "5.0"),
           ("group sizes thirty-two and sixty-four", "group sizes 32 and 64"), ("group size sixty-four", "group size 64"),
           ("group size thirty-two", "group size 32"), ("Q four K M", "Q4_K_M"), ("Q six K", "Q6_K"),
           ("Q three K M", "Q3_K_M"), ("M-L-X L-M", "mlx-lm"), ("M-L-X four-bit", "MLX 4-bit"), ("M-X-F-P four", "MXFP4"),
           ("D-W-Q", "DWQ"), ("eye-matrix", "imatrix"), ("bfloat sixteen", "bfloat16"), ("B F sixteen", "BF16"),
           ("llama dot C P P", "llama.cpp"), ("Apache two", "Apache-2.0"), ("nineteen recipes", "19 recipes"),
           ("eight G-G-U-F", "8 GGUF"), ("eleven M-L-X", "11 MLX"), ("eight-bit", "8-bit"),
           ("twenty-four gigabytes", "24 gigabytes"), ("M five Pro", "M5 Pro"), ("B-F-C-L v four", "BFCL v4"),
           ("two hundred and sixteen item", "216-item"), ("Tau two bench", "τ²-bench"), ("sixty tasks", "60 tasks"),
           ("State Carry", "StateCarry"), ("a hundred and fifty tasks", "150 tasks"),
           ("four k to sixty-four k", "4k to 64k"), ("thirty-two k", "32k"),
           ("temperature zero point seven, top-k twenty, top-p zero point eight", "temperature 0.7, top-k 20, top-p 0.8"),
           ("fifteen of fifteen", "15 of 15"), ("on fourteen", "on 14"), ("on eleven", "on 11"),
           ("ten thousand", "10,000"), ("twelve core tests", "12 core tests"),
           ("the fifth of December, twenty twenty-six", "5 December 2026"), ("pre-reg v one", "prereg-v1"),
           ("Format parity verify", "formatparity verify"), ("claims dot JSON", "claims.json"),
           ("four B", "4B"), ("two B", "2B"), ("nine B", "9B")]

PROMPT = "Find the cheapest BOM->DXB flight on 2027-02-01 and add it to my calendar."


def head(p, k, s):
    """The chapter dots and the scene's kicker."""
    return rail(p, N, k) + g(f"{p}-k", kicker(960, 140, s, MUTED, "middle"), 'opacity="0"')


def kicker_parts(prefix, x, y, parts):
    """A centred kicker whose parts (tspans #prefix0, #prefix1, ...) can appear one by one, without the line moving."""
    spans = "".join(f'<tspan id="{prefix}{k}" opacity="0">{esc(p.upper())}</tspan>' for k, p in enumerate(parts))
    return (f'<text x="{x}" y="{y}" font-family="{esc(SANS)}" font-size="28" fill="{MUTED}" text-anchor="middle" '
            f'font-weight="600" letter-spacing="3" style="white-space:pre">{spans}</text>')


def pulse(f, sel, t, s=1.08):
    f.fromTo(sel, {"scale": 1, "transformOrigin": "50% 50%"},
             {"scale": s, "duration": 0.22, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, t)


# ---------------------------------------------------------------- 1 · the parity slip
def scene1(f):
    i, S = 0, f.S[0]
    b = [rail("s1", N, 0), kicker_parts("s1-kp", 960, 140, ["Parity check", " · Qwen3.5-4B", " · BF16"]),
         code_chip("s1-req", 280, 222, 1360, PROMPT, 28, MONO),
         flight_card("s1-a", 400, 296, "AI983", "09:10", "$189"),
         flight_card("s1-b", 1080, 296, "EK501", "04:30", "$212"),
         g("s1-cheap", text(660, 506, "the cheapest", 28, SANS, INK, "middle", 600), 'opacity="0"')]
    for k, (fmt, eng) in enumerate((("GGUF", "llama.cpp"), ("MLX", "mlx-lm"))):
        y = 586 + k * 86
        b.append(g(f"s1-r{k}", tag(330, y, fmt, 150, 52, 28) + text(440, y + 10, eng, 30, SANS, MUTED, "start", 500)
                   + arrow(650, y, 820, y), 'opacity="0"'))
        b.append(g(f"s1-x{k}", text(850, y + 12, "calendar ← EK501 · $212", 34, SERIF, INK), 'opacity="0"'))
    b.append(g("s1-same", f'<path d="M1300 560 h20 v140 h-20" fill="none" stroke="{INK}" stroke-width="3"/>'
               + text(1350, 624, "Same wrong booking", 30, SANS, INK, "start", 700)
               + text(1350, 664, "at full precision: parity", 28, SANS, MUTED, "start", 500), 'opacity="0"'))
    b.append(code_chip("s1-not", 330, 800, 520, "Not a quantization result", 30, weight=600))
    b.append(code_chip("s1-kind", 900, 800, 620, "The kind of decision we measure", 30, weight=600))
    for k, phrase in enumerate(("During our parity check", "Kwen three point five, four B", "at B F sixteen")):
        f.fade_in(f"#s1-kp{k}", f.cue(i, phrase), 0.4)
    f.sound("rise", S + 0.05, 0.5)
    c = f.cue(i, "was asked to book the cheapest flight")
    f.appear("#s1-req", c - 0.2, 0.5, 12)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "a hundred and eighty-nine dollars")
    f.appear("#s1-a", c, 0.45, 14)
    f.fade_in("#s1-cheap", c + 0.8, 0.35)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "or two hundred and twelve dollars")
    f.appear("#s1-b", c, 0.45, 14)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "On both runtimes")
    f.appear("#s1-r0", c, 0.45, 10)
    f.appear("#s1-r1", c + 0.6, 0.45, 10)
    c = f.cue(i, "it booked the")
    f.appear("#s1-x0", c + 0.4, 0.45, 8)
    f.appear("#s1-x1", c + 0.6, 0.45, 8)
    f.sound("strike", c + 0.5, 0.5)
    c = f.cue(i, "Same wrong booking")
    f.appear("#s1-same", c, 0.45, 8)
    f.sound("glow", c, 0.45)
    f.appear("#s1-not", f.cue(i, "So it's not a quantization result"), 0.45, 10)
    c = f.cue(i, "It's the kind of decision we measure")
    f.appear("#s1-kind", c, 0.45, 10)
    f.sound("pop", c, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 2 · the question
Q1, Q2 = "The question: once you quantize,", "does the format change decisions like this one?"


def scene2(f):
    i, S = 1, f.S[1]
    b = [head("s2", 1, "The question"),
         code_chip("s2-bf", 700, 250, 520, "BF16: the same decision on both", 30, weight=600),
         g("s2-ar", arrow(960, 290, 960, 360), 'opacity="0"'),
         g("s2-tags", tag(740, 420, "GGUF", 170, 60, 32) + text(960, 436, "?", 56, SERIF, INK, "middle")
           + tag(1180, 420, "MLX", 170, 60, 32), 'opacity="0"'),
         g("s2-qz", text(960, 500, "quantized", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         words_text("s2-a", 960, 630, Q1, 60, SERIF, INK), words_text("s2-b", 960, 710, Q2, 60, SERIF, INK)]
    f.appear("#s2-k", S + 0.3, 0.45, 10)
    f.appear("#s2-bf", S + 0.4, 0.45, 10)
    say_words(f, i, 0, "s2-a", Q1)
    say_words(f, i, 0, "s2-b", Q2)
    c = f.cue(i, "once you quantize")
    f.fade_in("#s2-ar", c, 0.3)
    f.appear("#s2-tags", c + 0.2, 0.45, 10)
    f.fade_in("#s2-qz", c + 0.4, 0.35)
    f.sound("fold", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 3 · bits and groups
TRUE = [452, 611, 690, 905, 1013, 1188, 1262, 1447]
TICKS = [400 + k * 137.5 for k in range(9)]


def scene3(f):
    i, S = 2, f.S[2]
    snap = [min(TICKS, key=lambda t: abs(t - x)) for x in TRUE]
    b = [head("s3", 2, "Bits and groups"),
         g("s3-w", text(960, 218, "Weights: over 4 billion in our 4B", 40, SERIF, INK, "middle"), 'opacity="0"'),
         g("s3-l0", text(160, 322, "BF16", 32, MONO, INK, "start", 700), 'opacity="0"'),
         g("s3-l0b", text(400, 322, "16 bits per weight", 28, SANS, INK, "start", 500), 'opacity="0"'),
         g("s3-l0c", text(1440, 322, "8.5 GB", 28, SANS, INK, "end", 600), 'opacity="0"'),
         f'<line id="s3-b0" x1="400" y1="350" x2="1440" y2="350" stroke="{REF}" stroke-width="22"/>',
         g("s3-l1", text(160, 432, "~5 bits", 32, MONO, INK, "start", 700) + text(790, 468, "under 3 GB", 28, SANS, INK, "start", 600),
           'opacity="0"'),
         f'<line id="s3-b1" x1="400" y1="460" x2="760" y2="460" stroke="{INK}" stroke-width="22"/>',
         g("s3-ex", kicker(400, 560, "Example: one group of weights", MUTED), 'opacity="0"'),
         g("s3-ax", f'<line x1="400" y1="700" x2="1500" y2="700" stroke="{INK}" stroke-width="3"/>'
           + "".join(f'<line x1="{r2(t)}" y1="682" x2="{r2(t)}" y2="718" stroke="{INK}" stroke-width="3"/>' for t in TICKS)
           + text(1530, 710, "the grid", 28, SANS, MUTED, "start", 500), 'opacity="0"'),
         g("s3-sc", f'<path d="M{TICKS[4]} 748 v12 h{137.5} v-12" fill="none" stroke="{INK}" stroke-width="3"/>'
           + text(r2(TICKS[4] + 69), 800, "one scale per group", 28, SANS, INK, "middle", 600), 'opacity="0"'),
         g("s3-gh", "".join(f'<circle cx="{x}" cy="640" r="11" fill="none" stroke="{FAINT}" stroke-width="3"/>' for x in TRUE), 'opacity="0"'),
         g("s3-err", "".join(f'<line x1="{x}" y1="652" x2="{r2(sx)}" y2="690" stroke="{INK}" stroke-width="2.5" stroke-dasharray="5 5"/>'
                             for x, sx in zip(TRUE, snap)) + text(400, 860, "rounding error: the dashed gaps", 28, SANS, INK, "start", 600),
           'opacity="0"')]
    for k, x in enumerate(TRUE):
        b.append(f'<circle id="s3-d{k}" class="s3-d" cx="{x}" cy="640" r="11" fill="{INK}" opacity="0"/>')
    c = f.cue(i, "A model is its weights")
    f.appear("#s3-k", c - 0.2, 0.45, 10)
    f.appear("#s3-w", f.cue(i, "over four billion"), 0.45, 10)
    c = f.cue(i, "At B F sixteen")
    f.fade_in("#s3-l0", c, 0.35)
    f.draw("#s3-b0", c, 0.8)
    f.sound("rise", c, 0.45)
    f.fade_in("#s3-l0b", f.cue(i, "sixteen bits per weight"), 0.35)
    f.fade_in("#s3-l0c", f.cue(i, "about eight and a half gigabytes"), 0.35)
    c = f.cue(i, "Quantize to about five bits")
    f.fade_in("#s3-l1", c, 0.35)
    f.draw("#s3-b1", c + 0.2, 0.6)
    f.sound("fold", c + 0.2, 0.45)
    c = f.cue(i, "Each weight is rounded")
    f.fade_in("#s3-ex", c - 0.2, 0.3)
    f.fade_in("#s3-ax", c, 0.4)
    f.fromTo(".s3-d", {"opacity": 0, "scale": 0.5, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.3, "stagger": 0.05, "ease": "back.out(2)"}, c + 0.2)
    c = f.cue(i, "to a small grid of values")
    f.fade_in("#s3-gh", c, 0.2)
    for k, (x, sx) in enumerate(zip(TRUE, snap)):
        f.fromTo(f"#s3-d{k}", {"x": 0, "y": 0}, {"x": r2(sx - x), "y": 60, "duration": 0.5, "ease": "power2.inOut"}, c + 0.1 + k * 0.04)
    f.sound("drag", c + 0.1, 0.45)
    c = f.cue(i, "with a scale stored")
    f.appear("#s3-sc", c, 0.45, 8)
    f.sound("tick", c, 0.45)
    c = f.cue(i, "Fewer bits, more rounding error")
    f.fade_in("#s3-err", c, 0.4)
    f.sound("tap", c, 0.45)
    pulse(f, "#s3-err", f.cue(i, "The question is where that error lands"), 1.03)
    return "".join(b)


# ---------------------------------------------------------------- 4 · decision tokens
CODE_LINES = ["<tool_call>", "<function=book_flight>", "<parameter=flight>", None, "</parameter>", "</function>", "</tool_call>"]


def scene4(f):
    i, S = 3, f.S[3]
    x0, y0, lh, cw = 790, 268, 46, 18
    chat = (f'<rect x="150" y="220" width="470" height="210" rx="26" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
            + text(190, 282, "Chat", 36, SERIF, INK)
            + f'<line x1="190" y1="334" x2="580" y2="334" stroke="{RULE}" stroke-width="12" stroke-linecap="round"/>'
            + f'<line x1="190" y1="372" x2="470" y2="372" stroke="{RULE}" stroke-width="12" stroke-linecap="round"/>')
    b = [head("s4", 3, "Decision tokens"),
         g("s4-chat", chat + text(385, 480, "noise still reads fine", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s4-ex", kicker(750, 200, "Example · Qwen3.5's tool-call format", MUTED), 'opacity="0"'),
         g("s4-pan", f'<rect x="750" y="218" width="1010" height="352" rx="16" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>', 'opacity="0"')]
    for k, s in enumerate(CODE_LINES):
        if s:
            b.append(f'<g class="s4-ln" opacity="0">{text(x0, y0 + k * lh, s, 30, MONO, INK, "start", 500)}</g>')
    b.append(g("s4-v0", text(x0, y0 + 3 * lh, "AI983", 30, MONO, INK, "start", 700), 'class="s4-ln" opacity="0"'))
    b.append(g("s4-v1", text(x0, y0 + 3 * lh, "EK501", 30, MONO, INK, "start", 700), 'opacity="0"'))
    marks = [(0, 0, 11, "call opener"), (1, 10, 11, "tool name"), (3, 0, 5, "argument value")]
    for k, (ln, c0, n, lab) in enumerate(marks):
        xs, base = x0 + c0 * cw, y0 + ln * lh
        end = x0 + len(CODE_LINES[ln] or "AI983") * cw + 14  # the leader starts after the whole line
        b.append(g(f"s4-h{k}", f'<line x1="{xs}" y1="{base + 9}" x2="{xs + n * cw}" y2="{base + 9}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
                   + f'<line x1="{end}" y1="{base - 10}" x2="1340" y2="{base - 10}" stroke="{INK}" stroke-width="2" stroke-dasharray="2 6"/>'
                   + text(1360, base, lab, 30, SANS, INK, "start", 700), 'opacity="0"'))
    b.append(g("s4-out", text(1255, 650, "A valid call, the wrong flight, full confidence", 32, SANS, INK, "middle", 700), 'opacity="0"'))
    b.append(g("s4-strict", text(385, 650, "a tool call: exact, or wrong", 30, SANS, INK, "middle", 600), 'opacity="0"'))
    c = f.cue(i, "Chat tolerates noise")
    f.appear("#s4-k", c - 0.2, 0.45, 10)
    f.appear("#s4-chat", c, 0.45, 12)
    c = f.cue(i, "Tool calling doesn't")
    f.fade_in("#s4-ex", c, 0.3)
    f.fade_in("#s4-pan", c, 0.35)
    f.appear("#s4-strict", c + 0.2, 0.4, 6)
    f.sound("tap", c, 0.45)
    c = f.cue(i, "A tool call is structured output")
    f.fromTo(".s4-ln", {"opacity": 0, "x": -8}, {"opacity": 1, "x": 0, "duration": 0.3, "stagger": 0.12, "ease": "power2.out"}, c)
    f.sound("type", c, 0.4)
    for k, phrase in enumerate(("the call opener", "the tool name", "an argument value")):
        t = f.cue(i, phrase)
        f.fade_in(f"#s4-h{k}", t, 0.3)
        f.sound("tick", t, 0.5)
    c = f.cue(i, "Flip one")
    f.fade_out("#s4-v0", c + 0.1, 0.2)
    f.fade_in("#s4-v1", c + 0.25, 0.25)
    f.sound("error", c + 0.2, 0.45)
    f.appear("#s4-out", f.cue(i, "and the agent does the wrong thing"), 0.45, 8)
    return "".join(b)


# ---------------------------------------------------------------- 5 · two stacks
def scene5(f):
    i, S = 4, f.S[4]
    b = [head("s5", 4, "Two stacks on Apple Silicon")]
    # GGUF: one file
    b.append(g("s5-gc", tag(530, 236, "GGUF", 170, 60, 32) + text(530, 310, "llama.cpp · Metal", 32, SANS, INK, "middle", 600), 'opacity="0"'))
    b.append(g("s5-file", f'<path d="M380 360 h250 l50 50 v300 h-300 z" fill="{PANEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
               f'<path d="M630 360 v50 h50" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>', 'opacity="0"'))
    for k, s in enumerate(("weights", "metadata", "tokenizer")):
        y = 440 + k * 84
        b.append(g(f"s5-band{k}", f'<rect x="410" y="{y}" width="240" height="62" rx="10" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
                   + text(530, y + 42, s, 30, SANS, INK, "middle", 600), 'opacity="0"'))
    b.append(g("s5-gl", text(530, 760, "one .gguf file", 30, MONO, MUTED, "middle", 500), 'opacity="0"'))
    # MLX: a folder
    b.append(g("s5-mc", tag(1390, 236, "MLX", 170, 60, 32) + text(1390, 310, "mlx-lm · Apple's array framework", 32, SANS, INK, "middle", 600),
               'opacity="0"'))
    b.append(g("s5-fold", f'<path d="M1190 380 h120 l30 30 h250 v300 h-400 z" fill="{PANEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>',
               'opacity="0"'))
    for k, s in enumerate(("weights · .safetensors", "config.json")):
        y = 470 + k * 100
        b.append(g(f"s5-f{k}", f'<rect x="1225" y="{y}" width="330" height="62" rx="10" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
                   + text(1390, y + 42, s, 30, SANS if k == 0 else MONO, INK, "middle", 600), 'opacity="0"'))
    b.append(g("s5-ml", text(1390, 760, "a folder", 30, SANS, MUTED, "middle", 500), 'opacity="0"'))
    b.append(g("s5-same", text(960, 846, "Same base model · different quantization recipes and kernels", 34, SERIF, INK, "middle"), 'opacity="0"'))
    f.appear("#s5-k", f.cue(i, "On Apple Silicon"), 0.45, 10)
    c = f.cue(i, "G-G-U-F, run by")
    f.appear("#s5-gc", c, 0.45, 12)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "one file holding")
    f.appear("#s5-file", c, 0.45, 12)
    f.fade_in("#s5-gl", c + 0.4, 0.35)
    c = f.cue(i, "the weights, metadata and tokenizer")
    for k in range(3):
        f.appear(f"#s5-band{k}", c + k * 0.3, 0.4, 8)
    f.sound("tick", c, 0.45)
    c = f.cue(i, "And M-L-X")
    f.appear("#s5-mc", c, 0.45, 12)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "a folder of weights plus config")
    f.appear("#s5-fold", c, 0.45, 12)
    f.appear("#s5-f0", c + 0.3, 0.4, 8)
    f.appear("#s5-f1", c + 0.7, 0.4, 8)
    f.fade_in("#s5-ml", c + 0.4, 0.35)
    f.sound("tick", c + 0.3, 0.45)
    c = f.cue(i, "Same base model")
    f.appear("#s5-same", c, 0.5, 8)
    f.sound("glow", c, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 6 · same label, different size
H6 = "Same label, different size."
ROWS = [("GGUF", "Q4_K_M", 5.187, "5.19"), ("MLX", "4bit-gs64", 4.503, "4.50"), ("MLX", "4bit-gs32", 5.003, "5.00")]


def scene6(f):
    i, S = 5, f.S[5]
    b = [head("s6", 5, "Measured bits per weight · 4B"), words_text("s6-h", 960, 226, H6, 56, SERIF, INK)]
    for k, (fmt, name, bpw, lab) in enumerate(ROWS):
        y = (320, 450, 560)[k]
        b.append(g(f"s6-r{k}", tag(230, y, fmt, 150, 52, 28) + text(330, y + 11, name, 30, MONO, INK, "start", 600), 'opacity="0"'))
        b.append(g(f"s6-v{k}", text(r2(580 + bpw * 200), y + 11, lab, 30, MONO, INK, "start", 700), 'opacity="0"'))
        b.append(f'<line id="s6-b{k}" x1="560" y1="{y}" x2="{r2(560 + bpw * 200)}" y2="{y}" stroke="{INK}" stroke-width="30"/>')
    b.append(g("s6-note", text(560, 386, "embeddings and output head kept at Q6_K", 28, SANS, MUTED, "start", 500), 'opacity="0"'))
    b.append(g("s6-p", f'<rect x="150" y="640" width="790" height="180" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + kicker(190, 688, "Primary pair", MUTED) + text(190, 742, "Q4_K_M  ≈  4bit-gs32", 34, MONO, INK, "start", 700)
               + text(190, 790, "5.19 vs 5.00: the gap left is reported", 28, SANS, MUTED, "start", 500), 'opacity="0"'))
    b.append(g("s6-s", f'<rect x="980" y="640" width="790" height="180" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
               + kicker(1020, 688, "Secondary pair", MUTED) + text(1020, 742, "Q4_K_M  vs  4bit-gs64", 34, MONO, INK, "start", 700)
               + text(1020, 790, "the default recipes, kept in", 28, SANS, MUTED, "start", 500), 'opacity="0"'))
    f.appear("#s6-k", S + 0.3, 0.45, 10)
    say_words(f, i, 0, "s6-h", H6)
    c = f.cue(i, "Q four K M measures")
    f.fade_in("#s6-r0", c, 0.35)
    f.draw("#s6-b0", c + 0.1, 0.7)
    f.sound("rise", c, 0.45)
    f.fade_in("#s6-v0", f.cue(i, "about five point two"), 0.3)
    f.appear("#s6-note", f.cue(i, "because it keeps the embeddings"), 0.4, 6)
    c = f.cue(i, "M-L-X four-bit, at group size sixty-four")
    f.fade_in("#s6-r1", c, 0.35)
    f.draw("#s6-b1", c + 0.1, 0.7)
    f.sound("tick", c, 0.45)
    f.fade_in("#s6-v1", f.cue(i, "measures four point five"), 0.3)
    pulse(f, "#s6-r0", f.cue(i, "So our primary pair"), 1.05)
    c = f.cue(i, "at group size thirty-two")
    f.fade_in("#s6-r2", c, 0.35)
    f.draw("#s6-b2", c + 0.1, 0.7)
    f.sound("tick", c, 0.45)
    f.fade_in("#s6-v2", f.cue(i, "which measures five point oh"), 0.3)
    c = f.cue(i, "and we report the gap")
    f.to("#s6-r1, #s6-b1, #s6-v1", {"opacity": 0.3, "duration": 0.3}, c - 0.4)  # a later tween: to, never a second fromTo
    f.appear("#s6-p", c - 0.2, 0.45, 10)
    f.sound("success", c, 0.45)
    c = f.cue(i, "The default-recipe pair")
    f.to("#s6-r1, #s6-b1, #s6-v1", {"opacity": 1, "duration": 0.3}, c)
    f.to("#s6-r2, #s6-b2, #s6-v2", {"opacity": 0.3, "duration": 0.3}, c)
    f.appear("#s6-s", c, 0.45, 10)
    f.sound("pop", c, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 7 · six questions
HYP = [("H0", "Runtimes differ?", "at BF16, before quantizing", "Do the runtimes differ"),
       ("H1", "Format matters?", "at matched size", "At matched size"),
       ("H2", "Calibration helps?", "imatrix vs DWQ", "Does calibration help"),
       ("H3", "Damage on decisions?", "on decision tokens", "Is the damage concentrated"),
       ("H4", "Grows with context?", "StateCarry, 4k to 64k", "Does it grow with context length"),
       ("H5", "Shrinks with size?", "2B, then 4B, then 9B", "or shrink with model size")]


def scene7(f):
    i, S = 6, f.S[6]
    b = [head("s7", 6, "Six pre-registered questions")]
    for k, (hid, title, sub, _) in enumerate(HYP):
        x, y = 150 + (k % 3) * 555, 190 + (k // 3) * 240
        b.append(g(f"s7-h{k}", f'<rect x="{x}" y="{y}" width="510" height="210" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                   + kicker(x + 36, y + 52, hid, MUTED) + text(x + 36, y + 118, title, 40, SERIF, INK), 'opacity="0"'))
        b.append(g(f"s7-u{k}", text(x + 36, y + 170, sub, 28, SANS, MUTED, "start", 500), 'opacity="0"'))
    b.append(code_chip("s7-a", 150, 760, 780, "Answers: from the main runs", 32, weight=600))
    b.append(code_chip("s7-n", 990, 760, 780, "A null result: same prominence", 32, weight=600))
    f.appear("#s7-k", f.cue(i, "We pre-registered six questions"), 0.45, 10)
    for k, (_, _, _, phrase) in enumerate(HYP):
        t = f.cue(i, phrase)
        f.appear(f"#s7-h{k}", t, 0.45, 12)
        f.fade_in(f"#s7-u{k}", f.cue(i, "eye-matrix on one side") if k == 2 else t + 0.5, 0.35)
        f.sound("pop" if k == 0 else "tick", t, 0.45)
    c = f.cue(i, "and the main runs answer them")
    f.appear("#s7-a", c, 0.45, 8)
    c = f.cue(i, "A null result gets")
    f.appear("#s7-n", c, 0.45, 8)
    f.sound("glow", c, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 8 · models and recipes
SIZES = [("2B", 70, "8 + 10"), ("4B", 96, "8 + 11"), ("9B", 130, "7 + 8")]


def scene8(f):
    i, S = 7, f.S[7]
    b = [head("s8", 7, "Models and recipes"),
         g("s8-fam", kicker(150, 200, "Qwen3.5 · Apache-2.0", MUTED), 'opacity="0"'),
         g("s8-pin", text(150, 240, "pinned revisions", 28, SANS, INK, "start", 600), 'opacity="0"')]
    for k, (name, s, n) in enumerate(SIZES):
        cx = 230 + k * 170
        b.append(g(f"s8-s{k}", f'<rect x="{cx - s / 2}" y="{390 - s}" width="{s}" height="{s}" rx="12" fill="{INK}"/>'
                   + text(cx, 436, name, 34, SERIF, INK, "middle"), 'opacity="0"'))
        b.append(g(f"s8-n{k}", text(cx, 478, n, 28, MONO, INK, "middle", 600), 'opacity="0"'))
    b.append(g("s8-nl", text(400, 518, "GGUF + MLX recipes", 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    layers = ""
    for k in range(4):
        y = 600 + k * 52
        full = k == 3
        layers += (f'<rect x="150" y="{y}" width="490" height="42" rx="8" fill="{INK if full else PANEL}" stroke="{INK if full else RULE}" stroke-width="2"/>'
                   + text(395, y + 31, "full attention" if full else "Gated DeltaNet · linear", 28, SANS, "#ffffff" if full else INK, "middle", 600))
    b.append(g("s8-lay", kicker(150, 580, "Hybrid: 3 of every 4 layers", MUTED) + layers, 'opacity="0"'))
    b.append(g("s8-r4", kicker(706, 200, "On the 4B: 19 recipes", MUTED), 'opacity="0"'))
    b.append(g("s8-gt", tag(781, 250, "GGUF", 150, 52, 28), 'opacity="0"'))
    b.append(g("s8-mt", tag(781, 450, "MLX", 150, 52, 28), 'opacity="0"'))

    def chips(prefix, names, rows, y0):
        out, k = [], 0
        for r, n in enumerate(rows):
            w = (1084 - 8 * (n - 1)) / n
            for c in range(n):
                out.append(code_chip(f"{prefix}{k}", r2(706 + c * (w + 8)), y0 + r * 60, r2(w), names[k], 28, SANS, 50, weight=600))
                k += 1
        return out

    b += chips("s8-g", GGUF_RECIPES, (4, 4), 310)
    b += chips("s8-m", MLX_RECIPES, (4, 4, 3), 510)
    b.append(g("s8-ref", f'<rect x="706" y="712" width="1084" height="140" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + text(746, 770, "References: BF16 for the 2B and 4B", 34, SERIF, INK), 'opacity="0"'))
    ref9 = ["9B: 8-bit,", " since BF16 (19.3 GB) doesn't fit in 24 GB", " · M5 Pro"]
    b.append(f'<text x="746" y="820" font-family="{esc(SANS)}" font-size="28" fill="{MUTED}" font-weight="500" style="white-space:pre">'
             + "".join(f'<tspan id="s8-q{k}" opacity="0">{esc(s)}</tspan>' for k, s in enumerate(ref9)) + "</text>")
    c = f.cue(i, "The models")
    f.appear("#s8-k", c - 0.2, 0.45, 10)
    f.fade_in("#s8-fam", c, 0.35)
    c = f.cue(i, "at two, four and nine billion parameters")
    for k in range(3):
        f.appear(f"#s8-s{k}", c + k * 0.25, 0.45, 12)
    f.sound("pop", c, 0.5)
    f.appear("#s8-pin", f.cue(i, "at pinned revisions"), 0.4, 6)
    c = f.cue(i, "They're hybrids")
    f.appear("#s8-lay", c, 0.5, 10)
    f.sound("tick", c, 0.45)
    c = f.cue(i, "Each size gets up to nineteen recipes")
    for k in range(3):
        f.fade_in(f"#s8-n{k}", c + k * 0.15, 0.3)
    f.fade_in("#s8-nl", c + 0.5, 0.3)
    c = f.cue(i, "On the four B")
    f.fade_in("#s8-r4", c, 0.35)
    c = f.cue(i, "eight G-G-U-F")
    f.appear("#s8-gt", c, 0.4, 8)
    f.fromTo(", ".join(f"#s8-g{k}" for k in range(8)), {"opacity": 0, "y": 8}, {"opacity": 1, "y": 0, "duration": 0.3, "stagger": 0.06}, c + 0.1)
    f.sound("drag", c, 0.4)
    c = f.cue(i, "from B F sixteen down to Q three K M")
    pulse(f, "#s8-g0", c + 0.2)
    pulse(f, "#s8-g7", c + 1.0)
    c = f.cue(i, "and eleven M-L-X")
    f.appear("#s8-mt", c, 0.4, 8)
    f.fromTo(", ".join(f"#s8-m{k}" for k in range(11)), {"opacity": 0, "y": 8}, {"opacity": 1, "y": 0, "duration": 0.3, "stagger": 0.06}, c + 0.1)
    f.sound("drag", c, 0.4)
    mlx = [f"#s8-m{k}" for k in range(11)]
    c = f.cue(i, "including group sizes thirty-two and sixty-four")
    f.to(", ".join(m for k, m in enumerate(mlx) if k not in (4, 5)), {"opacity": 0.35, "duration": 0.3}, c + 0.7)
    c = f.cue(i, "D-W-Q and M-X-F-P four")
    f.to("#s8-m4, #s8-m5", {"opacity": 0.35, "duration": 0.3}, c)
    f.to("#s8-m7, #s8-m8", {"opacity": 1, "duration": 0.3}, c)
    c = f.cue(i, "The references are B F sixteen")
    f.appear("#s8-ref", c, 0.45, 10)
    f.sound("pop", c, 0.45)
    f.to(", ".join(mlx), {"opacity": 1, "duration": 0.3}, c)
    pulse(f, "#s8-g0", c + 1.2)
    pulse(f, "#s8-m0", c + 1.5)
    for k, phrase in enumerate(("except for the nine B", "it doesn't fit", "on an M five Pro")):
        f.fade_in(f"#s8-q{k}", f.cue(i, phrase), 0.35)
    return "".join(b)


# ---------------------------------------------------------------- 9 · benchmarks
BENCH = [("paper", "BFCL v4", ["216 items", "stratified subset"], "starting with B-F-C-L v four",
          ["a two hundred and sixteen item", "stratified subset"]),
         ("wheel", "τ²-bench", ["60 tasks", "retail, airline, telecom", "simulated user, judge-free", "run on the 2B and 4B"], "Tau two bench",
          ["sixty tasks", "across retail", "with a simulated user", "run on the two B"]),
         ("sign", "StateCarry", ["150 tasks, our own", "3 current values of 1 record", "buried under filler", "4k to 64k tokens"],
          "And State Carry, our own", ["a hundred and fifty tasks", "three current values", "buried under filler", "at four k to sixty-four k"])]
CTX = ["4k", "8k", "16k", "32k", "64k"]


def scene9(f):
    i, S = 8, f.S[8]
    b = [head("s9", 8, "Three benchmarks")]
    for k, (kind, name, lines, _, _) in enumerate(BENCH):
        x = 150 + k * 555
        cx = x + 255
        body = (f'<rect x="{x}" y="180" width="510" height="480" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                + icon(kind, cx, 286, 0.42) + text(cx, 410, name, 40, SERIF, INK, "middle"))
        b.append(g(f"s9-b{k}", body, 'opacity="0"'))
        b += [g(f"s9-l{k}{j}", text(cx, 462 + j * 44, s, 28, SANS, INK if j == 0 else MUTED, "middle", 600 if j == 0 else 500), 'opacity="0"')
              for j, s in enumerate(lines)]
    xs = [460 + j * 260 for j in range(5)]
    b.append(g("s9-ax", f'<line x1="{xs[0]}" y1="772" x2="{xs[-1]}" y2="772" stroke="{INK}" stroke-width="3"/>'
               + "".join(f'<line x1="{x}" y1="760" x2="{x}" y2="784" stroke="{INK}" stroke-width="3"/>' + text(x, 820, s, 28, MONO, INK, "middle", 600)
                         for x, s in zip(xs, CTX))
               + f'<line x1="{xs[0]}" y1="738" x2="{xs[-1]}" y2="738" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
               + text(420, 748, "2B · 4B", 28, SANS, INK, "end", 600)
               + text(1556, 820, "context length", 28, SANS, MUTED, "start", 500), 'opacity="0"'))
    b.append(g("s9-9b", f'<line x1="{xs[0]}" y1="706" x2="{xs[3]}" y2="706" stroke="{REF}" stroke-width="12" stroke-linecap="round"/>'
               + text(420, 716, "9B", 28, SANS, INK, "end", 600) + text(xs[3] + 30, 716, "stops at 32k", 28, SANS, MUTED, "start", 500),
               'opacity="0"'))
    c = f.cue(i, "There are three benchmarks")
    f.appear("#s9-k", c, 0.45, 10)
    for k, (_, _, _, phrase, said) in enumerate(BENCH):
        t = f.cue(i, phrase)
        f.appear(f"#s9-b{k}", t, 0.5, 14)
        f.sound("pop", t, 0.45)
        for j, p in enumerate(said):
            f.fade_in(f"#s9-l{k}{j}", f.cue(i, p), 0.3)
    c = f.cue(i, "at four k to sixty-four k tokens")
    f.fade_in("#s9-ax", c, 0.4)
    f.sound("tick", c, 0.45)
    c = f.cue(i, "The nine B stops")
    f.appear("#s9-9b", c, 0.45, 6)
    f.sound("tap", c, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 10 · fairness
def scene10(f):
    i, S = 9, f.S[9]
    y = 350
    pic, ids = fair_picture("s10", y, sub=False)
    b = [head("s10", 9, "Fairness, engineered"), pic,
         g("s10-ps", text(590, y + 128, "HF template + tokenizer", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s10-cs", text(1350, y + 128, "decode + one parser", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s10-sk", kicker(300, 584, "Same sampler, same order", MUTED), 'opacity="0"')]
    chips = [("temperature 0.7", 300, 290), ("top-k 20", 660, 220), ("top-p 0.8", 950, 220), ("same stop tokens", 1290, 330)]
    for k, (s, x, w) in enumerate(chips):
        b.append(code_chip(f"s10-s{k}", x, 640, w, s, 30, weight=600))
    b.append(g("s10-sa", arrow(598, 640, 652, 640) + arrow(888, 640, 942, 640), 'opacity="0"'))
    for k, (s, x, w) in enumerate((("Thinking off", 300, 250), ("Tool choice never forced", 570, 400), ("No constrained decoding", 990, 400))):
        b.append(code_chip(f"s10-o{k}", x, 730, w, s, 30, weight=600))
    b.append(code_chip("s10-seed", 300, 820, 820, "Seed per prompt: the same seed in every config", 30, weight=600))
    c = f.cue(i, "Fairness is engineered")
    f.appear("#s10-k", c, 0.45, 10)
    c = f.cue(i, "One proxy applies")
    for k, key in enumerate(["req", "a0", "proxy"]):
        f.fade_in(f"#s10-{key}", c + k * 0.15, 0.35)
    f.fade_in("#s10-ps", c + 0.6, 0.35)
    f.sound("pop", c, 0.45)
    c = f.cue(i, "so both runtimes get identical token IDs")
    f.fade_in("#s10-a1", c, 0.3)
    f.appear("#s10-eng", c + 0.15, 0.45, 8)
    f.sound("tick", c, 0.45)
    c = f.cue(i, "Outputs are decoded")
    for k, key in enumerate(["a2", "check", "a3", "verdict"]):
        f.fade_in(f"#s10-{key}", c + k * 0.15, 0.35)
    f.fade_in("#s10-cs", c + 0.5, 0.35)
    f.sound("tick", c, 0.45)
    c = f.cue(i, "The sampler is the same")
    f.fade_in("#s10-sk", c, 0.3)
    t = f.cue(i, "temperature zero point seven")
    f.appear("#s10-s0", t, 0.35, 6)
    f.fade_in("#s10-sa", t + 0.6, 0.3)
    f.appear("#s10-s1", f.cue(i, "top-k twenty"), 0.35, 6)
    f.appear("#s10-s2", f.cue(i, "top-p zero point eight"), 0.35, 6)
    f.appear("#s10-s3", f.cue(i, "with the same stop tokens"), 0.35, 6)
    f.sound("tick", t, 0.4)
    for k, phrase in enumerate(("Thinking is off", "tool choice is never forced", "and there's no constrained decoding")):
        t = f.cue(i, phrase)
        f.appear(f"#s10-o{k}", t, 0.35, 6)
        f.sound("tap", t, 0.4)
    c = f.cue(i, "Seeds are derived per prompt")
    f.appear("#s10-seed", c, 0.4, 6)
    f.sound("glow", c, 0.45)
    pulse(f, "#s10-seed", f.cue(i, "so every config gets the same seed"), 1.05)
    return "".join(b)


# ---------------------------------------------------------------- 11 · the parity gate
GATE = [("Same tool", 15, "same tool on fifteen"), ("Same arguments", 14, "same arguments on fourteen"),
        ("Token-identical", 11, "token-identical on eleven")]


def scene11(f):
    i, S = 10, f.S[10]
    b = [head("s11", 10, "Parity gate · 4B · BF16")]
    for k, (lab, n, _) in enumerate(GATE):
        y = 260 + k * 100
        b.append(g(f"s11-l{k}", text(150, y + 11, lab, 32, SANS, INK, "start", 700), 'opacity="0"'))
        b.append(squares(f"s11-q{k}", 560, y, 15, n))
        b.append(g(f"s11-n{k}", text(1340, y + 11, f"{n} of 15", 32, MONO, INK, "start", 700), 'opacity="0"'))
    b.append(g("s11-pass", check_mark(1610, 360, 26) + text(1650, 370, "passed", 32, SANS, INK, "start", 700)
               + text(1584, 420, "gates G1 to G4", 28, SANS, MUTED, "start", 500), 'opacity="0"'))
    b.append(g("s11-tie", f'<rect x="360" y="600" width="1200" height="240" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + kicker(400, 650, "Every divergence", MUTED)
               + text(400, 716, "An exact tie in MLX's bfloat16 logits", 40, SERIF, INK)
               + text(400, 770, "top two tokens, margin 0.000; MLX breaks it by token index", 28, SANS, MUTED, "start", 500)
               + f'<rect x="1360" y="680" width="54" height="120" rx="6" fill="{INK}"/><rect x="1450" y="680" width="54" height="120" rx="6" fill="{INK}"/>'
               + text(1432, 760, "=", 40, SERIF, INK, "middle"), 'opacity="0"'))
    b.append(g("s11-note", text(960, 560, "A setup check at full size, not a study result", 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    c = f.cue(i, "The parity gate")
    f.appear("#s11-k", c, 0.45, 10)
    f.fade_in("#s11-note", c + 0.4, 0.35)
    c = f.cue(i, "passed")
    f.appear("#s11-pass", c, 0.4, 8)
    f.sound("success", c, 0.45)
    for k, (_, _, phrase) in enumerate(GATE):
        t = f.cue(i, phrase)
        f.fade_in(f"#s11-l{k}", t - 0.1, 0.3)
        f.fromTo(f".s11-q{k}", {"opacity": 0, "scale": 0.6, "transformOrigin": "50% 50%"},
                 {"opacity": 1, "scale": 1, "duration": 0.25, "stagger": 0.03, "ease": "power2.out"}, t)
        f.fade_in(f"#s11-n{k}", t + 0.6, 0.3)
        f.sound("tick", t, 0.4)
    c = f.cue(i, "Every divergence")
    f.appear("#s11-tie", c, 0.5, 12)
    f.sound("glow", c, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 12 · damage and the decision rule (held)
def scene12(f):
    i, S = 11, f.S[11]
    b = [head("s12", 11, "Damage, format effect, decision rule"),
         g("s12-e1", text(960, 232, "damage = score(reference) − score(quantized)", 44, SERIF, INK, "middle")
           + text(960, 276, "within one runtime", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s12-e2", text(960, 352, "format effect = damage(MLX) − damage(GGUF)", 44, SERIF, INK, "middle")
           + text(960, 396, "a difference in differences", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s12-ax", band_axis("s12", 600), 'opacity="0"'),
         g("s12-pl", text(960, 742, "placebo: the same reference, two seeds, half the items", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s12-ci", f'<line x1="880" y1="600" x2="1130" y2="600" stroke="{INK}" stroke-width="6"/>'
           f'<line x1="880" y1="584" x2="880" y2="616" stroke="{INK}" stroke-width="5"/><line x1="1130" y1="584" x2="1130" y2="616" stroke="{INK}" stroke-width="5"/>'
           f'<circle cx="1005" cy="600" r="13" fill="{INK}"/>' + text(1005, 560, "example interval", 28, SANS, INK, "middle", 600), 'opacity="0"'),
         g("s12-ok", text(1375, 668, "counts", 30, SANS, INK, "middle", 700), 'opacity="0"'),
         code_chip("s12-c0", 300, 822, 620, "10,000 paired bootstrap resamples", 30, weight=600),
         code_chip("s12-c1", 1000, 822, 620, "Holm across 12 core tests", 30, weight=600)]
    c = f.cue(i, "Damage is measured within a runtime")
    f.appear("#s12-k", c - 0.2, 0.45, 10)
    f.appear("#s12-e1", c, 0.5, 10)
    f.sound("pop", c, 0.45)
    c = f.cue(i, "The format effect is")
    f.appear("#s12-e2", c, 0.5, 10)
    f.sound("pop", c, 0.45)
    c = f.cue(i, "The noise floor is a placebo")
    f.fade_in("#s12-ax", c, 0.5)
    f.sound("glow", c, 0.45)
    f.fade_in("#s12-pl", f.cue(i, "the same reference, run with two seeds"), 0.4)
    c = f.cue(i, "An effect counts only if")
    f.appear("#s12-ci", c, 0.45, 8)
    f.appear("#s12-c0", f.cue(i, "from ten thousand resamples"), 0.4, 6)
    c = f.cue(i, "excludes zero and clears the floor")
    f.fromTo("#s12-ci", {"x": 0}, {"x": 370, "duration": 0.9, "ease": "power2.inOut"}, c)
    f.fade_in("#s12-ok", c + 0.9, 0.3)
    f.sound("drag", c, 0.45)
    c = f.cue(i, "with Holm correction")
    f.appear("#s12-c1", c, 0.4, 6)
    f.sound("success", c, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 13 · freeze and provenance
VERIFY = ["PASS  runs: traces, chains, canaries, manifests", "PASS  rescoring reproduces data/items.parquet byte for byte",
          "PASS  claims.json rebuild reproduces data/claims.json byte for byte"]


def scene13(f):
    i, S = 12, f.S[12]
    b = [head("s13", 12, "Frozen, hashed, checkable")]
    panels = [("Frozen", "prereg-v1", "5 December 2026"), ("Since then", "Dated amendments", "before or after data"),
              ("Hashed", "sha256", "content hashes"), ("Sealed", "Hash chain", "final hash → ledger")]
    for k, (kick, title, sub) in enumerate(panels):
        x = 150 + k * 410
        cx = x + 185
        fam = MONO if k in (0, 2) else SERIF
        tt = text(cx, 476, title, 34, fam, INK, "middle", 700 if fam == MONO else 400)
        st = text(cx, 526, sub, 28, SANS, MUTED, "middle", 500)
        frame = (f'<rect x="{x}" y="180" width="370" height="380" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                 + kicker(cx, 222, kick, MUTED, "middle"))
        if k == 0:  # the freeze panel's tag and date arrive with their words
            b += [g("s13-p0", frame, 'opacity="0"'), g("s13-p0t", tt, 'opacity="0"'), g("s13-p0s", st, 'opacity="0"')]
        else:
            b.append(g(f"s13-p{k}", frame + tt + st, 'opacity="0"'))
    for j, s in enumerate(("protocol", "item lists", "analysis code")):
        b.append(g(f"s13-a{j}", check_mark(210, 282 + j * 50, 16) + text(240, 292 + j * 50, s, 28, SANS, INK, "start", 600), 'opacity="0"'))
    for j, d in enumerate(("5 Dec", "6 Dec", "7 Dec", "12 Dec")):
        b.append(g(f"s13-d{j}", f'<rect x="650" y="{242 + j * 48}" width="190" height="42" rx="8" fill="{PANEL}" stroke="{INK}" stroke-width="2.5"/>'
                   + text(745, 273 + j * 48, d, 28, MONO, INK, "middle", 700), 'opacity="0"'))
    b.append(g("s13-h", "".join(text(1155, 292 + j * 44, s, 28, SANS, INK, "middle", 600)
                                for j, s in enumerate(("model files", "item lists", "prompts, configs"))), 'opacity="0"'))
    b.append(g("s13-r", f'<g transform="translate(1565 335) scale(0.85) translate(-1565 -335)">{receipts(1565, 335)}</g>', 'opacity="0"'))
    b.append(g("s13-tk", kicker(150, 606, "Example: what a pass looks like", MUTED), 'opacity="0"'))
    b.append(g("s13-term", f'<rect x="150" y="626" width="1600" height="254" rx="14" fill="{INK}"/>', 'opacity="0"'))
    b.append(ttext("s13-cmd", 190, 674, "$ formatparity verify", 28, MONO, "#ffffff", "start", 600))
    for j, s in enumerate(VERIFY):
        b.append(g(f"s13-v{j}", text(190, 722 + j * 44, s, 28, MONO, "#ffffff", "start", 500), 'opacity="0"'))
    b.append(g("s13-ok", text(190, 856, "VERIFIED: every check passed", 28, MONO, "#ffffff", "start", 700), 'opacity="0"'))
    c = f.cue(i, "All of this was frozen")
    f.appear("#s13-k", c - 0.2, 0.45, 10)
    f.appear("#s13-p0", c, 0.5, 12)
    f.sound("strike", c + 0.2, 0.5)
    f.fade_in("#s13-p0s", f.cue(i, "on the fifth of December"), 0.35)
    f.fade_in("#s13-p0t", f.cue(i, "at git tag pre-reg v one"), 0.35)
    c = f.cue(i, "the protocol, the item lists and the analysis code")
    for j in range(3):
        f.fade_in(f"#s13-a{j}", c + j * 0.45, 0.3)
    c = f.cue(i, "Changes since are dated amendments")
    f.appear("#s13-p1", c, 0.5, 12)
    for j in range(4):
        f.appear(f"#s13-d{j}", c + 0.4 + j * 0.2, 0.35, 6)
    f.sound("pop", c, 0.45)
    c = f.cue(i, "Every model file")
    f.appear("#s13-p2", c, 0.5, 12)
    f.fade_in("#s13-h", c + 0.4, 0.4)
    f.sound("pop", c, 0.45)
    c = f.cue(i, "Traces are hash-chained")
    f.appear("#s13-p3", c, 0.5, 12)
    f.fade_in("#s13-r", c + 0.3, 0.4)
    f.sound("pop", c, 0.45)
    c = f.cue(i, "Format parity verify checks")
    f.fade_in("#s13-tk", c - 0.3, 0.3)
    f.fade_in("#s13-term", c - 0.3, 0.35)
    f.type("#s13-cmd", c - 0.1, "$ formatparity verify", 22)
    for j, phrase in enumerate(("the chains", "rescores every item", "and rebuilds claims dot JSON")):
        t = f.cue(i, phrase)
        f.fade_in(f"#s13-v{j}", t + 0.2, 0.25)
        f.sound("tick", t + 0.2, 0.45)
    c = f.cue(i, "which must match byte for byte")
    f.fade_in("#s13-ok", c + 0.3, 0.3)
    f.sound("success", c + 0.3, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 14 · payoff, and the end card
WORD = "The runs are done, and you won't have to take our word for it."


def scene14(f):
    i, S = 13, f.S[13]
    b = [head("s14", 13, "The payoff"),
         g("s14-pair", tag(700, 230, "GGUF", 170, 60, 32) + text(700, 300, "Q4_K_M · 5.19", 30, MONO, INK, "middle", 600)
           + text(960, 252, "≈", 64, SERIF, INK, "middle")
           + tag(1220, 230, "MLX", 170, 60, 32) + text(1220, 300, "4bit-gs32 · 5.00", 30, MONO, INK, "middle", 600), 'opacity="0"'),
         g("s14-mem", text(960, 360, "the same memory budget", 30, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s14-q1", text(960, 460, "Does your choice of format matter for agents?", 46, SERIF, INK, "middle"), 'opacity="0"'),
         g("s14-q2", text(960, 530, "And if it does, which decisions break?", 46, SERIF, INK, "middle"), 'opacity="0"'),
         g("s14-wg", words_text("s14-w", 960, 660, WORD, 44, SERIF, INK)),
         end_logo("s14", "Start here · the technical cut"), credit("s14-credit", 960, 790)]
    c = f.cue(i, "So the payoff")
    f.appear("#s14-k", c - 0.2, 0.45, 10)
    f.appear("#s14-pair", c, 0.5, 12)
    f.sound("rise", c, 0.45)
    f.fade_in("#s14-mem", f.cue(i, "at the same memory budget"), 0.35)
    c = f.cue(i, "does your choice of format matter")
    f.appear("#s14-q1", c, 0.45, 10)
    f.sound("pop", c, 0.45)
    c = f.cue(i, "which decisions break")
    f.appear("#s14-q2", c - 0.6, 0.45, 10)
    f.sound("pop", c - 0.6, 0.45)
    say_words(f, i, 1, "s14-w", WORD)
    f.sound("glow", f.cue(i, "The runs are done"), 0.45)
    t = f.cue(i, "The results film is next") - 0.1
    f.fade_out("#s14-k, #s14-pair, #s14-mem, #s14-q1, #s14-q2, #s14-wg, #s14-rail", t, 0.4)
    f.appear("#s14-logo", t + 0.5, 0.8, 24)
    f.sound("logo", t + 0.5, 1.0)
    f.appear("#s14-series", t + 0.9, 0.6, 12)
    f.draw("#s14-rule", t + 1.1, 0.6)
    f.fade_out("#wm", t + 1.1, 0.6)
    f.appear("#s14-credit", t + 1.3, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13, scene14]
