// The front page: the weight field in the hero, the four-frame story stage, and small touches (the nav that tucks
// away while reading, the light that follows the pointer on glass, the rail arrows).
// The hero field shows real weights from the study's own files (a design fact, not a result). The story stage's
// 64 squares are made up. No study result appears on this page.
import { FILMS } from "./media.js";
import { long, openFilm } from "./films.js";
import { loadPatch } from "./weights.js";

const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));

// ------------------------------------------------------------------ the weight field
// A grid of squares, each one REAL weight of Qwen3.5-4B (data/weights-4b.*, cut by tools/weight_patch.py from the
// study's own files). Every weight is drawn twice with additive light: blue for its GGUF Q4_K_M copy, orange for
// its MLX 4bit-gs32 copy. Equal blue and orange add up to white, so where the two copies agree the square looks
// white; where they differ, the copy further from zero shines stronger, more so the bigger the gap (measured in
// rounding steps). Brightness follows the size of the original weight. The lens pulls the two copies apart. A click
// (or tap, or the "show me" button) pins one square: a ripple runs out from it, and a card shows its three values
// and both files' allowed values for its group of 32. Without the data file the hero stays a plain dark field.
function field(canvas, P) {
  const hero = canvas.closest(".hero");
  const ring = hero.querySelector("[data-lens]");
  const ctx = canvas.getContext("2d", { alpha: false });
  const BLUE = "rgb(20,110,255)", ORANGE = "rgb(255,150,0)";
  let W = 0, H = 0, dpr = 1, cell = 14, cols = 0, rows = 0, offI = 0, offJ = 0;
  let raf = 0, running = false, last = 0, clock = 0, tick = performance.now();
  const start = performance.now();
  const lens = { x: -999, y: -999, r: 0, tx: 0, ty: 0, tr: 0, aim: false };
  let textRight = 0;   // right edge of the hero's text column; the idle lens stays to its right
  const ripples = [];
  let pin = null;   // the square being inspected, { i, j }
  const probe = probeCard(hero, P);
  const wrap = (x, n) => ((x % n) + n) % n;
  const at = (i, j) => wrap(j + offJ, P.rows) * P.cols + wrap(i + offI, P.cols);   // field square -> patch index

  const size = () => {
    const box = canvas.getBoundingClientRect();
    W = box.width; H = box.height;
    dpr = Math.min(window.devicePixelRatio || 1, 1.75);
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    cell = W < 720 ? 12 : W < 1300 ? 15 : 17;
    cols = Math.ceil(W / cell) + 1; rows = Math.ceil(H / cell) + 1;
    offI = Math.floor((P.cols - cols) / 2); offJ = Math.floor((P.rows - rows) / 2);
    if (lens.x < -900) { lens.x = W * 0.72; lens.y = H * 0.5; }
    const hb = hero.getBoundingClientRect();
    const text = hero.querySelectorAll(".hero-inner > :is(.status, h1, .lede, .scope), .hero-inner .cta > *");
    textRight = Math.max(0, ...[...text].map((el) => el.getBoundingClientRect().right - hb.left)) + 24;
    hero.style.setProperty("--text-r", `${Math.round(textRight)}px`);   // the scrim behind the text column ends here
  };

  // how strongly the lens and any ripple act on a point: 0 (not at all) to 1
  const pull = (cx, cy, now) => {
    const R = Math.max(1, lens.r), d = Math.hypot(cx - lens.x, cy - lens.y);
    let m = d < R ? 1 - d / R : 0;
    m = m * m * (3 - 2 * m);
    for (const r of ripples) {
      const age = (now - r.t0) / 1000, k = 1 - Math.abs(Math.hypot(cx - r.x, cy - r.y) - age * 640) / 80;
      if (k > 0) m = Math.max(m, k * k * (3 - 2 * k) * (1 - age / 1.4));
    }
    return m;
  };

  const draw = (now) => {
    const dt = Math.min(0.1, (now - tick) / 1000); tick = now;
    if (!pin) clock += dt;
    const t = reduced ? 8 : clock;
    const intro = reduced ? 1 : clamp((now - start) / 1800, 0, 1);
    while (ripples.length && now - ripples[0].t0 > 1400) ripples.shift();
    if (!lens.aim) {
      // idle: wander in the room right of the text column; with no room (phones, narrow windows) rest until a tap
      const r = Math.min(W, H) * (W < 720 ? 0.2 : 0.15), room = W - 16 - textRight;
      const fits = room >= 2 * r;
      hero.classList.toggle("lens-rest", !fits);
      lens.tr = fits ? r : 0;
      if (fits) lens.tx = textRight + r + (room - 2 * r) * (0.5 + 0.5 * Math.sin(t * 0.21));
      lens.ty = H * (0.5 + 0.24 * Math.sin(t * 0.29 + 1.3));
    }
    const k = reduced ? 1 : 0.12;
    lens.x += (lens.tx - lens.x) * k; lens.y += (lens.ty - lens.y) * k; lens.r += (lens.tr - lens.r) * (reduced ? 1 : 0.08);
    ring.style.setProperty("--ld", `${(lens.r * 2).toFixed(1)}px`);
    ring.style.transform = `translate3d(${(lens.x - lens.r).toFixed(1)}px, ${(lens.y - lens.r).toFixed(1)}px, 0)`;

    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.globalCompositeOperation = "source-over";
    ctx.fillStyle = "#05070e";
    ctx.fillRect(0, 0, W, H);
    const reach = Math.hypot(W, H) * (intro * 1.15);   // the field develops from the lens outward on load
    ctx.globalCompositeOperation = "lighter";
    const half = cell * 0.3;
    for (const pass of [0, 1]) {
      ctx.fillStyle = pass ? ORANGE : BLUE;
      const A = pass ? P.aO : P.aB, dir = pass ? 1 : -1;
      for (let j = 0; j < rows; j++) {
        const cy = j * cell + cell / 2;
        for (let i = 0; i < cols; i++) {
          const cx = i * cell + cell / 2;
          const d = Math.hypot(cx - lens.x, cy - lens.y);
          if (d > reach) continue;
          const m = pull(cx, cy, now);
          const s = half * (1 + m * 0.9);
          const shift = dir * m * cell * 0.42;
          ctx.globalAlpha = clamp(A[at(i, j)] * (1 + m * 0.6), 0, 1) * clamp((reach - d) / 220, 0, 1);
          ctx.fillRect(cx - s + shift, cy - s, s * 2, s * 2);
        }
      }
    }
    ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = "source-over";
    if (pin) {                                         // a frame round the pinned square (both of its copies)
      const cx = pin.i * cell + cell / 2, cy = pin.j * cell + cell / 2, m = pull(cx, cy, now);
      const s = half * (1 + m * 0.9) + 4, w = s + m * cell * 0.42;
      ctx.strokeStyle = "rgba(255,255,255,0.92)"; ctx.lineWidth = 1.5;
      ctx.beginPath();
      if (ctx.roundRect) ctx.roundRect(cx - w, cy - s, w * 2, s * 2, 4); else ctx.rect(cx - w, cy - s, w * 2, s * 2);
      ctx.stroke();
    }
  };

  const loop = (now) => {
    raf = 0;
    if (!running) return;
    if (now - last > 28) { draw(now); last = now; }
    if (!reduced || ripples.length) raf = requestAnimationFrame(loop);
  };
  const go = () => { if (!running) { running = true; tick = performance.now(); raf ||= requestAnimationFrame(loop); } };
  const stop = () => { running = false; cancelAnimationFrame(raf); raf = 0; };

  const unpin = () => {
    if (!pin) return;
    pin = null; probe.hide(); hero.classList.remove("pinned");
    if (!hero.matches(":hover")) { lens.aim = false; hero.classList.remove("aim"); }
    if (reduced) draw(performance.now());
  };
  const inspectCell = (i, j) => {
    const cx = i * cell + cell / 2, cy = j * cell + cell / 2;
    pin = { i, j };
    lens.aim = true; lens.tx = cx; lens.ty = cy; lens.tr = Math.min(150, Math.max(96, W * 0.085));
    hero.classList.add("aim", "pinned");
    if (!reduced) ripples.push({ x: cx, y: cy, t0: performance.now() });
    probe.show(at(i, j), cx, cy, W, H);
    if (reduced) draw(performance.now());
  };
  const inspect = (x, y) => inspectCell(clamp(Math.floor(x / cell), 0, cols - 1), clamp(Math.floor(y / cell), 0, rows - 1));

  // "Show me a big difference": a bright square where the copies are at least a step apart, clear of the words
  const showBig = () => {
    const narrow = W < 720;
    const i0 = narrow ? 1 : Math.ceil(cols * 0.56), i1 = cols - 2;
    const j0 = narrow ? Math.ceil(rows * 0.08) : Math.ceil(rows * 0.12), j1 = narrow ? Math.floor(rows * 0.3) : rows - Math.ceil(rows * 0.22);
    const pool = [];
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const n = at(i, j);
      if (Math.abs(P.t[n]) >= 0.99 && P.aB[n] + P.aO[n] > 0.5) pool.push([i, j]);
    }
    if (!pool.length) return;
    const pick = pool[Math.floor(Math.random() * pool.length)];
    inspectCell(pick[0], pick[1]);
    probe.close.focus({ preventScroll: true });
  };

  size();
  hero.classList.add("live", "real");
  new ResizeObserver(() => { size(); unpin(); if (reduced) draw(performance.now()); }).observe(canvas);
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) unpin();
      e.isIntersecting && !document.hidden ? go() : stop();
    }).observe(hero);
  } else go();
  document.addEventListener("visibilitychange", () => (document.hidden ? stop() : go()));
  if (reduced) draw(performance.now());

  for (const b of hero.querySelectorAll("[data-field-show]")) { b.hidden = false; b.addEventListener("click", showBig); }
  hero.addEventListener("click", (e) => {
    if (e.target.closest("a, button, h1, .lede, .status, .field-cap, .probe")) return;
    const box = canvas.getBoundingClientRect();
    inspect(e.clientX - box.left, e.clientY - box.top);
  });
  probe.close.addEventListener("click", unpin);
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") unpin(); });
  document.addEventListener("click", (e) => { if (pin && !hero.contains(e.target)) unpin(); });

  if (fine) {
    hero.addEventListener("pointermove", (e) => {
      if (pin) return;
      const box = canvas.getBoundingClientRect();
      lens.aim = true; hero.classList.add("aim");
      lens.tx = e.clientX - box.left; lens.ty = e.clientY - box.top; lens.tr = Math.min(150, Math.max(96, W * 0.085));
      if (reduced) draw(performance.now());
    });
    hero.addEventListener("pointerleave", () => { if (!pin) { lens.aim = false; hero.classList.remove("aim"); } });
  }
}

// The inspector card: one real weight, its two rounded copies, and each file's 16 allowed values for its group of
// 32 weights (ticks above the line for GGUF, below for MLX). Built from DOM nodes; only numbers change.
function probeCard(hero, P) {
  const NS = "http://www.w3.org/2000/svg";
  const el = document.createElement("div");
  el.className = "probe glass"; el.hidden = true; el.setAttribute("role", "status");
  const mk = (tag, cls, text, parent = el) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    parent.append(n); return n;
  };
  const sv = (tag, attrs, parent) => {
    const n = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
    parent.append(n); return n;
  };
  const close = mk("button", "probe-x", "×");
  close.type = "button"; close.setAttribute("aria-label", "Close the inspector");
  mk("p", "probe-h", "One real weight, three copies");
  const where = mk("p", "probe-w");
  const svg = sv("svg", { viewBox: "0 0 280 84", class: "probe-ruler", "aria-hidden": "true" }, el);
  const X0 = 12, X1 = 268, Y = 40;
  sv("text", { x: X0, y: 9, class: "pr-k gguf" }, svg).textContent = "GGUF’s allowed values for this group";
  sv("text", { x: X0, y: 82, class: "pr-k mlx" }, svg).textContent = "MLX’s allowed values for this group";
  const axis = sv("line", { x1: X0, x2: X1, y1: Y, y2: Y, class: "pr-axis" }, svg);
  const tg = Array.from({ length: 16 }, () => sv("line", { y1: Y - 11, y2: Y, class: "pr-tk gguf" }, svg));
  const tm = Array.from({ length: 16 }, () => sv("line", { y1: Y, y2: Y + 11, class: "pr-tk mlx" }, svg));
  const lo = sv("text", { y: Y + 4, "text-anchor": "end", class: "pr-l" }, svg);
  const hi = sv("text", { y: Y + 4, class: "pr-l" }, svg);
  const mg = sv("rect", { y: Y - 26, width: 9, height: 9, rx: 2.5, class: "pr-m gguf" }, svg);
  const mm = sv("rect", { y: Y + 17, width: 9, height: 9, rx: 2.5, class: "pr-m mlx" }, svg);
  const lg = sv("line", { y1: Y, y2: Y - 17, class: "pr-to gguf" }, svg);
  const lm = sv("line", { y1: Y, y2: Y + 17, class: "pr-to mlx" }, svg);
  const mo = sv("circle", { cy: Y, r: 4.5, class: "pr-o" }, svg);
  const dl = mk("dl", "probe-vals");
  const row = (cls, label) => {
    const d = mk("div", cls, "", dl);
    mk("dt", "", label, d);
    const dd = mk("dd", "", "", d);
    return { v: mk("span", "pv", "", dd), e: mk("span", "pe", "", dd) };
  };
  const o = row("orig", "Original"), g = row("gguf", "GGUF"), m = row("mlx", "MLX");
  const say = mk("p", "probe-say");
  mk("p", "probe-note", "Real values from the study’s files (BF16, GGUF Q4_K_M, MLX 4bit-gs32). Both group 32 "
    + "weights and give the group 16 allowed values, but not the same 16. This patch was picked because the two "
    + "files often disagree in it.");
  hero.append(el);

  const num = (x) => `${x < 0 ? "−" : ""}${Math.abs(x).toFixed(5)}`;
  const fmt = new Intl.NumberFormat("en");
  return {
    close,
    show(n, px, py, W, H) {
      const k = Math.floor(n / P.gsz);
      const w = P.o[n], a = P.g[n], b = P.m[n];
      const lg16 = Array.from({ length: 16 }, (_, q) => P.gs[k] * q - P.go[k]);
      const lm16 = Array.from({ length: 16 }, (_, q) => P.ms[k] * q + P.mb[k]);
      // zoom in: about three steps either side of the original, so the two nearest allowed values stand apart
      const step = (Math.abs(P.gs[k]) + Math.abs(P.ms[k])) / 2;
      const lo_ = Math.min(w, a, b) - 2.6 * step, hi_ = Math.max(w, a, b) + 2.6 * step;
      const X = (v) => X0 + 46 + ((v - lo_) / (hi_ - lo_ || 1)) * (X1 - X0 - 92);
      const tick = (t, v) => { t.setAttribute("x1", X(v)); t.setAttribute("x2", X(v)); t.classList.toggle("out", v < lo_ || v > hi_); };
      tg.forEach((t, q) => tick(t, lg16[q]));
      tm.forEach((t, q) => tick(t, lm16[q]));
      axis.setAttribute("x1", X(lo_)); axis.setAttribute("x2", X(hi_)); // the labels sit past the ends, off the line
      lo.setAttribute("x", X(lo_) - 6); lo.textContent = num(lo_).replace(/0+$/, "");
      hi.setAttribute("x", X(hi_) + 6); hi.textContent = num(hi_).replace(/0+$/, "");
      mo.setAttribute("cx", X(w));
      mg.setAttribute("x", X(a) - 4.5); mm.setAttribute("x", X(b) - 4.5);
      lg.setAttribute("x1", X(w)); lg.setAttribute("x2", X(a));
      lm.setAttribute("x1", X(w)); lm.setAttribute("x2", X(b));
      const r = P.meta.row0 + Math.floor(n / P.cols), c = P.meta.col0 + (n % P.cols);
      where.textContent = `Qwen3.5-4B, layer ${P.meta.layer}, row ${fmt.format(r)}, column ${fmt.format(c)}`;
      o.v.textContent = num(w); o.e.textContent = "the 16-bit file";
      g.v.textContent = num(a); g.e.textContent = `off by ${num(Math.abs(a - w))}`;
      m.v.textContent = num(b); m.e.textContent = `off by ${num(Math.abs(b - w))}`;
      const agree = Math.abs(a - b) < 0.25 * step;
      say.textContent = agree
        ? "Both files land on almost the same value, so this square looks white."
        : `The files land on different values. ${Math.abs(a) > Math.abs(b) ? "GGUF’s" : "MLX’s"} copy is further from zero, so the square looks ${Math.abs(a) > Math.abs(b) ? "blue" : "orange"}.`;
      el.classList.toggle("agree", agree);
      const cw = 320, ch = 330;
      const left = px + 28 + cw < W - 16 ? px + 28 : Math.max(16, px - 28 - cw);
      el.style.setProperty("--px", `${Math.round(left)}px`);
      el.style.setProperty("--py", `${Math.round(clamp(py - ch / 2, 84, Math.max(84, H - ch - 16)))}px`);
      if (!el.hidden) { el.classList.remove("again"); void el.offsetWidth; el.classList.add("again"); }
      el.hidden = false;
    },
    hide() { el.hidden = true; },
  };
}

// ------------------------------------------------------------------ the story stage
function story() {
  const stage = document.querySelector("[data-stage]");
  if (!stage) return;
  const cap = stage.querySelector("[data-stage-cap]");
  const grids = { blue: stage.querySelector('[data-grid="blue"]'), orange: stage.querySelector('[data-grid="orange"]') };
  // 64 made-up weights with some structure, and two roundings of them to 5 levels with different group offsets
  const v = Array.from({ length: 64 }, (_, n) => {
    const i = n % 8, j = (n / 8) | 0;
    return clamp(0.5 + 0.32 * Math.sin(i * 0.9 + 0.4) * Math.cos(j * 0.7 - 0.3) + 0.16 * Math.sin((i + 2 * j) * 1.3), 0.04, 1);
  });
  const L = 4;
  const qa = v.map((x, n) => Math.round((x + ((n % 8) < 4 ? 0.04 : -0.03)) * L) / L);
  const qb = v.map((x, n) => Math.round((x + (((n / 16) | 0) % 2 ? 0.05 : -0.045)) * L) / L);
  for (const el of Object.values(grids)) el.append(...Array.from({ length: 64 }, () => document.createElement("i")));
  // bit meters: one cell per bit; a thinner extra cell stands for the per-group scales each format also stores
  for (const m of stage.querySelectorAll(".meter[data-bits]")) {
    const on = Number(m.dataset.bits);
    m.append(...Array.from({ length: 16 }, (_, k) => {
      const c = document.createElement("i");
      c.style.setProperty("--k", k);
      if (k < on) c.className = "on"; else if (k === on && m.hasAttribute("data-extra")) c.className = "part";
      return c;
    }));
  }
  const CAPS = {
    1: "64 of a model’s billions of weights. Brighter means a larger number.",
    2: "The same 64 weights, rounded by each recipe. A ring marks a weight that came out differently.",
    3: "The same request, the same tools. Does each copy pick the right tool, with the right values?",
    4: "Three benchmarks, one checker for both. A gap must beat run-to-run noise to count.",
  };
  const set = (n) => {
    if (stage.dataset.state === String(n)) return;
    stage.dataset.state = n;
    const split = n >= 2;
    grids.blue.querySelectorAll("i").forEach((c, i) => {
      c.style.setProperty("--a", (0.12 + 0.78 * (split ? qa[i] : v[i])).toFixed(3));
      c.classList.toggle("diff", split && qa[i] !== qb[i]);
    });
    grids.orange.querySelectorAll("i").forEach((c, i) => {
      c.style.setProperty("--a", (0.12 + 0.78 * (split ? qb[i] : v[i])).toFixed(3));
      c.classList.toggle("diff", split && qa[i] !== qb[i]);
    });
    cap.textContent = CAPS[n];
  };
  stage.dataset.state = "";
  set(1);
  const steps = [...document.querySelectorAll("[data-step]")];
  const mark = (el) => { for (const s of steps) s.classList.toggle("on", s === el); set(Number(el.dataset.step)); };
  mark(steps[0]);
  if (!("IntersectionObserver" in window)) { steps.forEach((s) => s.classList.add("on")); return; }
  // a step is "on" while it crosses a thin band: mid-screen on wide screens; on phones, just under the pinned stage
  let io;
  const watch = () => {
    io?.disconnect();
    let margin = "-48% 0px -48% 0px";
    if (matchMedia("(max-width: 900px)").matches) {
      const below = Math.round(stage.closest(".stage-col").getBoundingClientRect().height);
      margin = `${-below}px 0px ${-Math.max(0, innerHeight - below - innerHeight * 0.22)}px 0px`;
    }
    io = new IntersectionObserver((entries) => {
      for (const e of entries) if (e.isIntersecting) mark(e.target);
    }, { rootMargin: margin });
    steps.forEach((s) => io.observe(s));
  };
  watch();
  let rt = 0;
  addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(watch, 200); });
}

// ------------------------------------------------------------------ small touches
function touches() {
  // the nav steps out of the way while reading down, and comes back on the way up
  const nav = document.querySelector("[data-nav]");
  let y0 = scrollY, ticking = false;
  addEventListener("scroll", () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      const y = scrollY;
      nav?.classList.toggle("tuck", y > innerHeight * 0.7 && y > y0 + 2 && !nav.classList.contains("menu-open"));
      if (y < y0 - 2 || y < innerHeight * 0.7) nav?.classList.remove("tuck");
      y0 = y; ticking = false;
    });
  }, { passive: true });

  // the light on glass follows the pointer
  if (fine) {
    document.addEventListener("pointermove", (e) => {
      const g = e.target.closest?.(".glass");
      if (!g) return;
      const r = g.getBoundingClientRect();
      g.style.setProperty("--mx", `${e.clientX - r.left}px`);
      g.style.setProperty("--my", `${e.clientY - r.top}px`);
    }, { passive: true });
  }

  // The hero button opens the everyday cut of the results film; until that film exists, Start here's everyday cut
  const results = FILMS.find((f) => f.kind === "results" && f.lens === "plain") || FILMS.find((f) => f.kind === "results");
  const start = FILMS.find((f) => f.kind === "start" && f.lens === "plain") || FILMS.find((f) => f.kind === "start");
  const hero = results || start;
  for (const b of document.querySelectorAll("[data-play-feature]")) {
    if (!hero) { b.remove(); continue; }
    if (results) b.textContent = `Watch the results, ${long(results.dur)}`;
    b.addEventListener("click", () => openFilm(hero.id));
  }

  // rail arrows
  const rail = document.querySelector("[data-rail]");
  document.addEventListener("click", (e) => {
    const go = e.target.closest("[data-rail-go]");
    if (go && rail) rail.scrollBy({ left: Number(go.dataset.railGo) * rail.clientWidth * 0.8, behavior: reduced ? "auto" : "smooth" });
  });

  // the theme button says what it does in its own words
  const tb = document.getElementById("theme-toggle");
  if (tb) {
    const say = () => tb.setAttribute("aria-label", `Colour theme: ${tb.textContent}. Press to change.`);
    say(); new MutationObserver(say).observe(tb, { childList: true });
  }
}

const canvas = document.querySelector("[data-field]");
if (canvas) loadPatch().then((P) => P && field(canvas, P));
story();
touches();

// The pill nav marks the section in view.
function navSpy() {
  const links = [...document.querySelectorAll('.nav-links a[href^="#"]')];
  const byId = new Map(links.map((a) => [a.getAttribute("href").slice(1), a]));
  const secs = [...byId.keys()].map((id) => document.getElementById(id)).filter(Boolean);
  if (!("IntersectionObserver" in window) || !secs.length) return;
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      for (const a of links) a.removeAttribute("aria-current");
      byId.get(e.target.id)?.setAttribute("aria-current", "true");
    }
  }, { rootMargin: "-45% 0px -50% 0px" });
  for (const s of secs) io.observe(s);
}
navSpy();
