// Local preview server for the site, with byte ranges so the films can seek (python's http.server cannot).
//   node tools/serve.mjs [port]      -> http://127.0.0.1:8766/
// Serves this folder only, on 127.0.0.1 only. No dependencies.
import { createServer } from "node:http";
import { createReadStream, statSync } from "node:fs";
import { extname, join, normalize, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const port = Number(process.argv[2] || 8766);
const TYPES = {
  ".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8", ".json": "application/json; charset=utf-8", ".svg": "image/svg+xml",
  ".png": "image/png", ".jpg": "image/jpeg", ".webp": "image/webp", ".mp4": "video/mp4", ".vtt": "text/vtt; charset=utf-8",
  ".md": "text/plain; charset=utf-8", ".ico": "image/x-icon",
};

createServer((req, res) => {
  let path;
  try { path = decodeURIComponent(new URL(req.url, "http://x").pathname); } catch { res.writeHead(400).end(); return; }
  if (path.endsWith("/")) path += "index.html";
  const file = normalize(join(root, path));
  if (!file.startsWith(root + "/")) { res.writeHead(403).end(); return; }
  let st;
  try { st = statSync(file); } catch { res.writeHead(404, { "content-type": "text/plain" }).end("Not found"); return; }
  if (!st.isFile()) { res.writeHead(404).end(); return; }
  const head = { "content-type": TYPES[extname(file)] || "application/octet-stream", "accept-ranges": "bytes", "cache-control": "no-cache" };
  const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range || "");
  if (m) {
    let start = m[1] === "" ? st.size - Number(m[2]) : Number(m[1]);
    let end = m[1] !== "" && m[2] !== "" ? Number(m[2]) : st.size - 1;
    end = Math.min(end, st.size - 1);
    if (start < 0 || start > end) { res.writeHead(416, { "content-range": `bytes */${st.size}` }).end(); return; }
    res.writeHead(206, { ...head, "content-range": `bytes ${start}-${end}/${st.size}`, "content-length": end - start + 1 });
    if (req.method === "HEAD") return res.end();
    createReadStream(file, { start, end }).pipe(res);
    return;
  }
  res.writeHead(200, { ...head, "content-length": st.size });
  if (req.method === "HEAD") return res.end();
  createReadStream(file).pipe(res);
}).listen(port, "127.0.0.1", () => console.log(`Format Parity site on http://127.0.0.1:${port}/`));
