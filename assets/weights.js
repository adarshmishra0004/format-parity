// One real patch of Qwen3.5-4B weights (data/weights-4b.*, cut by tools/weight_patch.py from the study's own files):
// each weight's original BF16 value, and its GGUF Q4_K_M and MLX 4bit-gs32 copies rebuilt from their 4-bit codes and
// their group's scale and offset. Shared by the front page's weight field and the report's Figure 1.
// A design fact about the files, not a study result.
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));

export async function loadPatch(base = "data/") {
  try {
    const [meta, buf] = await Promise.all([
      fetch(`${base}weights-4b.json`).then((r) => (r.ok ? r.json() : Promise.reject(r.status))),
      fetch(`${base}weights-4b.bin`).then((r) => (r.ok ? r.arrayBuffer() : Promise.reject(r.status)))
        .catch(() => fetch(`${base}weights-4b.bin.json`).then((r) => (r.ok ? r.json() : Promise.reject(r.status)))   // same bytes as base64, for hosts without .bin
          .then((j) => Uint8Array.from(atob(j.b64), (c) => c.charCodeAt(0)).buffer)),
    ]);
    const N = meta.rows * meta.cols, G = N / meta.group;
    if (buf.byteLength !== 16 * G + 4 * N) throw new Error("size");
    const f = new Float32Array(buf, 0, 4 * G);
    const u = new Uint16Array(buf, 16 * G, N);
    const bits = new Uint32Array(N);
    for (let n = 0; n < N; n++) bits[n] = u[n] << 16;                     // BF16 is the top half of a float32
    const P = {
      meta, N, rows: meta.rows, cols: meta.cols, gsz: meta.group,
      gs: f.subarray(0, G), go: f.subarray(G, 2 * G), ms: f.subarray(2 * G, 3 * G), mb: f.subarray(3 * G, 4 * G),
      o: new Float32Array(bits.buffer), gc: new Uint8Array(buf, 16 * G + 2 * N, N), mc: new Uint8Array(buf, 16 * G + 3 * N, N),
      g: new Float32Array(N), m: new Float32Array(N), aB: new Float32Array(N), aO: new Float32Array(N), t: new Float32Array(N),
    };
    const mags = Array.from(P.o, Math.abs).sort((a, b) => a - b);
    const top = mags[Math.floor(N * 0.99)] || 1;
    for (let n = 0; n < N; n++) {
      const k = Math.floor(n / P.gsz);
      P.g[n] = P.gs[k] * P.gc[n] - P.go[k];
      P.m[n] = P.ms[k] * P.mc[n] + P.mb[k];
      const step = (Math.abs(P.gs[k]) + Math.abs(P.ms[k])) / 2;
      const t = clamp((Math.abs(P.g[n]) - Math.abs(P.m[n])) / step, -1, 1);
      const b = 0.05 + 0.78 * Math.pow(clamp(Math.abs(P.o[n]) / top, 0, 1.15), 1.15);
      P.t[n] = t; P.aB[n] = b * (1 + 0.92 * t); P.aO[n] = b * (1 - 0.92 * t);
    }
    return P;
  } catch { return null; }
}

// The 16 values each file allows for the group of 32 that weight n belongs to.
export function levels(P, n) {
  const k = Math.floor(n / P.gsz);
  return {
    k,
    gguf: Array.from({ length: 16 }, (_, q) => P.gs[k] * q - P.go[k]),
    mlx: Array.from({ length: 16 }, (_, q) => P.ms[k] * q + P.mb[k]),
    step: (Math.abs(P.gs[k]) + Math.abs(P.ms[k])) / 2,
  };
}
