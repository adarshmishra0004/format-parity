// The theme toggle: light, dark, or follow the system. Remembered per browser where storage works.
const root = document.documentElement;
const KEY = "format-parity-theme";
const button = document.getElementById("theme-toggle");
const apply = (theme) => {
  if (theme === "light" || theme === "dark") root.dataset.theme = theme;
  else delete root.dataset.theme;
  if (button) button.textContent = theme === "dark" ? "Dark" : theme === "light" ? "Light" : "Auto";
};
let theme = null;
try { theme = localStorage.getItem(KEY); } catch { /* storage blocked: follow the system */ }
apply(theme);
button?.addEventListener("click", () => {
  theme = theme === null ? "light" : theme === "light" ? "dark" : null;
  apply(theme);
  try { theme ? localStorage.setItem(KEY, theme) : localStorage.removeItem(KEY); } catch { /* ignore */ }
});

// On a phone the site links scroll sideways: start with this page's own link in view.
const here = document.querySelector(".topbar .nav a[aria-current]");
const nav = here?.parentElement;
if (nav && nav.scrollWidth > nav.clientWidth) {
  nav.scrollLeft += here.getBoundingClientRect().left - nav.getBoundingClientRect().left - (nav.clientWidth - here.offsetWidth) / 2;
}
// Fade whichever edge has links hidden past it, so a cut-off word never sits flush against the logo.
const strip = document.querySelector(".topbar .nav");
if (strip) {
  const edges = () => {
    strip.classList.toggle("scrolled", strip.scrollLeft > 2);
    strip.classList.toggle("at-end", strip.scrollLeft + strip.clientWidth >= strip.scrollWidth - 2);
  };
  strip.addEventListener("scroll", edges, { passive: true });
  addEventListener("resize", edges);
  edges();
}
