"""Build analysis/RECORD.md: every round's data in one file. Standard library only.

Usage (from the repository root):
    python analysis/build_record.py            # rebuild RECORD.md from the files in this repository
    python analysis/build_record.py --refresh  # first fetch the pull requests and branch heads again (needs gh and git)

RECORD.md is a consolidated record, written for programs and agents, not for reading. It holds
  A. normalized tables computed here from the raw grade files and the run tables (one formula,
     every round), and an index of each round's official results taken from its summary file;
  B. each round's own files, copied in whole (results, README, run table, pair table).
The hand-written material consists of the round descriptions, the strategy history in
analysis/ebd_evolution.md (section 1.1), the facts in section 2 and the wording of the index.

Checks made on every build (the build fails if one does not hold):
  - every score computed here, in total and per rubric axis, equals the score in the round's own out/report_scores.csv;
  - every graded report copy has a grade for every criterion from every judge that graded its pair;
  - the differences computed here reproduce the official estimates listed in CHECKS.
"""
import ast
import csv
import datetime
import hashlib
import json
import re
import statistics as st
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "analysis"
EXTERNAL = A / "record" / "external.json"
OUT = A / "RECORD.md"
REPO = "ZhuoQiuMcgill/DeepResearchEngine-Evaluation"
VERDICT = {"Satisfied": 1.0, "Partially Satisfied": 0.5, "Not Satisfied": 0.0}
MODEL_LABEL = {"haiku": "Haiku 5.5", "luna": "GPT-6 Luna (gpt-6-luna)", "deepseek": "DeepSeek V4.1 Flash", "luna56": "gpt-5.6-luna", "nano54": "gpt-5.4-nano"}
PROVIDER = {"haiku": "Anthropic", "luna": "OpenAI", "luna56": "OpenAI", "nano54": "OpenAI", "deepseek": "DeepSeek"}

# One entry per round. `what` is the only free text; everything else names files.
ROUNDS = [
    dict(n=1, dir="analysis", runs="analysis/runs.csv", pairs="pairs.csv", base="main",
         judges=[("Fable 5.2", "claude-code-fable"), ("Astra", "codex"), ("Neon", "antigravity"), ("Opus 5.5", "claude-code")],
         primary=["Fable 5.2", "Astra", "Neon"],
         what="EBD against the baseline on Q1-Q6, three models, researcher ceiling 6. Four judges graded; three form the primary mean (Opus 5.5 is a robustness check)."),
    dict(n=2, dir="analysis/round2", base="round2", judges=[("Fable 5.2", "r2-claude-code"), ("Astra", "r2-codex"), ("Neon", "r2-antigravity")],
         primary=["Fable 5.2", "Astra", "Neon"],
         what="EBD with a researcher ceiling of 30 against EBD with ceiling 6 (the round-1 report, graded again), Haiku 5.5, Q2-Q4."),
    dict(n=3, dir="analysis/round3", base="round3", judges=[("Fable 5.2", "r3-claude-code"), ("Astra", "r3-codex"), ("Neon", "r3-antigravity")],
         primary=["Fable 5.2", "Astra", "Neon"],
         what="EBD against the baseline on four more questions (Q7-Q10), three models, ceiling 6; reported together with round 1 as ten questions."),
    dict(n=4, dir="analysis/round4", base="round4", judges=[("Fable 5.2", "r4-claude-code"), ("Astra", "r4-codex"), ("Neon", "r4-antigravity")],
         primary=["Fable 5.2", "Astra", "Neon"],
         what="EBD against the baseline on Q1-Q10 again, with a ceiling of 20 researchers, three models."),
    dict(n=5, dir="analysis/round5", base="round5", judges=[("Fable 5.2", "r5-claude-code"), ("Astra", "r5-codex"), ("Neon", "r5-antigravity")],
         primary=["Fable 5.2", "Astra"],
         what="EBD against the baseline on sixteen new questions (Q11-Q26) in two groups (broad, comparison), Haiku 5.5 and GPT-6 Luna, ceiling 20. First round with claims fixed before grading. Neon graded 16 of the 32 pairs."),
    dict(n=6, dir="analysis/round6", base="round6", judges=[("Fable 5.2", "r6-claude-code"), ("Astra", "r6-codex")], primary=["Fable 5.2", "Astra"],
         what="The EBD of branch codex/ebd-v1-v2 (commit 88ad2b6) against the EBD of main (commit 92f037b; the round-5 reports, graded again), Haiku 5.5, Q11-Q26."),
    dict(n=7, dir="analysis/round7", base="round7", judges=[("Fable 5.2", "r7-claude-code"), ("Astra", "r7-codex")], primary=["Fable 5.2", "Astra"],
         what="V3's answer plan against the V2 writer input: the round-6 research notes written again twice by the writer of commit 1e36265, Haiku 5.5, Q11-Q26."),
    dict(n=8, dir="analysis/round8", base="round8", judges=[("Fable 5.2", "r8-claude-code"), ("Astra", "r8-codex")], primary=["Fable 5.2", "Astra"],
         what="The EBD of commit 1e36265 (V1 to V3) against the baseline on sixteen unused questions (Q27-Q42), Haiku 5.5 and GPT-6 Luna."),
    dict(n=9, dir="analysis/round9", base="round9", judges=[("Fable 5.2", "r9-claude-code"), ("Astra", "r9-codex")], primary=["Fable 5.2", "Astra"],
         what="Set A: EBD against the baseline on gpt-5.6-luna. Set B (premise): the baseline on gpt-5.6-luna against the baseline on gpt-6-luna (round-8 reports, graded again). Q27-Q42."),
    dict(n=10, dir="analysis/round10", base="round10", judges=[("Fable 5.2", "r10-claude-code"), ("Astra", "r10-codex")], primary=["Fable 5.2", "Astra"],
         what="Premise check: the baseline on gpt-5.4-nano against the baseline on gpt-6-luna (round-8 reports, graded again). Q27-Q42."),
    dict(n=11, dir="analysis/round11", base="round11", judges=[("Fable 5.2", "r11-claude-code"), ("Astra", "r11-codex")], primary=["Fable 5.2", "Astra"],
         what="EBD against the baseline on gpt-5.4-nano (the baseline reports are round 10's, graded again). Q27-Q42."),
]
ALL_JUDGES = ["Fable 5.2", "Astra", "Neon", "Opus 5.5"]
# The commit of each round's package as the judges cloned it (recorded before their grades were merged into the branch).
PACKAGE_COMMIT = {"main": "62623ee", "round2": "46316f9", "round3": "84dcd02", "round4": "ca907b9", "round5": "86ab181", "round6": "e8745dd",
                  "round7": "abc9e93", "round8": "1d2f450", "round9": "6d4e138", "round10": "f21c698", "round11": "8975266"}
# Official estimates (fractions of 1) that the differences computed here must reproduce: (round, group, value).
CHECKS = [(1, "haiku+luna", 0.0662), (1, "deepseek", 0.0216), (3, "haiku+luna", -0.0397), (4, "haiku+luna", -0.0122), (4, "deepseek", 0.0054),
          (5, "broad", 0.0035), (5, "comparison", -0.0549), (6, "all", 0.0571), (7, "all", 0.0001), (8, "haiku", 0.0342), (8, "luna", -0.0014),
          (9, "A", 0.0271), (9, "B", 0.0881), (10, "all", -0.0535), (11, "all", 0.0211)]


def read_csv(rel):
    return list(csv.DictReader(open(ROOT / rel, encoding="utf-8")))


def read_text(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def load_json(rel):
    return json.load(open(ROOT / rel, encoding="utf-8"))


def refresh_external():
    run = lambda *cmd: subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=True).stdout
    prs = json.loads(run("gh", "pr", "list", "--repo", REPO, "--state", "all", "--limit", "200", "--json", "number,title,state,headRefName,baseRefName,createdAt,mergedAt"))
    run("git", "fetch", "-q", "origin")
    branches = []
    for b in ["main"] + [f"round{i}" for i in range(2, 12)] + ["analysis"]:
        at = PACKAGE_COMMIT.get(b, f"origin/{b}")
        assert b not in PACKAGE_COMMIT or subprocess.run(["git", "merge-base", "--is-ancestor", at, f"origin/{b}"], cwd=ROOT).returncode == 0, b
        blob = lambda path: subprocess.run(["git", "show", f"{at}:{path}"], cwd=ROOT, capture_output=True, check=True).stdout
        folders = run("git", "ls-tree", "--name-only", f"origin/{b}", "judgments/").split()
        branches.append({"branch": b, "head": run("git", "rev-parse", "--short", f"origin/{b}").strip(), "commits": int(run("git", "rev-list", "--count", f"origin/{b}")),
                         "package_commit": PACKAGE_COMMIT.get(b, ""), "grade_folders_at_head": len([f for f in folders if not f.endswith(".gitkeep")]),
                         "rules_sha256": hashlib.sha256(blob("RULES.md")).hexdigest(), "validator_sha256": hashlib.sha256(blob("tools/validate.py")).hexdigest(),
                         "pairs": len(blob("pairs.csv").decode("utf-8").strip().splitlines()) - 1})
    EXTERNAL.parent.mkdir(exist_ok=True)
    data = {"fetched_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "repository": REPO,
            "pull_requests": sorted(({"number": p["number"], "title": p["title"], "state": p["state"], "head": p["headRefName"], "base": p["baseRefName"],
                                      "created_utc": p["createdAt"], "merged_utc": p["mergedAt"]} for p in prs), key=lambda p: p["number"]),
            "branches": branches}
    EXTERNAL.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8", newline="\n")


RUBRIC = {}


def rubric(q):
    if q not in RUBRIC:
        RUBRIC[q] = load_json(f"rubrics/{q}.json")["criteria"]
    return RUBRIC[q]


def load_grades(folder):
    g, lines = {}, 0
    for f in sorted((ROOT / "judgments" / folder).glob("P*.jsonl")):
        for line in open(f, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                assert VERDICT[r["verdict"]] == float(r["score"]), (folder, f.name)
                g[(r["report_id"], r["criterion_index"])] = float(r["score"])
                lines += 1
    return g, lines, len(list((ROOT / "judgments" / folder).glob("P*.jsonl")))


AXES = [("explicit", "Explicit Criteria"), ("implicit", "Implicit Criteria"), ("synthesis", "Synthesis of Information"), ("instruction", "Instruction Following"),
        ("communication", "Communication Quality"), ("references", "References & Citation Quality")]


def score(g, rid, q, axis=None):
    """sum(weight * verdict) / sum(positive weights), over the rubric or over one axis of it.
    None if this judge did not grade the report, or the axis has no criterion with a positive weight."""
    crit = [c for c in rubric(q) if axis is None or c["axis"] == axis]
    if not sum(c["weight"] for c in crit if c["weight"] > 0):
        return None
    have = [(rid, c["index"]) in g for c in crit]
    if not any(have):
        return None
    assert all(have), f"incomplete grades for {rid}"
    return sum(c["weight"] * g[(rid, c["index"])] for c in crit) / sum(c["weight"] for c in crit if c["weight"] > 0)


def normalize(n, r):
    """One run-table row -> the common columns. `treatment` marks the report whose effect the round measures."""
    d = dict(round=n, report_id=r["report_id"], pair_id=r["pair_id"], position=int(r["position"]), rubric_id=r["rubric_id"], model=r["model"],
             pipeline=r.get("pipeline", "ebd"), variant="", group="", earlier_report_id="", run_id=r.get("run_id", ""), commit=r.get("commit", ""))
    if n in (1, 3, 4):
        d["variant"] = "ceiling " + (r.get("researchers_ceiling") or "6")
    if n == 2:
        d.update(variant="ceiling " + r["researchers_ceiling"], earlier_report_id=r["round1_report_id"], treatment=r["researchers_ceiling"] == "30",
                 comparison="EBD ceiling 30 - EBD ceiling 6")
    elif n in (1, 3, 4, 5, 8, 11):
        d.update(treatment=r["pipeline"] == "ebd", comparison="EBD - baseline")
        if n == 5:
            d.update(variant="ceiling " + r["researchers_ceiling"], group=r["group"])
        if n == 11:
            d["earlier_report_id"] = r["round10_report_id"]
    elif n == 6:
        d.update(variant="EBD version " + r["version"], group=r["group"], earlier_report_id=r["round5_report_id"], treatment=r["version"] == "new",
                 comparison="new EBD (88ad2b6) - old EBD (92f037b)")
    elif n == 7:
        d.update(variant="writer input " + r["version"], group=r["group"], earlier_report_id=r["round6_report_id"], treatment=r["version"] == "v3",
                 comparison="V3 answer plan - V2 writer input", run_id=r["research_run_id"], commit=f"research {r['research_commit']}; writing {r['write_commit']}")
    elif n == 9:
        d.update(group=r["set"], earlier_report_id=r["round8_report_id"])
        if r["set"] == "A":
            d.update(treatment=r["pipeline"] == "ebd", comparison="EBD - baseline")
        else:
            d.update(treatment=r["model"] == "luna56", comparison="baseline on gpt-5.6-luna - baseline on gpt-6-luna")
    elif n == 10:
        d.update(earlier_report_id=r["round8_report_id"], treatment=r["model"] == "nano54", comparison="baseline on gpt-5.4-nano - baseline on gpt-6-luna")
    return d


def fmt(x, digits=4):
    return "" if x is None else f"{x:.{digits}f}"


def pts(x):
    return "" if x is None else f"{100 * x:+.2f}"


def pc(x):
    return "" if x is None else f"{100 * x:.2f}"


def compact(v):
    """Round every float inside a JSON-like value to four decimals."""
    if isinstance(v, float):
        return round(v, 4)
    if isinstance(v, list):
        return [compact(x) for x in v]
    if isinstance(v, dict):
        return {k: compact(x) for k, x in v.items()}
    return v


def csv_block(header, rows):
    out = ["```csv", ",".join(header)]
    for r in rows:
        out.append(",".join('"' + str(v).replace('"', '""') + '"' if any(ch in str(v) for ch in ',"\n') else str(v) for v in r))
    return out + ["```"]


def file_block(rel):
    data = (ROOT / rel).read_bytes()
    text = data.decode("utf-8").replace("\r\n", "\n").rstrip("\n")
    assert not re.search(r"^~~~~", text, re.M), rel
    return [f"BEGIN FILE {rel} (bytes {len(data)}, sha256 {hashlib.sha256(data).hexdigest()[:16]})", "~~~~", text, "~~~~", f"END FILE {rel}", ""]


def main():
    if "--refresh" in sys.argv:
        refresh_external()
    ext = load_json("analysis/record/external.json")
    for R in ROUNDS:
        R.setdefault("runs", R["dir"] + "/runs.csv")
        R.setdefault("pairs", R["dir"] + "/pairs.csv")
        R["results"] = R["dir"] + "/results.md"
        R["readme"] = R["dir"] + "/README.md" if R["n"] >= 6 else None
        R["summary"] = ("analysis/out/summary.json" if R["n"] == 1 else R["dir"] + "/out/summary.json") if R["n"] != 2 else None
        R["title"] = read_text(R["results"]).splitlines()[0].lstrip("# ").strip()
        R["grades"] = {label: load_grades(folder) for label, folder in R["judges"]}

    # ---------- A. normalized data ----------
    reports, pairs, seen_runs = [], [], set()
    for R in ROUNDS:
        n = R["n"]
        rows = [normalize(n, r) | {"raw": r} for r in read_csv(R["runs"])]
        byid = {r["report_id"]: r for r in rows}
        official, official_axis = {}, {}
        if n != 2:
            for x in read_csv(("analysis" if n == 1 else R["dir"]) + "/out/report_scores.csv"):
                if n == 3 and x["round"] != "3":
                    continue
                label = {"claude-code": "Opus 5.5", "claude-code-fable": "Fable 5.2", "codex": "Astra", "antigravity": "Neon"}.get(x["judge"], x["judge"])
                official[(x["report_id"], label)] = float(x["total"])
                official_axis[(x["report_id"], label)] = x
        for r in rows:
            r["scores"] = {label: score(R["grades"][label][0], r["report_id"], r["rubric_id"]) for label, _ in R["judges"]}
            assert all(r["scores"][j] is not None for j in R["primary"]), (n, r["report_id"])
            r["primary"] = st.mean(r["scores"][j] for j in R["primary"])
            r["axes"] = {}
            for short, axis in AXES:
                per_judge = {label: score(R["grades"][label][0], r["report_id"], r["rubric_id"], axis) for label, _ in R["judges"] if r["scores"][label] is not None}
                for label, x in per_judge.items():
                    if (r["report_id"], label) in official_axis:
                        want = official_axis[(r["report_id"], label)][axis]
                        assert (x is None and want == "") or abs(float(want) - x) < 6e-5, (n, r["report_id"], label, axis, x, want)
                r["axes"][short] = None if per_judge[R["primary"][0]] is None else st.mean(per_judge[j] for j in R["primary"])
            for label, s in r["scores"].items():
                if s is not None and official:
                    assert abs(official[(r["report_id"], label)] - s) < 6e-5, (n, r["report_id"], label, s, official[(r["report_id"], label)])
            raw = r["raw"]
            run_key = raw.get("run_id") or (raw["research_run_id"] + "|" + raw["version"])
            r["first_graded_here"] = run_key not in seen_runs
            r["cost"] = float(raw["cost_usd"]) if raw.get("cost_usd") else (float(raw["writer_cost_usd"]) + float(raw["planner_cost_usd"] or 0)) if n == 7 else None
        for r in rows:
            raw = r["raw"]
            seen_runs.add(raw.get("run_id") or (raw["research_run_id"] + "|" + raw["version"]))
        reports += rows
        plist = read_csv(R["pairs"])
        assert len(plist) * 2 == len(rows), n
        for p in plist:
            a, b = byid[p["report_1"]], byid[p["report_2"]]
            assert a["position"] == 1 and b["position"] == 2 and a["pair_id"] == b["pair_id"] == p["pair_id"] and a["rubric_id"] == b["rubric_id"] == p["rubric_id"], (n, p)
            t, c = (a, b) if a["treatment"] else (b, a)
            assert t["treatment"] and not c["treatment"], (n, p["pair_id"])
            judges = [j for j, _ in R["judges"] if t["scores"][j] is not None and c["scores"][j] is not None]
            pairs.append(dict(round=n, pair_id=p["pair_id"], rubric_id=p["rubric_id"], comparison=t["comparison"], group=t["group"],
                              model=t["model"] if t["model"] == c["model"] else f"{t['model']} vs {c['model']}", t=t, c=c, judges=judges,
                              diff={j: t["scores"][j] - c["scores"][j] for j in judges}, primary=t["primary"] - c["primary"]))
    for R in ROUNDS:
        R["reports"] = [r for r in reports if r["round"] == R["n"]]
        R["pairlist"] = [p for p in pairs if p["round"] == R["n"]]

    def cell_groups(R):
        """Groups of pairs whose mean difference is reported: (label, pairs)."""
        P, n = R["pairlist"], R["n"]
        if len({p["comparison"] for p in P}) > 1:  # round 9: two sets that measure different things
            return [(x, [p for p in P if p["group"] == x]) for x in sorted({p["group"] for p in P})]
        g = [("all", P)]
        models = sorted({p["model"] for p in P})
        if len(models) > 1:
            g += [(m, [p for p in P if p["model"] == m]) for m in models]
        if n in (1, 3, 4):
            g.append(("haiku+luna", [p for p in P if p["model"] in ("haiku", "luna")]))
        groups = sorted({p["group"] for p in P if p["group"]})
        if len(groups) > 1:
            g += [(x, [p for p in P if p["group"] == x]) for x in groups]
            if len(models) > 1:
                g += [(f"{x} | {m}", [p for p in P if p["group"] == x and p["model"] == m]) for x in groups for m in models]
        return [(label, ps) for label, ps in g if ps]

    cells = []
    for R in ROUNDS:
        for label, ps in cell_groups(R):
            d = [p["primary"] for p in ps]
            cells.append(dict(round=R["n"], group=label, comparison=" / ".join(sorted({p["comparison"] for p in ps})), pairs=len(ps), questions=len({p["rubric_id"] for p in ps}),
                              t=st.mean(p["t"]["primary"] for p in ps), c=st.mean(p["c"]["primary"] for p in ps), diff=st.mean(d),
                              sd=st.stdev(d) if len(d) > 1 else None, hi=sum(x > 0 for x in d), lo=sum(x < 0 for x in d),
                              by_judge={j: st.mean(p["diff"][j] for p in ps if j in p["diff"]) if any(j in p["diff"] for p in ps) else None for j in ALL_JUDGES},
                              judge_pairs={j: sum(j in p["diff"] for p in ps) for j in ALL_JUDGES}))
    for n, group, value in CHECKS:
        got = next(c["diff"] for c in cells if c["round"] == n and c["group"] == group)
        assert abs(got - value) < 6e-5, (n, group, got, value)

    # ---------- official results index ----------
    index = []

    def add(n, key, statement, fixed, est, ci=None, n_units="", hi="", lo="", verdict="", source="", t=None, c=None, note=""):
        kind = "reported" if not fixed else "premise" if statement.startswith("Premise") else "check" if statement.startswith("Check") else "claim"
        index.append([n, key, statement, kind, n_units, pc(t), pc(c), pts(est), pts(ci[0]) if ci else "", pts(ci[1]) if ci else "", hi, lo, verdict, note, source])

    s = load_json("analysis/out/summary.json")
    for row in s["summary_rows"]:
        add(1, f"{row[0]} | {row[1]}", f"EBD - baseline, Q1-Q6, ceiling 6: {row[0]}; judges: {row[1]}", False, row[5], row[6], f"{row[2]} pairs", row[7], row[8],
            source="analysis/out/summary.json summary_rows", t=row[3], c=row[4], note=f"sign test p {row[9]:.4f}")
    sc = read_csv("analysis/round2/out/scores.csv")
    add(2, "ceiling 30 - ceiling 6", "EBD ceiling 30 - EBD ceiling 6 (both graded in round 2), Haiku 5.5, Q2-Q4, mean of three judges", False,
        st.mean(float(x["ebd30_minus_ebd6"]) for x in sc), None, "3 pairs", source="analysis/round2/out/scores.csv ebd30_minus_ebd6",
        t=st.mean(float(x["ebd30_round2"]) for x in sc), c=st.mean(float(x["ebd6_round2"]) for x in sc), note="three pairs; no interval computed")
    add(2, "same report graded twice", "EBD ceiling 6: round-2 score - round-1 score of the same report", False, st.mean(float(x["ebd6_round2_minus_round1"]) for x in sc), None,
        "3 reports", source="analysis/round2/out/scores.csv ebd6_round2_minus_round1")
    s = load_json("analysis/round3/out/summary.json")
    for k, v in s["summary"].items():
        if not k.startswith("Round 1"):
            add(3, k, f"EBD - baseline, ceiling 6: {k}", False, v["diff"], v["ci"], f"{v['n']} pairs", v["hi"], v["lo"], source="analysis/round3/out/summary.json summary",
                t=v["ebd"], c=v["base"], note=f"interval over questions [{pts(v['ci_q'][0])}, {pts(v['ci_q'][1])}]")
    s = load_json("analysis/round4/out/summary.json")
    for k, v in s["summary"].items():
        if k.startswith("20"):
            add(4, k, f"EBD - baseline, Q1-Q10, ceiling {k}", False, v["diff"], v["ci"], f"{v['n']} pairs", v["hi"], v["lo"], source="analysis/round4/out/summary.json summary",
                t=v["ebd"], c=v["base"], note=f"interval over questions [{pts(v['ci_q'][0])}, {pts(v['ci_q'][1])}]")
    for k, v in s["pipeline_change_6_to_20"].items():
        add(4, "ceiling 20 - ceiling 6 | " + k, f"Score at ceiling 20 - score at ceiling 6 (two grading sessions): {k}", False, v["change"], v["ci"], "", v["hi"], v["lo"],
            source="analysis/round4/out/summary.json pipeline_change_6_to_20", t=v["at20"], c=v["at6"])
    s = load_json("analysis/round5/out/summary.json")
    add(5, "claim_1", "Claim 1: on broad questions EBD scores higher than the baseline", True, s["claims"]["claim_1"]["diff"], s["claims"]["claim_1"]["interval"],
        f"{s['summary']['broad']['questions']} questions", s["summary"]["broad"]["hi"], s["summary"]["broad"]["lo"], s["claims"]["claim_1"]["verdict"], "analysis/round5/out/summary.json claims",
        t=s["summary"]["broad"]["ebd"], c=s["summary"]["broad"]["base"])
    add(5, "claim_2", "Claim 2: EBD's margin is larger on broad questions than on comparison questions (broad - comparison)", True, s["claims"]["claim_2"]["contrast"],
        s["claims"]["claim_2"]["interval"], "", "", "", s["claims"]["claim_2"]["verdict"], "analysis/round5/out/summary.json claims")
    for k in ("comparison", "all"):
        v = s["summary"][k]
        add(5, k, f"EBD - baseline, {k} ({v['questions']} questions)", False, v["diff"], v["ci"], f"{v['n']} pairs", v["hi"], v["lo"], source="analysis/round5/out/summary.json summary",
            t=v["ebd"], c=v["base"], note=f"interval over questions [{pts(v['ci_q'][0])}, {pts(v['ci_q'][1])}]")
    s = load_json("analysis/round6/out/summary.json")
    add(6, "claim", "Claim: the new EBD (88ad2b6) scores higher than the old EBD (92f037b), all 16 pairs", True, s["claim"]["diff"], s["claim"]["interval"], "16 pairs",
        s["all"]["hi"], s["all"]["lo"], s["claim"]["verdict"], "analysis/round6/out/summary.json claim")
    v = s["without_pairs_the_old_ebd_declined"]
    add(6, "without declined", "Check fixed with the claim: new EBD - old EBD without the two pairs in which the old EBD declined the request (if only the full set clears zero, the gain is refusing less, not researching better)", True, v["diff"], v["ci"], f"{v['n']} pairs", v["hi"], v["lo"], v["verdict"],
        "analysis/round6/out/summary.json without_pairs_the_old_ebd_declined")
    for k, text in [("new_minus_baseline", "New EBD - baseline (indirect: baseline scores of round 5)"), ("new_minus_baseline_without_declined", "New EBD - baseline without the declined pairs (indirect)"),
                    ("old_minus_baseline_round5", "Old EBD - baseline, round-5 grades, same questions"), ("old_minus_baseline_round5_without_declined", "Old EBD - baseline, round-5 grades, without the declined pairs")]:
        v = s[k]
        add(6, k, text, False, v["diff"], v["ci"], f"{v['n']} pairs", v["hi"], v["lo"], source=f"analysis/round6/out/summary.json {k}")
    s = load_json("analysis/round7/out/summary.json")
    add(7, "claim", "Claim: reports written with V3's answer plan score higher than reports written from the V2 writer input (same notes)", True, s["claim"]["diff"], s["claim"]["interval"],
        "16 pairs", s["plain"]["hi"], s["plain"]["lo"], s["claim"]["verdict"], "analysis/round7/out/summary.json claim")
    for k, text in [("v3_minus_baseline_equal_places", "V3 report - baseline (indirect: baseline scores of round 5)"), ("v2_minus_baseline_equal_places", "V2 report - baseline (indirect)")]:
        add(7, k, text, False, s[k]["diff"], s[k]["ci"], "16 pairs", source=f"analysis/round7/out/summary.json {k}")
    s = load_json("analysis/round8/out/summary.json")
    v = s["claim"]
    add(8, "claim", "Claim: the EBD of 1e36265 scores higher than the baseline (per question, mean of the two models)", True, v["diff"], v["ci"], f"{v['n']} questions", v["hi"], v["lo"], v["verdict"],
        "analysis/round8/out/summary.json claim")
    for m in ("haiku", "luna"):
        add(8, m, f"EBD - baseline on {MODEL_LABEL[m]}", False, s["by_model"][m]["diff"], s["by_model"][m]["ci"], "16 pairs", source="analysis/round8/out/summary.json by_model")
    s = load_json("analysis/round9/out/summary.json")
    add(9, "premise", "Premise: gpt-5.6-luna is the weaker model (baseline on gpt-5.6-luna - baseline on gpt-6-luna; weaker means below zero)", True, s["premise"]["diff"], s["premise"]["ci"],
        "16 pairs", s["premise"]["hi"], s["premise"]["lo"], s["premise"]["verdict"], "analysis/round9/out/summary.json premise", note="the difference is in the opposite direction: gpt-5.6-luna scores higher")
    add(9, "claim1", "Claim 1: on gpt-5.6-luna EBD scores higher than the baseline", True, s["claim1"]["diff"], s["claim1"]["ci"], "16 pairs", s["claim1"]["hi"], s["claim1"]["lo"], s["claim1"]["verdict"],
        "analysis/round9/out/summary.json claim1")
    add(9, "claim2", "Claim 2: EBD's margin on gpt-5.6-luna is larger than on gpt-6-luna in round 8", True, s["claim2"]["diff"], s["claim2"]["ci"], "16 questions", s["claim2"]["hi"], s["claim2"]["lo"],
        s["claim2"]["verdict"], "analysis/round9/out/summary.json claim2")
    s = load_json("analysis/round10/out/summary.json")
    add(10, "premise", "Premise: gpt-5.4-nano is the weaker model (baseline on gpt-5.4-nano - baseline on gpt-6-luna; weaker means below zero)", True, s["premise"]["diff"], s["premise"]["ci"],
        "16 pairs", s["premise"]["hi"], s["premise"]["lo"], s["premise"]["verdict"], "analysis/round10/out/summary.json premise")
    s = load_json("analysis/round11/out/summary.json")
    add(11, "claim1", "Claim 1: on gpt-5.4-nano EBD scores higher than the baseline", True, s["claim1"]["diff"], s["claim1"]["ci"], "16 pairs", s["claim1"]["hi"], s["claim1"]["lo"], s["claim1"]["verdict"],
        "analysis/round11/out/summary.json claim1")
    add(11, "claim2", "Claim 2: EBD's margin on gpt-5.4-nano is larger than on gpt-6-luna in round 8", True, s["claim2"]["diff"], s["claim2"]["ci"], "16 questions", s["claim2"]["hi"], s["claim2"]["lo"],
        s["claim2"]["verdict"], "analysis/round11/out/summary.json claim2")

    # ---------- write ----------
    md = []
    w = md.append
    built = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    w("# RECORD: all data of the EBD against baseline evaluation, rounds 1 to 11")
    w("")
    w(f"Built {built} by `analysis/build_record.py` from the files of this repository (branches `main` and `analysis` hold the same commit). A consolidated record for programs and agents; "
      "it is not written to be read through. To rebuild: `python analysis/build_record.py`.")
    w("")
    w("## 0. Conventions")
    w("")
    w("- Score of a report by one judge = sum(weight x verdict) / sum(positive weights) over the rubric's criteria; verdict is 1 (Satisfied), 0.5 (Partially Satisfied), 0 (Not Satisfied). "
      "A criterion with a negative weight describes a failure; a satisfied one subtracts.")
    w("- `primary` score of a report = mean over the round's primary judges (rounds 1-4: Fable 5.2, Astra, Neon; rounds 5-11: Fable 5.2, Astra).")
    w("- In the csv tables of section A scores are fractions of 1 with four decimals. In the index (section 4) and the group table (section 5) scores are percentages and "
      "differences are percentage points. Intervals are 95%.")
    w("- A pair is two reports on one question graded blind in one session by each judge. `treatment` is the report whose effect the round measures; `diff` = treatment - control.")
    w("- A report copy is one graded file `reports/<report_id>.md`. The same report text graded again in a later round has a new id; `earlier_report_id` is the id it had before.")
    w("- Section A is computed here from `judgments/` and the run tables with one formula. Section 4 holds each round's official numbers, copied from its summary file; "
      "where both give a number for the same thing they agree (checked at build time for every report score and for the estimates listed in CHECKS in the script).")
    w("- Section B holds each round's own files, whole and unchanged, between `BEGIN FILE` and `END FILE` lines.")
    w("- Not in this file: the verdict and reasoning for each criterion (`judgments/<folder>/<pair_id>.jsonl`), the mean verdict per criterion (`analysis/round*/out/criteria.csv`), "
      "each judge's score per rubric axis (`analysis/**/out/report_scores.csv`), the reports (`reports/`), the rubrics (`rubrics/`).")
    w("")
    w("## 1. Rounds")
    w("")
    prs = ext["pull_requests"]
    hdr = ["round", "what", "run_dates_utc", "questions", "models", "engine_commits", "report_copies", "first_graded_here", "pairs", "judges(pairs graded)", "gradings",
           "package_branch", "package_commit", "pull_requests", "record"]
    rows = []
    for R in ROUNDS:
        rep = R["reports"]
        qn = sorted({int(r["rubric_id"][1:]) for r in rep})
        dates = sorted({(r["raw"].get("run_id") or r["raw"].get("research_run_id"))[:8] for r in rep if r["first_graded_here"]} | ({r["raw"]["run_date"].replace("-", "") for r in rep} if R["n"] == 7 else set()))
        br = next(b for b in ext["branches"] if b["branch"] == R["base"])
        rows.append([R["n"], R["what"], f"{dates[0]}..{dates[-1]}" if dates else "", f"Q{qn[0]}-Q{qn[-1]} ({len(qn)})", " ".join(sorted({r["model"] for r in rep})),
                     " ".join(sorted({c for r in rep for c in re.findall(r"[0-9a-f]{7}", r["commit"])})), len(rep), sum(r["first_graded_here"] for r in rep), len(R["pairlist"]),
                     " ".join(f"{label}({R['grades'][label][2]})" for label, _ in R["judges"]), sum(R["grades"][label][1] for label, _ in R["judges"]),
                     R["base"], br["package_commit"], " ".join(f"#{p['number']}({p['head']};{p['state']})" for p in prs if p["base"] == R["base"]), R["dir"] + "/"])
    md.extend(csv_block(hdr, rows))
    w("")
    w(f"Pull requests as fetched {ext['fetched_utc']} from github.com/{ext['repository']}. `package_commit` is the commit of the round's package as its judges cloned it. `run_dates_utc` are the dates in the ids of the runs first graded in that round "
      "(round 7: the dates of the writing). `first_graded_here` counts report copies whose run was not graded in an earlier round.")
    w("")
    w("Titles of the rounds' result files:")
    w("")
    for R in ROUNDS:
        w(f"- Round {R['n']}: {R['title']}")
    w("")
    md.extend(read_text("analysis/ebd_evolution.md").strip().splitlines())
    w("")
    w("## 2. Facts that no file in this repository holds")
    w("")
    w("Recorded by the session that coordinated the rounds (Claude Code, 2026-12-13). Sources are named with each item.")
    w("")
    w("- Engine: repository `DeepResearchEngine` (TypeScript, LangGraph.js), strategies `baseline` and `ebd`. Engine commits in the run tables, with date and subject from the engine's git log: "
      "`4624de8` (main, 2026-11-20, adds the experiment specs of the formal evaluation; round-1 Luna runs), `f1cc9de` (main, 2026-11-21, raises the writer's output limit and streams it on Anthropic; round-1 Haiku runs), "
      "`92f037b` (main, 2026-11-21, adds the DeepSeek rerun spec on the final code; round-1 DeepSeek runs and every run of rounds 2 to 5: the old EBD), "
      "`88ad2b6` (branch `codex/ebd-v1-v2`, 2026-12-12, EBD V2: plan from answer requirements and retry missing essential evidence; with V1, the new EBD of round 6), "
      "`1e36265` (same branch, 2026-12-12, EBD V3: plan the answer from cited findings and preserve V2 research; the writer of round 7 and every run of rounds 8 to 11).")
    w("- Model profiles in the engine's `src/config/models.ts` at `1e36265`: `haiku` = `claude-haiku-5-5` (Anthropic), effort medium, maxOutputTokens 21000, 0.10 / 0.50 USD per 1M input / output tokens, 0.01 USD per search; "
      "`luna` = `gpt-6-luna` (OpenAI), reasoningEffort medium, maxOutputTokens 32000, web search context medium with at most 12 tool calls, 0.10 / 0.50, 0.01 per search; "
      "`deepseek` = `deepseek-flash` (DeepSeek; reported as DeepSeek V4.1 Flash), effort high, maxOutputTokens 21000, 0.15 / 0.60, 0 per search. toolCallsPerResearcher 12 in all three.")
    w("- Profiles registered at run time by git-ignored wrappers in the engine's working copy (no tracked engine file changed): `luna56` = the `luna` profile with model `gpt-5.6-luna`, 0.20 / 1.20 "
      "(`local/round9/with-luna56.ts`); `nano54` = `luna` with `gpt-5.4-nano`, 0.20 / 1.25; `mini54` = `luna` with `gpt-5.4-mini`, 0.75 / 4.50, used in one probe only (`local/round10/with-model.ts`).")
    w("- OpenAI model pages as read on 2026-12-13: gpt-6-luna 0.10 input / 0.01 cached input / 0.50 output per 1M tokens, context 1,050,000; gpt-5.6-luna 0.20 / 0.02 / 1.20; "
      "gpt-5.4-mini 0.75 / 0.075 / 4.50, context 400,000, max input 272,000, max output 128,000, snapshot 2026-03-17; gpt-5.4-nano 0.20 / 0.02 / 1.25, same limits and snapshot, listed as deprecated without a date; "
      "web search 10 USD per 1,000 calls plus content tokens.")
    w("- Judges: `Fable 5.2` = Claude Code, coordinator and one new subagent per pair on `claude-fable-5-2`; `Astra` = Codex CLI with `-m gpt-6.2-astra`, reasoning effort high, its own subagents "
      "(its `_meta.json` sometimes says only GPT-6: the runtime did not expose the version; the launch command and the log header name gpt-6.2-astra in rounds 7 to 11); "
      "`Neon` = Antigravity, Gemini 4 Neon (High); `Opus 5.5` = Claude Code on `claude-opus-5-5`, round 1 only. Section 6 lists each session.")
    w("- Every judge package (branch `main` for round 1, `round2` to `round11`) carries the same `RULES.md` and `tools/validate.py`; section 9 gives the hashes per branch.")
    w("- Decisions of the project owner that shape the data: DeepSeek was not run after round 4; Neon graded half of round 5 and nothing after it (blind grading without Gemini for now; Fable 5.2 and Astra grade first); "
      "only this repository's evaluation counts.")
    w("- Costs outside the run tables: round 9 probe on gpt-5.6-luna 0.31 USD; round 10 probes on gpt-5.4-mini and gpt-5.4-nano 1.97 USD (four runs). "
      "The engine's cost estimates were compared with the provider's billing for the December OpenAI runs and agreed within 0.4%, so the estimates can be read as billed cost.")
    w("- Final state (2026-12-13, no further experiments planned): the 28 pull requests with the judges' grades were merged into their package branches, and `analysis` was merged into `main`; "
      "the two branches hold the same commit. Round 1's task file for the judges, this repository's README while the experiments ran, is now `JUDGE_TASK.md`; the round branches keep theirs as `README.md`. "
      "The engine's `main` was fast-forwarded from `92f037b` to `1e36265` and pushed, so the engine's main is the code that rounds 8 to 11 ran; branch `codex/ebd-v1-v2` points at the same commit.")
    w("- Where the run records are: the engine's working copy, git-ignored, `local/experiments/<experiment>/runs/<run_id>/` (`experiment` and `run_id` are columns of the run tables); "
      "the unblinding keys `local/eval/key.csv` and `key-round2.csv` to `key-round11.csv`. Each judge worked in its own clone of the round's package branch.")
    w("")
    w("## 3. Questions")
    w("")
    qmeta = {}
    src = read_text("analysis/round3/analyze_round3.py")
    for q, dom in ast.literal_eval(re.search(r"^DOMAIN = (\{.*?\})\n", src, re.S | re.M).group(1)).items():
        qmeta[q] = {"domain": dom}
    for rel in ("analysis/round5/questions.csv", "analysis/round8/questions.csv"):
        for r in read_csv(rel):
            qmeta[r["rubric_id"]] = r
    hdr = ["rubric_id", "domain", "group", "conceptual_breadth", "logical_nesting", "exploration", "benchmark_sample_id", "criteria", "positive_weight_sum", "negative_criteria", "rounds"]
    rows = []
    for i in range(1, 43):
        q = f"Q{i}"
        crit, m = rubric(q), qmeta.get(q, {})
        rows.append([q, m.get("domain", ""), m.get("group", ""), m.get("conceptual_breadth", ""), m.get("logical_nesting", ""), m.get("exploration", ""), m.get("sample_id", ""), len(crit),
                     f"{sum(c['weight'] for c in crit if c['weight'] > 0):g}", sum(c["weight"] < 0 for c in crit), " ".join(str(R["n"]) for R in ROUNDS if any(p["rubric_id"] == q for p in R["pairlist"]))])
    md.extend(csv_block(hdr, rows))
    w("")
    w("Rubrics are those of the ResearchRubrics benchmark, unchanged (see NOTICE.md in section 9). Domains of Q1-Q10 are from `analysis/round3/analyze_round3.py`; the other columns exist only for the questions drawn in rounds 5 and 8.")
    w("")
    w("## 4. Official results of each round (copied from the summary files)")
    w("")
    w("`kind`: `claim`, `premise` and `check` were written down, with the rule for their verdict, before the round was graded, and committed before any judge of the round had finished "
      "(rounds 6 and 8 to 11: before the judges were started; rounds 5 and 7: within four minutes after); `reported` is a comparison the round reports "
      "without a claim (rounds 1 to 4 fixed no claims). Scores in percent, differences and intervals in points.")
    w("")
    md.extend(csv_block(["round", "key", "statement", "kind", "n", "treatment_mean_pct", "control_mean_pct", "estimate_points", "ci_low", "ci_high", "higher", "lower", "verdict", "note", "source"], index))
    w("")
    fixed = [r for r in index if r[3] != "reported"]
    w("Fixed before grading: " + "; ".join(f"{k}s {sum(r[3] == k for r in fixed)}" for k in ("claim", "premise", "check")) + ". By verdict: "
      + "; ".join(f"{v}: " + ", ".join(f"round {r[0]} {r[3]} `{r[1]}`" for r in fixed if r[12] == v) for v in sorted({r[12] for r in fixed})) + ". No claim was confirmed in any round.")
    assert not any(r[3] == "claim" and r[12] == "confirmed" for r in index)
    w("")
    w("## 5. Group means computed here (primary judges; no intervals)")
    w("")
    w("One row per round and group of pairs. `diff_points` = mean over the pairs of treatment - control. `sd_points` is the standard deviation of the pairs' differences. "
      "For round 8 the official claim is per question (mean of the two models), so its estimate equals the `all` row here but counts 16 questions.")
    w("")
    hdr = ["round", "group", "comparison", "pairs", "questions", "treatment_mean_pct", "control_mean_pct", "diff_points", "sd_points", "higher", "lower"] + [f"diff_{j.replace(' ', '_')}(pairs)" for j in ALL_JUDGES]
    md.extend(csv_block(hdr, [[c["round"], c["group"], c["comparison"], c["pairs"], c["questions"], pc(c["t"]), pc(c["c"]), pts(c["diff"]), "" if c["sd"] is None else f"{100 * c['sd']:.2f}", c["hi"], c["lo"]]
                              + [f"{pts(c['by_judge'][j])}({c['judge_pairs'][j]})" if c["by_judge"][j] is not None else "" for j in ALL_JUDGES] for c in cells]))
    w("")
    w("## 6. Grading sessions")
    w("")
    hdr = ["round", "judge", "folder", "tool", "coordinator_model", "subagent_model", "started_utc", "finished_utc", "minutes", "pairs", "gradings", "regraded", "notes_chars"]
    rows = []
    for R in ROUNDS:
        for label, folder in R["judges"]:
            p = ROOT / "judgments" / folder / "_meta.json"
            m = json.load(open(p, encoding="utf-8")) if p.exists() else {}
            mins = ""
            if m.get("started_utc") and m.get("finished_utc"):
                t = [datetime.datetime.strptime(m[k], "%Y-%m-%dT%H:%M:%SZ") for k in ("started_utc", "finished_utc")]
                mins = round((t[1] - t[0]).total_seconds() / 60)
            rows.append([R["n"], label, "judgments/" + folder, m.get("tool", ""), m.get("coordinator_model", ""), m.get("subagent_model", ""), m.get("started_utc", ""), m.get("finished_utc", ""), mins,
                         R["grades"][label][2], R["grades"][label][1], len(m.get("regraded") or []), len(str(m.get("notes", ""))) if m else "no _meta.json"])
    md.extend(csv_block(hdr, rows))
    w("")
    w("Each `_meta.json` also holds the judge's notes (readings a second grader might not share, checks it ran); they are not copied here.")
    w("")
    w("Agreement between judges, as each round's summary file gives it (rounds 6-11: share of identical verdicts, Cohen's kappa, linear-weighted kappa, correlation of report scores; earlier rounds: Krippendorff's alpha and pairwise rows):")
    w("")
    for R in ROUNDS:
        if R["summary"]:
            s = load_json(R["summary"])
            got = {k: s[k] for k in ("agreement", "alpha", "alpha4", "agree_rows", "agreement_round3", "agreement_round4") if k in s}
            w(f"- Round {R['n']}: `{json.dumps(compact(got), ensure_ascii=False)}`")
    w("")
    w("Repeated measurements, from the summary files (fractions of 1): the same report graded in two sessions (`regrade_*`), the same notes written twice (`rewrite_*`), "
      "and the same question and pipeline run again at another ceiling (round 4):")
    w("")
    for n, keys in [(6, ["regrade_mean_abs", "regrade_mean"]), (7, ["rewrite_mean_abs", "rewrite_max_abs", "rewrite_mean"]), (9, ["regrade_baseline56_mean_abs", "regrade_baseline6_mean_abs"]),
                    (10, ["regrade_vs_round8_mean_abs", "regrade_vs_round9_mean_abs", "luna_reports_mean"]), (11, ["regrade_baseline_mean_abs"]), (4, ["repeat_between_ceilings"])]:
        s = load_json(f"analysis/round{n}/out/summary.json")
        w(f"- Round {n}: " + "; ".join(f"{k} = {json.dumps(compact(s[k]))}" for k in keys)
          + (" (correlation of EBD - baseline between the two ceilings, and in how many of the cells the difference has the same sign)" if n == 4 else ""))
    w("")
    w("## 7. Cost of the runs (engine estimates, USD)")
    w("")
    w("Only runs first graded in the round are counted, each run once. Round 7 counts the writing and planning calls only. Probes, failed runs and judging are not included.")
    w("")
    rows = []
    for R in ROUNDS:
        new, seen = [], set()
        for r in R["reports"]:
            key = r["raw"].get("run_id") or (r["raw"]["research_run_id"] + "|" + r["raw"]["version"])
            if r["first_graded_here"] and key not in seen and r["cost"] is not None:
                seen.add(key)
                new.append(r)
        for key in sorted({(r["model"], r["pipeline"] if R["n"] not in (6, 7) else r["variant"]) for r in new}):
            sel = [r for r in new if (r["model"], r["pipeline"] if R["n"] not in (6, 7) else r["variant"]) == key]
            dur = [float(r["raw"]["duration_s"]) for r in sel if r["raw"].get("duration_s")]
            rows.append([R["n"], key[0], PROVIDER[key[0]], key[1], len(sel), f"{sum(r['cost'] for r in sel):.2f}", f"{st.mean(r['cost'] for r in sel):.4f}", f"{st.mean(dur):.0f}" if dur else ""])
        rows.append([R["n"], "ALL", "", "", len(new), f"{sum(r['cost'] for r in new):.2f}", f"{st.mean(r['cost'] for r in new):.4f}" if new else "", ""])
    md.extend(csv_block(["round", "model", "provider", "pipeline_or_variant", "runs", "cost_usd", "mean_cost_usd", "mean_duration_s"], rows))
    w("")
    tot = {}
    for r in rows:
        if r[1] != "ALL":
            tot[r[2]] = tot.get(r[2], 0) + float(r[5])
    w("Total by provider: " + "; ".join(f"{k} {v:.2f}" for k, v in sorted(tot.items())) + f"; all {sum(tot.values()):.2f}.")
    w("")
    w("## 8. Section A tables")
    w("")
    w("### 8.1 Every graded report copy")
    w("")
    w("`score_<judge>` is empty where that judge did not grade the pair. `axis_<name>` is the primary judges' mean score over the criteria of one rubric axis (same formula; "
      "empty where the rubric has no criterion with a positive weight on that axis; it can be negative). The remaining run facts are in the round's run table (section B), keyed by `report_id`.")
    w("")
    missing = [r for r in reports if not (ROOT / "reports" / f"{r['report_id']}.md").exists()]
    w(f"Graded copies: {len(reports)}; with a file `reports/<report_id>.md` on this branch: {len(reports) - len(missing)}. Without one: "
      + (", ".join(f"{r['report_id']} (round {r['round']}; same text as `reports/{r['earlier_report_id']}.md`)" for r in missing) or "none")
      + (". The round-2 copies are on branch `round2`." if missing else "."))
    assert all(r["round"] == 2 and r["earlier_report_id"] for r in missing), [r["report_id"] for r in missing]
    w("")
    hdr = ["round", "pair_id", "position", "report_id", "rubric_id", "model", "pipeline", "variant", "group", "treatment", "first_graded_here", "earlier_report_id", "run_id", "commit",
           "score_Fable_5.2", "score_Astra", "score_Neon", "score_Opus_5.5", "score_primary"] + [f"axis_{short}" for short, _ in AXES] + ["researchers_used", "rounds", "searches", "report_words", "cost_usd", "duration_s", "ebd_stop_kind"]
    rows = []
    for r in reports:
        raw = r["raw"]
        rows.append([r["round"], r["pair_id"], r["position"], r["report_id"], r["rubric_id"], r["model"], r["pipeline"], r["variant"], r["group"], int(r["treatment"]), int(r["first_graded_here"]),
                     r["earlier_report_id"], r["run_id"], r["commit"]] + [fmt(r["scores"].get(j)) for j in ALL_JUDGES] + [fmt(r["primary"])] + [fmt(r["axes"][short]) for short, _ in AXES] + [raw.get("researchers_used", ""), raw.get("rounds", ""),
                     raw.get("searches", ""), raw.get("report_words", ""), raw.get("cost_usd", ""), raw.get("duration_s", ""), raw.get("ebd_stop_kind", raw.get("stop_kind", ""))])
    md.extend(csv_block(hdr, rows))
    w("")
    w("### 8.2 Every pair")
    w("")
    hdr = ["round", "pair_id", "rubric_id", "comparison", "group", "model", "treatment_report", "control_report", "treatment_position", "treatment_primary", "control_primary", "diff_primary"] + [f"diff_{j.replace(' ', '_')}" for j in ALL_JUDGES]
    md.extend(csv_block(hdr, [[p["round"], p["pair_id"], p["rubric_id"], p["comparison"], p["group"], p["model"], p["t"]["report_id"], p["c"]["report_id"], p["t"]["position"], fmt(p["t"]["primary"]),
                               fmt(p["c"]["primary"]), fmt(p["primary"])] + [fmt(p["diff"].get(j)) for j in ALL_JUDGES] for p in pairs]))
    w("")
    w("## 9. Section B: the files of each round, whole")
    w("")
    w("### 9.0 Shared files")
    w("")
    w("`package_commit`: the package as the judges cloned it; the hashes and the pair count are taken there. `head`: the branch when this file's external data was fetched, after the grades were merged.")
    w("")
    hdr = ["branch", "package_commit", "head", "commits", "grade_folders_at_head", "pairs_in_pairs.csv", "RULES.md_sha256", "tools/validate.py_sha256"]
    md.extend(csv_block(hdr, [[b["branch"], b["package_commit"], b["head"], b["commits"], b["grade_folders_at_head"], b["pairs"], b["rules_sha256"], b["validator_sha256"]] for b in ext["branches"]]))
    w("")
    for rel in ("RULES.md", "JUDGE_TASK.md", "NOTICE.md", "analysis/derived_rule.md"):
        md.extend(file_block(rel))
    for R in ROUNDS:
        w(f"### 9.{R['n']} Round {R['n']}")
        w("")
        files = ([R["readme"]] if R["readme"] else []) + [R["results"], R["runs"], R["pairs"]]
        files += {2: ["analysis/round2/out/scores.csv"], 4: ["analysis/round4/ceiling6_runs.csv"], 5: ["analysis/round5/questions.csv"], 8: ["analysis/round8/questions.csv"],
                  11: ["analysis/round11/across_models.md"]}.get(R["n"], [])
        for rel in files:
            md.extend(file_block(rel))
    OUT.write_text("\n".join(md).rstrip("\n") + "\n", encoding="utf-8", newline="\n")
    print(f"written {OUT.relative_to(ROOT)}: {OUT.stat().st_size} bytes, {len(md)} lines; {len(reports)} report copies, {len(pairs)} pairs, {len(index)} index rows, {len(cells)} group rows")


if __name__ == "__main__":
    main()
