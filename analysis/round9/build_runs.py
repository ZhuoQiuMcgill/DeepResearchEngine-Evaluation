"""Build analysis/round9/runs.csv: the unblinding key of round 9 with run metrics.

Usage: python analysis/round9/build_runs.py <engine key-round9.csv>

One row per graded report copy (64). `set` is A (EBD against the baseline, both on
gpt-5.6-luna) or B (the baseline on gpt-5.6-luna against the baseline on gpt-6-luna). The
gpt-5.6-luna baseline report of a question is in both sets under two ids. A gpt-6-luna report
is the round-8 run's report; `round8_report_id` is the id it was graded under in round 8.
No local paths are written; `experiment` is the folder under the engine's local/experiments/.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round9"
SETTLED = ("answered", "exhausted", "disputed", "moot")
PLAN_HEADER = "Answer plan for the requested deliverables"
MODEL_ID = {"luna56": "gpt-5.6-luna", "luna": "gpt-6-luna"}


def read_csv(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


pairs = {r["pair_id"]: r for r in read_csv(HERE / "pairs.csv")}
questions = {r["rubric_id"]: r for r in read_csv(ROOT / "analysis" / "round8" / "questions.csv")}
rows = []
for k in read_csv(sys.argv[1]):
    d = Path(k["run_dir"])
    s = json.loads((d / "summary.json").read_text(encoding="utf-8"))
    assert s["status"] == "ok" and not s["code"]["dirty"] and s["profile"] == k["model"] and s["model"] == MODEL_ID[k["model"]], k["report_id"]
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
    position = int(k["position"])
    assert pair[f"report_{position}"] == k["report_id"], k["report_id"]
    # The graded copy is the run's report with one newline added at the end.
    assert report.strip() == (ROOT / "reports" / f"{k['report_id']}.md").read_text(encoding="utf-8").strip(), k["report_id"]
    if k["round8_report_id"]:
        assert k["model"] == "luna" and report.strip() == (ROOT / "reports" / f"{k['round8_report_id']}.md").read_text(encoding="utf-8").strip(), k["report_id"]
    options = (config.get("strategy") or {}).get("options") or {}
    usage = s["usageByRole"]
    rows.append({
        "report_id": k["report_id"],
        "pair_id": k["pair_id"],
        "set": k["set"],
        "rubric_id": pair["rubric_id"],
        "domain": q["domain"],
        "position": position,
        "model": k["model"],
        "model_id": s["model"],
        "pipeline": k["strategy"],
        "experiment": d.parent.parent.name,
        "run_id": k["run_id"],
        "commit": k["commit"][:7],
        "round8_report_id": k["round8_report_id"],
        "stop_reason": s["stopReason"],
        "researchers_ceiling": s["researchersBudget"],
        "baseline_max_per_round": options.get("maxPerRound", ""),
        "researchers_used": s["researchersUsed"],
        "researchers_first_round": len(first_round),
        "researchers_failed": s["results"]["failed"],
        "rounds": s["rounds"],
        "searches": s["searches"],
        "page_reads": s["pageReads"],
        "input_tokens": sum(u.get("inputTokens", 0) for u in usage.values()),
        "output_tokens": sum(u.get("outputTokens", 0) for u in usage.values()),
        "report_words": len(report.split()),
        "report_links": len(re.findall(r"https?://", report)),
        "cost_usd": s["costUsdEstimate"],
        "duration_s": round(s["durationMs"] / 1000),
        "run_diagnostics": len(s.get("diagnostics") or []),
        "ebd_stop_kind": state["stop"]["kind"] if ebd else "",
        "ebd_stop_reason": " ".join(str(state["stop"].get("reason", "")).split()) if ebd else "",
        "ebd_goals": len(goals) if ebd else "",
        "ebd_necessary_goals": len(necessary) if ebd else "",
        "ebd_necessary_goals_exhausted_or_disputed": sum(1 for g in necessary if g["status"] in ("exhausted", "disputed")) if ebd else "",
        "ebd_essential_questions": len(essential) if ebd else "",
        "ebd_essential_questions_unanswered": sum(1 for p in essential if p.get("status") == "assumed") if ebd else "",
        "ebd_answer_plan": (PLAN_HEADER in guidance) if ebd else "",
        "ebd_problems": "; ".join(state.get("problems") or []) if ebd else "",
    })
rows.sort(key=lambda r: (r["pair_id"], r["position"]))
assert len(rows) == 64 and sum(r["set"] == "A" for r in rows) == 32 and sum(r["pipeline"] == "ebd" for r in rows) == 16
with open(HERE / "runs.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print("written", HERE / "runs.csv", len(rows), "rows")
