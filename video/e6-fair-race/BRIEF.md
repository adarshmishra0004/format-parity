# BRIEF — E6 "A fair race"

**Series:** Terms made simple, Episode 6 (the plan doc's term table, row E6). Rebuilt in the kit on 2026-12-11 from the
Claude Duet draft, with the fixes in `../duet-films-review.md`.
**The one idea:** both engines get exactly the same input and are judged by one referee, so a gap between them cannot
come from the way the race was run.
**Everyday comparison:** two runners on one track, in the same shoes, timed by one stopwatch.
**Key picture:** the proxy (held frame, scene 6): one request, one gate that writes the chat out once and cuts it into
numbered word pieces, the same numbers into both engines, one checker at the finish.
**Audience:** anyone who watched E1 to E5. New words: the proxy, word pieces.
**Truth:** every fact is in `claims-register.csv` (C068 onward): the proxy and the shared parser (PREREGISTRATION §3.4,
Decision 18), the sampler order and its values (§3.5), no forced tool choice and no constrained decoding (CLAUDE.md
fairness invariants), the word pieces and their numbers (the study's own Qwen3.5-4B tokenizer), and the pre-study check
(results/parity/NOTES.md: 15 prompts, BF16 on both engines, same tool 15, same tool and arguments 14, token-identical
11, every divergence at an exact tie in MLX's bf16 top two).
**Examples, labelled on screen:** the Dubai request and the `search_flights` call. The race and the runners are a picture.
**Fairness:** GGUF and MLX appear at the same size and height in every scene. The check is a setup check at full size,
labelled "not a study result"; the tie squares are ink, not orange.
**Not said:** that the two engines give the same random draws (they get the same seed per prompt, not the same draws).
**Hands over to:** E7, "Luck or a real difference?".
