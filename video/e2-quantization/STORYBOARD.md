# STORYBOARD — E2 "What is quantization?"

Times are from the build of 2026-12-11 (total 78.0 s). Scenes enter with a slide after the first cut.

| # | Start | Narration (short) | Picture |
|---|---|---|---|
| 1 | 0.0 s | What is quantization? And how does a big AI fit on a laptop? | Kicker "Terms made simple · Episode 2"; the question and its subline revealed word by word; a rule draws under them |
| 2 | 5.7 s | An AI model is made of numbers, called weights … more than four billion | A grid of 30 numbers fills in; pill "Each number is a weight"; the grid zooms out into a field of 1,536 dots; "More than 4 billion weights", kicker "Qwen3.5 4B · one model in our study" |
| 3 | 14.4 s | Each weight is stored in 16 bits … about eight and a half gigabytes | One weight, 0.0273; sixteen on-off switches flip to its real BF16 bits 0011110011100000; a bar draws: "The whole model, full size · about 8.5 GB" |
| 4 | 25.1 s | Quantization means rounding … 199.99 becoming 200 | Label "QUANTIZATION = ROUNDING"; a price tag ₹199.99 flips to ₹200; "Close enough" with a check; "7 characters → 4" |
| 5 | 37.4 s | Round every weight to fewer bits … under three gigabytes | **Held, the key picture.** Three rows: five numbers round in place (0.0273 → 0.03 …); eleven of the sixteen switches go ("about 5 bits"); the file bar shrinks to under a third, beside its dashed full-size outline: "under 3 GB · The same model" |
| 6 | 47.8 s | But rounding throws away a little detail, like saving a photo smaller | A drawn landscape, then the same picture as 16 × 10 blocks; pill "Still the same picture, less sharp" |
| 7 | 57.0 s | There is more than one way to round … the same model | GGUF and MLX tags arrive together; six recipe names under each (from `configs/grid.yaml`); both lines meet at "The same model" |
| 8 | 68.0 s | Next time: two ways to pack the same AI | Two suitcases with the same dots inside, tagged GGUF and MLX; "NEXT EPISODE · GGUF and MLX: two ways to pack"; end card: Format Parity, "Terms made simple · Episode 2", "A study by Adarsh Mishra" (the watermark fades out) |
