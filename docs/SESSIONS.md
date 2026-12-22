# How the work is split across sessions

**You talk to one session only: the master** (Opus, the session where this plan was made). The master:
1. launches each phase's worker sessions, with the right model already set;
2. is notified when they finish, and checks their gate itself rather than trusting their report;
3. launches the next phase.

| Phase | Session | Model | Runs |
|---|---|---|---|
| 1 Lock the design | `p1-models`: build every model file, with manifests and measured bpw | Sonnet 5.5 | wave A, in parallel |
| 1 Lock the design | `p1-bench`: BFCL / τ² / StateCarry adapters + the guarded Gemini client | Sonnet 5.5 | wave A |
| 2 Evidence | `p2-evidence`: hash-chained traces, manifests, runner, scoring, `verify` | Sonnet 5.5 | wave A |
| 2 Evidence | `p2-dashboard`: dashboard v0 (run health + item diff) | Sonnet 5.5 | wave A |
| 2 Gate | integration + 10% pilot, which measures hours and $ per cell | Sonnet 5.5 | after wave A |
| 2→3 beside the pilot | `p5-analysis`: the analysis code to freeze (Decision 16), staged in `staging/` | Sonnet 5.5 | parallel, no GPU |
| 2→3 after the pilot | `p5-analysis`: StateCarry version 2 (Decision 19), `docs/briefs/p2-statecarry2.md` | Sonnet 5.5 | CPU now; 2 GPU-hours after part D |
| 2→3 beside the pilot | `p5-mechanism`: H3 teacher-forcing feasibility + prototype → Decision 17 | Sonnet 5.5 | parallel, no GPU |
| 3 Freeze | review, final grid and budget (your OK), tag `prereg-v1` | **Opus (master)** | — |
| 4 Collect | priority-ordered batches, overnight | Sonnet 5.5 | long |
| 5 Analyze | statistics, figures, `claims.json`, mechanism study | **Opus** | — |
| 6 Publish | paper, public dashboard, dataset, LinkedIn | **Opus** | — |
| 7 Video | explainer | later | — |

## One session at a time (from 2026-12-03, at the user's request)
The usage limit stopped three parallel sessions at once. Until the freeze, only one worker runs; the next starts when the master has checked the one before.

1. **Done, checked by the master: `p2-fixes`** (Sonnet, fresh session): finish part D from [`briefs/p2-pilot-fixes-handover.md`](briefs/p2-pilot-fixes-handover.md), then its GPU re-validation. It replaces `p2-pilot`, whose history is full.
2. **Done, checked by the master: StateCarry version 2.** Levels 2, 3 and 4; the 150-task study set and its sha256 are in Decision 19 (`p2-statecarry`, then `p2-statecarry-set`).
3. **Done, checked by the master: analysis code, part B** (`p5-analysis-b`). The package is in `src/samebits/analysis/`, the null calibration in `docs/calibration.md`.
4. **Done, checked by the master: mechanism, part D** (`p5-mechanism-b`). The package is in `src/samebits/mechanism/`. The route check passed on all four 4B configs (`docs/mechanism.md`).
5. **Done: the freeze.** Tag `prereg-v1` (commit `ab167d4`, 2026-12-05), public at github.com/adarshmishra0004/samebits. Gemini cap $20 in total.
6. **Runs done: Phase 4, the main study** (88 cells). The master ran `samebits run configs/study.yaml` with `PYTHONUNBUFFERED=1 SAMEBITS_SIM=gemini SAMEBITS_API_PHASE=main`, under `caffeinate -i`, on mains power. The log is `runs/_batch.log`.
   - **All 88 cells closed, 2026-12-13 09:31 IST.** The 74 non-τ² cells closed through `configs/study_no_tau2.yaml` (the last at 21:33 on 2026-12-12). The last 10 τ² cells ran from 21:46 that evening, after the user topped up the AI Studio prepaid credit, and the batch ended with `rc=0` (10 closed, 78 skipped). The one "infrastructure retry" it counted is the 4B MLX 4-bit gs64 τ² run resuming after its earlier failure; there were no new failures. Gemini cost $8.40 for those 10 cells (6,342 paid calls, 585 cache hits), $12.89 in total, under the $20 cap.
   - **Verifier fix, 2026-12-12 (PREREGISTRATION §8):** `samebits verify` failed on 32 BFCL episodes that ended on a context-window refusal (the refused request is counted in results but never traced). It now accepts exactly that one call when the results line records the window end and `proxy.log` holds the refusal.
   - **Phase 4 gate, 2026-12-13:** `samebits score` wrote `data/items.parquet` (13,396 rows; the master didn't read it). `samebits verify` printed **VERIFIED: every check passed**: 88 ledger lines against 88 closed runs, 51,225 trace events rebuilt, the 32 window refusals accepted, rescoring byte for byte, and 5 warnings, all for dropped or superseded model builds. The full test suite passed (862 passed, 2 skipped). `LEDGER.md` and the pending fixes were committed and pushed on the user's ask (`a6c1492`, 2026-12-13), so **the Phase 4 gate passed**. Phase 5 goes to Opus or the user.
   - The video session's hold on heavy work was lifted at the batch's end.
   - **For the analysis:** a video render overlapped the 4B MLX fp32head BFCL run from about 19:36 to 19:56 IST on 2026-12-11, so its tok/s for those items ran under load. The window is noted in `runs/_batch.log`.
7. **Phase 5, analysis (the master, Opus).**
   - **H3 teacher-forcing study done, 2026-12-14 03:49 IST, rc=0.** Ran from 13 Dec 11:32, with two pauses on the user's ask. All 16 configs complete: 2B and 4B 73 episodes each, 9B 58. `data/mechanism/positions.parquet` written, no errors. Log: `runs/_mechanism_measure.log`.
   - **`samebits analyze`:** 6,518 claims, sha256 `c68027137208b655…`. Versus the 13 Dec build, only H3 claims changed (141 changed, 144 added).
     - H3 is **not supported**: 1 of 3 sizes, where the rule needs 2.
     - 2B passes in both runtimes; at 4B only MLX passes; at 9B neither.
     - The MLX − GGUF difference is within noise at every size.
   - **Phase 5 gate passed:** `samebits verify --release` printed **VERIFIED** (03:59; log `runs/_verify_phase5.log`). The claims rebuild and the rescoring are byte for byte; 5 warnings, all for dropped or superseded builds.
   - **1% replay audit passed:** `samebits replay --sample 502 --seed 0 --cover` re-sent 502 of 50,169 traced calls (every runtime × kind covered): **502 identical**, 0 different, 0 errors; all 50,169 rebuildable. 03:49–04:48. Report `replay/20261213T221946-n502-s0.{json,md}`, log `runs/_replay_audit.log`.
8. **Phase 6, presentation (from 2026-12-14, the user's ask).**
   - The single narrative brief is [`STORY.md`](STORY.md): headline, findings in order with their claim ids and strength, the reader table, and "never say".
   - The website session ("samebits website and report") rebuilds the front page and report from it.
   - The video session ("Animated research explainer videos") makes the results films `results-impact` and `results-technical` from scripts the master approved.
   - The master reviews both against claims.json. Commit, push, deploy and outreach wait for the user.
   - **State, 2026-12-14 06:00 IST:**
     - The site has the new headline, the findings cards, the "which file" table, the reader table, report §7, H3 (Figure 10), the replay audit card and the report title "It's Not the Format, It's the Bits".
     - `check_claims` passes, now including the replay audit.
     - Results films final: results-impact 4:23, results-technical 6:49. They are on the site as local links, with headline-frame covers, and the hero button plays results-impact.
     - Full test suite: 862 passed, 2 skipped. The secrets scan is clean.
     - 14 Dec, at the user's request: the front page now runs as a story (question, then answer; Part 1 what we
       measured, 2 the questions, 3 the answer, 4 what else we found, 5 what to do, 6 check it), the bet is off the
       front page, and a short report (`summary.html`) sits between the visual tour and the full report.
     - 14 Dec, later: author line set to "Adarsh Mishra" on all four pages; data/weights-4b.bin.json added (same bytes as base64; weights.js falls back to it where .bin is refused); index.html got a claude:search meta. Whole site + 15 films published privately to the artifact library (slug 9c70c777-1bb8-4bfc-bfe7-70ea12e01c94) and checked there: numbers, weight grid, films with captions, page-to-page links. Launch kit written as a new tab of the "SameBits launch and visibility plan" doc (909f9554…).
     - Open: how to host the films (`make_media --copy` into git, or external), the feedback form id (optional), commit and push, Pages deploy, outreach. The vertical results teaser is on hold for usage.
     - **22 Dec, final pre-launch review (the master, on the user's ask):** review agents went over every page, print view and film script. Fixed:
       - Wording: no "equally good" anywhere; the claim is "no difference beyond run-to-run noise". The 9B noise floor is said to be borrowed from the 2B. "Bits" rests mainly on the 4B. "Function-calling test alone". Memory and disk numbers, not "data never leaves". Dataset promised, not yet out.
       - Layout: one header on all pages; summary centred; spacing, contrast and 12 px minimum text; phone tables with sticky captions; chart ticks; print (report 45 pages, light on a dark-theme machine).
       - The derived "biggest case" sentence now quotes raw scores, not ratios (that fix had existed only in the artifact copy).
       - `check_claims` OK (513 ids, replay 502 of 502). Artifact updated, version 1797890877-9144. Full re-shoot at six widths: no console errors, no sideways scroll.
       - Claims register: C081 and C091 updated.
       - Launch kit doc: corrected wording laid as suggestions for the user.
       - Still open: the five results and Start here films plus e8 need a re-render on mains power (scripts are corrected; v1-hook needs its .vtt re-rendered). The name clashes with SameBits (samebits.com). LICENSE, affiliation, funding and AI-use lines need the user. og:image and canonical must become absolute at deploy. media/ symlinks point outside the site.
     - **22 Dec, launch prep (the user: rename the study; self-funded, independent, not bound by an employer; renders on battery are fine; don't render until the name is picked):**
       - Declarations: report Table 16 (author, funding, competing interests, use of AI, licence), a line in every page footer, the same in README. `LICENSE` (MIT) added; text, figures, films and data are CC BY 4.0.
       - Dataset: `scripts/pack_dataset.py` stages `runs/` and `data/` (APFS clones, no extra disk) with a card and `SHA256SUMS` in `release/dataset/` (gitignored, 1.34 GB). Privacy scan: no keys, tokens or e-mails; the home path shows in some logs and stays (hash-chained). Checked: a fresh clone of the repo plus the staged folder passes `samebits verify --release` (VERIFIED, 7 min). Upload waits for the name and the user's Hugging Face login.
       - Films: `ALLOW_BATTERY=1` lifts the kit's battery check. All 15 films show the name (end card, title), six say it aloud, three show the command; all need voice, video, audio, check, render after the rename.
       - Rename: `scripts/rename_study.py --name "<Name>"` (dry run by default; `--apply` writes) covers the site, film sources, register, README and adds the new command as an alias. Frozen files, the package, schema ids and run records keep "samebits"; the report gets a "Name" row explaining it. Then: og.png, films, make_media, check_claims, GitHub repo rename (user's OK), Launch kit doc.
       - Artifact updated, version 1797892300-a821.
     - **22 Dec, renamed to Format Parity (the user's pick):** `rename_study.py --name "Format Parity" --slug format-parity --cli formatparity --apply` (70 files; sources backed up in the scratchpad first). `formatparity` is now a second console script for `samebits.cli:main` (reinstalled offline, no deps). og.png redrawn; dataset card re-staged with the new name; header link strip now fades whichever edge is cut. Films re-rendered on battery (`ALLOW_BATTERY=1`). Domains: formatparity.ai and vadarsh.ai were both unregistered on 22 Dec. Still to do at deploy: GitHub repo rename to `format-parity` (user's OK), public address in `site.config.js`, Launch kit doc names and links.
     - **22 Dec, address: vadarsh.ai (the user's pick).** The study goes to https://vadarsh.ai/format-parity/ (GitHub Pages project site under the user site's custom domain), the home page to https://vadarsh.ai/. Done: `site.config.js` url, absolute og:image/twitter:image, og:url and canonical on all five pages; `.github/workflows/pages.yml` (publishes site/publication without tools/ and the placeholder claims, refuses symlinked media); the home page in `release/home-site/` (index.html, CNAME, README); the steps in [`DEPLOY.md`](DEPLOY.md). The user buys vadarsh.ai and sets DNS; repo rename, commit, push and Pages wait for the user's OK. Teaser logos shrunk (vertical 120 px, square 136 px) so the longer name keeps its margins.
     - **22 Dec, address changed: free GitHub Pages (the user's call; vadarsh.ai at about $160 for 2 years was too much).** The study goes to https://adarshmishra0004.github.io/format-parity/, the optional home page to https://adarshmishra0004.github.io/. Done: all addresses in the five pages, `site.config.js`, the workflow comment and the home page switched; `release/home-site/CNAME` removed; [`DEPLOY.md`](DEPLOY.md) rewritten (free route first; a cheap domain later, e.g. vadarsh.com about $10.50 a year, needs only a CNAME and the new address). Google Cloud was ruled out: Cloud Storage needs a paid load balancer for HTTPS, and Firebase's free tier (about 10 GB a month) would run out on the 125 MB of films. All 15 films re-rendered with the new name (results-technical's scene-14 cue fixed to match its narration; teasers re-rendered with the smaller logo); `results.py check` and `check_claims` OK. Deploy fixes: the workflow now runs `check_claims`, leaves out README.md, OUTREACH.md, package.json, deploy/ and .gitignore, and refuses fewer than 15 films; `site/publication/.gitignore` no longer ignores `media/` (it would have shipped a site with no films); the untracked old draft `site/publication/deploy/pages.yml` was deleted (superseded). Both artifacts updated: site 1797894718-3081, films 1797894798-a548 (retitled "Format Parity explainer films"). Repo rename, commit, push and Pages wait for the user's OK.
     - **22 Dec, live (the user's OK: "Yes, go live").** Repository renamed `samebits` → `format-parity`; site, films and fixes committed (secret test and personal-data scan clean; 862 tests pass); Pages served from the `gh-pages` branch by `scripts/deploy_pages.sh` (the push of a GitHub Actions workflow was refused: the GitHub login lacks the `workflow` scope, so the workflow was dropped before the first push). Live at https://adarshmishra0004.github.io/format-parity/.
     - **22 Dec, post-launch fixes, live (the user's OK: "Put them live").** Another chat's fix list was checked against the live site; its patch was never found, so each point was fixed here.
       - Phones and tablets: a Menu button on every page (`assets/menu.js`); the "Who this matters to" rows and the hero caption no longer collapse; question rows, tables and the vault card fit at 320 px.
       - Lab step 9: answers stay sealed until a guess (or "Show the answers without guessing"). H0, H2 and H4 now say their result in one line.
       - Wording: "the largest gap" is now "the closest call" (9B StateCarry), as other cells have larger point estimates; "Calibration did help" now says each difference is within noise.
       - New: `404.html`, `sitemap.xml`, search metadata, `CITATION.cff`, a README that opens with the live links and the findings.
       - Checked: 862 tests pass, `check_claims` OK, layout audit of all pages at 320 to 1440 px in both themes.
       - Launch: nine Gmail drafts corrected (one new, for Apple's MLX team), none sent; corrections laid as suggestions in the "Format Parity launch posts" Doc. The Gmail connector turns links into Google redirects: re-paste each address before sending.

Workers don't message each other. Each one starts from its brief in a short context, runs targeted tests while working and the full suite once at the end, and stops with a hand-over note if the plan limits in its brief are reached.

**The rules every session follows** are in [`../CLAUDE.md`](../CLAUDE.md). **The interfaces between them** are in [`CONTRACTS.md`](CONTRACTS.md). Each session's brief is in [`briefs/`](briefs/).
