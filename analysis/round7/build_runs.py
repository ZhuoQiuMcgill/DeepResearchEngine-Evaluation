"""Build analysis/round7/runs.csv and analysis/round7/guidance/: the unblinding key of round 7.

Usage: python analysis/round7/build_runs.py <engine key-round7.csv>

Each round-7 report was written by the harness (engine local/round7/rewrite.ts) from the notes
of a round-6 run: `version` v2 got the V2 writer guidance, v3 got V3's answer plan. The
guidance each writer call received is copied to analysis/round7/guidance/<rubric>-<version>.txt.
No local paths are written.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round7"


def read_csv(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


pairs = {r["pair_id"]: r for r in read_csv(HERE / "pairs.csv")}
questions = {r["rubric_id"]: r for r in read_csv(ROOT / "analysis" / "round5" / "questions.csv")}
(HERE / "guidance").mkdir(exist_ok=True)
rows = []
for k in read_csv(sys.argv[1]):
    f = Path(k["report_file"])
    d, arm = f.parent, k["version"]
    plan = json.loads((d / "plan.json").read_text(encoding="utf-8"))
    w = json.loads((d / f"write-{arm}.json").read_text(encoding="utf-8"))
    pair = pairs[k["pair_id"]]
    q = questions[pair["rubric_id"]]
    report = f.read_text(encoding="utf-8")
    assert pair["rubric_id"] == k["task"].upper() and q["group"] == k["group"], k["report_id"]
    position = 1 if pair["report_1"] == k["report_id"] else 2
    assert position == int(k["position"]) and pair[f"report_{position}"] == k["report_id"], k["report_id"]
    # The graded copy is the written report with one newline added at the end.
    assert report.strip() == (ROOT / "reports" / f"{k['report_id']}.md").read_text(encoding="utf-8").strip(), k["report_id"]
    assert plan["runId"] == k["research_run_id"] == w["runId"] and w["arm"] == arm
    c, p = plan["checks"], plan["plan"]
    assert c["controlGuidanceEqualsSaved"] and c["controlOutlineEqualsSaved"] and c["v3MaterialEqualsControl"] and c["v3OutlineEqualsControl"], k["report_id"]
    guidance = (d / f"guidance-{arm}.txt").read_text(encoding="utf-8")
    assert len(guidance) == w["guidanceChars"], k["report_id"]
    (HERE / "guidance" / f"{pair['rubric_id']}-{arm}.txt").write_text(guidance, encoding="utf-8", newline="\n")
    v3 = arm == "v3"
    rows.append({
        "report_id": k["report_id"],
        "pair_id": k["pair_id"],
        "rubric_id": pair["rubric_id"],
        "group": q["group"],
        "position": position,
        "model": k["model"],
        "version": arm,
        "round6_report_id": k["round6_report_id"],
        "research_run_id": k["research_run_id"],
        "research_commit": k["research_commit"][:7],
        "write_commit": k["write_commit"][:7],
        "run_date": w["today"],
        "writer_attempt": w["attempt"],
        "writer_output_tokens": w["usage"]["outputTokens"],
        "writer_input_tokens": w["usage"]["inputTokens"],
        "writer_cost_usd": round(w["usage"]["costUsd"], 4),
        "writer_duration_s": round(w["durationMs"] / 1000),
        "writer_diagnostics": "; ".join(w["diagnostics"]),
        "report_words": len(report.split()),
        "report_links": len(re.findall(r"https?://", report)),
        "report_unknown_urls": len(w["citationCheck"]["unknownUrls"]),
        "guidance_chars": len(guidance),
        # The answer planner (V3 rows only). The harness ran three planner calls at a time and caught their
        # warnings in one place, so a warning cannot be tied to its run; the two counts below can.
        "plan_present": p["present"] if v3 else "",
        "plan_requirements": p["requirements"] if v3 else "",
        "plan_proposed_conclusions": p["proposedConclusions"] if v3 else "",
        "planner_calls": (p["usage"] or {}).get("calls", 0) if v3 else "",
        "planner_input_tokens": (p["usage"] or {}).get("inputTokens", 0) if v3 else "",
        "planner_output_tokens": (p["usage"] or {}).get("outputTokens", 0) if v3 else "",
        "planner_cost_usd": round((p["usage"] or {}).get("costUsd", 0), 4) if v3 else "",
        "planner_duration_s": round(p["durationMs"] / 1000) if v3 else "",
    })
rows.sort(key=lambda r: (r["pair_id"], r["position"]))
assert len(rows) == 32 and sum(r["version"] == "v3" for r in rows) == 16
with open(HERE / "runs.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print("written", HERE / "runs.csv", len(rows), "rows; guidance files:", len(list((HERE / "guidance").glob("*.txt"))))
