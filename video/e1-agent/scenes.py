"""E1, "What is an AI agent?": eight scenes, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I ../kit/make.py . video   (or any other step; see kit/make.py)
The key picture (plan doc, E1): a chat bubble grows hands that pick up tool cards. The dentist booking is an
illustration and is labelled "Example" on screen; no study result appears or is hinted at.
"""
from filmkit import esc, g, say_words, text, ttext, words_text  # noqa: F401
from series import (BAND, CODE, FAINT, GGUF, INK, LINE, MLX, MONO, MUTED, PANEL, RULE, SANS, SERIF, agent, credit,
                    kicker, sc_geom, sc_svg, tag_g, tool_icon)

TITLE = "Format Parity · Terms made simple · E1 · What is an AI agent?"

LEAD = [0.7, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6]        # scene start -> narration start
TAIL = [1.2, 1.6, 1.8, 1.8, 3.0, 2.0, 1.8, 4.6]        # narration end -> next scene (scene 5 holds; scene 8 is the end card)
SEAM = ["cut", "slide", "slide", "slide", "slide", "slide", "slide", "slide"]
HOLD = {4}                                              # the tool call lands on a still frame
NO_CAPTION = {(0, 0), (0, 1), (7, 1)}                   # these sentences are on screen as headlines
DISPLAY = []


# ---------------------------------------------------------------- helpers
def pill(pid, cx, cy, label, w, size=30, stroke=RULE, hidden=True):
    op = 'opacity="0"' if hidden else ""
    return g(pid, f'<rect id="{pid}-r" x="{cx - w / 2}" y="{cy - 32}" width="{w}" height="64" rx="32" fill="{PANEL}" stroke="{stroke}" stroke-width="2"/>'
             + text(cx, cy + size * 0.36, label, size, SANS, INK, "middle", 500), op)


def check(pid, x, y, sw=6, color=INK):
    return f'<path id="{pid}" d="M{x} {y} l14 14 l28 -30" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


# ---------------------------------------------------------------- 1 · the question
def scene1(f):
    i, S = 0, f.S[0]
    q, sub = "What is an AI agent?", "And how is it different from the chatbots you already know?"
    b = [g("s1-kicker", kicker(960, 330, "Terms made simple · Episode 1", MUTED, "middle"), 'opacity="0"'),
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


# ---------------------------------------------------------------- 2 · a chatbot talks
def scene2(f):
    i, S = 1, f.S[1]
    reply = "Tuesday at 10, or Thursday at 3."
    b = []
    sheets = []
    for k in (2, 1, 0):                                  # a stack of pages: the text it learned from
        x, y = 250 + k * 22, 330 - k * 22
        lines = "".join(f'<line x1="{x + 30}" y1="{y + 56 + n * 34}" x2="{x + (150 if n == 6 else 210)}" y2="{y + 56 + n * 34}" '
                        f'stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>' for n in range(7)) if k == 0 else ""
        sheets.append(g(f"s2-page{k}", f'<rect x="{x}" y="{y}" width="240" height="300" rx="8" fill="{PANEL}" '
                        f'stroke="{INK if k == 0 else RULE}" stroke-width="{3 if k == 0 else 2}"/>' + lines, 'opacity="0"'))
    b += sheets
    b.append(g("s2-pages-k", kicker(370, 700, "A huge amount of text", MUTED, "middle"), 'opacity="0"'))
    b.append(f'<path id="s2-arrow" d="M540 480 H712 M694 464 L714 480 L694 496" fill="none" stroke="{INK}" stroke-width="4" '
             f'stroke-linecap="round" stroke-linejoin="round"/>')
    b.append(g("s2-win", f'<rect x="760" y="210" width="900" height="540" rx="16" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
               f'<line x1="760" y1="282" x2="1660" y2="282" stroke="{LINE}" stroke-width="2"/>' + kicker(800, 258, "AI model · chat"),
               'opacity="0"'))
    b.append(g("s2-user", f'<rect x="1150" y="320" width="470" height="78" rx="24" fill="{CODE}"/>'
               + text(1385, 371, "When is the dentist free?", 34, SANS, INK, "middle"), 'opacity="0"'))
    b.append(g("s2-ai", f'<rect x="800" y="436" width="620" height="78" rx="24" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
               + words_text("s2-w", 832, 487, reply, 34, SANS, INK, "start"), 'opacity="0"'))
    b.append(g("s2-only", f'<rect x="1020" y="610" width="380" height="64" rx="32" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>'
               + kicker(1210, 652, "It can only talk", INK, "middle"), 'opacity="0"'))

    f.appear("#s2-win", S + 0.1, 0.6, 30)
    f.sound("rise", S + 0.1, 0.5)
    c = f.cue(i, "A chatbot")
    f.pop("#s2-user", c, 0.45, 0.85)
    f.sound("pop", c, 0.6)
    c = f.cue(i, "learned from")
    for n, k in enumerate((2, 1, 0)):
        f.appear(f"#s2-page{k}", c + n * 0.12, 0.5, 30)
        f.sound("land", c + n * 0.12 + 0.2, 0.4)
    f.appear("#s2-pages-k", c + 0.4, 0.5, 10)
    f.draw("#s2-arrow", f.cue(i, "huge amount of text") + 0.2, 0.5, "power2.out")
    c = f.cue(i, "writes a reply")
    f.pop("#s2-ai", c, 0.4, 0.9)
    f.sound("pop", c, 0.5)
    t0 = f.cue(i, "one word at a time") - 0.1
    for k in range(len(reply.split())):                  # the reply comes one word at a time
        t = t0 + k * 0.26
        f.fromTo(f"#s2-w{k}", {"opacity": 0}, {"opacity": 1, "duration": 0.18, "ease": "power1.out"}, t)
        f.sound("tick", t, 0.45)
    c = f.cue(i, "only talk")
    f.pop("#s2-only", c - 0.1, 0.45, 0.8)
    f.sound("pop", c - 0.1, 0.8)
    f.to("#s2-page0, #s2-page1, #s2-page2, #s2-arrow, #s2-pages-k", {"opacity": 0.35, "duration": 0.5, "ease": "power1.inOut"}, c)
    return "".join(b)


# ---------------------------------------------------------------- 3 · two receptionists
def person(cx):
    return (f'<circle cx="{cx}" cy="280" r="42" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{cx - 80} 392 C{cx - 80} 330 {cx + 80} 330 {cx + 80} 392" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{cx - 230}" y="388" width="460" height="22" rx="6" fill="{CODE}" stroke="{INK}" stroke-width="3"/>')


def scene3(f):
    i, S = 2, f.S[2]
    b = []
    for side, cx, label in (("a", 620, "Tells you"), ("b", 1300, "Tells you, and books it")):
        b.append(g(f"s3-card{side}", f'<rect x="{cx - 300}" y="180" width="600" height="600" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + person(cx), 'opacity="0"'))
        b.append(g(f"s3-say{side}", f'<rect x="{cx - 250}" y="440" width="500" height="86" rx="24" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + text(cx, 495, "Free on Tuesday at 10.", 34, SANS, INK, "middle"), 'opacity="0"'))
        b.append(g(f"s3-lab{side}", kicker(cx, 742, label, MUTED, "middle"), 'opacity="0"'))
    cx = 1300
    b.append(g("s3-booked", f'<rect x="{cx - 230}" y="560" width="460" height="124" rx="12" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               f'<rect x="{cx - 200}" y="590" width="64" height="64" rx="8" fill="none" stroke="{INK}" stroke-width="3"/>'
               f'<line x1="{cx - 200}" y1="608" x2="{cx - 136}" y2="608" stroke="{INK}" stroke-width="3"/>'
               + text(cx - 112, 614, "Tue 15 Dec · 10:00", 28, SANS, INK, "start", 500)
               + text(cx - 112, 656, "Booked", 28, SANS, MUTED), 'opacity="0"'))
    b.append(check("s3-check", cx + 160, 624))          # clear of the text (it ends near cx + 132)

    c = f.cue(i, "two receptionists")
    f.appear("#s3-carda", c - 0.2, 0.55, 40)
    f.appear("#s3-cardb", c - 0.08, 0.55, 40)
    f.sound("pop", c - 0.2, 0.5)
    f.sound("pop", c - 0.08, 0.5)
    c = f.cue(i, "One can tell you")
    f.pop("#s3-saya", c, 0.45, 0.85)
    f.sound("pop", c, 0.7)
    f.appear("#s3-laba", c + 0.3, 0.45, 8)
    c = f.cue(i, "The other")
    f.pop("#s3-sayb", c, 0.45, 0.85)
    f.sound("pop", c, 0.7)
    c = f.cue(i, "book your appointment")
    f.fromTo("#s3-booked", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0, "duration": 0.55, "ease": "power3.out"}, c)
    f.draw("#s3-check", c + 0.45, 0.35, "power2.out")
    f.sound("success", c + 0.5, 0.9)
    f.appear("#s3-labb", c + 0.3, 0.45, 8)
    return "".join(b)


# ---------------------------------------------------------------- 4 · an agent acts (the bubble grows hands)
ARM0 = {"L": (812, 266), "R": (1108, 266)}
READY = {"L": (700, 430), "R": (1220, 430)}
CARDS = [(560, "search", "Search"), (960, "form", "Fill in a form"), (1360, "calendar", "Book")]


def scene4(f):
    i, S = 3, f.S[3]
    b = [g("s4-bubble", f'<rect x="740" y="150" width="440" height="120" rx="36" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + text(960, 228, "AI agent", 52, SERIF, INK, "middle"), 'opacity="0"')]
    for k, (cx, icon, label) in enumerate(CARDS):
        b.append(g(f"s4-card{k}", f'<rect id="s4-cardr{k}" x="{cx - 170}" y="600" width="340" height="230" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + g(f"s4-icon{k}", tool_icon(icon, cx, 690)) + text(cx, 800, label, 32, SANS, INK, "middle", 500), 'opacity="0"'))
    for side, (x, y) in ARM0.items():                    # arms start as points on the bubble's edge
        b.append(f'<line id="s4-arm{side}" x1="{x}" y1="{y}" x2="{x}" y2="{y}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
        b.append(f'<circle id="s4-hand{side}" cx="{x}" cy="{y}" r="18" fill="{PANEL}" stroke="{INK}" stroke-width="4" opacity="0"/>')

    def reach(side, xy, t, d=0.45, first=False):
        (x0, y0), (x, y) = ARM0[side], xy
        a = {"attr": {"x2": x, "y2": y}, "duration": d, "ease": "power3.inOut"}
        h = {"attr": {"cx": x, "cy": y}, "duration": d, "ease": "power3.inOut"}
        if first:
            f.fromTo(f"#s4-arm{side}", {"attr": {"x2": x0, "y2": y0}}, a, t)
            f.fromTo(f"#s4-hand{side}", {"attr": {"cx": x0, "cy": y0}, "opacity": 0}, {**h, "opacity": 1}, t)
        else:
            f.to(f"#s4-arm{side}", a, t)
            f.to(f"#s4-hand{side}", h, t)

    def lift(k, t, up=True):
        f.to(f"#s4-card{k}", {"y": -22 if up else 0, "duration": 0.35, "ease": "power2.out"}, t)
        f.to(f"#s4-cardr{k}", {"stroke": INK if up else RULE, "strokeWidth": 3 if up else 2, "duration": 0.3}, t)

    f.pop("#s4-bubble", S + 0.1, 0.5, 0.85)
    f.sound("pop", S + 0.1, 0.7)
    c = f.cue(i, "It acts")
    reach("L", READY["L"], c - 0.05, 0.5, first=True)
    reach("R", READY["R"], c - 0.05, 0.5, first=True)
    f.sound("open", c, 0.8)
    for k in range(3):
        f.appear(f"#s4-card{k}", c + 0.2 + k * 0.1, 0.5, 40)
        f.sound("land", c + 0.4 + k * 0.1, 0.4)
    t = f.cue(i, "it searches")
    reach("L", (560, 588), t - 0.15)
    lift(0, t + 0.2)
    f.sound("tap", t + 0.25, 0.9)
    t = f.cue(i, "fills in forms")
    lift(0, t - 0.15, False)
    reach("L", (960, 588), t - 0.15)
    lift(1, t + 0.2)
    f.sound("tap", t + 0.25, 0.9)
    t = f.cue(i, "and books")
    lift(1, t - 0.1, False)
    reach("L", READY["L"], t - 0.1)
    reach("R", (1360, 588), t - 0.15)
    lift(2, t + 0.2)
    f.sound("tap", t + 0.25, 0.9)
    return "".join(b)


# ---------------------------------------------------------------- 5 · the tool call (the held frame)
FIELDS = [("Tool", "book_appointment", 430), ("Date", "2026-12-15", 540), ("Time", "10:00", 650)]
CODE_LINES = ['book_appointment(', '  date="2026-12-15",', '  time="10:00"', ')']


def scene5(f):
    i, S = 4, f.S[4]
    b = [g("s5-form", f'<rect x="180" y="180" width="760" height="560" rx="14" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + kicker(220, 238, "Example") + text(220, 298, "Book an appointment", 44, SERIF, INK)
           + f'<line x1="180" y1="330" x2="940" y2="330" stroke="{LINE}" stroke-width="2"/>', 'opacity="0"')]
    for k, (label, value, cy) in enumerate(FIELDS):
        b.append(g(f"s5-row{k}", text(220, cy + 10, label, 30, SANS, MUTED)
                   + f'<rect id="s5-box{k}" x="380" y="{cy - 38}" width="520" height="76" rx="8" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>',
                   'opacity="0"'))
        b.append(ttext(f"s5-val{k}", 404, cy + 11, value, 32, MONO, INK))
    b.append(f'<path id="s5-arrow" d="M962 460 H1036 M1018 444 L1038 460 L1018 476" fill="none" stroke="{INK}" stroke-width="4" '
             f'stroke-linecap="round" stroke-linejoin="round"/>')
    b.append(g("s5-code", f'<rect id="s5-coder" x="1060" y="270" width="700" height="380" rx="14" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>'
               + "".join(text(1100, 360 + n * 62, s, 34, MONO, INK, extra=f'id="s5-c{n}" opacity="0" style="white-space:pre"')
                         for n, s in enumerate(CODE_LINES)), 'opacity="0"'))
    b.append(g("s5-tc", f'<rect x="1060" y="192" width="240" height="56" rx="28" fill="{INK}"/>'
               + text(1180, 230, "TOOL CALL", 28, SANS, "#ffffff", "middle", 700, 'letter-spacing="3"'), 'opacity="0"'))

    f.appear("#s5-form", S + 0.1, 0.55, 30)
    f.sound("rise", S + 0.1, 0.5)
    c = f.cue(i, "writes a request")
    for k in range(3):
        f.appear(f"#s5-row{k}", c + k * 0.1, 0.4, 14)
        f.sound("tick", c + k * 0.1, 0.4)
    c = f.cue(i, "strict format")
    f.to("#s5-box0, #s5-box1, #s5-box2", {"stroke": INK, "duration": 0.3, "ease": "power1.out", "stagger": 0.08}, c)
    t = f.cue(i, "which tool")
    f.type("#s5-val0", t, FIELDS[0][1], 24)
    t = f.cue(i, "the exact details")
    end = f.type("#s5-val1", t, FIELDS[1][1], 24)
    f.type("#s5-val2", end + 0.1, FIELDS[2][1], 24)
    c = f.cue(i, "That request")
    f.draw("#s5-arrow", c - 0.1, 0.4, "power2.out")
    f.appear("#s5-code", c + 0.1, 0.5, 20)
    for n in range(len(CODE_LINES)):
        f.fromTo(f"#s5-c{n}", {"opacity": 0, "x": -10}, {"opacity": 1, "x": 0, "duration": 0.3, "ease": "power2.out"}, c + 0.3 + n * 0.12)
    c = f.cue(i, "a tool call")
    f.pop("#s5-tc", c, 0.4, 0.8)
    f.to("#s5-coder", {"stroke": INK, "strokeWidth": 3, "duration": 0.3}, c)
    f.sound("glow", c, 0.9)
    return "".join(b)


# ---------------------------------------------------------------- 6 · the loop: call, read, decide
CX, CY, R = 960, 480, 220
NODES = [("Call a tool", -90, 240), ("Read the result", 30, 300), ("Decide the next step", 150, 380)]


def scene6(f):
    import math
    i, S = 5, f.S[5]
    pos = [(CX + R * math.cos(math.radians(a)), CY + R * math.sin(math.radians(a))) for _, a, _ in NODES]
    b = [f'<circle id="s6-loop" cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{RULE}" stroke-width="4"/>']
    chev = []
    for a in (-30, 90, 210):                              # clockwise arrows between the steps
        x, y = CX + R * math.cos(math.radians(a)), CY + R * math.sin(math.radians(a))
        chev.append(f'<path d="M-9 -12 L7 0 L-9 12" transform="translate({x:.1f} {y:.1f}) rotate({a + 90})" fill="none" '
                    f'stroke="{FAINT}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    b.append(g("s6-chev", "".join(chev), 'opacity="0"'))
    b.append(g("s6-orbit", f'<circle cx="{CX}" cy="{CY - R}" r="13" fill="{INK}"/>', 'opacity="0"'))
    b.append(g("s6-center", text(CX, CY + 16, "AI agent", 48, SERIF, INK, "middle"), 'opacity="0"'))
    for k, ((label, _, w), (x, y)) in enumerate(zip(NODES, pos)):
        b.append(pill(f"s6-n{k}", round(x, 1), round(y, 1), label, w))
    b.append(f'<line id="s6-out" x1="{CX + R}" y1="{CY}" x2="1420" y2="{CY}" stroke="{INK}" stroke-width="3"/>')
    b.append(g("s6-done", f'<rect x="1420" y="440" width="300" height="80" rx="40" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + check("s6-check", 1458, 478, 5) + text(1606, 492, "Job done", 32, SANS, INK, "middle", 600), 'opacity="0"'))

    f.draw("#s6-loop", S + 0.1, 1.0, "power2.inOut")
    f.fade_in("#s6-center", S + 0.2, 0.5)
    f.pop("#s6-n0", S + 0.3, 0.45, 0.8)
    f.sound("pop", S + 0.3, 0.6)
    f.fade_in("#s6-chev", S + 0.9, 0.5)
    f.fade_in("#s6-orbit", S + 0.5, 0.3)

    popped = {1, 2}                                       # these two just popped in: no pulse on the first visit

    def hit(k, t):
        f.to(f"#s6-n{k}-r", {"stroke": INK, "strokeWidth": 3, "duration": 0.15}, t)
        if k in popped:
            popped.discard(k)
        else:
            f.to(f"#s6-n{k}", {"scale": 1.07, "transformOrigin": "50% 50%", "duration": 0.15, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, t)
        f.sound("tick", t, 0.6)

    t1, t2 = f.cue(i, "reads what"), f.cue(i, "decides the next step")
    f.pop("#s6-n1", t1 - 0.3, 0.45, 0.8)
    f.pop("#s6-n2", t2 - 0.3, 0.45, 0.8)
    stops = [(S + 0.6, 0), (t1, 120), (t2, 240)]
    for w, deg in (("Call,", 360), ("read,", 480), ("decide,", 600)):
        stops.append((f.cue(i, w), deg))
    stops.append((f.cue(i, "until the job"), 960))       # one more quick lap: "again and again"
    f.set("#s6-orbit", {"rotation": 0, "svgOrigin": f"{CX} {CY}"}, S)
    for (ta, da), (tb, db) in zip(stops, stops[1:]):
        f.to("#s6-orbit", {"rotation": db, "svgOrigin": f"{CX} {CY}", "duration": max(0.25, tb - ta - 0.05), "ease": "power1.inOut"}, ta)
        k = (db // 120) % 3
        hit(k, ta + max(0.25, tb - ta - 0.05))
    f.fade_out("#s6-orbit", f.cue(i, "is done") - 0.1, 0.25)
    f.draw("#s6-out", f.cue(i, "is done") - 0.1, 0.4, "power2.out")
    f.pop("#s6-done", f.cue(i, "is done") + 0.25, 0.45, 0.8)
    f.draw("#s6-check", f.cue(i, "is done") + 0.45, 0.3, "power2.out")
    f.sound("success", f.cue(i, "is done") + 0.4, 0.9)
    return "".join(b)


# ---------------------------------------------------------------- 7 · every detail counts; the study tests agents
def scene7(f):
    i, S = 6, f.S[6]
    left = [kicker(180, 182, "Every detail counts"),
            text(180, 268, "Date", 30, SANS, MUTED),
            f'<rect id="s7-box" x="270" y="222" width="380" height="70" rx="8" fill="{CODE}" stroke="{RULE}" stroke-width="2"/>',
            text(296, 268, "2026-12-15", 32, MONO, INK, extra='id="s7-v1"'),
            text(296, 268, "2026-12-16", 32, MONO, INK, extra='id="s7-v2" opacity="0"'),
            f'<rect x="180" y="330" width="700" height="440" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>',
            f'<line x1="530" y1="330" x2="530" y2="770" stroke="{LINE}" stroke-width="2"/>',
            f'<line x1="180" y1="410" x2="880" y2="410" stroke="{LINE}" stroke-width="2"/>',
            text(355, 384, "Tue 15 Dec", 30, SANS, INK, "middle", 600), text(705, 384, "Wed 16 Dec", 30, SANS, INK, "middle", 600),
            g("s7-ghost", f'<rect x="210" y="450" width="290" height="100" rx="10" fill="none" stroke="{FAINT}" stroke-width="3" stroke-dasharray="10 8"/>'
              + text(355, 510, "Dentist · 10:00", 28, SANS, MUTED, "middle"), 'opacity="0"'),
            g("s7-wrong", f'<rect x="560" y="450" width="290" height="100" rx="10" fill="{BAND}" stroke="{INK}" stroke-width="3"/>'
              + text(705, 510, "Dentist · 10:00", 28, SANS, INK, "middle", 600), 'opacity="0"')]
    b = [g("s7-left", "".join(left), 'opacity="0"'),
         g("s7-k", kicker(1380, 290, "Our study tests agents", INK, "middle"), 'opacity="0"'),
         agent("s7-aga", 1220, 450, GGUF), agent("s7-agb", 1540, 450, MLX),
         tag_g("s7-ta", 1220, 600, "GGUF", 150, 52, 28), tag_g("s7-tb", 1540, 600, "MLX", 150, 52, 28)]

    f.appear("#s7-left", S + 0.1, 0.55, 30)
    f.sound("rise", S + 0.1, 0.5)
    f.to("#s7-box", {"stroke": INK, "strokeWidth": 3, "duration": 0.3}, f.cue(i, "Every detail"))
    c = f.cue(i, "One wrong date")
    f.to("#s7-v1", {"opacity": 0, "y": -8, "duration": 0.2, "ease": "power1.in"}, c + 0.1)
    f.fromTo("#s7-v2", {"opacity": 0, "y": 8}, {"opacity": 1, "y": 0, "duration": 0.25, "ease": "power2.out"}, c + 0.25)
    f.sound("tick", c + 0.25, 0.7)
    f.fade_in("#s7-ghost", c + 0.45, 0.4)                 # where it should have gone
    c = f.cue(i, "gets booked")
    f.fromTo("#s7-wrong", {"opacity": 0, "scale": 0.9, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.4, "ease": "power3.out"}, c - 0.1)
    f.sound("error", c, 0.9)
    c = f.cue(i, "That is why")
    f.to("#s7-left", {"opacity": 0.35, "duration": 0.5, "ease": "power1.inOut"}, c)
    f.appear("#s7-k", c + 0.1, 0.5, 12)
    for side in "ab":                                     # both formats arrive together, the same way
        f.fromTo(f"#s7-ag{side}", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0, "duration": 0.6, "ease": "power3.out"}, c + 0.3)
        f.pop(f"#s7-t{side}", c + 0.6, 0.4, 0.8)
    f.sound("open", c + 0.3, 0.8)
    return "".join(b)


# ---------------------------------------------------------------- 8 · next time, and the end card
def scene8(f):
    i, S = 7, f.S[7]
    big, small = sc_geom(960, 430, 300, 190), sc_geom(960, 440, 170, 108)
    b = [g("s8-sc", sc_svg("s8-case", big), 'opacity="0"'),
         g("s8-next", kicker(960, 612, "Next episode", MUTED, "middle")
           + text(960, 690, "What is quantization?", 64, SERIF, INK, "middle"), 'opacity="0"'),
         g("s8-logo", text(960, 404, "Format Parity", 124, SERIF, INK, "middle"), 'opacity="0"'),
         g("s8-series", text(960, 470, "Terms made simple · Episode 1", 40, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"'),
         f'<line id="s8-rule" x1="790" y1="530" x2="1130" y2="530" stroke="{RULE}" stroke-width="2"/>',
         credit("s8-credit", 960, 790)]
    f.appear("#s8-sc", S + 0.15, 0.55, 30)
    f.sound("rise", S + 0.15, 0.5)
    c = f.cue(i, "fit an AI onto a laptop")
    f.morph_to("s8-case", small, c, 0.8)
    f.sound("fold", c, 0.9)
    c = f.cue(i, "What is quantization")
    f.appear("#s8-next", c - 0.1, 0.55, 16)
    f.sound("pop", c, 0.6)
    t = f.vo_end(i) + 0.45
    f.fade_out("#s8-sc", t - 0.35, 0.35)
    f.appear("#s8-logo", t, 0.8, 24)
    f.sound("logo", t, 1.0)
    f.appear("#s8-series", t + 0.4, 0.6, 12)
    f.draw("#s8-rule", t + 0.6, 0.6)
    f.fade_out("#wm", t + 0.6, 0.6)                       # the corner watermark hands over to the full credit
    f.appear("#s8-credit", t + 0.8, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8]
