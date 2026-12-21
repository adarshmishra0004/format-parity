// Checks a claims.json against what the site reads.
//
//   node tools/check_claims.mjs [path/to/claims.json] [path/to/replay.json] [--allow-placeholder]
//
// Also checks the replay audit (default: replay.json beside the claims file): it must exist and show a clean pass
// (assets/replay.js replayProblems), and every data-replay="…" field on the pages must read from it.
// Fails (exit 1) if the schema is wrong, if the file is the placeholder (unless --allow-placeholder), or if any
// claim id the site reads is missing: the figure ids (assets/ids.js) plus every data-claim="…" written inline in
// the HTML pages, or if any computed value (data-calc, assets/derived.js) cannot be computed. Lists ids that are
// present but carry neither a number nor a verdict, as a warning. Reads only the given file and the site's own HTML.

import { readFileSync, readdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { allSiteIds } from "../assets/ids.js";
import { CALC } from "../assets/derived.js";
import { REPLAY_FIELDS, replayProblems } from "../assets/replay.js";
import { dirname, join } from "node:path";

const args = process.argv.slice(2);
const allowPlaceholder = args.includes("--allow-placeholder");
const paths = args.filter((a) => !a.startsWith("--"));
const path = paths[0] ?? fileURLToPath(new URL("../data/claims.json", import.meta.url));
const replayPath = paths[1] ?? join(dirname(path), "replay.json");

const problems = [];
let doc;
try {
  doc = JSON.parse(readFileSync(path, "utf8"));
} catch (err) {
  console.error(`cannot read ${path}: ${err.message}`);
  process.exit(1);
}
if (doc.schema !== "samebits-claims/1") problems.push(`schema is ${JSON.stringify(doc.schema)}, expected "samebits-claims/1"`);
if (doc.placeholder === true && !allowPlaceholder) problems.push("this is the PLACEHOLDER file (synthetic numbers); it must never be published");

const byId = new Map((doc.claims ?? []).map((c) => [c.id, c]));
const site = new URL("../", import.meta.url);
const pages = readdirSync(site).filter((f) => f.endsWith(".html")).map((f) => readFileSync(new URL(f, site), "utf8"));
// ids written inline: data-claim="id", data-of="id" (derived.js), data-when="id" (claims.js applyWhen)
const inline = pages.flatMap((html) => [...html.matchAll(/data-(?:claim|of|when)="([^"]+)"/g)].map((m) => m[1]));
const calcs = [...new Set(pages.flatMap((html) => [...html.matchAll(/data-calc="([^"]+)"/g)].map((m) => m[1])))];
const unknownCalc = calcs.filter((name) => !CALC[name]);
if (unknownCalc.length) problems.push(`data-calc names derived.js does not define: ${unknownCalc.join(", ")}`);
// every computed value, with its attributes, must compute from this file (some read ids that depend on the data,
// such as the bit-width grid, so this is the only check that covers them)
const claimsView = { get: (id) => byId.get(id), byId, placeholder: doc.placeholder === true };
const attr = (tag, name) => new RegExp(`\\bdata-${name}="([^"]*)"`).exec(tag)?.[1];
const failedCalc = [...new Set(pages.flatMap((html) => [...html.matchAll(/<[^>]*\bdata-calc="[^"]+"[^>]*>/g)].map((m) => m[0])))]
  .filter((tag) => {
    const name = attr(tag, "calc");
    if (!CALC[name]) return false;
    const dataset = { of: attr(tag, "of"), format: attr(tag, "format"), case: attr(tag, "case") };
    return CALC[name](claimsView, { dataset }) == null;
  });
for (const tag of failedCalc) console.log(`  CANNOT COMPUTE ${tag}`);
if (failedCalc.length) problems.push(`${failedCalc.length} computed values cannot be computed from this file`);
const wanted = [...new Set([...allSiteIds(), ...inline])].sort();
const missing = wanted.filter((id) => !byId.has(id));
const empty = wanted.filter((id) => byId.has(id) && byId.get(id).estimate == null && byId.get(id).floor == null && byId.get(id).verdict == null);

console.log(`${path}\n  site reads ${wanted.length} ids and ${calcs.length} computed values; file has ${byId.size} claims; missing ${missing.length}; empty ${empty.length}`);
for (const id of missing) console.log(`  MISSING ${id}`);
for (const id of empty) console.log(`  empty   ${id}`);
if (missing.length) problems.push(`${missing.length} ids the site reads are not in the file`);

// the replay audit
let replay = null;
try {
  replay = JSON.parse(readFileSync(replayPath, "utf8"));
} catch (err) {
  problems.push(`replay audit: cannot read ${replayPath}: ${err.message}`);
}
if (replay) for (const p of replayProblems(replay)) problems.push(`replay audit ${replayPath}: ${p}`);
const replayNames = [...new Set(pages.flatMap((html) => [...html.matchAll(/data-replay="([^"]+)"/g)].map((m) => m[1])))];
const badReplay = replayNames.filter((n) => !REPLAY_FIELDS[n] || (replay && REPLAY_FIELDS[n](replay) == null));
if (badReplay.length) problems.push(`data-replay fields that cannot be read: ${badReplay.join(", ")}`);
if (replay) console.log(`${replayPath}\n  replay audit ${replay.audit_id}: ${replay.n_identical} of ${replay.n_replayed} identical; ${replayNames.length} fields shown`);

if (problems.length) {
  for (const p of problems) console.error(`FAIL: ${p}`);
  process.exit(1);
}
console.log("OK");
