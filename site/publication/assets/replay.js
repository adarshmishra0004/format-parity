// The replay audit: `formatparity replay` re-sends a random sample of traced model calls through a fresh proxy and
// counts how many give the same tokens. tools/stage.sh copies its JSON report to data/replay.json, and pages show
// its counts with <span data-replay="n_identical"></span>. Nothing here is typed by hand: every value is read from
// that file, and a file that did not pass (see replayProblems) shows as missing, never as a pass.

import { esc } from "./claims.js";

export const REPLAY_URL = "data/replay.json";

const count = (x) => (Number.isInteger(x) && x >= 0 ? x.toLocaleString("en-US") : null);

// name -> (report) => text, or null if the report lacks it
export const REPLAY_FIELDS = {
  n_requested: (r) => count(r.n_requested),
  n_replayed: (r) => count(r.n_replayed),
  n_identical: (r) => count(r.n_identical),
  n_different: (r) => count(r.n_different),
  n_error: (r) => count(r.n_error),
  seed: (r) => count(r.seed),
  calls: (r) => count(r.population?.calls),
  replayable: (r) => count(r.population?.replayable),
  closed_runs: (r) => count(r.population?.closed_runs),
  // the sample as a share of all traced calls, to the whole percent
  share: (r) => (r.population?.calls > 0 && Number.isInteger(r.n_replayed)
    ? `${Math.round((100 * r.n_replayed) / r.population.calls)}%` : null),
};

// Empty when the report shows a clean pass: every sampled call replayed with identical tokens, none different, no
// errors, and every traced call rebuildable from the traces.
export function replayProblems(r) {
  const p = [];
  if (!r || typeof r !== "object") return ["no replay report"];
  if (r.schema !== "replay/1") p.push(`schema is ${JSON.stringify(r.schema)}, expected "replay/1"`);
  if (r.ok !== true) p.push("ok is not true");
  if (!(Number.isInteger(r.n_replayed) && r.n_replayed > 0)) p.push("n_replayed is not a positive count");
  if (r.n_identical !== r.n_replayed) p.push(`n_identical (${r.n_identical}) differs from n_replayed (${r.n_replayed})`);
  if (r.n_different !== 0) p.push(`n_different is ${r.n_different}`);
  if (r.n_error !== 0) p.push(`n_error is ${r.n_error}`);
  const pop = r.population ?? {};
  if (!(Number.isInteger(pop.calls) && pop.calls > 0)) p.push("population.calls is not a positive count");
  if (pop.unrebuildable !== 0 || pop.replayable !== pop.calls) p.push("not every traced call could be rebuilt");
  for (const [name, f] of Object.entries(REPLAY_FIELDS)) if (f(r) == null) p.push(`cannot read ${name}`);
  return p;
}

const missing = (name, why) =>
  `<span class="missing" title="${esc(why)}">missing: replay ${esc(name)}</span>`;

export async function fillReplay(root) {
  const els = root.querySelectorAll("[data-replay]");
  if (!els.length) return;
  let report = null, why = "";
  try {
    const res = await fetch(REPLAY_URL, { cache: "no-store" });
    if (res.ok) report = await res.json();
    else why = `${REPLAY_URL}: HTTP ${res.status}`;
  } catch (err) {
    why = `${REPLAY_URL}: ${err.message}`;
  }
  const problems = report ? replayProblems(report) : [why || "no replay report"];
  if (problems.length) console.warn("replay audit not shown:", problems);
  for (const el of els) {
    const name = el.dataset.replay;
    const text = !problems.length && REPLAY_FIELDS[name] ? REPLAY_FIELDS[name](report) : null;
    el.innerHTML = text != null ? esc(text) : missing(name, problems.join("; ") || `unknown field ${name}`);
  }
}
