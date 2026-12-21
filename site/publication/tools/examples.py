"""Copy a few real benchmark items, word for word, from the study's frozen item sets into data/examples.json.

These are inputs and answer keys only (what the agent was asked, which tools it had, what the checker expects).
No model output and no score is read. The report shows them as worked examples.

    python3 site/publication/tools/examples.py
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1] / "data" / "examples.json"
BFCL = REPO / "third_party/gorilla/berkeley-function-call-leaderboard/bfcl_eval/data"
TAU2 = REPO / "third_party/tau2-bench/data/tau2/domains"
SC2 = REPO / "data/statecarry/statecarry-v2.json"

PICKS = {
    "statecarry": "sc2-4k-02",
    "bfcl_call": ("live_multiple", "live_multiple_91-40-1"),
    "bfcl_none": ("irrelevance", "irrelevance_25"),
    "tau2": ("retail", "94"),
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def jsonl(path: Path) -> dict:
    return {json.loads(line)["id"]: json.loads(line) for line in path.read_text().splitlines() if line.strip()}


def in_subset(kind: str, key) -> bool:
    if kind == "bfcl":
        items = json.loads((REPO / "src/samebits/bench/items/bfcl_subset.json").read_text())["items"]
        return any(i["category"] == key[0] and i["id"] == key[1] for i in items)
    items = json.loads((REPO / "src/samebits/bench/items/tau2_subset_60.json").read_text())["items"]
    return any(i["domain"] == key[0] and i["task_id"] == key[1] for i in items)


def tool_brief(f: dict) -> dict:
    params = f.get("parameters", {}).get("properties", {})
    return {"name": f["name"], "description": f.get("description", ""), "params": list(params),
            "required": f.get("parameters", {}).get("required", [])}


def main() -> None:
    out: dict = {"about": "Real items from the study's frozen item sets, copied by tools/examples.py. Inputs and "
                          "answer keys only; no model output.", "sources": {}}

    # StateCarry v2: the whole conversation, and the call the checker expects
    sc = json.loads(SC2.read_text())
    task = next(t for t in sc["tasks"] if t["id"] == PICKS["statecarry"])
    out["statecarry"] = {
        "id": task["id"], "bucket": task["bucket"], "level": task["level"], "scenario": task["scenario"],
        "target": task["target"], "n_events": task["n_events"], "prompt_tokens": task["prompt_tokens"],
        "messages": task["messages"], "expected": task["expected"], "distractors": task.get("distractors", {}),
        "history": task.get("history", {}), "records": task.get("records", []),
        "tools": [tool_brief(t["function"]) for t in sc["tools"][task["scenario"]]],
    }
    out["sources"]["statecarry"] = {"file": "data/statecarry/statecarry-v2.json", "sha256": sha(SC2)}

    # BFCL v4: two single-turn items, one that needs a call and one that needs none
    for key in ("bfcl_call", "bfcl_none"):
        cat, iid = PICKS[key]
        assert in_subset("bfcl", (cat, iid)), f"{iid} is not in the study's BFCL subset"
        src = BFCL / f"BFCL_v4_{cat}.json"
        entry = jsonl(src)[iid]
        answer_file = BFCL / "possible_answer" / f"BFCL_v4_{cat}.json"
        truth = jsonl(answer_file)[iid]["ground_truth"] if answer_file.exists() else []
        out[key] = {"id": iid, "category": cat, "question": entry["question"],
                    "tools": [tool_brief(f) for f in entry["function"]], "ground_truth": truth}
        out["sources"][key] = {"file": f"third_party/gorilla/.../bfcl_eval/data/{src.name}", "sha256": sha(src)}

    # tau2-bench: one retail task, the simulated customer's brief and the actions the checker expects
    dom, tid = PICKS["tau2"]
    assert in_subset("tau2", (dom, tid)), f"{dom}/{tid} is not in the study's tau2 subset"
    src = TAU2 / dom / "tasks.json"
    task = next(t for t in json.loads(src.read_text()) if t["id"] == tid)
    crit = task["evaluation_criteria"]
    out["tau2"] = {"id": f"{dom}/{tid}", "domain": dom, "user": task["user_scenario"]["instructions"],
                   "actions": crit.get("actions") or [], "nl_assertions": bool(crit.get("nl_assertions"))}
    out["sources"]["tau2"] = {"file": f"third_party/tau2-bench/data/tau2/domains/{dom}/tasks.json", "sha256": sha(src)}

    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
