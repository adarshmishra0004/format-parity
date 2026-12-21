// Interactive teaching scenes, shared by the visual story (index.html) and the full report (report.html).
// Each <div data-scene="name"> gets one scene. They are illustrations: every number they show is either made up
// (and the page says so) or follows from a definition (2^bits values; the bits per weight of a storage recipe).
// None is a study result, so none comes from claims.json; the study's own numbers are drawn by figures.js.
// All markup is built from the constants in this file only; no outside text reaches innerHTML.

function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Redraw at the element's real width (so text and marks keep their size on a phone). Returns a "redraw now".
function atWidth(el, draw) {
  let last = -1;
  const run = (force = false) => {
    const w = Math.round(el.clientWidth);
    if (w && (force || Math.abs(w - last) > 4)) { last = w; draw(w); }
  };
  new ResizeObserver(() => run()).observe(el);
  run();
  return () => run(true);
}

const seg = (label, name, options, current, fmt = String) => `
  <span class="ctl"><span class="ctl-l" id="l-${name}-${uid}">${label}</span>
    <span class="seg" role="group" aria-labelledby="l-${name}-${uid}">${options.map((o) =>
      `<button type="button" data-${name}="${o}" aria-pressed="${o === current}">${fmt(o)}</button>`).join("")}</span></span>`;
const tog = (name, label, on) => `<button type="button" class="tog" data-toggle="${name}" aria-pressed="${on}">${label}</button>`;
const press = (el, attr, value) => {
  for (const b of el.querySelectorAll(`[data-${attr}]`)) b.setAttribute("aria-pressed", String(b.dataset[attr] === String(value)));
};
let uid = 0;

// ------------------------------------------------------------------ 1. a model is a grid of numbers; fewer bits, fewer shades
function grid(el) {
  uid++;
  const R = rng(11), ROWS = 10, MAXC = 40;
  const field = Array.from({ length: ROWS }, (_, y) => Array.from({ length: MAXC }, (_, x) =>
    Math.min(1, Math.max(0, 0.5 + 0.27 * Math.sin(x / 4.1 + y / 3.3) + 0.15 * Math.cos(x / 1.7 - y / 2.2) + 0.14 * (R() - 0.5)))));
  const BITS = [16, 8, 4, 3, 2, 1];
  const SIZE = { 16: "full size", 8: "½ the size", 4: "¼ the size", 3: "3⁄16 of the size", 2: "⅛ of the size", 1: "1⁄16 of the size" };
  const state = { bits: 16 };
  el.innerHTML = `
    <div class="sc-controls">${seg("Bits per number", "bits", BITS, state.bits)}</div>
    <div class="sc-canvas"></div>
    <dl class="sc-read">
      <div><dt>Different values each number can take</dt><dd data-o="levels"></dd></div>
      <div><dt>File size, before bookkeeping</dt><dd data-o="size"></dd><div class="meter"><i data-o="bar"></i></div></div>
    </dl>`;
  const canvas = el.querySelector(".sc-canvas");
  const redraw = atWidth(canvas, (W) => {
    const cols = W < 420 ? 20 : W < 700 ? 30 : 40;
    const cell = W / cols, gap = cell > 12 ? 2 : 1;
    const levels = 2 ** state.bits;
    let s = "";
    for (let y = 0; y < ROWS; y++) for (let x = 0; x < cols; x++) {
      const v = field[y][x], q = state.bits >= 16 ? v : Math.round(v * (levels - 1)) / (levels - 1);
      s += `<rect x="${(x * cell).toFixed(1)}" y="${(y * cell).toFixed(1)}" width="${(cell - gap).toFixed(1)}" height="${(cell - gap).toFixed(1)}" rx="2" fill-opacity="${(0.07 + 0.93 * q).toFixed(3)}"><title>stored as ${q.toFixed(4)} (was ${v.toFixed(4)})</title></rect>`;
    }
    canvas.innerHTML = `<svg class="sc-grid" viewBox="0 0 ${W} ${(ROWS * cell).toFixed(0)}" role="img"
      aria-label="${cols * ROWS} made-up numbers drawn as shades. With ${state.bits} bits each can take ${levels.toLocaleString("en-US")} values.">${s}</svg>`;
  });
  const update = () => {
    el.querySelector('[data-o="levels"]').textContent = (2 ** state.bits).toLocaleString("en-US");
    el.querySelector('[data-o="size"]').textContent = SIZE[state.bits];
    el.querySelector('[data-o="bar"]').style.width = `${(100 * state.bits) / 16}%`;
    press(el, "bits", state.bits);
    redraw();
  };
  el.addEventListener("click", (e) => {
    const b = e.target.closest("[data-bits]");
    if (b) { state.bits = +b.dataset.bits; update(); }
  });
  update();
}

// ------------------------------------------------------------------ 2. rounding on a ruler; one big number; groups
function ruler(el) {
  uid++;
  const A = [-0.42, -0.18, 0.05, 0.21, 0.33, -0.07], B = [0.12, -0.29, 0.38, -0.12, 0.26, 0.02], BIG = 1.55;
  const typical = [...A, ...B].reduce((s, v) => s + Math.abs(v), 0) / (A.length + B.length);
  const state = { bits: 3, big: false, split: false };
  el.innerHTML = `
    <div class="sc-controls">${seg("Bits per number", "bits", [2, 3, 4, 6], state.bits)}
      <span class="ctl">${tog("big", "Add one large number", false)} ${tog("split", "Split into 2 groups", false)}</span></div>
    <div class="sc-canvas"></div>
    <dl class="sc-read">
      <div><dt>Ticks on each ruler</dt><dd data-o="levels"></dd></div>
      <div><dt>Average rounding error on the ordinary numbers</dt><dd data-o="err"></dd><div class="meter"><i data-o="bar"></i></div></div>
    </dl>
    <p class="sr-only" aria-live="polite" data-o="live"></p>`;
  const canvas = el.querySelector(".sc-canvas");
  const redraw = atWidth(canvas, (W) => {
    const groups = state.split ? [[...A, ...(state.big ? [BIG] : [])], B] : [[...A, ...B, ...(state.big ? [BIG] : [])]];
    const all = groups.flat(), lo = Math.min(...all), hi = Math.max(...all), pad = 0.06 * (hi - lo);
    const m = 14, X = (v) => m + ((v - (lo - pad)) / (hi - lo + 2 * pad)) * (W - 2 * m);
    const levels = 2 ** state.bits, rowH = 104;
    let s = "", errSum = 0, n = 0;
    groups.forEach((g, i) => {
      const y0 = i * rowH, gl = Math.min(...g), gh = Math.max(...g), step = (gh - gl) / (levels - 1), base = y0 + 66;
      s += `<line class="r-line" x1="${X(gl)}" x2="${X(gh)}" y1="${base}" y2="${base}"/>`;
      if (levels <= 64) for (let k = 0; k < levels; k++) {
        const x = X(gl + k * step);
        s += `<line class="r-tick" x1="${x}" x2="${x}" y1="${base - 7}" y2="${base + 7}"/>`;
      }
      g.forEach((v, j) => {
        const q = gl + Math.round((v - gl) / step) * step, y = y0 + 16 + (j % 3) * 13;
        if (v !== BIG) { errSum += Math.abs(v - q); n++; }
        s += `<line class="r-drop" x1="${X(v)}" x2="${X(q)}" y1="${y}" y2="${base}"/>
          <circle class="r-q" cx="${X(q)}" cy="${base}" r="3.6"/>
          <circle class="r-v${v === BIG ? " big" : ""}" cx="${X(v)}" cy="${y}" r="${v === BIG ? 6 : 4.5}"><title>${v.toFixed(2)} is stored as ${q.toFixed(3)}</title></circle>`;
      });
      const label = state.split ? `Group ${i + 1}: its own ruler` : `One ruler shared by all ${g.length} numbers`;
      s += `<text class="r-label" x="${m}" y="${base + 26}">${label}</text>`;
    });
    const errPct = (100 * errSum) / n / typical;
    const h = groups.length * rowH - 4;
    canvas.innerHTML = `<svg class="sc-ruler" viewBox="0 0 ${W} ${h}" role="img" aria-label="Numbers rounded to the nearest tick of a ruler">${s}</svg>`;
    el.querySelector('[data-o="levels"]').textContent = levels;
    el.querySelector('[data-o="err"]').textContent = `${Math.round(errPct)}% of a typical number`;
    el.querySelector('[data-o="bar"]').style.width = `${Math.min(100, errPct)}%`;
    el.querySelector('[data-o="live"]').textContent = `${levels} ticks per ruler. ${state.big ? "One large number added. " : ""}${state.split ? "Two groups, each with its own ruler. " : "One shared ruler. "}Average error ${Math.round(errPct)}% of a typical number.`;
  });
  el.addEventListener("click", (e) => {
    const b = e.target.closest("[data-bits]"), t = e.target.closest("[data-toggle]");
    if (b) { state.bits = +b.dataset.bits; press(el, "bits", state.bits); }
    if (t) { state[t.dataset.toggle] = !state[t.dataset.toggle]; t.setAttribute("aria-pressed", String(state[t.dataset.toggle])); }
    if (b || t) redraw();
  });
}

// ------------------------------------------------------------------ 3. two storage recipes (definitions, not results)
function recipes(el) {
  const cells = (n, cls = "") => `<span class="cells ${cls}">${"<i></i>".repeat(n)}</span>`;
  el.innerHTML = `
    <div class="recipes">
      <article class="recipe-card mlx">
        <h4><span class="chip mlx">MLX</span> 4bit-gs32</h4>
        <div class="anat">${cells(32)}<span class="side"><b title="one 16-bit scale per group">scale</b><b title="one 16-bit offset per group">offset</b></span></div>
        <p>Every group of <strong>32 numbers</strong> is stored in 4 bits each and shares one scale and one offset,
          16 bits apiece.</p>
        <p class="sum">4 + (16 + 16) ÷ 32 = <strong>5 bits</strong> per number</p>
      </article>
      <article class="recipe-card gguf">
        <h4><span class="chip gguf">GGUF</span> Q4_K_M</h4>
        <div class="anat super">${Array.from({ length: 8 }, () => `<span class="blk">${cells(32, "small")}<b title="a 6-bit scale and a 6-bit minimum per block">6+6</b></span>`).join("")}
          <span class="side"><b title="one 16-bit scale and one 16-bit minimum per super-block of 256">16+16</b></span></div>
        <p>Blocks of <strong>32 numbers</strong> in 4 bits, each block with its own small 6-bit scale and minimum;
          every 8 blocks share two 16-bit numbers. A few sensitive parts are kept in 6 bits instead.</p>
        <p class="sum">4 + (8 × 12 + 32) ÷ 256 = <strong>4.5 bits</strong> for most parts, more for the 6-bit parts</p>
      </article>
    </div>`;
}

// ------------------------------------------------------------------ 4. an agent at work: two copies, one digit apart
// Two conversations side by side, the same request and the same tools; they differ in one digit of one tool call.
// The four steps of the agent loop light up in turn (on their own once, when the scene first comes into view).
function agent(el) {
  uid++;
  const LOOP = ["Read the request", "Call a tool", "Read the reply", "Answer"];
  const STEPS = (slip) => [
    { who: "user", text: "Please cancel order <b>#W2378</b>. I ordered it twice." },
    { who: "model", tool: true, text: `<span class="dp">cancel_order</span>(order_id=<span class="dp${slip ? " bad" : ""}">"#W${slip ? "2387" : "2378"}"</span>, reason=<span class="dp">"ordered by mistake"</span>)` },
    { who: "tool", text: slip ? `{"error": "order not found"}` : `{"status": "cancelled"}`, end: slip ? "bad" : "ok" },
    { who: "model", text: slip ? "Sorry, I couldn’t find that order." : "Done: order #W2378 is cancelled.",
      end: slip ? "fail" : "pass" },
  ];
  const WHO = { user: "Customer", model: "AI agent", tool: "Shop’s system replies" };
  const COLS = [[false, "Copy A", "every digit right"], [true, "Copy B", "one digit off"]];
  const state = { step: 0, manual: false };
  el.innerHTML = `
    <div class="ag-top">
      <ol class="ag-loop" aria-label="The agent loop">${LOOP.map((l, i) =>
        `<li data-i="${i}"><button type="button" data-go="${i}" aria-pressed="false"><b>${i + 1}</b>${l}</button></li>`).join("")}</ol>
      <span class="ag-ctl"><button type="button" class="tog" data-act="back" aria-label="Previous step">Back</button><button type="button" class="tog primary" data-act="next">Next step</button></span>
    </div>
    <div class="ag-cols">${COLS.map(([slip, name, what]) => `
      <section class="ag-col ${slip ? "slip" : "ok"}" aria-label="${name}: ${what}">
        <header><span class="ag-dot" aria-hidden="true"></span><b>${name}</b><span>${what}</span></header>
        <ol class="chat">${STEPS(slip).map((s, i) => `
          <li class="msg ${s.who}${s.tool ? " call" : ""}" data-i="${i}"><span class="who">${s.tool ? "AI agent calls a tool" : WHO[s.who]}</span>
            <span class="body${s.end === "bad" ? " bad" : s.end === "ok" ? " good" : ""}">${s.text}</span>${s.end === "pass" || s.end === "fail"
              ? `<span class="end ${s.end === "pass" ? "won" : "lost"}">${s.end === "pass" ? "✓ Task passed" : "✗ Task failed"}</span>` : ""}</li>`).join("")}
        </ol>
      </section>`).join("")}
    </div>
    <p class="sr-only" aria-live="polite" data-o="say"></p>
    <p class="sc-note">Same request, same tools. Underlined: the <em>decision points</em>, which tool to call and with
      what values. Illustration, not a study trace.</p>`;
  const back = el.querySelector('[data-act="back"]'), next = el.querySelector('[data-act="next"]');
  const render = () => {
    for (const li of el.querySelectorAll(".msg")) {
      const i = Number(li.dataset.i);
      li.classList.toggle("later", i > state.step); li.classList.toggle("now", i === state.step);
    }
    for (const li of el.querySelectorAll(".ag-loop li")) {
      const i = Number(li.dataset.i);
      li.classList.toggle("done", i < state.step); li.classList.toggle("now", i === state.step);
      li.querySelector("button").setAttribute("aria-pressed", String(i === state.step));
    }
    back.disabled = state.step === 0;
    next.textContent = state.step >= LOOP.length - 1 ? "Start again" : "Next step";
    el.querySelector('[data-o="say"]').textContent = `Step ${state.step + 1} of ${LOOP.length}: ${LOOP[state.step]}.`;
  };
  el.addEventListener("click", (e) => {
    const a = e.target.closest("[data-act]"), g = e.target.closest("[data-go]");
    if (!a && !g) return;
    state.manual = true;
    if (a?.dataset.act === "next") state.step = state.step >= LOOP.length - 1 ? 0 : state.step + 1;
    if (a?.dataset.act === "back") state.step = Math.max(0, state.step - 1);
    if (g) state.step = Number(g.dataset.go);
    render();
  });
  render();
  // play the four steps once, the first time the scene is in view (not with reduced motion)
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches && "IntersectionObserver" in window) {
    const io = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return;
      io.disconnect();
      const t = setInterval(() => {
        if (state.manual || state.step >= LOOP.length - 1) { clearInterval(t); return; }
        state.step++; render();
      }, 1400);
    }, { rootMargin: "0px 0px -35% 0px" });
    io.observe(el);
  }
}

// ------------------------------------------------------------------ 5. the three tests, one dot per task (design facts)
function tests(el) {
  const TESTS = [
    { name: "BFCL", what: "Call the right function with the right values, or none at all.", sizes: "2B · 4B · 9B",
      groups: [{ label: "216 tasks across its categories", n: 216 }] },
    { name: "τ²-bench", what: "Help a simulated customer over a whole conversation, using the company’s tools.", sizes: "2B · 4B",
      groups: [{ label: "shop", n: 20 }, { label: "airline", n: 20 }, { label: "phone company", n: 20 }] },
    { name: "StateCarry", what: "Track a record that changes many times in a long chat, then act on its latest values. Built for this study.", sizes: "2B · 4B · 9B",
      groups: [{ label: "4k", n: 30 }, { label: "8k", n: 30 }, { label: "16k", n: 30 }, { label: "32k", n: 30 }, { label: "64k tokens", n: 30 }] },
  ];
  el.innerHTML = `<div class="tests-grid">${TESTS.map((t) => `
    <article class="test-card">
      <h4>${t.name}</h4>
      <p>${t.what}</p>
      <div class="dots">${t.groups.map((g) => `<span class="dgroup" title="${g.n} tasks: ${g.label}">${"<i></i>".repeat(g.n)}<small>${g.label}</small></span>`).join("")}</div>
      <p class="sizes">Models: ${t.sizes}</p>
    </article>`).join("")}</div>
    <p class="sc-note">One dot per task. The 9B skips τ²-bench and the 64k StateCarry tasks.</p>`;
}

// ------------------------------------------------------------------ 6. the fair race: only the file differs
function fair(el) {
  const RULES = [
    ["Same prompt", "The original chat template and tokenizer turn every prompt into the same tokens for both programs."],
    ["Same settings", "The same randomness settings, applied in the same order, with the same stop signals."],
    ["Same reading", "One shared parser reads every tool call, so neither program gets a friendlier reader."],
    ["No guard rails", "Neither program is forced to produce a valid tool call: we measure raw behaviour."],
    ["Replayable", "The prompt cache is off, so any call can be replayed on its own; a sample is re-run and must give the same tokens."],
  ];
  el.innerHTML = `
    <div class="race">
      <div class="node">Same task<small>same words, same tools</small></div>
      <div class="lanes">
        <div class="lane gguf"><span class="file"><span class="chip gguf">GGUF</span> file</span><span class="prog">run by llama.cpp</span></div>
        <div class="lane mlx"><span class="file"><span class="chip mlx">MLX</span> file</span><span class="prog">run by mlx-lm</span></div>
        <span class="only">the only difference</span>
      </div>
      <div class="node">Same checker<small>same parser, same scoring</small></div>
      <div class="node score">Score</div>
    </div>
    <div class="rules" role="group" aria-label="What both programs share">${RULES.map(([k], i) =>
      `<button type="button" class="tog" data-rule="${i}" aria-pressed="${i === 0}">${k}</button>`).join("")}</div>
    <p class="rule-text" aria-live="polite">${RULES[0][1]}</p>`;
  el.addEventListener("click", (e) => {
    const b = e.target.closest("[data-rule]");
    if (!b) return;
    press(el, "rule", b.dataset.rule);
    el.querySelector(".rule-text").textContent = RULES[+b.dataset.rule][1];
  });
}

// ------------------------------------------------------------------ 7. damage and the format effect (example numbers)
function damage(el) {
  uid++;
  const state = { refG: 70, qG: 64, refM: 72, qM: 63 };
  const slider = (k, label) => `<label class="sl"><span>${label}</span><input type="range" min="30" max="90" step="1" value="${state[k]}" data-k="${k}"><output data-v="${k}"></output></label>`;
  el.innerHTML = `
    <div class="dmg">
      <div class="dmg-col gguf"><h4><span class="chip gguf">GGUF</span></h4><div class="bars" data-bars="G"></div>
        ${slider("refG", "original")}${slider("qG", "compressed")}</div>
      <div class="dmg-col mlx"><h4><span class="chip mlx">MLX</span></h4><div class="bars" data-bars="M"></div>
        ${slider("refM", "original")}${slider("qM", "compressed")}</div>
    </div>
    <p class="dmg-sum" aria-live="polite"></p>
    <p class="sc-note">Example numbers: drag the sliders. Each file is compared only with its own original, so the
      two originals may score differently.</p>`;
  const bars = (ref, q) => `
    <span class="bar ref" style="--v:${ref}"><b>${ref}%</b><small>original</small></span>
    <span class="bar q" style="--v:${q}"><b>${q}%</b><small>compressed</small></span>
    <span class="loss">${ref - q >= 0 ? "loses" : "gains"} <b>${Math.abs(ref - q)}</b> point${Math.abs(ref - q) === 1 ? "" : "s"}</span>`;
  const render = () => {
    for (const k of Object.keys(state)) el.querySelector(`[data-v="${k}"]`).textContent = `${state[k]}%`;
    el.querySelector('[data-bars="G"]').innerHTML = bars(state.refG, state.qG);
    el.querySelector('[data-bars="M"]').innerHTML = bars(state.refM, state.qM);
    const dG = state.refG - state.qG, dM = state.refM - state.qM, fe = dM - dG;
    const who = fe > 0 ? "the MLX file lost more" : fe < 0 ? "the GGUF file lost more" : "both lost the same";
    el.querySelector(".dmg-sum").innerHTML = `Format effect = MLX loss ${dM} − GGUF loss ${dG} = <strong>${fe > 0 ? "+" : ""}${fe} points</strong>: ${who}.`;
  };
  el.addEventListener("input", (e) => {
    const k = e.target.dataset?.k;
    if (k) { state[k] = +e.target.value; render(); }
  });
  render();
}

// ------------------------------------------------------------------ 8. when does a difference count? (example numbers)
function real(el) {
  uid++;
  const FLOOR = 2.5;
  const state = { est: 4, half: 2.5 };
  el.innerHTML = `
    <div class="sc-canvas"></div>
    <div class="sc-controls">
      <label class="sl"><span>Measured difference</span><input type="range" min="-8" max="8" step="0.5" value="${state.est}" data-k="est"><output data-v="est"></output></label>
      <label class="sl"><span>Uncertainty</span><input type="range" min="0.5" max="6" step="0.5" value="${state.half}" data-k="half"><output data-v="half"></output></label>
    </div>
    <ul class="checks" aria-live="polite"></ul>
    <p class="sc-note">Example numbers. The grey band is the noise floor: how far scores move when the same file is
      simply run twice. For the main tests a third check also applies: the result must survive a correction for
      testing many things at once.</p>`;
  const canvas = el.querySelector(".sc-canvas");
  const redraw = atWidth(canvas, (W) => {
    const m = 18, H = 96, X = (v) => m + ((v + 10) / 20) * (W - 2 * m), y = 44;
    const lo = state.est - state.half, hi = state.est + state.half;
    let s = `<rect class="band" x="${X(-FLOOR)}" y="${y - 22}" width="${X(FLOOR) - X(-FLOOR)}" height="44" rx="4"/>`;
    for (let v = -10; v <= 10; v += 2.5) {
      s += `<line class="gridl" x1="${X(v)}" x2="${X(v)}" y1="${y + 26}" y2="${y + 31}"/><text class="tick" x="${X(v)}" y="${y + 44}" text-anchor="middle">${v > 0 ? "+" : ""}${v}</text>`;
    }
    s += `<line class="zero" x1="${X(0)}" x2="${X(0)}" y1="${y - 30}" y2="${y + 28}"/>
      <line class="ci" x1="${X(Math.max(-10, lo))}" x2="${X(Math.min(10, hi))}" y1="${y}" y2="${y}"/>
      <circle class="est" cx="${X(state.est)}" cy="${y}" r="7"/>
      <text class="axis-l" x="${m}" y="${y - 30}">← GGUF file lost more</text>
      <text class="axis-l" x="${W - m}" y="${y - 30}" text-anchor="end">MLX file lost more →</text>`;
    canvas.innerHTML = `<svg class="sc-real" viewBox="0 0 ${W} ${H}" role="img" aria-label="A difference of ${state.est} points with an interval from ${lo} to ${hi}, against a noise band of ±${FLOOR}">${s}</svg>`;
    const c1 = lo > 0 || hi < 0, c2 = Math.abs(state.est) > FLOOR;
    el.querySelector(".checks").innerHTML = `
      <li class="${c1 ? "ok" : "no"}">${c1 ? "✓" : "✗"} The interval (the line) leaves out zero</li>
      <li class="${c2 ? "ok" : "no"}">${c2 ? "✓" : "✗"} The dot is outside the grey noise band</li>
      <li class="verdict ${c1 && c2 ? "ok" : "no"}">${c1 && c2 ? "This difference counts." : "This difference does not count."}</li>`;
  });
  el.addEventListener("input", (e) => {
    const k = e.target.dataset?.k;
    if (!k) return;
    state[k] = +e.target.value;
    el.querySelector(`[data-v="${k}"]`).textContent = k === "est" ? `${state.est > 0 ? "+" : ""}${state.est} points` : `± ${state.half}`;
    redraw();
  });
  el.querySelector('[data-v="est"]').textContent = `+${state.est} points`;
  el.querySelector('[data-v="half"]').textContent = `± ${state.half}`;
}

// The registered answer to the bet, from the H1 headline verdict in claims.json: "same" unless H1 is supported,
// else the side the supported format-effect cells point to. With placeholder data there is no answer yet.
export async function h1Answer() {
  const { loadClaims } = await import("./claims.js");
  const claims = await loadClaims();
  const head = claims.placeholder ? null : claims.get("H1");
  if (!head?.verdict || head.verdict === "not run") return null;
  if (head.verdict !== "supported") return "same";
  const hit = claims.doc.claims.filter((c) => c.kind === "format_effect" && c.verdict === "supported");
  const mean = hit.reduce((s, c) => s + c.estimate, 0) / (hit.length || 1);
  return mean > 0 ? "mlx" : "gguf";
}

// ------------------------------------------------------------------ 9. the reader's bet, kept in this browser only
// Two places can show it (the tour's opening and step 9); they stay in step through a "format-parity:guess" event.
function guess(el) {
  const KEY = "format-parity-guess-h1";
  const hero = el.dataset.variant === "hero";
  const OPTIONS = hero
    ? [["mlx", "The MLX file slips more"], ["same", "No real difference"], ["gguf", "The GGUF file slips more"]]
    : [["mlx", "The MLX file loses more"], ["same", "About the same"], ["gguf", "The GGUF file loses more"]];
  let mine = null;
  try { mine = localStorage.getItem(KEY); } catch { /* storage blocked */ }
  el.innerHTML = hero ? `
    <p class="bet-q" id="bet-q-${++uid}">Before you look: at the same size, which file would you have bet does worse as an agent?</p>
    <div class="bet-opts" role="group" aria-labelledby="bet-q-${uid}">${OPTIONS.map(([k, l]) =>
      `<button type="button" class="bet-opt ${k}" data-guess="${k}" aria-pressed="${k === mine}"><span class="mark" aria-hidden="true"></span>${l}</button>`).join("")}</div>
    <p class="bet-said" aria-live="polite"><span data-o="said"></span>
      <button type="button" class="tog" data-share-bet hidden>Share your bet</button></p>`
  : `
    <p class="guess-q">Your guess: at the same size, which file do you think does worse as an agent?</p>
    <div class="guess-opts" role="group" aria-label="Your guess">${OPTIONS.map(([k, l]) =>
      `<button type="button" class="tog" data-guess="${k}" aria-pressed="${k === mine}">${l}</button>`).join("")}</div>
    <p class="sc-note" aria-live="polite" data-o="said"></p>`;
  const lcFirst = (t) => t.charAt(0).toLowerCase() + t.slice(1);   // "The MLX file…" → "the MLX file…"
  // The answer comes from the registered H1 verdict in claims.json (h1Answer above), never typed here.
  let answer = null;
  const say = () => {
    press(el, "guess", mine);
    const pick = OPTIONS.find(([k]) => k === mine);
    const right = answer && OPTIONS.find(([k]) => k === answer);
    let text;
    if (pick && right) {
      text = mine === answer
        ? `You called it: ${lcFirst(right[1])}. That is what the registered test found.`
        : `Your bet: ${lcFirst(pick[1])}. The registered test found ${lcFirst(right[1])}.`;
    } else if (pick) {
      text = hero ? "Locked in, on this device only. The answer is just below the films."
        : `Your guess: ${lcFirst(pick[1])}. It stays in this browser only.`;
    } else if (right) {
      text = "Nothing is sent anywhere. Your bet stays on this device.";
    } else {
      text = hero ? "Nothing is sent anywhere. Your bet stays on this device." : "Your guess stays in this browser only. Nothing is sent anywhere.";
    }
    el.querySelector('[data-o="said"]').textContent = text;
    el.querySelector("[data-share-bet]")?.toggleAttribute("hidden", !pick);
  };
  h1Answer().then((a) => { answer = a; say(); }).catch(() => {});
  el.addEventListener("click", (e) => {
    const b = e.target.closest("[data-guess]");
    if (!b) return;
    mine = b.dataset.guess;
    try { localStorage.setItem(KEY, mine); } catch { /* ignore */ }
    document.dispatchEvent(new CustomEvent("format-parity:guess", { detail: mine }));
  });
  document.addEventListener("format-parity:guess", (e) => { mine = e.detail; say(); });
  say();
}

const SCENES = { grid, ruler, recipes, agent, tests, fair, damage, real, guess };
for (const el of document.querySelectorAll("[data-scene]")) SCENES[el.dataset.scene]?.(el);
