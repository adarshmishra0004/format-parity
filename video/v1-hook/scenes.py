"""Video 1, the hook: nine scenes of the Format Parity story, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I ../kit/make.py . video   (or any other step; see kit/make.py)
Every animation beat sits on the word it belongs to (f.cue); the palette and shared drawings come from ../series.py.
"""
import random

from filmkit import g, r2, text, ttext, esc
from series import (BAND, BG, CODE, FAINT, GGUF, GGUF_RECIPES, INK, LINE, MLX, MLX_RECIPES, MONO, MUTED, PANEL, RULE,
                    SANS, SERIF, agent, credit, dots, kicker, sc_geom, sc_svg, tag_g, tool_icon)

TITLE = "Format Parity · Video 1 · the hook"

# ---------------------------------------------------------------- timing
LEAD = [0.9, 0.55, 0.6, 0.6, 0.65, 0.6, 0.65, 0.6, 0.6]      # scene start -> narration start
TAIL = [1.0, 2.4, 1.9, 1.0, 2.4, 3.2, 1.4, 1.3, 3.3]        # narration end -> next scene (F6: the held frame)
SEAM = ["cut", "push", "match", "match", "slide", "slide", "slide", "slide", "slide"]   # how scene i enters
SLIDE = 0.75                                                  # overlap of a slide seam
HOLD = {5}                                                    # F6 holds still while the question lands

# What the narrator says -> what the captions show (the series adds GGUF, MLX and Format Parity)
DISPLAY = [("two hundred and twelve dollars", "$212"), ("a hundred and eighty-nine", "$189")]
NO_CAPTION = {(5, 1)}         # F6: the question is on screen as the headline, so no caption under it


# ---------------------------------------------------------------- scene drawings used only here

def scene1(f):
    i, S = 0, f.S[0]
    b = ['<g id="s1-cam">', '<g id="s1-laptop">',
         f'<rect x="660" y="190" width="600" height="390" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>',
         f'<rect x="684" y="214" width="552" height="342" rx="6" fill="{BG}" stroke="{LINE}" stroke-width="2"/>',
         f'<path d="M600 580 L1320 580 L1380 626 Q1384 640 1366 640 L554 640 Q536 640 540 626 Z" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>',
         f'<line x1="900" y1="604" x2="1020" y2="604" stroke="{RULE}" stroke-width="4" stroke-linecap="round"/>', "</g>",
         '<g id="s1-bubble">',
         f'<rect x="740" y="330" width="440" height="84" rx="22" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>',
         ttext("s1-type", 774, 384, "How can I help?", 36, SANS, INK),
         f'<rect id="s1-caret" x="776" y="352" width="3" height="42" fill="{INK}"/>', "</g>",
         f'<path id="s1-cloud" d="M1480 230 a46 46 0 0 1 82 -34 a58 58 0 0 1 108 22 a40 40 0 0 1 4 80 h-188 a36 36 0 0 1 -6 -68 Z" '
         f'fill="none" stroke="{FAINT}" stroke-width="4"/>',
         f'<line id="s1-strike" x1="1450" y1="330" x2="1710" y2="160" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>']
    chips = [("ON YOUR LAPTOP", 340), ("NO CLOUD", 236), ("NO MONTHLY BILL", 366)]
    x = 960 - (sum(w for _, w in chips) + 24 * 2) / 2
    for k, (label, w) in enumerate(chips):
        b.append(g(f"s1-chip{k}", f'<rect x="{x}" y="698" width="{w}" height="64" rx="32" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + text(x + w / 2, 740, label, 28, SANS, MUTED, "middle", 600, 'letter-spacing="2"'), 'opacity="0"'))
        x += w + 24
    b.append("</g>")

    f.appear("#s1-laptop", S + 0.05, 0.9, 70)
    f.sound("rise", S + 0.05, 0.8)
    f.pop("#s1-bubble", S + 0.75, 0.45, 0.85)
    f.sound("pop", S + 0.75, 0.7)
    t = f.type("#s1-type", S + 1.0, "How can I help?", 18, "#s1-caret")
    for k in range(3):
        f.set("#s1-caret", {"opacity": 0}, t + 0.25 + k * 0.9)
        f.set("#s1-caret", {"opacity": 1}, t + 0.7 + k * 0.9)
    f.pop("#s1-chip0", f.cue(i, "its own AI assistant"), 0.45)
    f.sound("pop", f.cue(i, "its own AI assistant"), 0.6)
    c = f.cue(i, "No cloud")
    f.draw("#s1-cloud", c - 0.1, 0.55)
    f.draw("#s1-strike", c + 0.45, 0.3, "power2.out")
    f.sound("strike", c + 0.45, 0.9)
    f.pop("#s1-chip1", c + 0.15, 0.45)
    f.sound("pop", c + 0.15, 0.6)
    c = f.cue(i, "No monthly bill")
    f.pop("#s1-chip2", c + 0.1, 0.45)
    f.sound("pop", c + 0.1, 0.6)
    # push into the laptop screen: its paper becomes the next scene's paper
    p = f.S[1] - 0.95
    f.fade_out("#s1-bubble, #s1-cloud, #s1-strike, #s1-chip0, #s1-chip1, #s1-chip2", p - 0.1, 0.3)
    f.to("#s1-cam", {"scale": 3.7, "svgOrigin": "960 385", "duration": 0.95, "ease": "power3.in"}, p)
    f.sound("whoosh", p + 0.2, 0.9)
    return "".join(b)


def scene2(f):
    i, S = 1, f.S[1]
    big, small = sc_geom(960, 500, 680, 420), sc_geom(960, 520, 340, 210)
    panel = {"handle": big["handle"], "body": {"x": 260, "y": 190, "width": 1400, "height": 520, "rx": 14},
             "s1": big["s1"], "s2": big["s2"]}
    rng = random.Random(7)
    vals = [rng.uniform(-1.3, 1.3) for _ in range(25)]
    b = [g("s2-kicker", kicker(260, 160, "The AI's numbers · billions of them")),
         sc_svg("s2-ghost", big, stroke=RULE, sw=3, fill="none", dash="14 12"),
         sc_svg("s2-sc", panel, stroke=RULE, sw=2, hidden_parts=("handle", "s1", "s2")),
         f'<path id="s2-bl" d="M250 210 h-22 v480 h22" fill="none" stroke="{INK}" stroke-width="4" opacity="0"/>',
         f'<path id="s2-br" d="M1670 210 h22 v480 h-22" fill="none" stroke="{INK}" stroke-width="4" opacity="0"/>',
         '<g id="s2-grid" data-layout-allow-overlap>']
    for r in range(5):
        for c in range(5):
            v = vals[r * 5 + c]
            x, y = 320 + c * 268, 300 + r * 92
            b.append(text(x, y, f"{v:.8f}", 34, MONO, MUTED, extra=f'class="s2-long s2-c{c}" opacity="0"'))
            b.append(text(x, y, f"{v:.2f}", 34, MONO, INK, weight=600, extra=f'class="s2-short s2-c{c}" opacity="0"'))
    b.append("</g>")
    b.append(g("s2-label", text(960, 800, "16 bits  →  about 5 bits per number", 40, MONO, INK, "middle"), 'opacity="0"'))
    f.set("#s2-ghost", {"opacity": 0}, 0)
    f.set("#s2-sc-handle", {"stroke": INK, "strokeWidth": 4}, S)
    f.set("#s2-sc-s1, #s2-sc-s2", {"stroke": INK, "strokeWidth": 2.4}, S)

    f.appear("#s2-kicker", S + 0.0, 0.5, 14)
    f.fade_in("#s2-sc-body", S + 0.0, 0.45)
    f.fromTo(".s2-long", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0, "duration": 0.4, "ease": "power2.out", "stagger": 0.012}, S + 0.1)
    c = f.cue(i, "squeezed")
    f.fade_in("#s2-bl, #s2-br", c - 0.35, 0.25)
    f.to("#s2-bl", {"x": 30, "duration": 0.32, "ease": "power2.inOut", "yoyo": True, "repeat": 1}, c - 0.05)
    f.to("#s2-br", {"x": -30, "duration": 0.32, "ease": "power2.inOut", "yoyo": True, "repeat": 1}, c - 0.05)
    f.sound("close", c - 0.05, 0.8)
    c = f.cue(i, "rounded off")
    for col in range(5):
        t = c + col * 0.09
        f.to(f".s2-long.s2-c{col}", {"opacity": 0, "y": -10, "duration": 0.22, "ease": "power1.in", "stagger": 0.03}, t)
        f.fromTo(f".s2-short.s2-c{col}", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0, "duration": 0.3, "ease": "power2.out", "stagger": 0.03}, t + 0.12)
        f.sound("tick", t + 0.12, 0.55)
    c = f.cue(i, "suitcase") - 0.15
    f.fade_out(".s2-short", c - 0.1, 0.3)
    f.fade_out("#s2-kicker, #s2-bl, #s2-br", c - 0.1, 0.3)
    f.suitcase_to("s2-sc", {"body": big["body"]}, c, 0.75)
    f.to("#s2-sc-body", {"stroke": INK, "strokeWidth": 4, "duration": 0.5, "ease": "power1.out"}, c)
    f.to("#s2-sc-handle, #s2-sc-s1, #s2-sc-s2", {"opacity": 1, "duration": 0.35, "ease": "power1.out"}, c + 0.45)
    f.sound("morph", c, 1.0)
    c = f.cue(i, "carry-on") - 0.1
    f.fade_in("#s2-ghost", c, 0.25)
    f.suitcase_to("s2-sc", small, c, 0.8)
    f.sound("fold", c, 1.0)
    f.appear("#s2-label", c + 0.55, 0.5, 16)
    f.sound("land", c + 0.65, 0.5)
    f.fade_out("#s2-ghost", f.S[2] - 0.45, 0.4)
    f.fade_out("#s2-label", f.S[2] - 0.3, 0.28)
    return "".join(b)


def scene3(f):
    i, S = 2, f.S[2]
    start = sc_geom(960, 520, 340, 210)
    b = []
    b.append(f'<g id="s3-beam" opacity="0"><path d="M960 600 L900 708 L1020 708 Z" fill="{PANEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
             f'<line x1="820" y1="708" x2="1100" y2="708" stroke="{INK}" stroke-width="4"/></g>')
    b.append(f'<line id="s3-beam-l" x1="960" y1="600" x2="440" y2="600" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    b.append(f'<line id="s3-beam-r" x1="960" y1="600" x2="1480" y2="600" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    for side, cx, fmt, bits in (("a", 640, "GGUF", "5.19"), ("b", 1280, "MLX", "5.00")):
        b.append(sc_svg(f"s3-{side}", start))
        b.append(dots(f"s3-d{side}", cx, 470, 340, 210))
        b.append(tag_g(f"s3-t{side}", cx, 290, fmt))
        b.append(g(f"s3-l{side}", text(cx, 772, "about 5 bits per number", 30, MONO, INK, "middle")
                   + text(cx, 818, f"{bits} measured", 28, MONO, MUTED, "middle"), 'opacity="0"'))
    f.suitcase_to("s3-a", sc_geom(640, 470, 340, 210), S + 0.2, 0.9)
    f.suitcase_to("s3-b", sc_geom(1280, 470, 340, 210), S + 0.2, 0.9)
    f.sound("morph", S + 0.25, 0.8)
    c = f.cue(i, "G-G-U-F")
    f.pop("#s3-ta", c, 0.45, 0.6)
    f.sound("pop", c, 0.9)
    c = f.cue(i, "M-L-X")
    f.pop("#s3-tb", c, 0.45, 0.6)
    f.sound("pop", c, 0.9)
    c = f.cue(i, "Same AI inside")
    for side in "ab":
        f.to(f".s3-d{side}-d", {"opacity": 1, "duration": 0.3, "ease": "power1.out", "stagger": 0.06}, c + 0.05)
    f.sound("glow", c + 0.1, 1.0)
    c = f.cue(i, "About the same size")
    f.draw("#s3-beam-l", c, 0.5, "power2.out")
    f.draw("#s3-beam-r", c, 0.5, "power2.out")
    f.fade_in("#s3-beam", c + 0.1, 0.4)
    drop = c + 0.45
    f.suitcase_to("s3-a", sc_geom(640, 495, 340, 210), drop, 0.4, "power2.in")
    f.suitcase_to("s3-b", sc_geom(1280, 495, 340, 210), drop, 0.4, "power2.in")
    f.to("#s3-ta, #s3-tb, #s3-da, #s3-db", {"y": 25, "duration": 0.4, "ease": "power2.in"}, drop)
    f.sound("land", drop + 0.38, 1.0)
    f.appear("#s3-la", drop + 0.3, 0.5, 12)
    f.appear("#s3-lb", drop + 0.3, 0.5, 12)
    f.fade_out("#s3-beam, #s3-beam-l, #s3-beam-r, #s3-la, #s3-lb, #s3-da, #s3-db", f.S[3] - 0.45, 0.4)
    return "".join(b)


def scene4(f):
    i, S = 3, f.S[3]
    b = []
    for side, cx, fmt in (("a", 640, "GGUF"), ("b", 1280, "MLX")):
        b.append(sc_svg(f"s4-{side}", sc_geom(cx, 495, 340, 210)))
        b.append(tag_g(f"s4-t{side}", cx, 315, fmt, hidden=False).replace(f'<g id="s4-t{side}"', f'<g id="s4-t{side}" data-layout-ignore', 1))
    b.append(g("s4-bubble", f'<rect x="700" y="200" width="520" height="90" rx="24" fill="{PANEL}" stroke="{RULE}" stroke-width="3"/>'
               + text(960, 258, "Hi! How can I help?", 36, SANS, MUTED, "middle")
               + f'<path id="s4-check" d="M1252 244 l16 16 l32 -34" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
               'opacity="0"'))
    cards = [("Look things up", "search", "looks things up"), ("Fill in forms", "form", "fills in forms"), ("Book the flight", "ticket", "books the flight")]
    for k, (label, icon, _) in enumerate(cards):
        x = 270 + k * 480
        cx = x + 210
        b.append(g(f"s4-card{k}",
                   f'<rect id="s4-cardr{k}" x="{x}" y="410" width="420" height="320" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + g(f"s4-icon{k}", tool_icon(icon, cx, 530))
                   + text(cx, 670, label, 36, SANS, INK, "middle", 500)
                   + f'<line id="s4-ul{k}" x1="{cx - 120}" y1="694" x2="{cx + 120}" y2="694" stroke="{INK}" stroke-width="3"/>',
                   'opacity="0"'))
    # the suitcases ride small in the top corners
    t0 = S + 0.1
    f.suitcase_to("s4-a", sc_geom(170, 178, 120, 78), t0, 0.9)
    f.suitcase_to("s4-b", sc_geom(1750, 178, 120, 78), t0, 0.9)
    f.to("#s4-a-body, #s4-b-body, #s4-a-handle, #s4-b-handle", {"strokeWidth": 3, "duration": 0.9}, t0)
    f.to("#s4-ta", {"x": 170 - 640, "y": 102 - 315, "scale": 110 / 170, "transformOrigin": "50% 50%", "duration": 0.9, "ease": "power3.inOut"}, t0)
    f.to("#s4-tb", {"x": 1750 - 1280, "y": 102 - 315, "scale": 110 / 170, "transformOrigin": "50% 50%", "duration": 0.9, "ease": "power3.inOut"}, t0)
    f.sound("whoosh", t0 + 0.1, 0.6)
    f.fromTo("#s4-bubble", {"opacity": 0, "y": 230, "scale": 1.15, "transformOrigin": "50% 50%"},
             {"opacity": 1, "y": 200, "scale": 1.25, "transformOrigin": "50% 50%", "duration": 0.6, "ease": "power3.out"}, S + 0.75)
    f.sound("pop", S + 0.75, 0.6)
    c = f.cue(i, "both seem fine")
    f.draw("#s4-check", c + 0.1, 0.35, "power2.out")
    f.sound("tick", c + 0.3, 0.9)
    c = f.cue(i, "doesn't just chat")
    f.to("#s4-bubble", {"opacity": 0.35, "y": -30, "scale": 0.9, "duration": 0.6, "ease": "power2.inOut"}, c)
    f.fromTo("#s4-check", {"attr": {"stroke": INK}}, {"attr": {"stroke": RULE}, "duration": 0.6, "ease": "power2.inOut"}, c)
    c = f.cue(i, "It acts")
    for k in range(3):
        f.appear(f"#s4-card{k}", c + k * 0.12, 0.55, 50)
        f.sound("pop", c + k * 0.12, 0.5)
    for k, (_, _, phrase) in enumerate(cards):
        t = f.cue(i, phrase)
        f.to(f"#s4-cardr{k}", {"stroke": INK, "strokeWidth": 3, "duration": 0.25}, t)
        f.draw(f"#s4-ul{k}", t + 0.05, 0.4, "power2.out")
        f.to(f"#s4-icon{k}", {"scale": 1.1, "transformOrigin": "50% 50%", "duration": 0.18, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, t)
        f.sound("tap", t + 0.05, 0.9)
    return "".join(b)


def flight_card(pid, x, y, flight, time, price):
    return g(pid, f'<rect x="{x}" y="{y}" width="520" height="200" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
             + text(x + 36, y + 82, flight, 48, MONO, INK, "start", 700) + text(x + 36, y + 140, time, 30, SANS, MUTED)
             + text(x + 484, y + 120, price, 64, SERIF, INK, "end"), 'opacity="0"')


def scene5(f):
    i, S = 4, f.S[4]
    req = "Find the cheapest BOM->DXB flight on 2027-02-01 and add it to my calendar."
    b = [g("s5-kicker", kicker(140, 188, "A real test · 1 Dec 2026")),
         g("s5-req", f'<rect x="140" y="216" width="1640" height="96" rx="22" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + ttext("s5-type", 180, 276, req, 34, SANS, INK)
           + f'<rect id="s5-caret" x="182" y="246" width="3" height="40" fill="{INK}" opacity="0"/>'),
         flight_card("s5-ek", 140, 386, "EK501", "04:30", "$212"),
         flight_card("s5-ai", 720, 386, "AI983", "09:10", "$189"),
         f'<line id="s5-ul" x1="494" y1="528" x2="624" y2="528" stroke="{INK}" stroke-width="4"/>',
         g("s5-cheap", f'<rect x="855" y="606" width="250" height="56" rx="28" fill="{PANEL}" stroke="{INK}" stroke-width="2"/>'
           + text(980, 644, "CHEAPEST", 28, SANS, INK, "middle", 700, 'letter-spacing="2"'), 'opacity="0"'),
         g("s5-cal", f'<rect x="1320" y="386" width="460" height="250" rx="14" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           f'<line x1="1320" y1="446" x2="1780" y2="446" stroke="{LINE}" stroke-width="2"/>'
           + kicker(1350, 428, "Calendar") + text(1350, 522, "Flight EK501", 48, SERIF, INK)
           + text(1350, 578, "1 Feb 2027, 04:30", 32, SANS, MUTED), 'opacity="0"'),
         f'<path id="s5-arc" d="M400 386 C400 312 1550 312 1550 386" fill="none" stroke="{INK}" stroke-width="3"/>',
         g("s5-ends", f'<circle cx="400" cy="386" r="7" fill="{INK}"/><circle cx="1550" cy="386" r="7" fill="{INK}"/>', 'opacity="0"'),
         g("s5-foot", text(140, 746, "Full-size model. GGUF and MLX made this same choice.", 30, SANS, MUTED), 'opacity="0"')]
    f.appear("#s5-kicker", S + 0.25, 0.5, 12)
    f.appear("#s5-req", S + 0.35, 0.5, 18)
    t = f.cue(i, "In an early check") - 0.05
    f.set("#s5-caret", {"opacity": 1}, t)
    end = f.type("#s5-type", t, req, 34, "#s5-caret")
    f.set("#s5-caret", {"opacity": 0}, end + 0.3)
    f.appear("#s5-ek", end + 0.1, 0.5, 30)
    f.appear("#s5-ai", end + 0.22, 0.5, 30)
    f.sound("land", end + 0.15, 0.6)
    f.sound("land", end + 0.27, 0.6)
    tc = max(end + 0.6, f.cue(i, "the cheapest flight"))
    f.pop("#s5-cheap", tc, 0.4, 0.8)
    f.sound("pop", tc, 0.8)
    c = f.cue(i, "It booked")
    f.fromTo("#s5-cal", {"opacity": 0, "x": 90}, {"opacity": 1, "x": 0, "duration": 0.6, "ease": "power3.out"}, c)
    f.fade_in("#s5-ends", c + 0.1, 0.2)
    f.draw("#s5-arc", c + 0.1, 0.8, "power2.inOut")
    f.sound("error", c + 0.35, 1.0)
    f.draw("#s5-ul", f.cue(i, "two hundred and twelve"), 0.4, "power2.out")
    f.to("#s5-ai", {"opacity": 0.42, "duration": 0.5, "ease": "power1.inOut"}, f.cue(i, "not the one for"))
    f.appear("#s5-foot", f.cue(i, "not the one for") + 0.3, 0.5, 10)
    return "".join(b)


def scene6(f):
    i, S = 5, f.S[5]
    q1, q2 = "Does the way you pack the AI", "change how well it does the job?"
    b = []
    for line, y, base in ((q1, 230, 0), (q2, 330, len(q1.split()))):
        spans = "".join(f'<tspan class="s6-w" id="s6-w{base + k}" opacity="0">{esc(w)}{" " if k < len(line.split()) - 1 else ""}</tspan>'
                        for k, w in enumerate(line.split()))
        b.append(f'<text x="960" y="{y}" font-family="{esc(SERIF)}" font-size="80" fill="{INK}" text-anchor="middle" style="white-space:pre">{spans}</text>')
    for side, cx, fmt, color, corner in (("a", 740, "GGUF", GGUF, 170), ("b", 1180, "MLX", MLX, 1750)):
        b.append(agent(f"s6-ag{side}", cx, 520, color))
        b.append(f'<g id="s6-{side}w" opacity="0">' + sc_svg(f"s6-{side}", sc_geom(corner, 178, 120, 78), sw=4) + "</g>")
        b.append(tag_g(f"s6-t{side}", cx, 720, fmt, 150, 52, 28))
    t0 = S + 0.1
    for side, cx, corner in (("a", 740, 170), ("b", 1180, 1750)):
        f.fade_in(f"#s6-{side}w", t0, 0.25)
        f.suitcase_to(f"s6-{side}", sc_geom(cx, 720, 300, 150), t0, 0.95)
        f.fromTo(f"#s6-t{side}", {"opacity": 0, "x": corner - cx, "y": 102 - 720, "scale": 110 / 150, "transformOrigin": "50% 50%"},
                 {"opacity": 1, "x": 0, "y": 0, "scale": 1, "duration": 0.95, "ease": "power3.inOut"}, t0)
    f.sound("rise", t0, 0.7)
    t = t0 + 1.05
    for side in "ab":
        f.fromTo(f"#s6-ag{side}", {"opacity": 0, "y": 190}, {"opacity": 1, "y": 0, "duration": 0.8, "ease": "power3.out"}, t)
    f.sound("open", t, 0.9)
    words = (q1 + " " + q2).split()
    sent = f.v["lines"][i]["sentences"][-1]["text"]
    pos = 0
    for k, w in enumerate(words):
        pos = sent.find(w, pos)
        tw = f.cue(i, sent[pos:])          # the rest of the sentence from this word: starts at this word
        pos += len(w)
        f.fromTo(f"#s6-w{k}", {"opacity": 0}, {"opacity": 1, "duration": 0.35, "ease": "power1.out"}, tw - 0.05)
    f.sound("glow", f.cue(i, "Does"), 0.6)
    return "".join(b)


def pills(prefix, labels, y, fill, color):
    widths = [len(s) * 13.6 + 30 for s in labels]
    gap = 12
    x = 960 - (sum(widths) + gap * (len(widths) - 1)) / 2
    out = []
    for k, (s, w) in enumerate(zip(labels, widths)):
        out.append(g(f"{prefix}{k}", f'<rect x="{r2(x)}" y="{y}" width="{r2(w)}" height="40" rx="20" fill="{fill}"/>'
                     + text(r2(x + w / 2), y + 28, s, 22, MONO, color, "middle", 500), f'class="{prefix}" data-layout-ignore opacity="0"'))
        x += w + gap
    return "".join(out)


def scene7(f):
    i, S = 6, f.S[6]
    b = [g("s7-head", text(960, 92, "One model family, three sizes · Qwen3.5", 28, SANS, MUTED, "middle"), 'opacity="0"')]
    for k, size in enumerate(("2B", "4B", "9B")):
        x = 640 + k * 230
        b.append(g(f"s7-size{k}", f'<rect x="{x}" y="118" width="180" height="100" rx="12" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + text(x + 90, 186, size, 54, SERIF, INK, "middle"), 'opacity="0"'))
    b.append(pills("s7-pg", GGUF_RECIPES, 252, GGUF, "#ffffff"))
    b.append(pills("s7-pm", MLX_RECIPES, 304, MLX, INK))
    exams = [("Using tools", "BFCL", "call the right tool, or none", "using tools", 230),
             ("Helping customers", "τ²-bench", "a simulated customer, start to end", "helping customers", 350),
             ("Remembering details", "StateCarry", "the latest details in long chats", "remembering details", 395)]
    for k, (title, name, sub, _, tw) in enumerate(exams):
        x = 170 + k * 540
        b.append(g(f"s7-exam{k}", f'<rect x="{x}" y="440" width="500" height="330" rx="14" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                   + kicker(x + 36, 500, f"Exam {k + 1}") + text(x + 36, 580, title, 44, SERIF, INK, "start", 400, f'id="s7-title{k}"')
                   + f'<line id="s7-ul{k}" data-fit="s7-title{k}" x1="{x + 36}" y1="600" x2="{x + 36 + tw}" y2="600" stroke="{INK}" stroke-width="3"/>'
                   + text(x + 36, 650, name, 30, MONO, MUTED) + text(x + 36, 726, sub, 28, SANS, MUTED), 'opacity="0"'))
    f.appear("#s7-head", f.cue(i, "one model family") - 0.1, 0.5, 10)
    c = f.cue(i, "in three sizes")
    for k in range(3):
        f.appear(f"#s7-size{k}", c + k * 0.12, 0.5, 30)
        f.sound("land", c + k * 0.12 + 0.2, 0.45)
    c = f.cue(i, "packed more than a dozen ways")
    f.fromTo(".s7-pg", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0, "duration": 0.35, "ease": "power2.out", "stagger": 0.045}, c)
    f.fromTo(".s7-pm", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0, "duration": 0.35, "ease": "power2.out", "stagger": 0.045}, c + 0.12)
    f.sound("rise", c, 0.8)
    c = f.cue(i, "on three exams")
    for k in range(3):
        f.appear(f"#s7-exam{k}", c + k * 0.15, 0.55, 50)
        f.sound("pop", c + k * 0.15, 0.5)
    for k, ex in enumerate(exams):
        t = f.cue(i, ex[3])
        f.draw(f"#s7-ul{k}", t, 0.45, "power2.out")
        f.sound("tap", t + 0.05, 0.9)
    return "".join(b)


def scene8(f):
    i, S = 7, f.S[7]
    hashes = ["b78e3d5e49d5", "9b0f8e33e0b3", "2f7df62f9ec4"]
    b = [g("s8-page", f'<rect x="196" y="170" width="300" height="120" rx="6" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + text(220, 214, "Our rules", 32, SERIF, INK)
           + "".join(f'<line x1="220" y1="{238 + k * 22}" x2="470" y2="{238 + k * 22}" stroke="{LINE}" stroke-width="4"/>' for k in range(2)),
           'opacity="0"'),
         f'<rect id="s8-env" x="140" y="230" width="540" height="350" rx="12" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>',
         f'<path id="s8-flap" d="M140 242 L410 430 L680 242" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>',
         g("s8-stamp", f'<g transform="rotate(-8 410 500)"><rect x="196" y="458" width="428" height="84" rx="10" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
           + text(410, 512, "FROZEN · 5 DEC 2026", 30, SANS, INK, "middle", 700, 'letter-spacing="3"') + "</g>", 'opacity="0"')]
    for k, h in enumerate(hashes):
        x = 790 + k * 360
        b.append(g(f"s8-r{k}", f'<rect x="{x}" y="250" width="300" height="180" rx="10" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + kicker(x + 28, 300, f"Run {k + 1}") + ttext(f"s8-h{k}", x + 28, 370, h, 32, MONO, INK), 'opacity="0"'))

    for k in range(2):
        lx = 790 + k * 360 + 330
        b.append(g(f"s8-link{k}", f'<ellipse cx="{lx - 12}" cy="340" rx="26" ry="14" fill="none" stroke="{INK}" stroke-width="4"/>'
                   f'<ellipse cx="{lx + 12}" cy="340" rx="26" ry="14" fill="none" stroke="{INK}" stroke-width="4"/>', 'opacity="0"'))
    b.append(g("s8-mag", f'<circle cx="1250" cy="360" r="58" fill="{PANEL}" fill-opacity="0.12" stroke="{INK}" stroke-width="5"/>'
               f'<line x1="1291" y1="401" x2="1336" y2="446" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>', 'opacity="0"'))
    b.append(g("s8-code", f'<rect x="790" y="560" width="1020" height="90" rx="12" fill="{CODE}" stroke="{LINE}" stroke-width="2"/>'
               + ttext("s8-cmd", 830, 618, "$ formatparity verify", 38, MONO, INK)
               + f'<rect id="s8-caret" x="830" y="586" width="18" height="40" fill="{INK}" opacity="0"/>', 'opacity="0"'))
    f.draw("#s8-env", S + 0.15, 0.7)
    f.draw("#s8-flap", S + 0.45, 0.5)
    f.fromTo("#s8-page", {"opacity": 0, "y": -130}, {"opacity": 1, "y": -130, "duration": 0.4}, S + 0.3)
    f.to("#s8-page", {"y": 0, "duration": 0.65, "ease": "power2.inOut"}, f.cue(i, "rules down"))
    f.sound("fold", f.cue(i, "rules down") + 0.1, 0.7)
    c = f.cue(i, "before the main tests began")
    f.fromTo("#s8-stamp", {"opacity": 0, "scale": 1.35, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.32, "ease": "power3.out"}, c)
    f.sound("drop", c + 0.28, 1.0)
    c = f.cue(i, "every run is sealed")
    for k, h in enumerate(hashes):
        t = c + k * 0.32
        f.appear(f"#s8-r{k}", t, 0.45, 18)
        f.type(f"#s8-h{k}", t + 0.15, h, 40, None, keys=False)
        f.sound("tick", t + 0.15, 0.6)
        if k:
            f.pop(f"#s8-link{k - 1}", t + 0.1, 0.35, 0.6)
    c = f.cue(i, "anyone can check")
    f.fromTo("#s8-mag", {"opacity": 0, "x": -470}, {"opacity": 1, "x": -470, "duration": 0.25}, c - 0.1)
    f.to("#s8-mag", {"x": 470, "duration": 1.9, "ease": "power1.inOut"}, c + 0.15)
    f.to("#s8-mag", {"opacity": 0, "duration": 0.3}, c + 2.0)
    f.sound("drag", c + 0.1, 0.8)
    t = f.cue(i, "check our work")
    f.appear("#s8-code", t, 0.4, 12)
    f.set("#s8-caret", {"opacity": 1}, t + 0.3)
    end = f.type("#s8-cmd", t + 0.35, "$ formatparity verify", 20, "#s8-caret")
    for k in range(3):
        f.set("#s8-caret", {"opacity": 0}, end + 0.3 + k * 0.9)
        f.set("#s8-caret", {"opacity": 1}, end + 0.75 + k * 0.9)
    return "".join(b)


def scene9(f):
    i, S = 8, f.S[8]
    cols = ["2B model", "4B model", "9B model"]
    b = ['<g id="s9-table">', g("s9-title", text(960, 258, "Which file should I use on my Mac?", 64, SERIF, INK, "middle"), 'opacity="0"'),
         g("s9-panel", f'<rect x="360" y="328" width="1200" height="330" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
           + "".join(text(760 + j * 280, 386, c, 28, SANS, MUTED, "middle", 600) for j, c in enumerate(cols))
           + f'<line x1="360" y1="418" x2="1560" y2="418" stroke="{LINE}" stroke-width="2"/>', 'opacity="0"')]
    for k, fmt in enumerate(("GGUF", "MLX")):
        y = 498 + k * 110
        b.append(tag_g(f"s9-tag{k}", 480, y, fmt, 160, 54, 28))
        for j in range(3):
            b.append(f'<rect class="s9-bar" x="{660 + j * 280}" y="{y - 16}" width="200" height="32" rx="16" fill="{BAND}" opacity="0"/>')
    b.append(g("s9-stamp", f'<g transform="rotate(-6 960 553)"><rect x="700" y="507" width="520" height="92" rx="12" fill="{BG}" stroke="{INK}" stroke-width="5"/>'
               + text(960, 567, "RESULTS COMING", 40, SANS, INK, "middle", 700, 'letter-spacing="6"') + "</g>", 'opacity="0"'))
    b.append("</g>")
    b.append(g("s9-logo", text(960, 470, "Format Parity", 150, SERIF, INK, "middle"), 'opacity="0"'))
    b.append(g("s9-tagline", text(960, 560, "Same weights. Same bits. Different agent?", 48, SERIF, MUTED, "middle", 400, 'font-style="italic"'), 'opacity="0"'))
    b.append(f'<line id="s9-rule" x1="760" y1="620" x2="1160" y2="620" stroke="{RULE}" stroke-width="2"/>')
    b.append(tag_g("s9-ta", 860, 700, "GGUF", 160, 54, 28) + tag_g("s9-tb", 1060, 700, "MLX", 160, 54, 28))
    b.append(g("s9-cta", kicker(960, 810, "Follow the study", INK, "middle", 32), 'opacity="0"'))
    b.append(credit("s9-credit", 960, 864))
    f.appear("#s9-title", S + 0.2, 0.55, 16)
    f.appear("#s9-panel", S + 0.35, 0.55, 24)
    f.pop("#s9-tag0", S + 0.6, 0.4, 0.8)
    f.pop("#s9-tag1", S + 0.6, 0.4, 0.8)
    f.fromTo(".s9-bar", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"},
             {"opacity": 1, "scaleX": 1, "duration": 0.45, "ease": "power2.out", "stagger": 0.06}, S + 0.75)
    c = f.cue(i, "you will know which file")
    f.fromTo("#s9-stamp", {"opacity": 0, "scale": 1.3, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.32, "ease": "power3.out"}, c)
    f.sound("drop", c + 0.28, 1.0)
    c = f.cue(i, "This is Format Parity")
    f.to("#s9-table", {"opacity": 0, "y": -30, "duration": 0.5, "ease": "power2.in"}, c - 0.35)
    f.appear("#s9-logo", c + 0.1, 0.8, 30)
    f.sound("logo", c + 0.1, 1.0)
    f.appear("#s9-tagline", c + 0.55, 0.6, 14)
    f.draw("#s9-rule", c + 0.85, 0.6)
    f.pop("#s9-ta", c + 1.0, 0.4, 0.8)
    f.pop("#s9-tb", c + 1.0, 0.4, 0.8)
    c = f.cue(i, "Follow along")
    f.appear("#s9-cta", c, 0.5, 10)
    f.fade_out("#wm", c + 0.35, 0.6)                 # the corner watermark hands over to the full credit
    f.appear("#s9-credit", c + 0.55, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9]
