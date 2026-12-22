// Figures (inline SVG) and tables, drawn only from claims.json. Charts are drawn at their container's real width
// (and redrawn when it changes), so text keeps its size on a phone. No number in here is typed by hand: the code
// knows which claim ids to read (ids.js), never what they hold. With placeholder data every figure carries a
// "PLACEHOLDER DATA" watermark and every value the .ph style.

import { claimHtml, esc, formatCi, formatValue, missingHtml } from "./claims.js";
import { calibRows } from "./derived.js";
import * as D from "./ids.js";

const num = (c, field = "estimate") => {
  const v = c?.[field];
  return typeof v === "number" && Number.isFinite(v) ? v : null;
};
const finite = (xs) => xs.filter((v) => typeof v === "number" && Number.isFinite(v));
const r1 = (v) => Math.round(v * 10) / 10;

function watermark(claims, w, h) {
  if (!claims.placeholder) return "";
  return `<text class="wm" x="${w / 2}" y="${h / 2}" text-anchor="middle" dominant-baseline="middle"
    transform="rotate(-14 ${w / 2} ${h / 2})">PLACEHOLDER DATA</text>`;
}

function svg(w, h, body, label) {
  return `<svg class="fig-svg" viewBox="0 0 ${w} ${h}" role="img" aria-label="${esc(label)}"
    xmlns="http://www.w3.org/2000/svg">${body}</svg>`;
}

// ------------------------------------------------------------------ Figure 1: the 4B frontier
function frontierPanel(claims, bench, w) {
  const h = Math.round(Math.max(250, Math.min(330, w * 0.62))), m = { l: 48, r: 46, t: 34, b: 44 };
  const pw = w - m.l - m.r, ph = h - m.t - m.b;
  const series = D.RUNTIMES.map((rt) => {
    const pts = D.CURVE_POINTS[rt].map((q) => {
      const cfg = D.configId(D.CURVE_SIZE, rt, q);
      const s = claims.get(D.ID.score(cfg, bench));
      return {
        q, cfg, bpw: num(claims.get(D.ID.bpw(cfg))), score: num(s), ci: s?.ci ?? null,
        ref: q === D.REFERENCE[D.CURVE_SIZE][rt], matched: q === D.MATCHED[rt],
      };
    }).filter((p) => p.bpw != null && p.score != null).sort((a, b) => a.bpw - b.bpw);
    return { rt, pts };
  });
  const floor = num(claims.get(D.ID.floorSingle(D.CURVE_SIZE, bench)), "floor");
  const refs = series.map((s) => s.pts.find((p) => p.ref)).filter(Boolean);

  const ys = finite([
    ...series.flatMap((s) => s.pts.flatMap((p) => [p.score, ...(p.ci ?? [])])),
    ...(floor == null ? [] : refs.flatMap((p) => [p.score - floor, p.score + floor])),
  ]);
  let lo = ys.length ? Math.max(0, Math.floor((Math.min(...ys) - 0.02) * 10) / 10) : 0;
  let hi = ys.length ? Math.min(1, Math.ceil((Math.max(...ys) + 0.02) * 10) / 10) : 1;
  if (hi - lo < 0.3) { hi = Math.min(1, lo + 0.3); lo = Math.max(0, hi - 0.3); }
  const bpws = finite(series.flatMap((s) => s.pts.map((p) => p.bpw)));
  const x0 = Math.min(3, ...bpws.map((v) => v * 0.95)), x1 = Math.max(17, ...bpws.map((v) => v * 1.05));
  const X = (v) => m.l + ((Math.log2(v) - Math.log2(x0)) / (Math.log2(x1) - Math.log2(x0))) * pw;
  const Y = (v) => m.t + (1 - (Math.min(hi, Math.max(lo, v)) - lo) / (hi - lo)) * ph;

  let body = `<text class="panel-title" x="${m.l}" y="16">${esc(D.BENCH_LABEL[bench])}</text>
    <text class="panel-sub" x="${m.l}" y="29">share of tasks solved</text>`;
  const step = hi - lo > 0.55 ? 0.2 : 0.1;
  for (let v = lo; v <= hi + 1e-9; v = r1(v + step)) {
    body += `<line class="grid" x1="${m.l}" x2="${w - m.r}" y1="${Y(v)}" y2="${Y(v)}"/>
      <text class="tick" x="${m.l - 6}" y="${Y(v)}" text-anchor="end" dominant-baseline="middle">${Math.round(v * 100)}%</text>`;
  }
  for (const v of [3, 4, 5, 6, 8, 12, 16].filter((t) => t >= x0 && t <= x1)) {
    body += `<line class="grid" x1="${X(v)}" x2="${X(v)}" y1="${m.t}" y2="${h - m.b}"/>
      <text class="tick" x="${X(v)}" y="${h - m.b + 16}" text-anchor="middle">${v}</text>`;
  }
  body += `<text class="axis-label" x="${m.l + pw / 2}" y="${h - 6}" text-anchor="middle">bits per weight: bigger file → (log scale)</text>`;
  if (floor != null) {
    for (const p of refs) {
      const top = Y(p.score + floor), bottom = Y(p.score - floor);
      body += `<rect class="band" x="${m.l}" y="${top}" width="${pw}" height="${Math.max(1, bottom - top)}">
        <title>${esc(p.cfg)} reference score ± single-config noise floor</title></rect>`;
    }
  }
  for (const { rt, pts } of series) {
    if (pts.length > 1) {
      body += `<polyline class="line ${rt}" points="${pts.map((p) => `${X(p.bpw)},${Y(p.score)}`).join(" ")}"/>`;
    }
    for (const p of pts) {
      if (Array.isArray(p.ci) && finite(p.ci).length === 2) {
        body += `<line class="err ${rt}" x1="${X(p.bpw)}" x2="${X(p.bpw)}" y1="${Y(p.ci[0])}" y2="${Y(p.ci[1])}"/>`;
      }
      const tip = `<title>${esc(p.cfg)} · ${formatValue(p.bpw, "bpw")} bpw · score ${formatValue(p.score, "pct")} ${formatCi(p.ci, "pct") ?? ""}</title>`;
      body += p.ref
        ? `<rect class="pt ref ${rt}" x="${X(p.bpw) - 4.5}" y="${Y(p.score) - 4.5}" width="9" height="9">${tip}</rect>`
        : `<circle class="pt ${rt}${p.matched ? " matched" : ""}" cx="${X(p.bpw)}" cy="${Y(p.score)}" r="${p.matched ? 5.5 : 4}">${tip}</circle>`;
    }
  }
  // direct labels at each line's right end, nudged apart when they would touch (text in ink, not series colour)
  const ends = series.filter((s) => s.pts.length).map((s) => ({ rt: s.rt, p: s.pts[s.pts.length - 1] }))
    .map((e) => ({ ...e, y: Y(e.p.score) })).sort((a, b) => a.y - b.y);
  if (ends.length === 2 && ends[1].y - ends[0].y < 13) {
    const mid = (ends[0].y + ends[1].y) / 2;
    ends[0].y = mid - 6.5; ends[1].y = mid + 6.5;
  }
  for (const e of ends) {
    body += `<text class="end-label" x="${X(e.p.bpw) + 8}" y="${e.y}" dominant-baseline="middle">${e.rt === "gguf" ? "GGUF" : "MLX"}</text>`;
  }
  body += watermark(claims, w, h);
  return svg(w, h, body, `Score against measured bits per weight, ${D.BENCH_LABEL[bench]}, Qwen3.5-${D.CURVE_SIZE}`);
}

// data-tabs="true": one panel at a time with a switch between the tests; otherwise both panels, side by side if wide
function frontier(claims, W, el) {
  if (el?.dataset.tabs === "true") {
    const bench = el.dataset.bench ?? D.CURVE_BENCHES[0];
    return `<div class="seg fig-tabs" role="group" aria-label="Which test">${D.CURVE_BENCHES.map((b) =>
      `<button type="button" data-bench="${b}" aria-pressed="${b === bench}">${esc(D.BENCH_LABEL[b])}</button>`).join("")}</div>`
      + frontierPanel(claims, bench, W);
  }
  const two = W >= 760, pw = two ? Math.floor((W - 16) / 2) : W;
  return `<div class="panels${two ? " two" : ""}">${D.CURVE_BENCHES.map((b) => frontierPanel(claims, b, pw)).join("")}</div>`;
}

// ------------------------------------------------------------------ Figure 3: H1 format effect, forest plot
function forest(claims, W, el) {
  const compact = el?.dataset.variant === "compact";
  const rows = D.SIZES.flatMap((s) => D.SIZE_BENCHES[s].map((b) => ({
    s, b, h1: claims.get(D.ID.h1(s, b)), dr: compact ? null : claims.get(D.ID.defaultRecipe(s, b)),
  })));
  const w = W, narrow = compact || w < 600, tiny = w < 480, rowH = 34;   // tiny: the two axis labels stack
  const mb = tiny ? 66 : 50;
  const m = compact ? { l: w < 420 ? 104 : 124, r: 18, t: 30, b: mb } : narrow ? { l: 108, r: 14, t: 30, b: mb } : { l: 132, r: 170, t: 30, b: mb };
  const h = m.t + rows.length * rowH + m.b, pw = w - m.l - m.r;
  // the axis spans the estimates and intervals; a noise band wider than that runs to the edge (it is clipped, not hidden)
  const spread = finite(rows.flatMap((r) => [r.h1, r.dr].flatMap((c) => (c ? [num(c), ...(c.ci ?? [])] : []))))
    .map((v) => Math.abs(v) * 100);
  const raw = Math.max(5, ...spread);
  const tickStep = raw <= 10 ? 2.5 : raw <= 20 ? 5 : 10;
  const ext = Math.ceil(raw / tickStep) * tickStep;
  const X = (fraction) => m.l + ((Math.max(-ext, Math.min(ext, fraction * 100)) + ext) / (2 * ext)) * pw;

  let body = `<text class="col-head" x="${m.l - 10}" y="16" text-anchor="end">model size · test</text>`
    + (narrow ? "" : `<text class="col-head" x="${w - m.r + 12}" y="16">H1 verdict</text>`);
  for (let v = -ext; v <= ext + 1e-9; v += tickStep) {
    body += `<line class="grid" x1="${X(v / 100)}" x2="${X(v / 100)}" y1="${m.t}" y2="${h - m.b}"/>
      ${pw < 320 && Math.round(v / tickStep) % 2 !== 0 ? "" : `<text class="tick" x="${X(v / 100)}" y="${h - m.b + 16}" text-anchor="middle">${v > 0 ? "+" : ""}${v}</text>`}`;
  }
  rows.forEach((r, i) => {
    const y = m.t + i * rowH + rowH / 2;
    if (i > 0 && rows[i - 1].s !== r.s) body += `<line class="sep" x1="8" x2="${w - 8}" y1="${y - rowH / 2}" y2="${y - rowH / 2}"/>`;
    body += `<text class="row-label" x="${m.l - 10}" y="${y}" text-anchor="end" dominant-baseline="middle">${r.s} · ${esc(D.BENCH_LABEL[r.b])}</text>`;
    if (!r.h1) {
      body += `<text class="missing-svg" x="${m.l + 8}" y="${y}" dominant-baseline="middle">missing: ${esc(D.ID.h1(r.s, r.b))}</text>`;
      return;
    }
    const floor = num(r.h1, "floor");
    if (floor != null) {
      body += `<rect class="band" x="${X(-floor)}" y="${y - rowH / 2 + 5}" width="${Math.max(1, X(floor) - X(-floor))}" height="${rowH - 10}">
        <title>noise floor ± ${formatValue(100 * floor, "ppAbs")}</title></rect>`;
    }
    if (r.dr && num(r.dr) != null) {
      const yy = y + 8;
      if (Array.isArray(r.dr.ci)) body += `<line class="err secondary" x1="${X(r.dr.ci[0])}" x2="${X(r.dr.ci[1])}" y1="${yy}" y2="${yy}"/>`;
      body += `<path class="pt secondary" d="M${X(num(r.dr))},${yy - 4.5} l4.5,4.5 l-4.5,4.5 l-4.5,-4.5 z">
        <title>default recipe (Q4_K_M vs 4bit-gs64), exploratory: ${formatValue(num(r.dr), "pp")} ${formatCi(r.dr.ci, "pp") ?? ""}</title></path>`;
    }
    const e = num(r.h1), yy = y - 3;
    if (e != null) {
      if (Array.isArray(r.h1.ci)) body += `<line class="err primary" x1="${X(r.h1.ci[0])}" x2="${X(r.h1.ci[1])}" y1="${yy}" y2="${yy}"/>`;
      body += `<circle class="pt primary" cx="${X(e)}" cy="${yy}" r="5">
        <title>matched pair (Q4_K_M vs 4bit-gs32): ${formatValue(e, "pp")} ${formatCi(r.h1.ci, "pp") ?? ""}, Holm p ${formatValue(r.h1.p_holm, "p") ?? "n/a"}</title></circle>`;
    }
    if (!narrow) body += `<text class="verdict-svg" x="${w - m.r + 12}" y="${y}" dominant-baseline="middle">${esc(r.h1.verdict ?? "")}</text>`;
  });
  body += `<line class="zero" x1="${X(0)}" x2="${X(0)}" y1="${m.t - 4}" y2="${h - m.b}"/>
    <text class="axis-label" x="${m.l}" y="${h - (tiny ? 24 : 8)}">← GGUF file loses more</text>
    <text class="axis-label" x="${m.l + pw}" y="${h - 8}" text-anchor="end">MLX file loses more →</text>
    ${narrow ? "" : `<text class="axis-label" x="${X(0)}" y="${h - 8}" text-anchor="middle">difference, pp</text>`}`;
  body += watermark(claims, w, h);
  return svg(w, h, body, "H1 format effect per size and benchmark, with 95% CIs and noise floors");
}

// ------------------------------------------------------------------ H3: where decisions break (teacher forcing)
// One row per size and format: D, the 4-bit file's excess top-1 flip rate at decision tokens over equally sure prose
// tokens, against its own runtime's reference, with its 95% CI and noise floor. A file passes if D clears the floor
// and its CI excludes 0; a size passes if both formats' files do (Decision 17).
function h3(claims, W, el) {
  const compact = el?.dataset.variant === "compact";
  const rows = D.SIZES.flatMap((s) => D.RUNTIMES.map((rt) => ({ s, rt, c: claims.get(D.h3Matched(s, rt)) })));
  const w = W, narrow = compact || w < 600, tiny = w < 480, rowH = 30;
  const m = narrow ? { l: 84, r: 44, t: 30, b: tiny ? 66 : 50 } : { l: 110, r: 150, t: 30, b: 50 };
  const h = m.t + rows.length * rowH + m.b, pw = w - m.l - m.r;
  const spread = finite(rows.flatMap((r) => (r.c ? [num(r.c), ...(r.c.ci ?? []), num(r.c, "floor")] : []))).map((v) => Math.abs(v) * 100);
  const raw = Math.max(0.5, ...spread);
  const tickStep = (raw <= 1 ? 0.25 : raw <= 2.5 ? 0.5 : 1) * (pw < 300 ? 2 : 1);
  const ext = Math.ceil(raw / tickStep) * tickStep;
  const X = (fraction) => m.l + ((Math.max(-ext, Math.min(ext, fraction * 100)) + ext) / (2 * ext)) * pw;
  const passText = (v) => (v === "supported" ? "passes" : v === "not supported" ? "does not pass" : v ?? "");

  let body = `<text class="col-head" x="${m.l - 10}" y="16" text-anchor="end">size · format</text>`
    + `<text class="col-head" x="${w - m.r + 12}" y="16">${narrow ? "" : "this file"}</text>`;
  for (let v = -ext; v <= ext + 1e-9; v += tickStep) {
    const t = Math.round(v * 100) / 100;
    body += `<line class="grid" x1="${X(t / 100)}" x2="${X(t / 100)}" y1="${m.t}" y2="${h - m.b}"/>
      <text class="tick" x="${X(t / 100)}" y="${h - m.b + 16}" text-anchor="middle">${t > 0 ? "+" : ""}${t}</text>`;
  }
  rows.forEach((r, i) => {
    const y = m.t + i * rowH + rowH / 2;
    if (i > 0 && rows[i - 1].s !== r.s) body += `<line class="sep" x1="8" x2="${w - 8}" y1="${y - rowH / 2}" y2="${y - rowH / 2}"/>`;
    body += `<text class="row-label" x="${m.l - 10}" y="${y}" text-anchor="end" dominant-baseline="middle">${r.s} · ${r.rt === "gguf" ? "GGUF" : "MLX"}</text>`;
    if (!r.c) {
      body += `<text class="missing-svg" x="${m.l + 8}" y="${y}" dominant-baseline="middle">missing: ${esc(D.h3Matched(r.s, r.rt))}</text>`;
      return;
    }
    const floor = num(r.c, "floor");
    if (floor != null) {
      body += `<rect class="band" x="${X(-floor)}" y="${y - rowH / 2 + 4}" width="${Math.max(1, X(floor) - X(-floor))}" height="${rowH - 8}">
        <title>noise floor ± ${formatValue(floor, "ppSize3")}</title></rect>`;
    }
    const e = num(r.c);
    if (e != null) {
      if (Array.isArray(r.c.ci)) body += `<line class="err ${r.rt}" x1="${X(r.c.ci[0])}" x2="${X(r.c.ci[1])}" y1="${y}" y2="${y}"/>`;
      body += `<circle class="pt ${r.rt}" cx="${X(e)}" cy="${y}" r="5">
        <title>${r.s} ${r.rt === "gguf" ? "GGUF" : "MLX"} 4-bit against its own reference: ${formatValue(e, "pp3")} ${formatCi(r.c.ci, "pp3") ?? ""}, floor ${formatValue(floor, "ppSize3") ?? "n/a"}: ${esc(passText(r.c.verdict))}</title></circle>`;
    }
    const ok = r.c.verdict === "supported";
    body += `<text class="verdict-svg${ok ? " yes" : ""}" x="${w - m.r + 12}" y="${y}" dominant-baseline="middle">${narrow ? (ok ? "✓" : "–") : esc(passText(r.c.verdict))}</text>`;
  });
  body += `<line class="zero" x1="${X(0)}" x2="${X(0)}" y1="${m.t - 4}" y2="${h - m.b}"/>
    <text class="axis-label" x="${m.l}" y="${h - (tiny ? 24 : 8)}">← prose changed more</text>
    <text class="axis-label" x="${m.l + pw}" y="${h - 8}" text-anchor="end">decisions changed more →</text>
    ${w < 820 ? "" : `<text class="axis-label" x="${X(0)}" y="${h - 8}" text-anchor="middle">excess flips, pp</text>`}`;
  body += watermark(claims, w, h);
  return svg(w, h, body, "H3: for each size and format, the 4-bit file's extra flips at decision tokens over equally sure prose tokens, against its own reference, with 95% CIs and noise floors");
}

// ------------------------------------------------------------------ measured file sizes, 4B: the original and the 4-bit files
function pairbars(claims, W) {
  const rows = [
    { rt: "ref", label: "Original, 16-bit", cfg: D.configId(D.CURVE_SIZE, "gguf", D.REFERENCE[D.CURVE_SIZE].gguf) },
    { rt: "gguf", label: "GGUF Q4_K_M", cfg: D.configId(D.CURVE_SIZE, "gguf", D.MATCHED.gguf), pair: true },
    { rt: "mlx", label: "MLX 4bit-gs32", cfg: D.configId(D.CURVE_SIZE, "mlx", D.MATCHED.mlx), pair: true },
    { rt: "mlx", label: "MLX 4bit-gs64 (default)", cfg: D.configId(D.CURVE_SIZE, "mlx", D.DEFAULT_RECIPE.mlx) },
  ].map((r) => ({ ...r, v: num(claims.get(D.ID.bpw(r.cfg))) }));
  const narrow = W < 520, rowH = 34, m = { l: narrow ? 164 : 190, r: 64, t: 8, b: 44 };
  const h = m.t + rows.length * rowH + m.b, pw = W - m.l - m.r;
  const max = Math.max(16, ...finite(rows.map((r) => r.v)));
  const X = (v) => m.l + (v / max) * pw;
  let body = "";
  for (const t of [0, 4, 8, 12, 16]) {
    body += `<line class="grid" x1="${X(t)}" x2="${X(t)}" y1="${m.t}" y2="${h - m.b}"/>
      <text class="tick" x="${X(t)}" y="${h - m.b + 16}" text-anchor="middle">${t}</text>`;
  }
  rows.forEach((r, i) => {
    const y = m.t + i * rowH + 6;
    body += `<text class="row-label" x="${m.l - 10}" y="${y + 11}" text-anchor="end" dominant-baseline="middle">${esc(r.label)}</text>`;
    if (r.v == null) { body += `<text class="missing-svg" x="${m.l + 6}" y="${y + 11}" dominant-baseline="middle">missing: ${esc(D.ID.bpw(r.cfg))}</text>`; return; }
    body += `<rect class="hbar ${r.rt}" x="${m.l}" y="${y}" width="${Math.max(1, X(r.v) - m.l)}" height="22" rx="4"><title>${esc(r.cfg)}: ${formatValue(r.v, "bpw")} bits per weight</title></rect>
      <text class="bar-val${claims.placeholder ? " ph" : ""}" x="${X(r.v) + 6}" y="${y + 11}" dominant-baseline="middle">${formatValue(r.v, "bpw")}</text>`;
  });
  body += `<text class="axis-label" x="${m.l + pw / 2}" y="${h - 6}" text-anchor="middle">measured bits per weight</text>`;
  body += watermark(claims, W, h);
  return svg(W, h, body, "Measured bits per weight of the 4B original and its 4-bit files");
}

// ------------------------------------------------------------------ the questions, each with one pill per registered test
const QUESTIONS = () => [
  { h: "H1", icon: "scale", q: "Does the format matter at the same size?", main: D.ID.h1Headline,
    tests: D.SIZES.map((s) => [`${s}`, D.ID.h1Size(s)]) },
  { h: "H2", icon: "dial", q: "Does careful rounding close the gap?", main: null, unit: "tests",
    tests: D.H2_SIZES.flatMap((s) => D.H2_BENCHES.map((b) => [`${s} ${D.BENCH_LABEL[b]}`, D.ID.h2(s, b)])) },
  { h: "H3", icon: "target", q: "Do mistakes pile up at decision points?", main: D.ID.h3Headline,
    tests: D.SIZES.map((s) => [`${s}`, D.ID.h3Size(s)]) },
  { h: "H4", icon: "chat", q: "Does the gap grow in longer conversations?", main: null, unit: "sizes",
    tests: D.SIZES.map((s) => [`${s}`, D.ID.h4(s)]) },
  { h: "H5", icon: "stairs", q: "Do bigger models cope better?", main: D.ID.h5Headline, tests: [] },
  { h: "H0", icon: "equal", q: "Uncompressed, do both programs score the same?", main: null, unit: "checks",
    tests: D.H0_SIZES.flatMap((s) => D.SIZE_BENCHES[s].map((b) => [`${s} ${D.BENCH_LABEL[b]}`, D.ID.h0(s, b)])) },
];
const ICONS = {
  scale: `<path d="M12 4v16M5 20h14M4 8h16M7 8l-3 6h6zM17 8l-3 6h6z"/>`,
  dial: `<circle cx="12" cy="12" r="8"/><path d="M12 12l4-4M12 4v2M4 12h2M18 12h2"/>`,
  target: `<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3.5"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>`,
  chat: `<path d="M4 5h16v9H9l-5 4z"/><path d="M8 9h8M8 12h5"/>`,
  stairs: `<path d="M3 20h5v-5h5v-5h5V5h3"/>`,
  equal: `<path d="M5 9h14M5 15h14"/>`,
};
const pillClass = (v) => (v === "supported" || v === "holds" ? "yes" : v === "not supported" || v === "does not hold" ? "no" : "open");

// H0, H2 and H4 have no overall verdict in the registration: each test is decided on its own. When every test came
// out the same, one line can say so; when they did not, the pills carry the answer.
function togetherHtml(claims, q) {
  const verdicts = q.tests.map(([, id]) => claims.get(id)?.verdict);
  const v = verdicts[0], n = verdicts.length;
  if (!v || claims.placeholder) return `<span class="q-answer open">Decided test by test</span>`;
  const text = !verdicts.every((x) => x === v) ? "Mixed: see each test below."
    : v === "not applicable" ? VERDICT_PLAIN[v]
    : pillClass(v) === "yes" ? `Yes: the registered rule is met on all ${n} ${q.unit}.`
    : pillClass(v) === "no" ? `No: the registered rule is not met at any of the ${n} ${q.unit}.` : VERDICT_PLAIN[v] ?? v;
  return `<span class="q-answer ${verdicts.every((x) => x === v) ? pillClass(v) : "open"}">${esc(text)}</span>`;
}

// data-sealed (the lab): the answers stay out of the page until the reader has guessed, or asks to see them.
const guessed = () => Boolean(document.querySelector('[data-guess][aria-pressed="true"]'));
function questions(claims, el) {
  if (el?.dataset.sealed === "true" && !guessed()) {
    return `<div class="q-grid">${QUESTIONS().map((q) => `<article class="q-card sealed">
      <svg class="q-icon" viewBox="0 0 24 24" aria-hidden="true">${ICONS[q.icon]}</svg>
      <h4><span class="q-id">${q.h}</span>${esc(q.q)}</h4><span class="q-answer open">Guess first</span></article>`).join("")}</div>
      <p class="q-reveal"><button type="button" class="tog" data-unseal>Show the answers without guessing</button></p>`;
  }
  return `<div class="q-grid">${QUESTIONS().map((q) => {
    const main = q.main ? claims.get(q.main) : null;
    const mv = main ? main.verdict : null;
    const answer = q.main
      ? (main ? `<span class="q-answer ${pillClass(mv)}">${esc(VERDICT_PLAIN[mv] ?? mv ?? "")}</span>` : missingHtml(q.main))
      : togetherHtml(claims, q);
    const pills = q.tests.map(([label, id]) => {
      const c = claims.get(id);
      return c ? `<span class="pill ${pillClass(c.verdict)}${claims.placeholder ? " ph" : ""}" title="${esc(label)}: ${esc(c.verdict ?? "")}">${esc(label)}</span>` : missingHtml(id);
    }).join("");
    return `<article class="q-card"><svg class="q-icon" viewBox="0 0 24 24" aria-hidden="true">${ICONS[q.icon]}</svg>
      <h4><span class="q-id">${q.h}</span>${esc(q.q)}</h4>${answer}${pills ? `<div class="pills">${pills}</div>` : ""}</article>`;
  }).join("")}</div>
  <p class="q-key">Each small pill is one registered test: filled, its rule was met; outlined, it was not; dashed, it did not apply.</p>`;
}

// ------------------------------------------------------------------ tables
// colClass: optional class per column, e.g. "tech-col" for a column only the Full-detail view shows
const table = (head, rows, cls = "", colClass = []) => {
  const c = (i) => (colClass[i] ? ` class="${colClass[i]}"` : "");
  return `<div class="table-wrap"><table class="${cls}"><thead><tr>${head.map((x, i) => `<th${c(i)}>${x}</th>`).join("")}</tr></thead>
   <tbody>${rows.map((r) => `<tr>${r.map((x, i) => `<td${c(i)}>${x}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
};

const code = (s) => `<code>${esc(s)}</code>`;
const chip = (rt) => `<span class="chip ${rt}">${rt === "gguf" ? "GGUF" : "MLX"}</span>`;

function gridTable(claims) {
  const head = ["Format", "Quant", "Role", "Recipe", "2B bpw", "4B bpw", "9B bpw"];
  const rows = D.GRID.map((g) => [
    chip(g.runtime), code(g.quant), esc(g.role), `<span class="recipe">${esc(g.recipe)}</span>`,
    ...D.SIZES.map((s) => {
      const cfg = D.configId(s, g.runtime, g.quant);
      const tier = D.tierOf(cfg);
      if (!tier) return `<span class="none">—</span>`;
      return `${claimHtml(claims, D.ID.bpw(cfg), "estimate", "bpw")} <span class="tier">${tier}</span>`;
    }),
  ]);
  return table(head, rows, "grid");
}

const nBench = (s) => D.SIZE_BENCHES[s].length;
// [hypothesis, the registered scope, the same test as a plain yes-or-no question, claim id]
const VERDICT_ROWS = () => [
  ["H1", "headline: holds at ≥ 2 of 3 sizes", "Does the MLX file lose more than the GGUF file, at 2 or more of the 3 sizes?", D.ID.h1Headline],
  ...D.SIZES.map((s) => ["H1", `${s}: supported on ≥ 2 of its benchmarks`,
    `${s}: does the MLX file lose more, on at least 2 of its ${nBench(s)} tests?`, D.ID.h1Size(s)]),
  ...D.H2_SIZES.flatMap((s) => D.H2_BENCHES.map((b) => ["H2", `${s} · ${D.BENCH_LABEL[b]}`,
    `${s}, ${D.BENCH_LABEL[b]}: does careful rounding (calibration) close most of the gap?`, D.ID.h2(s, b)])),
  ["H3", "headline: ≥ 2 of 3 sizes", "Does compression change decision tokens more than equally sure ordinary words, at 2 or more of the 3 sizes?", D.ID.h3Headline],
  ...D.SIZES.map((s) => ["H3", `${s}: both runtimes`, `${s}: does each format’s 4-bit file, against its own original, change decision tokens more than equally sure ordinary words?`, D.ID.h3Size(s)]),
  ...D.SIZES.map((s) => ["H4", `${s} · StateCarry`, `${s}, StateCarry: does the gap grow as conversations get longer?`, D.ID.h4(s)]),
  ["H5", "headline: 2B > 4B > 9B in both runtimes", "Does damage shrink as models get bigger (2B, then 4B, then 9B), in both formats?", D.ID.h5Headline],
  ...D.H0_SIZES.flatMap((s) => D.SIZE_BENCHES[s].map((b) => ["H0-runtime", `${s} · ${D.BENCH_LABEL[b]}`,
    `${s}, ${D.BENCH_LABEL[b]}: without compression, do the two programs score the same?`, D.ID.h0(s, b)])),
];

// What each verdict word from the analysis code (records.py) means, as an answer to the plain question.
// Written from the registered decision rules, before any result exists.
const VERDICT_PLAIN = {
  "supported": "Yes: the registered rule is met.",
  "holds": "Yes: the registered rule is met.",
  "not supported": "No: the registered rule is not met.",
  "does not hold": "No: the registered rule is not met.",
  "not applicable": "Not applicable: the matching H1 test did not pass, so there is no gap to close.",
  "not computable": "Undecided: a number the rule needs is missing.",
  "not run": "Not run yet: the data this test needs has not been collected.",
  "not run: every category excluded": "Not run: every category was too easy or too hard for the original model to test fairly.",
  "descriptive": "No verdict: shown for description only.",
  "placeholder": "Placeholder: synthetic data, no real answer.",
};
const plainVerdict = (claims, id) => {
  const v = claims.get(id)?.verdict;
  return v == null ? "" : `<span class="plain-verdict">${esc(VERDICT_PLAIN[v] ?? "")}</span>`;
};

function verdictTable(claims) {
  let last = null;
  const rows = VERDICT_ROWS().map(([hyp, scope, question, id]) => {
    const first = hyp !== last;
    last = hyp;
    return [first ? `<strong>${esc(hyp)}</strong>` : "", esc(question), claimHtml(claims, id, "verdict"),
      plainVerdict(claims, id), esc(scope), code(id)];
  });
  return table(["", "Question", "Verdict", "What it means", "Registered scope", "Claim id"], rows, "verdicts",
    ["", "", "", "", "tech-col", "tech-col"]);
}

function retentionTable(claims) {
  const rows = D.SIZES.flatMap((s) => D.SIZE_BENCHES[s].map((b) => [
    s, esc(D.BENCH_LABEL[b]),
    claimHtml(claims, D.ID.retention(D.configId(s, "gguf", D.MATCHED.gguf), b), "estimate", "ratio", { withCi: true }),
    claimHtml(claims, D.ID.retention(D.configId(s, "mlx", D.MATCHED.mlx), b), "estimate", "ratio", { withCi: true }),
    claimHtml(claims, D.ID.gapPp(s, b), "estimate", "ppRaw", { withCi: true }),
    claimHtml(claims, D.ID.gapPp(s, b), "floor", "ppAbs"),
    claimHtml(claims, D.ID.h1(s, b), "verdict"),
  ]));
  return table(["Size", "Benchmark", `${chip("gguf")} Q4_K_M: share kept`, `${chip("mlx")} 4bit-gs32: share kept`,
    "Format gap, pp [95% CI]", "Noise floor", "H1"], rows, "retention", ["", "", "", "", "", "tech-col", ""]);
}

function costTable(claims) {
  const rows = D.TIERS[0].configs.map((cfg) => {
    const [, rt, quant] = cfg.split("/");
    return [`${D.sizeOf(cfg)}`, chip(rt), code(quant),
      claimHtml(claims, D.ID.bpw(cfg), "estimate", "bpw"),
      claimHtml(claims, D.ID.diskGb(cfg), "estimate", "gb"),
      claimHtml(claims, D.ID.peakMem(cfg), "estimate", "gb")];
  });
  return table(["Size", "Format", "File", "Bits per weight", "On disk (GB)", "Peak memory (GB)", "Writing speed (tokens/s)"],
    rows.map((r, i) => [...r, claimHtml(claims, D.ID.decodeTps(D.TIERS[0].configs[i]), "estimate", "tps")]), "cost");
}

// ------------------------------------------------------------------ results views (added 2026-12-13, after the analysis)
// H0: the two programs with nothing compressed
function h0Table(claims) {
  const rows = D.H0_SIZES.flatMap((s) => D.SIZE_BENCHES[s].map((b) => {
    const [g, m] = D.refPair(s);
    return [s, esc(D.BENCH_LABEL[b]), claimHtml(claims, D.ID.score(g, b), "estimate", "pct"),
      claimHtml(claims, D.ID.score(m, b), "estimate", "pct"),
      claimHtml(claims, D.ID.h0(s, b), "estimate", "pp", { withCi: true }),
      claimHtml(claims, D.ID.h0(s, b), "floor", "ppSize"), claimHtml(claims, D.ID.h0(s, b), "verdict")];
  }));
  return table(["Size", "Benchmark", `${chip("gguf")} original`, `${chip("mlx")} original`, "MLX minus GGUF [95% CI]",
    "Noise floor", "H0"], rows, "h0");
}

// H2: the format gap without and with calibration
function h2Table(claims) {
  const rows = D.H2_SIZES.flatMap((s) => D.H2_BENCHES.map((b) => [s, esc(D.BENCH_LABEL[b]),
    claimHtml(claims, D.ID.h2Part(s, b, "e_plain"), "estimate", "pp", { withCi: true }),
    claimHtml(claims, D.ID.h2Part(s, b, "e_cal"), "estimate", "pp", { withCi: true }),
    claimHtml(claims, D.ID.h2(s, b), "verdict")]));
  return table(["Size", "Benchmark", "Gap, plain files: Q4_K_M vs 4bit-gs32", "Gap, calibrated: Q4_K_M-imat vs DWQ", "H2"], rows, "h2");
}

// ------------------------------------------------------------------ Phase 6 views (2026-12-14, docs/STORY.md)
// "Which file should I use?": every 4B file by real size. A skill cell is marked as a tie with the original when its
// 95% interval includes 100% (no measurable loss); unmarked cells are measurably below it. data-variant="home" shows
// the main rows first, with a button for the rest; the report shows every row.
const includesOne = (ci) => Array.isArray(ci) && ci[0] <= 1 && ci[1] >= 1;
function filesTable(claims, el) {
  const home = el?.dataset.variant === "home";
  const rows = [...D.FILE_ROWS.main.map((r) => [...r, false]), ...D.FILE_ROWS.more.map((r) => [...r, true])].map(([rt, q, more]) => {
    const cfg = D.configId(D.CURVE_SIZE, rt, q);
    return { rt, q, more, cfg, ref: q === D.REFERENCE[D.CURVE_SIZE][rt], bpw: num(claims.get(D.ID.bpw(cfg))) ?? Infinity };
  }).sort((a, b) => a.bpw - b.bpw || a.rt.localeCompare(b.rt));
  const kept = (r, b) => {
    if (r.ref) return `<span class="ref-cell">100% <small>by definition</small></span>`;
    const id = D.ID.retention(r.cfg, b), c = claims.get(id);
    const tie = c && includesOne(c.ci);
    const ci = c ? formatCi(c.ci, "ratio") : null;
    return `${claimHtml(claims, id, "estimate", "ratio")}${tie ? ` <span class="tie" title="Its 95% interval includes 100%: no measurable loss">≈ original</span>` : ""}${ci ? ` <span class="ci for-builders">${esc(ci)}</span>` : ""}`;
  };
  const body = rows.map((r) => `<tr class="${r.more ? "more" : ""}${r.ref ? " ref" : ""}">
    <th scope="row">${chip(r.rt)} ${code(r.q)}${D.FILE_NOTE[r.q] ? `<span class="note">${esc(D.FILE_NOTE[r.q])}</span>` : ""}</th>
    <td class="n" data-label="Real bits per weight">${claimHtml(claims, D.ID.bpw(r.cfg), "estimate", "bpw")}</td>
    <td class="n" data-label="On disk">${claimHtml(claims, D.ID.diskGb(r.cfg), "estimate", "gb")} GB</td>
    ${D.FILE_BENCHES.map((b) => `<td class="k" data-label="${b === "bfcl" ? "Tool calls kept" : "Long-chat memory kept"}">${kept(r, b)}</td>`).join("")}
    <td class="n" data-label="Speed, tokens/s">${claimHtml(claims, D.ID.decodeTps(r.cfg), "estimate", "tps")}</td></tr>`).join("");
  const nMore = rows.filter((r) => r.more).length;
  return `<div class="table-wrap"><table class="files${home ? "" : " all"}">
    <caption class="sr-only">Qwen3.5-4B files by real size: bits per weight, size on disk, share of the original’s score kept on two tests, and writing speed</caption>
    <thead><tr><th scope="col">File</th><th scope="col">Real bits per weight</th><th scope="col">On disk</th>
      <th scope="col">Tool calls kept <small>BFCL</small></th><th scope="col">Long-chat memory kept <small>StateCarry</small></th>
      <th scope="col">Speed <small>tokens/s</small></th></tr></thead>
    <tbody>${body}</tbody></table></div>
    ${home ? `<p class="files-more"><button type="button" class="tog" data-files-all aria-expanded="false">Show all ${rows.length} files (${nMore} more)</button></p>` : ""}`;
}

// Finding 4, descriptive: each calibrated file against the plain file of the same format, size and size on disk
function calibTable(claims) {
  const rows = calibRows(claims).map((r) => [r.size, chip(r.rt), esc(D.BENCH_LABEL[r.bench]),
    claimHtml(claims, D.ID.retention(r.plain, r.bench), "estimate", "ratio", { withCi: true }),
    claimHtml(claims, D.ID.retention(r.cal, r.bench), "estimate", "ratio", { withCi: true }),
    r.diff == null ? missingHtml(D.ID.score(r.cal, r.bench)) : `<span class="claim calc">${esc(formatValue(r.diff, "pp"))}</span>`,
    claimHtml(claims, `floor/single/${r.size}/${r.bench}`, "floor", "ppSize"),
    r.diff == null || r.floor == null ? "" : esc(r.diff > 0 ? "calibrated" : r.diff < 0 ? "plain" : "tie") + (Math.abs(r.diff) < r.floor ? " <span class=\"muted\">(within noise)</span>" : ""),
  ]);
  return table(["Size", "Format", "Benchmark", "Plain file: share kept", "Calibrated file: share kept",
    "Difference in score", "Noise floor", "Ahead"], rows, "calib");
}

// Finding 6, descriptive: share of items whose outcome changed. The original against its own second run (the
// noise-floor half), and the matched 4-bit file against its original (all items).
function flipsTable(claims) {
  const rows = D.FLIP_SIZES.flatMap((s) => D.RUNTIMES.map((rt, i) => {
    const ref = D.refPair(s)[i], q = D.matchedPair(s)[i];
    return [s, chip(rt), ...D.SIZE_BENCHES[s].flatMap((b) => [
      claimHtml(claims, D.flipBase(ref, b), "estimate", "pct", { withCi: true }),
      claimHtml(claims, D.flipQuant(q, b), "estimate", "pct", { withCi: true })])];
  }));
  const benches = D.SIZE_BENCHES[D.FLIP_SIZES[0]];
  return table(["Size", "Format", ...benches.flatMap((b) => [`${esc(D.BENCH_LABEL[b])}: original, run again`, `${esc(D.BENCH_LABEL[b])}: 4-bit file`])],
    rows, "flips");
}

// Finding 5, descriptive: speed of the matched pair, every size and benchmark
function speedTable(claims) {
  const q = (c, b) => {
    const lo = num(claims.get(D.decodeQ(c, b, "q25"))), hi = num(claims.get(D.decodeQ(c, b, "q75")));
    return lo != null && hi != null ? ` <span class="ci">[${esc(formatValue(lo, "tps"))}–${esc(formatValue(hi, "tps"))}]</span>` : "";
  };
  const ratio = (a, b) => (a != null && b != null ? `<span class="claim calc">${esc(`${((b / a - 1) * 100).toFixed(0)}%`)}</span>` : "");
  const rows = D.SIZES.flatMap((s) => D.SIZE_BENCHES[s].map((b) => {
    const [g, m] = D.matchedPair(s);
    const dg = num(claims.get(D.ID.decodeTps(g, b))), dm = num(claims.get(D.ID.decodeTps(m, b)));
    const pg = num(claims.get(D.prefillTps(g, b))), pm = num(claims.get(D.prefillTps(m, b)));
    return [s, esc(D.BENCH_LABEL[b]),
      claimHtml(claims, D.ID.decodeTps(g, b), "estimate", "tps") + q(g, b), claimHtml(claims, D.ID.decodeTps(m, b), "estimate", "tps") + q(m, b), ratio(dg, dm),
      claimHtml(claims, D.prefillTps(g, b), "estimate", "tps"), claimHtml(claims, D.prefillTps(m, b), "estimate", "tps"), ratio(pg, pm)];
  }));
  return table(["Size", "Benchmark", `Writing: ${chip("gguf")} Q4_K_M`, `Writing: ${chip("mlx")} 4bit-gs32`, "MLX faster by",
    `Reading: ${chip("gguf")}`, `Reading: ${chip("mlx")}`, "MLX faster by"], rows, "speed");
}

// H3, descriptive: what kind of mistake each broken item was. A stacked bar per file, one segment per kind.
function composition(claims, W) {
  const groups = D.SIZES.map((s) => ({
    s, rows: [
      ...D.matchedPair(s).map((c) => ({ c, label: c.includes("/gguf/") ? "GGUF Q4_K_M" : "MLX 4bit-gs32", rt: c.includes("/gguf/") ? "gguf" : "mlx",
        share: (t) => claims.get(D.ID.comp(c, t)), broke: claims.get(D.ID.compBroke(c)) })),
      ...(D.H0_SIZES.includes(s) ? D.refPair(s).map((c) => ({ c, base: true, rt: c.includes("/gguf/") ? "gguf" : "mlx",
        label: `${c.includes("/gguf/") ? "GGUF" : "MLX"} original, run again`,
        share: (t) => claims.get(D.ID.compBase(c, t)), broke: claims.get(D.ID.compBaseBroke(c)) })) : []),
    ],
  }));
  const used = D.COMP_TYPES.filter((t) => groups.some((g) => g.rows.some((r) => (num(r.share(t)) ?? 0) > 0)));
  const narrow = W < 620, rowH = 26, gapH = 30;
  const m = { l: narrow ? 128 : 190, r: narrow ? 52 : 74, t: 10, b: 26 };
  const nRows = groups.reduce((a, g) => a + g.rows.length, 0);
  const h = m.t + nRows * rowH + groups.length * gapH + m.b, pw = W - m.l - m.r;
  let y = m.t, body = "";
  for (const g of groups) {
    body += `<text class="panel-title" x="8" y="${y + 18}">Qwen3.5-${g.s}</text>`;
    y += gapH;
    for (const r of g.rows) {
      body += `<text class="row-label${r.base ? " muted-label" : ""}" x="${m.l - 10}" y="${y + rowH / 2 - 1}" text-anchor="end" dominant-baseline="middle">${esc(narrow ? r.label.replace(" original, run again", " rerun") : r.label)}</text>`;
      let x = m.l;
      for (const t of used) {
        const c = r.share(t), v = num(c) ?? 0;
        if (v <= 0) continue;
        const w = v * pw;
        body += `<rect class="seg c-${t}" x="${x + 1}" y="${y + 3}" width="${Math.max(0.5, w - 2)}" height="${rowH - 9}" rx="3">
          <title>${esc(r.label)}, ${esc(D.COMP_LABEL[t])}: ${formatValue(v, "pct")} of the broken items</title></rect>`;
        x += w;
      }
      const n = num(r.broke);
      body += `<text class="bar-val" x="${W - m.r + 8}" y="${y + rowH / 2 - 1}" dominant-baseline="middle">${n == null ? "n/a" : `${formatValue(n, "int")}`}</text>`;
      y += rowH;
    }
  }
  body += `<text class="col-head" x="${W - m.r + 8}" y="${m.t + 18}">broke</text>`;
  for (const v of [0, 0.25, 0.5, 0.75, 1]) {
    body += `<text class="tick" x="${m.l + v * pw}" y="${h - 8}" text-anchor="middle">${Math.round(v * 100)}%</text>`;
  }
  const legend = `<div class="legend comp-legend">${used.map((t) => `<span><i class="sw seg c-${t}"></i>${esc(D.COMP_LABEL[t])}</span>`).join("")}</div>`;
  return legend + svg(W, h, body, "What kind of mistake each broken item was, per file");
}

// H4: StateCarry score by conversation length, one panel per size: the originals dashed, the 4-bit pair solid
function contextPanel(claims, s, w) {
  const h = 230, m = { l: 40, r: 12, t: 34, b: 34 }, pw = w - m.l - m.r, ph = h - m.t - m.b;
  const ks = D.CTX_BUCKETS[s];
  const X = (i) => m.l + (ks.length === 1 ? pw / 2 : (i / (ks.length - 1)) * pw);
  const Y = (v) => m.t + (1 - v) * ph;
  const lines = [...D.refPair(s).map((c) => ({ c, ref: true })), ...D.matchedPair(s).map((c) => ({ c, ref: false }))]
    .map((l) => ({ ...l, rt: l.c.includes("/gguf/") ? "gguf" : "mlx", pts: ks.map((k, i) => ({ k, i, v: num(claims.get(D.ID.ctxScore(l.c, k))) })) }));
  let body = `<text class="panel-title" x="${m.l}" y="15">Qwen3.5-${s}</text>
    <text class="panel-sub" x="${m.l}" y="28">${esc(claims.get(D.ID.h4(s))?.verdict ?? "")}: ${formatValue(num(claims.get(D.ID.h4(s))), "slope") ?? "n/a"}</text>`;
  for (const v of [0, 0.25, 0.5, 0.75, 1]) {
    body += `<line class="grid" x1="${m.l}" x2="${w - m.r}" y1="${Y(v)}" y2="${Y(v)}"/>
      <text class="tick" x="${m.l - 6}" y="${Y(v)}" text-anchor="end" dominant-baseline="middle">${Math.round(v * 100)}%</text>`;
  }
  ks.forEach((k, i) => { body += `<text class="tick" x="${X(i)}" y="${h - m.b + 16}" text-anchor="middle">${k}</text>`; });
  for (const l of lines) {
    const p = l.pts.filter((q) => q.v != null);
    body += `<polyline class="line ${l.rt}${l.ref ? " dashed" : ""}" points="${p.map((q) => `${X(q.i)},${Y(q.v)}`).join(" ")}"/>`;
    for (const q of p) {
      body += `<circle class="pt ${l.rt}${l.ref ? " hollow" : ""}" cx="${X(q.i)}" cy="${Y(q.v)}" r="${l.ref ? 3.5 : 4}">
        <title>${esc(l.c)}, ${q.k}: ${formatValue(q.v, "pct")}</title></circle>`;
    }
  }
  return svg(w, h, body, `StateCarry score by conversation length, Qwen3.5-${s}`);
}
function context(claims, W) {
  const cols = W >= 900 ? 3 : W >= 560 ? 2 : 1, pw = Math.floor((W - 16 * (cols - 1)) / cols);
  return `<div class="panels grid-${cols}">${D.SIZES.map((s) => contextPanel(claims, s, pw)).join("")}</div>`;
}

// H5: damage of the 4-bit pair at each size, both formats (items every size shares)
function sizes(claims, W) {
  const h = 276, m = { l: 48, r: 70, t: 34, b: 40 }, pw = W - m.l - m.r, ph = h - m.t - m.b;
  const pts = D.RUNTIMES.flatMap((rt) => D.SIZES.map((s, i) => ({ rt, s, i, c: claims.get(D.ID.h5Damage(rt, s)) })));
  const vals = finite(pts.flatMap((p) => [num(p.c), ...(p.c?.ci ?? [])]));
  const lo = Math.min(0, Math.floor(Math.min(...vals) * 50) / 50), hi = Math.max(0.05, Math.ceil(Math.max(...vals) * 50) / 50);
  const X = (i, rt) => m.l + ((i + 0.5) / D.SIZES.length) * pw + (rt === "gguf" ? -9 : 9);
  const Y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * ph;
  let body = "";
  const step = hi - lo > 0.12 ? 0.04 : 0.02;
  for (let v = Math.ceil(lo / step - 1e-9) * step; v <= hi + 1e-9; v = Math.round((v + step) * 100) / 100) {
    body += `<line class="${Math.abs(v) < 1e-9 ? "zero" : "grid"}" x1="${m.l}" x2="${W - m.r}" y1="${Y(v)}" y2="${Y(v)}"/>
      <text class="tick" x="${m.l - 6}" y="${Y(v)}" text-anchor="end" dominant-baseline="middle">${Math.round(v * 100)}</text>`;
  }
  D.SIZES.forEach((s, i) => { body += `<text class="row-label" x="${m.l + ((i + 0.5) / D.SIZES.length) * pw}" y="${h - m.b + 18}" text-anchor="middle">${s}</text>`; });
  for (const rt of D.RUNTIMES) {
    const ps = pts.filter((p) => p.rt === rt && num(p.c) != null);
    body += `<polyline class="line ${rt} thin" points="${ps.map((p) => `${X(p.i, rt)},${Y(num(p.c))}`).join(" ")}"/>`;
    for (const p of ps) {
      if (Array.isArray(p.c.ci)) body += `<line class="err ${rt}" x1="${X(p.i, rt)}" x2="${X(p.i, rt)}" y1="${Y(p.c.ci[0])}" y2="${Y(p.c.ci[1])}"/>`;
      body += `<circle class="pt ${rt}" cx="${X(p.i, rt)}" cy="${Y(num(p.c))}" r="5"><title>${rt === "gguf" ? "GGUF Q4_K_M" : "MLX 4bit-gs32"}, ${p.s}: loses ${formatValue(num(p.c), "pp")} ${formatCi(p.c.ci, "pp") ?? ""}</title></circle>`;
    }
    const last = ps[ps.length - 1];
    if (last) body += `<text class="end-label" x="${X(last.i, rt) + 12}" y="${Y(num(last.c)) + (rt === "gguf" ? -6 : 8)}" dominant-baseline="middle">${rt === "gguf" ? "GGUF" : "MLX"}</text>`;
  }
  body += `<text class="axis-label" x="8" y="${m.t - 18}">points lost against the original</text>`;
  return svg(W, h, body, "Damage of the 4-bit pair by model size, both formats");
}

// ------------------------------------------------------------------ audit
function audit(claims) {
  const missing = [...claims.missing].sort();
  const source = claims.placeholder ? "placeholder (synthetic) claims" : "claims";
  let html = `<p>This page read <strong>${claims.read.size}</strong> ${source} from <code>${esc(claims.url)}</code>
    (schema <code>${esc(claims.meta("schema"))}</code>). Missing ids: <strong>${missing.length}</strong>.</p>`;
  if (missing.length) html += `<ul class="missing-list">${missing.map((id) => `<li>${missingHtml(id)}</li>`).join("")}</ul>`;
  return html;
}

const CHARTS = { frontier, forest, h3, pairbars, composition, context, sizes };          // drawn at the container's width
const RENDERERS = { grid: gridTable, verdicts: verdictTable, retention: retentionTable, cost: costTable, questions,
  h0: h0Table, h2: h2Table, files: filesTable, calib: calibTable, flips: flipsTable, speed: speedTable };

export function renderAll(root, claims) {
  for (const el of root.querySelectorAll("[data-figure]")) {
    const name = el.dataset.figure;
    if (CHARTS[name]) {
      let last = -1;
      const draw = (force) => {
        const w = Math.round(el.clientWidth);
        if (w && (force || Math.abs(w - last) > 4)) { last = w; el.innerHTML = CHARTS[name](claims, w, el); }
      };
      new ResizeObserver(() => draw(false)).observe(el);
      el.addEventListener("click", (e) => {
        const b = e.target.closest("button[data-bench]");
        if (b) { el.dataset.bench = b.dataset.bench; draw(true); }
      });
      draw(true);
      continue;
    }
    const render = RENDERERS[name];
    el.innerHTML = render ? render(claims, el) : missingHtml(`figure ${name}`);
    if (name === "questions" && el.dataset.sealed === "true") {
      const open = () => { el.dataset.sealed = "false"; el.innerHTML = render(claims, el); };
      document.addEventListener("format-parity:guess", open, { once: true });
      el.addEventListener("click", (e) => { if (e.target.closest("[data-unseal]")) { open(); el.tabIndex = -1; el.focus({ preventScroll: true }); } });
    }
    if (name === "files") {
      el.addEventListener("click", (e) => {
        const b = e.target.closest("[data-files-all]");
        if (!b) return;
        const open = el.querySelector("table.files").classList.toggle("all");
        b.setAttribute("aria-expanded", String(open));
        b.textContent = open ? "Show the main files only" : b.dataset.label;
      });
      const b = el.querySelector("[data-files-all]");
      if (b) b.dataset.label = b.textContent;
    }
  }
  for (const el of root.querySelectorAll("[data-audit]")) el.innerHTML = audit(claims);
}
