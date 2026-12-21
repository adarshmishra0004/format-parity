# SCRIPT — Format Parity E3, "GGUF and MLX: two ways to pack" (Terms made simple, episode 3)

**Voice:** Draft: Kokoro `af_heart` at speed 0.9, recorded on this Mac by `kit/make_voice.py`. Final: the series voice, once the user picks it.
**Voice direction:** Calm, curious, warm, like E1 and E2. Say the two names evenly; neither louder.
**The one idea:** one AI, two file formats, each played by its own engine (plan doc, E3 row).
**Everyday comparison:** one song saved as two file types, played on two music players.
**Terms, checked against `../glossary.md`:** GGUF, MLX, engine (runtime).
**Facts, checked against `../../artifacts/qwen35-4b/*.manifest.json`, the GGUF header and `../../PREREGISTRATION.md` §3.2:**
both formats come from Qwen/Qwen3.5-4B at revision 851bf6e; the GGUF is one file holding the weights, the settings,
the word list (tokenizer) and the chat template; the MLX version is a folder of seven files; the engines are pinned
(llama.cpp commit 1715275; mlx 0.32.5 with mlx-lm 0.32.2).
**Spoken spellings:** "G-G-U-F", "M-L-X" and "llama dot C P P" are written as they should be said; the captions show
GGUF, MLX and llama.cpp (DISPLAY in series.py and scenes.py).

Each four-space-indented paragraph is one scene's narration; make_voice.py records it sentence by sentence.

---

## Line 1 — The question (Scene 1)

**Delivery:** Open, curious. Both sentences are on screen, so no captions under them.

    G-G-U-F and M-L-X. What are they, and how are they different?

## Line 2 — One song, two files (Scene 2)

**Delivery:** Storytelling, light. A beat after "Think of a song".

    Think of a song. You can save it as two different kinds of file, and each kind plays on its own music player.

## Line 3 — One AI, two files (Scene 3)

**Delivery:** Even. "The same weights" a little slower.

    An AI model works the same way. The same weights can be packed as a G-G-U-F file, or as an M-L-X file.

## Line 4 — Two engines (Scene 4, the held frame)

**Delivery:** Clear on "the program that runs the model". The two engines at the same pace.

    Each file is opened by its own engine, the program that runs the model. G-G-U-F files run on llama dot C P P. M-L-X files run on M-L-X, Apple's engine for Mac chips.

## Line 5 — Packed differently (Scene 5)

**Delivery:** Matter-of-fact, like opening two bags.

    Inside, they pack differently. A G-G-U-F file holds everything in one piece: the weights, the settings and the word list. M-L-X keeps a folder, with the weights in one file and the rest beside them.

## Line 6 — The study's question (Scene 6)

**Delivery:** Lift into the question; leave it open. The second sentence is on screen.

    Both run on the same Mac, from the same original model. So our study asks: at the same size, does the format change how well the agent works?

## Line 7 — Next time (Scene 7)

**Delivery:** Warm, an invitation.

    Next time: why the same size is trickier than it sounds.
