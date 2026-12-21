// Writes data/claims.placeholder.json: a SYNTHETIC claims file in the real schema (samebits-claims/1), with every
// id the site reads (assets/ids.js). It exists only so the page can be built and tested before the analysis.
//
//   node tools/make_placeholder.mjs
//
// Every number is drawn from a pseudo-random stream seeded by the claim id. None comes from a run, and the values
// favour neither format. Every verdict is the word "placeholder". The file says so at the top ("placeholder": true),
// the page shows a banner and watermarks, and tools/check_claims.mjs refuses to stage it as real.

import { writeFileSync } from "node:fs";
import { allSiteIds, sizeOf } from "../assets/ids.js";

const OUT = new URL("../data/claims.placeholder.json", import.meta.url);

function rng(id) {                       // FNV-1a hash of the id -> mulberry32
  let h = 2166136261;
  for (const ch of id) { h ^= ch.codePointAt(0); h = Math.imul(h, 16777619); }
  let a = h >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Rough nominal sizes, NOT the measured ones (those are in artifacts/*.manifest.json and reach the site only
// through the real claims.json).
const NOMINAL_BPW = {
  BF16: 16, bf16: 16, Q8_0: 8.5, "8bit": 8.5, Q6_K: 6.6, "6bit": 6.5, Q5_K_M: 5.7, "5bit": 5.5,
  Q4_K_M: 5.2, "Q4_K_M-imat": 5.2, "4bit-gs32": 5.0, "dwq-4bit-gs32": 5.0, mixed_4_6: 5.3, "4bit-gs64": 4.5,
  "4bit-gs64-fp32head": 4.6, IQ4_XS: 4.6, "IQ4_XS-imat": 4.6, mxfp4: 4.25, "Q3_K_M-imat": 4.0, "3bit-gs64": 3.5,
};
const BF16_GB = { "2B": 4.57, "4B": 9.34, "9B": 19.33 };      // configs/models.yaml
const BASE = { "2B": 0.45, "4B": 0.6, "9B": 0.7 };

const round6 = (x) => Math.round(x * 1e6) / 1e6;
const clamp01 = (x) => Math.min(1, Math.max(0, x));
const KEYS = ["id", "kind", "hypothesis", "size", "bench", "configs", "n_items", "n_dropped", "estimate", "ci", "p",
  "p_holm", "floor", "verdict"];

function rec(id, kind, fields = {}) {
  const r = Object.fromEntries(KEYS.map((k) => [k, k === "configs" ? [] : null]));
  return { ...r, id, kind, ...fields };
}
const ci = (est, half) => [est - half, est + half];

const h1Cache = new Map();
function h1(id) {
  if (!h1Cache.has(id)) {
    const r = rng(id), est = (r() - 0.5) * 0.08, p = r();
    const [, size, bench] = id.split("/");
    h1Cache.set(id, rec(id, "format_effect", {
      hypothesis: "H1", size, bench, n_items: 100, n_dropped: 0, estimate: est, ci: ci(est, 0.03 + 0.03 * r()),
      p, p_holm: Math.min(1, p * 4), floor: 0.02 + 0.02 * r(), verdict: "placeholder",
    }));
  }
  return h1Cache.get(id);
}

function make(id) {
  const r = rng(id);
  const parts = id.split("/");
  if (id.startsWith("bpw/")) {
    const config = parts.slice(1).join("/");
    return rec(id, "bits_per_weight", { size: sizeOf(config), configs: [config], estimate: NOMINAL_BPW[parts[3]] + 0.1 * (r() - 0.5) });
  }
  if (id.startsWith("cost/")) {
    const config = parts.slice(2).join("/"), size = sizeOf(config);
    const disk = (BF16_GB[size] * NOMINAL_BPW[parts[4]]) / 16;
    return parts[1] === "disk_gb"
      ? rec(id, "disk_gb", { size, configs: [config], estimate: disk })
      : rec(id, "peak_memory_gb_max", { size, configs: [config], n_items: 100, n_dropped: 0, estimate: disk + 1 + 3 * r() });
  }
  if (id.startsWith("score/")) {
    const config = parts.slice(1, 4).join("/"), bench = parts[4], size = sizeOf(config);
    // smooth and format-neutral, so the placeholder charts are legible: one damage slope per size and benchmark,
    // shared by both formats, plus small per-config noise
    const slope = 0.7 + 0.6 * rng(`${size}/${bench}`)();
    const damage = (0.25 * Math.max(0, 8 - NOMINAL_BPW[parts[3]])) / 5 * slope;
    const est = clamp01(BASE[size] - damage + (r() - 0.5) * 0.03);
    return rec(id, "score", { size, bench, configs: [config], n_items: 100, n_dropped: 0, estimate: est,
      ci: ci(est, 0.04 + 0.03 * r()).map(clamp01) });
  }
  if (id.startsWith("floor/single/")) {
    return rec(id, "noise_floor_single", { size: parts[2], bench: parts[3], floor: 0.02 + 0.03 * r() });
  }
  if (id.startsWith("retention/")) {
    const config = parts.slice(1, 4).join("/"), est = 0.8 + 0.22 * r();
    return rec(id, "agent_retention", { size: sizeOf(config), bench: parts[4], configs: [config], n_items: 100,
      n_dropped: 0, estimate: est, ci: ci(est, 0.04 + 0.04 * r()) });
  }
  if (id.startsWith("format_gap_pp/")) {
    const base = h1(`H1/${parts[1]}/${parts[2]}`);
    return rec(id, "format_gap_pp", { hypothesis: "H1", size: parts[1], bench: parts[2], n_items: base.n_items,
      n_dropped: 0, estimate: 100 * base.estimate, ci: base.ci.map((v) => 100 * v), floor: 100 * base.floor });
  }
  if (id.startsWith("contrast/default_recipe/")) {
    const est = (r() - 0.5) * 0.08;
    return rec(id, "format_effect", { size: parts[2], bench: parts[3], n_items: 100, n_dropped: 0, estimate: est,
      ci: ci(est, 0.03 + 0.03 * r()), floor: 0.02 + 0.02 * r(), verdict: "placeholder" });
  }
  if (/^H1\/\w+\/\w+$/.test(id)) return h1(id);
  if (/^H[1-5]$/.test(id)) return rec(id, "headline", { hypothesis: id, estimate: Math.floor(4 * r()), verdict: "placeholder" });
  if (/^H[13]\/\w+$/.test(id)) return rec(id, "size_verdict", { hypothesis: parts[0], size: parts[1], estimate: Math.floor(3 * r()), verdict: "placeholder" });
  if (id.startsWith("H2/")) {
    const est = (r() - 0.5) * 0.06, p = r();
    return rec(id, "interaction", { hypothesis: "H2", size: parts[1], bench: parts[2], n_items: 100, n_dropped: 0,
      estimate: est, ci: ci(est, 0.04), p, p_holm: Math.min(1, p * 4), verdict: "placeholder" });
  }
  if (id.startsWith("H4/")) {
    const est = (r() - 0.5) * 0.04;
    return rec(id, "slope_per_doubling", { hypothesis: "H4", size: parts[1], bench: "statecarry", n_items: 100,
      n_dropped: 0, estimate: est, ci: ci(est, 0.02), verdict: "placeholder" });
  }
  if (id.startsWith("H0-runtime/")) {
    const est = (r() - 0.5) * 0.04;
    return rec(id, "runtime_difference_mlx_minus_gguf", { hypothesis: "H0-runtime", size: parts[1], bench: parts[2],
      n_items: 100, n_dropped: 0, estimate: est, ci: ci(est, 0.03), floor: 0.03, verdict: "placeholder" });
  }
  throw new Error(`make_placeholder.mjs does not know how to fake ${id}: add a case`);
}

function tidy(x) {                        // sorted keys, 6 decimals, like the real claims.json
  if (Array.isArray(x)) return x.map(tidy);
  if (x && typeof x === "object") return Object.fromEntries(Object.keys(x).sort().map((k) => [k, tidy(x[k])]));
  return typeof x === "number" && !Number.isInteger(x) ? round6(x) : x;
}

const doc = {
  schema: "samebits-claims/1",
  placeholder: true,
  placeholder_note: "SYNTHETIC. Generated by site/publication/tools/make_placeholder.mjs to build the page before the " +
    "analysis. No number here comes from a run. Never publish this file.",
  study_seed: 20261202, n_bootstrap: 10000, n_permutation: 10000, alpha: 0.05, holm_family: 12,
  conventions: {}, inputs: [], items: { n_rows: 0 },
  claims: allSiteIds().map(make),
};
writeFileSync(OUT, JSON.stringify(tidy(doc), null, 1) + "\n");
console.log(`wrote ${doc.claims.length} placeholder claims to ${OUT.pathname}`);
