// The front page's findings: verdict badges on the six questions, the reader's bet against the answer, and one real
// slip from the scored runs. Every verdict is read from claims.json and every answer from data/answers.json
// (tools/answers.py); nothing here is typed by hand.
import { loadClaims, esc } from "./claims.js";
import { h1Answer } from "./scenes.js";

const SHORT = {
  supported: ["yes", "Yes"],
  holds: ["yes", "Yes"],
  "not supported": ["no", "No"],
  "does not hold": ["no", "No"],
  "not applicable": ["open", "Not applicable"],
  "not run": ["open", "Not run yet"],
};

function badgeFor(claims, ids) {
  const verdicts = ids.map((id) => claims.get(id)?.verdict).filter(Boolean);
  if (!verdicts.length || verdicts.length < ids.length) return null;
  if (claims.placeholder) return ["open", "Placeholder"];
  const same = verdicts.every((v) => v === verdicts[0]);
  return same ? (SHORT[verdicts[0]] ?? ["open", verdicts[0]]) : ["open", "Mixed"];
}

function badges(claims) {
  for (const el of document.querySelectorAll("[data-verdict]")) {
    const got = badgeFor(claims, el.dataset.verdict.split(/\s+/));
    if (!got) { el.hidden = true; continue; }
    el.className = `${el.className.replace(/\b(yes|no|open)\b/g, "").trim()} ${got[0]}`;
    el.textContent = got[1];
  }
}

const BET = { mlx: "the MLX file slips more", same: "no real difference", gguf: "the GGUF file slips more" };
async function betResult() {
  const el = document.querySelector("[data-bet-result]");
  if (!el) return;
  const answer = await h1Answer().catch(() => null);
  const show = (mine) => {
    if (!answer || !mine || !BET[mine]) { el.hidden = true; return; }
    el.hidden = false;
    el.textContent = mine === answer
      ? `You bet “${BET[mine]}”. You called it.`
      : `You bet “${BET[mine]}”. The registered test says: ${BET[answer]}.`;
  };
  let mine = null;
  try { mine = localStorage.getItem("format-parity-guess-h1"); } catch { /* storage blocked */ }
  show(mine);
  document.addEventListener("format-parity:guess", (e) => show(e.detail));
}

// One real slip, compact: the request, how the value changed in the chat, and what each 4B file sent.
const FILE = (cfg) => {
  const [, rt, q] = cfg.split("/");
  const orig = q === "BF16" || q === "bf16" || q === "Q8_0" || q === "8bit";
  return { rt, label: orig ? "original" : q };
};
async function slipMini() {
  const host = document.querySelector("[data-slip]");
  if (!host) return;
  const res = await fetch("data/answers.json", { cache: "no-store" });
  if (!res.ok) { host.remove(); return; }
  const ex = (await res.json()).items?.[host.dataset.slip];
  if (!ex) { host.remove(); return; }
  const want = ex.expected.arguments;
  const runs = Object.entries(ex.answers);
  const field = Object.keys(want).find((k) => runs.some(([, a]) => a.calls?.[0]?.arguments?.[k] !== want[k]));
  if (!field) { host.remove(); return; }
  const trail = [...(ex.history?.[field]?.superseded ?? []).filter((v, i, all) => all.indexOf(v) === i), want[field]];
  const rows = runs.map(([cfg, a]) => {
    const f = FILE(cfg);
    const got = a.calls?.[0]?.arguments?.[field] ?? "—";
    const ok = got === want[field];
    return `<li class="${ok ? "ok" : "bad"}"><span class="fmt-tag ${f.rt}">${f.rt === "gguf" ? "GGUF" : "MLX"}</span>
      <span class="f">${esc(f.label)}</span><code>${esc(got)}</code><span class="r" aria-label="${ok ? "right" : "wrong"}">${ok ? "✓" : "✕"}</span></li>`;
  }).join("");
  host.innerHTML = `
    <p class="sm-ask">“${esc(ex.ask)}”</p>
    <p class="sm-trail"><span>${esc(field.replace(/_/g, " "))} during the chat</span>${trail.map((v, i) =>
      `<code class="${i === trail.length - 1 ? "now" : "old"}">${esc(v)}</code>`).join('<span class="arr" aria-hidden="true">→</span>')}</p>
    <ul class="sm-rows" aria-label="What each ${esc(ex.sizes?.[0] ?? "")} file sent">${rows}</ul>
    <p class="sm-note">Qwen3.5-${esc(ex.sizes?.[0] ?? "")}, StateCarry item ${esc(ex.item)}, word for word from the runs.
      <a href="report.html#fig15">Both cases in the report</a></p>`;
}

try {
  const claims = await loadClaims();
  badges(claims);
} catch { /* main.js shows the error banner */ }
betResult();
slipMini().catch(() => document.querySelector("[data-slip]")?.remove());
