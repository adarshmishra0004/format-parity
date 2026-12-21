// Passing the study on: share links (no third-party scripts, nothing loads until the reader clicks), ready-made
// posts, a share card the reader can download, Like, a GitHub star, and a feedback form that reaches the author's
// inbox through the form service named in site.config.js. No tracking of any kind.
// Markup is built from the constants here; reader-typed text is only ever sent, never written into the page as HTML.
import { SITE } from "./site.config.js";
import { FILMS } from "./media.js";
import { formatValue, loadClaims } from "./claims.js";
import { calc } from "./derived.js";
import * as D from "./ids.js";

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const enc = encodeURIComponent;
const pageUrl = () => SITE.url || `${location.origin}${location.pathname.replace(/(index|report|preregistration|lab)\.html$/, "")}`;
const store = { get: (k) => { try { return localStorage.getItem(k); } catch { return null; } },
  set: (k, v) => { try { localStorage.setItem(k, v); } catch { /* storage blocked */ } } };

// The two ready-made posts follow docs/STORY.md: the headline, the answer, the file table, the link. Their numbers are
// read from claims.json when the post kit opens (derived.js, ids.js); nothing in them is typed by hand, and no
// exploratory pattern appears in them.
const HEADLINE = "It’s not the format. It’s the bits.";
const SHORT = `${HEADLINE} Same AI model, packed as MLX or GGUF: what really changes an agent on a Mac.`;
const POST_FILES = [["gguf", "Q4_K_M", "GGUF Q4_K_M"], ["mlx", "4bit-gs32", "MLX 4bit-gs32"], ["mlx", "4bit-gs64", "MLX 4bit-gs64 (default)"],
  ["gguf", "Q4_K_M-imat", "GGUF Q4_K_M-imat"], ["mlx", "dwq-4bit-gs32", "MLX DWQ gs32"]];
function postNumbers(claims) {
  const v = (id, f) => formatValue(claims.get(id)?.estimate, f);
  const rows = POST_FILES.map(([rt, q, label]) => {
    const c = D.configId(D.CURVE_SIZE, rt, q);
    const cells = [v(D.ID.bpw(c), "bpw"), v(D.ID.retention(c, "bfcl"), "ratio"), v(D.ID.retention(c, "statecarry"), "ratio"), v(D.ID.decodeTps(c), "tps")];
    return cells.every(Boolean) ? `${label}: ${cells.join(", ")}` : null;
  });
  const n = { range: calc(claims, "fourBitRange"), h1: calc(claims, "h1Tally"), dec: calc(claims, "decodeGainRange"), pre: calc(claims, "prefillGainRange") };
  return rows.every(Boolean) && Object.values(n).every(Boolean) && !claims.placeholder ? { rows, ...n } : null;
}
const POSTS = {
  everyone: (url, n) => `${HEADLINE}

We took one AI model, packed it two popular ways (GGUF and MLX) at the same real size, and tested it as an agent on a Mac: calling tools, serving customers, keeping track of facts. The rules were frozen before the main runs.

At the same size, we found no difference between the two copies beyond run-to-run noise, and the MLX copy ran faster. What mattered was how many bits the file really keeps${n ? ` (at 4B, files sold as "4-bit" keep ${n.range} bits per weight)` : ""}, whether it was shrunk carefully, and which skill you test.

The findings, which file to pick, films, and every number: ${url}`,
  builders: (url, n) => `${HEADLINE}

Pre-registered: Qwen3.5 2B/4B/9B, GGUF Q4_K_M vs MLX 4bit-gs32 paired by measured bits per weight, on BFCL v4, τ²-bench and StateCarry (long-context state). One proxy feeds both runtimes identical token IDs. One Mac (M5 Pro, 24 GB), pinned versions, analysis frozen at tag prereg-v1.
${n ? `
${n.h1} registered format tests cleared the noise floor. At matched quality MLX decoded ${n.dec} and prefilled ${n.pre} faster.

Which 4B file? Real bpw, BFCL kept, StateCarry kept, tokens/s:
${n.rows.join("\n")}
(The first two are the registered pair: no format difference.)
` : ""}
Findings, method, code and a one-command verify: ${url}`,
};

function targets(url, text, title) {
  return [
    ["LinkedIn", `https://www.linkedin.com/sharing/share-offsite/?url=${enc(url)}`],
    ["X", `https://x.com/intent/tweet?text=${enc(text)}&url=${enc(url)}`],
    ["Bluesky", `https://bsky.app/intent/compose?text=${enc(`${text} ${url}`)}`],
    ["WhatsApp", `https://wa.me/?text=${enc(`${text} ${url}`)}`],
    ["Reddit", `https://www.reddit.com/submit?url=${enc(url)}&title=${enc(title)}`],
    ["Hacker News", `https://news.ycombinator.com/submitlink?u=${enc(url)}&t=${enc(title)}`],
    ["Email", `mailto:?subject=${enc(title)}&body=${enc(`${text}\n\n${url}`)}`],
  ];
}

async function copy(text, button, done = "Copied") {
  try { await navigator.clipboard.writeText(text); }
  catch {
    const t = Object.assign(document.createElement("textarea"), { value: text });
    document.body.append(t); t.select(); document.execCommand("copy"); t.remove();
  }
  const was = button.textContent;
  button.textContent = done;
  setTimeout(() => { button.textContent = was; }, 1600);
}

const shareRow = (url, text, title) => `
  <div class="share-row">
    ${navigator.share ? `<button type="button" class="tog primary" data-native>Share…</button>` : ""}
    ${targets(url, text, title).map(([name, href]) =>
      `<a class="tog" href="${esc(href)}" target="_blank" rel="noopener noreferrer">${name}</a>`).join("")}
    <button type="button" class="tog" data-copy-link="${esc(url)}">Copy link</button>
  </div>`;

// ------------------------------------------------------------------ the share sheet (one dialog, many entry points)
let sheet;
function openSheet({ url = pageUrl(), text = SHORT, title = SITE.title, heading = "Share the study" } = {}) {
  if (!sheet) {
    sheet = document.createElement("dialog");
    sheet.className = "sheet";
    sheet.setAttribute("aria-labelledby", "sheet-title");
    document.body.append(sheet);
    sheet.addEventListener("click", (e) => { if (e.target === sheet || e.target.closest("[data-close]")) sheet.close(); });
    wire(sheet);
  }
  sheet.innerHTML = `
    <div class="player-head"><h2 id="sheet-title">${esc(heading)}</h2>
      <button type="button" class="x" data-close aria-label="Close">✕</button></div>
    <p class="sheet-text">${esc(text)}</p>
    ${shareRow(url, text, title)}
    <p class="sheet-more"><button type="button" class="tog" data-kit>Ready-made posts, a share card and teasers</button></p>`;
  sheet.dataset.url = url; sheet.dataset.text = text; sheet.dataset.title = title;
  sheet.showModal();
}

// ------------------------------------------------------------------ a share card the reader can post as an image
export function drawCard(url) {
  const W = 1200, H = 627, c = Object.assign(document.createElement("canvas"), { width: W, height: H });
  const g = c.getContext("2d");
  const serif = '"Iowan Old Style", Charter, Georgia, serif', sans = '-apple-system, system-ui, "Segoe UI", Roboto, sans-serif';
  g.fillStyle = "#fbfaf7"; g.fillRect(0, 0, W, H);
  g.fillStyle = "#1d6fd8"; g.fillRect(0, H - 10, W / 2, 10);
  g.fillStyle = "#e8710a"; g.fillRect(W / 2, H - 10, W / 2, 10);
  const pill = (x, y, w, h, fill) => { g.fillStyle = fill; g.beginPath(); g.roundRect(x, y, w, h, h / 2); g.fill(); };
  pill(80, 70, 14, 30, "#1d6fd8"); pill(90, 70, 14, 30, "#e8710a");
  g.fillStyle = "#1c1e23"; g.font = `700 30px ${sans}`; g.textBaseline = "middle"; g.fillText("Format Parity", 118, 86);
  g.font = `400 76px ${serif}`; g.textBaseline = "alphabetic";
  const words = HEADLINE.split(" ");
  let line = "", y = 222;
  for (const w of words) {
    const next = line ? `${line} ${w}` : w;
    if (g.measureText(next).width > 1040 && line) { g.fillText(line, 80, y); line = w; y += 90; } else line = next;
  }
  g.fillText(line, 80, y);
  y += 78;
  const tag = (x, label, fill, ink) => {
    g.font = `700 26px ${sans}`; const w = g.measureText(label).width + 44;
    pill(x, y - 30, w, 46, fill); g.fillStyle = ink; g.textBaseline = "middle"; g.fillText(label, x + 22, y - 6); g.textBaseline = "alphabetic"; return x + w;
  };
  let x = tag(80, "GGUF", "#1d6fd8", "#ffffff");
  g.fillStyle = "#5b626d"; g.font = `400 34px ${sans}`; g.fillText("≈", x + 18, y + 4);
  x = tag(x + 62, "MLX", "#e8710a", "#1c1e23");
  g.fillStyle = "#5b626d"; g.font = `400 26px ${sans}`; g.fillText("at the same real size, as AI agents on a Mac", x + 22, y + 2);
  g.font = `400 24px ${sans}`; g.fillStyle = "#5b626d";
  g.fillText("A pre-registered study. Bet, watch, play, check.", 80, H - 52);
  g.textAlign = "right"; g.fillStyle = "#1c1e23";
  g.fillText(url.replace(/^https?:\/\//, "").replace(/\/$/, ""), W - 80, H - 52);
  return c;
}

// ------------------------------------------------------------------ Like (kept in this browser; optionally a note to the author)
const feedbackReady = () => Boolean(SITE.feedback?.service && SITE.feedback?.id);
async function send(fields) {
  const { service, id } = SITE.feedback;
  const data = new FormData();
  for (const [k, v] of Object.entries(fields)) data.append(k, v);
  let endpoint;
  if (service === "formspree") endpoint = `https://formspree.io/f/${enc(id)}`;
  else if (service === "web3forms") { endpoint = "https://api.web3forms.com/submit"; data.append("access_key", id); }
  else throw new Error("no feedback service set");
  const r = await fetch(endpoint, { method: "POST", body: data, headers: { Accept: "application/json" } });
  if (!r.ok) throw new Error(`the form service answered ${r.status}`);
}

function likeButton(el) {
  const draw = () => {
    const on = store.get("format-parity-liked") === "1";
    el.setAttribute("aria-pressed", String(on));
    el.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5s-7.5-4.6-9.3-9.2C1.4 7.9 3.6 4.5 7 4.5c2 0 3.6 1.1 5 3 1.4-1.9 3-3 5-3 3.4 0 5.6 3.4 4.3 6.8-1.8 4.6-9.3 9.2-9.3 9.2z"/></svg>${on ? "Liked" : "Like"}`;
  };
  draw();
  el.addEventListener("click", () => {
    const on = store.get("format-parity-liked") !== "1";
    store.set("format-parity-liked", on ? "1" : "0");
    draw();
    if (on && SITE.sendLikes && feedbackReady() && store.get("format-parity-like-sent") !== "1") {
      send({ subject: "Format Parity: someone liked the study page", kind: "like", page: location.pathname, message: "A reader pressed Like." })
        .then(() => store.set("format-parity-like-sent", "1")).catch(() => { /* a like is not worth an error message */ });
    }
  });
}

// ------------------------------------------------------------------ the feedback form
function feedback(form) {
  const status = form.querySelector("[data-status]");
  if (!feedbackReady()) {
    form.querySelector("[data-unset]")?.removeAttribute("hidden");
    form.querySelector('button[type="submit"]').textContent = "Continue on GitHub";
    form.querySelector('input[name="email"]')?.closest(".field")?.setAttribute("hidden", "");
  }
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const message = form.message.value.trim();
    if (!message) { status.textContent = "Write a line or two first."; form.message.focus(); return; }
    if (form.website?.value) return; // the hidden field only bots fill in
    if (!feedbackReady()) {
      const body = `${message}\n\n(Sent from the Format Parity site${form.role.value ? `; reader: ${form.role.value}` : ""}.)`;
      window.open(`${SITE.repo}/issues/new?title=${enc("Feedback on the Format Parity site")}&body=${enc(body)}`, "_blank", "noopener");
      status.textContent = "Opened a new GitHub issue with your note in it. Post it there to send it.";
      return;
    }
    const button = form.querySelector('button[type="submit"]');
    button.disabled = true;
    status.textContent = "Sending…";
    try {
      await send({ subject: "Format Parity: feedback from the site", kind: "feedback", message, reader: form.role.value || "not said",
        email: form.email.value.trim(), page: location.pathname });
      form.reset();
      status.textContent = "Sent. Thank you: the author reads every note.";
    } catch (err) {
      status.textContent = `Not sent: ${err.message}. Try again, or open an issue on GitHub.`;
    } finally { button.disabled = false; }
  });
}

// ------------------------------------------------------------------ the post kit and the feedback form (pieces)
const kitHTML = () => `
  <div class="kit">
    <div class="seg post-pick" role="group" aria-label="Which post">
      <button type="button" data-post="everyone" aria-pressed="true">For everyone</button>
      <button type="button" data-post="builders" aria-pressed="false">For builders</button>
    </div>
    <textarea class="post-text" rows="8" aria-label="Post text" data-post-text></textarea>
    <div class="share-row">
      <button type="button" class="tog primary" data-copy-post>Copy the post</button>
      <button type="button" class="tog" data-card>Download a share card (PNG)</button>
      ${FILMS.some((f) => f.id === "v0-teaser-square") ? `<a class="tog" href="${esc(SITE.media)}v0-teaser-square.mp4" download="format-parity-teaser-square.mp4">20-second teaser, square (MP4)</a>` : ""}
      ${FILMS.some((f) => f.id === "v0-teaser") ? `<a class="tog" href="${esc(SITE.media)}v0-teaser.mp4" download="format-parity-teaser-vertical.mp4">Vertical, for stories (MP4)</a>` : ""}
    </div>
  </div>`;

const formHTML = () => `
  <form class="feedback" data-feedback novalidate>
    <label class="field"><span>Your note</span><textarea name="message" rows="5" required placeholder="What was clear, what was not, what you would test next."></textarea></label>
    <fieldset class="field roles"><legend>You are</legend>
      ${["New to AI", "Building with AI", "A researcher", "A journalist", "Something else"].map((r) =>
        `<label><input type="radio" name="role" value="${r}"><span>${r}</span></label>`).join("")}
    </fieldset>
    <label class="field"><span>Your email, if you would like a reply <small>(optional)</small></span><input type="email" name="email" autocomplete="email"></label>
    <label class="hp" aria-hidden="true">Leave this empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label>
    <button type="submit" class="tog primary">Send feedback</button>
    <p class="form-status" role="status" data-status></p>
    <p class="muted small" data-unset hidden>Your note opens as a new issue on GitHub, which anyone can read. Leave out
      anything private.</p>
  </form>`;

function wireKit(el, url) {
  const text = el.querySelector("[data-post-text]");
  let numbers = null;
  const pick = (k) => { text.value = POSTS[k](url, numbers); el.querySelectorAll("[data-post]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.post === k))); };
  // the posts carry numbers once claims.json has loaded; until then (or without it) they read without them
  loadClaims().then((claims) => {
    numbers = postNumbers(claims);
    pick(el.querySelector('[data-post][aria-pressed="true"]')?.dataset.post ?? "everyone");
  }).catch(() => {});
  pick(document.documentElement.dataset.detail === "full" ? "builders" : "everyone");
  el.addEventListener("click", (e) => {
    const p = e.target.closest("[data-post]");
    if (p) pick(p.dataset.post);
    if (e.target.closest("[data-copy-post]")) copy(text.value, e.target.closest("[data-copy-post]"));
    if (e.target.closest("[data-card]")) {
      drawCard(url).toBlob((blob) => {
        const a = Object.assign(document.createElement("a"), { href: URL.createObjectURL(blob), download: "format-parity-share-card.png" });
        a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);
      }, "image/png");
    }
  });
}

// One pop-up for the post kit or the feedback form, built on first use.
const panels = {};
function openPanel(kind) {
  let d = panels[kind];
  if (!d) {
    d = panels[kind] = document.createElement("dialog");
    d.className = kind === "kit" ? "sheet kit" : "sheet fbk";
    d.setAttribute("aria-labelledby", `${kind}-title`);
    const head = kind === "kit" ? ["Post about it", "Ready-made posts with the result and the file table. Edit them as you like."]
      : ["Tell the author what you think", feedbackReady() ? "It goes straight to the author. Nothing else is collected." : "What was clear, what was not, what you would test next."];
    d.innerHTML = `<div class="player-head"><h2 id="${kind}-title">${head[0]}</h2>
      <button type="button" class="x" data-close aria-label="Close">✕</button></div>
      <p class="sheet-text">${head[1]}</p><div class="sheet-body">${kind === "kit" ? kitHTML() : formHTML()}</div>`;
    document.body.append(d);
    d.addEventListener("click", (e) => { if (e.target === d || e.target.closest("[data-close]")) d.close(); });
    if (kind === "kit") wireKit(d, pageUrl()); else feedback(d.querySelector("[data-feedback]"));
  }
  d.showModal();
}

// ------------------------------------------------------------------ the "pass it on" block (report page)
function pass(el) {
  const url = pageUrl();
  el.innerHTML = `
    <div class="pass-grid">
      <div class="pass-share">
        <h3>Share it</h3>
        ${shareRow(url, SHORT, SITE.title)}
        <div class="pass-love">
          <button type="button" class="like" data-like aria-pressed="false"></button>
          <a class="tog" href="${esc(SITE.repo)}" target="_blank" rel="noopener noreferrer">Star it on GitHub</a>
        </div>
        <h3>Post about it</h3>
        <p class="muted small">Ready-made posts. Edit them as you like.</p>
        ${kitHTML()}
      </div>
      <div><h3>Tell the author what you think</h3>
        <p class="muted small">What was clear, what was not, what you would test next.</p>
        ${formHTML()}</div>
    </div>`;
  wireKit(el, url);
  wire(el);
  likeButton(el.querySelector("[data-like]"));
  feedback(el.querySelector("[data-feedback]"));
}

// ------------------------------------------------------------------ the slim bar on the front page
function passBar(el) {
  const url = pageUrl();
  el.innerHTML = `
    <div class="passbar">
      <button type="button" class="pb like" data-like aria-pressed="false"></button>
      <a class="pb primary" href="https://www.linkedin.com/sharing/share-offsite/?url=${enc(url)}" target="_blank" rel="noopener noreferrer">
        <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="4.5" fill="#0a66c2"/><path fill="#fff" d="M7.2 10h2.4v7.4H7.2zM8.4 6.3a1.4 1.4 0 1 1 0 2.8 1.4 1.4 0 0 1 0-2.8zM11.1 10h2.3v1c.4-.7 1.2-1.2 2.4-1.2 2.4 0 2.9 1.5 2.9 3.5v4.1h-2.4v-3.6c0-.9 0-2-1.2-2s-1.5.9-1.5 1.9v3.7h-2.5z"/></svg>Share on LinkedIn</a>
      <button type="button" class="pb" data-share-open>More ways to share</button>
      <button type="button" class="pb" data-feedback-open>Send feedback</button>
    </div>
    <p class="pass-note">Like stays on this device. For a public thumbs-up, <a href="${esc(SITE.repo)}" target="_blank" rel="noopener noreferrer">star the repository on GitHub</a>.</p>`;
  likeButton(el.querySelector("[data-like]"));
}

// Shared buttons inside a share row: native share and copy link.
function wire(scope) {
  scope.addEventListener("click", (e) => {
    const n = e.target.closest("[data-native]");
    if (n) {
      const box = n.closest("dialog") || n.closest("[data-pass]");
      navigator.share({ title: box?.dataset.title || SITE.title, text: box?.dataset.text || "", url: box?.dataset.url || pageUrl() }).catch(() => {});
    }
    const c = e.target.closest("[data-copy-link]");
    if (c) copy(c.dataset.copyLink, c, "Link copied");
  });
}

// ------------------------------------------------------------------ entry points
const BET = { mlx: "the MLX file slips more", same: "no real difference", gguf: "the GGUF file slips more" };
document.addEventListener("click", (e) => {
  const kit = e.target.closest("[data-kit]");
  if (kit) { kit.closest("dialog")?.close(); openPanel("kit"); }
  if (e.target.closest("[data-feedback-open]")) openPanel("feedback");
  if (e.target.closest("[data-share-open]")) openSheet();
  const film = e.target.closest("[data-share-film]");
  if (film) {
    const f = FILMS.find((x) => x.id === film.dataset.shareFilm);
    if (f) openSheet({ url: `${pageUrl()}#film=${f.id}`, heading: "Share this film", title: `${f.title} (Format Parity)`,
      text: `${f.code}: ${f.title}. ${f.blurb}` });
  }
  if (e.target.closest("[data-share-bet]")) {
    const mine = BET[store.get("format-parity-guess-h1")];
    openSheet({ heading: "Share your bet", text: mine
      ? `My bet on the Format Parity study: ${mine}. Same AI model, packed two ways at about the same size. What's yours?`
      : SHORT });
  }
});
for (const el of document.querySelectorAll("[data-pass]")) { el.dataset.url = pageUrl(); el.dataset.title = SITE.title;
  el.dataset.text = SHORT; pass(el); }
for (const el of document.querySelectorAll("[data-passbar]")) passBar(el);
