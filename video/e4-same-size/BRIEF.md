# BRIEF — E4 "'Same size' is trickier than it sounds"

**Series:** Terms made simple, Episode 4 (the plan doc's term table, row E4).
**The one idea:** the study matches files by their measured size, not by the name on the label: a "4-bit" file can
measure about 5 bits.
**Everyday comparison:** two bags both labelled 500 g; on a scale one weighs 520 g and the other 500 g.
**Key picture:** where the bits go (held frame, scene 4): each file's bits per weight as a bar of 4 bits, plus the
notes that undo the rounding, plus (GGUF) the parts kept at higher precision. Then MLX with smaller groups grows to 5.00,
beside GGUF's 5.19 (scene 5).
**Audience:** anyone who watched E1 to E3. New words: bits per weight (the memory each number takes, on average) and
matched size.
**Truth:** every fact is in `claims-register.csv` (C038 onward): the 4B readings (Q4_K_M 5.19, 4bit-gs64 4.50,
4bit-gs32 5.00) from the manifests, the source of the extra bits (group scales; Q6_K tensors in Q4_K_M), the pairing
rule and the default-recipe comparison (PREREGISTRATION Decision 7 and H1). The bar segments are drawn to scale; only
their totals are printed. The rice bags are an illustration.
**Fairness:** the two formats get the same bar height, tag size, timing and treatment; GGUF is always on the left or on
top, as in E3. A bigger or smaller number is a measurement, not a verdict, and the narration never calls either one
better. No result is shown or hinted at; H1's direction is not mentioned.
**Hands over to:** E5, "How do you test an agent?".
