# SCRIPT — Format Parity E4, "'Same size' is trickier than it sounds" (Terms made simple, episode 4)

**Voice:** Draft: Kokoro `af_heart` at speed 0.9, recorded on this Mac by `kit/make_voice.py`. Final: the series voice, once the user picks it.
**Voice direction:** Calm, curious, warm, like E1 to E3. The numbers slowly and evenly; neither format louder.
**The one idea:** files are matched by measured size, not by their label: a "4-bit" file can measure about 5 bits (plan doc, E4 row).
**Everyday comparison:** two bags both labelled 500 grams; on a scale one weighs 520, the other 500 (plan doc, E4 row).
**Terms, checked against `../glossary.md`:** bits per weight, matched size.
**Facts, checked against `../../artifacts/qwen35-4b/*.manifest.json` and `../../PREREGISTRATION.md` (Decision 7, H1):**
for the 4B model, GGUF Q4_K_M measures 5.19 bits per weight (bpw_all 5.186668) and MLX 4bit-gs64 measures 4.50
(4.502632). Both are called 4-bit. The extra bits are the scales ("notes") stored per group of weights (MLX: one scale
and one offset in bf16 per group of 64, so 0.5 bits; per group of 32, so 1.0), and GGUF Q4_K_M also stores some tensors,
the embedding table among them, as Q6_K (6.5625 bits). MLX 4bit-gs32 measures 5.00 (5.002518): the nearest measured
partner of Q4_K_M and the primary pair; the 0.19 gap is reported. Q4_K_M against 4bit-gs64 stays as a secondary,
clearly labelled default-recipe comparison.
**Spoken spellings:** "G-G-U-F" and "M-L-X" are said letter by letter; the captions show GGUF and MLX (series.py DISPLAY).
The numbers are written as digits so the captions match the screen.

Each four-space-indented paragraph is one scene's narration; make_voice.py records it sentence by sentence.

---

## Line 1 — The question (Scene 1)

**Delivery:** Open, a little playful. Both sentences are on screen, so no captions under them.

    Same size is trickier than it sounds. Why isn't the label enough?

## Line 2 — Two bags of rice (Scene 2)

**Delivery:** Storytelling. A small beat before "one weighs 520".

    Picture two bags of rice, both labelled 500 grams. On a scale, one weighs 520, and the other 500.

## Line 3 — Two "4-bit" files on the scale (Scene 3)

**Delivery:** Even. "bits per weight" slowly; the two readings at the same pace.

    Model files carry labels too. These two are both called 4-bit. But weigh them in bits per weight, the memory each number takes on average, and the G-G-U-F file measures 5.19. The M-L-X file measures 4.5.

## Line 4 — Where the extra bits go (Scene 4, the held frame)

**Delivery:** Explaining, unhurried. "small notes" warmly.

    Why the difference? Every 4-bit recipe also stores small notes that help undo the rounding, one for each small group of weights. And the G-G-U-F recipe keeps some parts, like the table that turns words into numbers, at higher precision.

## Line 5 — Matched by weight (Scene 5)

**Delivery:** Clear, a small lift on "what they weigh".

    So our study pairs files by what they weigh, not by their labels. Give M-L-X smaller groups, and more notes, and it measures 5 bits: the closest match to 5.19.

## Line 6 — The gap, and the famous pairing (Scene 6)

**Delivery:** Plain and fair. Neither pairing sounds better.

    The small gap that is left gets reported too. And the famous pairing, 4-bit against 4-bit, is still tested, labelled as two default recipes, not two equal sizes.

## Line 7 — Next time (Scene 7)

**Delivery:** Warm, an invitation.

    Next time: how do you test an agent?
