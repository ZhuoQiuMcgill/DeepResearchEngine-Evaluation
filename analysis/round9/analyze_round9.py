"""Round 9: what happens when the model is weaker? (The model chosen, the previous Luna, turned
out to score higher, not lower: see the premise.) Standard library only.

Usage (from the repository root): python analysis/round9/analyze_round9.py

Background. Round 8 compared the EBD of engine commit 1e36265 with the baseline on sixteen
unused questions (Q27 to Q42) on Claude Haiku 5.5 and GPT-6 Luna. On Luna the two pipelines
were level (EBD minus baseline -0.1 points). This round runs the same sixteen questions, the
same commit and the same settings on gpt-5.6-luna, the previous Luna (2026-06; engine profile
luna56 = the luna profile with another model id). Only the model differs from the round-8
Luna runs.

The test. 32 new runs (baseline and EBD on gpt-5.6-luna, one per question) and 32 blind pairs,
graded by Fable 5.2 and Astra under the unchanged rules:
  set A, 16 pairs: EBD against the baseline, both on gpt-5.6-luna. EBD has the place it had
         in the round-8 Luna pair of the same question (report_1 in eight).
  set B, 16 pairs: the baseline on gpt-5.6-luna against the baseline on gpt-6-luna (the
         round-8 report, unchanged, under a new id). The gpt-5.6-luna report is report_1 in
         eight questions drawn at random.

Fixed before grading:
  Claim 1. On gpt-5.6-luna EBD scores higher than the baseline: confirmed if the 95% interval
           of the mean difference in set A lies above zero (both places weighted equally,
           resampling within each place).
  Claim 2. EBD's margin over the baseline is larger on the weaker model: for each question,
           the set-A difference minus the round-8 Luna difference (EBD minus baseline, with
           the round-8 grades); confirmed if the 95% bootstrap interval of the mean over the
           sixteen questions lies above zero. EBD has the same place in both pairs of a
           question, so the place cancels.
  Premise. gpt-5.6-luna is weaker on this task: shown if the 95% interval of the mean
           difference in set B (gpt-5.6-luna minus gpt-6-luna, both places weighted equally)
           lies below zero. If it is not shown, the round says what an older version does,
           not what a weaker model does.
  Also reported: each judge alone; the verdicts on criteria with a negative weight in set A;
  pairs won or lost by 10 points or more; EBD runs that declined; what the runs cost; how far
  EBD falls from gpt-6-luna to gpt-5.6-luna (set A + set B - round 8, an indication: it mixes
  two grading sessions). A run that ends in an error without a report is run again once with
  the same settings.
  Not claims: rubric axes, domains and single criteria are shown for whoever changes EBD next.

By-products: the gpt-5.6-luna baseline report of a question is graded twice in this round (in
its set-A pair and in its set-B pair, by different graders), and the gpt-6-luna baseline
report was graded in round 8 and again here. Both show how much a score moves between two
gradings.

Known limits, also fixed here: one run per cell (two runs of one unchanged pipeline differed by
about 7 points on average in the earlier rounds); sixteen questions; one older model, one
version back; two judges; the coordinator knew the key.

This script was written before any grade of this round existed. It also writes
out/criteria.csv for whoever changes EBD next.

Changed after the grades were seen (the claims, the premise, their numbers and their verdicts
are untouched; `git diff` against the pre-grading commit shows every line): the premise came
out reversed, so (1) the title and two sentences no longer call gpt-5.6-luna "weaker" or speak
of a "fall"; (2) a paragraph "What the reversed premise means" was added to section 1; (3)
section 4 got a line comparing the two baselines' reports (length, and whether length goes
with the score difference); (4) section 6 lists the criteria where the older model is ahead
as well as those where it is behind; (5) the second limit in section 8 was rewritten.
"""
import csv
import json
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round9"
OUT = HERE / "out"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "analysis"))
sys.path.insert(0, str(ROOT / "analysis" / "round5"))
from analyze import AXES, bootstrap_ci, kappa, pearson, sign_test, weighted  # noqa: E402
from analyze_round5 import ci, pc, pt  # noqa: E402

JUDGES = [("Fable 5.2", "r9-claude-code", "r8-claude-code"), ("Astra", "r9-codex", "r8-codex")]
COMMIT = "1e36265"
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


def equal_places(first, second, reps=10000, seed=20261213):
    """Mean with the two places weighted equally; interval by resampling within each place.
    `first` holds the differences of the pairs where the report of interest is report_1."""
    rng = random.Random(seed)
    means = sorted((statistics.mean(rng.choices(first, k=len(first))) + statistics.mean(rng.choices(second, k=len(second)))) / 2 for _ in range(reps))
    d = first + second
    return {"n1": len(first), "n2": len(second), "diff": (statistics.mean(first) + statistics.mean(second)) / 2,
            "ci": (means[int(0.025 * reps)], means[int(0.975 * reps) - 1]), "hi": sum(x > 0 for x in d), "lo": sum(x < 0 for x in d)}


def main():
    labels = [j[0] for j in JUDGES]
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    OUT.mkdir(exist_ok=True)
    questions = {r["rubric_id"]: r for r in read_csv(ROOT / "analysis" / "round8" / "questions.csv")}
    QS = sorted(questions, key=lambda q: int(q[1:]))
    runs = read_csv(HERE / "runs.csv")
    assert len(runs) == 64 and all(r["commit"] == COMMIT and r["researchers_ceiling"] == "20" for r in runs)
    run = {(r["rubric_id"], r["set"], r["model"], r["pipeline"]): r for r in runs}
    assert len(run) == 64 and {k[0] for k in run} == set(QS)
    runs8 = {(r["rubric_id"], r["pipeline"]): r for r in read_csv(ROOT / "analysis" / "round8" / "runs.csv") if r["model"] == "luna"}
    assert len(runs8) == 32
    rubrics = {q: {c["index"]: c for c in json.load(open(ROOT / "rubrics" / f"{q}.json", encoding="utf-8"))["criteria"]} for q in QS}
    g = {label: load(folder) for label, folder, _ in JUDGES}
    g8 = {label: load(folder) for label, _, folder in JUDGES}
    meta = {}
    for label, folder, _ in JUDGES:
        f = ROOT / "judgments" / folder / "_meta.json"
        meta[label] = json.load(open(f, encoding="utf-8")) if f.exists() else {}

    def total(grades, label, rid, q):
        idx = sorted(rubrics[q])
        return weighted([rubrics[q][i] for i in idx], [grades[label][(rid, i)] for i in idx])

    def both(rid, q, grades=None):
        return statistics.mean(total(grades or g, label, rid, q) for label in labels)

    def axis(label, rid, q, a):
        sub = [i for i in sorted(rubrics[q]) if rubrics[q][i]["axis"] == a]
        return weighted([rubrics[q][i] for i in sub], [g[label][(rid, i)] for i in sub]) if sub else None

    def negative(rid, q):
        neg = [i for i in sorted(rubrics[q]) if rubrics[q][i]["weight"] < 0]
        return statistics.mean(g[label][(rid, i)] for label in labels for i in neg) if neg else None

    def verdict(rid, i, grades=None):
        return statistics.mean((grades or g)[label][(rid, i)] for label in labels)

    rows = []
    for q in QS:
        e, b = run[(q, "A", "luna56", "ebd")], run[(q, "A", "luna56", "baseline")]
        b2, o = run[(q, "B", "luna56", "baseline")], run[(q, "B", "luna", "baseline")]
        e8, b8 = runs8[(q, "ebd")], runs8[(q, "baseline")]
        assert e["pair_id"] == b["pair_id"] and b2["pair_id"] == o["pair_id"] and b["run_id"] == b2["run_id"]
        assert o["round8_report_id"] == b8["report_id"] and e["position"] == e8["position"], q
        row = {"rubric_id": q, "domain": questions[q]["domain"], "pair_a": e["pair_id"], "pair_b": b2["pair_id"],
               "ebd_position": int(e["position"]), "new_position_b": int(b2["position"]),
               "ebd56": both(e["report_id"], q), "base56": both(b["report_id"], q),
               "base56_b": both(b2["report_id"], q), "base6_b": both(o["report_id"], q),
               "ebd6_r8": both(e8["report_id"], q, g8), "base6_r8": both(b8["report_id"], q, g8)}
        row["a"] = row["ebd56"] - row["base56"]
        row["b"] = row["base56_b"] - row["base6_b"]
        row["c"] = row["ebd6_r8"] - row["base6_r8"]
        row["a_minus_c"] = row["a"] - row["c"]
        row["ebd_fall"] = row["a"] + row["b"] - row["c"]
        for label, _, _ in JUDGES:
            row[f"a_{label}"] = total(g, label, e["report_id"], q) - total(g, label, b["report_id"], q)
            row[f"b_{label}"] = total(g, label, b2["report_id"], q) - total(g, label, o["report_id"], q)
            row[f"c_{label}"] = total(g8, label, e8["report_id"], q) - total(g8, label, b8["report_id"], q)
        ne, nb = negative(e["report_id"], q), negative(b["report_id"], q)
        row["negative_ebd"], row["negative_base"] = ne, nb
        row["a_negative"] = None if ne is None else ne - nb
        row["ebd_declined"] = e["ebd_stop_kind"] == "out_of_scope"
        row["ebd_stop_kind"] = e["ebd_stop_kind"]
        for k in ("researchers_used", "rounds", "searches", "report_words", "cost_usd", "duration_s"):
            row[f"ebd56_{k}"], row[f"base56_{k}"], row[f"ebd6_{k}"], row[f"base6_{k}"] = e[k], b[k], e8[k], b8[k]
        for a in AXES:
            da = [axis(label, e["report_id"], q, a) - axis(label, b["report_id"], q, a) for label in labels if axis(label, e["report_id"], q, a) is not None]
            db = [axis(label, b2["report_id"], q, a) - axis(label, o["report_id"], q, a) for label in labels if axis(label, b2["report_id"], q, a) is not None]
            row[f"a_axis_{a}"], row[f"b_axis_{a}"] = (statistics.mean(da) if da else None), (statistics.mean(db) if db else None)
        rows.append(row)
    assert sum(r["ebd_position"] == 1 for r in rows) == 8 and sum(r["new_position_b"] == 1 for r in rows) == 8

    with open(OUT / "question_matrix.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else "" if v is None else v) for k, v in r.items()})
    with open(OUT / "report_scores.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["report_id", "pair_id", "set", "rubric_id", "model", "pipeline", "judge", "total"] + AXES)
        for r in sorted(runs, key=lambda r: (r["pair_id"], r["position"])):
            for label in labels:
                ax = [axis(label, r["report_id"], r["rubric_id"], a) for a in AXES]
                w.writerow([r["report_id"], r["pair_id"], r["set"], r["rubric_id"], r["model"], r["pipeline"], label,
                            round(total(g, label, r["report_id"], r["rubric_id"]), 4)] + ["" if x is None else round(x, 4) for x in ax])

    crit = []
    for q in QS:
        e, b = run[(q, "A", "luna56", "ebd")], run[(q, "A", "luna56", "baseline")]
        b2, o = run[(q, "B", "luna56", "baseline")], run[(q, "B", "luna", "baseline")]
        e8, b8 = runs8[(q, "ebd")], runs8[(q, "baseline")]
        for i, c in sorted(rubrics[q].items()):
            s = 1 if c["weight"] > 0 else -1  # for a negative criterion a higher verdict is worse
            row = {"rubric_id": q, "domain": questions[q]["domain"], "criterion_index": i, "weight": c["weight"], "axis": c["axis"],
                   "baseline_56": verdict(b["report_id"], i), "ebd_56": verdict(e["report_id"], i),
                   "baseline_56_set_b": verdict(b2["report_id"], i), "baseline_6_set_b": verdict(o["report_id"], i),
                   "baseline_6_round8": verdict(b8["report_id"], i, g8), "ebd_6_round8": verdict(e8["report_id"], i, g8)}
            row["ebd_vs_baseline_56"] = s * (row["ebd_56"] - row["baseline_56"])
            row["ebd_vs_baseline_6_round8"] = s * (row["ebd_6_round8"] - row["baseline_6_round8"])
            row["model_56_vs_6"] = s * (row["baseline_56_set_b"] - row["baseline_6_set_b"])
            row["criterion"] = " ".join(c["criterion"].split())
            crit.append(row)
    with open(OUT / "criteria.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(crit[0]), lineterminator="\n")
        w.writeheader()
        for r in crit:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})

    def by_place(key, place_key):
        return [r[key] for r in rows if r[place_key] == 1], [r[key] for r in rows if r[place_key] == 2]

    claim1 = equal_places(*by_place("a", "ebd_position"))
    claim2 = summarize([r["a_minus_c"] for r in rows])
    premise = equal_places(*by_place("b", "new_position_b"))
    round8 = summarize([r["c"] for r in rows])
    fall = summarize([r["ebd_fall"] for r in rows])
    v1 = "confirmed" if claim1["ci"][0] > 0 else "not confirmed"
    w1 = "the interval lies above zero" if claim1["ci"][0] > 0 else "the interval lies below zero: EBD scores lower than the baseline" if claim1["ci"][1] < 0 else "the interval includes zero"
    v2 = "confirmed" if claim2["ci"][0] > 0 else "not confirmed"
    w2 = "the interval lies above zero" if claim2["ci"][0] > 0 else "the interval lies below zero: the margin is smaller on the weaker model" if claim2["ci"][1] < 0 else "the interval includes zero"
    vp = "shown" if premise["ci"][1] < 0 else "not shown"
    wp = ("the interval lies below zero" if premise["ci"][1] < 0 else "the interval lies above zero: the older model scores higher" if premise["ci"][0] > 0 else "the interval includes zero")
    declined = [r for r in rows if r["ebd_declined"]]
    lost, won = [r for r in rows if r["a"] <= -BIG], [r for r in rows if r["a"] >= BIG]
    negs = [r for r in rows if r["a_negative"] is not None]
    neg = summarize([r["a_negative"] for r in negs])
    one_criterion = statistics.mean(1 / sum(1 for c in rubrics[q].values() if c["weight"] > 0) for q in QS)
    regrade56 = [r["base56_b"] - r["base56"] for r in rows]
    regrade6 = [r["base6_b"] - r["base6_r8"] for r in rows]

    def mean(key):
        return statistics.mean(r[key] for r in rows)

    md = ["# Round 9: EBD and the baseline on the previous Luna (gpt-5.6-luna)", "",
          "Generated by `analysis/round9/analyze_round9.py`. Scores are the share of a rubric's weighted requirements that a report meets, as "
          "percentages; differences are in percentage points. Every score is the mean of two judges, Fable 5.2 and Astra.", "",
          f"**The test.** The sixteen questions of round 8 (Q27 to Q42), the same engine commit `{COMMIT}` and the same settings, run on gpt-5.6-luna, "
          "the previous Luna, instead of gpt-6-luna. 32 new runs, 32 blind pairs: set A is EBD against the baseline on gpt-5.6-luna; set B is the baseline "
          "on gpt-5.6-luna against the baseline on gpt-6-luna (the round-8 report).", "",
          "**Fixed before grading.** Claim 1: on gpt-5.6-luna EBD scores higher than the baseline. Claim 2: EBD's margin over the baseline is larger on "
          "gpt-5.6-luna than it was on gpt-6-luna in round 8. Premise: gpt-5.6-luna is weaker on this task. Each needs its 95% interval clear of zero.", "",
          "## 1. Result", "",
          "| | Pairs | Mean scores | Difference (points) | 95% interval | Higher / lower |", "|---|---|---|---|---|---|",
          f"| Claim 1: EBD − baseline on gpt-5.6-luna (set A) | 8 + 8 | {pc(mean('ebd56'))} vs {pc(mean('base56'))} | {pt(claim1['diff'])} | {ci(claim1['ci'])} | {claim1['hi']} / {claim1['lo']} |",
          f"| Round 8, for comparison: EBD − baseline on gpt-6-luna | 16 | {pc(mean('ebd6_r8'))} vs {pc(mean('base6_r8'))} | {pt(round8['diff'])} | {ci(round8['ci'])} | {round8['hi']} / {round8['lo']} |",
          f"| Claim 2: the margin on gpt-5.6-luna minus the margin on gpt-6-luna | 16 questions | | {pt(claim2['diff'])} | {ci(claim2['ci'])} | {claim2['hi']} / {claim2['lo']} |",
          f"| Premise: baseline on gpt-5.6-luna − baseline on gpt-6-luna (set B) | 8 + 8 | {pc(mean('base56_b'))} vs {pc(mean('base6_b'))} | {pt(premise['diff'])} | {ci(premise['ci'])} | {premise['hi']} / {premise['lo']} |",
          "",
          f"**Claim 1 (on gpt-5.6-luna EBD scores higher than the baseline): {v1}.** {pt(claim1['diff'])} points, interval {ci(claim1['ci'])}; {w1}.", "",
          f"**Claim 2 (EBD's margin is larger on the weaker model): {v2}.** {pt(claim2['diff'])} points, interval {ci(claim2['ci'])}; {w2}.", "",
          f"**Premise (gpt-5.6-luna is weaker on this task): {vp}.** {pt(premise['diff'])} points, interval {ci(premise['ci'])}; {wp}.", "",
          f"One criterion of average weight is worth about {100 * one_criterion:.0f} points on these rubrics.", "",
          ] + ([
          "**What the reversed premise means (added after grading).** The round was meant to show what a less capable model does. On these sixteen questions "
          f"the previous Luna is the stronger of the two: its baseline reports score {pt(premise['diff'])} points above gpt-6-luna's, higher in {premise['hi']} of 16 questions, "
          "and each judge alone says the same (section 3). So the round does not test a weaker model. Read the other way round, gpt-6-luna is the weaker model of the "
          f"pair, and EBD's margin over the baseline is {pt(-claim2['diff'])} points on it compared with gpt-5.6-luna, interval {ci((-claim2['ci'][1], -claim2['ci'][0]))}: "
          "no sign that EBD helps more when the model is weaker.", ""] if premise["ci"][0] > 0 else []) + [
          "### Checks", "",
          f"- EBD runs that declined the request: {len(declined)} of 16" + (" (" + ", ".join(f"{r['rubric_id']} {pt(r['a'])}" for r in declined) + ")" if declined else "") + ".",
          f"- Pairs EBD loses by {100 * BIG:.0f} points or more on gpt-5.6-luna: {len(lost)}" + (" (" + ", ".join(f"{r['rubric_id']} {pt(r['a'])}" for r in lost) + ")" if lost else "") + ".",
          f"- Pairs EBD wins by {100 * BIG:.0f} points or more on gpt-5.6-luna: {len(won)}" + (" (" + ", ".join(f"{r['rubric_id']} {pt(r['a'])}" for r in won) + ")" if won else "") + ".",
          f"- Criteria with a negative weight in set A (mean verdict, higher is worse): {statistics.mean(r['negative_ebd'] for r in negs):.3f} for EBD, "
          f"{statistics.mean(r['negative_base'] for r in negs):.3f} for the baseline; difference {neg['diff']:+.3f}, interval [{neg['ci'][0]:+.3f}, {neg['ci'][1]:+.3f}] over "
          f"{neg['n']} questions: " + ("worse for EBD." if neg["ci"][0] > 0 else "better for EBD." if neg["ci"][1] < 0 else "no difference shown."),
          f"- Change of EBD's score from gpt-6-luna to gpt-5.6-luna (set A + set B − round 8; two grading sessions, an indication): {pt(fall['diff'])} points, interval {ci(fall['ci'])}; "
          f"the baseline's change is {pt(premise['diff'])}.", ""]

    md += ["## 2. By question", "",
           "| Question | Domain | Baseline 5.6 | EBD 5.6 | A: EBD − baseline | EBD is report | Round 8: baseline 6 | EBD 6 | EBD − baseline | A − round 8 | B: baseline 5.6 | baseline 6 | 5.6 − 6 | 5.6 is report | Researchers 5.6: EBD / baseline |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['rubric_id']} | {r['domain']} | {pc(r['base56'])} | {pc(r['ebd56'])} | {pt(r['a'])} | {r['ebd_position']} | {pc(r['base6_r8'])} | {pc(r['ebd6_r8'])} | {pt(r['c'])} | "
                  f"{pt(r['a_minus_c'])} | {pc(r['base56_b'])} | {pc(r['base6_b'])} | {pt(r['b'])} | {r['new_position_b']} | {r['ebd56_researchers_used']} / {r['base56_researchers_used']} |")
    md.append("")

    md += ["## 3. By judge and by place", "", "| Slice | Count | Difference (points) | 95% interval | Higher / lower |", "|---|---|---|---|---|"]
    slices = {}

    def add(name, s, unit="pairs"):
        slices[name] = {"diff": s["diff"], "ci": list(s["ci"]), "hi": s["hi"], "lo": s["lo"]}
        n = s["n"] if "n" in s else f"{s['n1']} + {s['n2']}"
        md.append(f"| {name} | {n} {unit} | {pt(s['diff'])} | {ci(s['ci'])} | {s['hi']} / {s['lo']} |")
    for label in labels:
        add(f"Claim 1, {label} alone", equal_places(*by_place(f"a_{label}", "ebd_position")))
        add(f"Claim 2, {label} alone", summarize([r[f"a_{label}"] - r[f"c_{label}"] for r in rows]), "questions")
        add(f"Premise, {label} alone", equal_places(*by_place(f"b_{label}", "new_position_b")))
    add("Set A, EBD is report_1", summarize([r["a"] for r in rows if r["ebd_position"] == 1]))
    add("Set A, EBD is report_2", summarize([r["a"] for r in rows if r["ebd_position"] == 2]))
    add("Set B, gpt-5.6-luna is report_1", summarize([r["b"] for r in rows if r["new_position_b"] == 1]))
    add("Set B, gpt-5.6-luna is report_2", summarize([r["b"] for r in rows if r["new_position_b"] == 2]))
    md += ["", "Two gradings of the same report. The gpt-5.6-luna baseline report of a question was graded in its set-A pair and again in its set-B pair: "
           f"its two scores differ by {100 * statistics.mean(abs(x) for x in regrade56):.1f} points on average ({100 * max(abs(x) for x in regrade56):.1f} at most; set B minus set A "
           f"{pt(statistics.mean(regrade56))} on average). The gpt-6-luna baseline report was graded in round 8 and again in set B: {100 * statistics.mean(abs(x) for x in regrade6):.1f} "
           f"points on average ({100 * max(abs(x) for x in regrade6):.1f} at most; this round minus round 8 {pt(statistics.mean(regrade6))}). Both include the place of the report in its pair.", ""]

    r8all = read_csv(ROOT / "analysis" / "round8" / "runs.csv")
    cols = [("gpt-5.6-luna: baseline", [x for x in runs if x["set"] == "A" and x["pipeline"] == "baseline"]),
            ("gpt-5.6-luna: EBD", [x for x in runs if x["set"] == "A" and x["pipeline"] == "ebd"]),
            ("gpt-6-luna: baseline (round 8)", [x for x in r8all if x["model"] == "luna" and x["pipeline"] == "baseline"]),
            ("gpt-6-luna: EBD (round 8)", [x for x in r8all if x["model"] == "luna" and x["pipeline"] == "ebd"])]

    def line(name, k, f="{:.1f}"):
        cells = []
        for _, rs in cols:
            vals = [float(x[k]) for x in rs if x.get(k, "") != ""]
            cells.append(f.format(statistics.mean(vals)) if vals else "–")
        return f"| {name} | " + " | ".join(cells) + " |"
    md += ["## 4. What the runs did (means per run, 16 runs per column)", "",
           "| | " + " | ".join(c for c, _ in cols) + " |", "|---|---|---|---|---|",
           line("Researchers", "researchers_used"), line("Researchers in the first round", "researchers_first_round"), line("Rounds", "rounds"),
           line("Searches", "searches"), line("Report words", "report_words", "{:.0f}"), line("Cost (USD)", "cost_usd", "{:.3f}"), line("Time (s)", "duration_s", "{:.0f}"),
           line("EBD: necessary goals", "ebd_necessary_goals"), line("EBD: necessary goals exhausted or disputed at the stop", "ebd_necessary_goals_exhausted_or_disputed", "{:.2f}"),
           line("EBD: essential questions", "ebd_essential_questions"), line("EBD: essential questions unanswered at the stop", "ebd_essential_questions_unanswered", "{:.2f}"), ""]
    e56 = cols[1][1]
    stops = {}
    for x in e56:
        stops[x["ebd_stop_kind"]] = stops.get(x["ebd_stop_kind"], 0) + 1
    md += [f"- gpt-5.6-luna, EBD: stops " + ", ".join(f"{k} {n}" for k, n in sorted(stops.items())) + f"; answer plan present in {sum(x['ebd_answer_plan'] == 'True' for x in e56)} of 16 runs; "
           f"runs with a recorded problem {sum(bool(x['ebd_problems']) for x in e56)}; failed researchers {sum(int(x['researchers_failed']) for x in e56)} "
           f"(baseline {sum(int(x['researchers_failed']) for x in cols[0][1])}).",
           f"- Total cost of the 32 new runs: {sum(float(x['cost_usd']) for x in cols[0][1] + e56):.2f} USD ({sum(float(x['cost_usd']) for x in e56):.2f} EBD, "
           f"{sum(float(x['cost_usd']) for x in cols[0][1]):.2f} baseline). gpt-5.6-luna costs 0.20 USD per 1M input tokens and 1.20 per 1M output tokens, gpt-6-luna 0.10 and 0.50."]
    words = [float(run[(q, "B", "luna56", "baseline")]["report_words"]) - float(run[(q, "B", "luna", "baseline")]["report_words"]) for q in QS]
    md += [f"- The two baselines (added after grading): the gpt-5.6-luna report is longer than the gpt-6-luna report in {sum(w > 0 for w in words)} of 16 questions, by "
           f"{statistics.mean(words):.0f} words on average. Across the questions the extra length does not go with the extra score (correlation "
           f"{pearson(words, [r['b'] for r in rows]):+.2f}), so length alone does not explain the older model's lead. Why the older model scores higher was not tested.", ""]

    md += ["## 5. By rubric axis (points; questions where the axis exists)", "", "| Axis | A: EBD − baseline on gpt-5.6-luna | 95% interval | B: gpt-5.6-luna − gpt-6-luna (baseline) | 95% interval | Questions |", "|---|---|---|---|---|---|"]
    axis_rows = []
    for a in AXES:
        va = [r[f"a_axis_{a}"] for r in rows if r[f"a_axis_{a}"] is not None]
        vb = [r[f"b_axis_{a}"] for r in rows if r[f"b_axis_{a}"] is not None]
        axis_rows.append({"axis": a, "a": statistics.mean(va) if va else None, "a_ci": list(bootstrap_ci(va)) if len(va) > 1 else None,
                          "b": statistics.mean(vb) if vb else None, "b_ci": list(bootstrap_ci(vb)) if len(vb) > 1 else None, "n": len(va)})
        md.append(f"| {a} | {pt(statistics.mean(va)) if va else '–'} | {ci(bootstrap_ci(va)) if len(va) > 1 else '–'} | {pt(statistics.mean(vb)) if vb else '–'} | "
                  f"{ci(bootstrap_ci(vb)) if len(vb) > 1 else '–'} | {len(va)} |")
    md += ["", "No axis was named before grading; a single axis that stands out is a lead, not a finding.", ""]

    def crit_table(sel, columns):
        out = ["| Question | # | Weight | Axis | Criterion | " + " | ".join(h for h, _ in columns) + " |", "|---|---|---|---|---|" + "---|" * len(columns)]
        for r in sel:
            t = r["criterion"].replace("|", "\\|")
            t = t if len(t) <= 170 else t[:169] + "…"
            out.append(f"| {r['rubric_id']} | {r['criterion_index']} | {r['weight']:+g} | {r['axis']} | {t} | " + " | ".join(f"{r[k]:.2f}" for _, k in columns) + " |")
        return out
    order = lambda r: (-abs(r["weight"]), int(r["rubric_id"][1:]), r["criterion_index"])
    E = 1e-9
    behind_both = sorted([r for r in crit if r["ebd_vs_baseline_56"] <= -0.5 + E and r["ebd_vs_baseline_6_round8"] <= -0.5 + E], key=order)
    ahead_both = sorted([r for r in crit if r["ebd_vs_baseline_56"] >= 0.5 - E and r["ebd_vs_baseline_6_round8"] >= 0.5 - E], key=order)
    n_behind, n_ahead = sum(r["ebd_vs_baseline_56"] <= -0.5 + E for r in crit), sum(r["ebd_vs_baseline_56"] >= 0.5 - E for r in crit)
    weaker = sorted([r for r in crit if r["model_56_vs_6"] <= -0.5 + E], key=order)
    stronger = sorted([r for r in crit if r["model_56_vs_6"] >= 0.5 - E], key=order)
    ab = [("Baseline 5.6", "baseline_56"), ("EBD 5.6", "ebd_56"), ("Baseline 6 (round 8)", "baseline_6_round8"), ("EBD 6 (round 8)", "ebd_6_round8")]
    md += ["## 6. Criteria, for whoever changes EBD next", "",
           "A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a higher verdict is worse, "
           "and the lists take that into account. `out/criteria.csv` holds every criterion.", "",
           f"Of {len(crit)} criteria, on gpt-5.6-luna EBD is behind the baseline by 0.5 or more on {n_behind} and ahead by 0.5 or more on {n_ahead}. The two lists below "
           f"hold only the criteria where the same happened on gpt-6-luna in round 8: behind on {len(behind_both)}, ahead on {len(ahead_both)}. One run per cell, so a "
           "criterion that differs on one model only is more likely run-to-run variation.", "",
           f"### EBD behind the baseline on both Luna versions ({len(behind_both)})", ""] + crit_table(behind_both, ab) + ["",
           f"### EBD ahead of the baseline on both Luna versions ({len(ahead_both)})", ""] + crit_table(ahead_both, ab) + ["",
           f"### The two baselines: gpt-5.6-luna ahead of gpt-6-luna by 0.5 or more on {len(stronger)} criteria, behind on {len(weaker)}", "",
           "The twenty with the largest weight on each side; the EBD column shows whether EBD on gpt-5.6-luna met the criterion.", "",
           f"**gpt-5.6-luna ahead ({len(stronger)})**", ""]
    bc = [("Baseline 5.6", "baseline_56_set_b"), ("Baseline 6", "baseline_6_set_b"), ("EBD 5.6", "ebd_56")]
    md += crit_table(stronger[:20], bc) + ["", f"**gpt-5.6-luna behind ({len(weaker)})**", ""] + crit_table(weaker[:20], bc) + [""]

    keys = [(r["report_id"], i) for r in runs for i in sorted(rubrics[r["rubric_id"]])]
    la, lb = labels
    va, vb = [g[la][k] for k in keys], [g[lb][k] for k in keys]
    agree = {"gradings": len(keys), "exact": sum(x == y for x, y in zip(va, vb)) / len(keys), "kappa": kappa(va, vb), "weighted_kappa": kappa(va, vb, weights="linear"),
             "r": pearson([total(g, la, r["report_id"], r["rubric_id"]) for r in runs], [total(g, lb, r["report_id"], r["rubric_id"]) for r in runs])}
    same_a = sum((r[f"a_{la}"] > 0) == (r[f"a_{lb}"] > 0) for r in rows)
    same_b = sum((r[f"b_{la}"] > 0) == (r[f"b_{lb}"] > 0) for r in rows)
    md += ["## 7. The two judges", "",
           f"{agree['gradings']} gradings each. Same verdict on {agree['exact']:.0%} of them; Cohen's κ {agree['kappa']:.2f}, linear-weighted κ "
           f"{agree['weighted_kappa']:.2f}; correlation of the 64 report scores {agree['r']:.2f}. The two judges put the same report ahead in {same_a} of the 16 set-A pairs "
           f"and in {same_b} of the 16 set-B pairs.", ""]
    for label in labels:
        m = meta[label]
        if m:
            md.append(f"- {label}: coordinator \"{m.get('coordinator_model', '')}\", subagents \"{m.get('subagent_model', '')}\", "
                      f"{len(m.get('regraded') or [])} gradings graded again.")
    md.append("")

    md += ["## 8. Read with these limits", "",
           "- One run per cell. Between two runs of the same unchanged pipeline a report's score moved by about 7 points on average in the earlier rounds, "
           "so a single pair says little; the claims rest on the sixteen questions together.",
           "- One older model, one version back (gpt-5.6-luna, 2026-06, against gpt-6-luna, 2026-09), and it is not the weaker one on this task (the "
           "premise row). gpt-5.6-luna costs twice as much per token as gpt-6-luna. What a clearly less capable model does was not tested.",
           "- Claim 2 and the fall of EBD compare this round's grades with round 8's. The same judges and rules graded both, and EBD has the same place in "
           "both pairs of a question; the two-gradings paragraph in section 3 shows how much a score moves between sessions.",
           "- EBD and the baseline are those of engine commit `1e36265`; nothing was tuned for the older model, and the prompts were written while "
           "working with the current models.",
           "- Two judges (Fable 5.2, Astra); Neon did not grade this round. The Claude coordinator prepared the round and knew the key; its subagents "
           "received only the rules, the pair id and the file paths. The round-8 reports reused in set B are public in this repository under their round-8 "
           "ids, with the key; the graders are told not to look anything up.",
           "- The judges graded correctness only against the rubric and the report itself and did not open links.", ""]
    (HERE / "results.md").write_text("\n".join(md), encoding="utf-8", newline="\n")

    plain = lambda s: {k: (list(x) if isinstance(x, tuple) else x) for k, x in s.items()}
    json.dump({"claim1": {"verdict": v1, **plain(claim1)}, "claim2": {"verdict": v2, **plain(claim2)}, "premise": {"verdict": vp, **plain(premise)},
               "round8_luna": plain(round8), "ebd_fall": plain(fall), "declined": [r["rubric_id"] for r in declined],
               "lost_by_10": [r["rubric_id"] for r in lost], "won_by_10": [r["rubric_id"] for r in won], "negative_criteria": plain(neg),
               "slices": slices, "regrade_baseline56_mean_abs": statistics.mean(abs(x) for x in regrade56), "regrade_baseline6_mean_abs": statistics.mean(abs(x) for x in regrade6),
               "axis_rows": axis_rows, "agreement": agree,
               "criteria_counts": {"criteria": len(crit), "behind_56": n_behind, "ahead_56": n_ahead, "behind_both": len(behind_both), "ahead_both": len(ahead_both),
                                   "older_model_behind": len(weaker), "older_model_ahead": len(stronger)},
               "questions": rows},
              open(OUT / "summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
