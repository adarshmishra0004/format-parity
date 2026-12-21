# Format Parity

**Same weights, same bits, different agent?** This pre-registered study measures whether MLX and GGUF quantizations of the *same* checkpoint behave differently as tool-using agents on Apple Silicon (Qwen3.5 2B, 4B and 9B; BFCL v4, τ²-bench and StateCarry; one Mac, pinned runtimes).

**Finding, in one line:** at matched size, we found no format gap beyond run-to-run noise. The report says what the number of bits did, and where the evidence is thin. Every number in it is read from [`claims.json`](site/publication/data/claims.json), which the frozen analysis code builds and `formatparity verify` rebuilds from the run records.

- The report, short report, visual tour and hands-on lab: [`site/publication/`](site/publication/) (open `index.html`; a public link comes at launch)
- Design and hypotheses, frozen at tag [`prereg-v1`](../../tree/prereg-v1) before the main runs: [`PREREGISTRATION.md`](PREREGISTRATION.md)
- Run ledger (one hash-chained line per run): [`LEDGER.md`](LEDGER.md)
- Research plan (architecture, proof, metrics, paper, phases): [`PLAN.md`](PLAN.md)
- Prior work: [`READING_LIST.md`](READING_LIST.md)
- Who builds what (master + phase sessions): [`docs/SESSIONS.md`](docs/SESSIONS.md)

*During the study this project was called samebits; the pre-registration and the code still use that name, and `samebits` still works as a command. It has no link to SameBits (samebits.com).*

## How it stays fair

```
benchmark ──OpenAI chat API──▶ samebits.proxy ──token IDs──▶ llama-server (GGUF)
                                    │                     └─▶ mlx-lm (MLX)
              HF chat template + HF tokenizer + one tool-call parser + JSONL traces
```

Runtimes only ever see token IDs, and only ever return token IDs. Templating, decoding and tool-call parsing are shared code. That way a difference between two configs comes from the quantized weights, not from plumbing. Before any benchmark runs, `scripts/run_parity.sh` checks that BF16 llama.cpp and BF16 MLX are a fair baseline.

## Layout

| Path | What |
|---|---|
| `src/samebits/proxy.py` | OpenAI-compatible proxy: one process per config |
| `src/samebits/chat.py` | message normalization and prompt rendering with the original HF template |
| `src/samebits/toolparse.py` | shared, schema-aware tool-call parser with diagnostics |
| `src/samebits/backends/` | `llamacpp` (llama-server `/completion` with token IDs), `mlx_backend` (in-process `generate_step`), `mock` |
| `src/samebits/parity.py` | BF16 runtime-parity check (collect, then compare) |
| `src/samebits/fixtures.py` | fixed parity prompts and tokenizer stress strings |
| `configs/models.yaml` | pinned checkpoints (Qwen3.5 2B / 4B / 9B) |
| `configs/grid.yaml` | quantization grid (draft; frozen after the pilot) |
| `scripts/` | download and convert, serve llama.cpp, run parity |
| `third_party/llama.cpp` | llama.cpp v1.1.0 (commit `1715275`), built with Metal |

Model files live outside the repo, in `~/llm-models/samebits/{hf,gguf,mlx}` (override with `MODELS_DIR`).

## Setup (already done on this machine)

```bash
brew install cmake
git clone --depth 1 --branch v1.1.0 https://github.com/ggml-org/llama.cpp.git third_party/llama.cpp
cmake -S third_party/llama.cpp -B third_party/llama.cpp/build -DGGML_METAL=ON -DLLAMA_CURL=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build third_party/llama.cpp/build -j --target llama-server llama-quantize llama-imatrix llama-perplexity llama-tokenize
uv venv .venv --python 3.12 && uv pip install --python .venv/bin/python -r requirements/main.lock.txt && uv pip install --python .venv/bin/python -e . --no-deps
uv venv .venv-convert --python 3.12 && uv pip install --python .venv-convert/bin/python -r requirements/convert.lock.txt && uv pip install --python .venv-convert/bin/python -e third_party/llama.cpp/gguf-py --no-deps
```

Exact package versions are locked in `requirements/*.lock.txt`. There are two Python environments because the llama.cpp converter pins transformers 4.57 while mlx-lm needs transformers 5.7 or newer.

## Use

```bash
.venv/bin/python -m pytest -q                      # unit tests (+ Qwen template tests once downloaded)
scripts/fetch_and_convert_bf16.sh qwen35-4b        # download a pinned checkpoint + BF16 GGUF + BF16 MLX
scripts/run_parity.sh qwen35-4b                    # BF16 llama.cpp vs BF16 MLX parity report -> results/parity/
```

Serving one config for a benchmark, e.g. GGUF Q4_K_M:

```bash
scripts/serve_llamacpp.sh ~/llm-models/samebits/gguf/qwen35-4b-Q4_K_M.gguf 8081 32768 &
.venv/bin/python -m samebits.proxy --backend llamacpp --llama-url http://127.0.0.1:8081 \
  --tokenizer ~/llm-models/samebits/hf/Qwen3.5-4B --config-id qwen35-4b/gguf/Q4_K_M \
  --temperature 0.7 --top-p 0.8 --top-k 20 --run-seed 0 --trace results/traces/qwen35-4b-gguf-Q4_K_M-s0.jsonl --port 8100
# then point the benchmark's OpenAI base URL at http://127.0.0.1:8100/v1
```

The MLX equivalent is `--backend mlx --mlx-model ~/llm-models/samebits/mlx/qwen35-4b-4bit-gs64`.

Each response carries a `samebits` field with parser diagnostics. Every request is also written to the JSONL trace (prompt hash, output token IDs, parsed calls, diagnostics, timings, optional top-N logprobs).

## Status

- [x] Pre-registration frozen at tag `prereg-v1` (2026-12-05)
- [x] Main study: 88 runs closed and verified (2026-12-13)
- [x] Analysis, report, site and explainer films (Phase 5 and 6)
- [ ] Dataset release with a DOI (traces, scored items, manifests)
- [ ] Public launch

## Declarations

- **Author:** Adarsh Mishra, independent researcher. This is not work for, or on behalf of, any employer.
- **Funding:** none. The author paid for everything: the Mac the study ran on and the Gemini API calls for τ²-bench's simulated customer.
- **Competing interests:** the author declares none.
- **Use of AI:** Claude models from Anthropic (Opus and Sonnet, through Claude Code) wrote most of the code, ran the pipeline under the author's direction, and drafted the report, site and films. The author set the question, approved the design and the pre-registration, checked the results and the wording, and is responsible for all of it. No result number was written by an AI: each comes from `data/claims.json`. A pinned Gemini model (`gemini-3.5-flash-lite`) plays τ²-bench's customer and judges nothing. Film voices: Kokoro, run locally.

## Licence

Code: [MIT](LICENSE). Text, figures, films and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (credit Adarsh Mishra). Benchmark items keep their own licences: BFCL (Apache 2.0) and τ²-bench (MIT).
