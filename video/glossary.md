# Glossary: the plain line and the precise line

Videos say the **plain** line. The **precise** line is what the plain one must never contradict; a reviewer checks
each plain line against it. Episode numbers refer to the "terms made simple" series (E1 to E9); SI and ST are the two Start here films (everyday and technical cut).

| Term | Plain line (say this) | Precise line (check against this) | Source | Ep. |
|---|---|---|---|---|
| AI model | A program that learned from a huge amount of text and predicts the next word. | A neural network that outputs a probability for each next token. Here: Qwen3.5 dense instruct at 2B, 4B and 9B parameters. | PREREGISTRATION §3.1 | E1 |
| Weights | The billions of numbers a model learned. They are the model. | The trained parameters; the BF16 reference stores each in 16 bits. | manifests | E2 |
| AI agent | An AI that doesn't just answer: it acts, by using tools like search, forms and bookings. | A model run in a loop: it may emit structured tool calls, gets the tool results back, and continues until the task is done. | PREREGISTRATION §1 | E1 |
| Tool call | The agent's request to use a tool, written in a strict format, like filling in a form. | A function name plus JSON arguments, read by Format Parity' one shared parser. | `src/samebits/toolparse.py` | E1 |
| Quantization | Rounding the model's numbers so they take less memory, like saving a photo smaller. | Storing weights in fewer bits (3 to 8 here) with a format-specific scheme of groups, scales and codebooks. | `configs/grid.yaml` | E2 |
| Bits per weight | How much memory each of the model's numbers takes, on average. Fewer bits, smaller file. | Measured per file: total bits over total parameters (`bpw_all` in each manifest). | `artifacts/*/*.manifest.json` | E4 |
| GGUF | One popular way to pack a model, used by llama.cpp and apps built on it. | llama.cpp's file format: K-quants and I-quants, optionally calibrated with an importance matrix (imatrix). | `configs/grid.yaml` | E3 |
| MLX | Apple's own way to pack and run models on Mac chips. | Apple's array framework; mlx-lm quantization: affine with group size 32 or 64, mxfp4, mixed 4/6 bit, DWQ. | `configs/grid.yaml` | E3 |
| Engine (runtime) | The program that opens the file and runs the model. | llama.cpp (commit `1715275`, Metal build) or mlx 0.32.5 with mlx-lm 0.32.2, pinned for the whole study. | PREREGISTRATION §3.2 | E3 |
| Reference | The best-quality file of the model, which we compare against: full size for the 2B and 4B, an 8-bit file for the 9B. | BF16 for the 2B and 4B; Q8_0 or MLX 8-bit for the 9B; always within the same engine. | PREREGISTRATION §2 | E4 |
| Matched size | We pair files by their measured size, not by the number on the label. | The primary pair is GGUF Q4_K_M against MLX 4bit-gs32, the nearest measured bpw (4B: 5.19 and 5.00). | Decision 7 | E4 |
| Damage | How much worse the packed model does than its own full-size version. | score(reference) minus score(quant), within the same engine. | PREREGISTRATION §2 | ST, V4 |
| Format gap | Does one way of packing lose more than the other, at the same size? | damage(MLX quant) minus damage(GGUF quant) at matched measured bpw, with a 95% CI (H1). | PREREGISTRATION §2, PLAN §3 | ST, V4 |
| Agent retention | The share of its skill a packed model keeps. | mean(quant) over mean(reference), same engine, with a paired-bootstrap ratio CI. | Decision 16 | V4 |
| Benchmark (exam) | A fixed set of tasks with known right answers, the same for every model. | A versioned item list with an official or pre-registered scorer; item lists frozen at `prereg-v1`. | Decision 10 | E5 |
| BFCL | An exam of tool use: call the right tool with the right details, or no tool when none fits. | Berkeley Function Calling Leaderboard v4; a seeded, stratified 216-item subset; official scorer. | Decision 10 | E5 |
| τ²-bench | A customer-service exam: a simulated customer chats with the agent, and the shop's records must end up right. | Retail, airline and telecom, 60 tasks; a Gemini user simulator at temperature 0; judge-free scoring; pass^1. | Decisions 4, 6, 10 | E5 |
| StateCarry | Our own memory exam: after many turns of filler, use a record's latest details, not old ones. | StateCarry v2: 150 tasks at 4k to 64k tokens of context; the final call needs three current values of one record. | Decision 19 | E5 |
| Fair race (parity) | Both engines get exactly the same input and are judged by the same referee. | The proxy sends identical token IDs (HF chat template and tokenizer) to both engines; one shared parser; same sampler order and stop tokens. | PREREGISTRATION §3.4, Decision 18 | E6, SI, ST |
| Noise floor | How much a score moves by luck alone when the same model runs twice. | The larger bound of the 95% CI of the seed-0 against seed-1 placebo contrast on the noise-floor half. | Decision 16 | E7, SI, ST |
| Pre-registration | Writing down the questions, the tests and the pass marks before the main tests begin. | `PREREGISTRATION.md` frozen at git tag `prereg-v1` (commit `ab167d4`, 2026-12-05), before any main-run data. | git tag | E8 |
| Hash chain | Each record carries a fingerprint of the one before it, so any later change shows. | Each trace event stores the hash of the previous event; each run's final hash goes into `LEDGER.md`. | PLAN §2 | E8 |
| `formatparity verify` | One command that re-checks everything from the raw records. | Checks the hash chains, recomputes the items table, rebuilds `claims.json` and diffs it with the published copy. | PLAN §2 | E8 |
| Proxy | The middle-man that turns each request into exactly the same word pieces for both engines. | Format Parity' proxy applies the HF chat template and tokenizer, sends token ids to llama-server or mlx-lm, decodes the output with the same tokenizer and parses it with one shared parser. | `../CLAUDE.md` rule 6; PREREGISTRATION line 279 | E6, ST |
| Word pieces (tokens) | The small pieces a sentence is cut into before the model reads it; each piece has a number. | Token ids from Qwen3.5's HF tokenizer at the pinned revision. | tokenizer | E6 |
| Sampler and seed | The rules an agent uses for its small random choice of next word, and the starting point of that randomness. | Temperature 0.7, then top-k 20, then top-p 0.8, the same stop tokens; the per-request seed comes from (run seed, prompt). | PREREGISTRATION lines 20, 287 | E6, E7, ST |
| Re-draw (bootstrap) | Re-pick the questions at random thousands of times, to see whether a difference holds up. | Paired, stratified percentile bootstrap with 10,000 resamples of items, plus a sign-flip permutation test. | PREREGISTRATION lines 40, 316 | E7, ST |
| No difference beyond luck | What we say when a difference misses either check. It is still reported. | The CI includes 0 or the estimate is inside the noise floor; nulls get the same prominence. | PREREGISTRATION lines 49, 256 | E7, SI |
| Dated note (deviation) | Any change after the freeze, written down with its date and whether it came before or after the data. | A row in the PREREGISTRATION §8 deviation log. | PREREGISTRATION §8 | E8, SI, ST |
| Ledger | The study's list of every run, with each run's last fingerprint. | `LEDGER.md`: one row per run with its `trace_last_hash`. | PLAN §2 | E8, ST |
| Decision tokens | The few words in a tool call that decide what happens: the call itself, the tool's name, an argument's value. | The tokens behind tool-call recall and abstention, tool name and argument values (H3). | PREREGISTRATION H3 | ST |
| Group and scale | Weights are rounded in small groups, each group with its own scale to undo the rounding. | Per-group scales (MLX affine quantization at group size 32 or 64; GGUF K-quants also store per-block scales). | E4 C043 | ST |
| Parity gate | The setup check that both engines behave the same at full size before the study starts. | Gates G1 to G4 on the 4B at BF16, all passed: 15/15 same tool, 14/15 same arguments, 11/15 token-identical. | `../results/parity/NOTES.md` | E6, ST |
| Holm correction | A stricter pass mark when many questions are tested at once, so one lucky result can't sneak through. | Holm step-down over a family of 12 core tests, α = 0.05. | PREREGISTRATION line 55 | ST |
| Hybrid layers | In these models, three of every four layers use a cheaper kind of attention. | Qwen3.5's `layer_types` repeat linear_attention (Gated DeltaNet) three times, then full_attention. | PREREGISTRATION line 261; model `config.json` | ST |

## Words to avoid in the videos

| Avoid | Say instead | Why |
|---|---|---|
| "compressed" for quantized | "packed" or "rounded" | Compression suggests zip files that unpack losslessly |
| "brain" for model | "the AI" or "the model" | Overclaims; invites robot-brain imagery |
| "accuracy dropped" (before Phase 5) | "might do the job differently" | No result may be implied before `claims.json` |
| "MLX is worse / GGUF is better" | the question form only | The study has not answered it; the answer may be "no difference" |
| "4-bit file" as if exact | "a 4-bit file measures about 5 bits" | Labels and measured size differ (Decision 7) |
