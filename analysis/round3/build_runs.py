"""Build analysis/round3/runs.csv: the unblinding key of round 3 with run metrics.

Usage: python analysis/round3/build_runs.py <engine key-round3.csv>

The key maps each round-3 report id to its run. No local paths are written.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
key = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
pairs = {r["pair_id"]: r for r in csv.DictReader(open(ROOT / "analysis/round3/pairs.csv", encoding="utf-8"))}

rows = []
for k in key:
    d = Path(k["run_dir"])
    s = json.loads((d / "summary.json").read_text(encoding="utf-8"))
    pair = pairs[k["pair_id"]]
    report = (d / "report.md").read_text(encoding="utf-8")
    assert k["status"] == "ok" and s["status"] == "ok", k["report_id"]
    assert pair["rubric_id"] == k["task"].upper(), k["report_id"]
    # The graded copy is the run's report with one newline added at the end.
    assert report.strip() == (ROOT / "reports" / f"{k['report_id']}.md").read_text(encoding="utf-8").strip(), k["report_id"]
    # EBD records why it stopped in its own state; the baseline has no such state.
    events = [json.loads(line) for line in open(d / "events.jsonl", encoding="utf-8")]
    decisions = [e["data"] for e in events if e["type"] == "decision"]
    state = decisions[-1]["strategyState"] if k["strategy"] == "ebd" else {}
    goals = state.get("goals", [])
    open_necessary = sum(1 for g in goals if g["need"] == "necessary" and g["status"] not in ("answered", "exhausted", "moot", "dropped"))
    rows.append({
        "report_id": k["report_id"],
        "pair_id": k["pair_id"],
        "rubric_id": pair["rubric_id"],
        "position": 1 if pair["report_1"] == k["report_id"] else 2,
        "model": k["model"],
        "pipeline": k["strategy"],
        "experiment": d.parent.parent.name,
        "run_id": k["run_id"],
        "commit": k["commit"][:7],
        "stop_reason": s["stopReason"],
        "researchers_ceiling": s["researchersBudget"],
        "researchers_used": s["researchersUsed"],
        "researchers_failed": s["results"]["failed"],
        "rounds": s["rounds"],
        "searches": s["searches"],
        "page_reads": s["pageReads"],
        "writer_output_tokens": s["usageByRole"]["writer"]["outputTokens"],
        "report_words": len(report.split()),
        "report_links": len(re.findall(r"https?://", report)),
        "cost_usd": s["costUsdEstimate"],
        "duration_s": round(s["durationMs"] / 1000),
        "ebd_stop_kind": state["stop"]["kind"] if state else "",
        "ebd_goals": len(goals) if state else "",
        "ebd_necessary_goals_open_at_stop": open_necessary if state else "",
        "ebd_problems": "; ".join(state.get("problems") or []),
    })

rows.sort(key=lambda r: (r["pair_id"], r["position"]))
out = ROOT / "analysis/round3/runs.csv"
with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print("written", out, len(rows), "rows")
