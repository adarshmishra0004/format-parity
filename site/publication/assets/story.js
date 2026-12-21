// The tour page's small helpers: the reading-progress bar, the current move in the top bar, and a tick on
// "Bet" once the reader has placed one.
const bar = document.querySelector(".progress");
if (bar) {
  let queued = false;
  const update = () => {
    queued = false;
    const max = document.documentElement.scrollHeight - innerHeight;
    bar.style.width = `${max > 0 ? Math.min(100, (100 * scrollY) / max) : 0}%`;
  };
  addEventListener("scroll", () => { if (!queued) { queued = true; requestAnimationFrame(update); } }, { passive: true });
  update();
}

const links = [...document.querySelectorAll(".moves-nav a[href^='#']")];
if (links.length && "IntersectionObserver" in window) {
  const byId = new Map(links.map((a) => [a.getAttribute("href").slice(1), a]));
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      for (const a of links) a.removeAttribute("aria-current");
      byId.get(e.target.id)?.setAttribute("aria-current", "true");
    }
  }, { rootMargin: "-20% 0px -70% 0px" });
  for (const id of byId.keys()) { const el = document.getElementById(id); if (el) io.observe(el); }
}

const betMove = document.querySelector('.moves a[href="#bet"]')?.parentElement;
const tick = () => {
  let placed = false;
  try { placed = Boolean(localStorage.getItem("format-parity-guess-h1")); } catch { /* storage blocked */ }
  betMove?.classList.toggle("done", placed);
};
document.addEventListener("format-parity:guess", tick);
tick();
