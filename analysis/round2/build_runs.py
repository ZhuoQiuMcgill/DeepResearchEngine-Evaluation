"""Build analysis/round2/runs.csv: the unblinding key of round 2 with run metrics.

Usage: python analysis/round2/build_runs.py <engine key-round2.csv> <engine repo>

The key maps each round-2 report id to its run. A report that was already graded in
round 1 under another id gets that id in `round1_report_id`. No local paths are written.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
key_path, engine = Path(sys.argv[1]), Path(sys.argv[2])
key = list(csv.DictReader(open(key_path, encoding="utf-8")))
pairs = {r["pair_id"]: r for r in csv.DictReader(open(ROOT / "analysis/round2/pairs.csv", encoding="utf-8"))}
round1 = {r["run_id"]: r["report_id"] for r in csv.DictReader(open(ROOT / "analysis/runs.csv", encoding="utf-8"))}

rows = []
for k in key:
    d = Path(k["run_dir"])
    s = json.loads((d / "summary.json").read_text(encoding="utf-8"))
    events = [json.loads(l) for l in open(d / "events.jsonl", encoding="utf-8")]
    decisions = [e["data"] for e in events if e["type"] == "decision"]
    state = decisions[-1]["strategyState"]
    calls = [c for dec in decisions for c in dec["strategyState"].get("step", {}).get("calls", [])]
    goals = state["goals"]
    open_necessary = sum(1 for g in goals if g["need"] == "necessary" and g["status"] not in ("answered", "exhausted", "moot", "dropped"))
    pair = pairs[k["pair_id"]]
    report = (d / "report.md").read_text(encoding="utf-8")
    rows.append({
        "report_id": k["report_id"],
        "pair_id": k["pair_id"],
        "rubric_id": pair["rubric_id"],
        "position": 1 if pair["report_1"] == k["report_id"] else 2,
        "model": k["model"],
        "pipeline": k["strategy"],
        "arm": k["arm"],
        "researchers_ceiling": k["researchers_budget"],
        "round1_report_id": round1.get(k["run_id"], ""),
        "experiment": d.parent.parent.name,
        "run_id": k["run_id"],
        "commit": k["commit"][:7],
        "stop_kind": state["stop"]["kind"],
        "researchers_used": s["researchersUsed"],
        "researchers_failed": s["results"]["failed"],
        "rounds": s["rounds"],
        "searches": s["searches"],
        "page_reads": s["pageReads"],
        "findings_indexed": len(state["evidence"]),
        "disagreements": len(state["conflicts"]),
        "disagreements_critical": sum(1 for c in state["conflicts"] if c["critical"]),
        "goals": len(goals),
        "necessary_goals_open_at_stop": open_necessary,
        "strategy_replies": len(calls),
        "strategy_replies_rejected": sum(1 for c in calls if not c["accepted"]),
        "largest_strategy_reply_tokens": max(c["outputTokens"] for c in calls),
        "writer_input_tokens": s["usageByRole"]["writer"]["inputTokens"],
        "writer_output_tokens": s["usageByRole"]["writer"]["outputTokens"],
        "report_words": len(report.split()),
        "report_links": s["citationCheck"]["reportUrls"],
        "report_links_unknown": len(s["citationCheck"]["unknownUrls"]),
        "numeric_sentences_checked": s["citationCheck"]["binding"]["checked"],
        "numeric_sentences_flagged": s["citationCheck"]["binding"]["unbound"],
        "cost_usd": s["costUsdEstimate"],
        "duration_s": round(s["durationMs"] / 1000),
        "problems": "; ".join(state.get("problems") or []),
    })

rows.sort(key=lambda r: (r["pair_id"], r["position"]))
out = ROOT / "analysis/round2/runs.csv"
with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print("written", out, len(rows), "rows")
