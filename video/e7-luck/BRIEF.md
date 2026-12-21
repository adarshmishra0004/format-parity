# BRIEF — E7 "Luck or a real difference?"

**Series:** Terms made simple, Episode 7 (the plan doc's term table, row E7). Rebuilt in the kit on 2026-12-11 from the
Claude Duet draft, with the fixes in `../duet-films-review.md`.
**The one idea:** run the same model twice and the score moves a little by luck; a difference only counts if it is
bigger than that, and if re-drawing the questions keeps it clear of zero.
**Everyday comparison:** flip a coin ten times, twice: the counts differ by luck alone.
**Key picture:** the noise band (held frame, scene 5): example dots inside the band fade, dots outside it are ringed.
**Audience:** anyone who watched E1 to E6. New words: noise floor, re-draws.
**Truth:** every fact is in `claims-register.csv`: sampling picks among the likely next words (temperature 0.7, top-k 20,
top-p 0.8, §3.5); the noise floor is a second run (seed 1) of the four 2B and 4B references on a seeded half of the
items (Decision 9) and the larger end of that placebo contrast's 95% interval (Decision 16, §analysis); an effect
counts only if its 95% interval (percentile bootstrap, 10,000 resamples) leaves out zero and it exceeds the floor;
anything else is reported, not dropped (§2, PLAN "both outcomes").
**Examples, labelled on screen:** the coin flips, the "Book the ___ flight" choice and its bars, the score bars, every
dot and the shape of the re-draws. None is a study number.
**Fairness:** no dot is GGUF or MLX; the dots are differences between packings, drawn in ink on both sides of zero.
**Simplified, not wrong:** the Holm correction over 12 tests and the 9B's floor (the larger of the 2B and 4B floors) are
left to the technical film.
**Hands over to:** E8, "Calling our shot".
