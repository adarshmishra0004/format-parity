# Format Parity videos

The explainer series for the study: a hook video, "terms made simple" episodes, then a method film and a findings
film. The full plan (series, tools, pipeline, schedule, risks) is the Claude Doc "Format Parity explainer video series:
production plan". This folder holds the files the videos are built from.

## Rules (from `../CLAUDE.md`, applied to video)

1. **No result before Phase 5.** No video shows or hints at a score or a direction until `data/claims.json` is
   built and verified. The hook asks the question; it does not answer it.
2. **Every number is traced.** Each fact on screen or in the narration has a row in `claims-register.csv`
   with its source file. Result numbers will come only from `data/claims.json`, filled in by code.
3. **The findings film is scripted for both outcomes** before the analysis, and the claims pick the one that runs.
4. **Video work may run alongside study runs** (the user's decision, 2026-12-11). Never stop, pause or restart a
   study process for a video. To hold heavy video steps for the study again, turn the pattern back on in
   `series.py` (`GUARD`) or `~/.config/explainer-film/guard`.
5. **Never the study's Gemini key.** Narration uses a local voice (Kokoro) or a separate key the user names.
6. **Downloads need the user's OK** (name, source, size first). **No commit or push unless asked.**

## Layout

| Path | What |
|---|---|
| `brand.md` | Palette, type, layout, motion and sound rules for every video |
| `glossary.md` | Each term with a plain line (for the videos) and a precise line (to check the plain one) |
| `claims-register.csv` | Every fact a video states, with its source and how to re-check it |
| `assets/LICENSES.md` | Licence for every music track, sound or image used |
| `series.py` | The series settings every video shares: palette, fonts, author watermark, caption style, caption replacements, the heavy-work guard, shared drawings |
| `kit/` | The build kit (a copy of the `explainer-film` skill's kit at `~/.claude/skills/explainer-film/kit`): `make.py` runs every step; `filmkit.py` is the engine; `make_voice.py`, `make_audio.py`; `new.py` adds a video |
| `v1-hook/` | Video 1, the hook: `BRIEF.md`, `STORYBOARD.md`, `SCRIPT.md`, `scenes.py`, `storyboard.html` (the review sheet) |
| `v1-hook/tools/` | `make_storyboard.py` (the review sheet). `make_video.py`, `make_voice.py` and `make_audio.py` built the first cut; `kit/` and `scenes.py` replace them (the port gives the same composition) |
| `e1-agent/` | Terms made simple, Episode 1: "What is an AI agent?" (`BRIEF.md`, `STORYBOARD.md`, `SCRIPT.md`, `scenes.py`) |
| `e2-quantization/` | Terms made simple, Episode 2: "What is quantization?" (`BRIEF.md`, `STORYBOARD.md`, `SCRIPT.md`, `scenes.py`) |
| `e3-two-ways/` | Terms made simple, Episode 3: "GGUF and MLX: two ways to pack" (`BRIEF.md`, `STORYBOARD.md`, `SCRIPT.md`, `scenes.py`) |
| `e4-same-size/` | Terms made simple, Episode 4: "'Same size' is trickier than it sounds" (`BRIEF.md`, `STORYBOARD.md`, `SCRIPT.md`, `scenes.py`) |
| `e5-testing/` | Terms made simple, Episode 5: "How do you test an agent?" (`BRIEF.md`, `SCRIPT.md`, `scenes.py`) |
| `e6-fair-race/` | Terms made simple, Episode 6: "A fair race" (`BRIEF.md`, `SCRIPT.md`, `scenes.py`). Rebuilt from the Claude Duet draft with the fixes in `duet-films-review.md` |
| `e7-luck/` | Terms made simple, Episode 7: "Luck or a real difference?" (`BRIEF.md`, `SCRIPT.md`, `scenes.py`) |
| `e8-calling-our-shot/` | Terms made simple, Episode 8: "Calling our shot" (`BRIEF.md`, `SCRIPT.md`, `scenes.py`) |
| `start-here-impact/` | Start here, the everyday cut: the whole study in about four minutes (`BRIEF.md`, `SCRIPT.md`, `scenes.py`) |
| `start-here-technical/` | Start here, the technical cut: the same storyline with the method's details (`BRIEF.md`, `SCRIPT.md`, `scenes.py`) |
| `results-impact/` | What we found, the everyday cut (4:20): the results for non-technical viewers (`SCRIPT.md`, `STORYBOARD.md`, `scenes.py`). Brief: `../docs/STORY.md` |
| `results-technical/` | What we found, the builder cut (6:49): the same results with the tests, intervals and floors (`SCRIPT.md`, `STORYBOARD.md`, `scenes.py`) |
| `results.py` | The results films' numbers: reads `../data/claims.json`, formats every shown number (`n()`), checks the scripts and charts against the verified build (`python3 -I results.py check`), and writes the register rows (`register <start>`) |
| `results-snapshot.json` | What the results charts draw, frozen from the verified build; `check` compares against it |
| `resultsdraw.py` | Drawings the two results films share: the kicker with its strength chip (registered test / measured in our runs / a pattern, not a registered test) |
| `starthere.py` | Drawings the two Start here films share: chapter dots, flight cards, the fair-race picture, the noise band, seals and receipts |
| `duet-films-review.md` | The review of the five Claude Duet drafts: what each got right, what was wrong or unsourced, and the fixes the kit rebuilds carry |
| `v0-teaser/` | V0, the teaser "Same AI. Packed two ways.", vertical 9:16: `BRIEF.md`, `SCRIPT.md`, `teaser.py` (both layouts), `scenes.py` |
| `v0-teaser-square/` | The same teaser re-composed for a square 1:1 frame: `scenes.py` calls `teaser.make(1080, 1080)`; `SCRIPT.md` and `build/voice` are copies of the vertical's |
| `<video>/build/` | Narration clips, `cues.json`, captions, `clean.html`, review frames (generated, not in git) |
| `<video>/hyperframes/` | The generated composition (`index.html`); `assets/` holds the mix and a local GSAP copy (not in git) |
| `<video>/renders/` | The deliverables (not in git): `<video>.mp4` (clean, with a subtitle track viewers switch on or off), `<video>-captioned.mp4` (captions burned in, for muted feeds), `.srt` / `.vtt`, and `<video>.html` (a player with a CC button) |
| `site/` | The viewing page made by `kit/site.py` (not in git): `index.html` and `posters/`. App and browser previews of an MP4 do not show its subtitle track, so this page carries a captions button. Published as the private Claude artifact "Format Parity explainer films". |
| `DOWNLOADS.md` | The tools the videos use, with sources and sizes. Approved and installed on 2026-12-11. |

## Building a video

```bash
cd video
python3 -I kit/make.py e1-agent phonemes            # check pronunciations first
python3 -I kit/make.py e1-agent                     # voice, video, audio, check
python3 -I kit/make.py e1-agent render              # the MP4s, subtitles and player page
python3 -I kit/make.py e1-agent sheet --at 25.6     # contact sheet and full frames to review
python3 -I kit/site.py . --default start-here-impact   # site/index.html: every film with a captions button (publish it with the MP4s)
python3 -I kit/make.py start-here-impact             # the Start here films build the same way (start-here-technical too)
python3 -I results.py check                         # results films: every number against the verified claims.json, before any build
python3 -I kit/make.py results-impact                # then the results films build the same way (results-technical too)
python3 -I kit/new.py . <slug> --title "<title>"   # start the next video
```

The heavy steps (phonemes, voice, check, render, sheet) can be held while a study process is alive or the Mac is on
battery. The study patterns are switched off (rule 4); they live in `series.GUARD` and `~/.config/explainer-film/guard`.
`video` and `audio` are light.
If an edit leaves `build/cues.json` unchanged, the existing mix is still right and `audio` can be skipped.

Rendered video, audio and caches stay out of git (`.gitignore`).
