// The explainer films on the site: the front page's feature player (one Start here film, everyday or technical
// cut) and episode rail, "watch" chips and pills beside each step and report section, and one pop-up player.
// Film facts (titles, lengths, covers) come from media.js, written by tools/make_media.mjs from the videos.
// All markup is built from those constants; no outside text reaches innerHTML (titles go through esc()).
import { FILMS } from "./media.js";
import { SITE } from "./site.config.js";

const byId = new Map(FILMS.map((f) => [f.id, f]));
const root = document.documentElement;
const base = SITE.media.endsWith("/") ? SITE.media : `${SITE.media}/`;
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
export const long = (s) => { if (s < 60) return `${Math.round(s)} s`; const h = Math.round(s / 30) / 2; return `${Math.floor(h)}${h % 1 ? "½" : ""} min`; };
const src = (f) => `${base}${f.id}.mp4`;
const cover = (f) => `${base}${f.cover}`;
const lens = () => (root.dataset.detail === "full" ? "full" : "plain");
const startFor = (l) => FILMS.find((f) => f.kind === "start" && f.lens === l) || FILMS.find((f) => f.kind === "start");

let ccOn = true;
try { ccOn = localStorage.getItem("format-parity-cc") !== "off"; } catch { /* storage blocked */ }

// A <video> for one film, with its captions track (shown by default; the CC button turns it off).
function load(video, f, at = 0) {
  video.pause();
  for (const t of video.querySelectorAll("track")) t.remove();
  video.poster = cover(f);
  video.src = src(f);
  if (f.captions) {
    const tr = document.createElement("track");
    Object.assign(tr, { kind: "captions", srclang: "en", label: "English", src: `${base}${f.id}.vtt`, default: ccOn });
    video.append(tr);
    tr.addEventListener("load", () => { tr.track.mode = ccOn ? "showing" : "hidden"; });
  }
  video.dataset.playing = f.id;
  if (at) video.addEventListener("loadedmetadata", () => { video.currentTime = at; }, { once: true });
}
function setCaptions(video, on, button) {
  ccOn = on;
  try { localStorage.setItem("format-parity-cc", on ? "on" : "off"); } catch { /* ignore */ }
  for (const t of video.textTracks) t.mode = on ? "showing" : "hidden";
  for (const b of document.querySelectorAll("[data-cc]")) {
    b.setAttribute("aria-pressed", String(on));
    b.textContent = on ? "Captions on" : "Captions off";
  }
  button?.focus();
}
const ccButton = (f) => f.captions
  ? `<button type="button" class="tog cc" data-cc aria-pressed="${ccOn}">${ccOn ? "Captions on" : "Captions off"}</button>`
  : `<span class="cc-none">Every word is on screen</span>`;

// ------------------------------------------------------------------ the pop-up player
let dialog, dvideo;
function player() {
  if (dialog) return dialog;
  dialog = document.createElement("dialog");
  dialog.className = "player";
  dialog.setAttribute("aria-labelledby", "player-title");
  dialog.innerHTML = `
    <div class="player-head">
      <p class="player-code" data-p="code"></p>
      <h2 id="player-title" data-p="title"></h2>
      <button type="button" class="x" data-close aria-label="Close the film">✕</button>
    </div>
    <video controls playsinline preload="metadata"></video>
    <div class="player-foot" data-p="foot"></div>`;
  document.body.append(dialog);
  dvideo = dialog.querySelector("video");
  dialog.addEventListener("click", (e) => {
    if (e.target === dialog || e.target.closest("[data-close]")) dialog.close();
    const cc = e.target.closest("[data-cc]");
    if (cc) setCaptions(dvideo, cc.getAttribute("aria-pressed") !== "true", cc);
    if (e.target.closest("a[href^='#']")) dialog.close();
  });
  dialog.addEventListener("close", () => {
    dvideo.pause();
    dvideo.removeAttribute("src");
    dvideo.load();
    if (location.hash.startsWith("#film=")) history.replaceState(null, "", location.pathname + location.search);
  });
  return dialog;
}

export function openFilm(id, { at = 0, play = true } = {}) {
  const f = byId.get(id);
  if (!f) return;
  player();
  dialog.querySelector('[data-p="code"]').textContent = `${f.code}, ${long(f.dur)}`;
  dialog.querySelector('[data-p="title"]').textContent = f.title;
  const here = f.anchor && document.getElementById(f.anchor);
  const to = !f.anchor ? "" : here ? `#${f.anchor}` : f.anchor === "check" ? "index.html#check" : `lab.html#${f.anchor}`;
  const toLabel = f.anchor === "check" ? "See where the study stands" : `Try it yourself: step ${f.anchor?.slice(1)}`;
  dialog.querySelector('[data-p="foot"]').innerHTML = `
    <p class="blurb">${esc(f.blurb)}</p>
    <div class="player-actions">${ccButton(f)}
      ${to ? `<a class="tog" href="${esc(to)}">${esc(toLabel)}</a>` : ""}
      <button type="button" class="tog" data-share-film="${esc(f.id)}">Share this film</button></div>`;
  dialog.classList.toggle("tall", f.id === "v0-teaser");
  dialog.classList.toggle("square", f.id === "v0-teaser-square");
  load(dvideo, f, at);
  dialog.showModal();
  if (play) dvideo.play().catch(() => { /* the reader presses play */ });
}

// ------------------------------------------------------------------ watch chips, pills, cards and the rail
function chip(el) {
  const f = byId.get(el.dataset.film);
  if (!f) { el.remove(); return; }
  el.type = "button";
  const code = f.kind === "start" ? `Start here, ${f.lens === "full" ? "technical" : "everyday"} cut` : f.code;
  el.setAttribute("aria-label", `Watch ${code}: ${f.title}, ${long(f.dur)}`);
  if (el.dataset.chip === "pill") {
    el.classList.add("ep-pill");
    el.innerHTML = `<span class="pp" aria-hidden="true"></span><span>${esc(f.title)}</span><span class="d">${long(f.dur)}</span>`;
    return;
  }
  el.classList.add("film-chip");
  el.innerHTML = `<img src="${cover(f)}" alt="" loading="lazy" width="96" height="54"><span class="t"><span class="k">Watch: ${esc(code)}</span>${esc(f.title)}</span><span class="d">${long(f.dur)}</span>`;
}

const card = (f) => `
  <li><button type="button" class="film-card" data-open="${esc(f.id)}" aria-label="Watch ${esc(f.code)}: ${esc(f.title)}, ${long(f.dur)}">
    <span class="frame"><img src="${cover(f)}" alt="" loading="lazy" width="320" height="180"><span class="dur">${long(f.dur)}</span></span>
    <span class="code">${esc(f.code)}</span><span class="name">${esc(f.title)}</span><span class="blurb">${esc(f.blurb)}</span>
  </button></li>`;

// A muted preview starts when the pointer rests on a film card (mouse and trackpad only; never with reduced motion).
const canPreview = () => matchMedia("(hover: hover) and (pointer: fine)").matches && !matchMedia("(prefers-reduced-motion: reduce)").matches;
function previews(scope) {
  if (!canPreview()) return;
  for (const b of scope.querySelectorAll(".film-card[data-open]")) {
    const f = byId.get(b.dataset.open), frame = b.querySelector(".frame");
    let v = null, wait = 0;
    const stop = () => { clearTimeout(wait); if (v) { v.pause(); v.removeAttribute("src"); v.load(); v.remove(); v = null; } };
    b.addEventListener("pointerenter", () => {
      wait = setTimeout(() => {
        v = Object.assign(document.createElement("video"), { muted: true, loop: true, playsInline: true, preload: "auto" });
        v.setAttribute("aria-hidden", "true");
        v.src = `${src(f)}#t=${Math.round(f.dur * 0.18)}`;
        v.addEventListener("playing", () => v?.classList.add("on"), { once: true });
        frame.append(v);
        v.play().catch(stop);
      }, 220);
    });
    b.addEventListener("pointerleave", stop);
    b.addEventListener("click", stop);
  }
}

// The episode rail on the front page: the hook, then Episodes 1 to 8.
function rail(el) {
  const list = ["v1-hook", ...FILMS.filter((f) => f.kind === "episode").map((f) => f.id)].map((id) => byId.get(id)).filter(Boolean);
  el.innerHTML = `<ol aria-label="Short films">${list.map(card).join("")}</ol>`;
  previews(el);
}

// The front page's feature player: one Start here film inline, everyday or technical cut. While it plays, scrolling
// away moves it to a small player in the corner; scrolling back returns it.
// data-feature="results": the same player for the results film; until that film exists, a quiet slot that says so.
function feature(el) {
  const kind = el.dataset.feature === "results" ? "results" : "start";
  const cuts = FILMS.filter((f) => f.kind === kind);
  if (!cuts.length && kind === "results") {
    el.classList.add("rfilm");
    el.innerHTML = `<div class="rfilm-wait"><span class="ring" aria-hidden="true"></span><strong>The results film</strong>
      <span>In production. It will play right here, with captions.</span></div>`;
    return;
  }
  if (!cuts.length) { el.remove(); return; }
  if (kind === "results") el.classList.add("rfilm-on");
  const cutName = (f) => (cuts.length < 2 ? "film" : `${f.lens === "full" ? "technical" : "everyday"} cut`);
  let cur = cuts.find((f) => f.lens === lens()) || cuts[0];
  // with two cuts, the cut follows the reader's lens (everyday or technical) while nothing is playing
  const followLens = (video, show) => {
    if (cuts.length < 2) return;
    new MutationObserver(() => {
      const f = cuts.find((x) => x.lens === lens());
      if (f && f !== cur && video.paused) show(f);
    }).observe(root, { attributes: true, attributeFilter: ["data-detail"] });
  };
  if (el.dataset.plain === "true") {          // the report: a plain player with its captions and a cut switch
    el.classList.add("rfilm");
    el.innerHTML = `${cuts.length > 1 ? `<p class="cut-pick"><span class="seg" role="group" aria-label="Which cut">${cuts.map((f) =>
      `<button type="button" data-cut="${esc(f.id)}" aria-pressed="false">${f.lens === "full" ? "Technical" : "Everyday"} cut, ${long(f.dur)}</button>`).join("")}</span></p>` : ""}
      <video controls playsinline preload="none"></video>`;
    const video = el.querySelector("video");
    const pick = (f) => {
      cur = f;
      load(video, f);
      el.querySelectorAll("[data-cut]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.cut === f.id)));
    };
    pick(cur);
    el.addEventListener("click", (e) => {
      const b = e.target.closest("[data-cut]");
      if (b && b.dataset.cut !== cur.id) pick(byId.get(b.dataset.cut));
    });
    followLens(video, pick);
    return;
  }
  el.innerHTML = `
    <div class="feature-screen">
      <div class="vwrap"><video playsinline preload="none"></video><button type="button" class="undock" data-undock hidden aria-label="Stop the film and close the small player">✕</button></div>
      <span class="poster-shade" aria-hidden="true"></span>
      <button type="button" class="big-play glass" data-big-play><span class="tri" aria-hidden="true"></span><span data-f="label"></span></button>
    </div>
    <div class="feature-bar">
      ${cuts.length > 1 ? `<span class="cuts glass" role="group" aria-label="Which cut">${cuts.map((f) =>
        `<button type="button" data-cut="${esc(f.id)}" aria-pressed="${f === cur}">${f.lens === "full" ? "Technical" : "Everyday"}<span class="m">${long(f.dur)}</span></button>`).join("")}</span>` : ""}
      <p class="feature-blurb" data-f="blurb"></p>
      <span data-f="cc"></span>
    </div>`;
  const video = el.querySelector("video"), wrap = el.querySelector(".vwrap"), undock = el.querySelector("[data-undock]");
  const show = (f) => {
    cur = f;
    load(video, f);
    video.controls = false;
    el.classList.remove("playing");
    el.querySelectorAll("[data-cut]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.cut === f.id)));
    el.querySelector('[data-f="blurb"]').textContent = f.blurb;
    el.querySelector('[data-f="label"]').textContent = `Play the ${cutName(f)}, ${long(f.dur)}`;
    el.querySelector('[data-f="cc"]').innerHTML = ccButton(f);
  };
  const play = () => { video.controls = true; el.classList.add("playing"); video.play().catch(() => {}); };
  show(cur);
  followLens(video, show);
  el.addEventListener("click", (e) => {
    const cut = e.target.closest("[data-cut]");
    if (cut && cut.dataset.cut !== cur.id) { const was = !video.paused; show(byId.get(cut.dataset.cut)); if (was) play(); }
    if (e.target.closest("[data-big-play]")) play();
    const cc = e.target.closest("[data-cc]");
    if (cc) setCaptions(video, cc.getAttribute("aria-pressed") !== "true", cc);
    if (e.target.closest("[data-undock]")) { video.pause(); dock(false); }
  });
  const dock = (on) => { wrap.classList.toggle("docked", on); undock.hidden = !on; };
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(([e]) => { dock(!e.isIntersecting && !video.paused); }, { threshold: 0.25 })
      .observe(el.querySelector(".feature-screen"));
  }
  video.addEventListener("pause", () => { if (wrap.classList.contains("docked") && video.ended) dock(false); });
  el.playNow = () => { el.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "center" }); play(); };
}

for (const el of document.querySelectorAll("[data-film]")) chip(el);
for (const el of document.querySelectorAll("[data-rail]")) rail(el);
for (const el of document.querySelectorAll("[data-feature]")) feature(el);
document.addEventListener("click", (e) => {
  const b = e.target.closest("[data-film], [data-open]");
  if (b && !b.closest("dialog")) openFilm(b.dataset.film || b.dataset.open);
});
// A shared link to one film: page.html#film=e2-quantization (opens the player; the reader presses play).
const m = /^#film=([\w-]+)$/.exec(location.hash);
if (m && byId.has(m[1])) openFilm(m[1], { play: false });
