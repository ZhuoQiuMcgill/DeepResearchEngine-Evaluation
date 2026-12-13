"""Round 7: does EBD V3's answer plan make the writer's report better? Standard library only.

Usage (from the repository root): python analysis/round7/analyze_round7.py

What changed in EBD (engine branch codex/ebd-v1-v2, commit 1e36265, "V3"): after research has
ended, one more model call (the answer planner) connects each necessary answer requirement
with cited findings and proposes a conclusion, its support, its counterevidence and a
qualification. The writer receives this plan in place of V2's bare list of requirements.
Research, notes and outline are the same as in V2; the option `answerPlanning: false` gives
the V2 writer input.

The test. V3 changes only what the writer is told, so research was not repeated. For each of
the sixteen round-6 runs (the EBD of 88ad2b6 on Haiku 5.5, questions Q11 to Q26) a harness
(engine local/round7/rewrite.ts, engine code at 1e36265) took the strategy state the run
recorded and the material and outline the run's own writer received, and called the writer
twice: once with the V2 guidance ("v2") and once with V3's guidance ("v3"). Same question,
same date, same writer model; only the guidance differs. Each pair of reports was graded
blind by Fable 5.2 and Astra under the unchanged rules; the v3 report is report_1 in exactly
half of the pairs. Neon does not grade this round.

Fixed before grading:
  Claim. On the same notes, the report written with V3's answer plan scores higher than the
         report written with the V2 guidance: confirmed if the 95% interval of the mean
         difference over the sixteen pairs lies above zero. The interval resamples the pairs
         within each place (v3 as report_1, v3 as report_2) and weights the two places
         equally, because rounds 4 to 6 showed that a report scores about 3 to 4 points
         higher as report_2. The plain bootstrap over the sixteen pairs is shown beside it.
         Anything else is reported as not confirmed.
  Checks. (1) Criteria with a negative weight (errors, unsupported claims, things to avoid):
          the plan proposes conclusions, so the mean verdict on these criteria must not be
          higher (worse) with v3; "worse" means the interval of the difference lies above zero.
          (2) Pairs the v3 report loses or wins by 10 points or more. (3) Report length.
          (4) How often the planner gave a full plan, a partial plan or none (then the v3
          writer got the V2 guidance), and what the planning call cost.
  If the planner gave no plan for a question, its pair still counts in the claim (that is
  what V3 does on that question); the difference over the pairs with a plan is also shown.

Also reported, not part of the claim:
  - The same notes and the same V2 guidance were written twice: by the round-6 run itself and
    by the harness. The difference between those two reports is what a second writing does
    to the score. The round-6 report keeps its round-6 grades, so this number also contains
    the change between two grading sessions (about 2.5 points on average in round 6).
  - The v3 report against the round-5 baseline report of the same question (two sessions).

Known limits, also fixed here: the sixteen questions are the ones whose results were read
before V2 and V3 were written; Haiku only; one writing per version; the round shows the
effect of the answer plan on the writer and nothing about research.

This script was written before any grade of this round existed. It also writes
out/criteria.csv (every criterion with the mean verdict of the two judges for the baseline,
the old EBD, the round-6 V2 report and the two round-7 reports) for whoever changes EBD next.
"""
import csv
import json
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round7"
OUT = HERE / "out"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "analysis"))
sys.path.insert(0, str(ROOT / "analysis" / "round5"))
from analyze import AXES, bootstrap_ci, kappa, pearson, sign_test, weighted  # noqa: E402
from analyze_round5 import ci, pc, pt  # noqa: E402

# label, this round's folder, round 6's folder, round 5's folder
JUDGES = [("Fable 5.2", "r7-claude-code", "r6-claude-code", "r5-claude-code"), ("Astra", "r7-codex", "r6-codex", "r5-codex")]
RESEARCH_COMMIT, WRITE_COMMIT = "88ad2b6", "1e36265"
GROUP_LABEL = {"broad": "Broad (breadth High)", "comparison": "Comparison (breadth Simple)"}
BIG = 0.10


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
    return {"n": len(d), "diff": statistics.mean(d), "ci": bootstrap_ci(d) if len(d) > 1 else (d[0], d[0]), "hi": hi, "lo": lo, "p": sign_test(hi, lo)}


def equal_places(rows, key="diff", reps=10000, seed=20261213):
    """Mean difference with the two places weighted equally; interval by resampling within each place."""
    a = [r[key] for r in rows if r["v3_position"] == 1]
    b = [r[key] for r in rows if r["v3_position"] == 2]
    if not a or not b:
        d = a or b
        return {"n1": len(a), "n2": len(b), "diff": statistics.mean(d), "ci": bootstrap_ci(d) if len(d) > 1 else (d[0], d[0])}
    rng = random.Random(seed)
    means = sorted((statistics.mean(rng.choices(a, k=len(a))) + statistics.mean(rng.choices(b, k=len(b)))) / 2 for _ in range(reps))
    return {"n1": len(a), "n2": len(b), "diff": (statistics.mean(a) + statistics.mean(b)) / 2, "ci": (means[int(0.025 * reps)], means[int(0.975 * reps) - 1])}


def verdict_text(interval):
    if interval[0] > 0:
        return "confirmed", "the interval lies above zero"
    if interval[1] < 0:
        return "not confirmed", "the interval lies below zero: the report written with the answer plan scores lower"
    return "not confirmed", "the interval includes zero"


def main():
    labels = [j[0] for j in JUDGES]
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    OUT.mkdir(exist_ok=True)
    questions = {r["rubric_id"]: r for r in read_csv(ROOT / "analysis" / "round5" / "questions.csv")}
    QS = sorted(questions, key=lambda q: int(q[1:]))
    runs = read_csv(HERE / "runs.csv")
    assert len(runs) == 32 and all(r["model"] == "haiku" and r["research_commit"] == RESEARCH_COMMIT and r["write_commit"] == WRITE_COMMIT for r in runs)
    run = {(r["rubric_id"], r["version"]): r for r in runs}
    assert len(run) == 32 and {q for q, _ in run} == set(QS)
    r6 = {r["rubric_id"]: r for r in read_csv(ROOT / "analysis" / "round6" / "runs.csv") if r["version"] == "new"}
    r5 = read_csv(ROOT / "analysis" / "round5" / "runs.csv")
    base5 = {r["rubric_id"]: r for r in r5 if r["model"] == "haiku" and r["pipeline"] == "baseline"}
    old5 = {r["rubric_id"]: r for r in r5 if r["model"] == "haiku" and r["pipeline"] == "ebd"}
    assert all(run[(q, v)]["round6_report_id"] == r6[q]["report_id"] and run[(q, v)]["research_run_id"] == r6[q]["run_id"] for q in QS for v in ("v2", "v3"))
    rubrics = {q: {c["index"]: c for c in json.load(open(ROOT / "rubrics" / f"{q}.json", encoding="utf-8"))["criteria"]} for q in QS}
    g7 = {label: load(d7) for label, d7, _, _ in JUDGES}
    g6 = {label: load(d6) for label, _, d6, _ in JUDGES}
    g5 = {label: load(d5) for label, _, _, d5 in JUDGES}
    meta = {}
    for label, d7, _, _ in JUDGES:
        f = ROOT / "judgments" / d7 / "_meta.json"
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

    def negative(grades, rid, q):
        """Mean verdict on the criteria with a negative weight (higher is worse); None if the rubric has none."""
        neg = [i for i in sorted(rubrics[q]) if rubrics[q][i]["weight"] < 0]
        return statistics.mean(grades[label][(rid, i)] for label in labels for i in neg) if neg else None

    def verdict(grades, rid, i):
        return statistics.mean(grades[label][(rid, i)] for label in labels)

    pairs = []
    for q in QS:
        a, b = run[(q, "v3")], run[(q, "v2")]
        assert a["pair_id"] == b["pair_id"]
        row = {"rubric_id": q, "group": questions[q]["group"], "domain": questions[q]["domain"], "pair_id": a["pair_id"],
               "v3_report": a["report_id"], "v2_report": b["report_id"], "v3_position": int(a["position"]),
               "plan_present": a["plan_present"] == "True", "plan_requirements": int(a["plan_requirements"]),
               "plan_proposed_conclusions": int(a["plan_proposed_conclusions"])}
        for label in labels:
            row[f"v3_{label}"], row[f"v2_{label}"] = total(g7, label, a["report_id"], q), total(g7, label, b["report_id"], q)
            row[f"diff_{label}"] = row[f"v3_{label}"] - row[f"v2_{label}"]
        row["v3"], row["v2"] = both(g7, a["report_id"], q), both(g7, b["report_id"], q)
        row["diff"] = row["v3"] - row["v2"]
        row["judges_v3_higher"] = sum(row[f"diff_{label}"] > 0 for label in labels)
        # The round-6 report: the same notes and the same V2 guidance, written by the run itself, with its round-6 grades.
        row["v2_in_round6"] = both(g6, r6[q]["report_id"], q)
        row["rewrite"] = row["v2"] - row["v2_in_round6"]
        row["baseline_in_round5"] = both(g5, base5[q]["report_id"], q)
        row["old_ebd_in_round5"] = both(g5, old5[q]["report_id"], q)
        row["v3_minus_baseline"] = row["v3"] - row["baseline_in_round5"]
        row["v2_minus_baseline"] = row["v2"] - row["baseline_in_round5"]
        row["diff_coverage"] = coverage(g7, a["report_id"], q) - coverage(g7, b["report_id"], q)
        na, nb = negative(g7, a["report_id"], q), negative(g7, b["report_id"], q)
        row["negative_v3"], row["negative_v2"] = na, nb
        row["diff_negative"] = None if na is None else na - nb
        for k in ("report_words", "report_links", "writer_output_tokens", "writer_cost_usd", "guidance_chars"):
            row[f"v3_{k}"], row[f"v2_{k}"] = a[k], b[k]
        row["planner_cost_usd"], row["planner_duration_s"] = a["planner_cost_usd"], a["planner_duration_s"]
        for ax in AXES:
            ds = [axis(g7, label, a["report_id"], q, ax) - axis(g7, label, b["report_id"], q, ax) for label in labels if axis(g7, label, a["report_id"], q, ax) is not None]
            row[f"axis_{ax}"] = statistics.mean(ds) if ds else None
        pairs.append(row)
    assert sum(r["v3_position"] == 1 for r in pairs) * 2 == len(pairs), "the v3 report's place is not balanced"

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
                ax = [axis(g7, label, r["report_id"], r["rubric_id"], a) for a in AXES]
                w.writerow([r["report_id"], r["pair_id"], r["rubric_id"], r["group"], r["version"], label,
                            round(total(g7, label, r["report_id"], r["rubric_id"]), 4)] + ["" if x is None else round(x, 4) for x in ax])

    crit = []
    for q in QS:
        a, b = run[(q, "v3")], run[(q, "v2")]
        for i, c in sorted(rubrics[q].items()):
            b5, o5, v6 = verdict(g5, base5[q]["report_id"], i), verdict(g5, old5[q]["report_id"], i), verdict(g6, r6[q]["report_id"], i)
            v2, v3 = verdict(g7, b["report_id"], i), verdict(g7, a["report_id"], i)
            s = 1 if c["weight"] > 0 else -1  # for a negative criterion a higher verdict is worse
            crit.append({"rubric_id": q, "group": questions[q]["group"], "criterion_index": i, "weight": c["weight"], "axis": c["axis"],
                         "baseline_round5": b5, "old_ebd_round5": o5, "v2_report_round6": v6, "v2_rewrite_round7": v2, "v3_round7": v3,
                         "v3_vs_v2": s * (v3 - v2), "v3_vs_baseline": s * (v3 - b5), "criterion": " ".join(c["criterion"].split())})
    with open(OUT / "criteria.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(crit[0]), lineterminator="\n")
        w.writeheader()
        for r in crit:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})

    eq, plain = equal_places(pairs), summarize([r["diff"] for r in pairs])
    v, why = verdict_text(eq["ci"])
    planned = [r for r in pairs if r["plan_present"]]
    full = [r for r in planned if r["plan_proposed_conclusions"] >= r["plan_requirements"]]
    eq_planned = equal_places(planned) if planned else None
    lost, won = [r for r in pairs if r["diff"] <= -BIG], [r for r in pairs if r["diff"] >= BIG]
    negs = [r for r in pairs if r["diff_negative"] is not None]
    neg = summarize([r["diff_negative"] for r in negs])
    neg_worse = neg["ci"][0] > 0
    one_criterion = statistics.mean(1 / sum(1 for c in rubrics[q].values() if c["weight"] > 0) for q in QS)
    v3_runs, v2_runs = [run[(q, "v3")] for q in QS], [run[(q, "v2")] for q in QS]

    def avg(rs, k):
        vals = [float(r[k]) for r in rs if r[k] != ""]
        return statistics.mean(vals) if vals else None

    md = ["# Round 7: V3's answer plan against the V2 writer input, on the same research", "",
          "Generated by `analysis/round7/analyze_round7.py`. Scores are the share of a rubric's weighted requirements that a report "
          "meets, as percentages; differences are in percentage points, the report written with V3's answer plan minus the report written "
          "with the V2 guidance, unless a column says otherwise. Every score is the mean of two judges, Fable 5.2 and Astra.", "",
          f"**What was changed.** One commit (`{WRITE_COMMIT}`) on top of V2 (`{RESEARCH_COMMIT}`), touching only `src/strategies/ebd/`. After research "
          "has ended, one more model call (the answer planner) connects each necessary answer requirement with cited findings and proposes "
          "a conclusion, its support, its counterevidence and a qualification. The writer receives this plan in place of V2's list of "
          "requirements. Research, notes and outline are the same as in V2.", "",
          "**The test.** Research was not repeated. For each of the sixteen round-6 runs (V2 on Haiku 5.5, Q11 to Q26) the writer was called "
          "twice on the notes and outline that run saved: once with the V2 guidance and once with V3's. Same question, date and writer model. "
          "Each pair was graded blind by the two judges under the unchanged rules; the V3 report is report_1 in 8 of the 16 pairs.", "",
          "**Fixed before grading.** The report written with the answer plan scores higher: confirmed if the 95% interval of the mean "
          "difference lies above zero, the interval resampling the pairs within each place and weighting the two places equally. "
          "Check: the verdicts on criteria with a negative weight must not get worse.", "",
          "## 1. Result", "",
          "| | Pairs | V3 plan | V2 guidance | Difference (points) | 95% interval | V3 higher / lower |", "|---|---|---|---|---|---|---|",
          f"| Both places weighted equally (the claim) | {eq['n1']} + {eq['n2']} | {pc(statistics.mean(r['v3'] for r in pairs))} | {pc(statistics.mean(r['v2'] for r in pairs))} | "
          f"{pt(eq['diff'])} | {ci(eq['ci'])} | {plain['hi']} / {plain['lo']} |",
          f"| Plain mean over the pairs | {plain['n']} | | | {pt(plain['diff'])} | {ci(plain['ci'])} | sign test p = {plain['p']:.3f} |"]
    if eq_planned and len(planned) < len(pairs):
        md.append(f"| Only the pairs where the planner gave a plan | {eq_planned['n1']} + {eq_planned['n2']} | {pc(statistics.mean(r['v3'] for r in planned))} | "
                  f"{pc(statistics.mean(r['v2'] for r in planned))} | {pt(eq_planned['diff'])} | {ci(eq_planned['ci'])} | "
                  f"{sum(r['diff'] > 0 for r in planned)} / {sum(r['diff'] < 0 for r in planned)} |")
    md += ["",
           f"**Claim (the report written with V3's answer plan scores higher than the one written with the V2 guidance): {v}.** "
           f"The difference is {pt(eq['diff'])} points, interval {ci(eq['ci'])}; {why}.", "",
           f"One criterion of average weight is worth about {100 * one_criterion:.0f} points on these rubrics.", "",
           "### Checks", "",
           f"- Criteria with a negative weight ({sum(1 for q in QS for c in rubrics[q].values() if c['weight'] < 0)} criteria in {len(negs)} rubrics; mean verdict, higher is worse): "
           f"{statistics.mean(r['negative_v3'] for r in negs):.3f} with the V3 plan, {statistics.mean(r['negative_v2'] for r in negs):.3f} with the V2 guidance; difference "
           f"{neg['diff']:+.3f}, interval [{neg['ci'][0]:+.3f}, {neg['ci'][1]:+.3f}]: " + ("worse with the plan." if neg_worse else "not worse with the plan."),
           f"- Pairs the V3 report loses by {100 * BIG:.0f} points or more: {len(lost)}" + (" (" + ", ".join(f"{r['rubric_id']} {pt(r['diff'])}" for r in lost) + ")" if lost else "") + ".",
           f"- Pairs the V3 report wins by {100 * BIG:.0f} points or more: {len(won)}" + (" (" + ", ".join(f"{r['rubric_id']} {pt(r['diff'])}" for r in won) + ")" if won else "") + ".",
           f"- Report length: {avg(v3_runs, 'report_words'):.0f} words with the V3 plan, {avg(v2_runs, 'report_words'):.0f} with the V2 guidance.",
           f"- The planner: a plan in {len(planned)} of 16 runs, covering every requirement in {len(full)}; no plan in {len(pairs) - len(planned)} "
           "(there the writer got the V2 guidance). "
           f"One planning call per run: {avg(v3_runs, 'planner_duration_s'):.0f} s and {avg(v3_runs, 'planner_cost_usd'):.4f} USD on average "
           f"({avg(v3_runs, 'planner_input_tokens'):.0f} input and {avg(v3_runs, 'planner_output_tokens'):.0f} output tokens). The guidance grew from "
           f"{avg(v2_runs, 'guidance_chars'):.0f} to {avg(v3_runs, 'guidance_chars'):.0f} characters.", ""]

    md += ["## 2. By question", "",
           "| Question | Group | V2 guidance | V3 plan | V3 − V2 | Fable 5.2 | Astra | V3 is report | Plan: conclusions / requirements | Words V2 → V3 | Same notes in round 6 | Baseline (round 5) |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in pairs:
        md.append(f"| {r['rubric_id']} | {r['group']} | {pc(r['v2'])} | {pc(r['v3'])} | {pt(r['diff'])} | {pt(r['diff_Fable 5.2'])} | {pt(r['diff_Astra'])} | "
                  f"{r['v3_position']} | {str(r['plan_proposed_conclusions']) + ' / ' + str(r['plan_requirements']) if r['plan_present'] else 'no plan'} | "
                  f"{r['v2_report_words']} → {r['v3_report_words']} | {pc(r['v2_in_round6'])} | {pc(r['baseline_in_round5'])} |")
    md += ["", "\"Same notes in round 6\" is the report the round-6 run itself wrote from these notes with the V2 guidance, with its round-6 grades. "
           "The baseline column is the Haiku baseline report of round 5 with its round-5 grades.", ""]

    md += ["## 3. By group, by judge and by place", "", "| Slice | Pairs | Difference (points) | 95% interval | V3 higher / lower |", "|---|---|---|---|---|"]
    slices = {}
    specs = ([(GROUP_LABEL[g], (lambda r, g=g: r["group"] == g), "diff") for g in GROUP_LABEL]
             + [(f"{label} alone", (lambda r: True), f"diff_{label}") for label in labels]
             + [("V3 report is report_1", (lambda r: r["v3_position"] == 1), "diff"), ("V3 report is report_2", (lambda r: r["v3_position"] == 2), "diff")])
    for name, keep, k in specs:
        s = summarize([r[k] for r in pairs if keep(r)])
        slices[name] = {"n": s["n"], "diff": s["diff"], "ci": list(s["ci"]), "hi": s["hi"], "lo": s["lo"]}
        md.append(f"| {name} | {s['n']} | {pt(s['diff'])} | {ci(s['ci'])} | {s['hi']} / {s['lo']} |")
    for label in labels:
        e = equal_places(pairs, f"diff_{label}")
        slices[f"{label} alone, places weighted equally"] = {"diff": e["diff"], "ci": list(e["ci"])}
        md.append(f"| {label} alone, both places weighted equally | {e['n1']} + {e['n2']} | {pt(e['diff'])} | {ci(e['ci'])} | |")
    p1, p2 = [r["diff"] for r in pairs if r["v3_position"] == 1], [r["diff"] for r in pairs if r["v3_position"] == 2]
    place_effect = (statistics.mean(p2) - statistics.mean(p1)) / 2
    cov = summarize([r["diff_coverage"] for r in pairs])
    md += ["", f"Half the gap between the last two place rows, {pt(place_effect)} points, is what being report_2 was worth in this round.", "",
           f"Coverage (share of the positively weighted criteria found at least partly met): V3 minus V2 {pt(cov['diff'])} points, interval {ci(cov['ci'])}.", ""]

    rw = [r["rewrite"] for r in pairs]
    nb, vb = equal_places(pairs, "v3_minus_baseline"), equal_places(pairs, "v2_minus_baseline")
    nbs, vbs = summarize([r["v3_minus_baseline"] for r in pairs]), summarize([r["v2_minus_baseline"] for r in pairs])
    md += ["## 4. What a second writing does, and the baseline", "",
           "The same notes and the same V2 guidance were written twice: by the round-6 run itself and by this round's harness. "
           f"Between those two reports the score moved by {100 * statistics.mean(abs(x) for x in rw):.1f} points on average ({100 * max(abs(x) for x in rw):.1f} at most), "
           f"and by {pt(statistics.mean(rw))} points with the sign kept (this round minus round 6). The round-6 report keeps its round-6 grades, so the number "
           "contains the change between two grading sessions, which alone was 2.5 points on average in round 6, and the place the report had in its pair. "
           "It is an upper bound on what a second writing of the same input changes; a difference between V2 and V3 on one question that is smaller "
           "than this says nothing.", "",
           "| Against the Haiku baseline of round 5 (two grading sessions) | Pairs | Difference (points) | 95% interval | Higher / lower |", "|---|---|---|---|---|",
           f"| V2 guidance, this round's writing − baseline | {vbs['n']} | {pt(vbs['diff'])} | {ci(vbs['ci'])} | {vbs['hi']} / {vbs['lo']} |",
           f"| V3 plan − baseline | {nbs['n']} | {pt(nbs['diff'])} | {ci(nbs['ci'])} | {nbs['hi']} / {nbs['lo']} |", "",
           "The baseline was not graded in this round, and its place in a pair was another one, so these two rows are an indication only.", ""]

    md += ["## 5. V3 − V2 by rubric axis (points; pairs where the axis exists)", "", "| Axis | Difference | 95% interval | Pairs |", "|---|---|---|---|"]
    axis_rows = []
    for a in AXES:
        vals = [r[f"axis_{a}"] for r in pairs if r[f"axis_{a}"] is not None]
        axis_rows.append({"axis": a, "diff": statistics.mean(vals) if vals else None, "ci": list(bootstrap_ci(vals)) if len(vals) > 1 else None, "n": len(vals)})
        md.append(f"| {a} | {pt(statistics.mean(vals)) if vals else '–'} | {ci(bootstrap_ci(vals)) if len(vals) > 1 else '–'} | {len(vals)} |")
    md += ["", "No axis was named before grading; a single axis that stands out is a lead, not a finding.", ""]

    def crit_table(rows, cols):
        out = ["| Question | # | Weight | Axis | Criterion | " + " | ".join(c[0] for c in cols) + " |", "|---|---|---|---|---|" + "---|" * len(cols)]
        for r in rows:
            t = r["criterion"].replace("|", "\\|")
            t = t if len(t) <= 170 else t[:169] + "…"
            out.append(f"| {r['rubric_id']} | {r['criterion_index']} | {r['weight']:+g} | {r['axis']} | {t} | " + " | ".join(f"{r[c[1]]:.2f}" for c in cols) + " |")
        return out
    order = lambda r: (-abs(r["weight"]), int(r["rubric_id"][1:]), r["criterion_index"])
    lost_c = sorted([r for r in crit if r["v3_vs_v2"] <= -0.5 + 1e-9], key=order)
    gained_c = sorted([r for r in crit if r["v3_vs_v2"] >= 0.5 - 1e-9], key=order)
    behind_c = sorted([r for r in crit if r["v3_vs_baseline"] <= -0.5 + 1e-9], key=order)
    ahead_c = sorted([r for r in crit if r["v3_vs_baseline"] >= 0.5 - 1e-9], key=order)
    wsum = lambda rs: sum(abs(r["weight"]) * r["v3_vs_v2"] for r in rs)
    three = [("V2, round 6", "v2_report_round6"), ("V2, rewritten", "v2_rewrite_round7"), ("V3", "v3_round7")]
    four = [("Baseline (round 5)", "baseline_round5")] + three
    md += ["## 6. Criteria, for whoever changes EBD next", "",
           "A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a higher "
           "verdict is worse, and the lists take that into account. \"V2, round 6\" is the round-6 run's own report from the same notes: where it "
           "agrees with \"V2, rewritten\" and V3 differs, the plan is the likelier cause; where the two V2 columns differ from each other, the "
           "writer's own variation is. `out/criteria.csv` holds every criterion.", "",
           f"Of {len(crit)} criteria the V3 report is better than the rewritten V2 report by 0.5 or more on {len(gained_c)} and worse by 0.5 or more on {len(lost_c)} "
           f"(sum of weight × change: {wsum(gained_c):+.1f} and {wsum(lost_c):+.1f}). Against the baseline of round 5 it is behind by 0.5 or more on {len(behind_c)} "
           f"and ahead on {len(ahead_c)}.", "",
           f"### Worse with the V3 plan ({len(lost_c)})", ""] + crit_table(lost_c, three) + ["",
           f"### Better with the V3 plan ({len(gained_c)})", ""] + crit_table(gained_c, three) + ["",
           f"### Still behind the baseline ({len(behind_c)})", "",
           "The baseline's verdicts are from round 5, another grading session, so a single row can be session noise.", ""] + crit_table(behind_c, four) + [""]

    keys = [(r["report_id"], i) for r in runs for i in sorted(rubrics[r["rubric_id"]])]
    la, lb = labels
    va, vb_ = [g7[la][k] for k in keys], [g7[lb][k] for k in keys]
    agree = {"gradings": len(keys), "exact": sum(x == y for x, y in zip(va, vb_)) / len(keys), "kappa": kappa(va, vb_), "weighted_kappa": kappa(va, vb_, weights="linear"),
             "r": pearson([total(g7, la, r["report_id"], r["rubric_id"]) for r in runs], [total(g7, lb, r["report_id"], r["rubric_id"]) for r in runs])}
    md += ["## 7. The two judges", "",
           f"{agree['gradings']} gradings each. Same verdict on {agree['exact']:.0%} of them; Cohen's κ {agree['kappa']:.2f}, linear-weighted κ "
           f"{agree['weighted_kappa']:.2f}; correlation of the 32 report scores {agree['r']:.2f}.", ""]
    for label in labels:
        m = meta[label]
        if m:
            md.append(f"- {label}: coordinator \"{m.get('coordinator_model', '')}\", subagents \"{m.get('subagent_model', '')}\", "
                      f"{len(m.get('regraded') or [])} gradings graded again.")
    md.append("")

    md += ["## 8. Read with these limits", "",
           "- The round measures one thing: what the answer plan does to the writer's report when the research is held fixed. It says nothing about research.",
           "- The sixteen questions are the ones whose results were read before V2 and V3 were written. Whether the effect carries over needs "
           "questions nobody has looked at, and a second model.",
           "- One writing per version and question, on Haiku 5.5. Section 4 gives the size of what a second writing changes.",
           "- The planner ran once per question. Another call could return another plan.",
           "- Two judges, Fable 5.2 and Astra; Neon did not grade this round. The Claude coordinator prepared the round and knew the key; its "
           "subagents received only the rules, the pair id and the file paths.",
           "- The judges graded correctness only against the rubric and the report itself and did not open links.", ""]
    (HERE / "results.md").write_text("\n".join(md), encoding="utf-8", newline="\n")

    plain_ = lambda s: {k: (list(x) if isinstance(x, tuple) else x) for k, x in s.items()}
    json.dump({"claim": {"verdict": v, "diff": eq["diff"], "interval": list(eq["ci"])}, "plain": plain_(plain),
               "pairs_with_a_plan": plain_(eq_planned) if eq_planned else None, "plans": {"present": len(planned), "full": len(full), "none": len(pairs) - len(planned)},
               "negative_criteria": {**plain_(neg), "worse": neg_worse}, "lost_by_10": [r["rubric_id"] for r in lost], "won_by_10": [r["rubric_id"] for r in won],
               "slices": slices, "report_2_advantage": place_effect, "coverage": plain_(cov),
               "rewrite_mean_abs": statistics.mean(abs(x) for x in rw), "rewrite_max_abs": max(abs(x) for x in rw), "rewrite_mean": statistics.mean(rw),
               "v3_minus_baseline": plain_(nbs), "v2_minus_baseline": plain_(vbs), "v3_minus_baseline_equal_places": plain_(nb), "v2_minus_baseline_equal_places": plain_(vb),
               "axis_rows": axis_rows, "agreement": agree,
               "criteria_counts": {"all": len(crit), "better_with_v3": len(gained_c), "worse_with_v3": len(lost_c), "behind_baseline": len(behind_c), "ahead_of_baseline": len(ahead_c)},
               "pairs": pairs},
              open(OUT / "summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
