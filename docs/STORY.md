# The story: how the results are told

One brief for every public surface: the front page, the report, the results films, the posts. It decides **what we
say, in what order, to whom, and how strongly**. It holds no result number: every number on a surface is read from
`data/claims.json` by code, through the claim ids named here. Written by the master on 2026-12-14, after the analysis.

## The rule that sits above the hook

The study is pre-registered. Its value to a reader, a company or a reviewer is that **nobody can knock a sentence
down**. So the hook has to be true as written:

- **Confirmatory** (registered test, registered rule): say it plainly, as a result.
- **Descriptive** (a measured number, no test needed: bits per weight, speed, retention): say it as a measurement,
  "in our runs", with its interval where it has one.
- **Exploratory** (a pattern seen after the data): say "a lead", "in our runs", "not a registered test". Never put an
  exploratory pattern in a headline on its own.
- Scope in every surface, once and visibly: one Mac (M5 Pro, 24 GB), one model family (Qwen3.5 2B, 4B, 9B), pinned
  runtime versions.

## The headline

> **It's not the format. It's the bits.**
> At the same real size, MLX and GGUF copies of the same model are equally good agents, and MLX runs them faster on
> a Mac. What changes an agent is how many bits it really keeps, how carefully it was shrunk, and which skill you test.

The primary answer (no format effect) leads, as the pre-registration requires, and it is turned into what a reader
can use. "Short answer: it doesn't" stays true, but it ends the story too early; the headline above starts it.

## The findings, in the order we tell them

Each finding has: the plain line (New to AI lens), the builder line (I build with AI lens), its status, and the claim
ids its numbers come from. `{…}` marks a number filled from claims.json.

### 1. Same bits, same agent (confirmatory, the answer)
- **Plain:** Packed to the same real size, the two copies did the same work equally well. None of the 8 registered
  comparisons found a gap beyond run-to-run noise. Unpacked, the two programs are twins (6 of 6).
- **Builder:** H1 not supported at any size: format effects {H1/<size>/<bench>} with 95% CIs, none clears the noise
  floor and Holm. H0-runtime holds in 6/6 cells. BFCL intervals rule out an MLX penalty larger than {upper CI} pp.
- **Ids:** `H1`, `H1/<size>`, `H1/<size>/<bench>`, `H0-runtime/<size>/<bench>`, `floor/...`.

### 2. "4-bit" is not one size (descriptive)
- **Plain:** In the 4B, files sold as "4-bit" really keep between {min} and {max} bits per weight (the range is the
  4B's: Q4_K_M is 5.40 at 2B and 5.06 at 9B). Compare two files with the same label and you may be comparing sizes,
  not formats.
- **Builder:** Measured bpw: Q4_K_M {bpw/qwen35-4b/gguf/Q4_K_M}, MLX 4-bit gs64 (the default) {…}, gs32 {…},
  mxfp4 {…}. Along the 4B bit-width curves, at equal real bits the two formats' damage was within noise at every
  point compared ({count} of {count}, from {min bpw} to {max bpw} bpw, BFCL and StateCarry; descriptive).
- **Ids:** `bpw/<model>/<runtime>/<quant>`; `H1-robustness/4B/<bench>/bpw<x>/difference` (count the points whose CI
  excludes 0, by code).
- **Do not say** "most online comparisons are wrong": we did not measure other people's comparisons.

### 3. The standard test can't see the damage (descriptive, with intervals)
- **Plain:** With the three common 4-bit recipes (GGUF Q4_K_M, MLX 4-bit at groups of 32 and 64), the 4B still
  picked and called tools almost as well as the original ({retention BFCL range}). But on remembering facts across a
  long chat the weakest of them kept {gs64 statecarry}: about a quarter of that skill gone. A tool-calling benchmark
  alone would have called these files fine. (MLX mxfp4, also a 4-bit file, lost more on both tests: never say "at
  most" for the three.)
- **Builder:** 4B plain 4-bit files: BFCL retention {Q4_K_M, gs32, gs64} vs StateCarry retention {same}; the gs64 and
  gs32 StateCarry intervals exclude 1. Test the skill your agent needs; multi-turn state is the one that breaks.
- **Ids:** `retention/qwen35-4b/<runtime>/<quant>/{bfcl,statecarry}`.
- **Do not say** "BFCL is broken"; say "single-call tool tests miss this kind of damage".

### 4. Careful shrinking is a free upgrade (descriptive pattern, 8 of 8)
- **Plain:** Files made with calibration (imatrix for GGUF, DWQ for MLX) kept more skill than the plain ones in all 8
  comparisons we have (2 sizes × 2 formats × 2 tests), at the same size on disk. Biggest case: the 2B GGUF kept
  {cal} instead of {plain} of its memory skill.
- **Builder:** Calibrated vs plain retention, 2B and 4B, both formats, BFCL and StateCarry. Most single comparisons
  are within noise; the direction is 8 of 8. H2 itself was "not applicable" (its condition, an H1 gap, did not
  occur), so this is a descriptive pattern, not the H2 test.
- **Ids:** `retention/<model>/gguf/Q4_K_M-imat/...`, `retention/<model>/gguf/Q4_K_M/...`,
  `retention/<model>/mlx/dwq-4bit-gs32/...`, `retention/<model>/mlx/4bit-gs32/...`; `H2/...` for the registered test.

### 5. MLX is faster on a Mac, at equal quality (descriptive)
- **Plain:** At equal size and equal skill, the MLX copy of the 4B wrote {MLX decode} words-pieces a second against
  {GGUF decode}, and read prompts {x}% faster. Agents reread long prompts every turn, so this is time saved on
  every step.
- **Builder:** Matched pair, median decode and prefill tok/s with quartiles, 4B and 9B. Peak memory is reported with
  its caveat (llama.cpp reserves the whole window at start).
- **Ids:** `cost/decode_tps/...`, `cost/prefill_tps/...` (or the ids the site already reads for the cost table).

### 6. Rerun noise is as big as the effects (descriptive)
- **Plain:** Running the very same uncompressed model again with a new random seed changed the outcome of {x}–{y}% of
  tool-calling items. Shrinking to 4 bits changed about as many. A leaderboard that ranks agents a few points apart
  from one run is mostly reading luck.
- **Builder:** Flip rates of the BF16 re-run (`flip_rate_baseline/...changed`) against the 4-bit files
  (`flip_rate/...changed`), per benchmark. This is why every gap here had to clear a measured noise floor.
- **Ids:** `flip_rate_baseline/...`, `flip_rate/...`, `floor/...`.

### 7. Agents fail by forgetting, in both formats (exploratory description)
- **Plain:** When the agents failed, they almost always picked the right tool and filled in a wrong value, often an
  old one from earlier in the chat (the seat 13D vs 24C example). Both formats, and the originals, fail this way.
- **Ids:** `decision/...` (wrong_tool, malformed, arg_exact), `statecarry_failures/...`; the real case from
  `data/answers.json`.

### 8. Where it breaks: small models, long chats (exploratory lead, labelled as one)
- **Plain:** At 2B, in long customer-service chats, the MLX 4-bit files broke the tool-call format far more often than
  Q4_K_M did. At 4B this disappears. We report it as a lead for a follow-up study, not as a result.
- **Ids:** `decision/qwen35-2b/<runtime>/<quant>/tau2/{malformed,loop,hallucinated_tool}`, `tau2_step_limit/...`.

### 9. Longer chats and bigger models (confirmatory nulls)
- H4: the gap does not grow from 4k to 64k tokens at any size (`H4/<size>`). This tests a public claim that MLX 4-bit
  breaks long-context agent work: not supported.
- H5: bigger is not steadily safer; the 4B lost least (`H5`, `H5/damage/...`).

### 10. H3, inside the model (confirmatory: not supported overall; supported at 2B)
The verdicts, from the claims.json rebuilt on 2026-12-14 (`H3` "not supported", 1 of 3 sizes; `H3/2B` supported in
both runtimes; `H3/4B` MLX only, so not supported; `H3/9B` neither):
- **The question H3 asks** (PREREGISTRATION Decision 17): not whether the two formats disagree with each other, but
  whether **each 4-bit file, against the uncompressed original of its own runtime**, changes its top choice more
  often at decision tokens than at prose tokens the original was equally sure of.
- **Plain:** We also looked inside the model, word piece by word piece. We fed each shrunk copy and its own
  uncompressed original the same conversation and checked where the shrunk copy's first choice changed. In the
  smallest model (2B), shrinking changed the pieces that decide an action, such as which tool and which value, more
  often than ordinary words the original was just as sure of. That held in both formats. At 4B only the MLX copy
  showed it, and at 9B neither did. The bar we set in advance was 2 of 3 sizes, so the overall answer is no: it is a
  small-model effect.
- **Builder:** Teacher forcing on each size's shared trajectories (58 BFCL items + 15 τ² tasks; the 9B BFCL only).
  Per runtime, D = the 4-bit file's top-1 flip rate (against that runtime's own BF16 reference) on decision tokens
  minus on prose tokens, at matched reference-margin bins; a runtime passes if D clears its noise floor and its CI
  excludes 0; a size passes if both runtimes do. Values: `H3/matched/<size>/<runtime>` (estimate, CI, floor). The excess is under one percentage point where it appears. The MLX − GGUF difference in D
  (`H3/mlx_minus_gguf/<size>`) is descriptive and its CI includes 0 at every size: no format difference here either.
- **Tie-in (careful):** H3/2B is the registered, token-level counterpart of finding 8: small models are fragile
  exactly at decision points. But H3/2B holds in **both** formats, while the behavioural 2B τ² breakdown was seen
  in MLX 4-bit. Do not say H3 confirms an MLX problem.
- **Never say:** "H3 supported", "decision tokens break in quantized models" without the size, or any size result as
  the headline.

## Who it matters to, and what they can do

Every line here points back to a finding. No money or time savings are claimed that the study did not measure.

| Reader | What it means for them | Finding |
|---|---|---|
| **A business running AI privately on Macs** (clinics, law firms, field teams, support desks) | A 4B agent fits in under 3 GB on a laptop and keeps almost all its skill if you pick a calibrated file of about 5 real bits. Data never leaves the machine. Use MLX for speed. Before trusting it, test on long multi-step tasks like yours, more than once. | 2, 3, 4, 5, 6 |
| **App makers** (LM Studio, Ollama, anyone shipping a model picker) | Show real bits per weight, not "4-bit". Offer calibrated files first. For agent use, aim for about five real bits or more: in our 4B runs, the uncalibrated files below that lost the most memory skill. (Do not recommend gs32 over gs64 in general: it kept more at 4B, but at 2B and 9B the two were within noise of each other.) | 2, 4, 3 |
| **Model publishers** (mlx-community, bartowski, unsloth) | Publish the measured bpw beside every file; ship calibrated variants. | 2, 4 |
| **Benchmark makers and researchers** | Single-call tests miss state damage; single runs sit inside the noise. The pre-registration, hash-chained traces and one-command verify are a template anyone can copy. | 3, 6 |
| **Everyday Mac users** | Pick by real size, not the label; your assistant's weak spot is remembering what you changed mid-chat. | 2, 7 |

## Never say

- "MLX is worse" or "GGUF is worse" for quality (H1 not supported).
- "4-bit is fine for agents" without the skill and the size (finding 3).
- Anything about other models, other Macs, other runtimes or versions.
- A cause we did not test ("because Gated-DeltaNet…") outside a clearly marked "why might this be" note.
- Business figures we did not measure (no ROI, no dollar savings, no "x% of companies").
- An exploratory lead as a headline or a social-card line.

## What each surface does with this

- **Three ways in, one set of numbers.** The visual tour (`index.html`) for anyone; the short report
  (`summary.html`, five minutes) for a reader who wants the answers and the logic straight; the full report
  (`report.html`) for the technical reader. Each links to the other two.
- **Front page (visual tour), told as a story:** the question, then the headline as its answer; Part 1 what we
  measured (four frames); Part 2 the six questions, each with its guess, rule and answer; Part 3 finding 1 with the
  gap chart; Part 4 findings 2 to 6 as five short cards, the seat example, H3; Part 5 the "which file should I use"
  table and the "who it matters to" block; films; Part 6 the verify card. The pre-results bet is off the front page.
- **Short report:** the answer with four numbers; what we measured; how a difference counts; the six questions
  (guess and answer); findings 2 to 7; what to do; limits; verify.
- **Report:** Abstract and Discussion follow this order; Section 5 keeps the registered order (H0 to H5) for the
  record; a new "What this means in practice" section after Discussion carries the table above, with its findings.
- **Results films:** two cuts (`results-impact`, `results-technical`) telling findings 1 to 6 and H3 in this order,
  with the "who it matters to" close. Numbers through the claims register, from claims.json.
- **Posts:** the headline, one figure, the file table, the links. No exploratory line.
