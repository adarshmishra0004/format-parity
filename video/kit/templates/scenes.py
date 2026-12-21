"""__TITLE__: one scene per narration line in SCRIPT.md (a working three-scene starter; replace it).

Built by the kit:  python3 -I ../kit/make.py . voice video audio check   then   ... render sheet
Each scene returns its SVG (1920x1080) and places every animation on the word it belongs to with f.cue(line, "phrase").
Keep content above y = 896 (the caption band) and inside x 115..1805; one focal element per frame.
"""
from filmkit import g, say_words, text, words_text  # noqa: F401
from series import INK, MUTED, PANEL, RULE, SANS, SERIF, credit, kicker  # noqa: F401

TITLE = "__TITLE__"

LEAD = [0.7, 0.6, 0.6]                  # scene start -> narration start
TAIL = [1.2, 1.6, 4.0]                  # narration end -> next scene (the last scene holds the end card)
SEAM = ["cut", "slide", "slide"]        # how each scene enters: cut, slide, fade, push or match (the last two drawn in-scene)
HOLD = set()                            # scene indexes that hold still on purpose while a key line lands
NO_CAPTION = {(0, 0)}                   # (line, sentence) already on screen as a headline
DISPLAY = []                            # spoken -> shown, for this video only


def scene1(f):
    i, S = 0, f.S[0]
    q = "What is X?"                     # must match the first sentence of line 1 word for word
    b = [g("s1-k", kicker(960, 360, "Series · Episode 1", MUTED, "middle"), 'opacity="0"'),
         words_text("s1-q", 960, 500, q, 112, SERIF, INK),
         f'<line id="s1-rule" x1="810" y1="570" x2="1110" y2="570" stroke="{RULE}" stroke-width="2"/>']
    f.appear("#s1-k", S + 0.1, 0.5, 12)
    f.sound("rise", S + 0.05, 0.6)
    say_words(f, i, 0, "s1-q", q)
    f.draw("#s1-rule", f.cue(i, "Here is"), 0.6)
    return "".join(b)


def scene2(f):
    i, S = 1, f.S[1]
    b = []
    for k, (cx, label) in enumerate(((560, "The first"), (960, "The second"), (1360, "The third"))):
        b.append(g(f"s2-c{k}", f'<rect id="s2-r{k}" x="{cx - 170}" y="380" width="340" height="220" rx="14" fill="{PANEL}" stroke="{RULE}" stroke-width="2"/>'
                   + text(cx, 500, label, 36, SANS, INK, "middle", 500), 'opacity="0"'))
    for k, phrase in enumerate(("the first", "the second", "the third")):
        t = f.cue(i, phrase)
        f.appear(f"#s2-c{k}", t - 0.1, 0.5, 40)
        f.to(f"#s2-r{k}", {"stroke": INK, "strokeWidth": 3, "duration": 0.3}, t + 0.2)
        f.sound("pop", t - 0.1, 0.6)
    return "".join(b)


def scene3(f):
    i, S = 2, f.S[2]
    b = [g("s3-logo", text(960, 470, "Series name", 110, SERIF, INK, "middle"), 'opacity="0"'),
         f'<line id="s3-rule" x1="790" y1="540" x2="1130" y2="540" stroke="{RULE}" stroke-width="2"/>',
         credit("s3-credit", 960, 620)]
    t = f.cue(i, "That is X")
    f.appear("#s3-logo", t, 0.8, 24)
    f.sound("logo", t, 1.0)
    f.draw("#s3-rule", t + 0.4, 0.6)
    f.fade_out("#wm", t + 0.6, 0.6)                     # the corner watermark hands over to the full credit
    f.appear("#s3-credit", t + 0.8, 0.6, 8)
    return "".join(b)


SCENES = [scene1, scene2, scene3]
