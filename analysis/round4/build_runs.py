"""Build analysis/round4/runs.csv: the unblinding key of round 4 with run metrics.

Usage: python analysis/round4/build_runs.py <engine key-round4.csv> [<engine key.csv> <engine key-round3.csv>]

The key maps each round-4 report id to its run. With the keys of rounds 1 and 3 as well, it
also writes analysis/round4/ceiling6_runs.csv: for the runs of those rounds, the two facts
their own tables do not hold for every run (researchers started in the first round, and why
an EBD run stopped). No local paths are written.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round4"
# The engine counts a goal as settled when it is answered, exhausted, disputed or moot.
SETTLED = ("answered", "exhausted", "disputed", "moot")


def read_csv(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("written", path, len(rows), "rows")


def run_facts(k):
    """Facts read from one run's record: its summary, and for EBD the state at its last decision."""
    d = Path(k["run_dir"])
    s = json.loads((d / "summary.json").read_text(encoding="utf-8"))
    assert k["status"] == "ok" and s["status"] == "ok", k["report_id"]
    events = [json.loads(line) for line in open(d / "events.jsonl", encoding="utf-8")]
    decisions = [e["data"] for e in events if e["type"] == "decision"]
    state = decisions[-1]["strategyState"] if k["strategy"] == "ebd" else {}
    goals = state.get("goals", [])
    necessary = [g for g in goals if g["need"] == "necessary"]
    # Researchers started in the first round: the result files are named r<round>-b<n>.
    first_round = {m.group(1) for f in (d / "results").iterdir() if (m := re.match(r"(r1-b\d+)", f.name))}
    return d, s, {
        "researchers_used": s["researchersUsed"],
        "researchers_first_round": len(first_round),
        "researchers_failed": s["results"]["failed"],
        "rounds": s["rounds"],
        "ebd_stop_kind": state["stop"]["kind"] if state else "",
        "ebd_goals": len(goals) if state else "",
        "ebd_necessary_goals": len(necessary) if state else "",
        "ebd_necessary_goals_open_at_stop": sum(1 for g in necessary if g["status"] not in SETTLED) if state else "",
        "ebd_problems": "; ".join(state.get("problems") or []),
    }


pairs = {r["pair_id"]: r for r in read_csv(HERE / "pairs.csv")}
rows = []
for k in read_csv(sys.argv[1]):
    d, s, facts = run_facts(k)
    config = json.loads((d / "config.json").read_text(encoding="utf-8"))
    pair = pairs[k["pair_id"]]
    report = (d / "report.md").read_text(encoding="utf-8")
    assert pair["rubric_id"] == k["task"].upper(), k["report_id"]
    # The graded copy is the run's report with one newline added at the end.
    assert report.strip() == (ROOT / "reports" / f"{k['report_id']}.md").read_text(encoding="utf-8").strip(), k["report_id"]
    options = (config.get("strategy") or {}).get("options") or {}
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
        "max_rounds": config.get("maxRounds", ""),
        "baseline_max_per_round": options.get("maxPerRound", ""),
        "researchers_used": facts["researchers_used"],
        "researchers_first_round": facts["researchers_first_round"],
        "researchers_failed": facts["researchers_failed"],
        "rounds": facts["rounds"],
        "searches": s["searches"],
        "page_reads": s["pageReads"],
        "writer_output_tokens": s["usageByRole"]["writer"]["outputTokens"],
        "report_words": len(report.split()),
        "report_links": len(re.findall(r"https?://", report)),
        "cost_usd": s["costUsdEstimate"],
        "duration_s": round(s["durationMs"] / 1000),
        "ebd_stop_kind": facts["ebd_stop_kind"],
        "ebd_goals": facts["ebd_goals"],
        "ebd_necessary_goals": facts["ebd_necessary_goals"],
        "ebd_necessary_goals_open_at_stop": facts["ebd_necessary_goals_open_at_stop"],
        "ebd_problems": facts["ebd_problems"],
    })
rows.sort(key=lambda r: (r["pair_id"], r["position"]))
write_csv(HERE / "runs.csv", rows)

if len(sys.argv) > 2:
    old = []
    for rnd, path in zip((1, 3), sys.argv[2:4]):
        for k in read_csv(path):
            d, s, facts = run_facts(k)
            assert s["researchersBudget"] == 6, k["report_id"]
            old.append({"round": rnd, "report_id": k["report_id"], "rubric_id": k["task"].upper(), "model": k["model"],
                        "pipeline": k["strategy"], "researchers_ceiling": s["researchersBudget"],
                        **{f: facts[f] for f in ("researchers_used", "researchers_first_round", "rounds", "ebd_stop_kind",
                                                 "ebd_necessary_goals", "ebd_necessary_goals_open_at_stop")}})
    old.sort(key=lambda r: (int(r["rubric_id"][1:]), r["model"], r["pipeline"]))
    write_csv(HERE / "ceiling6_runs.csv", old)
