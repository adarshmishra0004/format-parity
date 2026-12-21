# Outreach plan

> **Superseded for the launch (2026-12-14):** the ready-to-send drafts, the day-by-day sequence and the target list now live in the "Launch kit (14 Dec)" tab of the author's "SameBits launch and visibility plan" doc. This file stays as the ground rules.

Who should hear about the study, where, and in what order. **No message is drafted yet**: every message waits for
the analysis, and every number in one is copied from the published site, which reads `claims.json`. Nothing is
posted or sent without the author's go-ahead, one channel at a time.

This file is a working note. The Pages workflow does not publish it.

## Ground rules

- **Same message whatever the result.** A null result ("no difference beyond noise") gets the same channels and the
  same prominence as a positive one (PREREGISTRATION §2). Do not choose channels after seeing the answer.
- **Lead with what a reader can use**: the "which file should I use on my Mac?" table and Figure 1, then the
  method, then the proof (`prereg-v1`, `samebits verify`).
- **Tell the projects we measured before the public does**, so they can point out a factual error first.
- **Public channels only**: GitHub Discussions or issues, the project's own forum or Discord, its official account.
  No private addresses scraped from anywhere. Check every handle and channel just before use; the names below
  are where to look, not verified contacts.
- **Each community's rules come first**: r/LocalLLaMA's self-promotion rules, Hacker News' guidelines (no asking
  for votes), one post per place, no cross-posting the same text everywhere, reply to comments.
- **State the scope plainly in every post**: one Mac (M5 Pro, 24 GB), one model family (Qwen3.5 2B/4B/9B),
  pinned runtime versions, judge-free τ² scoring.

## Targets

### A. Projects the study measures (heads-up before launch)

| Who | Why they care | Where |
|---|---|---|
| **MLX team** (Apple, `ml-explore/mlx`, `ml-explore/mlx-lm`) | Their quantization formats (affine gs32/gs64, mxfp4, DWQ, mixed) are half the comparison | GitHub Discussions on `ml-explore/mlx` or `mlx-lm` |
| **llama.cpp / ggml** (`ggml-org/llama.cpp`) | Their formats (K-quants, I-quants, imatrix) are the other half; the study also documents the Metal prefill vs one-token kernel rounding found while building H3 | GitHub Discussions on `ggml-org/llama.cpp` |
| **Qwen team** (`QwenLM`, Hugging Face org `Qwen`) | Their Qwen3.5 small models are the subject; the hybrid Gated-DeltaNet layers are part of the finding | GitHub (`QwenLM`), the Hugging Face model pages' Community tab, their official X account |

### B. Tools and publishers that choose a format for users (after launch)

| Who | Why they care | Where |
|---|---|---|
| **LM Studio** | Ships both MLX and GGUF on the Mac and lets users pick: the result is directly about their choice screen | their Discord or GitHub (`lmstudio-ai`), official X account |
| **Ollama** | GGUF-based, also runs on Apple Silicon; the recommendation table speaks to their defaults | GitHub Discussions (`ollama/ollama`), Discord |
| **Hugging Face** | Hosts the files, the dataset and the paper page | Hugging Face Papers page for the arXiv paper, a community article, the dataset card |
| **Quant publishers**: `mlx-community`, `unsloth`, `bartowski` (Hugging Face) | They publish the files people download; the matched-size finding and the bpw measurement concern them | Community tab of their Hugging Face pages |
| **Benchmark maintainers**: BFCL (Gorilla, Berkeley), τ²-bench (Sierra) | The study uses their benchmarks, with a documented judge-free adaptation for τ² | GitHub Discussions or issues on `ShishirPatil/gorilla` and `sierra-research/tau2-bench` |

### C. Communities (launch day)

| Where | Audience | Form |
|---|---|---|
| **r/LocalLLaMA** | The core audience: people running quantized models locally, many on Macs | One text post: the answer, Figure 1, the recommendation table, links to the site and the repo |
| **Hacker News** | Engineers, broader reach | One link submission to the site, with a plain title; the author answers questions in the thread |
| **X** | ML practitioners, and the MLX, llama.cpp and Qwen people themselves | A short thread: Figure 1, the gap, one trace diff, the table, the links |
| **LinkedIn** | Professional network (planned in PLAN.md §5) | One post and a 6–8 slide carousel cut from the same figures |
| **arXiv** | Researchers; makes the work citable | cs.LG, cross-listed to cs.CL |

### D. Later

| Where | When |
|---|---|
| Newsletters and blogs that cover local models (for example Simon Willison's blog, Latent Space, Ahead of AI, Interconnects) | Only if the communities show interest; one short note each, never a mass mailing |
| A workshop on efficient ML or agents | Pick by deadline at the time |
| The explainer video (Phase 7) | When it exists: a second, smaller round on the same channels |

## Order

| When | Step | Done when |
|---|---|---|
| Before launch | Site live with real `claims.json`; dataset with DOI; repo tagged; `samebits verify` passes on the published files | all links on the site work |
| Before launch | Submit to arXiv (a first-time submitter may need an endorsement for cs.LG: start this early). Time it so the listing appears Tuesday to Thursday | arXiv ID known |
| Launch − 2 days | Heads-up to group A, in their public channels: what was measured, the link, an invitation to flag errors | any factual correction is made on the site |
| Launch day (morning, US time) | r/LocalLLaMA, then X, then Hacker News, then LinkedIn; the Hugging Face Papers page once arXiv lists the paper | posted; the author follows the threads for the day |
| Launch + 1–2 days | Hugging Face community article; dataset card linked from the paper page | published |
| Launch + 3–14 days | Group B: LM Studio, Ollama, quant publishers, benchmark maintainers, each with the part that concerns them | one note each |
| Later | Group D | as it fits |

## Still to do (after the analysis)

- [ ] Draft each message from the finished site, with numbers copied from it, and get the author's OK for each.
- [ ] Confirm every channel and handle above is current.
- [ ] Prepare the images: Figure 1, Figure 3, one trace diff, the recommendation table, sized for each platform.
- [ ] Decide who answers questions in the threads, and for how long.

## Which link to send whom (updated 2026-12-12)

The site root is the playable paper (bet, watch, play, check); `report.html` is the full report.

- Readers without ML background (newsletters, LinkedIn, general tech press): the site root. It opens on the bet and
  the everyday film. To send one idea only, link a single episode: `<site>/#film=e2-quantization` (any film id from
  `assets/media.js`).
- Practitioners (r/LocalLLaMA, LM Studio, Ollama, model uploaders): `<site>/?detail=full#watch` (the technical cut
  and the builders' notes), then `report.html#results` once results exist.
- Maintainers and researchers (MLX, llama.cpp, Qwen, benchmark authors, Hacker News): `report.html?detail=full#question`,
  which opens every technical section, plus `preregistration.html`.
- For posts: the "Pass it on" section at the bottom of the site has two ready-made posts (for everyone, for builders),
  a 1200×627 share card and the 20-second teasers (square for feeds, vertical for stories). None states a result;
  write the results post only from `claims.json`, after the analysis.
