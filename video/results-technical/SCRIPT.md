# SCRIPT — Format Parity results, technical cut: format, bits and noise

**Voice:** Draft: Kokoro `af_heart` at speed 0.9 (`kit/make_voice.py`). Final: the series voice, once the user picks it.
**Voice direction:** Even and exact, like reading a good methods section aloud. Numbers slowly; no hype.
**The one idea:** H1 is not supported at any size; what moves agent quality is real bits per weight, calibration and
the skill you test, and the noise floor is as big as the effects people usually report.
**Who watches:** people who build with local models: app makers, model publishers, benchmark makers, ML engineers.
**Brief:** `../../docs/STORY.md`. **Numbers:** `../results.py` reads every one from `../../data/claims.json`;
`python3 -I ../results.py check` proves the voice and screen match it.
**Length:** 6 min 49 s as built (939 spoken words; 372.4 s of speech, plus leads, tails and the held frame).
Lines 9 and 12 are the first to trim if a shorter cut is wanted.
**Spoken spellings:** numbers in words, shown as figures; "G-G-U-F", "M-L-X", "B-F-C-L", "Tau two bench",
"State Carry", "Q four K M", "M-X-F-P four", "D-W-Q", "Eye-matrix", "llama dot C P P"; "Qwen" as "Kwen";
"H zero" for H0; "two B / four B / nine B".

Each four-space-indented paragraph is one scene's narration; make_voice.py records it sentence by sentence.

---

## Line 1 — The question (Scene 1)

    If you ship an agent on a Mac, you choose a file format before you write a line of code: M-L-X or G-G-U-F. At the same real size, does that choice change how well the agent works? We wrote down how we'd judge the answer before we saw a single result.

## Line 2 — Scope (Scene 2) · the scope line, said once

    The setup: one Mac, an M five Pro with twenty-four gigabytes. One model family, Kwen three point five, at two, four and nine billion weights. Pinned versions of llama dot C P P and M-L-X. In all, thirteen thousand three hundred and ninety-six graded attempts.

## Line 3 — The matched pair (Scene 3)

    The primary pair: Q four K M against M-L-X four-bit, group size thirty-two. On the four B, that's five point one nine against five point oh oh bits per weight. Each file is judged against its own engine's reference; the nine B's is its eight-bit copy.

## Line 4 — The rule (Scene 4)

    Three benchmarks: B-F-C-L for tool calls, Tau two bench for customer-service chats, State Carry for facts that change mid-chat. The effect is a difference of damage: the M-L-X file's loss, minus the G-G-U-F file's. It counts only if its ninety-five percent interval excludes zero, clears a measured noise floor, and survives Holm correction across twelve tests.

## Line 5 — The answer (Scene 5, the held frame)

**Delivery:** Slow. A beat before "It's the bits."

    The answer, in one line. It's not the format. It's the bits.

## Line 6 — H1 and H0 (Scene 6) · confirmatory, finding 1

    H1, a format effect, is not supported at any size: all eight cells sit inside their noise floors. On B-F-C-L, the intervals rule out an M-L-X penalty bigger than eleven point four points at two B, five point eight at four B and three point seven at nine B. One cell leaned: the nine B on State Carry, at eleven point seven points. It stayed under its sixteen-point noise floor, a floor borrowed from the two B, with a Holm-corrected p of point one seven five, so by the sealed rule it is not an effect. And H zero holds: the two full-size references agree in six of six cells.

## Line 7 — Four-bit is not one size (Scene 7) · descriptive, finding 2

    Finding two: four-bit is not one size. On the four B, Q four K M keeps five point one nine bits per weight; M-L-X's default four-bit, group size sixty-four, four point five oh; group size thirty-two, five point oh oh; M-X-F-P four, four point two five. Pit the two defaults against each other, and you are comparing sizes, not formats.

## Line 8 — The blind spot (Scene 8) · descriptive, finding 3

    Finding three: a tool-calling test can miss state damage. The four B's plain four-bit files kept ninety-six to a hundred and two percent of their B-F-C-L score. On State Carry: ninety-one point two for Q four K M, eighty-six point two for group size thirty-two, and seventy-five point five percent for sixty-four, where the last two intervals exclude a hundred percent. At two B and nine B, more bits did not clearly mean more memory. Test the skill your agent needs.

## Line 9 — Calibration (Scene 9) · descriptive pattern, finding 4

    Finding four: calibration is a free upgrade. Eye-matrix for G-G-U-F, D-W-Q for M-L-X. At the same size on disk, the calibrated file kept more than the plain one in eight of eight comparisons. Most single gaps sit within noise; the direction is what holds. The largest gap: the two B's G-G-U-F on State Carry, seventy point six percent against thirty-eight point two. H2, the registered calibration test, was not applicable, because its trigger, an H1 gap, never happened. So this is a descriptive pattern, not H2.

## Line 10 — Speed (Scene 10) · descriptive, finding 5

    Finding five: at matched size, M-L-X is faster. Median decode on the four B: eighty-six tokens a second against sixty-nine. Prefill: two thousand four hundred and eighty-three against one thousand five hundred and forty-one. On the nine B, decode is fifty against forty-four.

## Line 11 — Noise (Scene 11) · descriptive, finding 6

    Finding six: rerun noise is as big as the effects. A second seed of the same full-size reference changed the outcome on nine point six to thirteen point one percent of B-F-C-L items; the four-bit files changed ten point six to seventeen point nine percent. That's why every gap had to clear a measured floor, and why, on test sets of this size, a single-run gap of a few points sits inside the noise.

## Line 12 — Context and size (Scene 12) · confirmatory nulls, H4 and H5

    Two more registered tests came back null. H4: the format gap does not grow with context, from four k to sixty-four k tokens; thirty-two k on the nine B. H5: bigger is not steadily safer; the four B lost least, in both formats.

## Line 13 — Inside the model (Scene 13) · H3, confirmatory: not supported overall; supported at 2B

H3 (PREREGISTRATION Decision 17): D = mean over episodes of (decision-token flip minus the prose flip rate at the
same reference margin), quant against the reference of the same runtime, matched pair. A cell is supported if D > 0,
its CI excludes 0 and D exceeds the floor; a size if both runtimes are; H3 if 2 of 3 sizes are. Values from
`H3/matched/<size>/<runtime>`; the MLX − GGUF difference `H3/mlx_minus_gguf/<size>` is descriptive. Never imply an
MLX problem: the 2B result holds in both runtimes.

    H3 looked inside the model. With teacher forcing, each four-bit file and its reference read the same recorded conversations, token by token. Did its top choice flip more often on decision tokens, tool names and argument values, than on prose the reference was equally sure of? At two B, yes, in both runtimes: by zero point six five points for G-G-U-F, interval zero point oh two to one point three five, and zero point nine two for M-L-X, interval zero point three three to one point five three. At four B only the M-L-X file passed; at nine B, neither; and the M-L-X minus G-G-U-F difference in D sits within noise at every size. The rule needs two of three sizes, so H3 is not supported.

## Line 14 — Who it matters to: the people who ship files (Scene 14)

    What to do with it. App makers: show real bits per weight, not "four-bit". For a four B agent, aim for about five real bits or more, calibrated where you can. Model publishers: print measured bits per weight beside every file, and ship calibrated variants. Benchmark makers: a tool-calling test alone can miss state damage, and single runs sit inside the noise.

## Line 15 — Who it matters to: teams running agents (Scene 15)

    Teams running agents privately on Macs: a four B is a file of under three gigabytes. Pick a calibrated file near five real bits, use M-L-X for speed, and test your own long tasks more than once.

## Line 16 — Close (Scene 16)

    It's not the format. It's the bits. The pre-registration, hash-chained traces and one-command verify mean anyone can check this work, or copy the method. Every number here rebuilds from the study's claims file. This was Format Parity.
