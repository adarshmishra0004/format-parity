// Numbers that combine several claims: a range, a count, a ratio. Each one reads its claim ids through ids.js
// (FIGURE_IDS, which tools/check_claims.mjs checks) and computes from what claims.json holds; none is typed by hand.
//
//   <span data-calc="fourBitRange"></span>                     a named value from CALC below
//   <span data-calc="ciHi" data-of="H1/2B/bfcl" data-format="pp"></span>   one claim's upper bound (also ciLo, lost)
//
// A value that cannot be computed renders as the red "missing" marker, never a number.
import * as D from "./ids.js";
import { esc, formatValue, missingHtml } from "./claims.js";

const est = (claims, id, field = "estimate") => {
  const v = claims.get(id)?.[field];
  return typeof v === "number" && Number.isFinite(v) ? v : null;
};
const all = (xs) => (xs.every((x) => x != null) ? xs : null);
const pct0 = (x) => `${Math.round(100 * x)}`;
const pct1 = (x) => (100 * x).toFixed(1);
// "4.25–5.19", "10–13%": the unit once, after the upper end; one value if both ends read the same
const span = (xs, f, unit = "") => {
  if (!xs || !xs.length) return null;
  const lo = f(Math.min(...xs)), hi = f(Math.max(...xs));
  return lo === hi ? `${lo}${unit}` : `${lo}–${hi}${unit}`;
};
const cfg4 = (rt, q) => D.configId(D.CURVE_SIZE, rt, q);
const cells = () => D.SIZES.flatMap((s) => D.SIZE_BENCHES[s].map((b) => [s, b]));
const SKILL = { bfcl: "tool-calling", statecarry: "long-chat memory", tau2: "customer-service" };
const FMT = { gguf: "GGUF", mlx: "MLX" };

// calibrated against plain, per pair: retention of each and the score difference against the single-run floor
function calibRows(claims) {
  return D.CALIB_PAIRS.map((p) => {
    const rc = est(claims, D.ID.retention(p.cal, p.bench)), rp = est(claims, D.ID.retention(p.plain, p.bench));
    const sc = est(claims, D.ID.score(p.cal, p.bench)), sp = est(claims, D.ID.score(p.plain, p.bench));
    const floor = est(claims, `floor/single/${p.size}/${p.bench}`, "floor");
    return { ...p, rc, rp, sc, sp, diff: sc != null && sp != null ? sc - sp : null, floor };
  });
}
export { calibRows };

// speed of the matched pair: MLX over GGUF, per size and benchmark
function speedRatios(claims, kind) {
  const id = kind === "prefill" ? D.prefillTps : (c, b) => D.ID.decodeTps(c, b);
  return all(D.SIZES.flatMap((s) => D.SIZE_BENCHES[s].map((b) => {
    const [g, m] = D.matchedPair(s);
    const vg = est(claims, id(g, b)), vm = est(claims, id(m, b));
    return vg && vm ? vm / vg - 1 : null;
  })));
}
const gain4B = (claims, kind) => {
  const [g, m] = D.matchedPair(D.CURVE_SIZE);
  const id = kind === "prefill" ? D.prefillTps : (c) => D.ID.decodeTps(c);
  const vg = est(claims, id(g, "bfcl")), vm = est(claims, id(m, "bfcl"));
  return vg && vm ? `${pct0(vm / vg - 1)}%` : null;
};

export const CALC = {
  // finding 1: "None of the 8 registered comparisons"; data-case="lower" for mid-sentence
  h1Tally: (claims, el) => {
    const vs = all(cells().map(([s, b]) => claims.get(D.ID.h1(s, b))?.verdict ?? null));
    if (!vs) return null;
    const k = vs.filter((v) => v === "supported").length;
    const text = k === 0 ? `None of the ${vs.length}` : `${k} of the ${vs.length}`;
    return el?.dataset.case === "lower" ? text[0].toLowerCase() + text.slice(1) : text;
  },
  h1Count: (claims) => all(cells().map(([s, b]) => claims.get(D.ID.h1(s, b)))) ? String(cells().length) : null,
  h0Tally: (claims) => {
    const vs = all(D.H0_SIZES.flatMap((s) => D.SIZE_BENCHES[s].map((b) => claims.get(D.ID.h0(s, b))?.verdict ?? null)));
    return vs ? `${vs.filter((v) => v === "holds").length} of ${vs.length}` : null;
  },
  // finding 2: the real size of files sold as "4-bit", and how much smaller MLX's default is than groups of 32
  fourBitRange: (claims) => span(all(D.RUNTIMES.flatMap((rt) => D.FOUR_BIT[rt].map((q) => est(claims, D.ID.bpw(cfg4(rt, q)))))), (x) => x.toFixed(2)),
  bpwGap4B: (claims) => {
    const a = est(claims, D.ID.bpw(cfg4("mlx", "4bit-gs32"))), b = est(claims, D.ID.bpw(cfg4("mlx", "4bit-gs64")));
    return a != null && b != null ? (a - b).toFixed(2) : null;
  },
  // finding 3: plain 4-bit files at 4B, tool calls against long-chat memory
  bfclPlainRange: (claims) => span(all(D.RUNTIMES.flatMap((rt) => D.PLAIN_4BIT[rt].map((q) => est(claims, D.ID.retention(cfg4(rt, q), "bfcl"))))), pct0, "%"),
  scPlainMin: (claims) => {
    const xs = all(D.RUNTIMES.flatMap((rt) => D.PLAIN_4BIT[rt].map((q) => est(claims, D.ID.retention(cfg4(rt, q), "statecarry")))));
    return xs ? `${pct1(Math.min(...xs))}%` : null;
  },
  scPlainLost: (claims) => {
    const xs = all(D.RUNTIMES.flatMap((rt) => D.PLAIN_4BIT[rt].map((q) => est(claims, D.ID.retention(cfg4(rt, q), "statecarry")))));
    return xs ? `${pct1(1 - Math.min(...xs))}%` : null;
  },
  // finding 4: calibrated files against plain ones
  calibWins: (claims) => {
    const rows = calibRows(claims);
    if (rows.some((r) => r.rc == null || r.rp == null)) return null;
    return `${rows.filter((r) => r.rc > r.rp).length} of ${rows.length}`;
  },
  calibWithin: (claims) => {
    const rows = calibRows(claims);
    if (rows.some((r) => r.diff == null || r.floor == null)) return null;
    return `${rows.filter((r) => Math.abs(r.diff) < r.floor).length} of ${rows.length}`;
  },
  calibBiggest: (claims) => {
    const rows = calibRows(claims);
    if (rows.some((r) => r.rc == null || r.rp == null)) return null;
    const r = rows.reduce((a, b) => (b.rc - b.rp > a.rc - a.rp ? b : a));
    if (r.sc == null || r.sp == null || !r.rc) return null;
    // raw scores, not retention ratios: a ratio of two small scores looks far bigger than the difference is
    return `the ${r.size} ${FMT[r.rt]} file scored ${pct1(r.sc)}% instead of ${pct1(r.sp)}% on ${SKILL[r.bench]}, against ${pct1(r.sc / r.rc)}% for the original`;
  },
  diskCal4B: (claims) => span(all(D.RUNTIMES.map((rt) => est(claims, D.ID.diskGb(cfg4(rt, D.CALIBRATED[rt]))))), (x) => x.toFixed(1), " GB"),
  // finding 5: speed at the matched pair
  decodeGain4B: (claims) => gain4B(claims, "decode"),
  prefillGain4B: (claims) => gain4B(claims, "prefill"),
  decodeGainRange: (claims) => span(speedRatios(claims, "decode"), pct0, "%"),
  prefillGainRange: (claims) => span(speedRatios(claims, "prefill"), pct0, "%"),
  // finding 6: share of tool-calling items whose outcome changed
  rerunRange: (claims) => span(all(D.FLIP_SIZES.flatMap((s) => D.refPair(s).map((c) => est(claims, D.flipBase(c, "bfcl"))))), pct0, "%"),
  quantFlipRange: (claims) => span(all(D.FLIP_SIZES.flatMap((s) => D.matchedPair(s).map((c) => est(claims, D.flipQuant(c, "bfcl"))))), pct0, "%"),
  // finding 2: along the 4B bit-width curves, how many points' format difference has an interval that includes 0
  curveNoDiff: (claims) => {
    const grid = D.curveGrid(claims);
    const cs = grid && all(D.CURVE_BENCHES.flatMap((b) => grid.map((x) => claims.get(D.curveDiff(b, x))?.ci ?? null)));
    return cs ? `${cs.filter(([lo, hi]) => lo <= 0 && hi >= 0).length} of ${cs.length}` : null;
  },
  curveBpwRange: (claims) => { const g = D.curveGrid(claims); return g?.length ? `${g[0].toFixed(2)} to ${g[g.length - 1].toFixed(2)}` : null; },
  // the advice "about five real bits or more, calibrated where you can": the three 4B files that lost the most
  // long-chat memory, said only if all three are plain and under five bits (otherwise it renders as missing)
  scWorstThree: (claims) => {
    const rows = [...D.FILE_ROWS.main, ...D.FILE_ROWS.more].filter(([rt, q]) => q !== D.REFERENCE[D.CURVE_SIZE][rt])
      .map(([rt, q]) => ({ rt, q, bpw: est(claims, D.ID.bpw(cfg4(rt, q))), r: est(claims, D.ID.retention(cfg4(rt, q), "statecarry")) }));
    if (rows.some((x) => x.bpw == null || x.r == null)) return null;
    const worst = rows.sort((a, b) => a.r - b.r).slice(0, 3);
    if (!worst.every((x) => x.bpw < 5 && !D.isCalibrated(x.q))) return null;
    return `the three files that lost the most long-chat memory were all plain files under five real bits (${span(worst.map((x) => x.bpw), (v) => v.toFixed(2))})`;
  },
  // H3: sizes that passed, what each size showed, the largest excess where it passed, and the format difference in D
  h3Tally: (claims) => {
    const vs = all(D.SIZES.map((s) => claims.get(D.ID.h3Size(s))?.verdict ?? null));
    return vs ? `${vs.filter((v) => v === "supported").length} of ${vs.length}` : null;
  },
  h3BySize: (claims) => {
    const parts = all(D.SIZES.map((s) => {
      const pass = D.RUNTIMES.map((rt) => claims.get(D.h3Matched(s, rt))?.verdict ?? null);
      if (pass.includes(null)) return null;
      const ok = D.RUNTIMES.filter((rt, i) => pass[i] === "supported");
      return ok.length === D.RUNTIMES.length ? `at ${s} in both formats` : ok.length ? `at ${s} in the ${FMT[ok[0]]} file only` : `at ${s} in neither`;
    }));
    return parts ? `${parts.slice(0, -1).join(", ")}, and ${parts[parts.length - 1]}` : null;
  },
  h3MaxExcess: (claims) => {
    const cs = all(D.SIZES.flatMap((s) => D.RUNTIMES.map((rt) => claims.get(D.h3Matched(s, rt)) ?? null)));
    const xs = cs?.filter((c) => c.verdict === "supported").map((c) => c.estimate);
    return xs?.length ? `${(100 * Math.max(...xs)).toFixed(2)} pp` : null;
  },
  h3DiffZero: (claims) => {
    const cs = all(D.SIZES.map((s) => claims.get(D.h3Diff(s))?.ci ?? null));
    return cs ? `${cs.filter(([lo, hi]) => lo <= 0 && hi >= 0).length} of ${cs.length}` : null;
  },
  // one claim's interval end, or what a retention leaves out (1 − estimate)
  ciHi: (claims, el) => { const c = claims.get(el.dataset.of); return Array.isArray(c?.ci) ? formatValue(c.ci[1], el.dataset.format ?? "num") : null; },
  ciLo: (claims, el) => { const c = claims.get(el.dataset.of); return Array.isArray(c?.ci) ? formatValue(c.ci[0], el.dataset.format ?? "num") : null; },
  lost: (claims, el) => { const v = est(claims, el.dataset.of); return v == null ? null : `${pct1(1 - v)}%`; },
};

// the plain-text value, for code that is not filling a page (share.js posts)
export function calc(claims, name, opts = {}) {
  const f = CALC[name];
  return f ? f(claims, { dataset: opts }) : null;
}

export function fillDerived(root, claims) {
  for (const el of root.querySelectorAll("[data-calc]")) {
    const name = el.dataset.calc;
    const f = CALC[name];
    const text = f ? f(claims, el) : null;
    if (text == null) { el.outerHTML = missingHtml(`${name}${el.dataset.of ? ` of ${el.dataset.of}` : ""}`); continue; }
    el.outerHTML = `<span class="claim calc${claims.placeholder ? " ph" : ""}" title="${esc(`computed: ${name}${el.dataset.of ? ` of ${el.dataset.of}` : ""}`)}">${esc(text)}</span>`;
  }
}
