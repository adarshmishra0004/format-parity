"""Copy what each configuration actually answered on a few real items into data/answers.json.

Read-only. For each item it opens the scored seed-0 run of each configuration (the run ids in data/items.parquet),
takes the pass/fail and the checker's labels from results.jsonl, and the model's own parsed calls from the
hash-chained trace. Nothing is scored or counted here: these are records shown as examples, and every statistic on
the site still comes from data/claims.json.

    .venv/bin/python site/publication/tools/answers.py          (needs zstandard and pyarrow, both in .venv)
"""
from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path

import pyarrow.parquet as pq
import zstandard

REPO = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1] / "data" / "answers.json"
SC2 = REPO / "data/statecarry/statecarry-v2.json"

SIZES = {"2B": "qwen35-2b", "4B": "qwen35-4b", "9B": "qwen35-9b"}
REF = {"2B": ("BF16", "bf16"), "4B": ("BF16", "bf16"), "9B": ("Q8_0", "8bit")}


def t1(size: str) -> list[str]:
    m, (g, x) = SIZES[size], REF[size]
    return [f"{m}/gguf/{g}", f"{m}/mlx/{x}", f"{m}/gguf/Q4_K_M", f"{m}/mlx/4bit-gs32", f"{m}/mlx/4bit-gs64"]


# Figure 5's four items (chosen before any result was seen), then two StateCarry items where the matched pair
# disagreed at 4B, picked after the analysis to show what a slip looks like (one each way).
PICKS = [
    {"key": "statecarry", "bench": "statecarry", "item": "sc2-4k-02", "sizes": ["2B", "4B", "9B"]},
    {"key": "bfcl_call", "bench": "bfcl", "item": "live_multiple_91-40-1", "sizes": ["2B", "4B", "9B"]},
    {"key": "bfcl_none", "bench": "bfcl", "item": "irrelevance_25", "sizes": ["2B", "4B", "9B"]},
    {"key": "tau2", "bench": "tau2", "item": "retail/94", "sizes": ["2B", "4B"]},
    {"key": "slip_mlx", "bench": "statecarry", "item": "sc2-4k-20", "sizes": ["4B"], "after": True},
    {"key": "slip_gguf", "bench": "statecarry", "item": "sc2-8k-22", "sizes": ["4B"], "after": True},
]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_ids() -> dict[tuple[str, str], str]:
    rows = pq.read_table(REPO / "data/items.parquet", columns=["run_id", "config_id", "bench", "seed"]).to_pylist()
    return {(r["config_id"], r["bench"]): r["run_id"] for r in rows if r["seed"] == 0}


def results(run: Path) -> dict[str, dict]:
    return {json.loads(l)["item_id"]: json.loads(l) for l in (run / "results.jsonl").read_text().splitlines() if l.strip()}


def trace_events(run: Path, episodes: set[str]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {e: [] for e in episodes}
    with open(run / "trace.jsonl.zst", "rb") as f:
        for line in io.TextIOWrapper(zstandard.ZstdDecompressor().stream_reader(f), encoding="utf-8"):
            if '"episode_id"' not in line:
                continue
            e = json.loads(line)
            if e.get("episode_id") in out:
                out[e["episode_id"]].append(e)
    return out


def clip(s: str | None, n: int) -> str:
    s = (s or "").strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def calls_of(events: list[dict]) -> list[dict]:
    return [{"name": c.get("name"), "arguments": c.get("arguments")} for e in events
            for c in (e.get("parsed") or {}).get("calls") or []]


def main() -> None:
    ids = run_ids()
    sc = {t["id"]: t for t in json.loads(SC2.read_text())["tasks"]}
    want: dict[tuple[str, str], set[str]] = {}
    for p in PICKS:
        for s in p["sizes"]:
            for cfg in t1(s):
                want.setdefault((cfg, p["bench"]), set()).add(p["item"])

    sources, per_run = {}, {}
    for (cfg, bench), items in sorted(want.items()):
        run = REPO / "runs" / ids[(cfg, bench)]
        res = results(run)
        eps = {res[i]["episode_id"] for i in items if i in res}
        per_run[(cfg, bench)] = (res, trace_events(run, eps))
        sources[f"{cfg}|{bench}"] = {"run_id": run.name, "results_sha256": sha(run / "results.jsonl"),
                                     "trace_sha256": sha(run / "trace.jsonl.zst")}

    out: dict = {
        "about": "What each configuration answered on a few real items, copied by tools/answers.py from the scored "
                 "seed-0 runs: pass or fail and the checker's labels from results.jsonl, the model's parsed calls "
                 "from the trace. Records shown as examples; every statistic comes from claims.json.",
        "sources": sources, "items": {},
    }
    for p in PICKS:
        entry: dict = {"bench": p["bench"], "item": p["item"], "chosen_after_results": bool(p.get("after")),
                       "sizes": p["sizes"], "answers": {}}
        if p["bench"] == "statecarry":
            t = sc[p["item"]]
            entry.update({"target": t["target"], "scenario": t["scenario"], "level": t["level"],
                          "bucket": t["bucket"], "prompt_tokens": t["prompt_tokens"], "records": t["records"],
                          "expected": t["expected"], "history": t["history"], "distractors": t.get("distractors", {}),
                          "ask": next(m["content"] for m in reversed(t["messages"]) if m["role"] == "user")})
        for s in p["sizes"]:
            for cfg in t1(s):
                res, tr = per_run[(cfg, p["bench"])]
                r = res.get(p["item"])
                if r is None:
                    entry["answers"][cfg] = None
                    continue
                ev = tr.get(r["episode_id"], [])
                a: dict = {"success": bool(r["success"]), "n_model_calls": r.get("n_model_calls")}
                if p["bench"] == "statecarry":
                    off = r["official"]
                    a["calls"] = off.get("called") or []
                    a["arg_failures"] = off.get("arg_failures") or {}
                    a["content"] = clip((ev[-1].get("parsed") or {}).get("content") if ev else "", 280)
                elif p["bench"] == "bfcl":
                    last = ev[-1] if ev else {}
                    a["calls"] = calls_of(ev)
                    a["content"] = clip((last.get("parsed") or {}).get("content"), 420)
                    a["finish_reason"] = last.get("finish_reason")
                    a["output_tokens"] = (r.get("meta") or {}).get("n_output_tokens")
                else:  # tau2: the agent's own actions, in order, and which expected write actions matched
                    off = r["official"]
                    a["calls"] = calls_of(ev)[:24]
                    a["n_calls"] = len(calls_of(ev))
                    a["checks"] = [{"name": c["action"]["name"], "match": bool(c.get("action_match"))}
                                   for c in off.get("action_checks") or []]
                    a["reward"] = off.get("reward")
                    a["db_match"] = (off.get("db_check") or {}).get("db_match")
                    a["termination"] = (r.get("meta") or {}).get("termination_reason")
                entry["answers"][cfg] = a
        out["items"][p["key"]] = entry

    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUT} ({len(out['items'])} items, {len(sources)} runs)")


if __name__ == "__main__":
    main()
