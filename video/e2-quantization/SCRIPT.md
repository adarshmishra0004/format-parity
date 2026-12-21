# SCRIPT — Format Parity E2, "What is quantization?" (Terms made simple, episode 2)

**Voice:** Draft: Kokoro `af_heart` at speed 0.9, recorded on this Mac by `kit/make_voice.py`. Final: the series voice, once the user picks it.
**Voice direction:** Calm, curious, warm, like E1. One idea, said plainly. A short breath between sentences.
**The one idea:** rounding the AI's billions of numbers so it fits in less memory (plan doc, E2 row).
**Everyday comparison:** a price of ₹199.99 rounded to ₹200; a photo saved smaller.
**Terms, checked against `../glossary.md`:** weights, quantization, GGUF, MLX.
**Numbers, checked against `../../artifacts/qwen35-4b/*.manifest.json`:** more than 4 billion weights (GGUF 4,326,350,848;
MLX 4,205,751,296); 16 bits each in BF16; about 8.5 GB at 16 bits (8.67 and 8.43 GB); under 3 GB at about 5 bits
(Q4_K_M 2.82 GB at 5.19 bits; MLX 4bit-gs32 2.65 GB at 5.00 bits).

Each four-space-indented paragraph is one scene's narration; make_voice.py records it sentence by sentence.

---

## Line 1 — The question (Scene 1)

**Delivery:** Open, curious. Both sentences are on screen, so no captions under them.

    What is quantization? And how does a big AI fit on a laptop?

## Line 2 — Made of numbers (Scene 2)

**Delivery:** Even. Let "weights" land.

    An AI model is made of numbers, called weights. One model in our study has more than four billion of them.

## Line 3 — Sixteen bits each (Scene 3)

**Delivery:** Clear on "sixteen tiny on-off switches". Settle on the size.

    Each weight is stored in 16 bits, like sixteen tiny on-off switches. All together, that makes a file of about eight and a half gigabytes.

## Line 4 — Rounding (Scene 4)

**Delivery:** Light, everyday. A small smile on "Close enough".

    Quantization means rounding those numbers, like a price of 199.99 becoming 200. Close enough, and much shorter to write.

## Line 5 — The same model, smaller (Scene 5, the held frame)

**Delivery:** A little slower on "about 5 instead of 16". Let "under three gigabytes" land.

    Round every weight to fewer bits, about 5 instead of 16, and the same model fits in under three gigabytes.

## Line 6 — The cost (Scene 6)

**Delivery:** Honest, not alarming. A beat after "But".

    But rounding throws away a little detail, like saving a photo smaller. The picture is still there, just less sharp.

## Line 7 — More than one way to round (Scene 7)

**Delivery:** Matter-of-fact. The two names evenly, neither louder.

    There is more than one way to round: G-G-U-F and M-L-X each have their own recipes, and our study tests them on the same model.

## Line 8 — Next time (Scene 8)

**Delivery:** Warm, an invitation. The last sentence is on screen as the next title.

    Next time: two ways to pack the same AI. G-G-U-F and M-L-X.
