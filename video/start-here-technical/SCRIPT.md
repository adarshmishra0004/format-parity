# SCRIPT — Format Parity Start here, technical cut: "Same model, two formats"

**Voice:** Draft: Kokoro `af_heart` at speed 0.9, recorded on this Mac by `kit/make_voice.py`. Final: the series voice, once the user picks it.
**Voice direction:** Clear and even, a little brisker than the episodes. No hype.
**Facts:** see BRIEF.md, the claims register and `../duet-films-review.md`.
**Spoken spellings:** names and numbers are spelled for the voice and shown as written through DISPLAY in scenes.py.

Each four-space-indented paragraph is one scene's narration; make_voice.py records it sentence by sentence.

---

## Line 1 — The parity slip (Scene 1)

    During our parity check, Kwen three point five, four B, at B F sixteen, was asked to book the cheapest flight: a hundred and eighty-nine dollars, or two hundred and twelve dollars. On both runtimes, llama dot C P P and M-L-X, it booked the two hundred and twelve dollar one. Same wrong booking, at full precision: that's what parity should look like. So it's not a quantization result. It's the kind of decision we measure.

## Line 2 — The question (Scene 2)

    The question: once you quantize, does the format change decisions like this one?

## Line 3 — Bits and groups (Scene 3)

    A model is its weights, and our four B has over four billion. At B F sixteen, sixteen bits per weight, that's about eight and a half gigabytes. Quantize to about five bits per weight, and it's under three. Each weight is rounded to a small grid of values, with a scale stored for every group of weights. Fewer bits, more rounding error. The question is where that error lands.

## Line 4 — Decision tokens (Scene 4)

    Chat tolerates noise. Tool calling doesn't. A tool call is structured output: a function name and typed arguments. A few decision tokens carry the outcome: the call opener, the tool name, an argument value. Flip one, and the agent does the wrong thing, confidently.

## Line 5 — Two stacks (Scene 5)

    On Apple Silicon, there are two main stacks. G-G-U-F, run by llama dot C P P on Metal: one file holding the weights, metadata and tokenizer. And M-L-X, Apple's array framework, run through M-L-X L-M: a folder of weights plus config. Same base model, different quantization recipes and kernels.

## Line 6 — Same label, different size (Scene 6)

    Same label, different size. Q four K M measures about five point two bits per weight on our four B, because it keeps the embeddings and the output head at Q six K. M-L-X four-bit, at group size sixty-four, measures four point five. So our primary pair is Q four K M against M-L-X four-bit at group size thirty-two, which measures five point oh, and we report the gap that's left. The default-recipe pair stays in, as a secondary comparison.

## Line 7 — Six questions (Scene 7)

    We pre-registered six questions. Do the runtimes differ even before quantization? At matched size, does the format matter? Does calibration help: eye-matrix on one side, D-W-Q on the other? Is the damage concentrated on decision tokens? Does it grow with context length, or shrink with model size? These are the questions, and the main runs answer them. A null result gets the same prominence as any other.

## Line 8 — Models and recipes (Scene 8)

    The models: Kwen three point five at two, four and nine billion parameters, Apache two, at pinned revisions. They're hybrids: three in every four layers use Gated DeltaNet linear attention. Each size gets up to nineteen recipes. On the four B: eight G-G-U-F, from B F sixteen down to Q three K M, and eleven M-L-X, including group sizes thirty-two and sixty-four, D-W-Q and M-X-F-P four. The references are B F sixteen, except for the nine B, which uses eight-bit: at B F sixteen, it doesn't fit in our twenty-four gigabytes of unified memory, on an M five Pro.

## Line 9 — Benchmarks (Scene 9)

    There are three benchmarks, starting with B-F-C-L v four: a two hundred and sixteen item stratified subset. Tau two bench: sixty tasks across retail, airline and telecom, with a simulated user and judge-free scoring, run on the two B and four B. And State Carry, our own: a hundred and fifty tasks where the final call needs three current values of one record, buried under filler, at four k to sixty-four k tokens. The nine B stops at thirty-two k.

## Line 10 — Fairness (Scene 10)

    Fairness is engineered. One proxy applies the original Hugging Face chat template and tokenizer, so both runtimes get identical token IDs. Outputs are decoded by the same tokenizer, and parsed by one shared parser. The sampler is the same, in the same order: temperature zero point seven, top-k twenty, top-p zero point eight, with the same stop tokens. Thinking is off, tool choice is never forced, and there's no constrained decoding. Seeds are derived per prompt, so every config gets the same seed for the same prompt.

## Line 11 — The parity gate (Scene 11)

    The parity gate, on the four B at B F sixteen, passed: same tool on fifteen of fifteen prompts, same arguments on fourteen, token-identical on eleven. Every divergence was an exact tie in M-L-X's bfloat sixteen logits.

## Line 12 — Damage and the decision rule (Scene 12, the held frame)

**Delivery:** Steady. This is the analysis in one breath.

    Damage is measured within a runtime: reference score minus quantized score. The format effect is a difference in differences: M-L-X's damage minus G-G-U-F's damage. The noise floor is a placebo: the same reference, run with two seeds, on half the items. An effect counts only if its paired bootstrap interval, from ten thousand resamples, excludes zero and clears the floor, with Holm correction across twelve core tests.

## Line 13 — Freeze and provenance (Scene 13)

    All of this was frozen on the fifth of December, twenty twenty-six, at git tag pre-reg v one, before any main-run data: the protocol, the item lists and the analysis code. Changes since are dated amendments, each saying whether it came before or after the data. Every model file, item list, prompt and config is content-hashed. Traces are hash-chained, and each run's final hash goes into the ledger. Format parity verify checks the chains, rescores every item, and rebuilds claims dot JSON, which must match byte for byte.

## Line 14 — Payoff (Scene 14)

    So the payoff is a practical answer: at the same memory budget, does your choice of format matter for agents, and if it does, which decisions break? The runs are done, and you won't have to take our word for it. The results film is next. This is Format Parity.
