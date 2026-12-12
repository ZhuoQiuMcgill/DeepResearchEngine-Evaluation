"""Build analysis/round5/runs.csv: the unblinding key of round 5 with run metrics.

Usage: python analysis/round5/build_runs.py <engine key-round5.csv>

The key maps each round-5 report id to its run. No local paths are written.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round5"
# The engine counts a goal as settled when it is answered, exhausted, disputed or moot.
SETTLED = ("answered", "exhausted", "disputed", "moot")


def read_csv(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


pairs = {r["pair_id"]: r for r in read_csv(HERE / "pairs.csv")}
questions = {r["rubric_id"]: r for r in read_csv(HERE / "questions.csv")}
rows = []
for k in read_csv(sys.argv[1]):
    d = Path(k["run_dir"])
    s = json.loads((d / "summary.json").read_text(encoding="utf-8"))
    assert k["status"] == "ok" and s["status"] == "ok", k["report_id"]
    config = json.loads((d / "config.json").read_text(encoding="utf-8"))
    events = [json.loads(line) for line in open(d / "events.jsonl", encoding="utf-8")]
    decisions = [e["data"] for e in events if e["type"] == "decision"]
    state = decisions[-1]["strategyState"] if k["strategy"] == "ebd" else {}
    goals = state.get("goals", [])
    necessary = [g for g in goals if g["need"] == "necessary"]
    # Researchers started in the first round: the result files are named r<round>-b<n>.
    first_round = {m.group(1) for f in (d / "results").iterdir() if (m := re.match(r"(r1-b\d+)", f.name))}
    pair = pairs[k["pair_id"]]
    q = questions[pair["rubric_id"]]
    report = (d / "report.md").read_text(encoding="utf-8")
    assert pair["rubric_id"] == k["task"].upper() and q["group"] == k["group"], k["report_id"]
    position = 1 if pair["report_1"] == k["report_id"] else 2
    assert position == int(k["position"]) and pair[f"report_{position}"] == k["report_id"], k["report_id"]
    # The graded copy is the run's report with one newline added at the end.
    assert report.strip() == (ROOT / "reports" / f"{k['report_id']}.md").read_text(encoding="utf-8").strip(), k["report_id"]
    options = (config.get("strategy") or {}).get("options") or {}
    rows.append({
        "report_id": k["report_id"],
        "pair_id": k["pair_id"],
        "rubric_id": pair["rubric_id"],
        "group": q["group"],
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
        "writer_output_tokens": s["usageByRole"]["writer"]["outputTokens"],
        "report_words": len(report.split()),
        "report_links": len(re.findall(r"https?://", report)),
        "cost_usd": s["costUsdEstimate"],
        "duration_s": round(s["durationMs"] / 1000),
        "ebd_stop_kind": state["stop"]["kind"] if state else "",
        "ebd_goals": len(goals) if state else "",
        "ebd_necessary_goals": len(necessary) if state else "",
        "ebd_necessary_goals_open_at_stop": sum(1 for g in necessary if g["status"] not in SETTLED) if state else "",
        "ebd_problems": "; ".join(state.get("problems") or []),
    })
rows.sort(key=lambda r: (r["pair_id"], r["position"]))
with open(HERE / "runs.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print("written", HERE / "runs.csv", len(rows), "rows")
