// Build the site's film list from the finished videos in ../../video, and link (or copy) the files the site plays.
//
//   node tools/make_media.mjs            # local preview: media/ holds symlinks to the renders
//   node tools/make_media.mjs --copy     # publishing: media/ holds real copies (git and Pages cannot follow links)
//
// Reads, never edits, ../../video: the viewing page's film list (video/site/index.html, written by kit/site.py) for
// titles and lengths, each film's renders/<id>.mp4 and <id>.vtt, and video/site/posters/<id>.jpg.
// Chapter times are found in each film's own captions, so they stay right when a film is re-rendered.
// Covers: one frame per film at the PLAN's "cover" point (a fraction of its length), taken with ffmpeg at 1280 px
// into media/covers/ (a light, single-frame read). Without ffmpeg the kit's 640 px posters are used instead.
// Writes assets/media.js (no study numbers: titles, lengths and chapter times of the films only).
import { readFileSync, writeFileSync, mkdirSync, existsSync, rmSync, symlinkSync, copyFileSync, lstatSync } from "node:fs";
import { dirname, join, relative, resolve } from "node:path";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const here = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const video = resolve(here, "../../video");
const media = join(here, "media");
const copy = process.argv.includes("--copy");

// Which films the site uses, how it describes them, and which tour step each one goes with.
const PLAN = {
  "start-here-impact": { kind: "start", cover: 0.49, lens: "plain", blurb: "The whole study in four minutes. No background needed.",
    chapters: [["During a setup test", "The $212 flight"], ["An AI model is a huge list", "Squeezing a model"],
      ["Chat is forgiving", "Agents act"], ["On a Mac, there are two", "Two ways to pack"], ["Here's a catch", "Same label, different weight"],
      ["So, at the same real size", "The question"], ["We test one family", "Three exams"], ["To keep it fair", "A fair race"],
      ["Agents have a little luck", "Luck"], ["And we called our shot", "Calling our shot"], ["Remember the $212", "Back to the flight"]] },
  "start-here-technical": { kind: "start", cover: 0.4, lens: "full", blurb: "The same story with the method: recipes, sampler, parity gate and statistics.",
    chapters: [["During our parity check", "The parity slip"], ["A model is its weights", "Bits and groups"],
      ["Chat tolerates noise", "Decision tokens"], ["On Apple Silicon, there are two", "Two stacks"],
      ["Q4_K_M measures", "Same label, different size"], ["We pre-registered six", "Six questions"],
      ["The models: Qwen3.5", "Models and recipes"], ["There are three benchmarks", "Benchmarks"], ["Fairness is engineered", "Fairness"],
      ["The parity gate", "The parity gate"], ["Damage is measured", "Damage and the decision rule"],
      ["All of this was frozen", "Frozen rules and receipts"], ["So the payoff", "The payoff"]] },
  // The results film (made after the analysis). Any of these ids is picked up; two cuts show a switch, one plays alone.
  // Covers: the held headline frame, "It's not the format. It's the bits." (50.5 s and 90.5 s in).
  "results": { kind: "results", cover: 0.5, blurb: "What the study found, and what it means for you." },
  "results-impact": { kind: "results", code: "The results", cover: 0.192, lens: "plain", blurb: "What the study found, and what it means for you." },
  "results-technical": { kind: "results", code: "The results", cover: 0.2215, lens: "full", blurb: "The results with the statistics: effects, intervals and noise floors." },
  "v1-hook": { kind: "short", cover: 0.64, blurb: "Why the question matters, in 90 seconds." },
  "v0-teaser-square": { kind: "teaser", cover: 0.4, blurb: "20 seconds, square, made for social feeds." },
  "v0-teaser": { kind: "teaser", cover: 0.4, blurb: "20 seconds, vertical, made for phone feeds." },
  "e1-agent": { kind: "episode", cover: 0.6, anchor: "s4", goes: "Goes with step 4", blurb: "A chatbot talks. An agent acts, through tools, in a strict format." },
  "e2-quantization": { kind: "episode", cover: 0.4, anchor: "s1", goes: "Goes with step 1", blurb: "Rounding billions of numbers so a model fits on a laptop." },
  "e3-two-ways": { kind: "episode", cover: 0.4, anchor: "s3", goes: "Goes with step 3", blurb: "One model, two kinds of file, two engines." },
  "e4-same-size": { kind: "episode", cover: 0.6, anchor: "s3", goes: "Goes with step 3", blurb: "Two files both called 4-bit can weigh quite different amounts." },
  "e5-testing": { kind: "episode", cover: 0.2, anchor: "s5", goes: "Goes with step 5", blurb: "Three exams, like a driving test." },
  "e6-fair-race": { kind: "episode", cover: 0.4, anchor: "s6", goes: "Goes with step 6", blurb: "One track, one stopwatch: only the file changes." },
  "e7-luck": { kind: "episode", cover: 0.6, anchor: "s8", goes: "Goes with step 8", blurb: "When is a gap bigger than luck alone can make?" },
  "e8-calling-our-shot": { kind: "episode", cover: 0.6, anchor: "check", goes: "Goes with Check our work", blurb: "Rules sealed and dated before the main tests." },
};

const page = readFileSync(join(video, "site/index.html"), "utf8");
const at = page.indexOf('[{"id"');
if (at < 0) throw new Error("film list not found in video/site/index.html (rerun kit/site.py there)");
// The list is a JSON array; find its end by scanning brackets outside strings, then parse it as data.
function arrayEnd(text, start) {
  let depth = 0, inStr = false;
  for (let i = start; i < text.length; i++) {
    const c = text[i];
    if (inStr) { if (c === "\\") i++; else if (c === '"') inStr = false; continue; }
    if (c === '"') inStr = true;
    else if (c === "[" || c === "{") depth++;
    else if ((c === "]" || c === "}") && --depth === 0) return i + 1;
  }
  throw new Error("film list is not closed");
}
const listed = new Map(JSON.parse(page.slice(at, arrayEnd(page, at))).map((f) => [f.id, f]));

const cues = (vtt) => vtt.split(/\n\n+/).slice(1).map((block) => {
  const [time, ...text] = block.trim().split("\n");
  const m = /^(\d+):(\d+):(\d+\.\d+)/.exec(time || "");
  return m ? { t: +m[1] * 3600 + +m[2] * 60 + +m[3], text: text.join(" ") } : null;
}).filter(Boolean);

function place(from, to) {
  if (existsSync(to) || isLink(to)) rmSync(to);
  if (copy) copyFileSync(from, to);
  else symlinkSync(relative(dirname(to), from), to);
}
function isLink(p) { try { return lstatSync(p).isSymbolicLink(); } catch { return false; } }

mkdirSync(join(media, "posters"), { recursive: true });
mkdirSync(join(media, "covers"), { recursive: true });
const out = [];
for (const [id, plan] of Object.entries(PLAN)) {
  const f = listed.get(id);
  const mp4 = join(video, id, "renders", `${id}.mp4`);
  const vtt = join(video, id, "renders", `${id}.vtt`);
  const poster = join(video, "site/posters", `${id}.jpg`);
  if (!f || !existsSync(mp4) || !existsSync(poster)) { console.warn(`skip ${id}: not rendered yet`); continue; }
  place(mp4, join(media, `${id}.mp4`));
  place(poster, join(media, "posters", `${id}.jpg`));
  let cover = `posters/${id}.jpg`;
  try {
    execFileSync("ffmpeg", ["-v", "error", "-y", "-ss", String(+(f.dur * plan.cover).toFixed(2)), "-i", mp4, "-frames:v", "1",
      "-vf", "scale=1280:-2", "-q:v", "4", join(media, "covers", `${id}.jpg`)]);
    cover = `covers/${id}.jpg`;
  } catch { console.warn(`${id}: no ffmpeg cover, using the kit poster`); }
  const text = existsSync(vtt) ? readFileSync(vtt, "utf8") : "";
  const hasCaptions = cues(text).length > 0;
  if (hasCaptions) place(vtt, join(media, `${id}.vtt`));
  const film = { id, kind: plan.kind, code: f.code || plan.code || "", title: f.title.replace(/ \((everyday|technical|builder) cut\)$/, ""), dur: f.dur,
    blurb: plan.blurb, captions: hasCaptions, cover };
  if (plan.lens) film.lens = plan.lens;
  if (plan.anchor) Object.assign(film, { anchor: plan.anchor, goes: plan.goes });
  if (plan.chapters) {
    const list = cues(text);
    film.chapters = plan.chapters.map(([phrase, title]) => {
      const c = list.find((x) => x.text.includes(phrase));
      if (!c) throw new Error(`${id}: chapter phrase not found in captions: "${phrase}"`);
      return [Math.max(0, Math.floor(c.t - 0.5)), title];
    });
  }
  out.push(film);
}

writeFileSync(join(here, "assets/media.js"), `// Written by tools/make_media.mjs from ../../video. Do not edit by hand: rerun the tool after a film changes.
// Titles, lengths (seconds) and chapter start times of the explainer films. No study results.
export const FILMS = [
${out.map((f) => "  " + JSON.stringify(f)).join(",\n")},
];
`);
console.log(`${out.length} films -> assets/media.js; files ${copy ? "copied" : "linked"} into media/`);
