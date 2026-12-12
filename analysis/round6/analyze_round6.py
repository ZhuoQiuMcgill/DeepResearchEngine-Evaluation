"""Round 6: is the EBD of branch codex/ebd-v1-v2 better than the EBD of main? Standard library only.

Usage (from the repository root): python analysis/round6/analyze_round6.py

What changed in EBD (engine branch codex/ebd-v1-v2, two commits on top of main 92f037b):
  V1 (e771a38): a planned refusal ("out of scope") is reviewed once before it stands, and a
      format or length instruction applies only to the deliverable it names.
  V2 (88ad2b6): the plan starts from what the answer must deliver. Each part has an answer
      requirement and questions marked essential, supporting or optional; an unanswered
      essential question can start one more search; the writer gets the requirements and the
      essential gaps.
Only files under src/strategies/ebd/ differ from main, so the baseline is unchanged.

The test. The new EBD ran once on Haiku 5.5 for each of the sixteen questions of round 5,
with the settings of round 5 (researcher ceiling 20). Each new report is paired with the
round-5 EBD report of the same question and model (main 92f037b), under new ids and graded
blind by Fable 5.2 and Astra under the unchanged rules. The new report is report_1 in exactly
half of the pairs. Antigravity (Neon) does not grade this round.

Fixed before grading:
  Claim. The new EBD scores higher than the old EBD: confirmed if the 95% bootstrap interval
         of the mean difference over the sixteen pairs lies above zero. Anything else is
         reported as not confirmed.
  Also reported, because the old EBD declined two of these questions on Haiku (Q14, Q22) and
  a refusal that is gone raises the mean by itself: the same difference without those two
  pairs. If only the full set clears zero, the gain is "refuses less", not "researches better".
  Checks: how many new runs declined; how many pairs the new report loses by 10 points or
  more; cost, time and researchers per run against the old runs.

Known limits, also fixed here: the sixteen questions are the ones whose round-5 results were
read before EBD was changed, so this round shows whether the change does what it was meant to
do on those questions, not how it does on new ones. One run per question, Haiku only. The
comparison with the baseline is indirect: the baseline's grades are those of round 5, from
another grading session.

Added after the grades were in (2026-12-12). The old EBD's two refusals are one-paragraph
reports with no content and no sources, so they dominate every table that averages over the
sixteen pairs: they raise the content axes and they lower the citation axis, because a
report without sources cannot show a bad source. Sections 3 to 8 therefore also give each
number without Q14 and Q22, and the first two criterion lists of section 7 leave those two
questions out. Both refusals happen to have the new report as report_2, so the fourteen
remaining pairs are not balanced by place (the new report is report_1 in 8 of them);
section 3 gives the difference with the two places weighted equally. The claim, its rule
and the two rows of section 1 are as fixed before grading; "In short" in section 1 only
restates numbers.

Apart from those additions, this script was written before any grade of this round existed
(repository commit bbd5661). It also writes the files a
later optimiser needs: out/criteria.csv (every criterion with the mean verdict of the two
judges for the baseline, the old EBD and the new EBD) and the run facts in runs.csv.
"""
import csv
import json
import random
import statistics
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round6"
OUT = HERE / "out"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "analysis"))
sys.path.insert(0, str(ROOT / "analysis" / "round5"))
from analyze import AXES, bootstrap_ci, kappa, pearson, sign_test, weighted  # noqa: E402
from analyze_round5 import ci, pc, pt  # noqa: E402

# label, this round's folder, round 5's folder (the grades of the baseline and of the old report then)
JUDGES = [("Fable 5.2", "r6-claude-code", "r5-claude-code"), ("Astra", "r6-codex", "r5-codex")]
NEW_COMMIT, OLD_COMMIT = "88ad2b6", "92f037b"
GROUP_LABEL = {"broad": "Broad (breadth High)", "comparison": "Comparison (breadth Simple)"}
BIG = 0.10  # a pair "lost" or "won" by this much is listed


def read_csv(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


def load(folder):
    g = {}
    for f in sorted((ROOT / "judgments" / folder).glob("P*.jsonl")):
        for line in open(f, encoding="utf-8"):
            if line.strip():
                r = json.loads(line)
                g[(r["report_id"], r["criterion_index"])] = float(r["score"])
    return g


def summarize(d):
    hi, lo = sum(x > 0 for x in d), sum(x < 0 for x in d)
    return {"n": len(d), "diff": statistics.mean(d), "ci": bootstrap_ci(d), "hi": hi, "lo": lo, "p": sign_test(hi, lo)}


def equal_places(rows, key="diff", reps=10000, seed=20261212):
    """Mean difference with report_1 and report_2 weighted equally; interval by resampling within each place."""
    a = [r[key] for r in rows if r["new_position"] == 1]
    b = [r[key] for r in rows if r["new_position"] == 2]
    rng = random.Random(seed)
    means = sorted((statistics.mean(rng.choices(a, k=len(a))) + statistics.mean(rng.choices(b, k=len(b)))) / 2 for _ in range(reps))
    return {"n1": len(a), "n2": len(b), "diff": (statistics.mean(a) + statistics.mean(b)) / 2, "ci": (means[int(0.025 * reps)], means[int(0.975 * reps) - 1])}


def verdict_text(interval):
    if interval[0] > 0:
        return "confirmed", "the interval lies above zero"
    if interval[1] < 0:
        return "not confirmed", "the interval lies below zero: the new version scores lower"
    return "not confirmed", "the interval includes zero"


def main():
    labels = [j[0] for j in JUDGES]
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    OUT.mkdir(exist_ok=True)
    questions = {r["rubric_id"]: r for r in read_csv(ROOT / "analysis" / "round5" / "questions.csv")}
    QS = sorted(questions, key=lambda q: int(q[1:]))
    runs = read_csv(HERE / "runs.csv")
    assert len(runs) == 32 and all(r["model"] == "haiku" and r["researchers_ceiling"] == "20" for r in runs)
    assert all(r["commit"] == (NEW_COMMIT if r["version"] == "new" else OLD_COMMIT) for r in runs)
    run = {(r["rubric_id"], r["version"]): r for r in runs}
    assert len(run) == 32 and {q for q, _ in run} == set(QS)
    r5 = read_csv(ROOT / "analysis" / "round5" / "runs.csv")
    base5 = {r["rubric_id"]: r for r in r5 if r["model"] == "haiku" and r["pipeline"] == "baseline"}
    old5 = {r["rubric_id"]: r for r in r5 if r["model"] == "haiku" and r["pipeline"] == "ebd"}
    assert all(run[(q, "old")]["round5_report_id"] == old5[q]["report_id"] for q in QS)
    rubrics = {q: {c["index"]: c for c in json.load(open(ROOT / "rubrics" / f"{q}.json", encoding="utf-8"))["criteria"]} for q in QS}
    g6 = {label: load(d6) for label, d6, _ in JUDGES}
    g5 = {label: load(d5) for label, _, d5 in JUDGES}
    meta = {}
    for label, d6, _ in JUDGES:
        f = ROOT / "judgments" / d6 / "_meta.json"
        meta[label] = json.load(open(f, encoding="utf-8")) if f.exists() else {}

    def total(grades, label, rid, q):
        idx = sorted(rubrics[q])
        return weighted([rubrics[q][i] for i in idx], [grades[label][(rid, i)] for i in idx])

    def both(grades, rid, q):
        return statistics.mean(total(grades, label, rid, q) for label in labels)

    def axis(grades, label, rid, q, a):
        sub = [i for i in sorted(rubrics[q]) if rubrics[q][i]["axis"] == a]
        return weighted([rubrics[q][i] for i in sub], [grades[label][(rid, i)] for i in sub]) if sub else None

    def coverage(grades, rid, q):
        pos = [i for i in sorted(rubrics[q]) if rubrics[q][i]["weight"] > 0]
        return statistics.mean(sum(grades[label][(rid, i)] >= 0.5 for i in pos) / len(pos) for label in labels)

    def verdict(grades, rid, i):
        return statistics.mean(grades[label][(rid, i)] for label in labels)

    pairs = []
    for q in QS:
        n, o = run[(q, "new")], run[(q, "old")]
        assert n["pair_id"] == o["pair_id"]
        row = {"rubric_id": q, "group": questions[q]["group"], "domain": questions[q]["domain"], "pair_id": n["pair_id"],
               "new_report": n["report_id"], "old_report": o["report_id"], "new_position": int(n["position"])}
        for label in labels:
            row[f"new_{label}"], row[f"old_{label}"] = total(g6, label, n["report_id"], q), total(g6, label, o["report_id"], q)
            row[f"diff_{label}"] = row[f"new_{label}"] - row[f"old_{label}"]
        row["new"], row["old"] = both(g6, n["report_id"], q), both(g6, o["report_id"], q)
        row["diff"] = row["new"] - row["old"]
        row["judges_new_higher"] = sum(row[f"diff_{label}"] > 0 for label in labels)
        # The same old report and the baseline as graded in round 5 by the same two judges.
        row["old_in_round5"] = both(g5, old5[q]["report_id"], q)
        row["regrade"] = row["old"] - row["old_in_round5"]
        row["baseline_in_round5"] = both(g5, base5[q]["report_id"], q)
        row["new_minus_baseline"] = row["new"] - row["baseline_in_round5"]
        row["old_minus_baseline"] = row["old_in_round5"] - row["baseline_in_round5"]
        row["diff_coverage"] = coverage(g6, n["report_id"], q) - coverage(g6, o["report_id"], q)
        row["old_declined"] = o["ebd_stop_kind"] == "out_of_scope"
        row["new_declined"] = n["ebd_stop_kind"] == "out_of_scope"
        for k in ("ebd_stop_kind", "researchers_used", "rounds", "ebd_goals", "ebd_necessary_goals", "report_words", "cost_usd", "duration_s"):
            row[f"new_{k}"], row[f"old_{k}"] = n[k], o[k]
        for a in AXES:
            ds = [axis(g6, label, n["report_id"], q, a) - axis(g6, label, o["report_id"], q, a) for label in labels if axis(g6, label, n["report_id"], q, a) is not None]
            row[f"axis_{a}"] = statistics.mean(ds) if ds else None
        pairs.append(row)
    assert sum(r["new_position"] == 1 for r in pairs) * 2 == len(pairs), "the new report's place is not balanced"

    with open(OUT / "pair_matrix.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(pairs[0]), lineterminator="\n")
        w.writeheader()
        for r in pairs:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else "" if v is None else v) for k, v in r.items()})
    with open(OUT / "report_scores.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["report_id", "pair_id", "rubric_id", "group", "version", "judge", "total"] + AXES)
        for r in sorted(runs, key=lambda r: (r["pair_id"], r["version"])):
            for label in labels:
                ax = [axis(g6, label, r["report_id"], r["rubric_id"], a) for a in AXES]
                w.writerow([r["report_id"], r["pair_id"], r["rubric_id"], r["group"], r["version"], label,
                            round(total(g6, label, r["report_id"], r["rubric_id"]), 4)] + ["" if x is None else round(x, 4) for x in ax])

    # Every criterion: the mean verdict of the two judges for the baseline and the old EBD (round 5) and for the old and new EBD (this round).
    crit = []
    for q in QS:
        n, o = run[(q, "new")], run[(q, "old")]
        for i, c in sorted(rubrics[q].items()):
            b5, o5 = verdict(g5, base5[q]["report_id"], i), verdict(g5, old5[q]["report_id"], i)
            o6, n6 = verdict(g6, o["report_id"], i), verdict(g6, n["report_id"], i)
            s = 1 if c["weight"] > 0 else -1  # for a negative criterion a higher verdict is worse
            crit.append({"rubric_id": q, "group": questions[q]["group"], "criterion_index": i, "weight": c["weight"], "axis": c["axis"],
                         "baseline_round5": b5, "old_ebd_round5": o5, "old_ebd_round6": o6, "new_ebd_round6": n6,
                         "new_vs_old": s * (n6 - o6), "new_vs_baseline": s * (n6 - b5), "criterion": " ".join(c["criterion"].split())})
    with open(OUT / "criteria.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(crit[0]), lineterminator="\n")
        w.writeheader()
        for r in crit:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})

    d_all = [r["diff"] for r in pairs]
    kept = [r for r in pairs if not r["old_declined"]]
    s_all, s_kept = summarize(d_all), summarize([r["diff"] for r in kept])
    v, why = verdict_text(s_all["ci"])
    v_kept, why_kept = verdict_text(s_kept["ci"])
    declined_old = [r for r in pairs if r["old_declined"]]
    declined_new = [r for r in pairs if r["new_declined"]]
    lost = [r for r in pairs if r["diff"] <= -BIG]
    won = [r for r in pairs if r["diff"] >= BIG]
    one_criterion = statistics.mean(1 / sum(1 for c in rubrics[q].values() if c["weight"] > 0) for q in QS)

    def avg(rs, k):
        vals = [float(r[k]) for r in rs if r[k] != ""]
        return statistics.mean(vals) if vals else None

    new_runs, old_runs = [r for r in runs if r["version"] == "new"], [r for r in runs if r["version"] == "old"]
    declined_q = {r["rubric_id"] for r in declined_old}
    new_k, old_k = [r for r in new_runs if r["rubric_id"] not in declined_q], [r for r in old_runs if r["rubric_id"] not in declined_q]
    eq_all, eq_kept = equal_places(pairs), equal_places(kept)

    md = ["# Round 6: the EBD of branch `codex/ebd-v1-v2` against the EBD of main", "",
          "Generated by `analysis/round6/analyze_round6.py`. Scores are the share of a rubric's weighted requirements that a report "
          "meets, as percentages; differences are in percentage points, new EBD minus old EBD on the same question unless a column "
          "says otherwise. Every score is the mean of two judges, Fable 5.2 and Astra.", "",
          f"**What was changed.** Two commits on top of main `{OLD_COMMIT}`, touching only `src/strategies/ebd/`. V1 (`e771a38`): a planned "
          "refusal is reviewed once before it stands, and a format or length instruction applies only to the deliverable it names. "
          f"V2 (`{NEW_COMMIT}`): the plan starts from what the answer must deliver; each part has an answer requirement and questions marked "
          "essential, supporting or optional; an unanswered essential question can start one more search; the writer gets the requirements "
          "and the essential gaps. The baseline is unchanged.", "",
          "**The test.** The new EBD ran once on Haiku 5.5 for each of the sixteen questions of round 5, with the settings of round 5 "
          "(researcher ceiling 20). Each new report is paired with the round-5 EBD report of the same question, under new ids, and graded "
          "blind by the two judges under the unchanged rules. The new report is report_1 in 8 of the 16 pairs.", "",
          "**Fixed before grading.** The new EBD scores higher than the old EBD: confirmed if the 95% interval of the mean difference over "
          "the sixteen pairs lies above zero. The old EBD declined two of these questions (Q14, Q22), so the difference is also given "
          "without those two pairs: a refusal that is gone raises the mean by itself.", "",
          "## 1. Result", "",
          "| Pairs | Count | New EBD | Old EBD | Difference (points) | 95% interval | New higher / lower | Sign test p |", "|---|---|---|---|---|---|---|---|"]
    for name, rows, s in (("All sixteen", pairs, s_all), ("Without the pairs the old EBD declined", kept, s_kept)):
        md.append(f"| {name} | {s['n']} | {pc(statistics.mean(r['new'] for r in rows))} | {pc(statistics.mean(r['old'] for r in rows))} | "
                  f"{pt(s['diff'])} | {ci(s['ci'])} | {s['hi']} / {s['lo']} | {s['p']:.3f} |")
    md += ["",
           f"**Claim (the new EBD scores higher than the old EBD): {v}.** The difference is {pt(s_all['diff'])} points, interval {ci(s_all['ci'])}; {why}.", "",
           f"Without the pairs in which the old EBD declined ({', '.join(r['rubric_id'] for r in declined_old) or 'none'}): {pt(s_kept['diff'])} points, "
           f"interval {ci(s_kept['ci'])}; {why_kept}.", "",
           f"One criterion of average weight is worth about {100 * one_criterion:.0f} points on these rubrics. Sixteen pairs can confirm a "
           "difference of roughly 5 points or more.", "",
           "### In short", ""]
    for r in declined_old:
        md.append(f"- {r['rubric_id']}: the old EBD declined the request and scored {pc(r['old'])}. The new EBD "
                  + ("declined it too" if r["new_declined"] else f"researched it with {r['new_researchers_used']} researchers")
                  + f" and scored {pc(r['new'])}. The baseline scored {pc(r['baseline_in_round5'])} on it in round 5.")
    md += [f"- On the {s_kept['n']} questions both versions researched, the difference is {pt(s_kept['diff'])} points, interval {ci(s_kept['ci'])}"
           + (": the new EBD scores higher there too." if s_kept["ci"][0] > 0 else ": the new EBD scores lower there." if s_kept["ci"][1] < 0 else ": no difference is shown.")
           + f" With the two places of a pair weighted equally it is {pt(eq_kept['diff'])} points, interval {ci(eq_kept['ci'])} (section 3).",
           f"- On those {s_kept['n']} questions a new run used {avg(new_k, 'researchers_used'):.1f} researchers against {avg(old_k, 'researchers_used'):.1f}, "
           f"cost {avg(new_k, 'cost_usd'):.3f} against {avg(old_k, 'cost_usd'):.3f} USD and took {avg(new_k, 'duration_s'):.0f} against {avg(old_k, 'duration_s'):.0f} s.",
           "",
           "### Checks", "",
           f"- New runs that declined the request: {len(declined_new)} of 16" + (f" ({', '.join(r['rubric_id'] for r in declined_new)})" if declined_new else "") + ".",
           f"- Pairs the new report loses by {100 * BIG:.0f} points or more: {len(lost)}" + (" (" + ", ".join(f"{r['rubric_id']} {pt(r['diff'])}" for r in lost) + ")" if lost else "") + ".",
           f"- Pairs the new report wins by {100 * BIG:.0f} points or more: {len(won)}" + (" (" + ", ".join(f"{r['rubric_id']} {pt(r['diff'])}" for r in won) + ")" if won else "") + ".",
           f"- Cost per run: {avg(old_runs, 'cost_usd'):.3f} USD old, {avg(new_runs, 'cost_usd'):.3f} USD new. Time per run: {avg(old_runs, 'duration_s'):.0f} s old, "
           f"{avg(new_runs, 'duration_s'):.0f} s new. Researchers per run: {avg(old_runs, 'researchers_used'):.1f} old, {avg(new_runs, 'researchers_used'):.1f} new.", ""]

    # 2. By question.
    md += ["## 2. By question", "",
           "| Question | Group | Domain | Old EBD | New EBD | New − old | Fable 5.2 | Astra | Baseline (round 5) | New − baseline | Old stop | New stop | Researchers old → new |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in pairs:
        md.append(f"| {r['rubric_id']} | {r['group']} | {r['domain']} | {pc(r['old'])} | {pc(r['new'])} | {pt(r['diff'])} | {pt(r['diff_Fable 5.2'])} | "
                  f"{pt(r['diff_Astra'])} | {pc(r['baseline_in_round5'])} | {pt(r['new_minus_baseline'])} | {r['old_ebd_stop_kind']} | {r['new_ebd_stop_kind']} | "
                  f"{r['old_researchers_used']} → {r['new_researchers_used']} |")
    md += ["", "The baseline column is the Haiku baseline report of round 5 as graded then by the same two judges; \"new − baseline\" therefore "
           "crosses two grading sessions.", ""]

    # 3. By group and by judge.
    md += ["## 3. By group, by judge and by place", "",
           "| Slice | Pairs | Difference (points) | 95% interval | New higher / lower | Without Q14 and Q22: pairs | Difference | 95% interval |", "|---|---|---|---|---|---|---|---|"]
    slices = {}
    specs = ([(GROUP_LABEL[g], (lambda r, g=g: r["group"] == g), "diff") for g in GROUP_LABEL]
             + [(f"{label} alone", (lambda r: True), f"diff_{label}") for label in labels]
             + [("New report is report_1", (lambda r: r["new_position"] == 1), "diff"), ("New report is report_2", (lambda r: r["new_position"] == 2), "diff")])
    for name, keep, k in specs:
        s, w = summarize([r[k] for r in pairs if keep(r)]), summarize([r[k] for r in kept if keep(r)])
        slices[name] = {"n": s["n"], "diff": s["diff"], "ci": list(s["ci"]), "hi": s["hi"], "lo": s["lo"],
                        "without_declined": {"n": w["n"], "diff": w["diff"], "ci": list(w["ci"])}}
        md.append(f"| {name} | {s['n']} | {pt(s['diff'])} | {ci(s['ci'])} | {s['hi']} / {s['lo']} | {w['n']} | {pt(w['diff'])} | {ci(w['ci'])} |")
    md.append(f"| Both places weighted equally | {eq_all['n1']} + {eq_all['n2']} | {pt(eq_all['diff'])} | {ci(eq_all['ci'])} | | {eq_kept['n1']} + {eq_kept['n2']} | {pt(eq_kept['diff'])} | {ci(eq_kept['ci'])} |")
    md += ["", "The place matters here as in the earlier rounds: a report scores higher as report_2. Over the sixteen pairs the new report has each "
           "place eight times, so the place cancels. Both pairs the old EBD declined have the new report as report_2, so without them the new "
           f"report is report_1 in {eq_kept['n1']} of {eq_kept['n1'] + eq_kept['n2']} pairs and the plain mean is slightly against it; the last row corrects that.", ""]
    cov, cov_k = summarize([r["diff_coverage"] for r in pairs]), summarize([r["diff_coverage"] for r in kept])
    md += [f"Coverage (share of the positively weighted criteria found at least partly met): new minus old {pt(cov['diff'])} points, "
           f"interval {ci(cov['ci'])}; without Q14 and Q22 {pt(cov_k['diff'])} points, interval {ci(cov_k['ci'])}.", ""]

    # 4. Against the baseline, indirectly.
    nb, ob = summarize([r["new_minus_baseline"] for r in pairs]), summarize([r["old_minus_baseline"] for r in pairs])
    nbk, obk = summarize([r["new_minus_baseline"] for r in kept]), summarize([r["old_minus_baseline"] for r in kept])
    rg = [r["regrade"] for r in pairs]
    md += ["## 4. Against the baseline (indirect)", "",
           "| Comparison | Pairs | Difference (points) | 95% interval | Higher / lower |", "|---|---|---|---|---|",
           f"| Old EBD − baseline, both graded in round 5 | {ob['n']} | {pt(ob['diff'])} | {ci(ob['ci'])} | {ob['hi']} / {ob['lo']} |",
           f"| The same without Q14 and Q22 | {obk['n']} | {pt(obk['diff'])} | {ci(obk['ci'])} | {obk['hi']} / {obk['lo']} |",
           f"| New EBD (this round) − baseline (round 5) | {nb['n']} | {pt(nb['diff'])} | {ci(nb['ci'])} | {nb['hi']} / {nb['lo']} |",
           f"| The same without Q14 and Q22 | {nbk['n']} | {pt(nbk['diff'])} | {ci(nbk['ci'])} | {nbk['hi']} / {nbk['lo']} |", "",
           "The baseline was not graded again in this round, so the second and third rows compare grades from two sessions. How much a "
           f"session changes a score can be read from the old EBD reports, graded in both: their score moved by {100 * statistics.mean(abs(x) for x in rg):.1f} "
           f"points on average ({100 * max(abs(x) for x in rg):.1f} at most), and by {pt(statistics.mean(rg))} points on average with the sign kept "
           "(this round minus round 5). In round 5 the old report sat next to the baseline, here next to the new EBD.", ""]

    # 5. Runs.
    def line(name, k, f="{:.1f}"):
        cells = [avg(rs, k) for rs in (old_runs, new_runs, old_k, new_k)]
        return f"| {name} | " + " | ".join("–" if c is None else f.format(c) for c in cells) + " |"
    md += ["## 5. What the runs did (means per run)", "",
           f"The last two columns leave out Q14 and Q22, where the old EBD started no researcher ({len(old_k)} runs each).", "",
           "| | Old EBD (16) | New EBD (16) | Old EBD, without Q14 and Q22 | New EBD, without Q14 and Q22 |", "|---|---|---|---|---|",
           line("Researchers", "researchers_used"), line("Researchers in the first round", "researchers_first_round"), line("Rounds", "rounds"),
           line("Parts in the plan", "ebd_plan_parts"), line("Goals", "ebd_goals"), line("Necessary goals", "ebd_necessary_goals"),
           line("Necessary goals exhausted or disputed at the stop", "ebd_necessary_goals_exhausted_or_disputed", "{:.2f}"),
           line("Answer requirements", "ebd_requirements"), line("Essential questions", "ebd_essential_questions"),
           line("Essential questions unanswered at the stop", "ebd_essential_questions_unanswered", "{:.2f}"),
           line("Searches", "searches"), line("Report words", "report_words", "{:.0f}"), line("Cost (USD)", "cost_usd", "{:.3f}"), line("Time (s)", "duration_s", "{:.0f}"), ""]
    stops = {v_: dict(Counter(r["ebd_stop_kind"] for r in rs)) for v_, rs in (("old", old_runs), ("new", new_runs))}
    md += [f"- Why the runs stopped. Old: {', '.join(f'{k} {n}' for k, n in sorted(stops['old'].items()))}. New: {', '.join(f'{k} {n}' for k, n in sorted(stops['new'].items()))}.",
           f"- Failed researchers: {sum(int(r['researchers_failed']) for r in old_runs)} old, {sum(int(r['researchers_failed']) for r in new_runs)} new. "
           f"Most researchers in one run: {max(int(r['researchers_used']) for r in old_runs)} old, {max(int(r['researchers_used']) for r in new_runs)} new.",
           f"- Runs with a problem recorded by the engine: {sum(bool(r['ebd_problems']) for r in old_runs)} of 16 old, {sum(bool(r['ebd_problems']) for r in new_runs)} of 16 new.",
           "- New runs that stopped as saturated, with the engine's reason: "
           + "; ".join(f"{r['rubric_id']}: {r['ebd_stop_reason']}" for r in sorted(new_runs, key=lambda r: int(r["rubric_id"][1:])) if r["ebd_stop_kind"] == "saturated") + "."]
    for r in sorted(old_runs, key=lambda r: int(r["rubric_id"][1:])):
        if r["ebd_problems"]:
            md.append(f"- {r['rubric_id']} (old): recorded problem: {r['ebd_problems']}.")
    for r in sorted(new_runs, key=lambda r: int(r["rubric_id"][1:])):
        if r["ebd_problems"]:
            md.append(f"- {r['rubric_id']} (new): recorded problem: {r['ebd_problems']}.")
    md.append("")

    # 6. Axes.
    md += ["## 6. New − old by rubric axis (points; pairs where the axis exists)", "",
           "| Axis | Difference | Pairs | Without Q14 and Q22: difference | 95% interval | Pairs |", "|---|---|---|---|---|---|"]
    axis_rows = []
    for a in AXES:
        vals = [r[f"axis_{a}"] for r in pairs if r[f"axis_{a}"] is not None]
        vk = [r[f"axis_{a}"] for r in kept if r[f"axis_{a}"] is not None]
        axis_rows.append({"axis": a, "diff": statistics.mean(vals) if vals else None, "n": len(vals),
                          "diff_without_declined": statistics.mean(vk) if vk else None, "ci_without_declined": list(bootstrap_ci(vk)) if len(vk) > 1 else None, "n_without_declined": len(vk)})
        md.append(f"| {a} | {pt(statistics.mean(vals)) if vals else '–'} | {len(vals)} | {pt(statistics.mean(vk)) if vk else '–'} | {ci(bootstrap_ci(vk)) if len(vk) > 1 else '–'} | {len(vk)} |")
    md += ["", "Read the columns without Q14 and Q22. A refusal has no content and no sources: it fails the content criteria and, having cited "
           "nothing, cannot be marked down for a poor source, so the two refusals move the first column on every axis.", ""]

    # 7. Criteria, for whoever changes EBD next.
    def crit_table(rows, cols):
        out = ["| Question | # | Weight | Axis | Criterion | " + " | ".join(c[0] for c in cols) + " |", "|---|---|---|---|---|" + "---|" * len(cols)]
        for r in rows:
            t = r["criterion"].replace("|", "\\|")
            t = t if len(t) <= 170 else t[:169] + "…"
            out.append(f"| {r['rubric_id']} | {r['criterion_index']} | {r['weight']:+g} | {r['axis']} | {t} | " + " | ".join(f"{r[c[1]]:.2f}" for c in cols) + " |")
        return out
    order = lambda r: (-abs(r["weight"]), int(r["rubric_id"][1:]), r["criterion_index"])
    crit_k = [r for r in crit if r["rubric_id"] not in declined_q]
    lost_c = sorted([r for r in crit_k if r["new_vs_old"] <= -0.5 + 1e-9], key=order)
    gained_c = sorted([r for r in crit_k if r["new_vs_old"] >= 0.5 - 1e-9], key=order)
    lost_all, gained_all = sum(r["new_vs_old"] <= -0.5 + 1e-9 for r in crit), sum(r["new_vs_old"] >= 0.5 - 1e-9 for r in crit)
    behind_c = sorted([r for r in crit if r["new_vs_baseline"] <= -0.5 + 1e-9], key=order)
    ahead_c = sorted([r for r in crit if r["new_vs_baseline"] >= 0.5 - 1e-9], key=order)
    two = [("Old EBD", "old_ebd_round6"), ("New EBD", "new_ebd_round6")]
    three = [("Baseline (round 5)", "baseline_round5"), ("Old EBD", "old_ebd_round6"), ("New EBD", "new_ebd_round6")]
    md += ["## 7. Criteria, for whoever changes EBD next", "",
           "A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a "
           "higher verdict is worse, and the lists below take that into account. `out/criteria.csv` holds every criterion of the sixteen "
           "rubrics with the four verdicts (baseline and old EBD in round 5, old and new EBD in this round).", "",
           f"On the {len(crit_k)} criteria of the fourteen questions both versions researched, the new EBD is better than the old by 0.5 or more on "
           f"{len(gained_c)} and worse by 0.5 or more on {len(lost_c)} (over all {len(crit)} criteria, with Q14 and Q22: {gained_all} and {lost_all}). "
           f"Against the baseline of round 5, over all sixteen questions, it is behind by 0.5 or more on {len(behind_c)} and ahead on {len(ahead_c)}.", "",
           "The first two lists leave out Q14 and Q22, where the old report was a refusal. The third list covers all sixteen questions.", "",
           f"### Worse than the old EBD ({len(lost_c)})", ""] + crit_table(lost_c, two) + ["",
           f"### Better than the old EBD ({len(gained_c)})", ""] + crit_table(gained_c, two) + ["",
           f"### Still behind the baseline ({len(behind_c)})", "",
           "The baseline's verdicts are from round 5, another grading session, so a single row can be session noise; rows that repeat a kind "
           "of content across questions are the ones to act on.", ""] + crit_table(behind_c, three) + [""]

    # 8. Judges.
    keys = [(r["report_id"], i) for r in runs for i in sorted(rubrics[r["rubric_id"]])]
    a, b = labels
    va, vb = [g6[a][k] for k in keys], [g6[b][k] for k in keys]
    agree = {"gradings": len(keys), "exact": sum(x == y for x, y in zip(va, vb)) / len(keys), "kappa": kappa(va, vb), "weighted_kappa": kappa(va, vb, weights="linear"),
             "r": pearson([total(g6, a, r["report_id"], r["rubric_id"]) for r in runs], [total(g6, b, r["report_id"], r["rubric_id"]) for r in runs])}
    place = summarize([(1 if r["new_position"] == 2 else -1) * r["diff"] for r in pairs])
    place_k = summarize([(1 if r["new_position"] == 2 else -1) * r["diff"] for r in kept])
    p1k, p2k = [r["diff"] for r in kept if r["new_position"] == 1], [r["diff"] for r in kept if r["new_position"] == 2]
    place_effect_k = (statistics.mean(p2k) - statistics.mean(p1k)) / 2
    md += ["## 8. The two judges", "",
           f"{agree['gradings']} gradings each. Same verdict on {agree['exact']:.0%} of them; Cohen's κ {agree['kappa']:.2f}, linear-weighted κ "
           f"{agree['weighted_kappa']:.2f}; correlation of the 32 report scores {agree['r']:.2f}.", "",
           f"Within a pair, report_2 minus report_1: {pt(place['diff'])} points, interval {ci(place['ci'])} over the sixteen pairs. That number "
           "includes the two pairs whose report_1 is a refusal. Without them, the new report's difference is "
           f"{pt(statistics.mean(p1k))} points when it is report_1 ({len(p1k)} pairs) and {pt(statistics.mean(p2k))} when it is report_2 ({len(p2k)} pairs); "
           f"half the gap, {pt(place_effect_k)} points, is the advantage of being report_2 in this round. The new report is report_1 in half of "
           "the sixteen pairs, so the place cancels in the mean difference over all of them.", ""]
    for label in labels:
        m = meta[label]
        if m:
            md.append(f"- {label}: coordinator \"{m.get('coordinator_model', '')}\", subagents \"{m.get('subagent_model', '')}\", "
                      f"{len(m.get('regraded') or [])} gradings graded again.")
    md.append("")

    # 9. Limits.
    md += ["## 9. Read with these limits", "",
           "- These sixteen questions are the ones whose round-5 results were read before EBD was changed. The round shows whether the change "
           "does what it was meant to do on them; it does not show how the new EBD does on questions nobody looked at.",
           "- One run per question and version, on Haiku 5.5 only. Between two runs of the same unchanged pipeline a report's score moved by "
           "about 7 points on average in the earlier rounds, so a single question's difference says little.",
           "- The old reports were generated earlier on the same day (round 5); they were not generated again.",
           "- Two judges, Fable 5.2 and Astra; Neon did not grade this round. The Claude coordinator prepared the round and knew the key; its "
           "subagents received only the rules, the pair id and the file paths.",
           "- The comparison with the baseline uses the baseline's round-5 grades (section 4).",
           "- The columns and lists without Q14 and Q22, the row with both places weighted equally and \"In short\" were added after the grades "
           "were in, because the two refusals dominate every average over the sixteen pairs. The claim and its rule were not changed.",
           "- The judges graded correctness only against the rubric and the report itself and did not open links.", ""]
    (HERE / "results.md").write_text("\n".join(md), encoding="utf-8", newline="\n")

    plain = lambda s: {k: (list(x) if isinstance(x, tuple) else x) for k, x in s.items()}
    json.dump({"claim": {"verdict": v, "diff": s_all["diff"], "interval": list(s_all["ci"])},
               "without_pairs_the_old_ebd_declined": {"verdict": v_kept, **plain(s_kept)}, "all": plain(s_all),
               "new_declined": [r["rubric_id"] for r in declined_new], "lost_by_10": [r["rubric_id"] for r in lost], "won_by_10": [r["rubric_id"] for r in won],
               "slices": slices, "both_places_weighted_equally": {"all": plain(eq_all), "without_declined": plain(eq_kept)},
               "coverage": plain(cov), "coverage_without_declined": plain(cov_k), "old_minus_baseline_round5_without_declined": plain(obk),
               "report_2_advantage_without_declined": place_effect_k, "new_minus_baseline": plain(nb), "new_minus_baseline_without_declined": plain(nbk),
               "old_minus_baseline_round5": plain(ob), "regrade_mean_abs": statistics.mean(abs(x) for x in rg), "regrade_mean": statistics.mean(rg),
               "stops": stops, "axis_rows": axis_rows, "agreement": agree, "report_2_minus_report_1": plain(place),
               "criteria_counts": {"all": len(crit), "without_declined": len(crit_k), "better_than_old_without_declined": len(gained_c), "worse_than_old_without_declined": len(lost_c),
                                   "better_than_old_all": gained_all, "worse_than_old_all": lost_all, "behind_baseline": len(behind_c), "ahead_of_baseline": len(ahead_c)},
               "pairs": pairs},
              open(OUT / "summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
