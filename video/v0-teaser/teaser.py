"""V0, the teaser: "Same AI. Packed two ways." One set of elements, laid out for a vertical (9:16) or a square (1:1) frame.

    v0-teaser/scenes.py          make(1080, 1920)   the vertical film (Reels, Shorts, TikTok, Stories)
    v0-teaser-square/scenes.py   make(1080, 1080)   the square film (LinkedIn, X and other feeds)

The two are re-composed, not cropped (brand.md, Layout). Every spoken word is on screen as kinetic type, so the film reads
with the sound off and has no captions (NO_CAPTION covers every sentence).

Phone apps draw their buttons, names and captions over a vertical video. HyperFrames' check knows where (TikTok, Reels and
Shorts together): text stays within y 288-1248 and x 120-888, and below y 840 within x 120-780, clear of the button
column. So the vertical film is built on an axis at x 470, not the frame's middle, and its name byline sits at the top.
Facts: the same AI in both (C002, C003), about the same size (C003), the question (V1, line 6); no result is shown or hinted.
"""
from filmkit import g, text, words_text
from series import (AUTHOR, GGUF, INK, MLX, MUTED, RULE, SERIF, SANS, agent, dots, kicker, sc_geom, sc_svg, tag_g, tool_icon)

COLOUR = {"GGUF": GGUF, "MLX": MLX}
QUESTION = ["Does the way you pack", "the AI change how well", "it does the job?"]

# where everything goes, per frame (y values are text baselines or shape centres)
LAYOUTS = {
    (1080, 1920): dict(
        cx=470, k=None,                     # the axis; no kicker (the byline is at the top)
        h1=(500, 120), h2=(620, 84),        # "Same AI." and "Packed two ways."; y, size
        big=(470, 890, 360, 240),           # the one suitcase: cx, cy, w, h
        pair=((320, 905), (620, 905), 260, 190),   # the two: centres, w, h
        tag=(1065, 200, 70, 38),            # y, w, h, size
        level=(170, 770),                   # the dashed lines that show the two are the same size: x from, to
        same=(1195, 60),                    # "About the same size."
        q=([420, 500, 580], 64),
        agents=((320, 800), (620, 800), 1.3), qmark=(470, 845, 140), atag=(945, 0.8),
        tools=(1130, 0.8, [290, 470, 650]),
        check=([450, 545], 84), logo=(800, 120), tagline=(890, 42), follow=(1030, 38), cred=(1180, 34),
        wm={"right": 503, "bottom": 1592, "size": 30},      # a byline at the top of the safe area, on the axis
    ),
    (1080, 1080): dict(
        cx=540, k=(110, 28),
        h1=(230, 104), h2=(340, 74),
        big=(540, 640, 380, 260),
        pair=((300, 650), (780, 650), 330, 225),
        tag=(840, 190, 66, 36),
        level=(110, 970),
        same=(950, 60),
        q=([170, 255, 340], 68),
        agents=((300, 580), (780, 580), 1.3), qmark=(540, 620, 140), atag=(712, 0.8),
        tools=(870, 0.75, [360, 540, 720]),
        check=([300], 72), logo=(560, 136), tagline=(650, 40), follow=(780, 34), cred=(910, 30),
        wm={"right": 60, "bottom": 40, "size": 26},
    ),
}


def make(W, H):
    L = LAYOUTS[(W, H)]
    cx0 = L["cx"]
    tw, th, tsize = L["tag"][1:]

    def headline(prefix, y, s, size, colour=INK, italic=False):
        extra = 'font-style="italic"' if italic else ""
        return words_text(prefix, cx0, y, s, size, SERIF, colour, "middle", 400, extra)

    def say(f, i, si, parts, lead=0.06):
        """Each shown word appears as it is said. `parts` is [(prefix, shown text)], one per line on screen, in order."""
        sent = f.v["lines"][i]["sentences"][si]["text"]
        low, pos = sent.lower(), 0
        for prefix, s in parts:
            for k, w in enumerate(s.split()):
                key = w.lower().strip(".,?")
                pos = low.find(key, pos)
                f.fromTo(f"#{prefix}{k}", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0, "duration": 0.4, "ease": "power3.out"},
                         f.cue(i, sent[pos:]) - lead)
                pos += len(key)

    def pair_geom(k):
        (cx, cy), w, h = L["pair"][k], L["pair"][2], L["pair"][3]
        return sc_geom(cx, cy, w, h)

    def pair_dots(p, k):
        (cx, cy), w, h = L["pair"][k], L["pair"][2], L["pair"][3]
        return dots(f"{p}-d{k}", cx, cy, w, h)

    def kick():
        return kicker(cx0, L["k"][0], "Format Parity", MUTED, "middle", L["k"][1]) if L["k"] else ""

    # ------------------------------------------------------------ 1 · Same AI. Packed two ways.
    def scene1(f):
        i, S = 0, f.S[0]
        b = [g("s1-k", kick(), 'opacity="0"'),
             headline("s1-a", L["h1"][0], "Same AI.", L["h1"][1]),
             headline("s1-b", L["h2"][0], "Packed two ways.", L["h2"][1], MUTED, True),
             g("s1-cases", sc_svg("s1-c0", sc_geom(*L["big"]), INK, 6) + sc_svg("s1-c1", sc_geom(*L["big"]), INK, 6)
               + dots("s1-d", *L["big"]), 'opacity="0"'),
             pair_dots("s1-e", 0), pair_dots("s1-e", 1)]
        f.appear("#s1-k", S + 0.05, 0.4, 10)
        f.appear("#s1-cases", S + 0.1, 0.5, 30)
        f.fromTo(".s1-d-d", {"opacity": 0}, {"opacity": 1, "duration": 0.3, "stagger": 0.04, "ease": "power1.out"}, S + 0.4)
        f.sound("rise", S + 0.05, 0.6)
        say(f, i, 0, [("s1-a", "Same AI.")])
        c = f.cue(i, "Packed two ways")
        say(f, i, 1, [("s1-b", "Packed two ways.")])
        f.to(".s1-d-d", {"opacity": 0, "duration": 0.2, "ease": "power1.in"}, c)
        for k in range(2):                                # the one case comes apart into two of the same size
            f.morph_to(f"s1-c{k}", pair_geom(k), c + 0.05, 0.7)
            f.fromTo(f".s1-e-d{k}-d", {"opacity": 0}, {"opacity": 1, "duration": 0.3, "stagger": 0.03, "ease": "power1.out"}, c + 0.55)
        f.sound("morph", c + 0.05, 0.8)
        return "".join(b)

    # ------------------------------------------------------------ 2 · GGUF and MLX. About the same size. (opens on scene 1's last frame)
    def scene2(f):
        i = 1
        ty = L["tag"][0]
        shown = lambda s: s.replace(' opacity="0"', "")   # as scene 1 ended: everything in view
        b = [kick(),
             g("s2-head", shown(headline("s2-a", L["h1"][0], "Same AI.", L["h1"][1])
                                + headline("s2-b", L["h2"][0], "Packed two ways.", L["h2"][1], MUTED, True))),
             shown(sc_svg("s2-c0", pair_geom(0), INK, 6) + sc_svg("s2-c1", pair_geom(1), INK, 6)
                   + pair_dots("s2-e", 0) + pair_dots("s2-e", 1))]
        for k, fmt in enumerate(COLOUR):
            b.append(tag_g(f"s2-tag{fmt}", L["pair"][k][0], ty, fmt, tw, th, tsize))
        x1, x2 = L["level"]
        h = L["pair"][3]
        top, bot = L["pair"][0][1] - h / 2, L["pair"][0][1] + h / 2
        b.append(g("s2-level", "".join(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{INK}" stroke-width="3" '
                                       f'stroke-dasharray="12 10"/>' for y in (top, bot)), 'opacity="0"'))
        b.append(headline("s2-same", L["same"][0], "About the same size.", L["same"][1]))
        for k, (fmt, phrase) in enumerate((("GGUF", "G-G-U-F"), ("MLX", "M-L-X"))):
            t = f.cue(i, phrase)
            f.pop(f"#s2-tag{fmt}", t, 0.45, 0.7)
            for part in ("handle", "body", "s1", "s2"):
                f.to(f"#s2-c{k}-{part}", {"attr": {"stroke": COLOUR[fmt]}, "duration": 0.35, "ease": "power1.out"}, t + 0.05)
            f.sound("pop", t, 0.8)
        c = f.cue(i, "About the same size")
        f.to("#s2-head", {"opacity": 0.35, "duration": 0.4, "ease": "power1.out"}, c - 0.2)
        f.fade_in("#s2-level", c - 0.1, 0.4)
        say(f, i, 1, [("s2-same", "About the same size.")])
        f.sound("glow", c, 0.6)
        return "".join(b)

    # ------------------------------------------------------------ 3 · the question
    def scene3(f):
        i, S = 2, f.S[2]
        ys, size = L["q"]
        b = [headline(f"s3-q{n}-", y, s, size) for n, (y, s) in enumerate(zip(ys, QUESTION))]
        (ax, ay), (bx_, by), sc = L["agents"]
        aty, asc = L["atag"]
        for k, ((x, y), fmt) in enumerate(zip(((ax, ay), (bx_, by)), COLOUR)):
            b.append(f'<g transform="translate({x} {y}) scale({sc})">{agent(f"s3-ag{k}", 0, 0, COLOUR[fmt])}</g>')
            b.append(tag_g(f"s3-tag{fmt}", x, aty, fmt, tw * asc, th * asc, tsize * asc))
        qx, qy, qs = L["qmark"]
        b.append(g("s3-qm", text(qx, qy, "?", qs, SERIF, INK, "middle"), 'opacity="0"'))
        ty, ts, txs = L["tools"]
        for k, (kind, x) in enumerate(zip(("search", "form", "calendar"), txs)):
            b.append(g(f"s3-tool{k}", f'<g transform="translate({x} {ty}) scale({ts})">{tool_icon(kind, 0, 0)}</g>', 'opacity="0"'))
        t0 = S + 0.45                                     # after scene 2 has slid out
        for k in range(2):
            f.pop(f"#s3-ag{k}", t0, 0.45, 0.8)
        f.pop("#s3-tagGGUF, #s3-tagMLX", t0 + 0.1, 0.4, 0.8)
        f.sound("rise", t0, 0.5)
        say(f, i, 0, [(f"s3-q{n}-", s) for n, s in enumerate(QUESTION)])
        c = f.cue(i, "change how well")
        f.pop("#s3-qm", c, 0.5, 0.6)
        f.sound("glow", c, 0.6)
        c = f.cue(i, "does the job")
        for k in range(3):
            f.appear(f"#s3-tool{k}", c + k * 0.1, 0.45, 16)
        f.sound("tick", c, 0.6)
        return "".join(b)

    # ------------------------------------------------------------ 4 · we're checking; Format Parity; follow along
    def scene4(f):
        i = 3
        ys, cs = L["check"]
        lines = ["We're checking, carefully."] if len(ys) == 1 else ["We're checking,", "carefully."]
        b = [headline(f"s4-c{n}-", y, s, cs) for n, (y, s) in enumerate(zip(ys, lines))]
        b += [g("s4-logo", text(cx0, L["logo"][0], "Format Parity", L["logo"][1], SERIF, INK, "middle"), 'opacity="0"'),
              g("s4-tag", text(cx0, L["tagline"][0], "Same AI. Packed two ways.", L["tagline"][1], SERIF, MUTED, "middle", 400,
                               'font-style="italic"'), 'opacity="0"'),
              f'<line id="s4-rule" x1="{cx0 - 150}" y1="{L["tagline"][0] + 50}" x2="{cx0 + 150}" y2="{L["tagline"][0] + 50}" '
              f'stroke="{RULE}" stroke-width="2"/>',
              g("s4-follow", kicker(cx0, L["follow"][0], "Follow along", INK, "middle", L["follow"][1]), 'opacity="0"'),
              g("s4-credit", text(cx0, L["cred"][0], f"A study by {AUTHOR}", L["cred"][1], SANS, MUTED, "middle", 500), 'opacity="0"')]
        say(f, i, 0, [(f"s4-c{n}-", s) for n, s in enumerate(lines)])
        f.sound("rise", f.cue(i, "We're checking") - 0.05, 0.5)
        c = f.cue(i, "This is Format Parity")
        f.appear("#s4-logo", c - 0.1, 0.7, 24)
        f.sound("logo", c - 0.1, 1.0)
        f.appear("#s4-tag", c + 0.35, 0.55, 12)
        f.draw("#s4-rule", c + 0.5, 0.6)
        f.fade_out("#wm", c + 0.5, 0.5)                   # the byline hands over to the full credit
        f.appear("#s4-credit", c + 0.8, 0.55, 8)
        c = f.cue(i, "Follow along")
        f.appear("#s4-follow", c - 0.05, 0.45, 10)
        f.sound("pop", c, 0.6)
        return "".join(b)

    return {
        "SIZE": (W, H),
        "LEAD": [0.35, 0.25, 0.35, 0.6],                  # line 4 waits for scene 3 to slide out
        "TAIL": [0.45, 0.9, 1.0, 2.2],
        "SEAM": ["cut", "match", "slide", "slide"],
        "HOLD": {2},
        "NO_CAPTION": {(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (3, 0), (3, 1), (3, 2)},
        "DISPLAY": [],
        "PAGE": {"watermark": L["wm"]},
        "SCENES": [scene1, scene2, scene3, scene4],
    }
