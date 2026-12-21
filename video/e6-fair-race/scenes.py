"""E6, "A fair race": eight scenes, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I kit/make.py e6-fair-race video   (or any other step; see kit/make.py)
The key picture (plan doc, E6): the proxy, identical word pieces in and one shared checker out (scene 6, held).
Every fact on screen is in claims-register.csv (C068 onward). The Dubai request and the search_flights call are
labelled examples; the word pieces and their numbers are the study's own Qwen3.5-4B tokenizer output for that request.
The pre-study check (scene 7) is a setup check at full size, labelled as not a study result.
"""
import math

from filmkit import g, r2, text, words_text, say_words
from series import (CODE, INK, MUTED, PANEL, RULE, SANS, SERIF, MONO, credit, kicker, tag, tag_g)

TITLE = "Format Parity · Terms made simple · E6 · A fair race"

LEAD = [0.7, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6]        # scene start -> narration start
TAIL = [1.4, 1.5, 1.6, 1.5, 1.5, 2.6, 1.9, 4.6]        # narration end -> next scene (scene 6 holds; scene 8 is the end card)
SEAM = ["cut", "slide", "slide", "slide", "slide", "slide", "slide", "slide"]
HOLD = {5}                                              # the whole fair race
NO_CAPTION = {(0, 0), (5, 1)}                           # on screen as headlines
DISPLAY = [("llama dot C P P", "llama.cpp"), ("fifteen", "15"), ("fourteen", "14"), ("eleven", "11")]

# The example request and its word pieces: Qwen3.5-4B's tokenizer (pinned revision), add_special_tokens=False
REQUEST = "Book the cheapest flight to Dubai."
PIECES = [("Book", 6911), ("the", 279), ("cheapest", 40659), ("flight", 10650), ("to", 310), ("Dubai", 32910), (".", 13)]
NUMBERS = " ".join(str(n) for _, n in PIECES)
ENGINE = {"GGUF": "llama.cpp", "MLX": "MLX"}


# ---------------------------------------------------------------- helpers
def tw(s, size, fam=SANS):
    """Rough text width, for laying out chips."""
    return len(s) * size * (0.6 if fam == MONO else 0.52)


def arrow(x1, y1, x2, y2, stroke=INK, sw=3, head=14):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.5), y2 - head * math.sin(a - 0.5))
    p2 = (x2 - head * math.cos(a + 0.5), y2 - head * math.sin(a + 0.5))
    return (f'<line x1="{x1}" y1="{y1}" x2="{r2(x2 - 4 * math.cos(a))}" y2="{r2(y2 - 4 * math.sin(a))}" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linecap="round"/>'
            f'<path d="M{r2(p1[0])} {r2(p1[1])} L{x2} {y2} L{r2(p2[0])} {r2(p2[1])}" fill="none" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')


def box(pid, x, y, w, h, title, sub="", tsize=44, stroke=INK, sw=3, hidden=True):
    """A labelled box: a serif title and, under it, a small muted line."""
    cy = y + h / 2
    body = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{PANEL}" stroke="{stroke}" stroke-width="{sw}"/>'
            + text(x + w / 2, cy + (tsize * 0.36 if not sub else -6), title, tsize, SERIF, INK, "middle"))
    if sub:
        body += text(x + w / 2, cy + 40, sub, 28, SANS, MUTED, "middle", 500)
    return g(pid, body, 'opacity="0"' if hidden else "")


def engine_card(pid, x, y, w, h, fmt, left=False, hidden=True):
    """An engine: its format tag and, under it, the engine's name. Both engines are drawn at the same size."""
    cx = x + (110 if left else w / 2)
    body = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
            + tag(cx, y + h / 2 - 20, fmt, 150, 52, 28)
            + text(cx, y + h / 2 + 42, ENGINE[fmt], 28, SANS, MUTED, "middle", 500))
    return g(pid, body, 'opacity="0"' if hidden else "")


def chip(pid, x, cy, w, s, size=30, fam=SANS, h=64, hidden=True, weight=400):
    return g(pid, f'<rect x="{x}" y="{cy - h / 2}" width="{w}" height="{h}" rx="12" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
             + text(x + w / 2, cy + size * 0.36, s, size, fam, INK, "middle", weight), 'opacity="0"' if hidden else "")


def runner(pid, cx, cy, n):
    """A runner: a round token with its number, and a shoe that appears on "the same shoes"."""
    shoe = (f'<path d="M{cx - 28} {cy + 39} L{cx - 28} {cy + 27} Q{cx - 28} {cy + 21} {cx - 22} {cy + 21} L{cx - 4} {cy + 21} '
            f'L{cx + 6} {cy + 29} Q{cx + 28} {cy + 31} {cx + 28} {cy + 39} Z" fill="{INK}"/>')
    return g(pid, f'<circle cx="{cx}" cy="{cy - 12}" r="26" fill="{INK}"/>'
             + text(cx, cy - 2, str(n), 28, SANS, "#ffffff", "middle", 700)
             + g(f"{pid}-shoe", shoe, 'opacity="0"'), 'opacity="0"')


# ---------------------------------------------------------------- 1 · how do you make a race fair?
def scene1(f):
    i, S = 0, f.S[0]
    q = "How do you make a race fair?"
    lanes = "".join(f'<line x1="330" y1="{y}" x2="1590" y2="{y}" stroke="{RULE}" stroke-width="3"/>' for y in (440, 560, 680))
    b = [g("s1-kicker", kicker(960, 150, "Terms made simple · Episode 6", MUTED, "middle"), 'opacity="0"'),
         words_text("s1-q", 960, 262, q, 84, SERIF, INK),
         f'<line id="s1-rule" x1="800" y1="310" x2="1120" y2="310" stroke="{RULE}" stroke-width="2"/>',
         g("s1-track", lanes
           + f'<line x1="400" y1="440" x2="400" y2="680" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
           + f'<line x1="1520" y1="440" x2="1520" y2="680" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>', 'opacity="0"'),
         runner("s1-r1", 460, 500, 1), runner("s1-r2", 460, 620, 2),
         g("s1-watch", f'<rect x="1511" y="328" width="18" height="12" rx="3" fill="{INK}"/>'
           f'<circle cx="1520" cy="380" r="38" fill="{PANEL}" stroke="{INK}" stroke-width="5"/>'
           f'<line id="s1-hand" x1="1520" y1="380" x2="1520" y2="354" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
           f'<circle cx="1520" cy="380" r="4" fill="{INK}"/>', 'opacity="0"'),
         g("s1-gap", f'<line x1="1210" y1="730" x2="1280" y2="730" stroke="{INK}" stroke-width="3"/>'
           f'<line x1="1210" y1="716" x2="1210" y2="744" stroke="{INK}" stroke-width="3"/>'
           f'<line x1="1280" y1="716" x2="1280" y2="744" stroke="{INK}" stroke-width="3"/>'
           + text(1245, 778, "gap", 28, SANS, INK, "middle", 600), 'opacity="0"')]
    chips = [("One track", 220, "on one track"), ("Same shoes", 240, "in the same shoes"), ("One stopwatch", 280, "timed by one stopwatch")]
    x = 960 - (sum(w for _, w, _ in chips) + 2 * 40) / 2
    for k, (s, w, _) in enumerate(chips):
        b.append(chip(f"s1-c{k}", x, 820, w, s, 30, SANS, weight=600))
        x += w + 40
    f.appear("#s1-kicker", S + 0.1, 0.5, 12)
    f.sound("rise", S + 0.05, 0.6)
    say_words(f, i, 0, "s1-q", q)
    f.draw("#s1-rule", f.cue(i, "Put both runners") - 0.3, 0.5)
    c = f.cue(i, "Put both runners")
    f.appear("#s1-r1", c, 0.45, 12)
    f.appear("#s1-r2", c + 0.12, 0.45, 12)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "on one track")
    f.fade_in("#s1-track", c - 0.1, 0.45)
    f.pop("#s1-c0", c, 0.4, 0.85)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "in the same shoes")
    f.pop("#s1-r1-shoe, #s1-r2-shoe", c + 0.1, 0.4, 0.6)
    f.pop("#s1-c1", c, 0.4, 0.85)
    f.sound("pop", c + 0.1, 0.55)
    c = f.cue(i, "timed by one stopwatch")
    f.pop("#s1-watch", c, 0.45, 0.7)
    f.pop("#s1-c2", c, 0.4, 0.85)
    f.fromTo("#s1-hand", {"rotation": 0, "svgOrigin": "1520 380"},
             {"rotation": 360, "svgOrigin": "1520 380", "duration": 1.6, "ease": "none"}, c + 0.4)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "Then any gap")
    f.fromTo("#s1-r1", {"x": 0}, {"x": 820, "duration": 1.5, "ease": "power2.inOut"}, c - 0.2)
    f.fromTo("#s1-r2", {"x": 0}, {"x": 750, "duration": 1.5, "ease": "power2.inOut"}, c - 0.2)
    f.sound("whoosh", c - 0.1, 0.4)
    c = f.cue(i, "comes from the runners")
    f.appear("#s1-gap", c, 0.45, 8)
    c = f.cue(i, "not the shoes")
    f.to("#s1-c1", {"y": -10, "duration": 0.22, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, c)
    f.sound("tap", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 2 · two engines, left alone
LANES = (("GGUF", 300), ("MLX", 610))


def scene2(f):
    i, S = 1, f.S[1]
    b = [g("s2-k", kicker(960, 150, "Two engines", MUTED, "middle"), 'opacity="0"'),
         box("s2-req", 130, 405, 300, 100, "A request", tsize=40)]
    for fmt, y in LANES:
        p = f"s2-{fmt}"
        b.append(g(f"{p}-ar0", arrow(440, 455, 548, y, MUTED, 3), 'opacity="0"'))
        b.append(box(f"{p}-rules", 560, y - 55, 300, 110, "", tsize=1, stroke=RULE, sw=2))
        b.append(g(f"{p}-rules-t", text(710, y + 10, "Own chat rules", 30, SANS, INK, "middle", 600), 'opacity="0"'))
        b.append(g(f"{p}-ar1", arrow(870, y, 928, y, MUTED, 3), 'opacity="0"'))
        b.append(engine_card(f"{p}-eng", 940, y - 70, 300, 140, fmt))
        b.append(g(f"{p}-ar2", arrow(1250, y, 1308, y, MUTED, 3), 'opacity="0"'))
        b.append(box(f"{p}-read", 1320, y - 55, 330, 110, "", tsize=1, stroke=RULE, sw=2))
        b.append(g(f"{p}-read-t", text(1485, y + 10, "Own reply reader", 30, SANS, INK, "middle", 600), 'opacity="0"'))
    b.append(g("s2-ne0", text(710, 478, "≠", 64, SERIF, INK, "middle"), 'opacity="0"'))
    b.append(g("s2-ne1", text(1485, 478, "≠", 64, SERIF, INK, "middle"), 'opacity="0"'))

    f.appear("#s2-k", S + 0.35, 0.45, 10)
    f.appear("#s2-req", S + 0.45, 0.5, 14)
    for fmt, phrase in (("GGUF", "llama dot C P P"), ("MLX", "and M-L-X, for")):
        t = f.cue(i, phrase)
        f.pop(f"#s2-{fmt}-eng", t, 0.45, 0.8)
        f.sound("pop", t, 0.55)
    c = f.cue(i, "its own copy of the chat rules")
    for fmt, _ in LANES:
        f.fade_in(f"#s2-{fmt}-ar0", c - 0.1, 0.3)
        f.appear(f"#s2-{fmt}-rules, #s2-{fmt}-rules-t", c, 0.45, 10)
        f.fade_in(f"#s2-{fmt}-ar1", c + 0.2, 0.3)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "its own way of reading the reply")
    for fmt, _ in LANES:
        f.fade_in(f"#s2-{fmt}-ar2", c - 0.1, 0.3)
        f.appear(f"#s2-{fmt}-read, #s2-{fmt}-read-t", c, 0.45, 10)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "Small differences")
    f.pop("#s2-ne0", c, 0.4, 0.6)
    f.pop("#s2-ne1", c + 0.15, 0.4, 0.6)
    f.sound("tap", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 3 · one gate: the proxy
def scene3(f):
    i, S = 2, f.S[2]
    b = [g("s3-k", kicker(960, 140, "One gate in the middle: the proxy", MUTED, "middle"), 'opacity="0"'),
         g("s3-ex", kicker(150, 222, "Example", MUTED), 'opacity="0"'),
         g("s3-req", f'<rect x="150" y="248" width="640" height="88" rx="22" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + text(180, 303, REQUEST, 32, SANS, INK), 'opacity="0"'),
         g("s3-ar0", arrow(806, 292, 884, 292), 'opacity="0"'),
         box("s3-proxy", 900, 224, 400, 136, "Proxy", "one set of chat rules"),
         g("s3-pk", kicker(960, 412, "Word pieces, each with a number", MUTED, "middle"), 'opacity="0"')]
    widths = [max(tw(w, 32), tw(str(n), 28, MONO)) + 44 for w, n in PIECES]
    x = 960 - (sum(widths) + 16 * (len(widths) - 1)) / 2
    for k, ((w, n), cw) in enumerate(zip(PIECES, widths)):
        b.append(g(f"s3-p{k}", f'<rect x="{r2(x)}" y="436" width="{r2(cw)}" height="104" rx="12" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
                   + text(r2(x + cw / 2), 478, w, 32, SANS, INK, "middle", 600), 'opacity="0"'))
        b.append(g(f"s3-n{k}", text(r2(x + cw / 2), 522, str(n), 28, MONO, MUTED, "middle"), 'opacity="0"'))
        x += cw + 16
    b.append(g("s3-ar1", arrow(530, 556, 530, 626), 'opacity="0"'))
    b.append(g("s3-ar2", arrow(1390, 556, 1390, 626), 'opacity="0"'))
    for fmt, x0 in (("GGUF", 130), ("MLX", 990)):
        b.append(engine_card(f"s3-{fmt}", x0, 640, 800, 150, fmt, left=True))
        b.append(g(f"s3-{fmt}-nums", text(x0 + 218, 726, NUMBERS, 28, MONO, INK, "start", 600), 'opacity="0"'))
    b.append(g("s3-eq", text(960, 736, "=", 60, SERIF, INK, "middle"), 'opacity="0"'))

    f.appear("#s3-k", S + 0.35, 0.45, 10)
    c = f.cue(i, "every request")
    f.appear("#s3-ex", c - 0.2, 0.4, 8)
    f.appear("#s3-req", c - 0.1, 0.5, 16)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "called the proxy")
    f.fade_in("#s3-ar0", c - 0.4, 0.3)
    f.pop("#s3-proxy", c - 0.1, 0.45, 0.8)
    f.sound("glow", c, 0.55)
    c = f.cue(i, "and cuts it into word pieces")
    f.appear("#s3-pk", c - 0.15, 0.4, 8)
    for k in range(len(PIECES)):
        f.pop(f"#s3-p{k}", c + k * 0.09, 0.4, 0.8)
    f.sound("tick", c, 0.55)
    c = f.cue(i, "each with a number")
    for k in range(len(PIECES)):
        f.appear(f"#s3-n{k}", c + k * 0.06, 0.35, 6)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "Then it hands")
    f.fade_in("#s3-ar1, #s3-ar2", c - 0.1, 0.35)
    f.appear("#s3-GGUF", c, 0.5, 16)
    f.appear("#s3-MLX", c, 0.5, 16)
    f.sound("rise", c, 0.45)
    c = f.cue(i, "the exact same numbers")
    f.appear("#s3-GGUF-nums", c, 0.45, 10)
    f.appear("#s3-MLX-nums", c, 0.45, 10)
    f.pop("#s3-eq", c + 0.35, 0.4, 0.6)
    f.sound("success", c + 0.2, 0.55)
    return "".join(b)


# ---------------------------------------------------------------- 4 · one referee
def scene4(f):
    i, S = 3, f.S[3]
    b = [g("s4-k", kicker(960, 140, "One referee at the finish", MUTED, "middle"), 'opacity="0"'),
         g("s4-ex", kicker(1210, 222, "Example", MUTED), 'opacity="0"')]
    for fmt, y in (("GGUF", 250), ("MLX", 500)):
        p = f"s4-{fmt}"
        b.append(g(f"{p}-reply", f'<rect x="140" y="{y}" width="500" height="160" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + tag(240, y + 48, fmt, 150, 52, 28) + text(340, y + 58, "Reply", 32, SERIF, INK)
                   + f'<line x1="176" y1="{y + 104}" x2="560" y2="{y + 104}" stroke="{RULE}" stroke-width="12" stroke-linecap="round"/>'
                   + f'<line x1="176" y1="{y + 132}" x2="470" y2="{y + 132}" stroke="{RULE}" stroke-width="12" stroke-linecap="round"/>',
                   'opacity="0"'))
        b.append(g(f"{p}-in", arrow(650, y + 80, 758, 455), 'opacity="0"'))
        b.append(g(f"{p}-out", arrow(1100, 455, 1198, y + 80), 'opacity="0"'))
        b.append(g(f"{p}-res", f'<rect x="1210" y="{y}" width="580" height="160" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                   + tag(1696, y + 58, fmt, 130, 46, 28)
                   + text(1240, y + 66, "Tool", 28, SANS, MUTED, "start", 500), 'opacity="0"'))
        b.append(g(f"{p}-tool", text(1360, y + 66, "search_flights", 30, MONO, INK, "start", 600), 'opacity="0"'))
        b.append(g(f"{p}-det", text(1240, y + 124, "Details", 28, SANS, MUTED, "start", 500)
                   + text(1360, y + 124, 'to="DXB"', 30, MONO, INK, "start", 600), 'opacity="0"'))
    b.append(box("s4-check", 770, 370, 320, 170, "One checker", "the same for both", 40))

    c = f.cue(i, "On the way back")
    f.appear("#s4-k", c - 0.3, 0.45, 10)
    f.appear("#s4-GGUF-reply", c, 0.5, 16)
    f.appear("#s4-MLX-reply", c, 0.5, 16)
    f.sound("rise", c, 0.45)
    c = f.cue(i, "one referee")
    f.fade_in("#s4-GGUF-in, #s4-MLX-in", c - 0.1, 0.35)
    f.pop("#s4-check", c, 0.45, 0.8)
    f.sound("glow", c, 0.55)
    c = f.cue(i, "decides which tool was called")
    f.appear("#s4-ex", c - 0.2, 0.4, 8)
    f.fade_in("#s4-GGUF-out, #s4-MLX-out", c - 0.1, 0.35)
    f.appear("#s4-GGUF-res, #s4-MLX-res", c, 0.45, 12)
    f.fade_in("#s4-GGUF-tool, #s4-MLX-tool", c + 0.3, 0.35)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "and with which details")
    f.appear("#s4-GGUF-det, #s4-MLX-det", c, 0.45, 8)
    f.sound("tick", c, 0.55)
    return "".join(b)


# ---------------------------------------------------------------- 5 · the same picking rules
SETTINGS = [("temperature 0.7", 310), ("top-k 20", 200), ("top-p 0.8", 210)]


def no_icon(cx, cy, r=24):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
            f'<line x1="{r2(cx - r * 0.7)}" y1="{r2(cy + r * 0.7)}" x2="{r2(cx + r * 0.7)}" y2="{r2(cy - r * 0.7)}" stroke="{INK}" stroke-width="4"/>')


def scene5(f):
    i, S = 4, f.S[4]
    b = [g("s5-k", kicker(960, 140, "Picking each next word", MUTED, "middle"), 'opacity="0"'),
         g("s5-h", text(960, 232, "The same settings, in the same order", 52, SERIF, INK, "middle"), 'opacity="0"')]
    for fmt, y in (("GGUF", 360), ("MLX", 500)):
        p = f"s5-{fmt}"
        b.append(tag_g(f"{p}-tag", 485, y, fmt))
        x = 635
        for k, (s, w) in enumerate(SETTINGS):
            b.append(chip(f"{p}-c{k}", x, y, w, s, 30, MONO, h=70))
            if k < 2:
                b.append(g(f"{p}-a{k}", arrow(x + w + 14, y, x + w + 70, y), 'opacity="0"'))
            x += w + 84
    for k, (s, x0) in enumerate((("Never pushed toward a tool", 300), ("Never held to a fixed format", 1000))):
        b.append(g(f"s5-n{k}", f'<rect x="{x0}" y="650" width="620" height="104" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + no_icon(x0 + 56, 702) + text(x0 + 104, 713, s, 32, SANS, INK, "start", 600), 'opacity="0"'))

    c = f.cue(i, "pick each next word")
    f.appear("#s5-k", c - 0.3, 0.45, 10)
    f.pop("#s5-GGUF-tag, #s5-MLX-tag", c, 0.4, 0.8)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "with the same settings")
    f.appear("#s5-h", c - 0.1, 0.5, 12)
    for k in range(3):
        f.pop(f"#s5-GGUF-c{k}, #s5-MLX-c{k}", c + 0.2 + k * 0.12, 0.4, 0.85)
    f.sound("tick", c + 0.2, 0.55)
    c = f.cue(i, "applied in the same order")
    for k in range(2):
        f.fade_in(f"#s5-GGUF-a{k}, #s5-MLX-a{k}", c + k * 0.25, 0.3)
    f.sound("tick", c + 0.25, 0.45)
    c = f.cue(i, "pushed toward a tool")
    f.appear("#s5-n0", c - 0.1, 0.45, 12)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "held to a fixed format")
    f.appear("#s5-n1", c - 0.1, 0.45, 12)
    f.sound("pop", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 6 · a fair race (held)
def scene6(f):
    i, S = 5, f.S[5]
    h = "That's a fair race."
    parts = [g("s6-req", f'<rect x="120" y="390" width="250" height="80" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
               + text(245, 441, "Request", 32, SANS, INK, "middle", 600), 'opacity="0"'),
             g("s6-a0", arrow(380, 430, 458, 430), 'opacity="0"'),
             box("s6-proxy", 470, 350, 260, 160, "Proxy", "same pieces in"),
             g("s6-a1", arrow(740, 405, 828, 320) + arrow(740, 455, 828, 540), 'opacity="0"'),
             engine_card("s6-GGUF", 840, 255, 280, 130, "GGUF"),
             engine_card("s6-MLX", 840, 475, 280, 130, "MLX"),
             g("s6-a2", arrow(1130, 320, 1218, 405) + arrow(1130, 540, 1218, 455), 'opacity="0"'),
             box("s6-check", 1230, 350, 260, 160, "Checker", "one referee"),
             g("s6-a3", arrow(1500, 430, 1568, 430), 'opacity="0"'),
             g("s6-verdict", f'<rect x="1580" y="390" width="220" height="80" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + text(1690, 441, "Verdict", 32, SANS, INK, "middle", 600), 'opacity="0"')]
    labels = [("s6-l0", 600, 520, "Same word pieces in", "Same word pieces in"),
              ("s6-l1", 980, 615, "Same picking rules", "the same picking rules"),
              ("s6-l2", 1360, 520, "One referee", "one referee at the finish")]
    b = [g("s6-k", kicker(960, 150, "A fair race", MUTED, "middle"), 'opacity="0"')] + parts
    for pid, x, y0, s, _ in labels:
        b.append(g(pid, f'<line x1="{x}" y1="{y0 + 14}" x2="{x}" y2="666" stroke="{RULE}" stroke-width="2" stroke-dasharray="6 6"/>'
                   + text(x, 712, s, 32, SANS, INK, "middle", 600), 'opacity="0"'))
    b.append(words_text("s6-h", 960, 830, h, 60, SERIF, INK))

    t0 = S + 0.45
    f.appear("#s6-k", t0, 0.45, 10)
    for k, sel in enumerate(("#s6-req", "#s6-a0", "#s6-proxy", "#s6-a1", "#s6-GGUF, #s6-MLX", "#s6-a2", "#s6-check", "#s6-a3", "#s6-verdict")):
        f.fade_in(sel, t0 + 0.05 + k * 0.09, 0.4)
    f.sound("rise", t0, 0.5)
    for pid, _, _, _, phrase in labels:
        t = f.cue(i, phrase)
        f.appear(f"#{pid}", t - 0.05, 0.45, 10)
        f.sound("tick", t, 0.5)
    say_words(f, i, 1, "s6-h", h)
    f.sound("glow", f.cue(i, "That's a fair race"), 0.55)
    return "".join(b)


# ---------------------------------------------------------------- 7 · the check before the study
ROWS = [("Same tool", 15, "the same tool on all fifteen"),
        ("Same tool and details", 14, "the same details on fourteen"),
        ("Word-for-word the same", 11, "word-for-word the same answer")]


def scene7(f):
    i, S = 6, f.S[6]
    b = [g("s7-k", kicker(960, 140, "Before the study: a setup check, not a result", MUTED, "middle"), 'opacity="0"'),
         g("s7-sub0", text(1000, 200, "Both engines at full size ·", 30, SANS, INK, "end", 500), 'opacity="0"'),
         g("s7-sub1", text(1016, 200, "15 test prompts", 30, SANS, INK, "start", 700), 'opacity="0"')]
    for r, (lab, n, _) in enumerate(ROWS):
        cy = 300 + r * 100
        sq = "".join(f'<rect class="s7-q{r}" x="{640 + k * 50}" y="{cy - 20}" width="40" height="40" rx="6" '
                     + (f'fill="{INK}"' if k < n else f'fill="{PANEL}" stroke="{INK}" stroke-width="3"') + ' opacity="0"/>'
                     for k in range(15))
        b.append(g(f"s7-r{r}", text(604, cy + 11, lab, 32, SANS, INK, "end", 500), 'opacity="0"'))
        b.append(sq)
        b.append(g(f"s7-n{r}", text(1424, cy + 13, f"{n} of 15", 36, SANS, INK, "start", 700), 'opacity="0"'))
    b.append(g("s7-mark", f'<rect x="1178" y="470" width="214" height="60" rx="10" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>',
               'opacity="0"'))
    b.append(g("s7-tie", f'<rect x="440" y="610" width="1040" height="220" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
               + kicker(480, 662, "At every split", MUTED)
               + text(480, 732, "MLX's top two", 30, SANS, INK, "start", 500)
               + text(480, 776, "next words", 30, SANS, INK, "start", 500), 'opacity="0"'))
    for k, (lab, y) in enumerate((("Word A", 712), ("Word B", 778))):
        b.append(g(f"s7-w{k}", text(740, y + 10, lab, 28, SANS, MUTED, "start", 500), 'opacity="0"'))
        b.append(f'<line id="s7-b{k}" x1="860" y1="{y}" x2="1220" y2="{y}" stroke="{INK}" stroke-width="26"/>')
    b.append(g("s7-eq", text(1270, 760, "= a tie", 34, SANS, INK, "start", 700), 'opacity="0"'))

    c = f.cue(i, "we tested this setup")
    f.appear("#s7-k", c - 0.4, 0.45, 10)
    f.appear("#s7-sub0", f.cue(i, "with both engines at full size"), 0.45, 10)
    f.sound("rise", c, 0.45)
    t = f.cue(i, "on fifteen test prompts")
    f.pop("#s7-sub1", t, 0.4, 0.8)
    f.sound("pop", t, 0.5)
    for r, (_, _, phrase) in enumerate(ROWS):
        t = f.cue(i, phrase)
        f.appear(f"#s7-r{r}", t - 0.1, 0.4, 8)
        f.fromTo(f".s7-q{r}", {"opacity": 0, "scale": 0.6, "transformOrigin": "50% 50%"},
                 {"opacity": 1, "scale": 1, "duration": 0.3, "stagger": 0.035, "ease": "power2.out"}, t)
        f.appear(f"#s7-n{r}", t + 0.55, 0.4, 8)
        f.sound("tick", t, 0.55)
    c = f.cue(i, "Every split came")
    f.fade_in("#s7-mark", c - 0.1, 0.35)
    f.appear("#s7-tie", c + 0.1, 0.5, 14)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "its top two next words")
    f.fade_in("#s7-w0, #s7-w1", c - 0.1, 0.35)
    f.draw("#s7-b0", c, 0.6)
    f.draw("#s7-b1", c + 0.1, 0.6)
    c = f.cue(i, "exactly equal")
    f.pop("#s7-eq", c, 0.4, 0.7)
    f.sound("glow", c, 0.55)
    return "".join(b)


# ---------------------------------------------------------------- 8 · next time, and the end card
def coin(cx, cy, s, filled):
    fill, color = (INK, "#ffffff") if filled else (PANEL, INK)
    return (f'<circle cx="{cx}" cy="{cy}" r="62" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
            + text(cx, cy + 17, s, 48, SERIF, color, "middle", 600))


def scene8(f):
    i, S = 7, f.S[7]
    b = [g("s8-coins", g("s8-c0", coin(860, 380, "H", True)) + g("s8-c1", coin(1060, 380, "T", False)), 'opacity="0"'),
         g("s8-next", kicker(960, 560, "Next episode", MUTED, "middle")
           + text(960, 640, "Luck, or a real difference?", 64, SERIF, INK, "middle"), 'opacity="0"'),
         g("s8-logo", text(960, 404, "Format Parity", 124, SERIF, INK, "middle"), 'opacity="0"'),
         g("s8-series", text(960, 470, "Terms made simple · Episode 6", 40, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"'),
         f'<line id="s8-rule" x1="790" y1="530" x2="1130" y2="530" stroke="{RULE}" stroke-width="2"/>',
         credit("s8-credit", 960, 790)]
    c = f.cue(i, "Next time")
    f.appear("#s8-coins", c - 0.1, 0.55, 30)
    f.sound("rise", c - 0.1, 0.5)
    c = f.cue(i, "luck, or a real difference")
    f.appear("#s8-next", c - 0.1, 0.55, 16)
    f.sound("pop", c, 0.6)
    c = f.cue(i, "How big must a gap be")
    f.fromTo("#s8-c0, #s8-c1", {"scaleX": 1, "transformOrigin": "50% 50%"},
             {"scaleX": -1, "transformOrigin": "50% 50%", "duration": 0.5, "yoyo": True, "repeat": 1, "ease": "power2.inOut"}, c)
    f.sound("tap", c, 0.45)
    t = f.vo_end(i) + 0.45
    f.fade_out("#s8-coins", t - 0.35, 0.35)
    f.fade_out("#s8-next", t - 0.35, 0.35)
    f.appear("#s8-logo", t, 0.8, 24)
    f.sound("logo", t, 1.0)
    f.appear("#s8-series", t + 0.4, 0.6, 12)
    f.draw("#s8-rule", t + 0.6, 0.6)
    f.fade_out("#wm", t + 0.6, 0.6)                       # the corner watermark hands over to the full credit
    f.appear("#s8-credit", t + 0.8, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
