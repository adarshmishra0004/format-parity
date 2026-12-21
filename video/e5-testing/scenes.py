"""E5, "How do you test an agent?": seven scenes, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I kit/make.py e5-testing video   (or any other step; see kit/make.py)
The key picture (plan doc, E5): three exam cards, BFCL, τ²-bench and StateCarry (scene 6, held). The driving test
(scene 2) gives each exam an icon that comes back on its own scene and on its card. Every fact on screen is in
claims-register.csv (C050 onward); the questions, the mug order and the Lisbon booking are labelled examples.
No study result appears or is hinted at.
"""
import re

from filmkit import g, text, ttext, words_text
from series import (CODE, INK, MUTED, PANEL, REF, RULE, SANS, SERIF, MONO, credit, kicker, tag_g)

TITLE = "Format Parity · Terms made simple · E5 · How do you test an agent?"

LEAD = [0.7, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6]             # scene start -> narration start
TAIL = [1.2, 1.4, 1.5, 1.6, 1.8, 2.6, 4.6]             # narration end -> next scene (scene 6 holds; scene 7 is the end card)
SEAM = ["cut", "slide", "slide", "slide", "slide", "slide", "slide"]
HOLD = {5}                                              # the three exam cards
NO_CAPTION = {(0, 0)}                                   # the question is on screen as the title
DISPLAY = [("B-F-C-L", "BFCL"), ("tau two bench", "τ²-bench"), ("State Carry", "StateCarry")]

CX = [500, 960, 1420]                                   # the three exams, left to right, in every scene that shows all three
EXAMS = [  # icon, driving-test part, skill, name, size (PREREGISTRATION Decision 10 and §3.6)
    ("paper", "Theory paper", "Tool calls", "BFCL", "216 questions"),
    ("wheel", "Real drive", "A whole conversation", "τ²-bench", "60 tasks"),
    ("sign", "Changing directions", "Memory", "StateCarry", "150 tasks"),
]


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


def paper(cx, cy, pid=""):
    """The theory paper: an exam sheet with three tick boxes (E4's closing picture)."""
    x, y = cx - 100, cy - 125
    rows = "".join(f'<rect x="{x + 28}" y="{y + 70 + k * 52}" width="24" height="24" rx="4" fill="none" stroke="{INK}" stroke-width="3"/>'
                   f'<line x1="{x + 68}" y1="{y + 82 + k * 52}" x2="{x + 172}" y2="{y + 82 + k * 52}" stroke="{MUTED}" stroke-width="6" stroke-linecap="round"/>'
                   for k in range(3))
    return (f'<rect x="{x}" y="{y}" width="200" height="250" rx="12" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
            f'<line x1="{x + 28}" y1="{y + 38}" x2="{x + 120}" y2="{y + 38}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' + rows)


def wheel(cx, cy, pid=""):
    """The real drive: a steering wheel."""
    r = 105
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="12"/>'
            f'<circle cx="{cx}" cy="{cy}" r="28" fill="{INK}"/>'
            f'<line x1="{cx - r}" y1="{cy - 6}" x2="{cx + r}" y2="{cy - 6}" stroke="{INK}" stroke-width="12"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy + r}" stroke="{INK}" stroke-width="12"/>')


def sign(cx, cy, pid="", right=False):
    """Changing directions: a road sign whose arrow (#pid-arrow) can turn round. Scene 2 turns it from left to right;
    the small icons after it show it pointing right."""
    d = -1 if right else 1
    pts = [(-72, -70), (-30, -100), (-30, -83), (72, -83), (72, -57), (-30, -57), (-30, -40)]
    arrow = f'<polygon points="{" ".join(f"{cx + d * x},{cy + y}" for x, y in pts)}" fill="{INK}"/>'
    return (f'<line x1="{cx}" y1="{cy - 30}" x2="{cx}" y2="{cy + 125}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="{cx - 112}" y="{cy - 118}" width="224" height="96" rx="12" fill="{PANEL}" stroke="{INK}" stroke-width="5"/>'
            + (g(f"{pid}-arrow", arrow) if pid else arrow))


ICON = {"paper": paper, "wheel": wheel, "sign": sign}


def small_icon(kind, x, y, s=0.42):
    body = sign(0, 0, right=True) if kind == "sign" else ICON[kind](0, 0)
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'


def header(p, k, title, sub):
    """An exam scene's head: its driving-test icon, its name and what it is; on the right, its number and size."""
    kind, part, _, _, size = EXAMS[k]
    return [g(f"{p}-icon", small_icon(kind, 196, 196), 'opacity="0"'),
            g(f"{p}-title", text(290, 212, title, 64, SERIF, INK), 'opacity="0"'),
            g(f"{p}-sub", text(292, 260, sub, 28, SANS, MUTED, "start", 500), 'opacity="0"'),
            g(f"{p}-num", kicker(1760, 176, f"Exam {k + 1} · {part}", MUTED, "end"), 'opacity="0"'),
            g(f"{p}-size", text(1760, 232, size, 40, SANS, INK, "end", 600), 'opacity="0"')]


def show_header(f, p, t):
    f.pop(f"#{p}-icon", t, 0.45, 0.8)
    f.appear(f"#{p}-title", t + 0.1, 0.5, 14)
    f.appear(f"#{p}-sub", t + 0.3, 0.45, 10)
    f.appear(f"#{p}-num", t + 0.2, 0.45, 10)
    f.appear(f"#{p}-size", t + 0.4, 0.45, 10)
    f.sound("rise", t, 0.5)


def bubble(pid, x, y, w, s, size=30, stroke=RULE, sw=2, h=88):
    return g(pid, f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{PANEL}" stroke="{stroke}" stroke-width="{sw}"/>'
             + text(x + 30, y + h / 2 + size * 0.36, s, size, SANS, INK), 'opacity="0"')


def chip(pid, x, cy, w, s, size=30, fam=MONO, h=72, hidden=True):
    op = 'opacity="0"' if hidden else ""
    return g(pid, f'<rect id="{pid}-box" x="{x}" y="{cy - h / 2}" width="{w}" height="{h}" rx="12" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
             + text(x + w / 2, cy + size * 0.36, s, size, fam, INK, "middle"), op)


def check(cx, cy, r=22):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}"/>'
            f'<path d="M{cx - r * 0.45} {cy + r * 0.02} L{cx - r * 0.1} {cy + r * 0.38} L{cx + r * 0.5} {cy - r * 0.35}" fill="none" '
            f'stroke="#ffffff" stroke-width="{r * 0.2}" stroke-linecap="round" stroke-linejoin="round"/>')


def arrow_right(x1, x2, y):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2 - 10}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x2 - 16} {y - 10} L{x2} {y} L{x2 - 16} {y + 10}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')


# ---------------------------------------------------------------- 1 · the question, and what a benchmark is
CHIPS = [("Fixed tasks", 258, "fixed tasks"), ("Known right answers", 398, "known right answers"),
         ("The same for every model", 486, "the same for every model")]


def scene1(f):
    i, S = 0, f.S[0]
    title = "How do you test an agent?"
    b = [g("s1-kicker", kicker(960, 300, "Terms made simple · Episode 5", MUTED, "middle"), 'opacity="0"'),
         words_text("s1-q", 960, 440, title, 88, SERIF, INK),
         f'<line id="s1-rule" x1="810" y1="506" x2="1110" y2="506" stroke="{RULE}" stroke-width="2"/>',
         g("s1-bk", kicker(960, 610, "Exams for agents: benchmarks", INK, "middle"), 'opacity="0"')]
    x = 960 - (sum(w for _, w, _ in CHIPS) + 36 * 2) / 2
    for k, (s, w, _) in enumerate(CHIPS):
        b.append(chip(f"s1-c{k}", x, 700, w, s, 32, SANS))
        x += w + 36
    f.appear("#s1-kicker", S + 0.1, 0.5, 12)
    f.sound("rise", S + 0.05, 0.6)
    reveal(f, i, 0, "s1-q", title)
    f.draw("#s1-rule", f.cue(i, "With exams") - 0.2, 0.5)
    c = f.cue(i, "called benchmarks")
    f.appear("#s1-bk", c, 0.45, 10)
    f.sound("glow", c, 0.5)
    for k, (_, _, phrase) in enumerate(CHIPS):
        t = f.cue(i, phrase)
        f.pop(f"#s1-c{k}", t, 0.4, 0.8)
        f.sound("pop", t, 0.55)
    return "".join(b)


# ---------------------------------------------------------------- 2 · three exams, like a driving test
def scene2(f):
    i, S = 1, f.S[1]
    b = [g("s2-k", kicker(960, 160, "Three exams, like a driving test", MUTED, "middle"), 'opacity="0"')]
    for k, (kind, part, *_rest) in enumerate(EXAMS):
        cx = CX[k]
        b.append(g(f"s2-card{k}",
                   f'<rect x="{cx - 200}" y="220" width="400" height="510" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + kicker(cx, 284, f"Part {k + 1}", MUTED, "middle")
                   + ICON[kind](cx, 460, "s2-sign" if kind == "sign" else "")
                   + text(cx, 672, part, 40, SERIF, INK, "middle"), 'opacity="0"'))
    c = f.cue(i, "a bit like a driving test")
    f.appear("#s2-k", c - 0.2, 0.45, 10)
    f.sound("rise", c - 0.2, 0.5)
    for k, phrase in enumerate(("a theory paper", "a real drive", "and directions that change")):
        t = f.cue(i, phrase)
        f.appear(f"#s2-card{k}", t - 0.1, 0.5, 26)
        f.sound("pop", t, 0.6)
    t = f.cue(i, "change on the way")
    f.fromTo("#s2-sign-arrow", {"scaleX": 1, "transformOrigin": "50% 50%"},
             {"scaleX": -1, "transformOrigin": "50% 50%", "duration": 0.55, "ease": "power2.inOut"}, t)
    f.sound("morph", t, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 3 · exam one, BFCL
TOOLS = [("get_weather", 246), ("book_table", 228), ("send_email", 228)]


def scene3(f):
    i, S = 2, f.S[2]
    b = header("s3", 0, "BFCL", "Berkeley Function Calling Leaderboard")
    b.append(g("s3-ex", kicker(160, 346, "Examples", MUTED), 'opacity="0"'))
    b.append(bubble("s3-q1", 160, 384, 730, "What's the weather in Pune tomorrow?"))
    b.append(g("s3-ar1", arrow_right(912, 986, 428), 'opacity="0"'))
    x = 1010
    for k, (name, w) in enumerate(TOOLS):
        b.append(chip(f"s3-t{k}", x, 428, w, name, 30))
        x += w + 24
    b.append(g("s3-ok1", check(1010 + 246 - 6, 428 - 40, 18), 'opacity="0"'))
    b.append(ttext("s3-call", 1010, 540, 'get_weather(city="Pune", day="tomorrow")', 30, MONO, INK))
    b.append(bubble("s3-q2", 160, 664, 640, "Write me a short poem about rain."))
    b.append(g("s3-ar2", arrow_right(912, 986, 708), 'opacity="0"'))
    b.append(g("s3-none", f'<rect x="1010" y="672" width="330" height="72" rx="12" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + check(1050, 708, 18) + text(1086, 719, "No tool call", 30, SANS, INK, "start", 600), 'opacity="0"'))

    show_header(f, "s3", S + 0.45)
    c = f.cue(i, "It checks tool calls")
    f.appear("#s3-ex", c - 0.2, 0.4, 8)
    f.appear("#s3-q1", c - 0.1, 0.5, 18)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "question by question")
    f.fade_in("#s3-ar1", c - 0.1, 0.3)
    for k in range(3):
        f.pop(f"#s3-t{k}", c + k * 0.1, 0.4, 0.85)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "the right tool")
    f.to("#s3-t1, #s3-t2", {"opacity": 0.35, "duration": 0.35, "ease": "power1.out"}, c)
    f.to("#s3-t0-box", {"attr": {"stroke": INK, "stroke-width": 4}, "duration": 0.3, "ease": "power1.out"}, c)
    f.pop("#s3-ok1", c + 0.1, 0.35, 0.6)
    f.sound("success", c + 0.1, 0.5)
    c = f.cue(i, "with the right details")
    f.type("#s3-call", c - 0.1, 'get_weather(city="Pune", day="tomorrow")', 22)
    c = f.cue(i, "And when no tool fits")
    f.appear("#s3-q2", c - 0.1, 0.5, 18)
    f.fade_in("#s3-ar2", c + 0.4, 0.3)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "the right answer is none")
    f.pop("#s3-none", c, 0.45, 0.85)
    f.sound("success", c + 0.1, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 4 · exam two, τ²-bench
def scene4(f):
    i, S = 3, f.S[3]
    b = header("s4", 1, "τ²-bench", "A customer-service exam: a shop, an airline, a phone company")
    b.append(g("s4-who", kicker(160, 346, "Customer · played by another AI", MUTED), 'opacity="0"'))
    b.append(bubble("s4-c1", 160, 372, 700, "Please swap my blue mug for a green one."))
    b.append(bubble("s4-a1", 440, 486, 560, "Sure. Let me find your order.", stroke=INK, sw=3))
    b.append(chip("s4-call", 440, 632, 560, 'exchange_item(order="#W1042")', 28))
    b.append(bubble("s4-c2", 160, 706, 440, "Great, thank you!"))
    b.append(g("s4-ex", kicker(1100, 346, "Example · the shop's records", MUTED), 'opacity="0"'))
    b.append(g("s4-rec", f'<rect x="1100" y="372" width="660" height="422" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + text(1140, 434, "Order #W1042", 36, SERIF, INK)
               + text(1140, 516, "Item", 28, SANS, MUTED, "start", 500)
               + text(1140, 596, "Status", 28, SANS, MUTED, "start", 500)
               + f'<line x1="1140" y1="640" x2="1720" y2="640" stroke="{RULE}" stroke-width="2"/>', 'opacity="0"'))
    b.append(g("s4-v1a", text(1320, 518, "Blue mug", 32, SANS, INK), 'opacity="0"'))
    b.append(g("s4-v1b", text(1320, 518, "Green mug", 32, SANS, INK, "start", 600), 'opacity="0"'))
    b.append(g("s4-v2a", text(1320, 598, "Delivered", 32, SANS, INK), 'opacity="0"'))
    b.append(g("s4-v2b", text(1320, 598, "Exchange requested", 32, SANS, INK, "start", 600), 'opacity="0"'))
    b.append(g("s4-ok", check(1162, 714, 22) + text(1202, 726, "Records come out right", 32, SANS, INK, "start", 600), 'opacity="0"'))

    show_header(f, "s4", S + 0.45)
    c = f.cue(i, "Another AI plays a customer")
    f.appear("#s4-who", c - 0.1, 0.4, 8)
    f.sound("tick", c, 0.5)
    c = f.cue(i, "who wants something done")
    f.appear("#s4-c1", c, 0.5, 18)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "like swapping an item")
    f.appear("#s4-ex", c - 0.2, 0.4, 8)
    f.appear("#s4-rec", c - 0.1, 0.5, 18)
    f.fade_in("#s4-v1a, #s4-v2a", c + 0.2, 0.35)
    f.sound("rise", c - 0.1, 0.4)
    c = f.cue(i, "The agent uses")
    f.appear("#s4-a1", c - 0.1, 0.5, 18)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "the shop's tools")
    f.pop("#s4-call", c, 0.45, 0.85)
    f.sound("click", c, 0.6)
    for a, bb, dt in (("#s4-v1a", "#s4-v1b", 0.5), ("#s4-v2a", "#s4-v2b", 0.75)):
        f.fade_out(a, c + dt, 0.2)
        f.appear(bb, c + dt + 0.15, 0.35, 8)
    f.sound("tick", c + 0.65, 0.6)
    c = f.cue(i, "and at the end")
    f.appear("#s4-c2", c - 0.1, 0.45, 14)
    c = f.cue(i, "must come out right")
    f.pop("#s4-ok", c, 0.45, 0.85)
    f.sound("success", c + 0.1, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 5 · exam three, StateCarry
FIELDS = [("Seat", "14A", "22F", "a new seat"), ("Date", "2027-03-02", "2027-03-09", "a new date"),
          ("Code", "K7Q2PX", "M4T9WB", "a new booking code")]
CALL = ['check_in(', '  booking_code="M4T9WB",', '  seat="22F",', '  departure_date="2027-03-09"', ')']


def scene5(f):
    i, S = 4, f.S[4]
    b = header("s5", 2, "StateCarry", "Our own memory exam")
    b.append(g("s5-ex", kicker(150, 346, "Example", MUTED), 'opacity="0"'))
    b.append(g("s5-card", f'<rect x="150" y="372" width="690" height="420" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + text(190, 436, "Booking · Lisbon", 36, SERIF, INK)
               + "".join(text(190, 528 + k * 90, lab, 28, SANS, MUTED, "start", 500) for k, (lab, *_r) in enumerate(FIELDS)),
               'opacity="0"'))
    for k, (_, old, new, _) in enumerate(FIELDS):
        y = 530 + k * 90
        w = len(old) * 19.2
        b.append(g(f"s5-o{k}", text(330, y, old, 32, MONO, INK)
                   + f'<line id="s5-x{k}" x1="324" y1="{y - 11}" x2="{336 + w}" y2="{y - 11}" stroke="{INK}" stroke-width="3" '
                   f'stroke-dasharray="0 400"/>',
                   'opacity="0"'))
        b.append(g(f"s5-n{k}", text(578, y, new, 32, MONO, INK, "start", 700), 'opacity="0"'))
    # many turns of other work, scrolling past
    bars = "".join(f'<rect x="{948 if k % 2 else 978}" y="{392 + k * 46}" width="{150 if k % 3 else 120}" height="28" rx="14" '
                   f'fill="{RULE}"/>' for k in range(22))
    b.append(g("s5-strip", f'<defs><clipPath id="s5-clip"><rect x="930" y="372" width="200" height="420" rx="12"/></clipPath></defs>'
               f'<rect x="930" y="372" width="200" height="420" rx="12" fill="none" stroke="{RULE}" stroke-width="2"/>'
               f'<g clip-path="url(#s5-clip)"><g id="s5-roll">{bars}</g></g>'
               + text(1030, 836, "Many turns later", 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    b.append(g("s5-code", f'<rect x="1210" y="372" width="560" height="420" rx="12" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
               + kicker(1240, 424, "The final call", MUTED), 'opacity="0"'))
    for k, line in enumerate(CALL):
        b.append(g(f"s5-l{k}", f'<text x="1240" y="{494 + k * 62}" font-family="{MONO}" font-size="28" fill="{INK}" '
                   f'style="white-space:pre">{line}</text>', 'opacity="0"'))

    show_header(f, "s5", S + 0.45)
    c = f.cue(i, "In a long chat")
    f.appear("#s5-ex", c - 0.1, 0.4, 8)
    f.appear("#s5-card", c, 0.5, 18)
    f.fade_in("#s5-o0, #s5-o1, #s5-o2", c + 0.3, 0.35)
    f.sound("rise", c, 0.4)
    for k, (*_r, phrase) in enumerate(FIELDS):
        t = f.cue(i, phrase) + 0.1
        f.fromTo(f"#s5-x{k}", {"attr": {"stroke-dasharray": "0 400"}}, {"attr": {"stroke-dasharray": "400 0"}, "duration": 0.3, "ease": "power1.out"}, t)
        f.to(f"#s5-o{k}", {"opacity": 0.45, "duration": 0.3, "ease": "power1.out"}, t + 0.1)
        f.appear(f"#s5-n{k}", t + 0.2, 0.4, 8)
        f.sound("tick", t + 0.2, 0.6)
    c = f.cue(i, "Much later")
    f.fade_in("#s5-strip", c - 0.2, 0.35)
    f.fromTo("#s5-roll", {"y": 0}, {"y": -560, "duration": 2.2, "ease": "power1.inOut"}, c - 0.1)
    f.sound("drag", c, 0.4)
    c = f.cue(i, "check the traveller in")
    f.appear("#s5-code", c - 0.15, 0.45, 14)
    for k in range(len(CALL)):
        f.appear(f"#s5-l{k}", c + 0.15 + k * 0.18, 0.35, 8)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "with the latest details")
    f.to("#s5-n0, #s5-n1, #s5-n2", {"scale": 1.08, "transformOrigin": "0% 50%", "duration": 0.22, "yoyo": True, "repeat": 1,
                                    "ease": "power1.inOut"}, c)
    f.sound("success", c + 0.1, 0.5)
    c = f.cue(i, "not the old ones")
    f.to("#s5-o0, #s5-o1, #s5-o2", {"opacity": 0.25, "duration": 0.4, "ease": "power1.out"}, c)
    f.sound("tap", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 6 · three exams, the same questions (held)
def scene6(f):
    i, S = 5, f.S[5]
    b = []
    for k, (kind, _, skill, name, size) in enumerate(EXAMS):
        cx = CX[k]
        b.append(g(f"s6-card{k}",
                   f'<rect x="{cx - 205}" y="150" width="410" height="460" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                   + kicker(cx, 206, f"Exam {k + 1}", MUTED, "middle")
                   + small_icon(kind, cx, 318, 0.55)
                   + text(cx, 462, skill, 36, SERIF, INK, "middle")
                   + text(cx, 518, name, 32, SANS, INK, "middle", 600)
                   + text(cx, 566, size, 28, SANS, MUTED, "middle", 500), 'opacity="0"'))
    b.append(f'<line id="s6-rule" x1="290" y1="668" x2="1630" y2="668" stroke="{RULE}" stroke-width="2"/>')
    b.append(g("s6-same", text(765, 752, "Same questions:", 32, SANS, INK, "end", 600), 'opacity="0"'))
    b.append(tag_g("s6-tagGGUF", 895, 741, "GGUF"))
    b.append(tag_g("s6-tagMLX", 1090, 741, "MLX"))
    b.append(g("s6-ref", f'<rect x="1205" y="711" width="200" height="60" rx="30" fill="{REF}"/>'
               + text(1305, 752, "Reference", 28, SANS, "#ffffff", "middle", 600), 'opacity="0"'))

    t0 = S + 0.45                                         # after scene 5 has slid out
    for k in range(3):
        f.appear(f"#s6-card{k}", t0 + k * 0.12, 0.5, 24)
    f.sound("rise", t0, 0.5)
    for k, phrase in enumerate(("tool calls", "a whole conversation", "and memory")):
        t = f.cue(i, phrase)
        f.to(f"#s6-card{k}", {"y": -12, "duration": 0.25, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, t)
        f.sound("tick", t, 0.55)
    c = f.cue(i, "Every file in a comparison")
    f.draw("#s6-rule", c - 0.2, 0.6)
    f.pop("#s6-tagGGUF", c + 0.1, 0.4, 0.8)
    f.pop("#s6-tagMLX", c + 0.1, 0.4, 0.8)
    f.sound("pop", c + 0.1, 0.6)
    c = f.cue(i, "exactly the same questions")
    f.appear("#s6-same", c, 0.45, 10)
    f.sound("glow", c, 0.5)
    c = f.cue(i, "the reference too")
    f.pop("#s6-ref", c, 0.4, 0.8)
    f.sound("pop", c, 0.6)
    return "".join(b)


# ---------------------------------------------------------------- 7 · next time, and the end card
def scene7(f):
    i, S = 6, f.S[6]
    lanes = (f'<line x1="760" y1="250" x2="760" y2="520" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
             + "".join(f'<line x1="760" y1="{y}" x2="1320" y2="{y}" stroke="{RULE}" stroke-width="3" stroke-dasharray="14 12"/>'
                       for y in (250, 385, 520)))
    b = [g("s7-race", lanes + tag_g("s7-g", 640, 318, "GGUF", hidden=False) + tag_g("s7-m", 640, 452, "MLX", hidden=False),
           'opacity="0"'),
         g("s7-next", kicker(960, 640, "Next episode", MUTED, "middle")
           + text(960, 718, "A fair race", 64, SERIF, INK, "middle"), 'opacity="0"'),
         g("s7-logo", text(960, 404, "Format Parity", 124, SERIF, INK, "middle"), 'opacity="0"'),
         g("s7-series", text(960, 470, "Terms made simple · Episode 5", 40, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"'),
         f'<line id="s7-rule" x1="790" y1="530" x2="1130" y2="530" stroke="{RULE}" stroke-width="2"/>',
         credit("s7-credit", 960, 790)]
    c = f.cue(i, "Next time")
    f.appear("#s7-race", c - 0.1, 0.55, 30)
    f.sound("rise", c - 0.1, 0.5)
    c = f.cue(i, "a fair race")
    f.appear("#s7-next", c - 0.1, 0.55, 16)
    f.sound("pop", c, 0.6)
    c = f.cue(i, "the same start")
    f.fromTo("#s7-g, #s7-m", {"x": 0}, {"x": 60, "duration": 0.5, "ease": "power2.out"}, c)
    f.sound("whoosh", c, 0.35)
    t = f.vo_end(i) + 0.45
    f.fade_out("#s7-race", t - 0.35, 0.35)
    f.fade_out("#s7-next", t - 0.35, 0.35)
    f.appear("#s7-logo", t, 0.8, 24)
    f.sound("logo", t, 1.0)
    f.appear("#s7-series", t + 0.4, 0.6, 12)
    f.draw("#s7-rule", t + 0.6, 0.6)
    f.fade_out("#wm", t + 0.6, 0.6)                       # the corner watermark hands over to the full credit
    f.appear("#s7-credit", t + 0.8, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7]
