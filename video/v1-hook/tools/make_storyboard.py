"""Generate video/v1-hook/storyboard.html: the static review sheet for the Format Parity hook (no scripts, no external assets).

Every frame is one inline SVG in a 1920x1080 coordinate space, so sizes match the build.
Usage: python3 -I make_storyboard.py <out.html>
"""
import html
import sys

BG, PANEL, INK, MUTED, FAINT, LINE, RULE = "#fbfaf7", "#ffffff", "#1c1e23", "#5b626d", "#8a9099", "#e4e0d7", "#cbc5b9"
GGUF, MLX, REF, BAND, CODE = "#1d6fd8", "#e8710a", "#6b7280", "#e5e7eb", "#f2efe8"
SERIF = "'Iowan Old Style', Charter, Georgia, serif"
SANS = "-apple-system, 'SF Pro Text', 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, monospace"


def esc(s):
    return html.escape(s, quote=True)


def text(x, y, s, size=34, fam=SANS, fill=INK, anchor="start", weight=400, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}" {extra}>{esc(s)}</text>')


def kicker(x, y, s, fill=MUTED, anchor="start"):
    return text(x, y, s.upper(), 24, SANS, fill, anchor, 600, 'letter-spacing="3"')


def pill(x, y, w, h, label, fill=PANEL, stroke=RULE, color=MUTED, size=24, fam=SANS, weight=600, ls='letter-spacing="2"'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            + text(x + w / 2, y + h / 2 + size * 0.36, label, size, fam, color, "middle", weight, ls))


def tag(cx, cy, fmt, w=170, h=60, size=32):
    fill, color = (GGUF, "#ffffff") if fmt == "GGUF" else (MLX, INK)
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{fill}"/>'
            + text(cx, cy + size * 0.36, fmt, size, SANS, color, "middle", 700, 'letter-spacing="2"'))


def suitcase(cx, cy, w, h, stroke=INK, sw=4, dash="", dots=False, fill=PANEL):
    x, y = cx - w / 2, cy - h / 2
    d = f' stroke-dasharray="{dash}"' if dash else ""
    hw, hh = w * 0.28, h * 0.16
    out = [f'<rect x="{x + (w - hw) / 2}" y="{y - hh}" width="{hw}" height="{hh + 8}" rx="{hh / 2}" fill="none" stroke="{stroke}" stroke-width="{sw}"{d}/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w, h) * 0.09}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>',
           f'<line x1="{x + w * 0.22}" y1="{y}" x2="{x + w * 0.22}" y2="{y + h}" stroke="{stroke}" stroke-width="{sw * 0.6}"{d}/>',
           f'<line x1="{x + w * 0.78}" y1="{y}" x2="{x + w * 0.78}" y2="{y + h}" stroke="{stroke}" stroke-width="{sw * 0.6}"{d}/>']
    if dots:  # the same AI inside: an identical dot pattern
        for i in range(4):
            for j in range(2):
                out.append(f'<circle cx="{x + w * (0.34 + i * 0.105)}" cy="{y + h * (0.36 + j * 0.3)}" r="{min(w, h) * 0.035}" fill="{FAINT}"/>')
    return "".join(out)


def caption(s):
    """Burned-in caption preview, inside the bottom 17% keep-out band."""
    w = min(1500, 60 + len(s) * 17.5)
    return (f'<line x1="0" y1="896" x2="1920" y2="896" stroke="{RULE}" stroke-width="2" stroke-dasharray="10 10"/>'
            f'<rect x="{960 - w / 2}" y="944" width="{w}" height="70" rx="10" fill="{INK}" opacity="0.86"/>'
            + text(960, 990, s, 32, SANS, "#ffffff", "middle"))


def svg(body):
    return f'<svg viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" role="img">{body}</svg>'


# ---------------------------------------------------------------- frames
def f1():
    b = []
    b.append(f'<rect x="660" y="190" width="600" height="390" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<rect x="684" y="214" width="552" height="342" rx="6" fill="{BG}" stroke="{LINE}" stroke-width="2"/>')
    b.append(f'<path d="M600 580 L1320 580 L1380 626 Q1384 640 1366 640 L554 640 Q536 640 540 626 Z" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<line x1="900" y1="604" x2="1020" y2="604" stroke="{RULE}" stroke-width="4" stroke-linecap="round"/>')
    b.append(f'<rect x="740" y="330" width="440" height="84" rx="22" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>')
    b.append(text(774, 384, "How can I help?", 36, SANS, INK))
    b.append(f'<line x1="1046" y1="352" x2="1046" y2="394" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<path d="M1480 230 a46 46 0 0 1 82 -34 a58 58 0 0 1 108 22 a40 40 0 0 1 4 80 h-188 a36 36 0 0 1 -6 -68 Z" fill="none" stroke="{FAINT}" stroke-width="4"/>')
    b.append(f'<line x1="1450" y1="330" x2="1710" y2="160" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    chips = [("ON YOUR LAPTOP", 300), ("NO CLOUD", 210), ("NO MONTHLY BILL", 330)]
    x = 960 - (sum(w for _, w in chips) + 24 * 2) / 2
    for label, w in chips:
        b.append(pill(x, 700, w, 58, label))
        x += w + 24
    b.append(caption("Your laptop can now run its own AI assistant."))
    return svg("".join(b))


def f2():
    b = [kicker(140, 130, "The AI's numbers · billions of them")]
    b.append(text(140, 196, "0.71834291  →  0.72", 36, MONO, MUTED))
    b.append(text(140, 246, "-0.03921174  →  -0.04", 36, MONO, MUTED))
    b.append(suitcase(980, 430, 680, 420, stroke=RULE, sw=3, dash="14 12", fill="none"))
    b.append(suitcase(980, 470, 342, 212))
    b.append(text(980, 760, "16 bits  →  about 5 bits per number", 40, MONO, INK, "middle"))
    b.append(caption("Its numbers are rounded, like packing a big suitcase into a carry-on."))
    return svg("".join(b))


def f3():
    b = []
    b.append(f'<path d="M960 560 L900 668 L1020 668 Z" fill="{PANEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    b.append(f'<line x1="820" y1="668" x2="1100" y2="668" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<line x1="440" y1="560" x2="1480" y2="560" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    for cx, fmt in ((640, "GGUF"), (1280, "MLX")):
        b.append(suitcase(cx, 452, 320, 210, dots=True))
        b.append(tag(cx, 322, fmt))
        b.append(text(cx, 740, "about 5 bits per number", 28, MONO, MUTED, "middle"))
    b.append(caption("Same AI inside. About the same size."))
    return svg("".join(b))


def mini_suitcase(cx, cy, fmt):
    return suitcase(cx, cy + 14, 120, 78, sw=3) + tag(cx, cy - 62, fmt, 110, 40, 22)


def f4():
    b = [mini_suitcase(170, 150, "GGUF"), mini_suitcase(1750, 150, "MLX")]
    b.append(f'<rect x="700" y="170" width="520" height="90" rx="24" fill="{PANEL}" stroke="{RULE}" stroke-width="3" stroke-dasharray="12 10"/>')
    b.append(text(960, 228, "Hi! How can I help?", 36, SANS, MUTED, "middle"))
    cards = [("Look things up", "search"), ("Fill in forms", "form"), ("Book the flight", "ticket")]
    for i, (label, icon) in enumerate(cards):
        x = 270 + i * 480
        b.append(f'<rect x="{x}" y="380" width="420" height="320" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>')
        cx, cy = x + 210, 500
        if icon == "search":
            b.append(f'<circle cx="{cx - 12}" cy="{cy - 12}" r="44" fill="none" stroke="{INK}" stroke-width="5"/>'
                     f'<line x1="{cx + 20}" y1="{cy + 20}" x2="{cx + 58}" y2="{cy + 58}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
        elif icon == "form":
            b.append(f'<rect x="{cx - 56}" y="{cy - 64}" width="112" height="128" rx="8" fill="none" stroke="{INK}" stroke-width="5"/>')
            for k in range(3):
                b.append(f'<line x1="{cx - 34}" y1="{cy - 30 + k * 30}" x2="{cx + 34}" y2="{cy - 30 + k * 30}" stroke="{INK}" stroke-width="4"/>')
        else:
            b.append(f'<path d="M{cx - 90} {cy - 46} h180 v30 a16 16 0 0 0 0 32 v30 h-180 v-30 a16 16 0 0 0 0 -32 Z" fill="none" stroke="{INK}" stroke-width="5"/>'
                     f'<line x1="{cx + 30}" y1="{cy - 40}" x2="{cx + 30}" y2="{cy + 40}" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>')
        b.append(text(cx, 640, label, 36, SANS, INK, "middle", 500))
        b.append(f'<line x1="{cx - 120}" y1="664" x2="{cx + 120}" y2="664" stroke="{INK}" stroke-width="3"/>')
    b.append(caption("It acts: it looks things up, fills in forms, books the flight."))
    return svg("".join(b))


def flight_card(x, flight, time, price, dim=False):
    op = ' opacity="0.45"' if dim else ""
    return (f'<g{op}><rect x="{x}" y="330" width="520" height="200" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
            + text(x + 36, 412, flight, 48, MONO, INK, "start", 700) + text(x + 36, 470, time, 30, SANS, MUTED)
            + text(x + 484, 450, price, 64, SERIF, INK, "end") + "</g>")


def f5():
    b = ['<g transform="translate(0,56)">', kicker(140, 132, "A real test")]
    b.append(f'<rect x="140" y="160" width="1640" height="96" rx="22" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>')
    b.append(text(180, 220, "Find the cheapest BOM->DXB flight on 2027-02-01 and add it to my calendar.", 34, SANS, INK))
    b.append(flight_card(140, "EK501", "04:30", "$212"))
    b.append(flight_card(720, "AI983", "09:10", "$189", dim=True))
    b.append(pill(870, 552, 220, 50, "CHEAPEST", size=22))
    b.append(f'<rect x="1320" y="330" width="460" height="250" rx="14" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<line x1="1320" y1="390" x2="1780" y2="390" stroke="{LINE}" stroke-width="2"/>')
    b.append(kicker(1350, 372, "Calendar"))
    b.append(text(1350, 466, "Flight EK501", 48, SERIF, INK))
    b.append(text(1350, 522, "1 Feb 2027, 04:30", 32, SANS, MUTED))
    b.append(f'<path d="M400 330 C400 272 1550 272 1550 330" fill="none" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<circle cx="400" cy="330" r="7" fill="{INK}"/><circle cx="1550" cy="330" r="7" fill="{INK}"/>')
    b.append(text(140, 690, "Full-size model. GGUF and MLX made this same choice.", 30, SANS, MUTED))
    b.append("</g>")
    b.append(caption("The model booked the $212 one, not the $189."))
    return svg("".join(b))


def agent(cx, cy, color):
    return (f'<rect x="{cx - 64}" y="{cy - 64}" width="128" height="128" rx="30" fill="{PANEL}" stroke="{color}" stroke-width="6"/>'
            + "".join(f'<circle cx="{cx - 30}" cy="{cy - 28 + k * 28}" r="6" fill="{color}"/>'
                      f'<line x1="{cx - 12}" y1="{cy - 28 + k * 28}" x2="{cx + 36}" y2="{cy - 28 + k * 28}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
                      for k in range(3)))


def f6():
    b = [text(960, 230, "Does the way you pack the AI", 80, SERIF, INK, "middle"),
         text(960, 330, "change how well it does the job?", 80, SERIF, INK, "middle")]
    for cx, fmt, color in ((740, "GGUF", GGUF), (1180, "MLX", MLX)):
        b.append(agent(cx, 520, color))
        b.append(suitcase(cx, 720, 300, 150))
        b.append(tag(cx, 720, fmt, 150, 52, 28))
    b.append(text(960, 860, "held frame: nothing moves for about 3 s", 24, SANS, FAINT, "middle", 400, 'font-style="italic"'))
    return svg("".join(b))


GGUF_RECIPES = ["BF16", "Q8_0", "Q6_K", "Q5_K_M", "Q4_K_M", "Q4_K_M-imat", "IQ4_XS-imat", "Q3_K_M-imat"]
MLX_RECIPES = ["bf16", "8bit", "6bit", "5bit", "4bit-gs64", "4bit-gs32", "mixed_4_6", "dwq-4bit-gs32", "mxfp4", "3bit-gs64", "4bit-gs64-fp32head"]


def pill_row(labels, y, fill, color):
    widths = [len(s) * 13.6 + 30 for s in labels]
    gap = 12
    x = 960 - (sum(widths) + gap * (len(widths) - 1)) / 2
    out = []
    for s, w in zip(labels, widths):
        out.append(pill(x, y, w, 40, s, fill=fill, stroke=fill, color=color, size=22, fam=MONO, weight=500, ls=""))
        x += w + gap
    return "".join(out)


def f7():
    b = [text(960, 92, "One model family, three sizes · Qwen3.5", 28, SANS, MUTED, "middle")]
    for i, size in enumerate(("2B", "4B", "9B")):
        x = 640 + i * 230
        b.append(f'<rect x="{x}" y="118" width="180" height="100" rx="12" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>')
        b.append(text(x + 90, 186, size, 54, SERIF, INK, "middle"))
    b.append(pill_row(GGUF_RECIPES, 252, GGUF, "#ffffff"))
    b.append(pill_row(MLX_RECIPES, 304, MLX, INK))
    exams = [("Using tools", "BFCL", "call the right tool, or none"),
             ("Helping customers", "τ²-bench", "a simulated customer, start to end"),
             ("Remembering details", "StateCarry", "the latest details in long chats")]
    for i, (title, name, sub) in enumerate(exams):
        x = 170 + i * 540
        b.append(f'<rect x="{x}" y="440" width="500" height="330" rx="14" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>')
        b.append(kicker(x + 36, 500, f"Exam {i + 1}"))
        b.append(text(x + 36, 580, title, 44, SERIF, INK))
        b.append(text(x + 36, 640, name, 30, MONO, MUTED))
        b.append(text(x + 36, 720, sub, 27, SANS, MUTED))
    b.append(caption("…on three exams: using tools, helping customers, and remembering details in long chats."))
    return svg("".join(b))


def f8():
    b = []
    b.append(f'<rect x="140" y="230" width="540" height="350" rx="12" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<path d="M140 242 L410 430 L680 242" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    b.append(f'<rect x="196" y="170" width="300" height="120" rx="6" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>')
    b.append(text(220, 214, "Our rules", 32, SERIF, INK))
    for k in range(2):
        b.append(f'<line x1="220" y1="{238 + k * 22}" x2="470" y2="{238 + k * 22}" stroke="{LINE}" stroke-width="4"/>')
    b.append(f'<g transform="rotate(-8 410 500)"><rect x="196" y="458" width="428" height="84" rx="10" fill="none" stroke="{INK}" stroke-width="4"/>'
             + text(410, 512, "FROZEN · 5 DEC 2026", 30, SANS, INK, "middle", 700, 'letter-spacing="3"') + "</g>")
    hashes = ["b78e3d5e49d5", "9b0f8e33e0b3", "2f7df62f9ec4"]
    for i, h in enumerate(hashes):
        x = 790 + i * 360
        b.append(f'<rect x="{x}" y="250" width="300" height="180" rx="10" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>')
        b.append(kicker(x + 28, 300, f"Run {i + 1}"))
        b.append(text(x + 28, 370, h, 32, MONO, INK))
        if i < 2:
            lx = x + 330
            b.append(f'<ellipse cx="{lx - 12}" cy="340" rx="26" ry="14" fill="none" stroke="{INK}" stroke-width="4"/>'
                     f'<ellipse cx="{lx + 12}" cy="340" rx="26" ry="14" fill="none" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<circle cx="1250" cy="500" r="52" fill="none" stroke="{INK}" stroke-width="5"/>'
             f'<line x1="1287" y1="537" x2="1330" y2="580" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')
    b.append(f'<rect x="790" y="600" width="1020" height="90" rx="12" fill="{CODE}" stroke="{LINE}" stroke-width="2"/>')
    b.append(text(830, 658, "$ formatparity verify", 38, MONO, INK))
    b.append(f'<rect x="1222" y="626" width="18" height="40" fill="{INK}"/>')
    b.append(caption("And every run is sealed, so anyone can check our work."))
    return svg("".join(b))


def f9():
    b = ['<g transform="translate(0,48)">', text(960, 210, "Which file should I use on my Mac?", 64, SERIF, INK, "middle")]
    cols = ["2B model", "4B model", "9B model"]
    b.append(f'<rect x="360" y="280" width="1200" height="330" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>')
    for j, c in enumerate(cols):
        b.append(text(760 + j * 280, 338, c, 28, SANS, MUTED, "middle", 600))
    b.append(f'<line x1="360" y1="370" x2="1560" y2="370" stroke="{LINE}" stroke-width="2"/>')
    for i, fmt in enumerate(("GGUF", "MLX")):
        y = 450 + i * 110
        b.append(tag(480, y, fmt, 160, 54, 28))
        for j in range(3):
            b.append(f'<rect x="{660 + j * 280}" y="{y - 16}" width="200" height="32" rx="16" fill="{BAND}"/>')
    b.append(f'<g transform="rotate(-6 960 450)"><rect x="700" y="404" width="520" height="92" rx="12" fill="{BG}" stroke="{INK}" stroke-width="5"/>'
             + text(960, 464, "RESULTS COMING", 40, SANS, INK, "middle", 700, 'letter-spacing="6"') + "</g>")
    b.append("</g>")
    b.append(caption("Difference or no difference, you will know which file to trust on your Mac."))
    return svg("".join(b))


def end_card():
    b = [text(960, 470, "Format Parity", 150, SERIF, INK, "middle"),
         text(960, 560, "Same weights. Same bits. Different agent?", 48, SERIF, MUTED, "middle", 400, 'font-style="italic"'),
         f'<line x1="760" y1="620" x2="1160" y2="620" stroke="{RULE}" stroke-width="2"/>',
         text(960, 680, "FOLLOW THE STUDY", 30, SANS, INK, "middle", 600, 'letter-spacing="3"'),
         tag(860, 780, "GGUF", 150, 50, 26), tag(1060, 780, "MLX", 150, 50, 26)]
    return svg("".join(b))


def seam_map():
    seams = ["cut", "push-in", "slide-left", "slide-left", "slide-left", "slide-left", "slide-left", "slide-left", "slide-left"]
    b = [kicker(80, 110, "Seam map · direction: leftward")]
    for i, s in enumerate(seams):
        col, row = i % 5, i // 5
        x, y = 80 + col * 360, 200 + row * 330
        b.append(f'<rect x="{x}" y="{y}" width="250" height="141" rx="10" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>')
        b.append(text(x + 125, y + 92, f"F{i + 1}", 56, SERIF, INK, "middle"))
        b.append(text(x + 125, y + 190, f"in: {s}", 28, MONO, MUTED, "middle"))
        if col < 4 and i < len(seams) - 1:
            b.append(f'<path d="M{x + 270} {y + 70} h70 m-16 -12 l16 12 l-16 12" fill="none" stroke="{INK}" stroke-width="4"/>')
    b.append(text(80, 1000, "Every frame starts moving within 0.2 s. One camera push per frame at most.", 30, SANS, MUTED))
    return svg("".join(b))


def tokens():
    sw = [("Paper", BG), ("Panel", PANEL), ("Ink", INK), ("Muted", MUTED), ("Rule", RULE),
          ("GGUF", GGUF), ("MLX", MLX), ("Reference", REF), ("Noise band", BAND)]
    b = [kicker(80, 100, "Tokens · from site/publication/assets/style.css")]
    for i, (name, hexv) in enumerate(sw):
        col, row = i % 3, i // 3
        x, y = 80 + col * 600, 140 + row * 130
        b.append(f'<rect x="{x}" y="{y}" width="96" height="96" rx="12" fill="{hexv}" stroke="{RULE}" stroke-width="2"/>')
        b.append(text(x + 120, y + 44, name, 32, SANS, INK, "start", 600))
        b.append(text(x + 120, y + 84, hexv, 28, MONO, MUTED))
    b.append(text(80, 610, "Display · Iowan Old Style", 52, SERIF, INK))
    b.append(text(80, 670, "Body · SF Pro, the system sans", 34, SANS, INK))
    b.append(text(80, 720, "Numbers · SF Mono 0.71834291", 32, MONO, INK))
    b.append(kicker(80, 800, "Bans"))
    bans = ["no robot faces or glowing brains", "no padlocks or blockchain art", "no logos, no stock footage",
            "no hint of a winner: equal size and height", "no red or green on a format", "no slideshow, no screensaver motion"]
    for i, s in enumerate(bans):
        b.append(text(80 + (i % 2) * 900, 856 + (i // 2) * 52, "×  " + s, 30, SANS, MUTED))
    return svg("".join(b))


# ---------------------------------------------------------------- page
FRAMES = [
    ("01", "Your laptop, your AI", "0:00–0:07", f1, "cut",
     "Opens on a promise.", "The laptop rises first; the cloud is struck on \"No cloud\"; the chips stagger in on \"No monthly bill\". Ends with a push into the screen."),
    ("02", "The squeeze", "0:07–0:16", f2, "push-in",
     "Numbers round, then become a suitcase.", "A panel of long decimals ripples into short ones on \"rounded\", morphs into a suitcase, and folds to a carry-on. The spine begins here."),
    ("03", "Two ways to pack", "0:16–0:26", f3, "slide-left",
     "The carry-on splits in two.", "Tags pop on the spoken names; both turn translucent to show the same inside; they settle level on a balance. Never one bigger or higher."),
    ("04", "An agent acts", "0:26–0:37", f4, "slide-left",
     "From chat to action.", "The suitcases ride small in the corners. The chat bubble opens; three tool cards deal left to right and light as each action is named."),
    ("05", "One slip", "0:37–0:49", f5, "slide-left",
     "A real test, verbatim.", "The request types; two results deal in; \"cheapest\" pins to AI983; the calendar card for EK501 lands with a soft low tone. Neutral colours: both formats did this."),
    ("06", "The question", "0:49–0:58", f6, "slide-left",
     "The held frame.", "The suitcases return to centre and open into two agents; the question builds word by word, then nothing moves. Burned captions hide while the line is on screen."),
    ("07", "How we test", "0:58–1:11", f7, "slide-left",
     "Scale without results.", "Three size cards rise; the 19 real recipe names fan out on \"more than a dozen ways\"; then the three exam cards deal in. No scores, no bars."),
    ("08", "Sealed and checkable", "1:11–1:21", f8, "slide-left",
     "Rules in an envelope, runs in a chain.", "The stamp lands on \"before the main tests began\"; three real ledger hashes link up on \"sealed\"; a magnifier passes and the verify command types."),
    ("09", "Follow along", "1:21–1:31", f9, "slide-left",
     "The payoff, still sealed.", "The table's two rows are the two suitcase tags (callback). Gray bars, never blurred digits. Then the end card builds and holds 2.5 s."),
]

ACTS = [(0, "Act 1 · The promise and the catch", "0:00–0:26"),
        (3, "Act 2 · Why it matters", "0:26–0:58"),
        (6, "Act 3 · How we will answer it", "0:58–1:31")]

CSS = f"""
:root {{ color-scheme: light; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #f4f1ea; color: {INK}; font-family: {SANS}; }}
main {{ max-width: 1680px; margin: 0 auto; padding: 48px 40px 80px; }}
header h1 {{ font-family: {SERIF}; font-weight: 400; font-size: 44px; margin: 0 0 6px; }}
header .dek {{ color: {MUTED}; font-size: 19px; margin: 0 0 14px; max-width: 60em; }}
.tag {{ display: inline-block; font: 600 12px/1 {SANS}; letter-spacing: .12em; text-transform: uppercase; color: {MUTED};
        border: 1px solid {RULE}; border-radius: 999px; padding: 7px 12px; margin-right: 8px; background: {PANEL}; }}
.tag.v {{ background: {INK}; color: #fff; border-color: {INK}; }}
.decisions {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin: 28px 0 8px; }}
.decisions div {{ background: {PANEL}; border: 1px solid {LINE}; border-radius: 10px; padding: 14px 16px; font-size: 15px; line-height: 1.45; }}
.decisions b {{ display: block; font: 600 11px/1.2 {SANS}; letter-spacing: .12em; text-transform: uppercase; color: {MUTED}; margin-bottom: 6px; }}
.act {{ display: flex; justify-content: space-between; align-items: baseline; border-top: 2px solid {INK};
        margin: 40px 0 16px; padding-top: 10px; font: 600 13px/1 {SANS}; letter-spacing: .12em; text-transform: uppercase; }}
.act span {{ color: {MUTED}; font-family: {MONO}; letter-spacing: 0; text-transform: none; font-weight: 400; }}
.grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 26px; }}
figure {{ margin: 0; }}
.frame {{ aspect-ratio: 16 / 9; container-type: inline-size; background: {BG}; border: 1px solid {LINE}; border-radius: 8px; overflow: hidden; }}
.frame svg {{ display: block; width: 100%; height: 100%; }}
.label {{ display: flex; justify-content: space-between; margin-top: 10px; font: 600 12px/1.3 {SANS}; letter-spacing: .1em; text-transform: uppercase; }}
.label span:last-child {{ font-family: {MONO}; font-weight: 400; letter-spacing: 0; text-transform: none; color: {MUTED}; }}
.note {{ font-size: 14px; line-height: 1.5; color: #33373e; margin: 6px 0 8px; }}
.vo {{ font-family: {SERIF}; font-size: 15px; line-height: 1.45; color: {MUTED}; font-style: italic; margin: 0 0 8px; }}
.chip {{ display: inline-block; font: 12px/1 {MONO}; color: {MUTED}; border: 1px solid {RULE}; border-radius: 999px; padding: 5px 9px; background: {PANEL}; margin-right: 6px; }}
footer {{ margin-top: 48px; color: {MUTED}; font-size: 14px; line-height: 1.6; border-top: 1px solid {RULE}; padding-top: 16px; }}
"""


def read_vo(script_path):
    lines = [l[4:].rstrip("\n") for l in open(script_path, encoding="utf-8") if l.startswith("    ")]
    assert len(lines) == 9, len(lines)
    return lines


def claims_for(storyboard_path):
    import re
    text_ = open(storyboard_path, encoding="utf-8").read()
    return re.findall(r"^- claims: (.+)$", text_, re.M)


def page(script_path, storyboard_path):
    vo = read_vo(script_path)
    claims = claims_for(storyboard_path)
    assert len(claims) == 9, claims
    out = [f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'>"
           f"<title>Format Parity V1 hook · storyboard v1</title><style>{CSS}</style></head><body><main>"]
    out.append("<header><h1>Same AI. Packed two ways.</h1>"
               "<p class='dek'>Format Parity video 1, the hook: one question, asked plainly, with no result shown or hinted. "
               "Review the layout, the words on screen and the order; motion and sound are described under each frame.</p>"
               "<span class='tag v'>Storyboard v1</span><span class='tag'>1920×1080</span><span class='tag'>91 s</span>"
               "<span class='tag'>9 frames</span><span class='tag'>Voiceover · music</span><span class='tag'>2026-12-11</span></header>")
    out.append("<section class='decisions'>"
               "<div><b>Message</b>The same AI, packed two ways, might not do the same job, and we are checking.</div>"
               "<div><b>Spine</b>The suitcase: one in F2, two tagged in F3, small in F4, open into agents in F6, the table rows in F9.</div>"
               "<div><b>Held frame</b>F6: the question builds, then nothing moves for about 3 s.</div>"
               "<div><b>Truth</b>F5 is the real 2026-12-01 parity check, verbatim; F8 shows real ledger hashes. Every fact has a row in claims-register.csv.</div>"
               "</section>")
    for i, (num, name, span, fn, seam, lead, note) in enumerate(FRAMES):
        for start, title, tspan in ACTS:
            if i == start:
                if i:
                    out.append("</div>")
                out.append(f"<div class='act'>{esc(title)}<span>{tspan}</span></div><div class='grid'>")
        out.append(f"<figure><div class='frame' id='frame-{num}'>{fn()}</div>"
                   f"<div class='label'><span>{num} · {esc(name)}</span><span>frame-{num} · {span}</span></div>"
                   f"<p class='note'><b>{esc(lead)}</b> {esc(note)}</p>"
                   f"<p class='vo'>“{esc(vo[i])}”</p>"
                   f"<span class='chip'>in: {esc(seam)}</span><span class='chip'>claims: {esc(claims[i])}</span></figure>")
    out.append("</div>")
    out.append("<div class='act'>Reference<span>end card · seams · tokens</span></div><div class='grid'>")
    out.append(f"<figure><div class='frame' id='end-card'>{end_card()}</div><div class='label'><span>End card</span><span>F9 · 1:28–1:31</span></div>"
               "<p class='note'><b>Holds 2.5 s.</b> Lockup in the serif; the README's tagline; the repo link in small mono. Both tags, equal size.</p></figure>")
    out.append(f"<figure><div class='frame' id='seam-map'>{seam_map()}</div><div class='label'><span>Seam map</span><span>all frames</span></div>"
               "<p class='note'><b>One direction.</b> The next frame always enters from the right, except the push into the laptop screen.</p></figure>")
    out.append(f"<figure><div class='frame' id='tokens'>{tokens()}</div><div class='label'><span>Tokens</span><span>brand.md</span></div>"
               "<p class='note'><b>Two hues, everything else quiet.</b> Orange is never text; the MLX tag uses ink, the GGUF tag white.</p></figure>")
    out.append("</div><footer>Source files: <code>video/v1-hook/STORYBOARD.md</code> (frames), <code>SCRIPT.md</code> (locked narration), "
               "<code>../claims-register.csv</code> (facts), <code>../brand.md</code> (look). Dashed line in each frame: the caption keep-out (bottom 17%). "
               "Narration and claim ids are read from SCRIPT.md and STORYBOARD.md by <code>tools/make_storyboard.py</code>; change those files or the script and rebuild, rather than editing this page.</footer></main></body></html>")
    return "".join(out)


if __name__ == "__main__":
    out_path = sys.argv[1]
    base = out_path.rsplit("/", 1)[0]
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(page(f"{base}/SCRIPT.md", f"{base}/STORYBOARD.md"))
    print("wrote", out_path)
