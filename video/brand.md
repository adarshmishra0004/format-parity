# Brand: how every Format Parity video looks, moves and sounds

One identity across the paper, the site, the dashboard and the videos (PLAN.md §4). Colour values are copied from
`site/publication/assets/style.css`; change them there first, then here.

## Colour

Two hues carry the whole study: GGUF blue and MLX orange. Everything else is a quiet neutral, so the two formats
are the only colour on screen. Neither hue may ever look like "the winner": no green or red on a format, no glow,
no size or position advantage for one over the other.

| Role | Light (default) | Dark | Use |
|---|---|---|---|
| Background | `#fbfaf7` | `#131519` | The paper every frame sits on |
| Panel | `#ffffff` | `#1a1d22` | Cards, chat bubbles, tool cards |
| Ink | `#1c1e23` | `#e8e6e1` | All body text and headlines |
| Muted | `#5b626d` | `#a3a9b2` | Secondary text, kickers |
| Faint | `#8a9099` | `#7d848e` | Tertiary labels, axis text |
| Line | `#e4e0d7` | `#2b2f36` | 1 px hairlines between parts |
| Rule | `#cbc5b9` | `#3b4049` | Stronger hairlines, card borders |
| **GGUF** | `#1d6fd8` | `#5c9df2` | The GGUF format, always |
| **MLX** | `#e8710a` | `#f39a4c` | The MLX format, always |
| Reference | `#6b7280` | `#9ba2ac` | Full-size reference models |
| Noise band | `#e5e7eb` | `#2c3138` | The luck zone in E7 and the findings film |

**Contrast rules (WCAG, checked against the light background):**
- Orange text on the background is 3.0:1, too low for text. Orange is for fills, strokes and tags only.
- GGUF tag: blue fill, **white** text (4.9:1). MLX tag: orange fill, **ink** text (5.5:1).
- Colour is never the only signal: every blue or orange element also carries the word "GGUF" or "MLX".
  Blue and orange stay apart for the common forms of colour blindness.

## Type

System fonts only, so renders work offline and need no font licence.

| Role | Font stack | Size at 1920 px (`cqw`) | Use |
|---|---|---|---|
| Display | "Iowan Old Style", Charter, Georgia, serif | 4.6 to 5.4 | One headline per frame, sentence case |
| Title | same serif | 3.0 to 3.4 | Caption lines, card titles |
| Body | -apple-system, "SF Pro Text", "Helvetica Neue", sans-serif | 1.5 to 1.8 | Chat text, tool cards, labels |
| Kicker | same sans, 600, uppercase, letter-spacing 0.12em | 0.9 to 1.0 | 2 to 5 words above a caption |
| Mono | ui-monospace, "SF Mono", Menlo, monospace | 1.2 to 1.4 | Numbers like 0.71834, file names, code |

Numbers on screen are digits ("16 bits", "$212"); the narration says them in words.

## Layout

- 1920x1080 is the master. 9:16 and 1:1 cuts re-compose the same elements; they are not crops.
- Safe margin 6% on every side. Caption keep-out: the bottom 17% stays empty when burned-in captions run.
- Structure comes from 1 px hairlines and white panels with a 10 px radius. No drop shadows, no gradients.
- One focal element per frame. The two format tags always sit at the same height and the same size.

## Motion

- Every frame starts moving within 0.2 s. Entrances 0.5 to 0.9 s, ease-out (power3.out or the kit's `io5`).
- Lists and chips stagger 80 to 120 ms. Numbers count up; text types at 17 to 20 characters a second.
- Seams run leftward: the next frame enters from the right.
- One camera push per frame at most, 1.0x to 1.3x.
- Allowed: fade, rise, scale-in, draw-on lines, morphs between shapes. Banned: bounce on text, spins, 3D flips,
  wipes, glitch, particles, glowing "neural network" art, robot faces, stock footage.
- One held frame per video on purpose: nothing moves while the key line lands.

## Sound

- Narration on top. One calm music bed, ducked about 7 dB under the voice.
- Music and effects are synthesized by the demo-film kit's `make_audio.py`, so no licence is needed. Any other
  audio needs a row in `assets/LICENSES.md` first.
- Effects: whoosh on a seam, tick per list item, pop per chip, a soft "success" on a verified check.
  A mistake gets a soft low tone, never an error buzz.

## Words

- Plain words a 14-year-old knows. One new term a minute at most, each with a picture and a comparison.
- Spoken spellings: GGUF "G-G-U-F", MLX "M-L-X", llama.cpp "llama C-P-P", τ²-bench "tau two bench".
  "bpw" is always said as "bits per weight". Qwen: three test spellings, the user picks one.
- Never name a vendor's logo or show it; names appear as plain text.
