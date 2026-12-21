// Loads claims.json and hands out its numbers. Nothing on the site is typed by hand: every result number is
// looked up here by claim id (CLAUDE.md rule 7). A missing id renders as a red "missing" marker, never a number.

export const SCHEMA = "samebits-claims/1";
const SOURCES = [
  { url: "data/claims.json", placeholder: false },              // copied from <repo>/data/claims.json by tools/stage.sh
  { url: "data/claims.placeholder.json", placeholder: true },   // synthetic, for building the page before analysis
];

export class Claims {
  constructor(doc, { placeholder, url }) {
    if (doc.schema !== SCHEMA) throw new Error(`${url}: schema is ${doc.schema}, expected ${SCHEMA}`);
    this.doc = doc;
    this.url = url;
    this.placeholder = placeholder || doc.placeholder === true;
    this.byId = new Map(doc.claims.map((c) => [c.id, c]));
    this.read = new Set();
    this.missing = new Set();
  }

  get(id) {
    this.read.add(id);
    const c = this.byId.get(id);
    if (!c) this.missing.add(id);
    return c ?? null;
  }

  meta(key) {
    return this.doc[key];
  }
}

// One fetch per page: every script that asks shares the same promise (the file is a few MB).
let pending = null;
export function loadClaims() {
  pending ??= fetchClaims();
  return pending;
}

async function fetchClaims() {
  const tried = [];
  for (const source of SOURCES) {
    try {
      const response = await fetch(source.url, { cache: "no-store" });
      if (!response.ok) { tried.push(`${source.url}: HTTP ${response.status}`); continue; }
      return new Claims(await response.json(), source);
    } catch (err) {
      tried.push(`${source.url}: ${err.message}`);
    }
  }
  throw new Error(`no claims file could be read (${tried.join("; ")})`);
}

// ---------------------------------------------------------------- formatting
const isNum = (x) => typeof x === "number" && Number.isFinite(x);
const fixed = (x, d) => x.toFixed(d).replace(/^-(0\.?0*)$/, "$1");
const signed = (x, d) => (x > 0 ? "+" : x < 0 ? "−" : "") + fixed(Math.abs(x), d);

export const FORMAT = {
  pct: (x) => `${fixed(100 * x, 1)}%`,                 // a rate in [0, 1]
  pp: (x) => `${signed(100 * x, 1)} pp`,               // a difference of rates, shown in percentage points
  pp3: (x) => `${signed(100 * x, 3)} pp`,              // the same, to 0.001 pp (H3's excess flip rates are under 1 pp;
                                                       // one interval starts 0.003 pp above zero)
  ppSize3: (x) => `${fixed(100 * x, 3)} pp`,           // a size to 0.001 pp (H3's noise floors)
  ppRaw: (x) => `${signed(x, 1)} pp`,                  // a number already in percentage points
  ppAbs: (x) => `${fixed(x, 1)} pp`,                   // a size in percentage points (noise floors)
  ppSize: (x) => `${fixed(100 * x, 1)} pp`,            // a size given as a fraction, shown in percentage points
  tps: (x) => `${Math.round(x)}`,                      // tokens per second
  ratio: (x) => `${fixed(100 * x, 1)}%`,               // agent retention
  bpw: (x) => fixed(x, 2),
  gb: (x) => fixed(x, 1),
  p: (x) => (x < 0.001 ? "< 0.001" : fixed(x, 3)),
  int: (x) => Math.round(x).toLocaleString("en-US"),
  num: (x) => fixed(x, 3),
  plain: (x) => String(x),                             // as written in the file (alpha, seeds)
  slope: (x) => `${signed(100 * x, 2)} pp per doubling`,
};

export function formatValue(value, format = "num") {
  if (typeof value === "string") return value;
  if (!isNum(value)) return null;
  return (FORMAT[format] ?? FORMAT.num)(value);
}

// A unit written after the number ("pp", "pp per doubling") is said once, after the upper bound: [−10.33, +0.67 pp per doubling].
export function formatCi(ci, format = "num") {
  if (!Array.isArray(ci) || !ci.every(isNum)) return null;
  const lo = formatValue(ci[0], format);
  const hi = formatValue(ci[1], format);
  const unit = / ([a-z][a-z ]*)$/.exec(hi)?.[0];
  return unit && lo.endsWith(unit) ? `[${lo.slice(0, -unit.length)}, ${hi}]` : `[${lo}, ${hi}]`;
}

// ---------------------------------------------------------------- HTML for one number
export const esc = (s) => String(s).replace(/[&<>"]/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[ch]));

export function missingHtml(id) {
  return `<span class="missing" title="claims.json has no claim '${esc(id)}'">missing: ${esc(id)}</span>`;
}

// <x data-when="H3" data-verdict-is="not run"> shows only while that claim has that verdict; data-verdict-not shows
// only while it has any other. Lets text written before a result switch by itself when claims.json is rebuilt.
export function applyWhen(root, claims) {
  for (const el of root.querySelectorAll("[data-when]")) {
    const v = claims.get(el.dataset.when)?.verdict ?? null;
    const { verdictIs, verdictNot } = el.dataset;
    el.hidden = verdictIs != null ? v !== verdictIs : v === verdictNot;
  }
}

// One field of one claim as an inline span. field: estimate | ci | p | p_holm | floor | verdict | n_items.
export function claimHtml(claims, id, field = "estimate", format = "num", { withCi = false } = {}) {
  const c = claims.get(id);
  if (!c) return missingHtml(id);
  let text;
  if (field === "ci") text = formatCi(c.ci, format);
  else if (field === "verdict") text = c.verdict;
  else if (field === "n_items" || field === "n_dropped") text = formatValue(c[field], "int");
  else text = formatValue(c[field], format);
  if (text != null) text = esc(text);                        // claims.json is data: escape every string from it
  if (withCi && text != null) {
    const ci = formatCi(c.ci, format);
    if (ci) text += ` <span class="ci">${esc(ci)}</span>`;
  }
  const cls = `claim${claims.placeholder ? " ph" : ""}${text == null ? " empty" : ""}`;
  const shown = text ?? (c.verdict ? esc(c.verdict) : "n/a");
  return `<span class="${cls}" data-id="${esc(id)}" title="${esc(id)}">${shown}</span>`;
}

// Fill every <span data-claim="id" data-field="estimate" data-format="pct"> and <span data-meta="key">.
export function fillInline(root, claims) {
  for (const el of root.querySelectorAll("[data-claim]")) {
    const { claim, field = "estimate", format = "num" } = el.dataset;
    el.outerHTML = claimHtml(claims, claim, field, format, { withCi: el.dataset.ci === "true" });
  }
  for (const el of root.querySelectorAll("[data-meta]")) {
    const value = claims.meta(el.dataset.meta);
    el.textContent = formatValue(value, el.dataset.format ?? "num") ?? `missing: ${el.dataset.meta}`;
    el.classList.add("claim", "meta");
    if (value == null) el.classList.add("missing");
  }
}
