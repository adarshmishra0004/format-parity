"""E8, "Calling our shot": seven scenes, one per narration line in SCRIPT.md.

Built by the kit:  python3 -I kit/make.py e8-calling-our-shot video   (or any other step; see kit/make.py)
The key picture (plan doc, E8): envelope and date; receipts chained; formatparity verify passing (scene 6, held).
Facts: the freeze date and tag are the real ones (prereg-v1, 5 December 2026, on the public repository). The three
dated notes are the real deviation-log entries, shortened. The receipt fingerprints are labelled examples. The terminal
shows the real names of verify's five checks as it prints them when every check passes (without --deep), labelled as an
example of a pass. Nothing here says the ledger or the newer notes are public.
"""
from filmkit import g, r2, text, ttext, words_text, say_words
from series import (CODE, FAINT, INK, MUTED, PANEL, RULE, SANS, SERIF, MONO, arrow, check_mark, code_chip, end_card,
                    end_card_svg, kicker, label_box, tw)

TITLE = "Format Parity · Terms made simple · E8 · Calling our shot"

LEAD = [0.7, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6]
TAIL = [1.4, 1.6, 1.6, 1.6, 1.8, 2.8, 4.6]             # scene 6 holds; scene 7 is the end card
SEAM = ["cut", "slide", "slide", "slide", "slide", "fade", "slide"]
HOLD = {5}
NO_CAPTION = {(0, 0), (5, 1)}
DISPLAY = [("the fifth of December, twenty twenty-six", "5 December 2026")]

TERM_BG, TERM_TX, TERM_MUTED = INK, "#ffffff", "#c9ccd3"


def envelope(x, y, w=300, h=190, sw=5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{PANEL}" stroke="{INK}" stroke-width="{sw}"/>'
            f'<path d="M{x} {y + 4} L{x + w / 2} {y + h * 0.52} L{x + w} {y + 4}" fill="none" stroke="{INK}" '
            f'stroke-width="{sw}" stroke-linejoin="round"/>')


def seal(cx, cy, r=30):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 9}" fill="none" stroke="#ffffff" stroke-width="2.5"/>')


def stamp(pid, cx, cy, w, h, lines, angle=-7, hidden=True):
    """A rubber stamp: an ink frame with its lines of text, turned a little."""
    body = f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="8" fill="{PANEL}" stroke="{INK}" stroke-width="4"/>'
    n = len(lines)
    for k, (s, size, weight, fam) in enumerate(lines):
        y = cy + (k - (n - 1) / 2) * (size + 12) + size * 0.36
        body += text(cx, r2(y), s, size, fam, INK, "middle", weight)
    return g(pid, body, f'transform="rotate({angle} {cx} {cy})"' + (' opacity="0"' if hidden else ""))


# ---------------------------------------------------------------- 1 · calling our shot
def scene1(f):
    i, S = 0, f.S[0]
    h = "Calling our shot."
    paper = (f'<rect x="420" y="360" width="250" height="300" rx="10" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
             + text(545, 418, "My prediction", 30, SERIF, INK, "middle")
             + "".join(f'<line x1="452" y1="{y}" x2="{638 - (k % 2) * 50}" y2="{y}" stroke="{RULE}" stroke-width="10" stroke-linecap="round"/>'
                       for k, y in enumerate((470, 510, 550, 590, 625))))
    b = [g("s1-kicker", kicker(960, 150, "Terms made simple · Episode 8", MUTED, "middle"), 'opacity="0"'),
         words_text("s1-h", 960, 262, h, 84, SERIF, INK),
         f'<line id="s1-rule" x1="800" y1="310" x2="1120" y2="310" stroke="{RULE}" stroke-width="2"/>',
         g("s1-ex", kicker(420, 345, "Example", MUTED), 'opacity="0"'),
         g("s1-paper", paper, 'opacity="0"'),
         g("s1-ar", arrow(700, 510, 790, 510), 'opacity="0"'),
         g("s1-env", envelope(810, 410, 320, 200), 'opacity="0"'),
         g("s1-seal", seal(970, 516), 'opacity="0"'),
         stamp("s1-date", 1110, 600, 150, 54, [("DATED", 28, 700, SANS)]),
         g("s1-time", f'<line x1="810" y1="740" x2="1560" y2="740" stroke="{INK}" stroke-width="3"/>'
           f'<circle cx="970" cy="740" r="10" fill="{INK}"/><circle id="s1-fw" cx="1480" cy="740" r="10" fill="{INK}"/>'
           + text(970, 800, "Sealed", 30, SANS, INK, "middle", 600)
           + text(1480, 800, "Final whistle", 30, SANS, INK, "middle", 600), 'opacity="0"')]
    f.appear("#s1-kicker", S + 0.1, 0.5, 12)
    f.sound("rise", S + 0.05, 0.6)
    say_words(f, i, 0, "s1-h", h)
    c = f.cue(i, "write down your prediction")
    f.draw("#s1-rule", c - 0.5, 0.5)
    f.fade_in("#s1-ex", c - 0.2, 0.35)
    f.appear("#s1-paper", c, 0.5, 18)
    f.sound("pop", c, 0.5)
    c = f.cue(i, "seal it in an envelope")
    f.fade_in("#s1-ar", c - 0.2, 0.3)
    f.appear("#s1-env", c, 0.5, 16)
    f.pop("#s1-seal", c + 0.45, 0.4, 0.5)
    f.sound("fold", c, 0.6)
    c = f.cue(i, "and date it")
    f.pop("#s1-date", c, 0.4, 1.4)
    f.sound("strike", c + 0.1, 0.55)
    c = f.cue(i, "Then nobody can say")
    f.fade_in("#s1-time", c, 0.5)
    f.sound("tick", c, 0.45)
    c = f.cue(i, "after the final whistle")
    f.fromTo("#s1-fw", {"scale": 1, "transformOrigin": "50% 50%"},
             {"scale": 1.8, "duration": 0.25, "yoyo": True, "repeat": 1, "ease": "power1.inOut"}, c + 0.2)
    f.sound("tap", c + 0.2, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 2 · the pre-registration
ITEMS = [("The questions", "the questions"), ("Our predictions", "our predictions"), ("The exams", "the exams"),
         ("How every score is counted", "exactly how every score")]


def scene2(f):
    i, S = 1, f.S[1]
    b = [g("s2-k", kicker(960, 140, "Before the main tests", MUTED, "middle"), 'opacity="0"'),
         g("s2-doc", f'<rect x="300" y="200" width="820" height="560" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
           + text(360, 282, "The study plan", 48, SERIF, INK)
           + f'<line x1="360" y1="314" x2="1060" y2="314" stroke="{RULE}" stroke-width="2"/>', 'opacity="0"')]
    for k, (s, _) in enumerate(ITEMS):
        y = 390 + k * 92
        b.append(g(f"s2-i{k}", check_mark(388, y, 22) + text(430, y + 12, s, 34, SANS, INK, "start", 500), 'opacity="0"'))
    b.append(stamp("s2-stamp", 1440, 330, 400, 150, [("FROZEN", 40, 700, SANS), ("5 December 2026", 32, 600, SANS)]))
    b.append(code_chip("s2-tag", 1250, 500, 380, "git tag prereg-v1", 30, MONO, h=70, weight=600))
    b.append(g("s2-name", kicker(1440, 620, "Its name", MUTED, "middle")
               + text(1440, 680, "Pre-registration", 44, SERIF, INK, "middle"), 'opacity="0"'))
    globe = (f'<circle cx="1310" cy="770" r="20" fill="none" stroke="{INK}" stroke-width="3"/>'
             f'<ellipse cx="1310" cy="770" rx="9" ry="20" fill="none" stroke="{INK}" stroke-width="2.5"/>'
             f'<line x1="1290" y1="770" x2="1330" y2="770" stroke="{INK}" stroke-width="2.5"/>')
    b.append(g("s2-pub", globe + text(1344, 781, "Public, on GitHub", 32, SANS, INK, "start", 600), 'opacity="0"'))

    f.appear("#s2-k", S + 0.35, 0.45, 10)
    c = f.cue(i, "we wrote down")
    f.appear("#s2-doc", c - 0.1, 0.5, 18)
    f.sound("rise", c, 0.45)
    for k, (_, phrase) in enumerate(ITEMS):
        t = f.cue(i, phrase)
        f.appear(f"#s2-i{k}", t, 0.4, 8)
        f.sound("tick", t, 0.5)
    c = f.cue(i, "Then we froze it")
    f.pop("#s2-stamp", c + 0.2, 0.45, 1.5)
    f.sound("strike", c + 0.3, 0.7)
    c = f.cue(i, "the fifth of December")
    f.appear("#s2-tag", c + 0.4, 0.45, 10)
    f.sound("pop", c + 0.4, 0.45)
    c = f.cue(i, "That's called a pre-registration")
    f.appear("#s2-name", c + 0.2, 0.5, 12)
    c = f.cue(i, "and it's public")
    f.appear("#s2-pub", c, 0.45, 10)
    f.sound("glow", c, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 3 · dated notes
NOTES = [("5 Dec 2026", ["Over-long chats", "count as failed"]),
         ("6 Dec 2026", ["Empty simulator", "replies are retried"]),
         ("7 Dec 2026", ["Two exams ran", "ahead of the third"]),
         ("12 Dec 2026", ["Our own checker", "was too strict"])]
FIELDS = [("What changed", "saying what changed"), ("Why", "why, and"), ("No score seen yet", "before or after the data")]
LAST_FIELD = "One score was seen"      # the 12 December note says so (PREREGISTRATION.md section 8)


def scene3(f):
    i, S = 2, f.S[2]
    b = [g("s3-k", kicker(960, 140, "Any change after the freeze: a dated note", MUTED, "middle"), 'opacity="0"'),
         g("s3-src", text(960, 200, "The study's four notes, shortened", 30, SANS, MUTED, "middle", 500), 'opacity="0"')]
    for n, (date, title) in enumerate(NOTES):
        x = 150 + n * 410
        body = (f'<rect x="{x}" y="250" width="390" height="520" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                + text(x + 34, 316, date, 32, MONO, INK, "start", 700)
                + "".join(text(x + 34, 390 + k * 46, s, 35, SERIF, INK) for k, s in enumerate(title))
                + f'<line x1="{x + 34}" y1="480" x2="{x + 356}" y2="480" stroke="{RULE}" stroke-width="2"/>')
        b.append(g(f"s3-n{n}", body, 'opacity="0"'))
        for k, (s, _) in enumerate(FIELDS):
            y = 545 + k * 76
            s = LAST_FIELD if (n, k) == (3, 2) else s
            b.append(g(f"s3-f{n}-{k}", check_mark(x + 52, y, 18) + text(x + 84, y + 11, s, 29, SANS, INK, "start", 500),
                       'opacity="0"'))
    c = f.cue(i, "Any change after that")
    f.appear("#s3-k", c - 0.2, 0.45, 10)
    f.fade_in("#s3-src", c + 0.2, 0.4)
    c = f.cue(i, "gets a dated note")
    for n in range(len(NOTES)):
        f.appear(f"#s3-n{n}", c + n * 0.15, 0.5, 18)
    f.sound("rise", c, 0.45)
    for k, (_, phrase) in enumerate(FIELDS):
        t = f.cue(i, phrase)
        for n in range(len(NOTES)):
            f.appear(f"#s3-f{n}-{k}", t + n * 0.06, 0.35, 6)
        f.sound("tick", t, 0.5)
    return "".join(b)


# ---------------------------------------------------------------- 4 · receipts in a chain
PRINTS = ["none", "4e1a", "9f2c", "b70d", "15e8"]      # example fingerprints


def scene4(f):
    i, S = 3, f.S[3]
    b = [g("s4-k", kicker(960, 140, "During the runs: a receipt for every step", MUTED, "middle"), 'opacity="0"'),
         g("s4-ex", kicker(160, 236, "Example fingerprints", MUTED), 'opacity="0"')]
    xs = [160 + k * 300 for k in range(4)]
    for k, x in enumerate(xs):
        body = (f'<path d="M{x} 270 h240 v300 l-20 14 l-20 -14 l-20 14 l-20 -14 l-20 14 l-20 -14 l-20 14 l-20 -14 l-20 14 '
                f'l-20 -14 l-20 14 l-20 -14 l-20 14 z" fill="{PANEL}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
                + text(x + 120, 322, f"Step {k + 1}", 32, SANS, INK, "middle", 700)
                + text(x + 30, 392, "before", 28, SANS, MUTED, "start", 500)
                + text(x + 30, 480, "own", 28, SANS, MUTED, "start", 500))
        b.append(g(f"s4-r{k}", body, 'opacity="0"'))
        b.append(g(f"s4-p{k}", text(x + 210, 392, PRINTS[k], 30, MONO, INK, "end", 600), 'opacity="0"'))
        b.append(g(f"s4-o{k}", text(x + 210, 480, PRINTS[k + 1], 34, MONO, INK, "end", 700), 'opacity="0"'))
        if k < 3:
            b.append(g(f"s4-l{k}", f'<path d="M{x + 222} 470 C{x + 290} 470 {x + 250} 382 {x + 318} 382" fill="none" stroke="{INK}" '
                       f'stroke-width="3"/>' + f'<path d="M{x + 306} 374 L{x + 320} 382 L{x + 306} 390" fill="none" stroke="{INK}" stroke-width="3" '
                       f'stroke-linejoin="round" stroke-linecap="round"/>', 'opacity="0"'))
    b.append(g("s4-o1x", text(xs[1] + 210, 480, "d413", 34, MONO, INK, "end", 700), 'opacity="0"'))
    b.append(g("s4-brk", f'<rect x="{xs[1] + 236}" y="356" width="76" height="140" rx="10" fill="{PANEL}"/>'
               + text(xs[1] + 274, 444, "≠", 56, SERIF, INK, "middle"), 'opacity="0"'))
    b.append(g("s4-brkl", text(xs[2] + 120, 650, "The chain breaks here", 32, SANS, INK, "middle", 700), 'opacity="0"'))
    b.append(g("s4-ledger", f'<rect x="1400" y="270" width="360" height="300" rx="14" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
               + f'<rect x="1400" y="270" width="28" height="300" rx="8" fill="{INK}"/>'
               + text(1594, 330, "Ledger", 40, SERIF, INK, "middle")
               + "".join(f'<line x1="1460" y1="{y}" x2="1720" y2="{y}" stroke="{RULE}" stroke-width="10" stroke-linecap="round"/>'
                         for y in (380, 420)), 'opacity="0"'))
    b.append(g("s4-last", f'<rect x="1470" y="456" width="240" height="64" rx="10" fill="{CODE}" stroke="{INK}" stroke-width="2"/>'
               + text(1590, 499, PRINTS[4], 34, MONO, INK, "middle", 700), 'opacity="0"'))
    b.append(g("s4-lastl", text(1580, 650, "The run's last fingerprint", 30, SANS, INK, "middle", 600), 'opacity="0"'))

    c = f.cue(i, "every step leaves a receipt")
    f.appear("#s4-k", c - 0.3, 0.45, 10)
    for k in range(4):
        f.appear(f"#s4-r{k}", c + k * 0.12, 0.45, 16)
        f.fade_in(f"#s4-o{k}", c + 0.3 + k * 0.12, 0.35)
    f.sound("rise", c, 0.45)
    c = f.cue(i, "carries a fingerprint of the one before it")
    f.fade_in("#s4-ex", c - 0.2, 0.35)
    for k in range(4):
        f.fade_in(f"#s4-p{k}", c + 0.2 + k * 0.15, 0.35)
    f.sound("tick", c + 0.2, 0.5)
    c = f.cue(i, "like links in a chain")
    for k in range(3):
        f.fade_in(f"#s4-l{k}", c + k * 0.15, 0.35)
        f.sound("tap", c + k * 0.15, 0.35)
    c = f.cue(i, "Change one receipt")
    f.fade_out("#s4-o1", c + 0.1, 0.2)
    f.fade_in("#s4-o1x", c + 0.25, 0.25)
    f.to("#s4-r1", {"x": 6, "duration": 0.07, "yoyo": True, "repeat": 5, "ease": "none"}, c + 0.1)
    f.sound("error", c + 0.2, 0.5)
    c = f.cue(i, "the chain breaks")
    f.fade_out("#s4-l1", c - 0.05, 0.2)
    f.pop("#s4-brk", c, 0.35, 0.6)
    f.appear("#s4-brkl", c + 0.1, 0.4, 8)
    f.sound("strike", c, 0.5)
    c = f.cue(i, "its last fingerprint")
    f.fade_out("#s4-o1x, #s4-brk, #s4-brkl", c - 0.2, 0.3)
    f.fade_in("#s4-o1, #s4-l1", c, 0.35)
    f.sound("morph", c, 0.4)
    c = f.cue(i, "goes into the study's ledger")
    f.appear("#s4-ledger", c - 0.5, 0.45, 14)
    f.fromTo("#s4-last", {"opacity": 0, "x": -540, "y": -40}, {"opacity": 1, "x": 0, "y": 0, "duration": 0.7, "ease": "power3.inOut"}, c)
    f.appear("#s4-lastl", c + 0.4, 0.4, 8)
    f.sound("drop", c + 0.6, 0.55)
    return "".join(b)


# ---------------------------------------------------------------- 5 · one command
OUT = [("ledger matches the runs on disk", "It follows every chain"),
       ("runs: traces, chains, canaries, manifests", "It follows every chain"),
       ("artifact manifests", "scores every answer again"),
       ("rescoring reproduces data/items.parquet byte for byte", "scores every answer again"),
       ("claims.json rebuild reproduces data/claims.json byte for byte", "rebuilds every number")]


def scene5(f):
    i, S = 4, f.S[4]
    b = [g("s5-k", kicker(960, 140, "After: one command checks it all", MUTED, "middle"), 'opacity="0"'),
         g("s5-ex", kicker(200, 214, "Example: what a pass looks like", MUTED), 'opacity="0"'),
         g("s5-term", f'<rect x="200" y="236" width="1520" height="560" rx="16" fill="{TERM_BG}"/>'
           + "".join(f'<circle cx="{240 + k * 30}" cy="270" r="8" fill="#5b626d"/>' for k in range(3)), 'opacity="0"'),
         ttext("s5-cmd", 250, 344, "$ formatparity verify", 32, MONO, TERM_TX)]
    for k, (s, _) in enumerate(OUT):
        y = 410 + k * 56
        b.append(g(f"s5-o{k}", text(250, y, "PASS", 28, MONO, TERM_TX, "start", 700)
                   + text(350, y, s, 28, MONO, TERM_MUTED, "start", 500), 'opacity="0"'))
    b.append(g("s5-ok", text(250, 740, "VERIFIED: every check passed", 32, MONO, TERM_TX, "start", 700), 'opacity="0"'))
    b.append(g("s5-no", text(960, 860, "Anything changed: NOT VERIFIED, with what and where", 30, SANS, INK, "middle", 600), 'opacity="0"'))
    f.appear("#s5-k", S + 0.35, 0.45, 10)
    c = f.cue(i, "one command checks it all")
    f.appear("#s5-term", c - 0.2, 0.5, 16)
    f.fade_in("#s5-ex", c, 0.35)
    f.sound("open", c, 0.45)
    c = f.cue(i, "format parity verify")
    f.type("#s5-cmd", c - 0.1, "$ formatparity verify", 22)
    seen = {}
    for k, (_, phrase) in enumerate(OUT):
        t = f.cue(i, phrase) + 0.25 * seen.get(phrase, 0)
        seen[phrase] = seen.get(phrase, 0) + 1
        f.fade_in(f"#s5-o{k}", t, 0.3)
        f.sound("tick", t, 0.45)
    c = f.cue(i, "If anything was changed")
    f.fade_in("#s5-ok", c - 0.4, 0.35)
    f.sound("success", c - 0.4, 0.55)
    f.appear("#s5-no", c + 0.2, 0.45, 8)
    return "".join(b)


# ---------------------------------------------------------------- 6 · before, during, after (held)
def scene6(f):
    i, S = 5, f.S[5]
    h = "So you don't have to take our word for it."
    panels = [("Before", "Rules sealed", "Rules sealed before the data"),
              ("During", "Every run sealed", "every run sealed as it happens"),
              ("After", "One command checks", "one command to check it all after")]
    b = [g("s6-k", kicker(960, 140, "Calling our shot", MUTED, "middle"), 'opacity="0"')]
    for k, (head, cap, _) in enumerate(panels):
        x = 160 + k * 560
        cx = x + 240
        if k == 0:
            pic = envelope(cx - 120, 330, 240, 150, 4) + seal(cx, 414, 24)
        elif k == 1:
            pic = "".join(f'<rect x="{cx - 150 + j * 110}" y="340" width="80" height="120" rx="8" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                          for j in range(3))
            pic += "".join(f'<line x1="{cx - 70 + j * 110}" y1="400" x2="{cx - 40 + j * 110}" y2="400" stroke="{INK}" stroke-width="4"/>'
                           for j in range(2))
        else:
            pic = (f'<rect x="{cx - 170}" y="336" width="340" height="140" rx="12" fill="{TERM_BG}"/>'
                   + text(cx - 140, 392, "$ formatparity verify", 28, MONO, TERM_TX, "start", 600)
                   + check_mark(cx - 122, 438, 16, "#ffffff")
                   + f'<path d="M{cx - 129} 438 L{cx - 124} 444 L{cx - 114} 432" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
                   + text(cx - 96, 448, "VERIFIED", 28, MONO, TERM_TX, "start", 700))
        body = (f'<rect x="{x}" y="230" width="480" height="380" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="3"/>'
                + kicker(cx, 290, head, MUTED, "middle") + pic + text(cx, 556, cap, 36, SERIF, INK, "middle"))
        b.append(g(f"s6-p{k}", body, 'opacity="0"'))
        if k < 2:
            b.append(g(f"s6-a{k}", arrow(x + 490, 420, x + 550, 420), 'opacity="0"'))
    b.append(words_text("s6-h", 960, 760, h, 52, SERIF, INK))
    f.appear("#s6-k", S + 0.45, 0.45, 10)
    for k, (_, _, phrase) in enumerate(panels):
        t = f.cue(i, phrase)
        f.appear(f"#s6-p{k}", t - 0.05, 0.5, 16)
        if k:
            f.fade_in(f"#s6-a{k - 1}", t - 0.2, 0.3)
        f.sound("pop", t, 0.5)
    say_words(f, i, 1, "s6-h", h)
    f.sound("glow", f.cue(i, "take our word"), 0.55)
    f.sound("tick", f.cue(i, "So you don't"), 0.35)
    return "".join(b)


# ---------------------------------------------------------------- 7 · next time, and the end card
def scene7(f):
    i, S = 6, f.S[6]
    b = [g("s7-last", kicker(960, 300, "Terms made simple · all 8 terms done", MUTED, "middle"), 'opacity="0"'),
         g("s7-next", kicker(960, 560, "Next", MUTED, "middle")
           + text(960, 640, "What we found", 64, SERIF, INK, "middle"), 'opacity="0"'),
         end_card_svg("s7", "Terms made simple · Episode 8")]
    dots = "".join(f'<circle cx="{r2(960 - 7 * 40 + k * 80)}" cy="400" r="16" fill="{INK}"/>' for k in range(8))
    b.append(g("s7-dots", dots, 'opacity="0"'))
    c = f.cue(i, "That's the last of our terms")
    f.appear("#s7-last", c - 0.1, 0.45, 10)
    f.fromTo("#s7-dots", {"opacity": 0, "scale": 0.6, "transformOrigin": "50% 50%"},
             {"opacity": 1, "scale": 1, "duration": 0.5, "ease": "back.out(2)"}, c + 0.1)
    f.sound("rise", c, 0.5)
    c = f.cue(i, "Next: what we found")
    f.appear("#s7-next", c, 0.55, 16)
    f.sound("pop", c + 0.1, 0.55)
    t = f.vo_end(i) + 0.45
    f.fade_out("#s7-last, #s7-dots, #s7-next", t - 0.35, 0.35)
    end_card(f, i, "s7", "", t)
    return "".join(b)


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7]
