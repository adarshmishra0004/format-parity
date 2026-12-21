---
workflow: faceless-explainer
flow: automation
storyboard: yes
message: "The same AI, packed two ways, might not do the same job, and we are checking"
destination: youtube
aspect: 1920x1080
language: en
audience: curious non-technical viewers
length: 90s
angle: narrative
style_preset: cartesian
---

## Intent

Video 1 of the Format Parity explainer series: the hook. It makes a curious non-technical viewer care about one
question (does the way a local AI is packed change how well it works as an agent?) and want to follow the study.
Plain words, calm and curious, closer to a good science short than a product ad. It asks the question and stops
there: no result exists yet, and none may be implied.

## Assets

- `../claims-register.csv` — every fact this video states, with its source (rows C001 to C012).
- `../brand.md` — palette, type, layout, motion and sound rules. The `cartesian` preset is remixed onto these
  tokens: its hairlines and restraint, Format Parity' colours.
- `../glossary.md` — plain and precise line per term.
- `SCRIPT.md` — the locked narration (`VO_MODE: verbatim`).

## Customizations

- Cuts: 16:9 master, then 1:1 (LinkedIn) and 9:16 (Shorts) re-composed from the same elements, captions burned in.
- Real data on screen in F5 (the flight test, verbatim from `src/samebits/fixtures.py`) and F8 (real trace
  hashes from `LEDGER.md`).
- Music and sound effects synthesized by the demo-film kit's `make_audio.py` (no licence needed).

## Notes

- Voice: draft with Kokoro (local, a female `af_` voice picked at the voice test); final with Gemini
  Vindemiatrix through the Vadersh project key, if the user confirms. Never the study's Gemini key.
- Nothing renders while a `formatparity run` process is alive (CLAUDE.md rule 8).
- No logos of Apple, Qwen, MLX, llama.cpp or HeyGen. Names in plain text only.
- The flight slip (F5) happened in both formats at full size. It shows the kind of decision measured, never a
  format result; the frame says so on screen.
