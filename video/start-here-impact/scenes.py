"""Start here, everyday cut: thirteen scenes, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I kit/make.py start-here-impact video   (or any other step; see kit/make.py)
The storyline is the Claude Duet draft's, with the fixes in ../duet-films-review.md. The key picture is the matched
pair and its question (scene 8, held). Every fact is in claims-register.csv; every example is labelled on screen.
Each scene carries the chapter dots (starthere.rail); the seams are fades, so the dots read as one progress line.
"""
from filmkit import g, r2, text, words_text, say_words
from series import (BAND, CODE, FAINT, INK, MUTED, PANEL, REF, RULE, SANS, SERIF, MONO, agent, arrow, check_mark,
                    code_chip, credit, engine_card, kicker, label_box, tag, tag_g, tool_icon)
from starthere import (band_axis, cloud, coin, envelope, fair_picture, flight_card, icon, laptop, rail, receipts,
                       seal, squares, terminal, end_logo)

TITLE = "Format Parity · Start here · Same AI, packed two ways (everyday cut)"

N = 13
LEAD = [0.7] + [0.6] * 12
TAIL = [1.3, 1.2, 1.1, 1.2, 1.2, 1.2, 1.3, 2.6, 1.3, 1.3, 1.3, 1.3, 4.6]
SEAM = ["cut"] + ["fade"] * 12
HOLD = {7}
NO_CAPTION = {(1, 1), (12, 2)}
DISPLAY = [("a hundred and eighty-nine dollars", "$189"), ("two hundred and twelve dollars", "$212"),
           ("two hundred and twelve dollar", "$212"), ("more than four billion", "more than 4 billion"),
           ("eight and a half gigabytes", "8.5 gigabytes"),
           ("a hundred and ninety-nine ninety-nine to two hundred", "199.99 to 200"),
           ("under three gigabytes", "under 3 gigabytes"), ("four-bit", "4-bit"), ("five hundred gram", "500 gram"),
           ("five hundred and twenty", "520"), ("Kwen", "Qwen"), ("all fifteen", "all 15"),
           ("the fifth of December, twenty twenty-six", "5 December 2026"), ("llama dot C P P", "llama.cpp")]


def head(p, k, s):
    """The chapter dots and the scene's kicker."""
    return rail(p, N, k) + g(f"{p}-k", kicker(960, 140, s, MUTED, "middle"), 'opacity="0"')


# ---------------------------------------------------------------- 1 · the slip
def scene1(f):
    i, S = 0, f.S[0]
    b = [head("s1", 0, "A setup test, before the study"),
         g("s1-req", f'<rect x="560" y="196" width="800" height="92" rx="22" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + text(960, 254, "Book the cheapest flight.", 36, SANS, INK, "middle", 500), 'opacity="0"'),
         flight_card("s1-a", 330, 350, "AI983", "09:10", "$189"),
         flight_card("s1-b", 1150, 350, "EK501", "04:30", "$212"),
         g("s1-cheap", text(590, 566, "the cheapest", 30, SANS, INK, "middle", 600), 'opacity="0"'),
         g("s1-stamp", f'<rect x="1460" y="324" width="190" height="64" rx="8" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
           + text(1555, 368, "BOOKED", 32, SANS, INK, "middle", 700), 'transform="rotate(-6 1555 356)" opacity="0"'),
         g("s1-both", tag(1270, 620, "GGUF", 150, 52, 28) + tag(1490, 620, "MLX", 150, 52, 28)
           + text(1380, 686, "both engines, at full size", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s1-not", code_chip("s1-notc", 380, 780, 400, "Not a study result", 30, hidden=False, weight=600), 'opacity="0"'),
         g("s1-kind", code_chip("s1-kindc", 820, 780, 600, "The kind of decision we measure", 30, hidden=False, weight=600),
           'opacity="0"')]
    f.appear("#s1-k", S + 0.1, 0.5, 10)
    f.sound("rise", S + 0.05, 0.5)
    c = f.cue(i, "book the cheapest flight")
    f.appear("#s1-req", c - 0.2, 0.5, 14)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "one for a hundred and eighty-nine dollars")
    f.appear("#s1-a", c, 0.45, 16)
    f.appear("#s1-cheap", c + 0.9, 0.4, 6)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "and one for two hundred and twelve dollars")
    f.appear("#s1-b", c, 0.45, 16)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "It booked the")
    f.pop("#s1-stamp", c + 0.6, 0.4, 1.4)
    f.sound("strike", c + 0.7, 0.6)
    c = f.cue(i, "the same way in both engines")
    f.appear("#s1-both", c, 0.45, 10)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "So it isn't our result")
    f.appear("#s1-not", c, 0.45, 10)
    c = f.cue(i, "It's the kind of decision")
    f.appear("#s1-kind", c, 0.45, 10)
    f.sound("glow", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 2 · the question
def scene2(f):
    i, S = 1, f.S[1]
    q = "Do slips like this get more likely, or not?"
    b = [head("s2", 1, "The question"),
         g("s2-big", f'<rect x="760" y="220" width="400" height="260" rx="24" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
           + text(960, 372, "AI", 64, SERIF, INK, "middle"), 'opacity="0"'),
         g("s2-lap", laptop(960, 520, 420), 'opacity="0"'),
         agent("s2-ag", 960, 390, INK),
         words_text("s2-q", 960, 680, q, 64, SERIF, INK),
         g("s2-few", text(960, 790, "Everything you need, in a few minutes", 32, SANS, MUTED, "middle", 500), 'opacity="0"')]
    c = f.cue(i, "Now picture that AI")
    f.appear("#s2-k", c - 0.3, 0.45, 10)
    f.appear("#s2-big", c, 0.5, 14)
    c = f.cue(i, "squeezed onto your own laptop")
    f.fade_in("#s2-lap", c - 0.2, 0.4)
    f.fromTo("#s2-big", {"scaleX": 1, "scaleY": 1, "y": 0}, {"scaleX": 0.42, "scaleY": 0.5, "transformOrigin": "50% 50%", "opacity": 0, "y": 40,
                     "duration": 0.8, "ease": "power3.inOut"}, c)
    f.fromTo("#s2-ag", {"opacity": 0, "scale": 0.6, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.45, "ease": "back.out(2)"}, c + 0.6)
    f.sound("fold", c, 0.6)
    say_words(f, i, 1, "s2-q", q)
    c = f.cue(i, "In a few minutes")
    f.appear("#s2-few", c, 0.45, 8)
    return "".join(b)


# ---------------------------------------------------------------- 3 · weights
NUMS = ["0.0213", "-1.402", "0.887", "-0.031", "2.115", "-0.604", "0.0047", "1.338",
        "-0.952", "0.271", "-2.06", "0.509", "0.0912", "-1.117", "0.746", "-0.288",
        "1.893", "-0.0165", "0.433", "-0.719", "1.024", "-0.355", "0.0631", "-1.648"]


def scene3(f):
    i, S = 2, f.S[2]
    b = [head("s3", 2, "What an AI model is"),
         g("s3-ex", kicker(330, 214, "Example weights", MUTED), 'opacity="0"')]
    for k, s in enumerate(NUMS):
        x, y = 420 + (k % 8) * 154, 276 + (k // 8) * 64
        b.append(f'<g class="s3-n" opacity="0">{text(x, y, s, 30, MONO, INK, "middle", 500)}</g>')
    b.append(g("s3-dots", text(960, 470, "· · ·", 40, SERIF, MUTED, "middle"), 'opacity="0"'))
    b.append(g("s3-lab", text(960, 560, "Weights", 52, SERIF, INK, "middle"), 'opacity="0"'))
    b.append(g("s3-count", text(960, 650, "more than 4 billion of them", 40, SANS, INK, "middle", 600), 'opacity="0"'))
    b.append(f'<line id="s3-bar" x1="360" y1="770" x2="1560" y2="770" stroke="{REF}" stroke-width="44"/>')
    b.append(g("s3-gb", text(1560, 720, "about 8.5 GB at full detail", 32, SANS, INK, "end", 600), 'opacity="0"'))
    c = f.cue(i, "a huge list of numbers")
    f.appear("#s3-k", c - 0.6, 0.45, 10)
    f.fade_in("#s3-ex", c - 0.1, 0.35)
    f.fromTo(".s3-n", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0, "duration": 0.3, "stagger": 0.04, "ease": "power2.out"}, c)
    f.fade_in("#s3-dots", c + 1.0, 0.4)
    f.sound("drag", c, 0.4)
    c = f.cue(i, "called weights")
    f.appear("#s3-lab", c, 0.45, 10)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "more than four billion")
    f.appear("#s3-count", c, 0.45, 10)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "about eight and a half gigabytes")
    f.draw("#s3-bar", c - 0.3, 0.8)
    f.appear("#s3-gb", c, 0.45, 8)
    f.sound("rise", c - 0.3, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 4 · quantization
def scene4(f):
    i, S = 3, f.S[3]
    b = [head("s4", 3, "Squeezing it: quantization"),
         g("s4-ex", kicker(560, 222, "Example", MUTED), 'opacity="0"'),
         g("s4-a", text(820, 320, "199.99", 80, SERIF, INK, "end"), 'opacity="0"'),
         g("s4-ar", arrow(860, 296, 1000, 296, INK, 4, 18), 'opacity="0"'),
         g("s4-b", text(1040, 320, "200", 80, SERIF, INK, "start"), 'opacity="0"'),
         f'<line id="s4-full" x1="360" y1="450" x2="1560" y2="450" stroke="{REF}" stroke-width="44"/>',
         g("s4-fl", text(360, 412, "Full detail · 8.5 GB", 30, SANS, MUTED, "start", 500), 'opacity="0"'),
         f'<line id="s4-small" x1="360" y1="560" x2="750" y2="560" stroke="{INK}" stroke-width="44"/>',
         g("s4-sl", text(360, 522, "Rounded · under 3 GB", 30, SANS, INK, "start", 600), 'opacity="0"'),
         g("s4-name", text(1160, 575, "That's quantization", 48, SERIF, INK, "middle"), 'opacity="0"'),
         g("s4-lap", laptop(560, 790, 220), 'opacity="0"'),
         g("s4-cloud", cloud(820, 740), 'opacity="0"'),
         g("s4-slip", f'<rect x="1080" y="690" width="560" height="104" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + text(1360, 754, "Round too much: it can slip", 34, SANS, INK, "middle", 600), 'opacity="0"')]
    c = f.cue(i, "Round each number off")
    f.appear("#s4-k", c - 0.4, 0.45, 10)
    f.fade_in("#s4-ex", c, 0.35)
    c = f.cue(i, "like a hundred and ninety-nine")
    f.appear("#s4-a", c, 0.45, 10)
    f.fade_in("#s4-ar", c + 1.0, 0.3)
    f.pop("#s4-b", c + 1.4, 0.4, 0.7)
    f.sound("pop", c + 1.4, 0.5)
    c = f.cue(i, "and it shrinks")
    f.fade_in("#s4-fl", c - 0.6, 0.3)
    f.draw("#s4-full", c - 0.6, 0.5)
    f.draw("#s4-small", c + 0.1, 0.7)
    f.appear("#s4-sl", c + 0.4, 0.4, 6)
    f.sound("fold", c, 0.5)
    c = f.cue(i, "That's quantization")
    f.appear("#s4-name", c, 0.5, 10)
    f.sound("glow", c, 0.5)
    c = f.cue(i, "fits on a laptop")
    f.appear("#s4-lap", c, 0.45, 12)
    f.pop("#s4-cloud", f.cue(i, "with no cloud"), 0.4, 0.7)
    f.sound("tap", f.cue(i, "with no cloud"), 0.45)
    c = f.cue(i, "Round too much")
    f.appear("#s4-slip", c, 0.45, 12)
    f.fromTo("#s4-b", {"rotation": 0, "svgOrigin": "1100 300"}, {"rotation": -12, "svgOrigin": "1100 300", "duration": 0.3, "yoyo": True, "repeat": 1, "ease": "power1.inOut"},
         f.cue(i, "and it can slip"))
    f.sound("error", f.cue(i, "and it can slip"), 0.4)
    return "".join(b)


# ---------------------------------------------------------------- 5 · agents
def scene5(f):
    i, S = 4, f.S[4]
    chat = (f'<rect x="170" y="230" width="520" height="180" rx="26" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
            + text(210, 292, "Chat", 34, SERIF, INK)
            + f'<line x1="210" y1="340" x2="640" y2="340" stroke="{RULE}" stroke-width="12" stroke-linecap="round"/>'
            + f'<line x1="210" y1="374" x2="520" y2="374" stroke="{RULE}" stroke-width="12" stroke-linecap="round"/>')
    b = [head("s5", 4, "Chat talks. An agent acts."),
         g("s5-chat", chat, 'opacity="0"'),
         g("s5-forg", text(430, 462, "forgiving", 30, SANS, MUTED, "middle", 500), 'opacity="0"'),
         agent("s5-ag", 880, 320, INK),
         g("s5-agl", text(880, 430, "an agent", 30, SANS, INK, "middle", 600), 'opacity="0"')]
    for k, (kind, lab, phrase) in enumerate((("search", "searches", "it searches"), ("form", "fills in forms", "fills in forms"),
                                             ("calendar", "books", "and books"))):
        x = 1130 + k * 230
        b.append(g(f"s5-t{k}", tool_icon(kind, x, 310) + text(x, 430, lab, 30, SANS, INK, "middle", 600), 'opacity="0"'))
        b.append(g(f"s5-a{k}", arrow(960, 320, x - 80, 320, MUTED, 2) if k == 0 else "", 'opacity="0"'))
    b.append(g("s5-ex", kicker(560, 532, "Example: a strict form", MUTED), 'opacity="0"'))
    b.append(g("s5-form", f'<rect x="560" y="556" width="800" height="250" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + text(610, 630, "Tool", 30, SANS, MUTED, "start", 500) + text(780, 630, "book_flight", 32, MONO, INK, "start", 600)
               + text(610, 700, "Flight", 30, SANS, MUTED, "start", 500) + text(780, 700, "AI983", 32, MONO, INK, "start", 600)
               + text(610, 770, "Date", 30, SANS, MUTED, "start", 500), 'opacity="0"'))
    b.append(g("s5-d0", text(780, 770, "2027-02-01", 32, MONO, INK, "start", 600), 'opacity="0"'))
    b.append(g("s5-d1", text(780, 770, "2027-02-10", 32, MONO, INK, "start", 700)
               + f'<line x1="776" y1="790" x2="1000" y2="790" stroke="{INK}" stroke-width="3"/>', 'opacity="0"'))
    b.append(g("s5-wrong", text(1390, 770, "wrong day booked", 30, SANS, INK, "start", 700), 'opacity="0"'))
    c = f.cue(i, "Chat is forgiving")
    f.appear("#s5-k", c - 0.3, 0.45, 10)
    f.appear("#s5-chat", c, 0.45, 14)
    f.fade_in("#s5-forg", c + 0.6, 0.35)
    c = f.cue(i, "But an agent")
    f.fromTo("#s5-ag", {"opacity": 0, "scale": 0.7, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.45, "ease": "back.out(2)"}, c)
    f.fade_in("#s5-agl", c + 0.3, 0.3)
    f.fade_in("#s5-a0", c + 0.6, 0.3)
    f.sound("pop", c, 0.5)
    for k, phrase in enumerate(("it searches", "fills in forms", "and books")):
        t = f.cue(i, phrase)
        f.appear(f"#s5-t{k}", t, 0.4, 10)
        f.sound("tick", t, 0.5)
    c = f.cue(i, "Every action is like a strict form")
    f.fade_in("#s5-ex", c - 0.1, 0.35)
    f.appear("#s5-form", c, 0.5, 14)
    f.fade_in("#s5-d0", c + 0.4, 0.3)
    c = f.cue(i, "One wrong date")
    f.fade_out("#s5-d0", c + 0.1, 0.2)
    f.fade_in("#s5-d1", c + 0.25, 0.25)
    f.sound("error", c + 0.2, 0.45)
    c = f.cue(i, "the wrong day gets booked")
    f.appear("#s5-wrong", c, 0.4, 6)
    return "".join(b)


# ---------------------------------------------------------------- 6 · two ways to pack
def scene6(f):
    i, S = 5, f.S[5]
    note = (f'<path d="M942 300 v-70 l50 -14 v66" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<ellipse cx="930" cy="302" rx="16" ry="12" fill="{INK}"/><ellipse cx="980" cy="284" rx="16" ry="12" fill="{INK}"/>')
    b = [head("s6", 5, "On a Mac: two ways to pack it"),
         g("s6-model", f'<rect x="720" y="190" width="480" height="160" rx="18" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + text(970, 284, "One model", 40, SERIF, INK, "start"), 'opacity="0"'),
         g("s6-note", f'<g transform="translate(-60 0)">{note}</g>', 'opacity="0"'),
         g("s6-al", arrow(860, 360, 600, 470), 'opacity="0"'),
         g("s6-ar", arrow(1060, 360, 1320, 470), 'opacity="0"'),
         engine_card("s6-g", 330, 480, 520, 200, "GGUF"),
         engine_card("s6-m", 1070, 480, 520, 200, "MLX"),
         g("s6-gs", text(590, 730, "a popular file type", 30, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s6-ms", text(1330, 730, "Apple's own engine for its chips", 30, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s6-same", text(960, 820, "Same model inside, packed differently", 36, SERIF, INK, "middle"), 'opacity="0"')]
    c = f.cue(i, "two popular ways to pack")
    f.appear("#s6-k", c - 0.6, 0.45, 10)
    f.appear("#s6-model", c, 0.45, 14)
    f.sound("rise", c, 0.45)
    c = f.cue(i, "G-G-U-F, run by")
    f.fade_in("#s6-al", c - 0.2, 0.3)
    f.appear("#s6-g", c, 0.45, 14)
    f.fade_in("#s6-gs", c + 0.8, 0.35)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "and M-L-X")
    f.fade_in("#s6-ar", c - 0.2, 0.3)
    f.appear("#s6-m", c, 0.45, 14)
    f.fade_in("#s6-ms", c + 0.8, 0.35)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "Like one song")
    f.pop("#s6-note", c, 0.45, 0.6)
    f.sound("tap", c, 0.45)
    c = f.cue(i, "it's the same model inside")
    f.appear("#s6-same", c, 0.5, 10)
    f.sound("glow", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 7 · same label, different size
def bag(cx, cy, label):
    return (f'<path d="M{cx - 40} {cy - 72} L{cx - 26} {cy - 104} H{cx + 26} L{cx + 40} {cy - 72} Z" fill="{PANEL}" '
            f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<line x1="{cx - 34}" y1="{cy - 86}" x2="{cx + 34}" y2="{cy - 86}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="{cx - 88}" y="{cy - 72}" width="176" height="186" rx="30" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
            + text(cx, cy + 34, label, 34, SANS, INK, "middle", 700))


def scene7(f):
    i, S = 6, f.S[6]
    b = [head("s7", 6, "Same label, different size"),
         g("s7-f", f'<rect x="170" y="200" width="900" height="300" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + tag(280, 262, "GGUF", 150, 52, 28) + text(370, 272, "labelled 4-bit", 30, SANS, INK, "start", 600)
           + tag(280, 382, "MLX", 150, 52, 28) + text(370, 392, "labelled 4-bit", 30, SANS, INK, "start", 600), 'opacity="0"'),
         f'<line id="s7-gb" x1="210" y1="312" x2="{210 + 5.19 * 120}" y2="312" stroke="{INK}" stroke-width="18"/>',
         f'<line id="s7-mb" x1="210" y1="432" x2="{210 + 4.5 * 120}" y2="432" stroke="{INK}" stroke-width="18"/>',
         g("s7-gn", text(r2(230 + 5.19 * 120), 320, "5.19", 30, MONO, INK, "start", 700), 'opacity="0"'),
         g("s7-mn", text(r2(230 + 4.5 * 120), 440, "4.5", 30, MONO, INK, "start", 700), 'opacity="0"'),
         g("s7-unit", text(620, 480, "measured bits per weight", 28, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s7-ex", kicker(1180, 222, "Like rice", MUTED), 'opacity="0"'),
         g("s7-b0", bag(1320, 360, "500 g"), 'opacity="0"'),
         g("s7-b1", bag(1600, 360, "500 g"), 'opacity="0"'),
         g("s7-w0", text(1320, 514, "really 520 g", 30, SANS, INK, "middle", 700), 'opacity="0"'),
         g("s7-w1", text(1600, 514, "really 500 g", 30, SANS, MUTED, "middle", 500), 'opacity="0"'),
         g("s7-pair", f'<rect x="170" y="580" width="900" height="210" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + kicker(210, 630, "Matched by real size", MUTED)
           + tag(280, 700, "GGUF", 150, 52, 28) + text(370, 710, "5.19", 34, MONO, INK, "start", 700)
           + text(560, 712, "≈", 48, SERIF, INK, "middle")
           + tag(720, 700, "MLX", 150, 52, 28) + text(810, 710, "5.0", 34, MONO, INK, "start", 700)
           + text(210, 764, "MLX with smaller groups", 28, SANS, MUTED, "start", 500), 'opacity="0"'),
         g("s7-also", f'<rect x="1140" y="580" width="610" height="210" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + kicker(1180, 630, "Also tested, clearly marked", MUTED)
           + text(1180, 700, "4-bit against 4-bit", 34, SERIF, INK)
           + text(1180, 750, "as two default recipes", 30, SANS, MUTED, "start", 500), 'opacity="0"')]
    c = f.cue(i, "Two files both labelled")
    f.appear("#s7-k", c - 0.5, 0.45, 10)
    f.appear("#s7-f", c, 0.45, 14)
    f.sound("pop", c, 0.45)
    c = f.cue(i, "can weigh quite different amounts")
    f.draw("#s7-gb", c, 0.6)
    f.draw("#s7-mb", c + 0.1, 0.6)
    f.fade_in("#s7-gn, #s7-mn", c + 0.6, 0.3)
    f.fade_in("#s7-unit", c + 0.8, 0.3)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "like two five hundred gram bags")
    f.fade_in("#s7-ex", c - 0.1, 0.3)
    f.appear("#s7-b0", c, 0.45, 14)
    f.appear("#s7-b1", c + 0.15, 0.45, 14)
    c = f.cue(i, "where one really weighs")
    f.appear("#s7-w0", c + 0.4, 0.4, 6)
    f.appear("#s7-w1", c + 0.6, 0.4, 6)
    f.sound("tap", c + 0.4, 0.45)
    c = f.cue(i, "So we pair them")
    f.appear("#s7-pair", c, 0.5, 14)
    f.sound("success", c + 0.3, 0.5)
    c = f.cue(i, "The popular four-bit pairing")
    f.appear("#s7-also", c, 0.5, 14)
    f.sound("pop", c, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 8 · the question at matched size (held)
def scene8(f):
    i, S = 7, f.S[7]
    b = [head("s8", 7, "The question"),
         g("s8-pair", tag(700, 260, "GGUF", 170, 60, 32) + text(700, 330, "5.19 bits", 30, MONO, INK, "middle", 600)
           + text(960, 282, "≈", 64, SERIF, INK, "middle")
           + tag(1220, 260, "MLX", 170, 60, 32) + text(1220, 330, "5.0 bits", 30, MONO, INK, "middle", 600), 'opacity="0"'),
         g("s8-q", text(960, 450, "Does the way it's packed", 56, SERIF, INK, "middle")
           + text(960, 520, "change how well the agent works?", 56, SERIF, INK, "middle"), 'opacity="0"')]
    for k, (x, head_, line) in enumerate(((210, "If it does", "Picking a file today is a guess"),
                                          (990, "If not", "Pick on speed and convenience"))):
        b.append(g(f"s8-c{k}", f'<rect x="{x}" y="600" width="720" height="150" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                   + kicker(x + 40, 650, head_, MUTED) + text(x + 40, 712, line, 36, SERIF, INK), 'opacity="0"'))
    b.append(g("s8-either", text(960, 820, "Either answer gets reported", 32, SANS, INK, "middle", 600), 'opacity="0"'))
    t0 = S + 0.5
    f.appear("#s8-k", t0, 0.45, 10)
    f.appear("#s8-pair", t0 + 0.1, 0.5, 14)
    f.sound("rise", t0, 0.45)
    c = f.cue(i, "does the way you pack an AI")
    f.appear("#s8-q", c - 0.2, 0.6, 14)
    f.sound("glow", c, 0.5)
    c = f.cue(i, "If it does")
    f.appear("#s8-c0", c, 0.45, 14)
    f.sound("pop", c, 0.45)
    c = f.cue(i, "If not")
    f.appear("#s8-c1", c, 0.45, 14)
    f.sound("pop", c, 0.45)
    c = f.cue(i, "Either answer is useful")
    f.appear("#s8-either", c, 0.45, 8)
    f.sound("success", f.cue(i, "we'll report it either way"), 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 9 · what we test
SIZES = [("2B", 9, 70), ("4B", 19, 96), ("9B", 5, 130)]      # files tested, 33 in all
EXAMS = [("paper", "Theory paper", "can it call the right tool?", "A theory paper", ""),
         ("wheel", "Real drive", "a simulated customer", "A real drive", "on the 2B and 4B"),
         ("sign", "Long trip", "the plan keeps changing", "And a long trip", "")]


def scene9(f):
    i, S = 8, f.S[8]
    b = [head("s9", 8, "What we test"),
         g("s9-fam", kicker(250, 236, "Qwen · one family, three sizes", MUTED), 'opacity="0"')]
    for k, (name, n, s) in enumerate(SIZES):
        cx = 330 + k * 230
        b.append(g(f"s9-s{k}", f'<rect x="{cx - s / 2}" y="{400 - s}" width="{s}" height="{s}" rx="12" fill="{INK}"/>'
                   + text(cx, 446, name, 36, SERIF, INK, "middle"), 'opacity="0"'))
        b.append(g(f"s9-r{k}", text(cx, 494, f"{n} files", 30, SANS, MUTED, "middle", 600), 'opacity="0"'))
    b.append(g("s9-ref", code_chip("s9-refc", 210, 560, 600, "Plus the least-squeezed copy, to compare", 28, hidden=False, weight=600),
               'opacity="0"'))
    b.append(g("s9-ek", kicker(1000, 236, "Three exams, like a driving test", MUTED), 'opacity="0"'))
    for k, (kind, name, sub, _, scope) in enumerate(EXAMS):
        y = 320 + k * 170
        b.append(g(f"s9-e{k}", f'<rect x="1000" y="{y - 70}" width="760" height="140" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + icon(kind, 1080, y + 4, 0.42) + text(1160, y - 6, name, 38, SERIF, INK)
                   + text(1160, y + 40, sub + (" · " + scope if scope else ""), 28, SANS, MUTED, "start", 500), 'opacity="0"'))
    c = f.cue(i, "We test one family")
    f.appear("#s9-k", c - 0.3, 0.45, 10)
    f.fade_in("#s9-fam", c, 0.35)
    c = f.cue(i, "in three sizes")
    for k in range(3):
        f.appear(f"#s9-s{k}", c + k * 0.15, 0.45, 12)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "thirty-three files in all")
    for k in range(3):
        f.fade_in(f"#s9-r{k}", c + k * 0.12, 0.3)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "We use three exams")
    f.fade_in("#s9-ek", c, 0.35)
    for k, (_, _, _, phrase, _) in enumerate(EXAMS):
        t = f.cue(i, phrase)
        f.appear(f"#s9-e{k}", t, 0.45, 12)
        f.sound("tick", t, 0.5)
    c = f.cue(i, "The least-squeezed copy")
    f.appear("#s9-ref", c, 0.45, 10)
    f.sound("pop", c, 0.45)
    return "".join(b)


# ---------------------------------------------------------------- 10 · a fair race
def scene10(f):
    i, S = 9, f.S[9]
    pic, ids = fair_picture("s10", 400)
    b = [head("s10", 9, "A fair race"), pic,
         g("s10-chk", kicker(960, 680, "Setup check at full size · not a study result", MUTED, "middle"), 'opacity="0"'),
         squares("s10-q", 585, 750, 15, 15),
         g("s10-n", text(960, 830, "Same tool on all 15 test prompts", 32, SANS, INK, "middle", 700), 'opacity="0"')]
    steps = [("both engines get the same input", ["req", "a0", "proxy", "a1", "eng"]),
             ("and pick words by the same rules", []),
             ("One referee reads both replies", ["a2", "check", "a3", "verdict"])]
    c0 = f.cue(i, "To keep it fair")
    f.appear("#s10-k", c0 - 0.2, 0.45, 10)
    for phrase, keys in steps:
        t = f.cue(i, phrase)
        for k, key in enumerate(keys):
            f.fade_in(f"#s10-{key}", t + k * 0.12, 0.35)
        f.sound("tick", t, 0.45)
    c = f.cue(i, "and pick words by the same rules")
    f.fromTo("#s10-eng", {"y": 0}, {"y": -6, "duration": 0.2, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, c)
    c = f.cue(i, "we checked this setup")
    f.fade_in("#s10-chk", c - 0.2, 0.35)
    c = f.cue(i, "both engines picked the same tool")
    f.fromTo(".s10-q", {"opacity": 0, "scale": 0.6, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.3, "stagger": 0.04, "ease": "power2.out"}, c)
    f.appear("#s10-n", c + 0.8, 0.4, 6)
    f.sound("success", c + 0.8, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 11 · luck
def scene11(f):
    i, S = 10, f.S[10]
    b = [head("s11", 10, "Luck, or a real difference?"),
         g("s11-ask", f'<rect x="300" y="200" width="420" height="90" rx="22" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + text(510, 257, "Ask twice", 34, SANS, INK, "middle", 600), 'opacity="0"'),
         g("s11-c0", coin(900, 245, "H"), 'opacity="0"'),
         g("s11-c1", coin(990, 245, "T"), 'opacity="0"'),
         g("s11-two", text(1080, 257, "two answers", 34, SANS, INK, "start", 600), 'opacity="0"'),
         g("s11-ax", band_axis("s11", 520), 'opacity="0"'),
         g("s11-rerun", text(960, 680, "Measured by running the full-size copies a second time", 30, SANS, MUTED, "middle", 500),
           'opacity="0"')]
    for k, x in enumerate((520, 1400)):
        b.append(g(f"s11-o{k}", f'<circle cx="{x}" cy="520" r="16" fill="{INK}"/><circle cx="{x}" cy="520" r="30" fill="none" stroke="{INK}" stroke-width="3"/>'
                   + text(x, 616, "Counts", 32, SANS, INK, "middle", 700), 'opacity="0"'))
    b.append(g("s11-in", "".join(f'<circle cx="{x}" cy="520" r="15" fill="{FAINT}"/>' for x in (860, 1050)), 'opacity="0"'))
    b.append(g("s11-no", f'<rect x="560" y="740" width="800" height="96" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + text(960, 800, "Smaller: “no difference beyond luck”", 34, SANS, INK, "middle", 600), 'opacity="0"'))
    c = f.cue(i, "Agents have a little luck")
    f.appear("#s11-k", c - 0.3, 0.45, 10)
    c = f.cue(i, "Ask twice")
    f.appear("#s11-ask", c, 0.45, 10)
    f.pop("#s11-c0", c + 0.5, 0.35, 0.6)
    f.pop("#s11-c1", c + 0.7, 0.35, 0.6)
    f.appear("#s11-two", c + 0.9, 0.4, 6)
    f.sound("tap", c + 0.5, 0.45)
    c = f.cue(i, "So we measure luck itself")
    f.fade_in("#s11-ax", c, 0.5)
    f.fade_in("#s11-rerun", f.cue(i, "by running the full-size copies"), 0.4)
    f.sound("glow", c, 0.5)
    c = f.cue(i, "A difference only counts")
    f.pop("#s11-o0, #s11-o1", c + 0.3, 0.45, 0.6)
    f.sound("pop", c + 0.3, 0.5)
    c = f.cue(i, "Anything smaller")
    f.fade_in("#s11-in", c - 0.1, 0.35)
    f.appear("#s11-no", c + 0.3, 0.45, 10)
    return "".join(b)


# ---------------------------------------------------------------- 12 · calling our shot
def scene12(f):
    i, S = 11, f.S[11]
    cards = [("Before", "Rules frozen", "5 December 2026", "we froze our rules"),
             ("Any change", "A dated note", "before or after the data?", "Any later change"),
             ("During", "Every run sealed", "as it happens", "Runs are sealed"),
             ("After", "One command", "checks it all again", "one command checks them all")]
    b = [head("s12", 11, "Calling our shot")]
    for k, (kick, title, sub, _) in enumerate(cards):
        x = 150 + k * 410
        cx = x + 185
        if k == 0:
            pic = envelope(cx - 110, 270, 220, 140) + seal(cx, 350, 24)
        elif k == 1:
            pic = (f'<rect x="{cx - 80}" y="260" width="160" height="160" rx="10" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                   + text(cx, 312, "7 Dec", 30, MONO, INK, "middle", 700)
                   + "".join(f'<line x1="{cx - 52}" y1="{350 + j * 26}" x2="{cx + 52}" y2="{350 + j * 26}" stroke="{RULE}" stroke-width="8" stroke-linecap="round"/>'
                             for j in range(3)))
        elif k == 2:
            pic = f'<g transform="translate({cx} 340) scale(0.85) translate({-cx} -340)">{receipts(cx, 340)}</g>'
        else:
            pic = terminal(cx, 340, 330, 130)
        b.append(g(f"s12-c{k}", f'<rect x="{x}" y="200" width="370" height="420" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                   + kicker(cx, 240, kick, MUTED, "middle") + pic
                   + text(cx, 500, title, 36, SERIF, INK, "middle")
                   + (g("s12-date0", text(cx, 552, sub, 28, SANS, MUTED, "middle", 500)) if k == 0 else text(cx, 552, sub, 28, SANS, MUTED, "middle", 500)),
                   'opacity="0"'))
    post = (f'<path d="M760 820 V700 H1160 V820" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="938" y="736" width="44" height="36" rx="6" fill="{INK}"/>'
            f'<path d="M946 736 v-12 a14 14 0 0 1 28 0 v12" fill="none" stroke="{INK}" stroke-width="5"/>')
    b.append(g("s12-post", post + text(1200, 790, "the goalposts stay put", 30, SANS, INK, "start", 600), 'opacity="0"'))
    c = f.cue(i, "And we called our shot")
    f.appear("#s12-k", c, 0.45, 10)
    for k, (_, _, _, phrase) in enumerate(cards):
        t = f.cue(i, "Before the main tests began") if k == 0 else f.cue(i, phrase)
        f.appear(f"#s12-c{k}", t - 0.1, 0.5, 16)
        f.sound("pop" if k else "strike", t, 0.5)
    c = f.cue(i, "on the fifth of December")
    f.fromTo("#s12-date0", {"scale": 1, "transformOrigin": "50% 50%"},
             {"scale": 1.12, "duration": 0.25, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, c + 0.3)
    c = f.cue(i, "can move the goalposts")
    f.appear("#s12-post", c, 0.5, 10)
    f.sound("close", c + 0.2, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 13 · close, and the end card
WORD = "The tests are done, and you won't have to take our word for it."


def scene13(f):
    i, S = 12, f.S[12]
    b = [head("s13", 12, "What we asked"),
         flight_card("s13-fl", 700, 200, "EK501", "04:30", "$212"),
         g("s13-q", text(960, 470, "Slips like that, once it's packed:", 36, SERIF, INK, "middle"), 'opacity="0"')]
    for k, s in enumerate(("More common", "Less common", "No different")):
        b.append(code_chip(f"s13-o{k}", 380 + k * 420, 560, 320, s, 32, weight=600))
    b.append(g("s13-wg", words_text("s13-w", 960, 720, WORD, 44, SERIF, INK)))
    b.append(end_logo("s13", "Start here · the everyday cut"))
    b.append(credit("s13-credit", 960, 790))
    c = f.cue(i, "Remember the")
    f.appear("#s13-k", c - 0.2, 0.45, 10)
    f.appear("#s13-fl", c, 0.5, 16)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "The question was whether")
    f.appear("#s13-q", c, 0.45, 10)
    for k, phrase in enumerate(("more common", "less common", "or no different")):
        t = f.cue(i, phrase)
        f.pop(f"#s13-o{k}", t, 0.4, 0.85)
        f.sound("tick", t, 0.5)
    say_words(f, i, 2, "s13-w", WORD)
    f.sound("glow", f.cue(i, "The tests are done"), 0.5)
    t = f.cue(i, "The results film is next") - 0.1
    f.fade_out("#s13-k, #s13-fl, #s13-q, #s13-o0, #s13-o1, #s13-o2, #s13-wg, #s13-rail", t, 0.4)
    f.appear("#s13-logo", t + 0.5, 0.8, 24)
    f.sound("logo", t + 0.5, 1.0)
    f.appear("#s13-series", t + 0.9, 0.6, 12)
    f.draw("#s13-rule", t + 1.1, 0.6)
    f.fade_out("#wm", t + 1.1, 0.6)
    f.appear("#s13-credit", t + 1.3, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13]
