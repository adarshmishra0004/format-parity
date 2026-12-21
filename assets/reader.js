// Reading aids for a mixed audience. Static page text only; no claims.json data passes through here.
//  1. Detail level. "plain" (default) folds every <details class="tech"> and hides .tech-col table columns;
//     "full" opens them all. Set by the top-bar switch, by links with data-detail="full", or by ?detail=full in the
//     URL; remembered per browser where storage works.
//  2. Glossary pop-ups. Every <a class="term" href="#g-…"> shows that glossary entry on hover, focus or tap.
//  3. A link to an anchor inside a folded section opens that section; printing opens everything.

const root = document.documentElement;
const KEY = "format-parity-detail";

// ------------------------------------------------------------------ 1. detail level
function setDetail(mode, save = true) {
  if (root.dataset.detailLock) mode = root.dataset.detailLock;
  root.dataset.detail = mode;
  for (const d of document.querySelectorAll("details.tech")) d.open = mode === "full";
  for (const b of document.querySelectorAll("[data-detail-set]")) b.setAttribute("aria-pressed", String(b.dataset.detailSet === mode));
  if (save) try { localStorage.setItem(KEY, mode); } catch { /* storage blocked */ }
}

// a page can fix its level (the report reads as a paper, everything shown): <html data-detail-lock="full">
let initial = root.dataset.detailLock || new URLSearchParams(location.search).get("detail");
if (initial !== "full" && initial !== "plain") {
  try { initial = localStorage.getItem(KEY); } catch { initial = null; }
}
setDetail(initial === "full" ? "full" : "plain", false);

document.addEventListener("click", (e) => {
  const set = e.target.closest("[data-detail-set]");
  if (set) setDetail(set.dataset.detailSet);
  const link = e.target.closest("a[data-detail]");
  if (link) setDetail(link.dataset.detail);
});

// ------------------------------------------------------------------ 3. anchors inside folded sections, printing
function revealHash() {
  const id = decodeURIComponent(location.hash.slice(1));
  const el = id && document.getElementById(id);
  if (!el) return;
  let opened = false;
  for (let d = el.closest("details"); d; d = d.parentElement?.closest("details")) {
    if (!d.open) { d.open = true; opened = true; }
  }
  if (opened) el.scrollIntoView();
}
addEventListener("hashchange", revealHash);
revealHash();

let closedBeforePrint = [];
addEventListener("beforeprint", () => {
  closedBeforePrint = [...document.querySelectorAll("details:not([open])")];
  for (const d of closedBeforePrint) d.open = true;
});
addEventListener("afterprint", () => {
  for (const d of closedBeforePrint) d.open = false;
  closedBeforePrint = [];
});

// ------------------------------------------------------------------ 2. glossary pop-ups
const pop = document.createElement("div");
pop.className = "term-pop";
pop.id = "term-pop";
pop.setAttribute("role", "tooltip");
pop.hidden = true;
document.body.append(pop);
let current = null;
let hideTimer = 0;
let shownAt = 0;

function entryFor(term) {
  const id = term.getAttribute("href")?.slice(1);
  const entry = id && document.getElementById(id);
  return entry?.querySelector("dt") && entry.querySelector("dd") ? { id, entry } : null;
}

function show(term) {
  const found = entryFor(term);
  if (!found) return;
  clearTimeout(hideTimer);
  if (current && current !== term) current.removeAttribute("aria-expanded");
  if (current !== term || pop.hidden) shownAt = performance.now();
  current = term;
  const title = document.createElement("b");
  title.textContent = found.entry.querySelector("dt").textContent;
  const body = document.createElement("p");
  body.textContent = found.entry.querySelector("dd").textContent.replace(/\s+/g, " ").trim();
  const more = document.createElement("a");
  more.href = `#${found.id}`;
  more.textContent = "Open in the glossary";
  pop.replaceChildren(title, body, more);
  pop.hidden = false;
  term.setAttribute("aria-expanded", "true");
  term.setAttribute("aria-describedby", "term-pop");
  place(term);
}

function place(term) {
  const r = term.getBoundingClientRect();
  const pw = pop.offsetWidth, ph = pop.offsetHeight;
  const left = Math.max(12, Math.min(r.left, innerWidth - pw - 12));
  const below = r.bottom + 8 + ph < innerHeight || r.top < ph + 16;
  pop.style.left = `${left + scrollX}px`;
  pop.style.top = `${(below ? r.bottom + 8 : r.top - ph - 8) + scrollY}px`;
}

function hide(delay = 0) {
  clearTimeout(hideTimer);
  hideTimer = setTimeout(() => {
    pop.hidden = true;
    current?.removeAttribute("aria-expanded");
    current?.removeAttribute("aria-describedby");
    current = null;
  }, delay);
}

const finePointer = matchMedia("(hover: hover) and (pointer: fine)").matches;
for (const term of document.querySelectorAll("a.term")) {
  if (finePointer) {
    term.addEventListener("mouseenter", () => show(term));
    term.addEventListener("mouseleave", () => hide(150));
  }
  term.addEventListener("focus", () => show(term));
  term.addEventListener("blur", () => hide(150));
  term.addEventListener("click", (e) => {
    // A tap or click shows the definition in place; the pop-up's own link goes to the glossary.
    e.preventDefault();
    // focus or hover may have just opened it as part of this same click: keep it open then
    if (current === term && !pop.hidden && performance.now() - shownAt > 400) hide(); else show(term);
  });
}
pop.addEventListener("mouseenter", () => clearTimeout(hideTimer));
pop.addEventListener("mouseleave", () => hide(150));
pop.addEventListener("focusin", () => clearTimeout(hideTimer));
pop.addEventListener("click", (e) => { if (e.target.closest("a")) hide(); });
document.addEventListener("keydown", (e) => { if (e.key === "Escape") hide(); });
document.addEventListener("click", (e) => {
  if (!pop.hidden && !e.target.closest("a.term") && !e.target.closest(".term-pop")) hide();
});
addEventListener("resize", () => { if (current && !pop.hidden) place(current); });

// ------------------------------------------------------------------ 4. side contents: mark the section being read
const tocLinks = [...document.querySelectorAll(".toc a")];
if (tocLinks.length && "IntersectionObserver" in window) {
  const byId = new Map(tocLinks.map((a) => [a.getAttribute("href").slice(1), a]));
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      for (const a of tocLinks) a.removeAttribute("aria-current");
      byId.get(e.target.id)?.setAttribute("aria-current", "true");
    }
  }, { rootMargin: "-15% 0px -75% 0px" });
  for (const id of byId.keys()) {
    const el = document.getElementById(id);
    if (el) io.observe(el);
  }
}
