// The site menu for small screens. It is built from the links already in the page's bar, so there is one list to
// keep. style.css and home.css hide the bar's own links only once this has run (html.has-menu).
const bar = document.querySelector(".pill-nav, .topbar-inner");
const strip = bar?.querySelector(".nav-links, .nav");

if (bar && strip) {
  const home = bar.matches(".pill-nav");
  const holder = home ? bar.closest(".dock-nav") : bar;
  const theme = document.getElementById("theme-toggle");
  const share = bar.querySelector("[data-share-open]");

  const button = Object.assign(document.createElement("button"), { type: "button", className: "menu-btn" });
  button.setAttribute("aria-expanded", "false");
  button.setAttribute("aria-controls", "site-menu");
  button.innerHTML = `<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 4.5h12M2 8h12M2 11.5h12"/></svg><span>Menu</span>`;

  const menu = Object.assign(document.createElement("nav"), { id: "site-menu", className: "site-menu", hidden: true });
  menu.setAttribute("aria-label", "Site menu");

  const pairs = [];   // [the bar's link, its copy], to keep "you are here" in step
  const add = (a) => {
    const copy = Object.assign(document.createElement("a"), { textContent: a.textContent.trim() });
    copy.setAttribute("href", a.getAttribute("href"));
    menu.append(copy);
    pairs.push([a, copy]);
  };
  const label = (text) => menu.append(Object.assign(document.createElement("p"), { textContent: text }));
  const links = [...strip.querySelectorAll("a")];
  const here = links.filter((a) => a.getAttribute("href").startsWith("#"));
  if (here.length) { label("On this page"); here.forEach(add); label("More"); }
  links.filter((a) => !here.includes(a)).forEach(add);
  // the front page's bar leaves these two to its footer
  if (home) for (const [href, text] of [["preregistration.html", "Pre-registration"], ["https://github.com/adarshmishra0004/format-parity", "Code"]]) {
    menu.append(Object.assign(document.createElement("a"), { href, textContent: text }));
  }

  if (theme) {
    const row = Object.assign(document.createElement("button"), { type: "button", className: "menu-theme" });
    const now = document.createElement("b");
    row.append("Colour theme", now);
    const say = () => { now.textContent = theme.textContent; };
    say();
    new MutationObserver(say).observe(theme, { childList: true });
    row.addEventListener("click", () => theme.click());
    menu.append(row);
  }

  const isOpen = () => !menu.hidden;
  const set = (open) => {
    menu.hidden = !open;
    button.setAttribute("aria-expanded", String(open));
    holder.classList.toggle("menu-open", open);
    if (open) for (const [a, copy] of pairs) {
      const at = a.getAttribute("aria-current");
      if (at) copy.setAttribute("aria-current", at); else copy.removeAttribute("aria-current");
    }
  };
  button.addEventListener("click", () => set(!isOpen()));
  menu.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
  document.addEventListener("click", (e) => { if (isOpen() && !menu.contains(e.target) && !button.contains(e.target)) set(false); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && isOpen()) { set(false); button.focus(); } });
  // tabbing past the last item closes it
  menu.addEventListener("focusout", (e) => { if (e.relatedTarget && !menu.contains(e.relatedTarget) && e.relatedTarget !== button) set(false); });

  if (share) share.before(button); else bar.append(button);
  button.after(menu);
  if (home) holder.append(menu);   // the glass pill clips its own box
  document.documentElement.classList.add("has-menu");
}
