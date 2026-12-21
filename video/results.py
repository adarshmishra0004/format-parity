"""The numbers of the two results films, read from the study's claims file. None is typed by hand.

Both cuts (results-impact, results-technical) import this module. Every figure on screen comes from ``N`` (a value
read from ``../data/claims.json`` and formatted the way the site formats it, see site/publication/assets/claims.js),
and every figure in the voice is checked against the same value.

    python3 -I results.py check      # every value, its claim ids, and the spoken forms in both SCRIPT.md files
    python3 -I results.py register   # the claims-register rows for these numbers, as CSV

``check`` exits 1 if any value differs from the 13 Dec 2026 build (the one the scripts were written from) or a
spoken form is missing from its script, so a rebuilt claims.json that moves a number cannot slip into a render.
It also prints H3's verdict: while it is "not run" the films show H3 as being measured and give no verdict.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLAIMS = HERE.parent / "data" / "claims.json"
SIZES = ("2B", "4B", "9B")
MODEL = {"2B": "qwen35-2b", "4B": "qwen35-4b", "9B": "qwen35-9b"}
BENCHES = {"2B": ("bfcl", "statecarry", "tau2"), "4B": ("bfcl", "statecarry", "tau2"), "9B": ("bfcl", "statecarry")}


# ---------------------------------------------------------------- formats, as the site writes them (claims.js FORMAT)
def _fixed(x: float, d: int) -> str:
    return f"{x:.{d}f}"


FMT = {
    "pct": lambda x: f"{_fixed(100 * x, 1)}%",
    "ppSize": lambda x: f"{_fixed(100 * x, 1)} pp",
    "ppAbs": lambda x: f"{_fixed(x, 1)} pp",
    "tps": lambda x: f"{round(x)}",
    "bpw": lambda x: _fixed(x, 2),
    "gb": lambda x: _fixed(x, 1),
    "p": lambda x: "< 0.001" if x < 0.001 else _fixed(x, 3),
    "int": lambda x: f"{round(x):,}",
    "pp2": lambda x: f"{_fixed(100 * x, 2)} pp",      # H3's D: an excess of well under one point needs two decimals
    "num2": lambda x: _fixed(x, 2),
}


def load(path: Path = CLAIMS) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    claims = {c["id"]: c for c in data["claims"]}
    claims["__items__"] = {"estimate": data["items"]["n_rows"]}
    return claims


C = load()


def est(cid: str) -> float:
    return C[cid]["estimate"]


def ci(cid: str) -> list[float]:
    return C[cid]["ci"]


def verdict(cid: str) -> str:
    return str(C[cid].get("verdict"))


def cfg(size: str, rt: str, q: str) -> str:
    return f"{MODEL[size]}/{rt}/{q}"


# ---------------------------------------------------------------- the numbers
# key -> (shown text, how it is made, claim ids). "Made" says the rule in words, for the claims register.
N: dict[str, tuple[str, str, list[str]]] = {}


def put(key: str, shown: str, how: str, ids: list[str]) -> None:
    N[key] = (shown, how, ids)


def _build() -> None:
    # Scope and size of the study
    put("graded", FMT["int"](est("__items__")), "items.n_rows: one row per graded attempt (config x item x seed)",
        ["items.n_rows"])
    bpw_ids = sorted(k for k in C if k.startswith("bpw/"))
    put("files", str(len(bpw_ids)), "count of bpw/<config> claims: one per model file in the study", ["bpw/*"])

    # Finding 1: H1 and H0-runtime
    h1 = [f"H1/{s}/{b}" for s in SIZES for b in BENCHES[s]]
    put("h1_cells", str(len(h1)), "count of the registered H1 cells H1/<size>/<bench>", ["H1/<size>/<bench>"])
    put("h1_none", str(sum(verdict(i) == "not supported" for i in h1)),
        "count of H1 cells with verdict 'not supported'", ["H1/<size>/<bench>"])
    put("h1_verdict", verdict("H1"), "headline verdict", ["H1"])
    h0 = [k for k in C if k.startswith("H0-runtime/")]
    put("h0_cells", str(len(h0)), "count of H0-runtime cells", ["H0-runtime/<size>/<bench>"])
    put("h0_holds", str(sum(verdict(i) == "holds" for i in h0)), "count with verdict 'holds'", ["H0-runtime/<size>/<bench>"])
    for s in SIZES:
        put(f"h1_bfcl_upper_{s}", FMT["ppSize"](ci(f"H1/{s}/bfcl")[1]),
            "upper end of the 95% CI of the format effect (MLX damage minus GGUF damage)", [f"H1/{s}/bfcl"])
    put("h1_9b_sc_est", FMT["ppSize"](est("H1/9B/statecarry")), "format effect estimate", ["H1/9B/statecarry"])
    put("h1_9b_sc_floor", FMT["ppSize"](C["H1/9B/statecarry"]["floor"]), "noise floor of the cell", ["H1/9B/statecarry"])
    put("h1_9b_sc_p", FMT["p"](C["H1/9B/statecarry"]["p_holm"]), "Holm-corrected p", ["H1/9B/statecarry"])

    # Finding 2: what "4-bit" files really keep (4B)
    four = {"Q4_K_M": cfg("4B", "gguf", "Q4_K_M"), "gs64": cfg("4B", "mlx", "4bit-gs64"),
            "gs32": cfg("4B", "mlx", "4bit-gs32"), "mxfp4": cfg("4B", "mlx", "mxfp4")}
    for k, c in four.items():
        put(f"bpw_4b_{k}", FMT["bpw"](est(f"bpw/{c}")), "measured bits per weight", [f"bpw/{c}"])
    vals = [est(f"bpw/{c}") for c in four.values()]
    put("bpw_4bit_min", FMT["bpw"](min(vals)), "smallest of the four 4B '4-bit' files", [f"bpw/{c}" for c in four.values()])
    put("bpw_4bit_max", FMT["bpw"](max(vals)), "largest of the four 4B '4-bit' files", [f"bpw/{c}" for c in four.values()])
    put("bpw_matched_gguf_4b", FMT["bpw"](est(f"bpw/{cfg('4B', 'gguf', 'Q4_K_M')}")), "matched pair, GGUF side",
        [f"bpw/{cfg('4B', 'gguf', 'Q4_K_M')}"])

    # Finding 3: retention of the 4B plain 4-bit files
    plain = {"Q4_K_M": cfg("4B", "gguf", "Q4_K_M"), "gs32": cfg("4B", "mlx", "4bit-gs32"),
             "gs64": cfg("4B", "mlx", "4bit-gs64")}
    for k, c in plain.items():
        for b in ("bfcl", "statecarry"):
            put(f"ret_4b_{k}_{b}", FMT["pct"](est(f"retention/{c}/{b}")), "retention: quantized score / reference score",
                [f"retention/{c}/{b}"])
        put(f"ret_4b_{k}_statecarry_hi", FMT["pct"](ci(f"retention/{c}/statecarry")[1]), "upper end of its 95% CI",
            [f"retention/{c}/statecarry"])
    bf = [est(f"retention/{c}/bfcl") for c in plain.values()]
    put("ret_4b_bfcl_lo", f"{round(100 * min(bf))}%", "lowest BFCL retention of the three, rounded to a whole percent",
        [f"retention/{c}/bfcl" for c in plain.values()])
    put("ret_4b_bfcl_hi", f"{round(100 * max(bf))}%", "highest BFCL retention of the three, rounded to a whole percent",
        [f"retention/{c}/bfcl" for c in plain.values()])

    # Finding 4: calibrated vs plain, 2 sizes x 2 formats x 2 benches
    pairs = {"gguf": ("Q4_K_M-imat", "Q4_K_M"), "mlx": ("dwq-4bit-gs32", "4bit-gs32")}
    wins, ids = 0, []
    biggest: tuple[float, str, str] = (float("-inf"), "", "")
    for s in ("2B", "4B"):
        for rt, (cal, pl) in pairs.items():
            for b in ("bfcl", "statecarry"):
                a, z = f"retention/{cfg(s, rt, cal)}/{b}", f"retention/{cfg(s, rt, pl)}/{b}"
                ids += [a, z]
                wins += est(a) > est(z)
                gap = est(a) - est(z)
                if gap > biggest[0]:
                    biggest = (gap, a, z)
    put("cal_wins", str(wins), "calibrated retention above plain retention, same size and format and bench", ids)
    put("cal_total", str(len(ids) // 2), "number of calibrated vs plain comparisons", ids)
    put("cal_big_cal", FMT["pct"](est(biggest[1])), "largest gap: the calibrated file", [biggest[1]])
    put("cal_big_plain", FMT["pct"](est(biggest[2])), "largest gap: the plain file", [biggest[2]])
    put("cal_big_cal_round", f"{round(100 * est(biggest[1]))}%", "the same, rounded to a whole percent", [biggest[1]])
    put("cal_big_plain_round", f"{round(100 * est(biggest[2]))}%", "the same, rounded to a whole percent", [biggest[2]])
    put("cal_big_which", biggest[1], "which comparison has the largest gap", [biggest[1], biggest[2]])
    bc, bp = biggest[1].split("/")[1:4], biggest[2].split("/")[1:4]
    bpw_c, bpw_p = est("bpw/" + "/".join(bc)), est("bpw/" + "/".join(bp))
    put("cal_big_bpw", FMT["bpw"](bpw_c) if FMT["bpw"](bpw_c) == FMT["bpw"](bpw_p) else "CHECK: sizes differ",
        "bits per weight of both files in the largest-gap comparison (the same)", ["bpw/" + "/".join(bc), "bpw/" + "/".join(bp)])
    c4 = [f"retention/{cfg('4B', rt, cal)}/{b}" for rt, (cal, _) in pairs.items() for b in ("bfcl", "statecarry")]
    put("cal_4b_lo", FMT["pct"](min(est(i) for i in c4)), "lowest retention of the 4B calibrated files", c4)
    put("cal_4b_hi", FMT["pct"](max(est(i) for i in c4)), "highest retention of the 4B calibrated files", c4)
    put("cal_4b_bpw_lo", FMT["bpw"](est(f"bpw/{cfg('4B', 'mlx', 'dwq-4bit-gs32')}")), "bits per weight, DWQ",
        [f"bpw/{cfg('4B', 'mlx', 'dwq-4bit-gs32')}"])
    put("cal_4b_bpw_hi", FMT["bpw"](est(f"bpw/{cfg('4B', 'gguf', 'Q4_K_M-imat')}")), "bits per weight, imatrix Q4_K_M",
        [f"bpw/{cfg('4B', 'gguf', 'Q4_K_M-imat')}"])
    h2 = [k for k in C if k.count("/") == 2 and k.startswith("H2/")]
    put("h2_verdict", "; ".join(sorted({verdict(i) for i in h2})), "verdicts of every H2 cell", h2)

    # Finding 5: speed of the matched pair
    for s in ("4B", "9B"):
        for rt, q in (("mlx", "4bit-gs32"), ("gguf", "Q4_K_M")):
            for kind in ("decode", "prefill"):
                i = f"cost/{kind}_tps/{cfg(s, rt, q)}/bfcl/median"
                put(f"{kind}_{s}_{rt}", FMT["tps"](est(i)), "median tokens per second on BFCL", [i])
        a = f"cost/prefill_tps/{cfg(s, 'mlx', '4bit-gs32')}/bfcl/median"
        z = f"cost/prefill_tps/{cfg(s, 'gguf', 'Q4_K_M')}/bfcl/median"
        put(f"prefill_gain_{s}", f"{round(100 * (est(a) / est(z) - 1))}%", "MLX prefill median / GGUF prefill median - 1",
            [a, z])
        a, z = a.replace("prefill", "decode"), z.replace("prefill", "decode")
        put(f"decode_gain_{s}", f"{round(100 * (est(a) / est(z) - 1))}%", "MLX decode median / GGUF decode median - 1",
            [a, z])
    for rt, q in (("mlx", "4bit-gs32"), ("gguf", "Q4_K_M")):
        i = f"cost/disk_gb/{cfg('4B', rt, q)}"
        put(f"disk_4b_{rt}", FMT["gb"](est(i)), "size on disk, GB = 10^9 bytes", [i])

    # Finding 6: rerun noise against 4-bit change (BFCL, items whose outcome changed)
    base = [k for k in C if k.startswith("flip_rate_baseline/") and k.endswith("/bfcl/changed")]
    q4 = [f"flip_rate/{cfg(s, rt, q)}/bfcl/changed" for s in SIZES
          for rt, q in (("gguf", "Q4_K_M"), ("mlx", "4bit-gs32"), ("mlx", "4bit-gs64"))]
    put("flip_base_lo", FMT["pct"](min(est(i) for i in base)), "lowest share changed by a second seed of a reference", base)
    put("flip_base_hi", FMT["pct"](max(est(i) for i in base)), "highest share changed by a second seed of a reference", base)
    put("flip_q4_lo", FMT["pct"](min(est(i) for i in q4)), "lowest share a 4-bit file changed against its reference", q4)
    lo, hi = min(est(i) for i in base), max(est(i) for i in base)
    put("flip_base_about", "about 1 in 10" if 0.08 <= lo and hi <= 0.14 else f"CHECK: {lo:.3f}-{hi:.3f}",
        "the rerun range said as 'about one in ten' (holds while every rate is within 8-14%)", base)
    put("flip_q4_hi", FMT["pct"](max(est(i) for i in q4)), "highest share a 4-bit file changed against its reference", q4)

    # H4, H5 and H3
    put("h4_verdicts", "; ".join(sorted({verdict(f"H4/{s}") for s in SIZES})), "H4 verdict at each size",
        [f"H4/{s}" for s in SIZES])
    put("h5_verdict", verdict("H5"), "headline verdict", ["H5"])
    least = {rt: min(SIZES, key=lambda s: est(f"H5/damage/{rt}/{s}")) for rt in ("gguf", "mlx")}
    put("h5_least", "; ".join(f"{rt}: {s}" for rt, s in least.items()), "size with the least damage, per format",
        [f"H5/damage/{rt}/{s}" for rt in ("gguf", "mlx") for s in SIZES])
    put("h3_verdict", verdict("H3"), "headline verdict (2 of 3 sizes needed)", ["H3"])
    for s in SIZES:
        put(f"h3_verdict_{s}", verdict(f"H3/{s}"), "size verdict (both runtimes needed)", [f"H3/{s}"])
        for rt in ("gguf", "mlx"):
            i = f"H3/matched/{s}/{rt}"
            put(f"h3_{s}_{rt}", verdict(i), "runtime cell verdict: D > 0, CI excludes 0, D above the floor", [i])
    for rt in ("gguf", "mlx"):
        i = f"H3/matched/2B/{rt}"
        put(f"h3_D_2B_{rt}", FMT["pp2"](est(i)), "D: decision-token flip rate minus matched prose flip rate", [i])
        put(f"h3_lo_2B_{rt}", FMT["num2"](100 * ci(i)[0]), "lower end of D's 95% CI, percentage points", [i])
        put(f"h3_hi_2B_{rt}", FMT["num2"](100 * ci(i)[1]), "upper end of D's 95% CI, percentage points", [i])
        put(f"h3_floor_2B_{rt}", FMT["pp2"](C[i]["floor"]), "noise floor of the cell", [i])
    only = [s for s in SIZES if verdict(f"H3/{s}") == "supported"]
    put("h3_sizes_supported", ", ".join(only) or "none", "sizes where H3 holds in both runtimes", [f"H3/{s}" for s in SIZES])
    diff = [f"H3/mlx_minus_gguf/{s}" for s in SIZES]
    put("h3_fmt_diff_in_noise", f"{sum(ci(i)[0] <= 0 <= ci(i)[1] for i in diff)} of {len(diff)}",
        "sizes where the CI of MLX D minus GGUF D includes 0 (descriptive)", diff)


_build()


def n(key: str) -> str:
    """The shown text of one number, for scenes.py."""
    return N[key][0]


# ---------------------------------------------------------------- what the scripts were written from (13 Dec build)
EXPECT = {
    "graded": "13,396", "files": "33", "h1_cells": "8", "h1_none": "8", "h1_verdict": "not supported",
    "h0_cells": "6", "h0_holds": "6", "h1_bfcl_upper_2B": "11.4 pp", "h1_bfcl_upper_4B": "5.8 pp",
    "h1_bfcl_upper_9B": "3.7 pp", "h1_9b_sc_est": "11.7 pp", "h1_9b_sc_floor": "16.0 pp", "h1_9b_sc_p": "0.175",
    "bpw_4b_Q4_K_M": "5.19", "bpw_4b_gs64": "4.50", "bpw_4b_gs32": "5.00", "bpw_4b_mxfp4": "4.25",
    "bpw_4bit_min": "4.25", "bpw_4bit_max": "5.19", "bpw_matched_gguf_4b": "5.19",
    "ret_4b_Q4_K_M_bfcl": "95.9%", "ret_4b_Q4_K_M_statecarry": "91.2%", "ret_4b_Q4_K_M_statecarry_hi": "100.0%",
    "ret_4b_gs32_bfcl": "97.5%", "ret_4b_gs32_statecarry": "86.2%", "ret_4b_gs32_statecarry_hi": "96.4%",
    "ret_4b_gs64_bfcl": "101.6%", "ret_4b_gs64_statecarry": "75.5%", "ret_4b_gs64_statecarry_hi": "85.7%",
    "ret_4b_bfcl_lo": "96%", "ret_4b_bfcl_hi": "102%",
    "cal_wins": "8", "cal_total": "8", "cal_big_cal": "70.6%", "cal_big_plain": "38.2%",
    "cal_big_cal_round": "71%", "cal_big_plain_round": "38%",
    "cal_big_which": "retention/qwen35-2b/gguf/Q4_K_M-imat/statecarry", "cal_big_bpw": "5.40",
    "cal_4b_lo": "92.6%", "cal_4b_hi": "104.9%", "cal_4b_bpw_lo": "5.00", "cal_4b_bpw_hi": "5.19",
    "h2_verdict": "not applicable",
    "decode_4B_mlx": "86", "decode_4B_gguf": "69", "prefill_4B_mlx": "2483", "prefill_4B_gguf": "1541",
    "decode_9B_mlx": "50", "decode_9B_gguf": "44", "prefill_9B_mlx": "1388", "prefill_9B_gguf": "924",
    "prefill_gain_4B": "61%", "decode_gain_4B": "23%", "prefill_gain_9B": "50%", "decode_gain_9B": "15%",
    "disk_4b_mlx": "2.7", "disk_4b_gguf": "2.8",
    "flip_base_lo": "9.6%", "flip_base_hi": "13.1%", "flip_base_about": "about 1 in 10", "flip_q4_lo": "10.6%", "flip_q4_hi": "17.9%",
    "h4_verdicts": "not supported", "h5_verdict": "not supported", "h5_least": "gguf: 4B; mlx: 4B",
    # H3, final (claims.json sha256 c6802713…, verified by the master 2026-12-14 03:59)
    "h3_verdict": "not supported", "h3_verdict_2B": "supported", "h3_verdict_4B": "not supported",
    "h3_verdict_9B": "not supported", "h3_2B_gguf": "supported", "h3_2B_mlx": "supported",
    "h3_4B_gguf": "not supported", "h3_4B_mlx": "supported", "h3_9B_gguf": "not supported", "h3_9B_mlx": "not supported",
    "h3_D_2B_gguf": "0.65 pp", "h3_lo_2B_gguf": "0.02", "h3_hi_2B_gguf": "1.35", "h3_floor_2B_gguf": "0.15 pp",
    "h3_D_2B_mlx": "0.92 pp", "h3_lo_2B_mlx": "0.33", "h3_hi_2B_mlx": "1.53", "h3_floor_2B_mlx": "0.17 pp",
    "h3_sizes_supported": "2B", "h3_fmt_diff_in_noise": "3 of 3",
}
INFO: set[str] = set()   # keys printed but not compared (none since the final build)
FINAL_SHA256 = "c68027137208b655bd28ba73f707741635416cb40e8fabbbe53ee08dde0f9941"

# ---------------------------------------------------------------- how the voice says them, per film
# (film, number key, spoken words in SCRIPT.md, caption text). The caption text is the shown value or its
# rounding; check() asserts that the spoken words are in the script and the caption matches the number.
SPOKEN = [
    ("results-impact", "graded", "thirteen thousand three hundred and ninety-six", "13,396"),
    ("results-impact", "files", "thirty-three model files", "33 model files"),
    ("results-impact", "h1_cells", "eight head-to-head comparisons", "8 head-to-head comparisons"),
    ("results-impact", "h0_holds", "six checks out of six", "6 checks out of 6"),
    ("results-impact", "bpw_4bit_min", "four point two five", "4.25"),
    ("results-impact", "bpw_4bit_max", "five point one nine", "5.19"),
    ("results-impact", "ret_4b_bfcl_lo", "ninety-six to a hundred and two percent", "96 to 102%"),
    ("results-impact", "ret_4b_gs64_statecarry", "seventy-five and a half percent", "75.5%"),
    ("results-impact", "cal_wins", "all eight of our comparisons", "all 8 of our comparisons"),
    ("results-impact", "cal_big_cal_round", "seventy-one percent", "71%"),
    ("results-impact", "cal_big_plain_round", "instead of thirty-eight", "instead of 38%"),
    ("results-impact", "flip_base_about", "about one tool-calling answer in ten", "about 1 tool-calling answer in 10"),
    ("results-impact", "decode_4B_mlx", "eighty-six word pieces a second", "86 word pieces a second"),
    ("results-impact", "decode_4B_gguf", "against sixty-nine", "against 69"),
    ("results-impact", "prefill_gain_4B", "sixty-one percent faster", "61% faster"),
    ("results-impact", "disk_4b_gguf", "under three gigabytes", "under 3 gigabytes"),  # bound: both 4B files < 3 GB
    ("results-technical", "graded", "thirteen thousand three hundred and ninety-six", "13,396"),
    ("results-technical", "bpw_4b_Q4_K_M", "five point one nine", "5.19"),
    ("results-technical", "bpw_4b_gs32", "five point oh oh", "5.00"),
    ("results-technical", "bpw_4b_gs64", "four point five oh", "4.50"),
    ("results-technical", "bpw_4b_mxfp4", "four point two five", "4.25"),
    ("results-technical", "h1_cells", "all eight cells", "all 8 cells"),
    ("results-technical", "h1_bfcl_upper_2B", "eleven point four points at two B", "11.4 points at 2B"),
    ("results-technical", "h1_bfcl_upper_4B", "five point eight at four B", "5.8 at 4B"),
    ("results-technical", "h1_bfcl_upper_9B", "three point seven at nine B", "3.7 at 9B"),
    ("results-technical", "h1_9b_sc_est", "eleven point seven points", "11.7 points"),
    ("results-technical", "h1_9b_sc_floor", "sixteen-point noise floor", "16-point noise floor"),
    ("results-technical", "h1_9b_sc_p", "p of point one seven five", "p of 0.175"),
    ("results-technical", "h0_holds", "six of six cells", "6 of 6 cells"),
    ("results-technical", "ret_4b_bfcl_lo", "ninety-six to a hundred and two percent", "96 to 102%"),
    ("results-technical", "ret_4b_Q4_K_M_statecarry", "ninety-one point two", "91.2"),
    ("results-technical", "ret_4b_gs32_statecarry", "eighty-six point two", "86.2"),
    ("results-technical", "ret_4b_gs64_statecarry", "seventy-five point five percent", "75.5%"),
    ("results-technical", "cal_wins", "eight of eight comparisons", "8 of 8 comparisons"),
    ("results-technical", "cal_big_cal", "seventy point six percent", "70.6%"),
    ("results-technical", "cal_big_plain", "thirty-eight point two", "38.2%"),
    ("results-technical", "decode_4B_mlx", "eighty-six tokens a second", "86 tokens a second"),
    ("results-technical", "decode_4B_gguf", "against sixty-nine", "against 69"),
    ("results-technical", "prefill_4B_mlx", "two thousand four hundred and eighty-three", "2,483"),
    ("results-technical", "prefill_4B_gguf", "one thousand five hundred and forty-one", "1,541"),
    ("results-technical", "decode_9B_mlx", "fifty against forty-four", "50 against 44"),
    ("results-technical", "flip_base_lo", "nine point six", "9.6"),
    ("results-technical", "flip_base_hi", "thirteen point one percent", "13.1%"),
    ("results-technical", "flip_q4_lo", "ten point six", "10.6"),
    ("results-technical", "flip_q4_hi", "seventeen point nine percent", "17.9%"),
    ("results-technical", "disk_4b_gguf", "under three gigabytes", "under 3 gigabytes"),
    ("results-technical", "h3_D_2B_gguf", "zero point six five points", "0.65 points"),
    ("results-technical", "h3_lo_2B_gguf", "interval zero point oh two to", "interval 0.02 to"),
    ("results-technical", "h3_hi_2B_gguf", "to one point three five", "to 1.35"),
    ("results-technical", "h3_D_2B_mlx", "zero point nine two for M-L-X", "0.92 for M-L-X"),
    ("results-technical", "h3_lo_2B_mlx", "interval zero point three three", "interval 0.33"),
    ("results-technical", "h3_hi_2B_mlx", "to one point five three", "to 1.53"),
]


# Captions that state a bound rather than the value itself, with the test that keeps them true.
BOUNDS = {"disk_4b_gguf": lambda: est(f"cost/disk_gb/{cfg('4B', 'gguf', 'Q4_K_M')}") < 3
          and est(f"cost/disk_gb/{cfg('4B', 'mlx', '4bit-gs32')}") < 3}


def _digits(s: str) -> str:
    return "".join(ch for ch in s if ch.isdigit() or ch == ".")


def display(film: str) -> list[tuple[str, str]]:
    """The DISPLAY pairs (spoken -> caption) for one film's numbers."""
    return [(spoken, shown) for f, _, spoken, shown in SPOKEN if f == film]


def check() -> int:
    bad = 0
    for key, (shown, how, ids) in N.items():
        if key in INFO:
            continue
        want = EXPECT.get(key)
        flag = "ok " if want == shown else "CHANGED"
        if want != shown:
            bad += 1
        print(f"{flag} {key:28} {shown:<16} {'' if want == shown else f'(scripts say {want}) '}{ids[0]}"
              f"{' +' + str(len(ids) - 1) if len(ids) > 1 else ''}")
    scripts = {}
    for film, key, spoken, caption in SPOKEN:
        text = scripts.setdefault(film, " ".join((HERE / film / "SCRIPT.md").read_text(encoding="utf-8").split()))
        if spoken not in text:
            bad += 1
            print(f"MISSING in {film}/SCRIPT.md: '{spoken}' ({key})")
        if key in BOUNDS:
            if not BOUNDS[key]():
                bad += 1
                print(f"BOUND '{caption}' no longer holds for {key} = {N[key][0]}")
        elif _digits(N[key][0]).split(".")[0] not in _digits(caption):
            bad += 1
            print(f"CAPTION '{caption}' does not carry {key} = {N[key][0]}")
    snap = json.loads(SNAPSHOT.read_text(encoding="utf-8")) if SNAPSHOT.exists() else {}
    for chart, ids in CHART_IDS.items():
        moved = [i for i in ids if _geom(i) != snap.get(i)]
        if moved:
            bad += 1
            print(f"CHART {chart}: {len(moved)} of {len(ids)} claims differ from {SNAPSHOT.name}, e.g. {moved[0]}")
        else:
            print(f"ok  chart {chart:22} {len(ids)} claims")
    sha = hashlib.sha256(CLAIMS.read_bytes()).hexdigest()
    print(f"\nclaims.json sha256 {sha[:12]}… {'= the verified final build' if sha == FINAL_SHA256 else 'is NOT the verified final build'}")
    if sha != FINAL_SHA256:
        bad += 1
    print("all numbers match the final build" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


# ---------------------------------------------------------------- the claims each chart draws (geometry, not text)
def _cells() -> list[tuple[str, str]]:
    return [(s, b) for s in SIZES for b in BENCHES[s]]


CHART_IDS = {
    "forest (RT S6)": [f"H1/{s}/{b}" for s, b in _cells()] + [k for k in C if k.startswith("H0-runtime/")],
    "bpw ruler (RI S5, RT S7)": [f"bpw/{cfg('4B', rt, q)}" for rt, q in
                                 (("mlx", "mxfp4"), ("mlx", "4bit-gs64"), ("mlx", "4bit-gs32"), ("gguf", "Q4_K_M"))],
    "retention (RI S6, RT S8)": [f"retention/{cfg('4B', rt, q)}/{b}" for rt, q in
                                 (("gguf", "Q4_K_M"), ("mlx", "4bit-gs32"), ("mlx", "4bit-gs64")) for b in ("bfcl", "statecarry")],
    "calibration (RI S7, RT S9)": [f"retention/{cfg(s, rt, q)}/{b}" for s in ("2B", "4B") for rt, qs in
                                   (("gguf", ("Q4_K_M", "Q4_K_M-imat")), ("mlx", ("4bit-gs32", "dwq-4bit-gs32")))
                                   for q in qs for b in ("bfcl", "statecarry")],
    "speed (RI S8, RT S10)": [f"cost/{k}_tps/{cfg(s, rt, q)}/bfcl/{m}" for s in ("4B", "9B") for k in ("decode", "prefill")
                              for rt, q in (("mlx", "4bit-gs32"), ("gguf", "Q4_K_M")) for m in ("median", "q25", "q75")],
    "flips (RI S9, RT S11)": sorted(k for k in C if k.startswith("flip_rate_baseline/") and k.endswith("/bfcl/changed"))
    + [f"flip_rate/{cfg(s, rt, q)}/bfcl/changed" for s in SIZES
       for rt, q in (("gguf", "Q4_K_M"), ("mlx", "4bit-gs32"), ("mlx", "4bit-gs64"))],
    "H4 and H5 (RT S12)": [f"H4/{s}" for s in SIZES] + [f"H5/damage/{rt}/{s}" for rt in ("gguf", "mlx") for s in SIZES],
    "H3 (RI S10, RT S13)": ["H3"] + [f"H3/{s}" for s in SIZES] + [f"H3/matched/{s}/{rt}" for s in SIZES for rt in ("gguf", "mlx")]
    + [f"H3/mlx_minus_gguf/{s}" for s in SIZES],
}
SNAPSHOT = HERE / "results-snapshot.json"


def _geom(cid: str) -> list:
    x = C[cid]
    return [x.get("estimate"), x.get("ci"), x.get("floor"), x.get("verdict")]


def snapshot() -> None:
    """Freeze what the charts draw, from the verified build. Run once, after the master says the build is final."""
    data = {i: _geom(i) for ids in CHART_IDS.values() for i in ids}
    SNAPSHOT.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {SNAPSHOT.name}: {len(data)} claims")


# Where each number appears: RI = results-impact, RT = results-technical, S = scene (STORYBOARD.md).
FRAMES = {
    "graded": "RI S2; RT S2", "files": "RI S2", "h1_cells": "RI S4; RT S6", "h1_none": "RI S4; RT S6",
    "h1_verdict": "RT S6", "h0_cells": "RI S4; RT S6", "h0_holds": "RI S4; RT S6", "h1_bfcl_upper_2B": "RT S6",
    "h1_bfcl_upper_4B": "RT S6", "h1_bfcl_upper_9B": "RT S6", "h1_9b_sc_est": "RT S6", "h1_9b_sc_floor": "RT S6",
    "h1_9b_sc_p": "RT S6", "bpw_4b_Q4_K_M": "RI S5; RT S3, S7", "bpw_4b_gs64": "RI S5; RT S7, S14",
    "bpw_4b_gs32": "RI S5, S12; RT S3, S7, S14", "bpw_4b_mxfp4": "RI S5; RT S7", "bpw_4bit_min": "RI S5",
    "bpw_4bit_max": "RI S5", "bpw_matched_gguf_4b": "RT S3", "ret_4b_bfcl_lo": "RI S6; RT S8", "ret_4b_bfcl_hi": "RI S6; RT S8",
    "cal_wins": "RI S7; RT S9", "cal_total": "RI S7; RT S9", "cal_big_cal": "RI S7; RT S9", "cal_big_plain": "RI S7; RT S9",
    "cal_big_cal_round": "RI S7", "cal_big_plain_round": "RI S7", "cal_big_which": "RI S7; RT S9", "cal_big_bpw": "RI S7; RT S9",
    "cal_4b_lo": "RI S11", "cal_4b_hi": "RI S11", "cal_4b_bpw_lo": "RI S11; RT S15", "cal_4b_bpw_hi": "RI S11; RT S15",
    "h2_verdict": "RT S9", "decode_4B_mlx": "RI S8; RT S10", "decode_4B_gguf": "RI S8; RT S10", "prefill_4B_mlx": "RT S10",
    "prefill_4B_gguf": "RT S10", "prefill_gain_4B": "RI S8", "decode_gain_4B": "none yet (spare)",
    "decode_9B_mlx": "RT S10", "decode_9B_gguf": "RT S10", "prefill_9B_mlx": "none yet (spare)",
    "prefill_9B_gguf": "none yet (spare)", "prefill_gain_9B": "none yet (spare)", "decode_gain_9B": "none yet (spare)",
    "disk_4b_mlx": "RI S11; RT S15", "disk_4b_gguf": "RI S11; RT S15", "flip_base_lo": "RI S9; RT S11",
    "flip_base_hi": "RI S9; RT S11", "flip_base_about": "RI S9", "flip_q4_lo": "RI S9; RT S11", "flip_q4_hi": "RI S9; RT S11",
    "h4_verdicts": "RT S12", "h5_verdict": "RT S12", "h5_least": "RT S12",
    "h3_verdict": "RI S10; RT S13", "h3_sizes_supported": "RI S10; RT S13", "h3_fmt_diff_in_noise": "RT S13",
}
for _k in N:
    if _k.startswith("h3_") and _k not in FRAMES:
        FRAMES[_k] = "RT S13" if ("_D_" in _k or "_lo_" in _k or "_hi_" in _k or "_floor_" in _k) else "RI S10; RT S13"
for _k in N:
    if _k.startswith("ret_4b_") and _k not in FRAMES:
        FRAMES[_k] = "RI S6; RT S8"


def register(start: int) -> str:
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\r\n")
    keys = [k for k in N if k not in INFO]
    for i, key in enumerate(keys):
        shown, how, ids = N[key]
        where = FRAMES.get(key, "")
        films = ", ".join(f for f in ("RI", "RT") if f in where) or "none"
        w.writerow([f"C{start + i:03d}", films, where, f"{key}: {how}", shown,
                    "result", "../data/claims.json (final build, sha256 c6802713…, VERIFIED 2026-12-14)", "; ".join(ids[:6]) + (" …" if len(ids) > 6 else ""),
                    "python3 -I results.py check", "verified against the final build", "2026-12-14"])
    return out.getvalue()


if __name__ == "__main__":
    if sys.argv[1:2] == ["snapshot"]:
        snapshot()
    elif sys.argv[1:2] == ["register"]:
        sys.stdout.write(register(int(sys.argv[2]) if len(sys.argv) > 2 else 109))
    else:
        sys.exit(check())
