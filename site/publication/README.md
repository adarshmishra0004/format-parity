# samebits publication site

The public website for the study, in three pages. Plain static HTML, CSS and JS: no dependencies, no build step.
Hosting: GitHub Pages from the samebits repository. Four pages: front page, lab, report, pre-registration.

- **`index.html`, the front page.** Built to be understood in 20 seconds and read in two minutes. A dark hero
  whose picture is the study itself: a live "weight field" where every square is a weight drawn twice, blue (GGUF)
  and orange (MLX), rounded two ways; equal light adds up to white, so colour shows where the roundings disagree,
  and the pointer is a glass lens that pulls the two copies apart. Then the idea in four frames (a sticky picture
  that changes as you scroll), a one-tap bet, the films (one feature player plus a rail of one-minute episodes),
  the answer "locked" under frosted glass with the study's timeline, three doors deeper, and a share bar.
- **`lab.html`, try it yourself.** The nine hands-on steps, each with its episode.
- **`report.html`, the full report.** Every section in the agreed order (Abstract, Question, Setup, Method, Results,
  Limitations, Reproduce, Code & Data) plus a glossary, with the same interactive pieces and film chips beside the
  text, and a contents list on wide screens.
- **`preregistration.html`**: what was fixed before the data, and every change since.

**Status (2026-12-13): results are in.** The real `claims.json` is staged (`samebits verify`: VERIFIED, the claims
rebuild matches byte for byte) and every page reads it. The front page opens with the findings; the report has
Results, Discussion, Limitations and Conclusion written. H3's teacher-forcing replay (Decision 17) started on
13 Dec 2026 and is still running; until the rebuilt claims.json arrives, H3 shows as "being measured"
(`shownVerdict` in assets/claims.js maps H3's "not run" to that). Text about H3's status sits in
`data-when="H3" data-verdict-is="not run"` spans and switches by itself when H3 gets a verdict; the 5.5 results
prose for H3 is written once the replay's numbers are in. The results film has a slot on the front page and in the
report, waiting for the film (see The films).

## One lens for two audiences

The top bar on the tour has **New to AI / I build with AI**; the report's **Plain / Full detail** is the same switch
(one setting, remembered per browser; `?detail=full` in a link sets it too).

- **New to AI** (default): plain sentences, the everyday cut of the Start here film, the plain post text.
- **I build with AI**: one-line technical notes appear under each tour step (`.builders`), the screening room
  switches to the technical cut, the report unfolds every `<details class="tech">` and `tech-col` column.
- **Glossary.** Report section A. Any `<a class="term" href="#g-…">` shows its entry in a pop-up (`assets/reader.js`).
- **Writing rules:** short sentences, everyday words, no number that is a result (those come only from
  `claims.json`), nothing the frozen documents do not support. The scenes' numbers are made up or definitions, and
  say so. **Verdict wording:** `VERDICT_PLAIN` in `assets/figures.js` (written from the registered decision rules).

## The films

The explainer films are made in `../../video` (see its README). The site reads, never edits, that folder:

```bash
node tools/make_media.mjs          # local preview: media/ links to the renders; assets/media.js lists the films
node tools/make_media.mjs --copy   # publishing: real copies in media/ (about 90 MB of MP4s)
```

- `assets/media.js` (generated): titles, lengths, chapter times (found in each film's own captions) and covers.
  Covers are one frame per film taken with ffmpeg at 1280 px into `media/covers/`.
- **Where each film sits:** Start here (both cuts) in the front page's feature player (it docks to a corner when
  the reader scrolls away mid-film) and at the top of the report; the hook and Episodes 1–8 in the rail, where a
  muted preview plays when the pointer rests on a cover; episode pills beside the four story frames and the locked
  answer; film chips beside the lab steps and the report sections; Episode 8 on the pre-registration page. No
  chapter lists or timestamps: each card shows only its length.
- **One player** (`assets/films.js`): a frosted `<dialog>` with captions on by default (a button turns them off,
  remembered), "Try it yourself" to the matching lab step, and "Share this film". A link ending in
  `#film=<id>` (for example `#film=e2-quantization`) opens that film.
- **Hosting the films:** the renders are not in git (video/.gitignore), and the Pages workflow builds from git, so
  `node tools/make_media.mjs --copy` puts real copies in `site/publication/media/`, which is committed (15 MP4s,
  about 125 MB in all, the largest about 21 MB, each under GitHub's 100 MB limit). The other way, if the repository
  gets too big: host the MP4s elsewhere and set `media` in `assets/site.config.js` to that address (captions and
  covers must then be served from there too, with CORS for the `.vtt` files).

### The results film slot

The front page (beside the gap chart in Findings) and the report (top of Section 5) each have a slot,
`data-feature="results"`. Until a results film exists it shows a dark "In production" card. To fill it:

1. Render the film to `video/<id>/renders/<id>.mp4` with captions `video/<id>/renders/<id>.vtt`, a poster at
   `video/site/posters/<id>.jpg`, and list it in `video/site/index.html`, as for the other films.
2. Use one of these ids, already in `PLAN` in `tools/make_media.mjs`: **`results`** (one cut), or
   **`results-impact`** (plain cut) and **`results-technical`** (full-detail cut). With both cuts the slot gets a
   cut switch that follows the reader's lens; with one, it plays that one.
3. Run `node tools/make_media.mjs`. Nothing in the HTML changes.

## Sharing, Like and feedback

All in `assets/share.js`, set up in `assets/site.config.js`. No cookies, no tracking, no third-party scripts; the
share buttons are plain links that load nothing until clicked.

- **Share:** native share sheet on phones, LinkedIn, X, Bluesky, WhatsApp, Reddit, Hacker News, email, copy link.
  LinkedIn reads only the URL, so its preview comes from the page's `og:` and `twitter:` tags. Every page points
  them at `assets/og.png` (1200×630, the headline only, no numbers), built from `tools/og-card.html` with headless
  Chrome (the command is at the top of that file). At publication, make `og:image` and `twitter:image` absolute and
  add `og:url` and a canonical link.
- **Post kit:** two ready-made posts (for everyone, for builders), a 1200×627 share card drawn in the browser
  (PNG download) and the 20-second teasers (square, vertical) for feeds. The posts carry the headline and the
  answer; the builders' post adds the 4B file table. Their numbers are read from claims.json when the kit opens
  (`postNumbers` in share.js); no exploratory pattern appears in any post or card (docs/STORY.md).
- **Like:** kept in the reader's browser. A public count needs a server; the GitHub star is the public one.
- **Feedback to the author's inbox:** create a form at a form service with the author's own email (for example
  Formspree or Web3Forms; check their current free limits), then put its id in `site.config.js`
  (`feedback: { service: "formspree", id: "…" }`). Only the form id goes in the file, never the email address.
  With `sendLikes: true` a Like also sends one short note, once per browser. Until a service is set, the form opens a
  prefilled GitHub issue instead, and shows a to-do box.

## Files

```
index.html               the visual tour, told as a story: hero (the question, then the answer), Part 1 what we
                         measured (four frames), Part 2 the six questions with verdicts, Part 3 the answer (gap chart,
                         results film), Part 4 what else we found (five cards, one real slip, H3), Part 5 what to do
                         ("Which file", "Who this matters to"), films, Part 6 verify card, doors, share bar. The
                         pre-results bet was taken off the front page on 14 Dec 2026; it stays as lab.html step 9.
summary.html             the short report: the answer and four numbers, what we measured, how a difference counts,
                         six questions with guesses and answers, what changes an agent, what to do, limits, verify;
                         about five minutes, prints to a few pages
lab.html                 the nine hands-on steps
report.html              the full report, laid out as a paper: abstract, 10 sections (7 is "What this means in
                         practice"), figures 1–15, tables 1–15, references, appendices
preregistration.html     what was fixed before the data, and the deviations log
assets/site.config.js    site address, media location, feedback service (filled in by the author)
assets/media.js          GENERATED by tools/make_media.mjs: the films' titles, lengths, chapters, covers
assets/home.css          the front page only (glass, hero, story stage, rail, vault); loaded after style.css
assets/home.js           the front page only: the weight field and inspector, the story stage, nav and glass touches
assets/weights.js        loads data/weights-4b.* (real 4B weights in BF16, GGUF Q4_K_M and MLX 4bit-gs32)
assets/paper.js          report Figures 1, 5 and 14: one real group of weights, real benchmark items with every file's
                         real answer (click a ✓/✕), and two real slips at 4B
assets/findings.js       front page only: verdict badges on the six questions, the reader's bet against the answer,
                         one real slip (all from claims.json and data/answers.json)
assets/films.js          feature player, episode rail with hover previews, pills and chips, the pop-up player
assets/share.js          share bar and sheet, post kit and feedback pop-ups, share card, Like
assets/scenes.js         the nine interactive steps (made-up numbers or definitions, labelled), and the bet
assets/story.js          lab page: reading-progress bar
assets/ids.js            which claims.json ids the site reads (mirrors src/samebits/analysis/design.py)
assets/claims.js         loads claims.json, formats numbers, fills <span data-claim> in the text
assets/derived.js        named values computed from several claims (ranges, tallies, gains), filled into
                         <span data-calc>; check_claims.mjs knows every name
assets/figures.js        frontier, forest plot (full and compact), failure mix, context length, size ladder, question
                         cards and the tables (H0, H2, retention, cost, calibration, flips, speed, every 4B file),
                         all from claims.json
assets/og.png            the 1200×630 share image (from tools/og-card.html)
assets/main.js           wires the figures up, shows the placeholder banner
assets/theme.js          light / dark / auto toggle
assets/reader.js         the lens (Plain / Full detail; <html data-detail-lock> fixes it), glossary pop-ups, contents highlight
assets/style.css         one stylesheet; same palette and display serif as the films (video/brand.md)
media/                   GENERATED: film files (links or copies), posters, covers
data/claims.placeholder.json   SYNTHETIC claims in the real schema, generated by tools/make_placeholder.mjs
data/weights-4b.bin, .json      GENERATED by tools/weight_patch.py: a 72×160 patch of real weights, three copies
data/weights-4b.bin.json        the same .bin bytes as base64, for hosts that refuse .bin (the claude.ai artifact copy); weights.js falls back to it
data/examples.json             GENERATED by tools/examples.py: real benchmark items and answer keys (no model output)
data/answers.json              GENERATED by tools/answers.py: what every tier-1 file answered on the example items and
                               the two slips, copied from runs/*/results.jsonl and trace.jsonl.zst (seed-0 run ids
                               from data/items.parquet; sha256 of each source file recorded)
data/claims.json               the real claims, copied from <repo>/data/claims.json by tools/stage.sh
data/replay.json               the replay audit report (`samebits replay`), copied by tools/stage.sh
tools/make_media.mjs           builds media/ and assets/media.js from ../../video
tools/serve.mjs                local preview server with byte ranges (so the films can seek)
tools/make_placeholder.mjs     regenerates the placeholder file
tools/weight_patch.py          cuts the weight patch from the model files (.venv-convert, plain file reads, ~4 s)
tools/examples.py              copies the example items word for word from data/ and third_party/ (python3, stdlib)
tools/answers.py               copies the model answers for data/answers.json (read-only; needs .venv for pyarrow
                               and zstandard): .venv/bin/python site/publication/tools/answers.py
tools/check_claims.mjs         checks a claims.json against every id the site reads (figures, inline spans and
                               computed values)
tools/og-card.html             the source of assets/og.png
tools/stage.sh                 checks the real claims.json and copies it into data/
OUTREACH.md                    who to tell, which link to send whom, and in what order
```

## Preview locally

```bash
cd site/publication && node tools/make_media.mjs && node tools/serve.mjs 8766
```

Then open http://127.0.0.1:8766. Python's `http.server` also works for the text and figures, but it cannot serve
byte ranges, so the films cannot seek there. The console shows one 404 for `data/claims.json`: expected, the page then
falls back to the placeholder file and says so in a banner, in the tab title and as a watermark on every figure.

## How results flow in (Phase 5 and 6)

```
samebits analyze ──▶ <repo>/data/claims.json ──tools/stage.sh──▶ site/publication/data/claims.json ──▶ the page
```

1. The analysis writes `<repo>/data/claims.json` (schema `samebits-claims/1`, built by `src/samebits/analysis`).
2. `sh tools/stage.sh` checks it with `tools/check_claims.mjs` and copies it to `data/claims.json`. The check fails
   if the file is the placeholder or lacks any id the site reads.
3. The page loads `data/claims.json` when it exists, and only then drops the banner. With it present the
   placeholder is never read.
4. Commit `site/publication/data/claims.json` with the page. (The repo's own `data/` is git-ignored; this copy is
   not.)

### Rule 7: no number typed by hand

- **Result numbers** come only from `claims.json`, looked up by claim id. A missing id renders as a red
  `missing: <id>` marker, and the footer lists every missing id.
- **In prose**, write a number as a span, never as digits:
  ```html
  <span data-claim="H1/4B/bfcl" data-format="pp" data-ci="true"></span>
  <span data-claim="retention/qwen35-4b/mlx/4bit-gs32/bfcl" data-format="ratio"></span>
  <span data-claim="H1" data-field="verdict"></span>
  ```
  Formats: `pct`, `pp`, `ppRaw`, `ppAbs`, `ratio`, `bpw`, `gb`, `p`, `int`, `num`, `plain`, `slope`. Fields:
  `estimate` (default), `ci`, `p`, `p_holm`, `floor`, `verdict`, `n_items`.
- **A value computed from several claims** (a range, a tally, a gain) is a named entry in `assets/derived.js`,
  written `<span data-calc="fourBitRange"></span>`; `ciHi`, `ciLo` and `lost` take `data-of="<claim id>"`. The
  check fails on an unknown name.
- **Design facts** (models, pinned versions, item counts, sampler settings, decision rules) are quoted from the
  frozen documents at tag `prereg-v1` and link to them. They are inputs to the study, not results.
- A new figure or table: add its ids to `FIGURE_IDS` in `assets/ids.js`, then run `node tools/make_placeholder.mjs`
  and `node tools/check_claims.mjs data/claims.placeholder.json --allow-placeholder`.
- If the analysis code's id patterns ever change, change `assets/ids.js` to match and re-run the check.

## Hosting: GitHub Pages

The site is served free at `https://adarshmishra0004.github.io/format-parity/`, from the `gh-pages` branch
(Settings → Pages → Deploy from a branch: `gh-pages`, root). The steps are in `docs/DEPLOY.md`.

1. Stage the real `claims.json` (above) and run `node tools/make_media.mjs --copy`, so `media/` holds real copies
   of the films, not symlinks. `media/` is committed.
2. Commit and push `main`, then run `scripts/deploy_pages.sh` from the repository. It refuses to deploy without a
   complete real `claims.json`, with symlinks in `media/` or with fewer than 15 films, and leaves the placeholder,
   the tools, this README, `OUTREACH.md` and `package.json` out of what it publishes. All links inside the site are
   relative.
3. A custom domain later needs a `CNAME` on the user site (`adarshmishra0004.github.io`) and the new address in the
   pages' meta tags and `assets/site.config.js`.
4. Optional: build the dashboard (`site/`, `npm run export && npm run build`) and add its `dist/` to the published
   folder as `dashboard/`. Its bundle is about 40 MB (DuckDB-WASM), within GitHub Pages' limits.

## Still to write

Waits for the analysis (Phase 5) or for the author:

- [ ] Final title (the current one is the pre-registration's title, kept as a working title)
- [ ] Author line (filled in by the author)
- [x] Abstract with the answer and findings; plain version beside it (2026-12-13)
- [x] Results text, one subsection per hypothesis, each opening with its answer in bold (2026-12-13)
- [x] Figures 9–14: format effect, failure mix (H3, descriptive), context length (H4), size ladder (H5),
      frontier, real slips; Tables 5–8 (2026-12-13)
- [x] Real answers side by side for every tier-1 file (Figure 5 panels, Figure 14) (2026-12-13)
- [x] Limitations found during the analysis (2026-12-13)
- [ ] H3: the replay is running (13 Dec 2026). When the rebuilt claims.json is staged: write 5.5's result prose
      and a decision-token figure, check the self-switching H3 sentences, and drop `shownVerdict`
- [ ] The "which file should I use?" table by Mac memory
- [ ] Results film (slot ready; see The results film slot)
- [ ] Dataset DOI and the download step in Reproduce; paper PDF and arXiv link; citation (BibTeX)
- [ ] A licence for the repository (there is none yet) and for the dataset
- [ ] Social preview image (`og:image`, 1200×630: the share card or Figure 1), `og:url` and a canonical link
- [ ] Plain-words version of the findings beside the abstract, and a "How to read this chart" box for Figures 4–8
- [ ] Funding and conflicts-of-interest line (author)
- [ ] Ask one or two readers without ML background to read "The study in five minutes" and say where they got lost
- [ ] Findings film and "which file?" film when made (video README: V4, V5); add them to `PLAN` in tools/make_media.mjs
- [ ] Choose how the films are hosted (see The films) and connect the feedback form (see Sharing)
- [ ] Fill `url` in `assets/site.config.js` once the address is known
- [ ] Outreach messages (see `OUTREACH.md`)

Open questions for Phase 6:

- The Week-1 parity counts (same tool on 15/15 prompts, and so on) are not in `claims.json`, so the Method section
  says only that all four gates passed. Either add them as claims or quote them from the frozen notes with a link.
- Figure 1's y-axis is fitted to the data (stated in the caption). Decide whether to fix it at 0–100% instead.
- Section numbering in the page and figure numbering (Figure 2 sits in Setup, before Figure 1 in Results) follow
  PLAN.md §5; reorder if the paper changes.

## History

- 2026-12-11: one long page for two audiences; then split into a visual tour and the detailed report; diagrams
  redrawn at real width; the 64-number demo replaced by the interactive steps.
- 2026-12-12: the playable paper (bet, watch, play, check, pass it on); the films integrated across all three pages;
  sharing, Like and feedback.
- 2026-12-12 (later): front page rebuilt to be short and visual (weight-field hero, four frames, locked answer,
  glass panels, hover previews, docking player); the nine steps moved to lab.html; system display face and a
  cooler palette site-wide; frosted pop-ups; pointer cursors on every control; page-to-page cross-fade.
  Guidance used: the bundled modern-web-guidance guides (scrollytelling, view transitions, noise reduction),
  Vercel's Web Interface Guidelines and the ui-ux-pro-max skill's rules, read online; nothing installed.
- 2026-12-12 (third pass): click or tap a square in the hero to inspect that weight (a ruler with both roundings;
  time stops while it is pinned); the four frames reworded for accuracy, with two short facts each and bit-meter
  labels on the stage; the bet is a compact band; the agent step (lab and report) shows two copies side by side,
  one digit apart, with the four-step agent loop; the lab gets the front page's type, a map of the nine steps and
  a step rail; the report uses wide screens after Distill's layout (text at 41rem, figures, tables and short
  entries at 66rem, the five-minute version as words beside pictures).
- 2026-12-13: the hero shows real weights: a 72×160 patch of Qwen3.5-4B (layer 24, mlp.up_proj) in its BF16, GGUF
  Q4_K_M and MLX 4bit-gs32 copies, chosen where the two files most often differ by half a step or more; the
  inspector shows both files' 16 allowed values around the weight, and a button finds a big difference. The front
  page lists the six questions (H1–H5, H0) with each guess and rule. The report is laid out as a paper (centred
  title and abstract, one text column, numbered sections, figures and tables, references, appendices; contents
  in the margin on wide screens; always full detail), with Figure 1 (one real group of 32 weights) and Figure 5
  (real items: StateCarry sc2-4k-02, BFCL live_multiple_91-40-1 and irrelevance_25, τ² retail/94, with answer keys).
  Model answers to those items are added only after the analysis.
- 2026-12-13 (results): the analysis ran (`samebits analyze`; `samebits verify` VERIFIED) and the real claims.json
  is staged. Front page: hero says results are in, a Findings section first (answer, compact gap chart, results film
  slot, four findings with claim numbers and one real slip, what to do), verdict badges and answers on the six
  questions, the bet tells readers how their call went, the locked vault became a verify card. Report: abstract and
  plain version give the answer; Section 5 rewritten (5.1–5.10, Figures 9–14, Tables 5–8) with a results film slot;
  Discussion, Limitations and Conclusion written; Figure 5 gains every file's real answer. New: tools/answers.py,
  data/answers.json, assets/findings.js. Every number on the pages comes from claims.json; the real answers from
  the scored runs.
- 2026-12-14 (Phase 6, the story): both pages follow docs/STORY.md. Front page: the headline "It's not the format.
  It's the bits." with its subline and scope line; the answer first; five finding cards (one number each); "Which
  file should I use?" (every 4B file by real bpw, disk, BFCL and StateCarry kept, speed; ties marked); "Who this
  matters to", each row linked to its findings; the slip with the H3 slot. Report: abstract, plain version and
  Discussion (6.1–6.7) in story order; Section 5 keeps H0–H5 and gains the calibration table (5.4), the skill
  comparison (5.8), the speed table (5.9), re-run noise (5.10, new) and the 2B τ²-bench lead (5.12, exploratory);
  new Section 7 "What this means in practice"; Limitations 8, Conclusion 9, Reproducibility 10. New:
  assets/derived.js, assets/og.png, tools/og-card.html; og/twitter tags on every page; the posts use the headline.
- 2026-12-14 (H3 and the final claims): the final claims.json staged (sha256 c6802713…, `samebits verify --release`
  VERIFIED; only H3 claims changed). Report 5.5 gives H3's answer and a new Figure 10 (D per size and format, against
  each runtime's own reference, with noise floors); the later figures move up one (11–15). The front page's H3 slot,
  the six questions, the abstract, the Discussion and the Limitations carry the final verdict. `shownVerdict` and
  the "being measured" switch are gone. New computed values: the 4B bit-width curve count (finding 2), H3's tally,
  per-size result, largest excess and format difference. check_claims.mjs now also computes every data-calc value
  against the file and fails if one cannot be computed. Copy fixes from docs/STORY.md: the H3 question, no gs32-over-gs64
  advice (now "about five real bits or more, calibrated where you can"), and "a single-run gap of a few points can be luck".
- 2026-12-14 (review round 1): accuracy fixes (the "4-bit" range is the 4B's; "the three common plain 4-bit files"
  wherever the 96–102% / 75.5% figures appear, with mxfp4 shown separately; "Luck changes almost as many answers as
  shrinking"; the commonest slip is the right tool with a wrong value; Figure 11's baseline wording). The replay
  audit: tools/stage.sh now also copies the newest <repo>/replay/*.json to data/replay.json; assets/replay.js fills
  `data-replay="…"` fields from it (verify card, report 10.3) and shows them as missing unless the audit passed;
  check_claims.mjs fails if it is missing or did not pass. Hero: the scrim follows the text column (`--text-r`), the
  scope line uses --snow-2, and the idle lens stays right of the text (it rests on phones until a tap). Report title
  is now "It’s Not the Format, It’s the Bits"; the old title opens the subtitle.
- 2026-12-14 (the results films): make_media run (local links, no --copy) with results-impact and results-technical;
  covers are each film's held headline frame (PLAN cover 0.192 and 0.2215) and both films get the code "The results".
  The hero button plays the everyday results cut ("Watch the results, 4½ min"); Start here stays in the films section
  and the report header. The results slot (front page, report §5) has both cuts, and the cut follows the lens while
  nothing plays; the report's slot gained a cut switch. The front-page slot is restyled for the findings section's
  light surface; the forest chart's axis labels stack under 480 px.
