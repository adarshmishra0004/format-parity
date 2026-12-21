"""Drawings shared by the two results films (results-impact, results-technical).

Each findings scene carries a chip under its kicker saying how strongly its claim may be put (docs/STORY.md):
a registered test, a measurement in our runs, or a pattern in our runs that is not a registered test.
"""
from filmkit import g, r2, text
from series import INK, MUTED, PANEL, SANS, kicker, tw
from starthere import rail

CHIP = {"reg": ("Registered test", INK, "#ffffff", ""),
        "meas": ("Measured in our runs", PANEL, INK, ""),
        "pat": ("A pattern in our runs · not a registered test", PANEL, INK, ' stroke-dasharray="8 6"')}


def head(p, n, k, s, chip=None):
    """The chapter dots (n scenes, k-th current), the scene's kicker and, on a findings scene, the strength chip."""
    out = rail(p, n, k) + g(f"{p}-k", kicker(960, 140, s, MUTED, "middle"), 'opacity="0"')
    if chip:
        label, fill, ink, dash = CHIP[chip]
        w = tw(label, 28) + 64
        out += g(f"{p}-chip", f'<rect x="{r2(960 - w / 2)}" y="168" width="{r2(w)}" height="52" rx="26" fill="{fill}" '
                 f'stroke="{INK}" stroke-width="2.5"{dash}/>' + text(960, 204, label, 28, SANS, ink, "middle", 600), 'opacity="0"')
    return out


def show_head(f, p, t, chip=True):
    f.appear(f"#{p}-k", t, 0.45, 10)
    if chip:
        f.appear(f"#{p}-chip", t + 0.25, 0.45, 8)


def grow_x(f, sel, t, d=0.7):
    """A bar that grows from its left end (first tween on scaleX is a fromTo, so seeking is safe)."""
    f.fromTo(sel, {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"},
             {"opacity": 1, "scaleX": 1, "duration": d, "ease": "power2.out"}, t)


def grow_y(f, sel, t, d=0.6, stagger=0.0):
    f.fromTo(sel, {"opacity": 0, "scaleY": 0, "transformOrigin": "50% 100%"},
             {"opacity": 1, "scaleY": 1, "duration": d, "stagger": stagger, "ease": "power2.out"}, t)
