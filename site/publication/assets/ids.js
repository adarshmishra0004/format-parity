// Which claims.json ids the site reads. Pure data, no DOM: the page, tools/make_placeholder.mjs and
// tools/check_claims.mjs all import this file, so there is one list of ids.
//
// Mirrors the frozen design constants in src/samebits/analysis/design.py (tag prereg-v1) and the claim id patterns
// written by src/samebits/analysis/*.py. If either ever changes, change this file and run tools/check_claims.mjs.

export const SIZES = ["2B", "4B", "9B"];
export const MODEL = { "2B": "qwen35-2b", "4B": "qwen35-4b", "9B": "qwen35-9b" };
export const RUNTIMES = ["gguf", "mlx"];
export const RUNTIME_LABEL = { gguf: "GGUF (llama.cpp)", mlx: "MLX" };
export const BENCHES = ["bfcl", "tau2", "statecarry"];
export const BENCH_LABEL = { bfcl: "BFCL", tau2: "τ²-bench", statecarry: "StateCarry" };
export const SIZE_BENCHES = {
  "2B": ["bfcl", "tau2", "statecarry"],
  "4B": ["bfcl", "tau2", "statecarry"],
  "9B": ["bfcl", "statecarry"],
};

export const REFERENCE = {
  "2B": { gguf: "BF16", mlx: "bf16" },
  "4B": { gguf: "BF16", mlx: "bf16" },
  "9B": { gguf: "Q8_0", mlx: "8bit" },
};
export const MATCHED = { gguf: "Q4_K_M", mlx: "4bit-gs32" };          // H1 primary pair (Decision 7)
export const DEFAULT_RECIPE = { gguf: "Q4_K_M", mlx: "4bit-gs64" };   // secondary, labelled default-recipe
export const CALIBRATED = { gguf: "Q4_K_M-imat", mlx: "dwq-4bit-gs32" }; // H2 (Decision 8)
export const SECOND_PAIR = { gguf: "IQ4_XS-imat", mlx: "mixed_4_6" };
export const H2_SIZES = ["2B", "4B"];
export const H2_BENCHES = ["bfcl", "statecarry"];
export const H0_SIZES = ["2B", "4B"];
export const CURVE_SIZE = "4B";
export const CURVE_BENCHES = ["bfcl", "statecarry"];
export const CURVE_POINTS = {
  gguf: ["Q4_K_M", "Q5_K_M", "Q6_K", "Q8_0", "BF16"],
  mlx: ["3bit-gs64", "mxfp4", "4bit-gs64", "mixed_4_6", "4bit-gs32", "5bit", "6bit", "8bit", "bf16"],
};

export const configId = (size, runtime, quant) => `${MODEL[size]}/${runtime}/${quant}`;
export const sizeOf = (config) => Object.keys(MODEL).find((s) => config.startsWith(MODEL[s] + "/"));

// configs/study.yaml, tier by tier (frozen at prereg-v1).
const T1_QUANTS = (size) => [REFERENCE[size].gguf, REFERENCE[size].mlx, "Q4_K_M", "4bit-gs32", "4bit-gs64"];
const RUNTIME_OF = (quant) => (/^(BF16|Q\d|IQ\d)/.test(quant) ? "gguf" : "mlx");
export const TIERS = [
  {
    name: "T1",
    what: "Main question and size ladder: both references, Q4_K_M, 4bit-gs32 and 4bit-gs64 at every size",
    benches: "BFCL and StateCarry at every size; τ²-bench for the 2B and 4B",
    configs: ["4B", "2B", "9B"].flatMap((s) => T1_QUANTS(s).map((q) => configId(s, RUNTIME_OF(q), q))),
  },
  {
    name: "NF",
    what: "Noise floor: a second run (seed 1) of the four 2B/4B references on a seeded half of the items",
    benches: "BFCL, τ²-bench and StateCarry",
    configs: ["4B", "2B"].flatMap((s) => [configId(s, "gguf", "BF16"), configId(s, "mlx", "bf16")]),
    rerun: true,
  },
  {
    name: "T2",
    what: "H2's 2×2 (with T1's plain pair) and a second matched pair",
    benches: "BFCL and StateCarry, 2B and 4B",
    configs: ["4B", "2B"].flatMap((s) => ["Q4_K_M-imat", "dwq-4bit-gs32", "IQ4_XS-imat", "mixed_4_6"]
      .map((q) => configId(s, RUNTIME_OF(q), q))),
  },
  {
    name: "T3",
    what: "The 4B bit-width curve in both formats (the frontier figure)",
    benches: "BFCL and StateCarry",
    configs: ["Q8_0", "Q6_K", "Q5_K_M", "Q3_K_M-imat", "8bit", "6bit", "5bit", "3bit-gs64", "mxfp4"]
      .map((q) => configId("4B", RUNTIME_OF(q), q)),
  },
  {
    name: "T4",
    what: "Mechanism arm: 4bit-gs64 with the final norm and LM head in float32 (MLX, 4B)",
    benches: "BFCL and StateCarry",
    configs: [configId("4B", "mlx", "4bit-gs64-fp32head")],
  },
];
export const STUDY_CONFIGS = [...new Set(TIERS.filter((t) => !t.rerun).flatMap((t) => t.configs))];
export const tierOf = (config) => TIERS.find((t) => !t.rerun && t.configs.includes(config))?.name ?? null;

// configs/grid.yaml: every recipe, in the order the setup table shows them.
export const GRID = [
  { runtime: "gguf", quant: "BF16", role: "reference", recipe: "convert_hf_to_gguf.py --outtype bf16" },
  { runtime: "gguf", quant: "Q8_0", role: "reference (9B) / curve", recipe: "llama-quantize BF16.gguf Q8_0" },
  { runtime: "gguf", quant: "Q6_K", role: "curve", recipe: "llama-quantize BF16.gguf Q6_K" },
  { runtime: "gguf", quant: "Q5_K_M", role: "curve", recipe: "llama-quantize BF16.gguf Q5_K_M" },
  { runtime: "gguf", quant: "Q4_K_M", role: "matched pair", recipe: "llama-quantize BF16.gguf Q4_K_M" },
  { runtime: "gguf", quant: "Q4_K_M-imat", role: "calibrated pair", recipe: "llama-quantize --imatrix imatrix.dat BF16.gguf Q4_K_M" },
  { runtime: "gguf", quant: "IQ4_XS-imat", role: "second pair", recipe: "llama-quantize --imatrix imatrix.dat BF16.gguf IQ4_XS" },
  { runtime: "gguf", quant: "Q3_K_M-imat", role: "low-bit stress", recipe: "llama-quantize --imatrix imatrix.dat BF16.gguf Q3_K_M" },
  { runtime: "mlx", quant: "bf16", role: "reference", recipe: "mlx_lm convert --dtype bfloat16" },
  { runtime: "mlx", quant: "8bit", role: "reference (9B) / curve", recipe: "mlx_lm convert -q --q-bits 8 --q-group-size 64" },
  { runtime: "mlx", quant: "6bit", role: "curve", recipe: "mlx_lm convert -q --q-bits 6 --q-group-size 64" },
  { runtime: "mlx", quant: "5bit", role: "curve", recipe: "mlx_lm convert -q --q-bits 5 --q-group-size 64" },
  { runtime: "mlx", quant: "4bit-gs32", role: "matched pair", recipe: "mlx_lm convert -q --q-bits 4 --q-group-size 32" },
  { runtime: "mlx", quant: "4bit-gs64", role: "default recipe", recipe: "mlx_lm convert -q --q-bits 4 --q-group-size 64" },
  { runtime: "mlx", quant: "dwq-4bit-gs32", role: "calibrated pair", recipe: "two-stage DWQ (Decision 8), --bits 4 --group-size 32" },
  { runtime: "mlx", quant: "mixed_4_6", role: "second pair", recipe: "mlx_lm convert -q --quant-predicate mixed_4_6" },
  { runtime: "mlx", quant: "mxfp4", role: "curve", recipe: "mlx_lm convert -q --q-mode mxfp4" },
  { runtime: "mlx", quant: "3bit-gs64", role: "low-bit stress", recipe: "mlx_lm convert -q --q-bits 3 --q-group-size 64" },
  { runtime: "mlx", quant: "4bit-gs64-fp32head", role: "sensitivity arm", recipe: "4bit-gs64 + float32 final norm and LM head at load time" },
];

// Claim ids, exactly as src/samebits/analysis writes them.
export const ID = {
  score: (config, bench) => `score/${config}/${bench}`,
  bpw: (config) => `bpw/${config}`,
  diskGb: (config) => `cost/disk_gb/${config}`,
  peakMem: (config) => `cost/peak_mem_gb/${config}`,
  floorSingle: (size, bench) => `floor/single/${size}/${bench}`,
  floorFormat: (size, bench) => `floor/format/${size}/${bench}`,
  h1: (size, bench) => `H1/${size}/${bench}`,
  h1Size: (size) => `H1/${size}`,
  h1Headline: "H1",
  h2: (size, bench) => `H2/${size}/${bench}`,
  h3Headline: "H3",
  h3Size: (size) => `H3/${size}`,
  h4: (size) => `H4/${size}`,
  h5Headline: "H5",
  h0: (size, bench) => `H0-runtime/${size}/${bench}`,
  defaultRecipe: (size, bench) => `contrast/default_recipe/${size}/${bench}`,
  retention: (config, bench) => `retention/${config}/${bench}`,
  gapPp: (size, bench) => `format_gap_pp/${size}/${bench}`,
  h2Part: (size, bench, part) => `H2/${size}/${bench}/${part}`,          // part: e_plain | e_cal | margin
  h4Without4k: (size) => `H4/${size}/without_4k`,
  h5Damage: (runtime, size) => `H5/damage/${runtime}/${size}`,
  h5Diff: (runtime) => `H5/diff_2B_9B/${runtime}`,
  ctxScore: (config, bucket) => `category_score/${config}/statecarry/${bucket}`,
  comp: (config, type) => `H3/composition/${config}/all/${type}/share`,
  compBroke: (config) => `H3/composition/${config}/all/broke`,
  compBase: (config, type) => `H3/composition_baseline/${config}/all/${type}/share`,
  compBaseBroke: (config) => `H3/composition_baseline/${config}/all/broke`,
  decodeTps: (config, bench = "bfcl") => `cost/decode_tps/${config}/${bench}/median`,
  scFail: (config, label) => `statecarry_failures/${config}/${label}`,
  fp32head: (bench) => `contrast/fp32head_minus_4bit-gs64/${bench === "all" ? "4B" : `4B/${bench}`}`,
  flips: (config, bench, kind) => `flips/${config}/${bench}/${kind}`,       // kind: broke | fixed | net
};

// Results views added after the analysis (2026-12-13). The ids are the analysis code's; the choice of views is ours.
export const CTX_BUCKETS = { "2B": ["4k", "8k", "16k", "32k", "64k"], "4B": ["4k", "8k", "16k", "32k", "64k"], "9B": ["4k", "8k", "16k", "32k"] };
export const COMP_TYPES = ["wrong_args", "non_decision", "missing_call", "unneeded_call", "wrong_tool", "hallucinated_tool", "malformed"];
export const COMP_LABEL = {
  wrong_args: "right tool, wrong value", non_decision: "no tool decision involved", missing_call: "no call when one was needed",
  unneeded_call: "a call when none was needed", wrong_tool: "wrong tool", hallucinated_tool: "made-up tool", malformed: "broken call format",
};
export const SC_LABELS = ["superseded", "other_record", "near_miss", "looked_up_again"];
export const matchedPair = (size) => [configId(size, "gguf", MATCHED.gguf), configId(size, "mlx", MATCHED.mlx)];
export const refPair = (size) => [configId(size, "gguf", REFERENCE[size].gguf), configId(size, "mlx", REFERENCE[size].mlx)];

// Phase 6 views (2026-12-14), following docs/STORY.md. The choice of files and rows is ours; the ids are the analysis code's.
// Files sold as "4-bit" at 4B (finding 2). mixed_4_6 is labelled 4/6-bit and the fp32-head arm is the same file as 4bit-gs64.
export const FOUR_BIT = { gguf: ["Q4_K_M", "Q4_K_M-imat", "IQ4_XS-imat"], mlx: ["4bit-gs64", "4bit-gs32", "dwq-4bit-gs32", "mxfp4"] };
export const PLAIN_4BIT = { gguf: ["Q4_K_M"], mlx: ["4bit-gs32", "4bit-gs64"] };   // finding 3: the uncalibrated 4-bit files
// "Which file should I use?" (4B). `main` rows show first; `more` rows behind "Show every 4B file".
export const FILE_ROWS = {
  main: [["gguf", "Q4_K_M"], ["gguf", "Q4_K_M-imat"], ["gguf", "IQ4_XS-imat"], ["gguf", "Q5_K_M"],
    ["mlx", "4bit-gs64"], ["mlx", "4bit-gs32"], ["mlx", "dwq-4bit-gs32"], ["mlx", "5bit"]],
  more: [["gguf", "Q3_K_M-imat"], ["gguf", "Q6_K"], ["gguf", "Q8_0"], ["gguf", "BF16"],
    ["mlx", "3bit-gs64"], ["mlx", "mxfp4"], ["mlx", "mixed_4_6"], ["mlx", "6bit"], ["mlx", "8bit"], ["mlx", "bf16"]],
};
export const FILE_NOTE = {
  "Q4_K_M": "registered pair", "4bit-gs32": "registered pair", "4bit-gs64": "MLX’s default 4-bit",
  "Q4_K_M-imat": "calibrated (imatrix)", "IQ4_XS-imat": "calibrated (imatrix)", "Q3_K_M-imat": "calibrated (imatrix)",
  "dwq-4bit-gs32": "calibrated (DWQ)", "mixed_4_6": "4- and 6-bit mix", "mxfp4": "4-bit floating point",
  "BF16": "the original", "bf16": "the original",
};
export const FILE_BENCHES = ["bfcl", "statecarry"];
// Finding 4: calibrated against plain, same runtime, same size on disk. 2 sizes × 2 formats × 2 benchmarks.
export const CALIB_PAIRS = H2_SIZES.flatMap((s) => RUNTIMES.flatMap((rt) => H2_BENCHES.map((b) => ({
  size: s, rt, bench: b, cal: configId(s, rt, CALIBRATED[rt]), plain: configId(s, rt, MATCHED[rt]),
}))));
// Finding 6: how many items change outcome. The originals against their own second run (NF half), and the matched
// 4-bit files against their originals. Only 2B and 4B have a second run.
export const FLIP_SIZES = H0_SIZES;
export const flipBase = (config, bench) => `flip_rate_baseline/${config}/${bench}/changed`;
export const flipQuant = (config, bench) => `flip_rate/${config}/${bench}/changed`;
export const prefillTps = (config, bench = "bfcl") => `cost/prefill_tps/${config}/${bench}/median`;
export const decodeQ = (config, bench, q) => `cost/decode_tps/${config}/${bench}/${q}`;          // q: q25 | q75
// A file made with calibration data (imatrix, DWQ). The rest of the 4B files are plain.
export const isCalibrated = (quant) => /-imat$|^dwq-/.test(quant);

// Finding 2: the 4B bit-width curves. The format difference is reported every CURVE_STEP_BPW inside the range both
// curves cover (Decision 16, H1 robustness). Mirrors bpw_grid in src/samebits/analysis/curves.py: the grid depends on
// the measured bpw, so it is built from the claims, and derived.js renders "missing" if any point is absent.
export const CURVE_STEP_BPW = 0.25;
export function curveGrid(claims) {
  const ends = RUNTIMES.map((rt) => {
    const xs = CURVE_POINTS[rt].map((q) => claims.get(ID.bpw(configId(CURVE_SIZE, rt, q)))?.estimate);
    return xs.every((x) => typeof x === "number") ? [Math.min(...xs), Math.max(...xs)] : null;
  });
  if (ends.includes(null)) return null;
  const lo = Math.max(...ends.map((e) => e[0])), hi = Math.min(...ends.map((e) => e[1]));
  const out = [];
  for (let k = Math.ceil(lo / CURVE_STEP_BPW - 1e-9); k <= Math.floor(hi / CURVE_STEP_BPW + 1e-9); k++) out.push(k * CURVE_STEP_BPW);
  return out;
}
export const curveDiff = (bench, bpw) => `H1-robustness/${CURVE_SIZE}/${bench}/bpw${bpw.toFixed(2)}/difference`;

// H3 (Decision 17): each 4-bit file of the matched pair against its own runtime's reference, by teacher forcing.
// D = the file's top-1 flip rate at decision tokens minus at prose tokens the reference was equally sure of.
export const h3Matched = (size, rt) => `H3/matched/${size}/${rt}`;
export const h3Diff = (size) => `H3/mlx_minus_gguf/${size}`;          // descriptive: MLX's D minus GGUF's D

const cells = () => SIZES.flatMap((size) => SIZE_BENCHES[size].map((bench) => [size, bench]));

// The ids each figure or table reads. tools/check_claims.mjs checks a claims.json against all of them.
export const FIGURE_IDS = {
  grid: () => STUDY_CONFIGS.map(ID.bpw),
  frontier: () => CURVE_BENCHES.flatMap((bench) => [
    ID.floorSingle(CURVE_SIZE, bench),
    ...RUNTIMES.flatMap((rt) => CURVE_POINTS[rt].flatMap((q) => {
      const c = configId(CURVE_SIZE, rt, q);
      return [ID.bpw(c), ID.score(c, bench)];
    })),
  ]),
  forest: () => cells().flatMap(([s, b]) => [ID.h1(s, b), ID.defaultRecipe(s, b)]),
  verdicts: () => [
    ID.h1Headline, ...SIZES.map(ID.h1Size),
    ...H2_SIZES.flatMap((s) => H2_BENCHES.map((b) => ID.h2(s, b))),
    ID.h3Headline, ...SIZES.map(ID.h3Size),
    ...SIZES.map(ID.h4),
    ID.h5Headline,
    ...H0_SIZES.flatMap((s) => SIZE_BENCHES[s].map((b) => ID.h0(s, b))),
  ],
  retention: () => cells().flatMap(([s, b]) => [
    ID.retention(configId(s, "gguf", MATCHED.gguf), b),
    ID.retention(configId(s, "mlx", MATCHED.mlx), b),
    ID.gapPp(s, b), ID.h1(s, b),
  ]),
  cost: () => TIERS[0].configs.flatMap((c) => [ID.bpw(c), ID.diskGb(c), ID.peakMem(c), ID.decodeTps(c)]),
  h0: () => H0_SIZES.flatMap((s) => SIZE_BENCHES[s].flatMap((b) => [ID.h0(s, b), ...refPair(s).map((c) => ID.score(c, b))])),
  h2: () => H2_SIZES.flatMap((s) => H2_BENCHES.flatMap((b) => [ID.h2(s, b), ID.h2Part(s, b, "e_plain"), ID.h2Part(s, b, "e_cal")])),
  // the baseline (the reference against its own second run) exists only where there is a second run: 2B and 4B
  composition: () => SIZES.flatMap((s) => [
    ...matchedPair(s).flatMap((c) => [ID.compBroke(c), ...COMP_TYPES.map((t) => ID.comp(c, t))]),
    ...(H0_SIZES.includes(s) ? refPair(s).flatMap((c) => [ID.compBaseBroke(c), ...COMP_TYPES.map((t) => ID.compBase(c, t))]) : []),
  ]),
  context: () => SIZES.flatMap((s) => [ID.h4(s), ID.h4Without4k(s),
    ...[...refPair(s), ...matchedPair(s)].flatMap((c) => CTX_BUCKETS[s].map((k) => ID.ctxScore(c, k)))]),
  sizes: () => [ID.h5Headline, ...RUNTIMES.flatMap((rt) => [ID.h5Diff(rt), ...SIZES.map((s) => ID.h5Damage(rt, s))])],
  files: () => [...FILE_ROWS.main, ...FILE_ROWS.more].flatMap(([rt, q]) => {
    const c = configId(CURVE_SIZE, rt, q);
    const ref = q === REFERENCE[CURVE_SIZE][rt];
    return [ID.bpw(c), ID.diskGb(c), ID.decodeTps(c), ...(ref ? [] : FILE_BENCHES.map((b) => ID.retention(c, b)))];
  }),
  calib: () => CALIB_PAIRS.flatMap((p) => [ID.retention(p.cal, p.bench), ID.retention(p.plain, p.bench),
    ID.score(p.cal, p.bench), ID.score(p.plain, p.bench), `floor/single/${p.size}/${p.bench}`]),
  flips: () => FLIP_SIZES.flatMap((s) => [...refPair(s), ...matchedPair(s)].flatMap((c, i) =>
    SIZE_BENCHES[s].map((b) => (i < 2 ? flipBase(c, b) : flipQuant(c, b))))),
  speed: () => SIZES.flatMap((s) => matchedPair(s).flatMap((c) => SIZE_BENCHES[s].flatMap((b) =>
    [ID.decodeTps(c, b), decodeQ(c, b, "q25"), decodeQ(c, b, "q75"), prefillTps(c, b)]))),
  h3: () => [ID.h3Headline, ...SIZES.flatMap((s) => [ID.h3Size(s), h3Diff(s), ...RUNTIMES.map((rt) => h3Matched(s, rt))])],
  // numbers computed from several claims (derived.js): ranges, counts and ratios
  derived: () => [
    ...RUNTIMES.flatMap((rt) => CURVE_POINTS[rt].map((q) => ID.bpw(configId(CURVE_SIZE, rt, q)))),
    ...[...FILE_ROWS.main, ...FILE_ROWS.more].filter(([rt, q]) => q !== REFERENCE[CURVE_SIZE][rt])
      .flatMap(([rt, q]) => [ID.bpw(configId(CURVE_SIZE, rt, q)), ID.retention(configId(CURVE_SIZE, rt, q), "statecarry")]),
    ...cells().map(([s, b]) => ID.h1(s, b)),
    ...H0_SIZES.flatMap((s) => SIZE_BENCHES[s].map((b) => ID.h0(s, b))),
    ...RUNTIMES.flatMap((rt) => FOUR_BIT[rt].map((q) => ID.bpw(configId(CURVE_SIZE, rt, q)))),
    ...RUNTIMES.flatMap((rt) => PLAIN_4BIT[rt].flatMap((q) => FILE_BENCHES.map((b) => ID.retention(configId(CURVE_SIZE, rt, q), b)))),
    ...RUNTIMES.map((rt) => ID.diskGb(configId(CURVE_SIZE, rt, CALIBRATED[rt]))),
  ],
};

export function allSiteIds() {
  return [...new Set(Object.values(FIGURE_IDS).flatMap((f) => f()))].sort();
}
