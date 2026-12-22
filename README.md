# Format Parity

[![It’s not the format. It’s the bits. A pre-registered study of MLX and GGUF files as AI agents on a Mac.](site/publication/assets/og.png)](https://adarshmishra0004.github.io/format-parity/)

**Same weights, same bits, different agent?** This study tests whether MLX and GGUF copies of the *same* model behave differently as tool-using agents on a Mac. The questions, guesses and decision rules were [frozen in public](../../tree/prereg-v1) before the main runs.

**[Visual tour](https://adarshmishra0004.github.io/format-parity/)** · **[Five-minute report](https://adarshmishra0004.github.io/format-parity/summary.html)** · **[Full report](https://adarshmishra0004.github.io/format-parity/report.html)** · **[Try it yourself](https://adarshmishra0004.github.io/format-parity/lab.html)** · **[Pre-registration](https://adarshmishra0004.github.io/format-parity/preregistration.html)**

## What we found

- **It’s not the format.** At the same real size, none of the 8 registered format tests found a gap beyond run-to-run noise. The closest call, the 9B on long-chat memory, did not survive the correction for multiple tests.
- **“4-bit” is not one size.** The 4B files sold as “4-bit” keep 4.25 to 5.19 real bits per weight.
- **A tool-calling test can miss the damage.** The three common 4-bit files of the 4B kept 96 to 102% of its tool-calling score. The weakest, MLX’s default, kept 75.5% of its long-chat memory score.
- **Careful shrinking came out ahead.** Calibrated files kept more than plain files of the same size in 8 of 8 comparisons, though each single difference is within noise.
- **MLX was faster.** At equal size it wrote 12 to 23% faster and read prompts 50 to 63% faster.

The first finding is a registered test; the others are measurements from the same runs. **Scope:** one Mac (M5 Pro, 24 GB), one model family (Qwen3.5 2B, 4B and 9B), pinned runtimes, three benchmarks (BFCL v4, τ²-bench and StateCarry). No gap found is not proof of no gap. The numbers above are copied from [`claims.json`](site/publication/data/claims.json), which the frozen analysis code builds.

## Check it yourself

`formatparity verify` rebuilds `claims.json` byte for byte from the raw run records. Those records are not public yet: they will be released as a dataset with a DOI, and this page will link to it. Until then you can read:

- the [pre-registration](PREREGISTRATION.md), with every later deviation dated in section 8
- the [run ledger](LEDGER.md), one hash-chained line per run (88 runs)
- the [analysis code](src/samebits/analysis) and its tests

Found a mistake? Please [open an issue](../../issues).

## How it stays fair

```
benchmark ──OpenAI chat API──▶ samebits.proxy ──token IDs──▶ llama-server (GGUF)
                                    │                     └─▶ mlx-lm (MLX)
              HF chat template + HF tokenizer + one tool-call parser + JSONL traces
```

Runtimes only ever see token IDs, and only ever return token IDs. Templating, decoding and tool-call parsing are shared code. That way a difference between two configs comes from the quantized weights, not from plumbing. Before any benchmark runs, `scripts/run_parity.sh` checks that BF16 llama.cpp and BF16 MLX are a fair baseline.

## What is in this repository

| Path | What |
|---|---|
| [`src/samebits/`](src/samebits) | the study code: the proxy, chat rendering, tool-call parser, runtimes, benchmarks and analysis |
| [`site/publication/`](site/publication) | the website: plain HTML, CSS and JS, no build step |
| [`configs/`](configs) | pinned models, the quantization grid and the study settings |
| [`artifacts/`](artifacts) | a manifest for every model file: recipe, size and hash |
| [`data/statecarry/`](data/statecarry) | StateCarry, the study’s own long-chat memory test |
| [`video/`](video) | the source of the explainer films |
| [`PLAN.md`](PLAN.md), [`docs/`](docs), [`READING_LIST.md`](READING_LIST.md) | the research plan, working notes and prior work |

*During the study this project was called samebits. The pre-registration and the code still use that name, and `samebits` still works as a command. It has no link to SameBits (samebits.com).*

## Run it

Model files live outside the repository, in `~/llm-models/samebits/{hf,gguf,mlx}` (override with `MODELS_DIR`).

<details>
<summary>Setup</summary>

```bash
brew install cmake
git clone --depth 1 --branch v1.1.0 https://github.com/ggml-org/llama.cpp.git third_party/llama.cpp
cmake -S third_party/llama.cpp -B third_party/llama.cpp/build -DGGML_METAL=ON -DLLAMA_CURL=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build third_party/llama.cpp/build -j --target llama-server llama-quantize llama-imatrix llama-perplexity llama-tokenize
uv venv .venv --python 3.12 && uv pip install --python .venv/bin/python -r requirements/main.lock.txt && uv pip install --python .venv/bin/python -e . --no-deps
uv venv .venv-convert --python 3.12 && uv pip install --python .venv-convert/bin/python -r requirements/convert.lock.txt && uv pip install --python .venv-convert/bin/python -e third_party/llama.cpp/gguf-py --no-deps
```

Exact package versions are locked in `requirements/*.lock.txt`. There are two Python environments because the llama.cpp converter pins transformers 4.57 while mlx-lm needs transformers 5.7 or newer.

</details>

<details>
<summary>Convert a model, check the runtimes, serve one file</summary>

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

</details>

## Cite

GitHub’s “Cite this repository” button reads [`CITATION.cff`](CITATION.cff). In short: Adarsh Mishra (2026), *It’s Not the Format, It’s the Bits*, https://adarshmishra0004.github.io/format-parity/report.html

## Declarations

- **Author:** Adarsh Mishra, independent researcher. This is not work for, or on behalf of, any employer.
- **Funding:** none. The author paid for everything: the Mac the study ran on and the Gemini API calls for τ²-bench's simulated customer.
- **Competing interests:** the author declares none.
- **Use of AI:** Claude models from Anthropic (Opus and Sonnet, through Claude Code) wrote most of the code, ran the pipeline under the author's direction, and drafted the report, site and films. The author set the question, approved the design and the pre-registration, checked the results and the wording, and is responsible for all of it. No result number was written by an AI: each comes from `data/claims.json`. A pinned Gemini model (`gemini-3.5-flash-lite`) plays τ²-bench's customer and judges nothing. Film voices: Kokoro, run locally.

## Licence

Code: [MIT](LICENSE). Text, figures, films and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (credit Adarsh Mishra). Benchmark items keep their own licences: BFCL (Apache 2.0) and τ²-bench (MIT).
