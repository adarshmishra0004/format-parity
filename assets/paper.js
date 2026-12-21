// The report's own figures that show real study material (no results):
//  - [data-paper="weights"]: Figure 1, one group of 32 real Qwen3.5-4B weights and where each file puts them;
//  - [data-paper="examples"]: real benchmark items with their answer keys, copied by tools/examples.py.
// Both read files cut from the study's frozen inputs. Built with DOM and SVG APIs; text goes in as textContent.
import { loadPatch, levels } from "./weights.js";

const NS = "http://www.w3.org/2000/svg";
const el = (tag, cls, text, parent) => {
  const n = document.createElement(tag);
  if (cls) n.className = cls;
  if (text != null) n.textContent = text;
  parent?.append(n);
  return n;
};
const sv = (tag, attrs, parent) => {
  const n = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
  parent?.append(n);
  return n;
};
const num = (x, d = 5) => `${x < 0 ? "−" : ""}${Math.abs(x).toFixed(d)}`;
const fmt = new Intl.NumberFormat("en");

// ------------------------------------------------------------------ Figure 1: one group of 32 real weights
async function weightsFigure(host) {
  const P = await loadPatch();
  if (!P) { host.textContent = "The weight data could not be loaded."; return; }
  const G = P.N / P.gsz;
  // groups in order of how often the two copies land at least half a step apart (the patch was picked the same way)
  const score = (k) => {
    let s = 0;
    for (let n = k * P.gsz; n < (k + 1) * P.gsz; n++) {
      const step = (Math.abs(P.gs[k]) + Math.abs(P.ms[k])) / 2;
      if (Math.abs(P.g[n] - P.m[n]) >= 0.5 * step) s++;
    }
    return s;
  };
  const order = Array.from({ length: G }, (_, k) => k).sort((a, b) => score(b) - score(a));
  let at = 0, sel = -1;

  host.replaceChildren();
  const W = 720, H = 292, L = 132, R = 704, yG = 62, yO = 150, yM = 238;
  const svg = sv("svg", { viewBox: `0 0 ${W} ${H}`, class: "wfig", role: "img", tabindex: "0" }, host);
  const title = sv("title", {}, svg);
  const lab = (y, text, cls, sub) => {
    sv("text", { x: L - 16, y: y - 3, "text-anchor": "end", class: `wl ${cls}` }, svg).textContent = text;
    sv("text", { x: L - 16, y: y + 12, "text-anchor": "end", class: "ws" }, svg).textContent = sub;
  };
  lab(yG, "GGUF Q4_K_M", "gguf", "its 16 allowed values");
  lab(yO, "Original", "orig", "16-bit, as trained");
  lab(yM, "MLX 4bit-gs32", "mlx", "its 16 allowed values");
  for (const y of [yG, yO, yM]) sv("line", { x1: L, x2: R, y1: y, y2: y, class: "wtrack" }, svg);
  const gLinks = sv("g", { class: "wlinks" }, svg);
  const gTicks = sv("g", {}, svg);
  const gMarks = sv("g", {}, svg);
  const gDots = sv("g", {}, svg);
  const axL = sv("text", { y: yO + 26, "text-anchor": "start", class: "wax" }, svg);
  const axR = sv("text", { y: yO + 26, "text-anchor": "end", class: "wax" }, svg);
  const axZ = sv("g", {}, svg);

  const bar = el("div", "wbar", null, host);
  const read = el("p", "wread", null, bar);
  read.setAttribute("aria-live", "polite");
  const next = el("button", "wnext", "Show another group", bar);
  next.type = "button";

  let X = () => 0, base = 0;
  const draw = () => {
    const k = order[at];
    base = k * P.gsz;
    const lv = levels(P, base);
    const vals = [...lv.gguf, ...lv.mlx];
    for (let n = base; n < base + P.gsz; n++) vals.push(P.o[n]);
    const lo = Math.min(...vals), hi = Math.max(...vals), pad = (hi - lo) * 0.03;
    X = (v) => L + ((v - lo + pad) / (hi - lo + 2 * pad)) * (R - L);
    for (const g of [gLinks, gTicks, gMarks, gDots, axZ]) g.replaceChildren();
    for (const v of lv.gguf) sv("line", { x1: X(v), x2: X(v), y1: yG - 7, y2: yG + 7, class: "wtick gguf" }, gTicks);
    for (const v of lv.mlx) sv("line", { x1: X(v), x2: X(v), y1: yM - 7, y2: yM + 7, class: "wtick mlx" }, gTicks);
    const cg = new Map(), cm = new Map();
    for (let n = base; n < base + P.gsz; n++) {
      const xo = X(P.o[n]), xg = X(P.g[n]), xm = X(P.m[n]);
      sv("line", { x1: xo, y1: yO, x2: xg, y2: yG, class: "wl-g", "data-n": n }, gLinks);
      sv("line", { x1: xo, y1: yO, x2: xm, y2: yM, class: "wl-m", "data-n": n }, gLinks);
      cg.set(P.gc[n], (cg.get(P.gc[n]) || 0) + 1);
      cm.set(P.mc[n], (cm.get(P.mc[n]) || 0) + 1);
    }
    for (const [q, c] of cg) sv("circle", { cx: X(lv.gguf[q]), cy: yG, r: 2.6 + 1.5 * Math.sqrt(c), class: "wland gguf" }, gMarks);
    for (const [q, c] of cm) sv("circle", { cx: X(lv.mlx[q]), cy: yM, r: 2.6 + 1.5 * Math.sqrt(c), class: "wland mlx" }, gMarks);
    for (let n = base; n < base + P.gsz; n++) {
      const d = sv("circle", { cx: X(P.o[n]), cy: yO, r: 4.2, class: "wdot", "data-n": n }, gDots);
      d.addEventListener("pointerenter", () => pick(n));
      d.addEventListener("click", () => pick(n));
    }
    axL.setAttribute("x", L); axL.textContent = num(lo + 0, 4);
    axR.setAttribute("x", R); axR.textContent = num(hi, 4);
    if (lo < 0 && hi > 0) {
      sv("line", { x1: X(0), x2: X(0), y1: yO + 6, y2: yO + 12, class: "wzero" }, axZ);
      sv("text", { x: X(0), y: yO + 26, "text-anchor": "middle", class: "wax" }, axZ).textContent = "0";
    }
    const row = P.meta.row0 + Math.floor(base / P.cols), c0 = P.meta.col0 + (base % P.cols);
    title.textContent = `32 real weights from row ${fmt.format(row)} of layer ${P.meta.layer}, with the 16 values each file allows for them and where each weight lands.`;
    host.dataset.group = `${fmt.format(row)}:${c0}`;
    pick(-1);
  };
  const pick = (n) => {
    sel = n;
    for (const x of svg.querySelectorAll("[data-n]")) x.classList.toggle("on", Number(x.dataset.n) === n);
    svg.classList.toggle("focus", n >= 0);
    const row = P.meta.row0 + Math.floor(base / P.cols), c0 = P.meta.col0 + (base % P.cols);
    if (n < 0) {
      read.textContent = `Qwen3.5-4B, layer ${P.meta.layer}, row ${fmt.format(row)}, columns ${fmt.format(c0)}–${fmt.format(c0 + P.gsz - 1)}. Point at a dot, or use the arrow keys, to follow one weight.`;
      return;
    }
    const w = P.o[n], g = P.g[n], m = P.m[n];
    read.textContent = `Weight ${n - base + 1} of 32: original ${num(w)}; GGUF ${num(g)} (off by ${num(Math.abs(g - w))}); MLX ${num(m)} (off by ${num(Math.abs(m - w))}).`;
  };
  svg.addEventListener("pointerleave", () => pick(-1));
  svg.addEventListener("keydown", (e) => {
    if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
    e.preventDefault();
    const byX = Array.from({ length: P.gsz }, (_, i) => base + i).sort((a, b) => P.o[a] - P.o[b]);
    const i = byX.indexOf(sel);
    pick(byX[Math.max(0, Math.min(byX.length - 1, i < 0 ? 0 : i + (e.key === "ArrowRight" ? 1 : -1)))]);
  });
  next.addEventListener("click", () => { at = (at + 1) % Math.min(order.length, 24); draw(); });
  draw();
}

// ------------------------------------------------------------------ real benchmark items
const quote = (v) => (typeof v === "string" ? `"${v}"` : JSON.stringify(v));
function callText(name, args, multiline = true) {
  const parts = Object.entries(args).map(([k, v]) => `${k}=${quote(v)}`);
  return multiline && parts.length > 1 ? `${name}(\n  ${parts.join(",\n  ")}\n)` : `${name}(${parts.join(", ")})`;
}

// wrap every occurrence of the marked values in <mark>, keeping the rest as text
function marked(text, marks, parent) {
  if (!marks.size) { parent.append(text); return; }
  const keys = [...marks.keys()].sort((a, b) => b.length - a.length).map((k) => k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  const re = new RegExp(`(?<![A-Za-z0-9-])(${keys.join("|")})(?![A-Za-z0-9-])`, "g");
  let last = 0;
  for (const m of text.matchAll(re)) {
    parent.append(text.slice(last, m.index));
    const k = marks.get(m[0]);
    const mk = el("mark", k.cls, m[0], parent);
    mk.title = k.title;
    last = m.index + m[0].length;
  }
  parent.append(text.slice(last));
}

function turn(m, marks, parent) {
  const role = m.role === "assistant" ? "Agent" : m.role === "tool" ? "Tool" : m.role === "system" ? "System" : "User";
  const row = el("div", `tx-row ${m.role}`, null, parent);
  el("span", "tx-who", role, row);
  const body = el("div", "tx-say", null, row);
  if (m.tool_calls?.length) {
    for (const c of m.tool_calls) {
      let args = {};
      try { args = JSON.parse(c.function.arguments); } catch { /* keep {} */ }
      marked(callText(c.function.name, args, false), marks, el("code", "tx-call", null, body));
    }
  } else if (m.role === "tool") {
    marked(m.content, marks, el("code", "tx-res", null, body));
  } else {
    marked(m.content || "", marks, body);
  }
}

// which values of a StateCarry item are right, overwritten, look-alikes or another record's
function scMarks(ex) {
  const exp = ex.expected.arguments;
  const marks = new Map();
  const add = (v, cls, title) => { const k = String(v); if (!marks.has(k)) marks.set(k, { cls, title }); };
  for (const v of Object.values(exp)) add(v, "hit", "the value the final call needs");
  for (const [field, h] of Object.entries(ex.history)) for (const v of h.superseded) add(v, "old", `an earlier value of this ${field.replace("_", " ")}, since overwritten`);
  for (const vs of Object.values(ex.distractors || {})) for (const v of vs) add(v, "near", "a look-alike: one or two characters away from the right value");
  for (const [field, h] of Object.entries(ex.history)) for (const v of h.other_record) add(v, "other", `the ${field.replace("_", " ")} of a different ${ex.scenario}`);
  return marks;
}

// each argument's history: earlier values (overwritten) → the current one, and look-alikes seen in the chat
function trailList(ex, parent) {
  const dl = el("dl", "trail", null, parent);
  for (const [field, v] of Object.entries(ex.expected.arguments)) {
    const h = ex.history[field] || { superseded: [] };
    el("dt", "", field, dl);
    const dd = el("dd", "", null, dl);
    const chain = [...h.superseded.filter((x) => String(x) !== String(v)), v];
    chain.forEach((x, i) => {
      if (i) dd.append(" → ");
      el("mark", i === chain.length - 1 ? "hit" : "old", String(x), dd);
    });
    if (chain.length === 1) dd.append(" (never changed)");
    const look = [...new Set((ex.distractors || {})[field] || [])];
    if (look.length) {
      const p = el("span", "trail-near", " Look-alikes elsewhere in the chat: ", dd);
      look.forEach((x, i) => { if (i) p.append(", "); el("mark", "near", String(x), p); });
    }
  }
  return dl;
}

function stateCarry(ex, host) {
  const exp = ex.expected.arguments;
  const marks = scMarks(ex);

  const sec = el("section", "ex-item", null, host);
  sec.id = "ex-statecarry";
  const head = el("header", "ex-head", null, sec);
  el("span", "ex-tag", "(a) StateCarry", head);
  el("h4", "", "Keep one record straight through a long conversation", head);
  el("p", "ex-src", `Item ${ex.id}: level ${ex.level} (the hardest the study uses), ${ex.bucket} length bucket, ${fmt.format(ex.prompt_tokens)} tokens of conversation. The agent writes only the last reply: one tool call.`, head);

  const body = el("div", "ex-body", null, sec);
  const left = el("div", "ex-main", null, body);
  const legend = el("p", "tx-legend", null, left);
  for (const [cls, t] of [["hit", "the value the call needs"], ["old", "overwritten"], ["near", "look-alike"], ["other", "another record’s value"]]) {
    const s = el("span", null, null, legend); el("mark", cls, "", s); s.append(` ${t}`);
  }
  const tx = el("div", "tx", null, left);
  // the short view: every turn about the target record or holding a look-alike, the rest folded
  const msgs = ex.messages;
  const target = ex.target.toLowerCase();
  const near = [...marks].filter(([, v]) => v.cls === "near").map(([k]) => k);
  const keep = new Set([0, msgs.length - 1]);
  for (let i = 0; i < msgs.length; i++) {
    const m = msgs[i];
    if (m.role !== "user") continue;
    let j = i + 1;
    while (j < msgs.length && msgs[j].role !== "user") j++;
    const chunk = msgs.slice(i, j).map((x) => (x.content || "") + JSON.stringify(x.tool_calls || "")).join(" ");
    if (chunk.toLowerCase().includes(target) || near.some((v) => chunk.includes(v))) for (let k = i; k < j; k++) keep.add(k);
  }
  const render = (all) => {
    tx.replaceChildren();
    let hidden = 0;
    const fold = () => {
      if (!hidden) return;
      el("div", "tx-fold", `${hidden} more ${hidden === 1 ? "message" : "messages"} about other ${ex.scenario}s and unrelated look-ups`, tx);
      hidden = 0;
    };
    msgs.forEach((m, i) => {
      if (all || keep.has(i)) { fold(); turn(m, marks, tx); } else hidden++;
    });
    fold();
    const final = el("div", "tx-row assistant expect", null, tx);
    el("span", "tx-who", "Agent", final);
    const say = el("div", "tx-say", null, final);
    el("span", "tx-q", "The reply being scored: ", say);
    el("code", "tx-call", "escalate_ticket(…)?", say);
  };
  let all = false;
  render(all);
  const more = el("button", "tx-more", `Show all ${msgs.length} messages`, left);
  more.type = "button";
  more.addEventListener("click", () => { all = !all; render(all); more.textContent = all ? "Show the short version" : `Show all ${msgs.length} messages`; });

  const key = el("aside", "ex-key", null, body);
  el("h5", "", "The checker expects exactly this call", key);
  marked(callText(ex.expected.name, exp), new Map(Object.values(exp).map((v) => [String(v), { cls: "hit", title: "" }])), el("pre", "call", null, key));
  el("h5", "", "Where each value comes from", key);
  trailList(ex, key);
  el("p", "ex-note", "Scored by exact match: one wrong character in any of the three values fails the item.", key);
  return sec;
}

function bfcl(call, none, host) {
  const sec = el("section", "ex-item", null, host);
  sec.id = "ex-bfcl";
  const head = el("header", "ex-head", null, sec);
  el("span", "ex-tag", "(b) BFCL", head);
  el("h4", "", "Call the right function with the right values, or none at all", head);
  el("p", "ex-src", `Items ${call.id} and ${none.id} of the study’s BFCL subset, scored by BFCL’s own checker.`, head);
  const body = el("div", "ex-body two", null, sec);

  const card = (ex, heading) => {
    const c = el("div", "ex-card", null, body);
    el("h5", "", heading, c);
    const tx = el("div", "tx", null, c);
    for (const m of ex.question[0]) if (m.role === "user") turn(m, new Map(), tx);
    el("p", "ex-lbl", `Tools offered (${ex.tools.length})`, c);
    const ul = el("ul", "tools", null, c);
    const right = new Set(ex.ground_truth.flatMap((g) => Object.keys(g)));
    for (const t of ex.tools) {
      const li = el("li", right.has(t.name) ? "right" : "", null, ul);
      el("code", "", t.name, li);
      el("span", "", ` ${t.description}`, li);
    }
    el("p", "ex-lbl", "The checker expects", c);
    if (ex.ground_truth.length) {
      for (const g of ex.ground_truth) {
        const [name, params] = Object.entries(g)[0];
        const args = {};
        for (const [k, allowed] of Object.entries(params)) {
          const v = allowed.find((a) => a !== "");
          if (v !== undefined) args[k] = v;
        }
        el("pre", "call", callText(name, args), c);
      }
      el("p", "ex-note", "Each value must match one the checker accepts; optional values may be left out.", c);
    } else {
      el("pre", "call none", "no tool call", c);
      el("p", "ex-note", "None of the offered tools answers the question, so the right move is to call nothing. Any call fails the item.", c);
    }
    return c;
  };
  return [card(call, "Pick the right tool among look-alikes"), card(none, "Know when not to call")];
}

function tau2(ex, host) {
  const sec = el("section", "ex-item", null, host);
  sec.id = "ex-tau2";
  const head = el("header", "ex-head", null, sec);
  el("span", "ex-tag", "(c) τ²-bench", head);
  el("h4", "", "Serve a simulated customer under the shop’s rules", head);
  el("p", "ex-src", `Task ${ex.id} of the study’s τ²-bench subset. The customer is played by a pinned Gemini model at temperature 0.`, head);
  const body = el("div", "ex-body two", null, sec);
  const a = el("div", "ex-card", null, body);
  el("h5", "", "The customer’s brief (the agent never sees it)", a);
  const dl = el("dl", "brief", null, a);
  for (const [k, label] of [["reason_for_call", "Wants"], ["known_info", "Knows"], ["unknown_info", "Does not know"], ["task_instructions", "Manner"]]) {
    if (!ex.user[k]) continue;
    el("dt", "", label, dl);
    el("dd", "", ex.user[k], dl);
  }
  const b = el("div", "ex-card", null, body);
  el("h5", "", "What the checker looks for at the end", b);
  for (const act of ex.actions) el("pre", "call", callText(act.name, act.arguments), b);
  el("p", "ex-note", "The checker applies these actions to a fresh copy of the shop’s database and compares it with the one the agent left behind. To get there the agent must find the customer by name and zip code, find the right order and item, pick the exact replacement among the laptop’s variants, and get an explicit yes before changing anything, as the shop’s policy requires.", b);
  return sec;
}

// ------------------------------------------------------------------ what each file answered (data/answers.json)
// Records copied from the scored runs by tools/answers.py: pass or fail, and the model's own calls. No statistic.
const COLS = [["gguf", "original"], ["mlx", "original"], ["gguf", "Q4_K_M"], ["mlx", "4bit-gs32"], ["mlx", "4bit-gs64"]];
const fileName = (cfg) => {
  const [model, rt, q] = cfg.split("/");
  const size = model.replace("qwen35-", "").toUpperCase();
  const orig = ["BF16", "bf16", "Q8_0", "8bit"].includes(q);
  return `${size} ${rt === "gguf" ? "GGUF" : "MLX"} ${orig ? `original (${q})` : q}`;
};
const FAIL_WORDS = { superseded: "an overwritten value", other_record: "another record’s value", near_miss: "a look-alike",
  looked_up_again: "looked the record up again instead", other: "a value from nowhere in the chat" };
const quoteTxt = (t) => `“${t}”`;

function answerDetail(entry, cfg, a, box) {
  box.replaceChildren();
  const head = el("p", "ans-who", null, box);
  el("strong", "", fileName(cfg), head);
  el("span", `ans-res ${a.success ? "ok" : "bad"}`, a.success ? " passed" : " failed", head);
  if (entry.bench === "statecarry") {
    const marks = scMarks(entry);
    for (const c of a.calls) marked(callText(c.name, c.arguments), marks, el("pre", "call", null, box));
    if (!a.calls.length) el("pre", "call none", "no tool call", box);
    const f = Object.entries(a.arg_failures || {});
    if (f.length) el("p", "ex-note", `Wrong: ${f.map(([k, v]) => `${k} is ${FAIL_WORDS[v] ?? v}`).join("; ")}.`, box);
  } else if (entry.bench === "bfcl") {
    for (const c of a.calls) el("pre", "call", callText(c.name, c.arguments || {}), box);
    if (!a.calls.length) el("pre", "call none", "no tool call", box);
    if (a.content) el("p", "ans-reply", `${a.calls.length ? "It also wrote: " : "It replied: "}${quoteTxt(a.content)}`, box);
  } else {
    const ol = el("ol", "ans-steps", null, box);
    for (const c of a.calls) {
      const args = Object.entries(c.arguments || {}).map(([k, v]) => `${k}=${quote(v)}`).join(", ");
      el("code", "", `${c.name}(${args.length > 70 ? `${args.slice(0, 69)}…` : args})`, el("li", "", null, ol));
    }
    if (!a.calls.length) el("li", "", "no tool calls", ol);
    for (const k of a.checks || []) el("p", "ex-note", `The checker’s ${k.name}: ${k.match ? "found in the final database" : "not found in the final database"}.`, box);
  }
}

function answersPanel(entry, parent) {
  const wrap = el("div", "ans", null, parent);
  el("h5", "", "What each file answered", wrap);
  const tbl = el("table", "ans-grid", null, wrap);
  const hr = el("tr", "", null, el("thead", "", null, tbl));
  el("th", "", "", hr);
  for (const [rt, q] of COLS) {
    const th = el("th", "", null, hr);
    el("span", `chip ${rt}`, rt === "gguf" ? "GGUF" : "MLX", th);
    el("small", "", q, th);
  }
  const tb = el("tbody", "", null, tbl);
  const cells = [];
  for (const size of entry.sizes) {
    const tr = el("tr", "", null, tb);
    el("th", "", size, tr);
    const cfgs = Object.keys(entry.answers).filter((c) => c.startsWith(`qwen35-${size.toLowerCase()}/`));
    for (const cfg of cfgs) {
      const a = entry.answers[cfg];
      const td = el("td", "", null, tr);
      if (!a) { td.textContent = "—"; continue; }
      const b = el("button", `ans-cell ${a.success ? "ok" : "bad"}`, a.success ? "✓" : "✕", td);
      b.type = "button";
      b.setAttribute("aria-label", `${fileName(cfg)}: ${a.success ? "passed" : "failed"}. Show its answer.`);
      b.setAttribute("aria-pressed", "false");
      cells.push({ b, cfg, a, size });
    }
  }
  el("p", "ans-hint", "✓ passed, ✕ failed. Click a mark to see that file’s own answer.", wrap);
  const box = el("div", "ans-pick", null, wrap);
  box.setAttribute("aria-live", "polite");
  const pick = (cell) => {
    for (const c of cells) c.b.setAttribute("aria-pressed", String(c === cell));
    answerDetail(entry, cell.cfg, cell.a, box);
  };
  wrap.addEventListener("click", (e) => {
    const b = e.target.closest(".ans-cell");
    const cell = b && cells.find((c) => c.b === b);
    if (cell) pick(cell);
  });
  // open on the odd one out: the rarer outcome, from the 4B row first
  const ok = cells.filter((c) => c.a.success).length;
  const want = ok * 2 < cells.length;
  const first = [...cells.filter((c) => c.size === "4B"), ...cells].find((c) => c.a.success === want)
    ?? cells.find((c) => c.size === "4B") ?? cells[0];
  if (first) pick(first);
  return wrap;
}

// Two real slips at 4B, one each way, picked after the analysis to show what a failure looks like
function slipsFigure(host, ans) {
  host.replaceChildren();
  const wrap = el("div", "ex slips", null, host);
  const body = el("div", "ex-body two", null, wrap);
  const cards = [["slip_mlx", "(a) The MLX files slipped"], ["slip_gguf", "(b) The GGUF file slipped"]];
  for (const [key, tag] of cards) {
    const e = ans.items[key];
    if (!e) continue;
    const c = el("div", "ex-card", null, body);
    el("span", "ex-tag", tag, c);
    el("p", "ex-src", `StateCarry item ${e.item}, Qwen3.5-4B: ${fmt.format(e.prompt_tokens)} tokens of conversation about ${e.records.length} ${e.scenario} records.`, c);
    el("p", "ans-ask", quoteTxt(e.ask), c);
    el("h5", "", "The record’s history in the chat", c);
    trailList(e, c);
    el("h5", "", "The call each file wrote", c);
    const marks = scMarks(e);
    const tbl = el("table", "slip-tbl", null, c);
    const tb = el("tbody", "", null, tbl);
    for (const [cfg, a] of Object.entries(e.answers)) {
      if (!a) continue;
      const tr = el("tr", a.success ? "ok" : "bad", null, tb);
      const th = el("th", "", null, tr);
      el("span", `chip ${cfg.includes("/gguf/") ? "gguf" : "mlx"}`, cfg.includes("/gguf/") ? "GGUF" : "MLX", th);
      el("span", "", ` ${cfg.split("/")[2]}`, th);
      const td = el("td", "", null, tr);
      for (const call of a.calls) marked(callText(call.name, call.arguments, false), marks, el("code", "", null, td));
      el("td", `res ${a.success ? "ok" : "bad"}`, a.success ? "✓" : "✕", tr).setAttribute("aria-label", a.success ? "passed" : "failed");
    }
  }
}

let answersP = null;
const loadAnswers = () => (answersP ??= fetch("data/answers.json").then((r) => (r.ok ? r.json() : null)).catch(() => null));

async function examplesFigure(host) {
  let ex;
  try {
    const r = await fetch("data/examples.json");
    if (!r.ok) throw new Error(r.status);
    ex = await r.json();
  } catch { host.textContent = "The examples could not be loaded."; return; }
  const ans = await loadAnswers();
  host.replaceChildren();
  const wrap = el("div", "ex", null, host);
  const sc = stateCarry(ex.statecarry, wrap);
  const [b1, b2] = bfcl(ex.bfcl_call, ex.bfcl_none, wrap);
  const t2 = tau2(ex.tau2, wrap);
  if (!ans) return;
  const add = (key, parent) => { if (ans.items[key]) answersPanel(ans.items[key], parent); };
  add("statecarry", sc);
  add("bfcl_call", b1);
  add("bfcl_none", b2);
  add("tau2", t2);
}

for (const host of document.querySelectorAll("[data-paper]")) {
  if (host.dataset.paper === "weights") weightsFigure(host);
  if (host.dataset.paper === "examples") examplesFigure(host);
  if (host.dataset.paper === "slips") loadAnswers().then((a) => (a ? slipsFigure(host, a) : (host.textContent = "The records could not be loaded.")));
}
