"""Round 8: is the EBD of engine commit 1e36265 (V1 to V3) better than the baseline on questions
nobody looked at while it was changed? Standard library only.

Usage (from the repository root): python analysis/round8/analyze_round8.py

Background. Rounds 1 to 5 found the old EBD (engine main 92f037b) level with the baseline over
26 questions. EBD was then changed on branch codex/ebd-v1-v2: V1 (a planned refusal is reviewed
once; format limits apply only to the deliverable they name), V2 (the plan starts from answer
requirements, with essential, supporting and optional questions and a retry for unanswered
essential ones) and V3 (an answer plan for the writer). Rounds 6 and 7 tested these changes on
the sixteen questions of round 5, whose results had been read before the changes were written.
Only src/strategies/ebd/ differs from main, so the baseline is the one of the earlier rounds.

The test. Sixteen questions drawn at random (seed 691, analysis/round8/draw_round8.py) from the
46 ResearchRubrics questions not used before, each run once per pipeline on Claude Haiku 5.5
and on GPT-6 Luna from the branch head, with the settings of rounds 4 to 6 (researcher ceiling
20, the baseline may plan up to 10 researchers per round). 32 pairs (baseline, EBD) of one
question and one model, graded blind by Fable 5.2 and Astra under the unchanged rules. On one
of a question's two models EBD is report_1, on the other report_2, so a question's mean
difference is free of the place; each model has EBD in each place eight times. Neon does not
grade this round.

Fixed before grading:
  Claim. The EBD of 1e36265 scores higher than the baseline: confirmed if the 95% bootstrap
         interval of the mean difference over the sixteen questions lies above zero, where a
         question's difference is the mean over its two models and questions are resampled.
         Anything else is reported as not confirmed.
  Also reported: each model alone (16 pairs, both places weighted equally); each judge alone;
  the EBD runs that declined the request, and the claim's number without the pairs they are
  in; the verdicts on criteria with a negative weight; pairs won or lost by 10 points or more;
  what the runs cost. A run that ends in an error without a report is run again once with the
  same settings; a run in which EBD declines the request is graded as it is.
  Not claims: the rubric axes, the domains and the breadth labels are shown for whoever changes
  EBD next; none of them was named before grading.

Known limits, also fixed here: one run per cell, and between two runs of the same unchanged
pipeline a report's score moved by about 7 points on average in the earlier rounds; two models;
two judges; the result says how the whole EBD of 1e36265 compares with the baseline and
cannot say which of V1, V2 or V3 causes a difference.

This script was written before any grade of this round existed. Added on 2026-12-13 after the
grades were in, without touching the claim, its interval or its verdict: the points that the
negative criteria cost each pipeline (the check itself is the preset one), a note on the model
name in Astra's meta file, and one limit about how graders read a few criteria. It also writes
out/criteria.csv (every criterion and model with the mean verdict of the two judges for the
baseline and for EBD) for whoever changes EBD next.
"""
import csv
import json
import random
import statistics
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round8"
OUT = HERE / "out"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "analysis"))
sys.path.insert(0, str(ROOT / "analysis" / "round5"))
from analyze import AXES, bootstrap_ci, kappa, pearson, sign_test, weighted  # noqa: E402
from analyze_round5 import ci, pc, pt  # noqa: E402

JUDGES = [("Fable 5.2", "r8-claude-code"), ("Astra", "r8-codex")]
COMMIT = "1e36265"
MODELS = [("haiku", "Haiku 5.5"), ("luna", "GPT-6 Luna")]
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
    a = [r[key] for r in rows if r["ebd_position"] == 1]
    b = [r[key] for r in rows if r["ebd_position"] == 2]
    if len(a) < 2 or len(b) < 2:
        d = a + b
        return {"n1": len(a), "n2": len(b), "diff": statistics.mean(d), "ci": bootstrap_ci(d) if len(d) > 1 else (d[0], d[0])}
    rng = random.Random(seed)
    means = sorted((statistics.mean(rng.choices(a, k=len(a))) + statistics.mean(rng.choices(b, k=len(b)))) / 2 for _ in range(reps))
    return {"n1": len(a), "n2": len(b), "diff": (statistics.mean(a) + statistics.mean(b)) / 2, "ci": (means[int(0.025 * reps)], means[int(0.975 * reps) - 1])}


def verdict_text(interval):
    if interval[0] > 0:
        return "confirmed", "the interval lies above zero"
    if interval[1] < 0:
        return "not confirmed", "the interval lies below zero: EBD scores lower than the baseline"
    return "not confirmed", "the interval includes zero"


def main():
    labels = [j[0] for j in JUDGES]
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    OUT.mkdir(exist_ok=True)
    questions = {r["rubric_id"]: r for r in read_csv(HERE / "questions.csv")}
    QS = sorted(questions, key=lambda q: int(q[1:]))
    runs = read_csv(HERE / "runs.csv")
    assert len(runs) == 64 and all(r["commit"] == COMMIT and r["researchers_ceiling"] == "20" for r in runs)
    run = {(r["rubric_id"], r["model"], r["pipeline"]): r for r in runs}
    assert len(run) == 64 and {q for q, _, _ in run} == set(QS)
    rubrics = {q: {c["index"]: c for c in json.load(open(ROOT / "rubrics" / f"{q}.json", encoding="utf-8"))["criteria"]} for q in QS}
    g = {label: load(folder) for label, folder in JUDGES}
    meta = {}
    for label, folder in JUDGES:
        f = ROOT / "judgments" / folder / "_meta.json"
        meta[label] = json.load(open(f, encoding="utf-8")) if f.exists() else {}

    def total(label, rid, q):
        idx = sorted(rubrics[q])
        return weighted([rubrics[q][i] for i in idx], [g[label][(rid, i)] for i in idx])

    def both(rid, q):
        return statistics.mean(total(label, rid, q) for label in labels)

    def axis(label, rid, q, a):
        sub = [i for i in sorted(rubrics[q]) if rubrics[q][i]["axis"] == a]
        return weighted([rubrics[q][i] for i in sub], [g[label][(rid, i)] for i in sub]) if sub else None

    def coverage(rid, q):
        pos = [i for i in sorted(rubrics[q]) if rubrics[q][i]["weight"] > 0]
        return statistics.mean(sum(g[label][(rid, i)] >= 0.5 for i in pos) / len(pos) for label in labels)

    def negative(rid, q):
        neg = [i for i in sorted(rubrics[q]) if rubrics[q][i]["weight"] < 0]
        return statistics.mean(g[label][(rid, i)] for label in labels for i in neg) if neg else None

    def verdict(rid, i):
        return statistics.mean(g[label][(rid, i)] for label in labels)

    pairs = []
    for q in QS:
        for model, _ in MODELS:
            e, b = run[(q, model, "ebd")], run[(q, model, "baseline")]
            assert e["pair_id"] == b["pair_id"]
            row = {"rubric_id": q, "model": model, "domain": questions[q]["domain"], "breadth": questions[q]["conceptual_breadth"],
                   "pair_id": e["pair_id"], "ebd_report": e["report_id"], "baseline_report": b["report_id"], "ebd_position": int(e["position"])}
            for label in labels:
                row[f"ebd_{label}"], row[f"base_{label}"] = total(label, e["report_id"], q), total(label, b["report_id"], q)
                row[f"diff_{label}"] = row[f"ebd_{label}"] - row[f"base_{label}"]
            row["ebd"], row["base"] = both(e["report_id"], q), both(b["report_id"], q)
            row["diff"] = row["ebd"] - row["base"]
            row["judges_ebd_higher"] = sum(row[f"diff_{label}"] > 0 for label in labels)
            row["diff_coverage"] = coverage(e["report_id"], q) - coverage(b["report_id"], q)
            ne, nb = negative(e["report_id"], q), negative(b["report_id"], q)
            row["negative_ebd"], row["negative_base"] = ne, nb
            row["diff_negative"] = None if ne is None else ne - nb
            row["ebd_declined"] = e["ebd_stop_kind"] == "out_of_scope"
            for k in ("researchers_used", "rounds", "searches", "report_words", "cost_usd", "duration_s"):
                row[f"ebd_{k}"], row[f"base_{k}"] = e[k], b[k]
            row["ebd_stop_kind"] = e["ebd_stop_kind"]
            for a in AXES:
                ds = [axis(label, e["report_id"], q, a) - axis(label, b["report_id"], q, a) for label in labels if axis(label, e["report_id"], q, a) is not None]
                row[f"axis_{a}"] = statistics.mean(ds) if ds else None
            pairs.append(row)
    pair = {(r["rubric_id"], r["model"]): r for r in pairs}
    # The design: inside every question EBD has each place once, and each model has EBD in each place eight times.
    assert all({pair[(q, m)]["ebd_position"] for m, _ in MODELS} == {1, 2} for q in QS), "EBD's place is not balanced inside the questions"
    assert all(sum(pair[(q, m)]["ebd_position"] == 1 for q in QS) == 8 for m, _ in MODELS)

    with open(OUT / "pair_matrix.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(pairs[0]), lineterminator="\n")
        w.writeheader()
        for r in pairs:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else "" if v is None else v) for k, v in r.items()})
    with open(OUT / "report_scores.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["report_id", "pair_id", "rubric_id", "model", "pipeline", "judge", "total"] + AXES)
        for r in sorted(runs, key=lambda r: (r["pair_id"], r["pipeline"])):
            for label in labels:
                ax = [axis(label, r["report_id"], r["rubric_id"], a) for a in AXES]
                w.writerow([r["report_id"], r["pair_id"], r["rubric_id"], r["model"], r["pipeline"], label,
                            round(total(label, r["report_id"], r["rubric_id"]), 4)] + ["" if x is None else round(x, 4) for x in ax])

    crit = []
    for q in QS:
        for i, c in sorted(rubrics[q].items()):
            s = 1 if c["weight"] > 0 else -1  # for a negative criterion a higher verdict is worse
            row = {"rubric_id": q, "domain": questions[q]["domain"], "criterion_index": i, "weight": c["weight"], "axis": c["axis"]}
            for model, _ in MODELS:
                row[f"baseline_{model}"] = verdict(run[(q, model, "baseline")]["report_id"], i)
                row[f"ebd_{model}"] = verdict(run[(q, model, "ebd")]["report_id"], i)
                row[f"ebd_vs_baseline_{model}"] = s * (row[f"ebd_{model}"] - row[f"baseline_{model}"])
            row["ebd_vs_baseline"] = statistics.mean(row[f"ebd_vs_baseline_{model}"] for model, _ in MODELS)
            row["criterion"] = " ".join(c["criterion"].split())
            crit.append(row)
    with open(OUT / "criteria.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(crit[0]), lineterminator="\n")
        w.writeheader()
        for r in crit:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})

    # The claim: one number per question (mean over its two models), questions resampled.
    per_q = {q: statistics.mean(pair[(q, m)]["diff"] for m, _ in MODELS) for q in QS}
    claim = summarize([per_q[q] for q in QS])
    v, why = verdict_text(claim["ci"])
    declined = [r for r in pairs if r["ebd_declined"]]
    kept = [r for r in pairs if not r["ebd_declined"]]
    eq_kept = equal_places(kept)
    by_model = {m: equal_places([r for r in pairs if r["model"] == m]) for m, _ in MODELS}
    lost, won = [r for r in pairs if r["diff"] <= -BIG], [r for r in pairs if r["diff"] >= BIG]
    negs = [r for r in pairs if r["diff_negative"] is not None]
    neg_q = {}
    for r in negs:
        neg_q.setdefault(r["rubric_id"], []).append(r["diff_negative"])
    neg = summarize([statistics.mean(x) for x in neg_q.values()])
    one_criterion = statistics.mean(1 / sum(1 for c in rubrics[q].values() if c["weight"] > 0) for q in QS)

    def negative_cost(rid, q):
        """Points of the score that the negative criteria take from a report."""
        return sum(-c["weight"] * verdict(rid, i) for i, c in rubrics[q].items() if c["weight"] < 0) / sum(c["weight"] for c in rubrics[q].values() if c["weight"] > 0)
    neg_cost = {p: statistics.mean(negative_cost(run[(q, m, p)]["report_id"], q) for q in QS for m, _ in MODELS) for p in ("ebd", "baseline")}

    def avg(rs, k):
        vals = [float(r[k]) for r in rs if r[k] != ""]
        return statistics.mean(vals) if vals else None

    def sel(model=None, pipeline=None):
        return [r for r in runs if (model is None or r["model"] == model) and (pipeline is None or r["pipeline"] == pipeline)]

    md = ["# Round 8: the EBD of `1e36265` (V1 to V3) against the baseline, on unused questions", "",
          "Generated by `analysis/round8/analyze_round8.py`. Scores are the share of a rubric's weighted requirements that a report "
          "meets, as percentages; differences are in percentage points, EBD minus baseline on the same question and model. Every score "
          "is the mean of two judges, Fable 5.2 and Astra.", "",
          "**The test.** Sixteen questions drawn at random (seed 691) from the 46 ResearchRubrics questions not used in rounds 1 to 7, "
          f"each run once per pipeline on Haiku 5.5 and on GPT-6 Luna from engine commit `{COMMIT}` (branch `codex/ebd-v1-v2`), with the "
          "settings of rounds 4 to 6 (researcher ceiling 20). The branch differs from `main` only under `src/strategies/ebd/`, so the "
          "baseline is the one of the earlier rounds. 32 pairs, graded blind under the unchanged rules. Inside every question EBD is "
          "report_1 on one model and report_2 on the other.", "",
          "**Fixed before grading.** EBD scores higher than the baseline: confirmed if the 95% interval of the mean difference over the "
          "sixteen questions lies above zero (a question's difference is the mean over its two models; questions are resampled).", "",
          "## 1. Result", "",
          "| | Count | EBD | Baseline | Difference (points) | 95% interval | EBD higher / lower |", "|---|---|---|---|---|---|---|",
          f"| The sixteen questions (the claim) | 16 | {pc(statistics.mean(r['ebd'] for r in pairs))} | {pc(statistics.mean(r['base'] for r in pairs))} | "
          f"{pt(claim['diff'])} | {ci(claim['ci'])} | {claim['hi']} / {claim['lo']} questions |"]
    for m, name in MODELS:
        rs, e = [r for r in pairs if r["model"] == m], by_model[m]
        md.append(f"| {name}, both places weighted equally | {e['n1']} + {e['n2']} pairs | {pc(statistics.mean(r['ebd'] for r in rs))} | {pc(statistics.mean(r['base'] for r in rs))} | "
                  f"{pt(e['diff'])} | {ci(e['ci'])} | {sum(r['diff'] > 0 for r in rs)} / {sum(r['diff'] < 0 for r in rs)} pairs |")
    if declined:
        md.append(f"| Without the {len(declined)} pair(s) in which EBD declined, both places weighted equally | {eq_kept['n1']} + {eq_kept['n2']} pairs | "
                  f"{pc(statistics.mean(r['ebd'] for r in kept))} | {pc(statistics.mean(r['base'] for r in kept))} | {pt(eq_kept['diff'])} | {ci(eq_kept['ci'])} | "
                  f"{sum(r['diff'] > 0 for r in kept)} / {sum(r['diff'] < 0 for r in kept)} pairs |")
    md += ["",
           f"**Claim (the EBD of `{COMMIT}` scores higher than the baseline): {v}.** The difference is {pt(claim['diff'])} points, "
           f"interval {ci(claim['ci'])}; {why}. Sign test over the questions: p = {claim['p']:.3f}.", "",
           f"One criterion of average weight is worth about {100 * one_criterion:.0f} points on these rubrics.", "",
           "### Checks", "",
           f"- EBD runs that declined the request: {len(declined)} of 32" + (" (" + ", ".join(f"{r['rubric_id']} {r['model']} {pt(r['diff'])}" for r in declined) + ")" if declined else "") + ".",
           f"- Pairs EBD loses by {100 * BIG:.0f} points or more: {len(lost)}" + (" (" + ", ".join(f"{r['rubric_id']} {r['model']} {pt(r['diff'])}" for r in lost) + ")" if lost else "") + ".",
           f"- Pairs EBD wins by {100 * BIG:.0f} points or more: {len(won)}" + (" (" + ", ".join(f"{r['rubric_id']} {r['model']} {pt(r['diff'])}" for r in won) + ")" if won else "") + ".",
           f"- Criteria with a negative weight (mean verdict, higher is worse): {statistics.mean(r['negative_ebd'] for r in negs):.3f} for EBD, "
           f"{statistics.mean(r['negative_base'] for r in negs):.3f} for the baseline; difference {neg['diff']:+.3f}, interval [{neg['ci'][0]:+.3f}, {neg['ci'][1]:+.3f}] over "
           f"{neg['n']} questions: " + ("worse for EBD." if neg["ci"][0] > 0 else "better for EBD." if neg["ci"][1] < 0 else "no difference shown.")
           + f" In score terms the negative criteria take {100 * neg_cost['ebd']:.1f} points from an EBD report and {100 * neg_cost['baseline']:.1f} from a baseline report on average; "
           "that is already inside the scores above.", ""]

    # 2. By question.
    md += ["## 2. By question", "",
           "| Question | Domain | Breadth | Haiku: baseline | EBD | diff | EBD is report | Luna: baseline | EBD | diff | EBD is report | Question mean | Researchers EBD / baseline (Haiku, Luna) |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for q in QS:
        h, l = pair[(q, "haiku")], pair[(q, "luna")]
        md.append(f"| {q} | {questions[q]['domain']} | {questions[q]['conceptual_breadth']} | {pc(h['base'])} | {pc(h['ebd'])} | {pt(h['diff'])} | {h['ebd_position']} | "
                  f"{pc(l['base'])} | {pc(l['ebd'])} | {pt(l['diff'])} | {l['ebd_position']} | {pt(per_q[q])} | "
                  f"{h['ebd_researchers_used']} / {h['base_researchers_used']}, {l['ebd_researchers_used']} / {l['base_researchers_used']} |")
    md.append("")

    # 3. Slices.
    md += ["## 3. By judge, by place and by label", "", "| Slice | Count | Difference (points) | 95% interval | EBD higher / lower |", "|---|---|---|---|---|"]
    slices = {}

    def add(name, s, unit):
        slices[name] = {"n": s["n"], "diff": s["diff"], "ci": list(s["ci"]), "hi": s["hi"], "lo": s["lo"]}
        # With fewer than three units an interval says nothing; it is left out.
        md.append(f"| {name} | {s['n']} {unit if s['n'] > 1 else unit[:-1]} | {pt(s['diff'])} | {ci(s['ci']) if s['n'] >= 3 else '–'} | {s['hi']} / {s['lo']} |")
    for label in labels:
        add(f"{label} alone", summarize([statistics.mean(pair[(q, m)][f"diff_{label}"] for m, _ in MODELS) for q in QS]), "questions")
    add("EBD is report_1", summarize([r["diff"] for r in pairs if r["ebd_position"] == 1]), "pairs")
    add("EBD is report_2", summarize([r["diff"] for r in pairs if r["ebd_position"] == 2]), "pairs")
    for b in sorted({questions[q]["conceptual_breadth"] for q in QS}):
        add(f"Breadth {b}", summarize([per_q[q] for q in QS if questions[q]["conceptual_breadth"] == b]), "questions")
    for d in sorted({questions[q]["domain"] for q in QS}):
        add(f"Domain: {d}", summarize([per_q[q] for q in QS if questions[q]["domain"] == d]), "questions")
    p1, p2 = [r["diff"] for r in pairs if r["ebd_position"] == 1], [r["diff"] for r in pairs if r["ebd_position"] == 2]
    place_effect = (statistics.mean(p2) - statistics.mean(p1)) / 2
    cov = summarize([statistics.mean(pair[(q, m)]["diff_coverage"] for m, _ in MODELS) for q in QS])
    md += ["", f"Half the gap between the two place rows, {pt(place_effect)} points, is what being report_2 was worth in this round; it cancels inside every question. "
           "The rows by breadth and by domain hold few questions each and were not named before grading.", "",
           f"Coverage (share of the positively weighted criteria found at least partly met): EBD minus baseline {pt(cov['diff'])} points, interval {ci(cov['ci'])} over the questions.", ""]

    # 4. Runs.
    def line(name, k, f="{:.1f}"):
        cells = [avg(sel(m, p), k) for m, _ in MODELS for p in ("baseline", "ebd")]
        return f"| {name} | " + " | ".join("–" if c is None else f.format(c) for c in cells) + " |"
    md += ["## 4. What the runs did (means per run, 16 runs per column)", "",
           "| | Haiku: baseline | Haiku: EBD | Luna: baseline | Luna: EBD |", "|---|---|---|---|---|",
           line("Researchers", "researchers_used"), line("Researchers in the first round", "researchers_first_round"), line("Rounds", "rounds"),
           line("Searches", "searches"), line("Report words", "report_words", "{:.0f}"), line("Cost (USD)", "cost_usd", "{:.3f}"), line("Time (s)", "duration_s", "{:.0f}"),
           line("EBD: necessary goals", "ebd_necessary_goals"), line("EBD: necessary goals exhausted or disputed at the stop", "ebd_necessary_goals_exhausted_or_disputed", "{:.2f}"),
           line("EBD: essential questions", "ebd_essential_questions"), line("EBD: essential questions unanswered at the stop", "ebd_essential_questions_unanswered", "{:.2f}"), ""]
    for m, name in MODELS:
        e = sel(m, "ebd")
        md.append(f"- {name}, EBD: stops " + ", ".join(f"{k} {n}" for k, n in sorted(Counter(r["ebd_stop_kind"] for r in e).items()))
                  + f"; answer plan present in {sum(r['ebd_answer_plan'] == 'True' for r in e)} of {len(e)} runs; runs with a recorded problem {sum(bool(r['ebd_problems']) for r in e)}; "
                  f"failed researchers {sum(int(r['researchers_failed']) for r in e)} (baseline {sum(int(r['researchers_failed']) for r in sel(m, 'baseline'))}); "
                  f"most researchers in one run {max(int(r['researchers_used']) for r in e)} (baseline {max(int(r['researchers_used']) for r in sel(m, 'baseline'))}).")
    md.append(f"- Total cost of the 64 runs: {sum(float(r['cost_usd']) for r in runs):.2f} USD ({sum(float(r['cost_usd']) for r in sel(pipeline='ebd')):.2f} EBD, "
              f"{sum(float(r['cost_usd']) for r in sel(pipeline='baseline')):.2f} baseline).")
    md.append("")

    # 5. Axes.
    md += ["## 5. EBD − baseline by rubric axis (points; questions where the axis exists)", "", "| Axis | Difference | 95% interval | Questions | Haiku | Luna |", "|---|---|---|---|---|---|"]
    axis_rows = []
    for a in AXES:
        qv = [statistics.mean(pair[(q, m)][f"axis_{a}"] for m, _ in MODELS) for q in QS if pair[(q, "haiku")][f"axis_{a}"] is not None]
        mv = {m: [pair[(q, m)][f"axis_{a}"] for q in QS if pair[(q, m)][f"axis_{a}"] is not None] for m, _ in MODELS}
        axis_rows.append({"axis": a, "diff": statistics.mean(qv) if qv else None, "ci": list(bootstrap_ci(qv)) if len(qv) > 1 else None, "n": len(qv),
                          **{m: (statistics.mean(mv[m]) if mv[m] else None) for m, _ in MODELS}})
        md.append(f"| {a} | {pt(statistics.mean(qv)) if qv else '–'} | {ci(bootstrap_ci(qv)) if len(qv) > 1 else '–'} | {len(qv)} | "
                  + " | ".join(pt(statistics.mean(mv[m])) if mv[m] else "–" for m, _ in MODELS) + " |")
    md += ["", "No axis was named before grading; a single axis that stands out is a lead, not a finding.", ""]

    # 6. Criteria.
    def crit_table(rows):
        out = ["| Question | # | Weight | Axis | Criterion | Haiku: baseline | EBD | Luna: baseline | EBD |", "|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            t = r["criterion"].replace("|", "\\|")
            t = t if len(t) <= 170 else t[:169] + "…"
            out.append(f"| {r['rubric_id']} | {r['criterion_index']} | {r['weight']:+g} | {r['axis']} | {t} | {r['baseline_haiku']:.2f} | {r['ebd_haiku']:.2f} | {r['baseline_luna']:.2f} | {r['ebd_luna']:.2f} |")
        return out
    order = lambda r: (-abs(r["weight"]), int(r["rubric_id"][1:]), r["criterion_index"])
    behind = sorted([r for r in crit if all(r[f"ebd_vs_baseline_{m}"] <= -0.5 + 1e-9 for m, _ in MODELS)], key=order)
    ahead = sorted([r for r in crit if all(r[f"ebd_vs_baseline_{m}"] >= 0.5 - 1e-9 for m, _ in MODELS)], key=order)
    one_b = sum(1 for r in crit for m, _ in MODELS if r[f"ebd_vs_baseline_{m}"] <= -0.5 + 1e-9)
    one_a = sum(1 for r in crit for m, _ in MODELS if r[f"ebd_vs_baseline_{m}"] >= 0.5 - 1e-9)
    md += ["## 6. Criteria, for whoever changes EBD next", "",
           "A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a higher "
           "verdict is worse, and the lists take that into account. `out/criteria.csv` holds every criterion with both models.", "",
           f"Of {len(crit)} criteria on two models ({2 * len(crit)} comparisons), EBD is behind the baseline by 0.5 or more in {one_b} and ahead by 0.5 or more in {one_a}. "
           f"The lists below hold only the criteria where the same happened on both models: behind on {len(behind)}, ahead on {len(ahead)}. One run per cell, "
           "so a criterion that differs on one model only is more likely run-to-run variation.", "",
           f"### EBD behind the baseline on both models ({len(behind)})", ""] + crit_table(behind) + ["",
           f"### EBD ahead of the baseline on both models ({len(ahead)})", ""] + crit_table(ahead) + [""]

    # 7. Judges.
    keys = [(r["report_id"], i) for r in runs for i in sorted(rubrics[r["rubric_id"]])]
    la, lb = labels
    va, vb = [g[la][k] for k in keys], [g[lb][k] for k in keys]
    agree = {"gradings": len(keys), "exact": sum(x == y for x, y in zip(va, vb)) / len(keys), "kappa": kappa(va, vb), "weighted_kappa": kappa(va, vb, weights="linear"),
             "r": pearson([total(la, r["report_id"], r["rubric_id"]) for r in runs], [total(lb, r["report_id"], r["rubric_id"]) for r in runs])}
    same_sign = sum((r[f"diff_{la}"] > 0) == (r[f"diff_{lb}"] > 0) for r in pairs)
    md += ["## 7. The two judges", "",
           f"{agree['gradings']} gradings each. Same verdict on {agree['exact']:.0%} of them; Cohen's κ {agree['kappa']:.2f}, linear-weighted κ "
           f"{agree['weighted_kappa']:.2f}; correlation of the 64 report scores {agree['r']:.2f}. The two judges put the same report ahead in {same_sign} of the 32 pairs.", ""]
    for label in labels:
        m = meta[label]
        if m:
            md.append(f"- {label}: coordinator \"{m.get('coordinator_model', '')}\", subagents \"{m.get('subagent_model', '')}\", "
                      f"{len(m.get('regraded') or [])} gradings graded again.")
    md += ["", "Astra's meta file gives its model as \"GPT-6\"; the run was started with `-m gpt-6.2-astra` and reasoning effort high, and the tool's log header shows "
           "that model. In this round Astra opened its pull request itself, from a temporary checkout; the coordinating session checked that the pushed files are "
           "the ones the base validator accepted (32 of 32 pairs, 0 errors).", ""]

    md += ["## 8. Read with these limits", "",
           "- One run per cell. Between two runs of the same unchanged pipeline a report's score moved by about 7 points on average in the earlier "
           "rounds, so a single pair says little; the claim rests on the sixteen questions together.",
           "- Two models (Haiku 5.5, GPT-6 Luna) and two judges (Fable 5.2, Astra); Neon did not grade this round. The Claude coordinator prepared "
           "the round and knew the key; its subagents received only the rules, the pair id and the file paths.",
           "- The result is about the whole EBD of `1e36265`. It cannot say which of V1, V2 or V3 causes a difference; rounds 6 and 7 looked at those "
           "steps on the questions of round 5.",
           "- The sixteen questions are a random draw from the unused ones: fourteen labelled breadth Moderate and two Simple (no unused question is "
           "labelled High), five of them from Historical Analysis.",
           "- The two pairs of a question (one per model) were graded by two different graders of each judge. On a few criteria the two read the criterion "
           "differently (`judgments/r8-claude-code/_meta.json` lists the ones its graders reported). Inside a pair both reports get the same reading, so a "
           "pair's difference is not affected; the two models' scores on such a criterion are not on the same footing.",
           "- The judges graded correctness only against the rubric and the report itself and did not open links.", ""]
    (HERE / "results.md").write_text("\n".join(md), encoding="utf-8", newline="\n")

    plain = lambda s: {k: (list(x) if isinstance(x, tuple) else x) for k, x in s.items()}
    json.dump({"claim": {"verdict": v, **plain(claim)}, "by_model": {m: plain(by_model[m]) for m, _ in MODELS},
               "declined": [(r["rubric_id"], r["model"]) for r in declined], "without_declined": plain(eq_kept),
               "lost_by_10": [(r["rubric_id"], r["model"]) for r in lost], "won_by_10": [(r["rubric_id"], r["model"]) for r in won],
               "negative_criteria": plain(neg), "negative_criteria_cost_points": neg_cost, "slices": slices, "report_2_advantage": place_effect, "coverage": plain(cov),
               "per_question": per_q, "axis_rows": axis_rows, "agreement": agree, "judges_same_direction": same_sign,
               "criteria_counts": {"criteria": len(crit), "behind_single": one_b, "ahead_single": one_a, "behind_both_models": len(behind), "ahead_both_models": len(ahead)},
               "cost_usd": {"all": sum(float(r["cost_usd"]) for r in runs), "ebd": sum(float(r["cost_usd"]) for r in sel(pipeline="ebd")), "baseline": sum(float(r["cost_usd"]) for r in sel(pipeline="baseline"))},
               "pairs": pairs},
              open(OUT / "summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
