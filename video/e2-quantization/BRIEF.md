# BRIEF — E2 "What is quantization?"

**Series:** Terms made simple, Episode 2 (the plan doc's term table, row E2).
**The one idea:** an AI model is billions of numbers; quantization rounds each one to fewer bits, so the same model
fits in much less memory, at the cost of a little detail.
**Everyday comparison:** rounding a price of ₹199.99 to ₹200; saving a photo smaller.
**Key picture:** numbers round in place, and each weight shrinks from 16 bits to about 5 (no Manim; drawn in SVG).
**Audience:** anyone who watched E1. New words: weight, bit, quantization; all defined on screen.
**Truth:** every fact is in `claims-register.csv` (C019 onward), checked against the 4B manifests and
`configs/grid.yaml`, for GGUF and MLX alike. Sizes are said so they hold for both formats ("about eight and a half
gigabytes", "under three"). The 5.19 against 5.00 detail is kept for E4. No study result is shown or hinted.
**Hands over to:** E3, "GGUF and MLX: two ways to pack".
