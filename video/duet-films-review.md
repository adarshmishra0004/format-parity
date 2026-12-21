# Review of the five Claude Duet films (2026-12-11)

**Films reviewed** (viewing page, version 1796994423-73b8):
- E6 *A fair race* (1:22)
- E7 *Luck or a real difference?* (1:12)
- E8 *Calling our shot* (1:19)
- *Start here*, everyday cut (4:14)
- *Start here*, technical cut (6:11)

**How they were checked.** I watched frames sampled across each film in the page's player. I checked every narration line against PREREGISTRATION.md, PLAN.md, results/parity/NOTES.md, configs/grid.yaml, configs/study.yaml, artifacts/SUMMARY.md and src/samebits/verify.py. I couldn't listen to the sound from here, so the voice was checked through the captions.

## Verdict

The storylines work. Each episode carries one idea with one everyday comparison: runners on one track, coin flips, a sealed envelope. E6 to E8 follow their rows in the series plan. The two *Start here* films tell the whole study in order, from the $212 flight to "check it yourself", and end on a neutral question: more common, less common, or no different.

Most facts are right. Three things are wrong, four lines overstate or blur a fact, and some style rules are broken in every film.

## Must fix: wrong

| # | Film, time | What it says | Why it's wrong | Fix |
|---|---|---|---|---|
| 1 | Everyday cut 2:31 | "Every file sits the same three exams" | τ²-bench runs only on the tier-1 files of the 2B and 4B. The 9B sits two exams and skips StateCarry's 64k length (PREREGISTRATION Decision 10; configs/study.yaml `benches_by_model`). | "We use three exams, like a driving test." |
| 2 | Technical cut 3:01–3:22 | Draws 8 GGUF + 11 MLX = 19 recipes for each of the 2B, 4B and 9B; "19 recipes: 8 GGUF … and 11 MLX" | Only the 4B has 19. The 2B has 18, with no float32-head arm. The 9B has 15: no BF16, no DWQ and no float32-head (configs/grid.yaml, artifacts/SUMMARY.md). | Say "up to 19 recipes per size; on the 4B, 8 GGUF … and 11 MLX", and draw 8+10, 8+11 and 7+8. |
| 3 | Technical cut 3:31 and 3:47 | τ²-bench: "60 tasks across retail, airline and telecom"; StateCarry "at 4k to 64k tokens" | Neither line gives the scope: τ² runs on the 2B and 4B only, and the 9B stops at 32k. | Add "run on the 2B and 4B" to the τ² line and card, and "the 9B stops at 32k" to StateCarry. |

## Should fix: overstated or blurred

| # | Film, time | What it says | Problem | Fix |
|---|---|---|---|---|
| 4 | Technical cut 2:44 | "We state the questions, not the answers." | The pre-registration does state expected answers: H1 predicts that plain MLX 4-bit (gs32) shows more agent damage than Q4_K_M (§2). | "These are the questions. The main runs answer them." |
| 5 | E7 0:55 and on screen | "a second check, which re-draws the questions 10,000 times, must agree it isn't zero"; card "10,000 re-draws agree it isn't zero" | The rule is a 95% interval from 10,000 resamples that leaves out zero. That is not all 10,000 agreeing. | "…and almost all of those re-draws must land on the same side of zero." Card: "10,000 re-draws: clear of zero". |
| 6 | Technical cut 1:49 | "Labels lie." (and the chapter title "Labels lie: matching bpw") | It sounds like an accusation against one format, which goes against the even-handed tone. | "Same label, different size." |
| 7 | E8 1:05 | The verify screen shows "artifacts: model files match their fingerprints" | Plain `samebits verify` checks the artifact manifests. It re-hashes the model files only with `--deep` (verify.py, check 3). | Show `samebits verify --deep`, or change the row to "artifacts: every file record intact". |
| 8 | Everyday cut 3:59 | "whether packing makes slips like that more common" | It can be heard as "whether squeezing does", which is a different question. | "whether the way it's packed makes slips like that…" |

## House style (all five films)

- **Orange used for text.** The rule is that orange (#e8710a) is never text. Where it happens:
  - E6: "RUNS MLX FILES", and the orange "TIE" squares (they also hint that MLX is at fault).
  - Everyday cut: "MLX" at 1:34, the number-line labels at 1:59, the "MLX" box at 2:59.
  - Technical cut: the same diagrams, plus the "11 MLX" legend.
  - Both end cards: the "bits" in the wordmark.
  - Fix: ink-coloured text, with orange kept to shapes and borders at the same weight as GGUF's blue.
- **Text smaller than 28 px.**
  - E6: the footnote "Pre-study check · both engines at full size · 15 test prompts".
  - Everyday cut 2:45: the exam tags (BFCL v4, τ²-bench, StateCarry).
  - Technical cut: 1:33 "one file: weights + metadata + tokenizer", the bpw sub-labels at 1:59, and 6:03 "Either way: rerun the check yourself…", which also sits where the captions go.
  - E8 0:52: the "fingerprint = …" footnote, which is also very faint.
- **No credit card at the end.** E6, E7 and E8 end on their "Next time" card. The *Start here* films end on the wordmark and the GitHub address, with no credit.
- **Still titled "(draft)"** on the viewing page.
- **No claims-register rows** for any of their facts.
- **Thin frames.** A few sampled frames were nearly empty while the narration ran: everyday cut 1:55, 2:31 and 3:42, and technical cut 2:24. These may only be slow build-ins. E6's track scene is sparse, and its line about picking settings has no picture.

## Checked and correct

- **E6:** one gate (the proxy), the same word pieces for both engines, one checker, the same picking settings, the same tool on 15 of 15, word-for-word the same on 11, every split at an exact tie between MLX's top two words (NOTES.md).
- **E7:** the full-size models re-run on half the questions with new draws, the noise floor, and "reported plainly as no difference beyond luck".
- **E8:** frozen on 5 December 2026, public, dated notes for changes, hash-chained receipts, and verify scoring again, rebuilding and diffing to zero.
- **Start here:**
  - the $189 and $212 flights on both runtimes, with greedy BF16 parity;
  - 4B sizes: about 8.5 GB at full size (8.43–8.67), under 3 GB at Q4_K_M (2.82);
  - bits per weight: 5.19, 4.50 and 5.00;
  - the sampler order 0.7 → 20 → 0.8;
  - parity 15 / 14 / 11 with bf16 ties;
  - damage within a runtime, and the format effect as a difference in differences;
  - the placebo noise floor, 10,000 resamples and Holm over 12 tests;
  - the M5 Pro with 24 GB, prereg-v1, and content hashes with a public ledger the same day.

## How they can be fixed

Duet's project files aren't on this Mac, so the films can't be patched in place. There are two routes:
- **Rebuild in `video/kit`:** the same look as E1–E5, credit cards, captions, and claims rows from C068 on.
- **Fix in Duet:** paste this fix list into Duet.
