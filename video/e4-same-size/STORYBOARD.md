# STORYBOARD — E4 "'Same size' is trickier than it sounds"

Times are from the build of 2026-12-11 (total 87.0 s). Scenes enter with a slide after the first cut.

| # | Start | Narration (short) | Picture |
|---|---|---|---|
| 1 | 0.0 s | Same size is trickier than it sounds. Why isn't the label enough? | Kicker "Terms made simple · Episode 4"; "“Same size” is trickier than it sounds" word by word; the subline; a rule |
| 2 | 5.7 s | Picture two bags of rice … one weighs 520, and the other 500 | Two rice packets get "500 g" labels; kitchen scales slide in under them; the readings count up to 520 g and 500 g |
| 3 | 16.0 s | Model files carry labels too … GGUF 5.19 … MLX 4.5 | "Qwen3.5 4B · two files"; GGUF and MLX file cards (Q4_K_M, 4bit-gs64), both marked "4-bit", land on the same scales; "bits per weight"; the readings 5.19 and 4.50 |
| 4 | 33.3 s | Why the difference? … notes … higher precision | **Held, the key picture.** "Where the bits go": two bars on a 0–5.5 bits axis. Both grow 4 bits ("the rounded number"), then Notes (+0.5); GGUF adds "Some parts at higher precision"; totals 5.19 and 4.50 |
| 5 | 52.4 s | So our study pairs files by what they weigh … the closest match to 5.19 | "Matched by measured size": MLX's Notes double ("Groups of 32 weights, not 64"; 4bit-gs64 becomes 4bit-gs32), its total becomes 5.00 under 5.19; dashed marks at 5.00 and 5.19 and the gap "0.19" |
| 6 | 65.9 s | The small gap that is left gets reported too … not two equal sizes | Card "Main test · matched by measured size": GGUF Q4_K_M 5.19 vs MLX 4bit-gs32 5.00, "The gap that is left, 0.19 bits per weight, is reported". Card "Also tested · two default recipes, not equal sizes": Q4_K_M 5.19 vs 4bit-gs64 4.50, whose readings pulse |
| 7 | 79.6 s | Next time: how do you test an agent? | Three exam cards; "NEXT EPISODE · How do you test an agent?"; end card: Format Parity, "Terms made simple · Episode 4", "A study by Adarsh Mishra" |
