"""Build analysis/round8/runs.csv: the unblinding key of round 8 with run metrics.

Usage: python analysis/round8/build_runs.py <engine key-round8.csv>

The key maps each round-8 report id to its run (baseline or the EBD of engine commit 1e36265).
No local paths are written; `experiment` is the folder under the engine's local/experiments/.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round8"
# The engine counts a goal as settled when it is answered, exhausted, disputed or moot.
SETTLED = ("answered", "exhausted", "disputed", "moot")
PLAN_HEADER = "Answer plan for the requested deliverables"


def read_csv(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


pairs = {r["pair_id"]: r for r in read_csv(HERE / "pairs.csv")}
questions = {r["rubric_id"]: r for r in read_csv(HERE / "questions.csv")}
rows = []
for k in read_csv(sys.argv[1]):
    d = Path(k["run_dir"])
    s = json.loads((d / "summary.json").read_text(encoding="utf-8"))
    assert k["status"] == "ok" and s["status"] == "ok" and not s["code"]["dirty"], k["report_id"]
    config = json.loads((d / "config.json").read_text(encoding="utf-8"))
    events = [json.loads(line) for line in open(d / "events.jsonl", encoding="utf-8")]
    decisions = [e["data"] for e in events if e["type"] == "decision"]
    ebd = k["strategy"] == "ebd"
    state = decisions[-1]["strategyState"] if ebd else {}
    goals = state.get("goals", [])
    necessary = [g for g in goals if g["need"] == "necessary"]
    map_events = (state.get("map") or {}).get("events") or []
    essential = [p for e in map_events for p in e.get("parts", []) if p.get("priority") == "essential"]
    guidance = (json.loads((d / "synthesis.json").read_text(encoding="utf-8"))["synthesis"].get("guidance") or "") if (d / "synthesis.json").exists() else ""
    first_round = {m.group(1) for f in (d / "results").iterdir() if (m := re.match(r"(r1-b\d+)", f.name))} if (d / "results").exists() else set()
    pair = pairs[k["pair_id"]]
    q = questions[pair["rubric_id"]]
    report = (d / "report.md").read_text(encoding="utf-8")
    assert pair["rubric_id"] == k["task"].upper(), k["report_id"]
    position = 1 if pair["report_1"] == k["report_id"] else 2
    assert position == int(k["position"]) and pair[f"report_{position}"] == k["report_id"], k["report_id"]
    # The graded copy is the run's report with one newline added at the end.
    assert report.strip() == (ROOT / "reports" / f"{k['report_id']}.md").read_text(encoding="utf-8").strip(), k["report_id"]
    options = (config.get("strategy") or {}).get("options") or {}
    usage = s["usageByRole"]
    rows.append({
        "report_id": k["report_id"],
        "pair_id": k["pair_id"],
        "rubric_id": pair["rubric_id"],
        "domain": q["domain"],
        "conceptual_breadth": q["conceptual_breadth"],
        "position": position,
        "model": k["model"],
        "pipeline": k["strategy"],
        "experiment": d.parent.parent.name,
        "run_id": k["run_id"],
        "commit": k["commit"][:7],
        "stop_reason": s["stopReason"],
        "researchers_ceiling": s["researchersBudget"],
        "max_rounds": config.get("maxRounds", ""),
        "baseline_max_per_round": options.get("maxPerRound", ""),
        "researchers_used": s["researchersUsed"],
        "researchers_first_round": len(first_round),
        "researchers_failed": s["results"]["failed"],
        "rounds": s["rounds"],
        "searches": s["searches"],
        "page_reads": s["pageReads"],
        "strategy_calls": (usage.get("strategy") or {}).get("calls", 0),
        "strategy_cost_usd": round((usage.get("strategy") or {}).get("costUsd", 0), 4),
        "writer_output_tokens": usage["writer"]["outputTokens"],
        "report_words": len(report.split()),
        "report_links": len(re.findall(r"https?://", report)),
        "cost_usd": s["costUsdEstimate"],
        "duration_s": round(s["durationMs"] / 1000),
        "run_diagnostics": len(s.get("diagnostics") or []),
        "ebd_stop_kind": state["stop"]["kind"] if ebd else "",
        "ebd_stop_reason": " ".join(str(state["stop"].get("reason", "")).split()) if ebd else "",
        "ebd_goals": len(goals) if ebd else "",
        "ebd_necessary_goals": len(necessary) if ebd else "",
        "ebd_necessary_goals_open_at_stop": sum(1 for g in necessary if g["status"] not in SETTLED) if ebd else "",
        "ebd_necessary_goals_exhausted_or_disputed": sum(1 for g in necessary if g["status"] in ("exhausted", "disputed")) if ebd else "",
        "ebd_plan_parts": len(map_events) if ebd else "",
        "ebd_requirements": sum(1 for e in map_events if e.get("requirement")) if ebd else "",
        "ebd_essential_questions": len(essential) if ebd else "",
        "ebd_essential_questions_unanswered": sum(1 for p in essential if p.get("status") == "assumed") if ebd else "",
        "ebd_answer_plan": (PLAN_HEADER in guidance) if ebd else "",
        "ebd_answer_plan_conclusions": len(re.findall(r"Proposed conclusion", guidance)) if ebd else "",
        "ebd_problems": "; ".join(state.get("problems") or []) if ebd else "",
    })
rows.sort(key=lambda r: (r["pair_id"], r["position"]))
assert len(rows) == 64 and sum(r["pipeline"] == "ebd" for r in rows) == 32
with open(HERE / "runs.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print("written", HERE / "runs.csv", len(rows), "rows")
