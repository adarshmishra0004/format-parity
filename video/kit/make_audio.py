"""Mix a film's soundtrack: narration, a synthesized music bed that ducks under the voice, and sound effects.

Reads build/cues.json (make_video.py) and build/voice/line-NN.wav (make_voice.py); writes
hyperframes/assets/mix.wav (48 kHz stereo, about -16 LUFS). No audio files from anywhere else: the music and
effects are synthesized here with the demo-film kit's recipes (VadershLite/demo-film-kit, make_audio.py), so no
licence is needed.

    taskpolicy -b <venv python> -I make_audio.py <video dir>      (kit/make.py runs it)

Effects a scene can ask for with f.sound(name, t, gain): click drag drop tick error whoosh rise fold open close strike
logo land morph pop glow tap success. Typed text adds a key click per letter by itself (Film.type).
"""
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
RNG = np.random.default_rng(11)
TARGET_LUFS = -16.0
DUCK_DB = 7.0


# ------------------------------------------------------------------ synthesis kit (from the demo-film kit)
def T(d):
    return np.arange(int(SR * d)) / SR


def env(n, a=.003, r=.1, sustain=0.0):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4))
    return e * np.exp(-np.maximum(0, t - a) / max(r, 1e-4)) * (1 - sustain) + e * sustain


def sine(f, d, ph=0.0):
    t = T(d)
    f = np.broadcast_to(np.asarray(f, dtype=float), t.shape) if np.ndim(f) else np.full(t.shape, float(f))
    return np.sin(2 * np.pi * np.cumsum(f) / SR + ph)


def biquad(x, kind, f, q=.7):
    w = 2 * np.pi * f / SR
    al, c = np.sin(w) / (2 * q), np.cos(w)
    if kind == "lp":
        b = [(1 - c) / 2, 1 - c, (1 - c) / 2]
    elif kind == "hp":
        b = [(1 + c) / 2, -(1 + c), (1 + c) / 2]
    else:
        b = [al, 0, -al]
    a = [1 + al, -2 * c, 1 - al]
    b = [v / a[0] for v in b]
    a = [1, a[1] / a[0], a[2] / a[0]]
    y = np.zeros_like(x)
    x1 = x2 = y1 = y2 = 0.0
    for i in range(len(x)):
        v = b[0] * x[i] + b[1] * x1 + b[2] * x2 - a[1] * y1 - a[2] * y2
        x2, x1, y2, y1 = x1, x[i], y1, v
        y[i] = v
    return y


def noise(d):
    return RNG.standard_normal(int(SR * d))


def bell(f, d=.9, r=.35, harm=(1, 2.01, 3.02), gains=(1, .35, .12)):
    n = int(SR * d)
    out = np.zeros(n)
    for h, g in zip(harm, gains):
        out += g * sine(f * h, d) * env(n, .004, r / h ** .5)
    return out


def note(name):
    names = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
    m = re.match(r"([A-G]#?)(\d)", name)
    return 440 * 2 ** ((names[m.group(1)] + 12 * (int(m.group(2)) + 1) - 69) / 12)


def place(*parts):
    n = max(int(o * SR) + len(a) for o, a in parts)
    out = np.zeros(n)
    for o, a in parts:
        s = int(o * SR)
        out[s:s + len(a)] += a
    return out


def sfx_bank():
    k = {}
    n = noise(.006)
    k["click"] = place((0, biquad(n, "hp", 2500) * env(len(n), .0005, .0015) * .9),
                       (0, sine(2100, .03) * env(int(SR * .03), .0005, .006) * .35),
                       (0, sine(190, .04) * env(int(SR * .04), .001, .012) * .45)) * .55
    nd = noise(1.0)
    k["drag"] = biquad(nd, "band", 900, 1.2) * np.sin(np.linspace(0, np.pi, len(nd))) ** 2 * .05
    k["drop"] = place((0, sine(np.linspace(150, 85, int(SR * .14)), .14) * env(int(SR * .14), .002, .05) * .5), (0, k["click"] * .6))
    k["tick"] = sine(1650, .04) * env(int(SR * .04), .001, .009) * .16
    tri = lambda f, d: (2 / np.pi) * np.arcsin(sine(f, d))
    k["error"] = place((0, biquad(tri(note("D4"), .5), "lp", 900) * env(int(SR * .5), .006, .14) * .22),
                       (.17, biquad(tri(note("A3"), .7), "lp", 800) * env(int(SR * .7), .006, .22) * .22))
    for name, (f0, f1, d, g) in {"whoosh": (300, 2200, .6, .07), "rise": (200, 1200, 1.0, .05), "fold": (1800, 300, .5, .06),
                                 "open": (400, 2000, .35, .06), "close": (2000, 400, .3, .05), "strike": (2500, 900, .25, .05)}.items():
        x = noise(d)
        out = np.zeros_like(x)
        seg = len(x) // 12
        for i in range(12):
            f = f0 * (f1 / f0) ** (i / 11)
            sl = slice(max(0, i * seg - seg // 2), min(len(x), (i + 1) * seg + seg // 2))
            out[sl] += biquad(x[sl], "band", f, 1.0) * np.hanning(sl.stop - sl.start)
        k[name] = out * np.sin(np.linspace(0, np.pi, len(x))) ** 1.5 * g
    k["logo"] = place((0, bell(note("C6"), 1.6, .7) * .07), (.12, bell(note("E6"), 1.6, .7) * .06), (.24, bell(note("G6"), 1.8, .8) * .06),
                      (0, sine(note("C3"), 1.8) * env(int(SR * 1.8), .4, .8) * .06))
    k["land"] = sine(np.linspace(260, 160, int(SR * .1)), .1) * env(int(SR * .1), .002, .03) * .25
    k["morph"] = sine(np.linspace(500, 1100, int(SR * .14)), .14) * env(int(SR * .14), .004, .05) * .14
    k["pop"] = sine(np.linspace(950, 520, int(SR * .07)), .07) * env(int(SR * .07), .002, .022) * .2
    k["glow"] = (sine(2600, .35) * np.sin(np.linspace(0, np.pi, int(SR * .35))) ** 2 * .025
                 + sine(3900, .35) * np.sin(np.linspace(0, np.pi, int(SR * .35))) ** 2 * .012)
    k["tap"] = sine(820, .06) * env(int(SR * .06), .001, .016) * .2
    # soft "done" for a verified step (added after the others so the random draws above stay the same)
    k["success"] = place((0, bell(note("E5"), .9, .32) * .055), (.1, bell(note("A5"), 1.1, .42) * .05))
    return k


def key_sound():
    d = .022
    x = biquad(noise(d), "band", RNG.uniform(2400, 3600), 1.4)
    return x * env(len(x), .0005, .004) * .16 + sine(RNG.uniform(260, 330), d) * env(int(SR * d), .0005, .006) * .08


def music(dur):
    """Calm pad + soft arpeggio, 100 BPM, Cmaj9 - Am9 - Fmaj9 - G6sus (the kit's bed; shorter fade-in for a hook)."""
    bar = 60 / 100 * 4
    chords = [["C3", "G3", "B3", "D4", "E4"], ["A2", "E3", "G3", "B3", "C4"], ["F2", "C3", "E3", "G3", "A3"], ["G2", "D3", "E3", "A3", "C4"]]
    n = int((dur + bar * 3 + 4) * SR)
    L, R = np.zeros(n), np.zeros(n)
    t0, ci = 0.0, 0
    while t0 < dur + bar:
        ch = chords[ci % 4]
        d = bar * 2 + 1.6
        m = int(d * SR)
        a = np.minimum(1, np.arange(m) / (SR * 1.4)) * np.minimum(1, (m - np.arange(m)) / (SR * 1.6))
        for j, nm in enumerate(ch):
            f = note(nm)
            for det, pan in ((-.0025, .25), (.0025, .75)):
                v = (np.sin(2 * np.pi * f * (1 + det) * np.arange(m) / SR + j) + .18 * np.sin(4 * np.pi * f * (1 + det) * np.arange(m) / SR)) * a * .016
                s = int(t0 * SR)
                L[s:s + m] += v * (1 - pan)
                R[s:s + m] += v * pan
        arp = [ch[1], ch[2], ch[3], ch[4], ch[3], ch[2], ch[3], ch[4]]
        for b in range(16):
            at = t0 + b * (bar / 8)
            f = note(arp[b % 8]) * 2
            mm = int(SR * .5)
            v = (np.sin(2 * np.pi * f * np.arange(mm) / SR) + .3 * np.sin(4 * np.pi * f * np.arange(mm) / SR)) * env(mm, .004, .16) * .010
            s = int(at * SR)
            pan = .35 if b % 2 else .65
            L[s:s + mm] += v * (1 - pan)
            R[s:s + mm] += v * pan
        t0 += bar * 2
        ci += 1
    L, R = L[:int(dur * SR)], R[:int(dur * SR)]
    fade = np.ones(len(L))
    fi, fo = int(0.8 * SR), int(3.5 * SR)
    fade[:fi] = np.linspace(0, 1, fi) ** 2
    fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
    return L * fade, R * fade


# ------------------------------------------------------------------ io
def read_line(path):
    """Resample a 24 kHz narration clip to 48 kHz with ffmpeg (high-quality swr), as float32."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-af", "aresample=48000:filter_size=64:phase_shift=10", "-ac", "1",
                          "-f", "f32le", "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype="<f4").astype(np.float64)


def write_wav(path, L, R):
    st = np.clip(np.stack([L, R], axis=1), -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())


def lufs(path):
    err = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def main():
    base = Path(sys.argv[1]).resolve()
    cues = json.loads((base / "build/cues.json").read_text())
    n = int((cues["total"] + 0.5) * SR)
    voice = np.zeros(n)
    active = np.zeros(n)
    for v in cues["voice"]:
        a = read_line(base / "build/voice" / v["file"])
        s = int(v["at"] * SR)
        voice[s:s + len(a)] += a[:n - s]
        active[s:s + len(a)] = 1
    speech = voice[active > 0]
    voice *= 10 ** ((-20.0 - rms_db(speech)) / 20)          # speech at about -20 dBFS RMS before the loudness pass

    # duck: smooth the speech mask (150 ms attack, 450 ms release) and pull the music down 7 dB under the voice
    k_a, k_r = int(.15 * SR), int(.45 * SR)
    sm = np.convolve(active, np.ones(k_r) / k_r, mode="same")
    sm = np.maximum(sm, np.convolve(active, np.ones(k_a) / k_a, mode="same"))
    duck = 10 ** (-DUCK_DB * np.clip(sm * 1.6, 0, 1) / 20)

    mL, mR = music(cues["total"] + 0.5)
    mL, mR = mL[:n], mR[:n]
    mg = 10 ** ((-27.0 - rms_db(np.concatenate([mL, mR]))) / 20)
    mL, mR = mL * mg * duck, mR * mg * duck

    bank = sfx_bank()
    fx = np.zeros(n)
    missing = set()
    for name, t, gain in cues["sfx"]:
        if name not in bank:
            missing.add(name)
            continue
        a = bank[name] * gain * 1.6
        s = int(t * SR)
        if s < n:
            fx[s:s + len(a)] += a[:n - s]
    for t in cues["keys"]:
        a = key_sound() * 0.55
        s = int(t * SR)
        if s < n:
            fx[s:s + len(a)] += a[:n - s]

    L = voice + mL + fx * 0.9
    R = voice + mR + fx * 1.0
    out = base / "hyperframes/assets/mix.wav"
    tmp = base / "build/mix-pre.wav"
    peak = max(np.max(np.abs(L)), np.max(np.abs(R)))
    write_wav(tmp, L / peak * 0.5, R / peak * 0.5)
    g = 10 ** ((TARGET_LUFS - lufs(tmp)) / 20) * 0.5 / peak
    L, R = L * g, R * g
    pk = max(np.max(np.abs(L)), np.max(np.abs(R)))
    if pk > 0.89:                                            # soft-limit the rare peak above -1 dBFS
        lim = lambda x: np.where(np.abs(x) > 0.8, np.sign(x) * (0.8 + 0.09 * np.tanh((np.abs(x) - 0.8) / 0.09)), x)
        L, R = lim(L), lim(R)
    write_wav(out, L, R)
    print(f"wrote {out.name}: {n / SR:.1f} s, {lufs(out):.1f} LUFS, peak {20 * np.log10(max(np.max(np.abs(L)), np.max(np.abs(R)))):.1f} dBFS"
          + (f"; unknown effects skipped: {sorted(missing)}" if missing - {'music_end'} else ""))


if __name__ == "__main__":
    main()
