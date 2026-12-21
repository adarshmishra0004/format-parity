import { applyWhen, fillInline, loadClaims } from "./claims.js";
import { fillDerived } from "./derived.js";
import { renderAll } from "./figures.js";
import { fillReplay } from "./replay.js";

const root = document.documentElement;

function banner(html, cls) {
  const el = document.getElementById("data-banner");
  if (!el) return;
  el.innerHTML = html;
  el.className = `data-banner ${cls}`;
  el.hidden = false;
}

try {
  const claims = await loadClaims();
  root.dataset.source = claims.placeholder ? "placeholder" : "real";
  if (claims.placeholder) {
    document.title = `[PLACEHOLDER] ${document.title}`;
    banner(`<strong>Placeholder data.</strong> Every number and verdict on this page is synthetic, generated only to
      build and test the page. The study is still collecting data; real results appear only after the
      pre-registered analysis.`, "placeholder");
  }
  applyWhen(document, claims);
  fillDerived(document, claims);
  fillInline(document, claims);
  renderAll(document, claims);
  fillReplay(document);
  if (claims.missing.size) console.warn(`claims.json lacks ${claims.missing.size} ids:`, [...claims.missing]);
} catch (err) {
  root.dataset.source = "error";
  banner(`<strong>No results loaded.</strong> ${String(err.message).replace(/[&<>]/g, "")}`, "error");
  console.error(err);
}
