"""Round 5: does EBD do better on broad questions? Standard library only.

Usage (from the repository root): python analysis/round5/analyze_round5.py

The guess came from the first ten questions: on the two that the benchmark labels
conceptual_breadth High, EBD scored higher than the baseline more often than on the others.
Round 5 tests it on new questions. The questions (draw_round5.py), the settings (those of
round 4) and the two claims below were fixed before any report of this round was graded, and
this script was written before the grades existed. One thing was changed during grading; see
"Changed during grading" below.

Claim 1. On the broad questions EBD scores higher than the baseline. Confirmed if the 95%
         interval of the mean difference over the broad pairs, resampling questions, lies
         above zero.
Claim 2. EBD's advantage is larger on the broad questions than on the comparison questions.
         Confirmed if the 95% interval of (mean difference, broad) minus (mean difference,
         comparison), resampling questions within each group, lies above zero.
Anything else is reported as not confirmed.

Two checks of the reason given for the guess (EBD splits a question into goals and so covers
more of it): what the run records say about goals, rounds and researchers in the two groups,
and coverage, the share of a rubric's positively weighted criteria that a judge found at
least partly met (0.5 or 1), averaged over the judges.

A judge that cannot finish. The grades are due before Antigravity's weekly quota is renewed,
and that quota may not cover all 32 pairs. The rule, also fixed before grading: Fable 5.2 and
Astra grade every pair; Neon grades the pairs in the order of their ids (a random order) as far
as its quota reaches; a pair's score is the mean of the judges that graded both of its reports
in full. If Neon does not reach every pair, the claims are also shown for the pairs all three
judges graded and for all pairs with the two complete judges.

Changed during grading (2026-12-12). When Fable 5.2 and Astra had graded all 32 pairs and Neon
the first 16, the judging became two-stage: Fable 5.2 and Astra grade first, and Neon is asked
for the rest only if their mean confirms the guess. It did not, so Neon stopped at 16 pairs.
Every score and both claims therefore use the mean of Fable 5.2 and Astra. The change was made
after an interim look at the scores, so the script also prints the claims by the rule above
(each pair scored by the judges that graded it) and for the 16 pairs Neon graded.

Scores are written as percentages and differences in percentage points. The score formula,
the bootstrap, the sign test and the agreement measures are those of round 1
(analysis/analyze.py); the question-level bootstrap is that of round 3.
"""
import csv
import json
import random
import statistics
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round5"
OUT = HERE / "out"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "analysis"))
from analyze import AXES, MODEL_LABEL, SEED, bootstrap_ci, kappa, krippendorff_interval, pearson, sign_test, weighted  # noqa: E402

JUDGES = [("Fable 5.2", "r5-claude-code"), ("Astra", "r5-codex"), ("Neon", "r5-antigravity")]
PRIMARY = ["Fable 5.2", "Astra"]  # the judges of the first stage; their mean is the score used throughout
MODELS = ["haiku", "luna"]
GROUPS = ["broad", "comparison"]
GROUP_LABEL = {"broad": "Broad (breadth High)", "comparison": "Comparison (breadth Simple)"}
STOP_TEXT = {"complete": "EBD judged the answer complete", "budget": "the ceiling was reached",
             "saturated": "a round made no progress", "researcher_failures": "researchers failed",
             "out_of_scope": "EBD declined the request as out of scope and did no research"}
# conceptual_breadth of the first ten questions, from the benchmark's data file.
BREADTH_FIRST_TEN = {"Q1": "Moderate", "Q2": "Moderate", "Q3": "High", "Q4": "High", "Q5": "Moderate",
                     "Q6": "Moderate", "Q7": "Moderate", "Q8": "Simple", "Q9": "Moderate", "Q10": "Simple"}
# Things that happened while the reports were generated and that a reader should know.
RUN_NOTES = [
    "All 64 runs finished with a report on the first attempt; none was run again.",
    "In two runs EBD did no research. On Haiku, its first step judged the request to be outside what web research can "
    "answer (Q14, a technical proposal for an audio streaming system: \"a design document that the client wants authored\"; "
    "Q22, an alternate-history timeline: \"a creative writing task\"), planned no researchers, and wrote a note of about 110 "
    "words asking the client for more detail. Both questions are in the comparison group. These are EBD's own decisions, not "
    "failed runs, so by the rule of the earlier rounds (only a run that ends in error without a report is run again) the two "
    "notes were graded as EBD's reports and count in the two claims. Because two such pairs can move a group's mean by "
    "several points, section 1 also shows the claims without them. That table was added after the runs and before any "
    "grading. EBD never declined a request in the 76 EBD runs of rounds 1 to 4.",
]


def read_csv(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


def pc(x):
    return f"{100 * x:.1f}%"


def pt(x):
    return f"{100 * x:+.1f}"


def ci(c):
    return f"[{100 * c[0]:+.1f}, {100 * c[1]:+.1f}]"


def counts(values):
    return ", ".join(f"{k} ×{v}" for k, v in sorted(Counter(values).items()))


def question_ci(rows, field, reps=10000, seed=SEED):
    """95% bootstrap interval of the mean of `field`, resampling questions instead of pairs."""
    groups = defaultdict(list)
    for r in rows:
        if r[field] is not None:
            groups[r["rubric_id"]].append(r[field])
    g = list(groups.values())
    rng = random.Random(seed)
    means = sorted(statistics.mean(x for grp in rng.choices(g, k=len(g)) for x in grp) for _ in range(reps))
    return means[int(0.025 * reps)], means[int(0.975 * reps) - 1]


def contrast_ci(rows, field, reps=10000, seed=SEED):
    """95% bootstrap interval of mean(broad) - mean(comparison), resampling questions within each group."""
    lists = {}
    for g in GROUPS:
        by_q = defaultdict(list)
        for r in rows:
            if r["group"] == g and r[field] is not None:
                by_q[r["rubric_id"]].append(r[field])
        lists[g] = list(by_q.values())
    rng = random.Random(seed)

    def mean_of(g):
        return statistics.mean(x for q in rng.choices(lists[g], k=len(lists[g])) for x in q)

    d = sorted(mean_of("broad") - mean_of("comparison") for _ in range(reps))
    return d[int(0.025 * reps)], d[int(0.975 * reps) - 1]


def summarize(rows, key="mean"):
    rows = [r for r in rows if r[f"diff_{key}"] is not None]
    e, b, d = ([r[f"{k}_{key}"] for r in rows] for k in ("ebd", "base", "diff"))
    hi, lo = sum(x > 0 for x in d), sum(x < 0 for x in d)
    return {"n": len(rows), "questions": len({r["rubric_id"] for r in rows}), "ebd": statistics.mean(e), "base": statistics.mean(b),
            "diff": statistics.mean(d), "ci": bootstrap_ci(d), "ci_q": question_ci(rows, f"diff_{key}"), "hi": hi, "lo": lo, "p": sign_test(hi, lo)}


def verdict_text(interval):
    if interval[0] > 0:
        return "confirmed", "the interval lies above zero"
    if interval[1] < 0:
        return "not confirmed", "the interval lies below zero, so the difference goes the other way"
    return "not confirmed", "the interval includes zero"


def LIMITS(meta, n_pairs, neon_pairs, all_pairs, preset_same):
    """The limits section; the judges' own notes come from their _meta.json files."""
    regraded = {d: len(m.get("regraded") or []) for d, m in meta.items()}
    return [
        "One run per question, model and pipeline. How much a report changes when the same run is repeated was not measured; "
        "between rounds 1/3 and 4 a single report's score moved by 6 to 8 points on average.",
        "There are only nine unused broad questions in the benchmark, so the broad group cannot be made larger. With "
        f"{n_pairs} pairs this round can confirm a difference of about 5 points or more on the broad questions; a smaller one "
        "stays undetected.",
        "The guess was formed after seeing the first ten questions. The questions of this round are new, and the two that gave "
        "rise to the guess (Q3, Q4) are not in it.",
        "\"Broad\" is the benchmark's own label (conceptual_breadth High); the comparison questions are labelled Simple and "
        "come from the same domains. The groups still differ in more than breadth: seven of the nine broad questions are also "
        "labelled logical_nesting Deep, against two of the seven comparison questions.",
        "The run settings are those of round 4 (ceiling 20, baseline per-round limit 10), on Haiku and Luna only. Nothing here "
        "says what happens at other settings or on other models.",
        "The judges graded correctness only against the rubric and the report itself and did not open links.",
        f"Judge models: the Claude coordinator and its subagents ran on Fable 5.2 ({regraded['r5-claude-code']} gradings graded "
        f"again). Codex was started with `gpt-6.2-astra` at reasoning effort high and reported \"{meta['r5-codex']['coordinator_model']}\" "
        f"({regraded['r5-codex']} graded again); its sandbox refused git, so the session that started it committed its files "
        f"unchanged. Antigravity ran one session with Gemini 4 Neon (High) and graded {neon_pairs} pairs; it writes its "
        "`_meta.json` after its last pair, so there is none, and its log notes one grading graded again.",
        "The Claude coordinator was the session that prepared the round and knew the key. Its subagents received only the "
        "rules, the pair id and the file paths, as the task file prescribes.",
    ] + ([] if neon_pairs == all_pairs else [
        f"Two judges carry the claims instead of three. Neon graded {neon_pairs} of the {all_pairs} pairs and stopped when the "
        "judging became two-stage; that change was made after an interim look at the scores. By the rule fixed before grading "
        f"the two claims get {'the same verdicts' if preset_same else 'different verdicts'} (section 1)."])


def main():
    labels = [j[0] for j in JUDGES]
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    OUT.mkdir(exist_ok=True)
    questions = {r["rubric_id"]: r for r in read_csv(HERE / "questions.csv")}
    QS = sorted(questions, key=lambda q: int(q[1:]))
    runs = read_csv(HERE / "runs.csv")
    by_id = {r["report_id"]: r for r in runs}
    assert len(by_id) == len(runs) == len(QS) * len(MODELS) * 2 == 64
    assert all(r["researchers_ceiling"] == "20" and r["baseline_max_per_round"] == ("10" if r["pipeline"] == "baseline" else "") for r in runs)
    assert all(r["group"] == questions[r["rubric_id"]]["group"] for r in runs)
    rubrics = {q: {c["index"]: c for c in json.load(open(ROOT / "rubrics" / f"{q}.json", encoding="utf-8"))["criteria"]} for q in QS}
    grades = {label: {} for label in labels}  # label -> (report_id, criterion_index) -> score
    meta = {}
    for label, d in JUDGES:
        # A judge that did not reach its last pair wrote no _meta.json.
        meta_file = ROOT / "judgments" / d / "_meta.json"
        meta[d] = json.load(open(meta_file, encoding="utf-8")) if meta_file.exists() else {}
        for f in sorted((ROOT / "judgments" / d).glob("P*.jsonl")):
            for line in open(f, encoding="utf-8"):
                if line.strip():
                    r = json.loads(line)
                    grades[label][(r["report_id"], r["criterion_index"])] = float(r["score"])
    pair_ids = sorted({r["pair_id"] for r in runs})
    graded = {label: {p for p in pair_ids if all((r["report_id"], i) in grades[label] for r in runs if r["pair_id"] == p
                                                 for i in rubrics[r["rubric_id"]])} for label in labels}
    for label in labels[:2]:
        assert len(graded[label]) == len(pair_ids), f"{label} graded {len(graded[label])} of {len(pair_ids)} pairs"
    neon_all = len(graded[labels[2]]) == len(pair_ids)

    def judges_of(rid):
        return [label for label in labels if by_id[rid]["pair_id"] in graded[label]]

    def total(label, rid):
        q = by_id[rid]["rubric_id"]
        idx = sorted(rubrics[q])
        return weighted([rubrics[q][i] for i in idx], [grades[label][(rid, i)] for i in idx])

    def axis(label, rid, a):
        q = by_id[rid]["rubric_id"]
        sub = [i for i in sorted(rubrics[q]) if rubrics[q][i]["axis"] == a]
        return weighted([rubrics[q][i] for i in sub], [grades[label][(rid, i)] for i in sub]) if sub else None

    def coverage(rid):
        """Share of the positively weighted criteria found at least partly met, averaged over the two judges of the first stage."""
        q = by_id[rid]["rubric_id"]
        pos = [i for i in sorted(rubrics[q]) if rubrics[q][i]["weight"] > 0]
        return statistics.mean(sum(grades[label][(rid, i)] >= 0.5 for i in pos) / len(pos) for label in PRIMARY)

    cell = {(r["rubric_id"], r["model"], r["pipeline"]): r["report_id"] for r in runs}
    assert len(cell) == 64
    pairs = []
    for q in QS:
        for m in MODELS:
            e, b = cell[(q, m, "ebd")], cell[(q, m, "baseline")]
            assert by_id[e]["pair_id"] == by_id[b]["pair_id"]
            row = {"rubric_id": q, "group": questions[q]["group"], "domain": questions[q]["domain"], "model": m,
                   "pair_id": by_id[e]["pair_id"], "ebd_report": e, "baseline_report": b}
            js = judges_of(e)
            for label in labels:
                row[f"ebd_{label}"], row[f"base_{label}"] = (total(label, e), total(label, b)) if label in js else (None, None)
                row[f"diff_{label}"] = row[f"ebd_{label}"] - row[f"base_{label}"] if label in js else None
            row["judges"] = len(js)
            # The score used throughout: the mean of the two judges of the first stage.
            row["ebd_mean"] = statistics.mean(row[f"ebd_{label}"] for label in PRIMARY)
            row["base_mean"] = statistics.mean(row[f"base_{label}"] for label in PRIMARY)
            row["diff_mean"] = row["ebd_mean"] - row["base_mean"]
            # The rule fixed before grading: the mean of the judges that graded the pair.
            row["ebd_graded"] = statistics.mean(row[f"ebd_{label}"] for label in js)
            row["base_graded"] = statistics.mean(row[f"base_{label}"] for label in js)
            row["diff_graded"] = row["ebd_graded"] - row["base_graded"]
            row["judges_ebd_higher"] = sum(row[f"diff_{label}"] > 0 for label in PRIMARY)
            row["ebd_coverage"], row["base_coverage"] = coverage(e), coverage(b)
            row["diff_coverage"] = row["ebd_coverage"] - row["base_coverage"]
            row["word_diff"] = int(by_id[e]["report_words"]) - int(by_id[b]["report_words"])
            row["ebd_position"] = int(by_id[e]["position"])
            row["ebd_researchers"], row["base_researchers"] = int(by_id[e]["researchers_used"]), int(by_id[b]["researchers_used"])
            row["ebd_rounds"], row["base_rounds"] = int(by_id[e]["rounds"]), int(by_id[b]["rounds"])
            row["ebd_goals"], row["ebd_necessary_goals"] = int(by_id[e]["ebd_goals"]), int(by_id[e]["ebd_necessary_goals"])
            row["ebd_declined"] = by_id[e]["ebd_stop_kind"] == "out_of_scope"
            for a in AXES:
                ds = [axis(label, e, a) - axis(label, b, a) for label in PRIMARY if axis(label, e, a) is not None]
                row[f"axis_{a}"] = statistics.mean(ds) if ds else None
            pairs.append(row)
    by = {(r["rubric_id"], r["model"]): r for r in pairs}
    of = {g: [r for r in pairs if r["group"] == g] for g in GROUPS}
    assert sum(r["ebd_position"] == 1 for r in pairs) * 2 == len(pairs), "EBD's place is not balanced"

    with open(OUT / "report_scores.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["report_id", "pair_id", "rubric_id", "group", "model", "pipeline", "judge", "total"] + AXES)
        for r in sorted(runs, key=lambda r: (r["pair_id"], r["pipeline"])):
            for label in judges_of(r["report_id"]):
                ax = [axis(label, r["report_id"], a) for a in AXES]
                w.writerow([r["report_id"], r["pair_id"], r["rubric_id"], r["group"], r["model"], r["pipeline"], label,
                            round(total(label, r["report_id"]), 4)] + ["" if x is None else round(x, 4) for x in ax])
    with open(OUT / "pair_matrix.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(pairs[0]), lineterminator="\n")
        w.writeheader()
        for r in pairs:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else "" if v is None else v) for k, v in r.items()})

    n_criteria = sum(len(rubrics[q]) for q in QS)
    # What one positively weighted criterion of average weight adds to a score, averaged over the rubrics.
    one_criterion = statistics.mean(1 / sum(1 for c in rubrics[q].values() if c["weight"] > 0) for q in QS)
    md = ["# Round 5: does EBD do better on broad questions?", "",
          "Generated by `analysis/round5/analyze_round5.py`. Scores are the share of a rubric's weighted requirements that a "
          "report meets, written as percentages; differences are EBD minus baseline on the same question and model, in "
          "percentage points. Every score is the mean of two judges, Fable 5.2 and Astra, unless a row says otherwise. The "
          "earlier rounds' files write the same scores on a scale from 0 to 1.", "",
          "**The guess.** Over the first ten questions EBD and the baseline came out level. On the two of them that the "
          "benchmark labels `conceptual_breadth: High` (Q3, Q4), EBD scored higher more often than on the others. The guess "
          "is that EBD, which splits a question into goals, does better on broad questions.", "",
          "**The test.** Sixteen ResearchRubrics questions not used before: all nine unused questions labelled High (the broad "
          "group) and seven labelled Simple from the same domains (the comparison group; `draw_round5.py` holds the rule, "
          "seed 691). Both pipelines ran once per question on Haiku 5.5 and GPT-6 Luna with the settings of round 4 "
          "(researcher ceiling 20, baseline per-round limit 10, commit 92f037b). The 64 reports were graded blind in 32 pairs "
          "under the unchanged rules; the judges were not told that there are two groups. EBD's "
          "report is report_1 in exactly half of the pairs (16 of 32, 8 of 16 per model, 9 of 18 broad, 7 of 14 comparison), "
          "because the earlier rounds showed that the second report of a pair scores higher.", "",
          "**The two claims, fixed before grading.** (1) On the broad questions EBD scores higher than the baseline: confirmed "
          "if the 95% interval of the mean difference, resampling questions, lies above zero. (2) EBD's advantage is larger on "
          "the broad questions than on the comparison questions: confirmed if the 95% interval of the difference between the "
          "two groups' mean differences lies above zero. Anything else is reported as not confirmed.", ""]
    neon_n = len(graded[labels[2]])
    if not neon_all:
        md += ["**The judges, and a change made during grading.** The plan fixed before grading had the three judges of the earlier "
               "rounds (Fable 5.2, Astra, Neon) and a rule for the case that Neon's quota ran out: a pair's score is the mean of the "
               f"judges that graded it. On 2026-12-12, when Fable 5.2 and Astra had graded all 32 pairs and Neon the first {neon_n} "
               "(pair ids are in random order), the judging became two-stage: Fable 5.2 and Astra grade first, and Neon is asked for "
               f"the rest only if their mean confirms the guess. It does not (section 1), so Neon stopped at {neon_n} pairs. The "
               "change was made after an interim look at these scores. Section 1 therefore also gives the claims by the rule fixed "
               f"before grading and for the {neon_n} pairs Neon graded.", ""]
    md += [f"- {n}" for n in RUN_NOTES] + ([""] if RUN_NOTES else [])

    # 1. The two claims.
    summary = {g: summarize(of[g]) for g in GROUPS}
    summary["all"] = summarize(pairs)
    contrast = summary["broad"]["diff"] - summary["comparison"]["diff"]
    contrast_interval = contrast_ci(pairs, "diff_mean")
    v1, why1 = verdict_text(summary["broad"]["ci_q"])
    v2, why2 = verdict_text(contrast_interval)
    md += ["## 1. The two claims", "",
           "| Group | Questions | Pairs | EBD | Baseline | Difference (points) | 95% interval, resampling questions | 95% interval, resampling pairs | EBD higher / lower | Sign test p |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for g in GROUPS:
        s = summary[g]
        md.append(f"| {GROUP_LABEL[g]} | {s['questions']} | {s['n']} | {pc(s['ebd'])} | {pc(s['base'])} | {pt(s['diff'])} | {ci(s['ci_q'])} | "
                  f"{ci(s['ci'])} | {s['hi']} / {s['lo']} | {s['p']:.3f} |")
    md += [f"| Broad minus comparison | | | | | {pt(contrast)} | {ci(contrast_interval)} | | | |", "",
           f"**Claim 1 (EBD scores higher on the broad questions): {v1}.** The difference is {pt(summary['broad']['diff'])} points, "
           f"interval {ci(summary['broad']['ci_q'])}; {why1}.", "",
           f"**Claim 2 (EBD's advantage is larger on broad questions than on simple ones): {v2}.** The broad group's difference "
           f"minus the comparison group's is {pt(contrast)} points, interval {ci(contrast_interval)}; {why2}.", "",
           "Resampling questions keeps a question's two models together, since two models on one question are not independent. "
           f"One criterion of average weight is worth about {100 * one_criterion:.0f} points on these rubrics.", ""]

    declined = [r for r in pairs if r["ebd_declined"]]
    without = {}
    if declined:
        kept = [r for r in pairs if not r["ebd_declined"]]
        md += ["### Without the pairs in which EBD declined the request", "",
               "EBD declined " + ", ".join(f"{r['rubric_id']} on {MODEL_LABEL[r['model']]} ({pt(r['diff_mean'])} points)" for r in declined)
               + ". Not one of the claims fixed in advance; shown because these pairs measure the refusal, not the research.", "",
               "| Group | Pairs | EBD | Baseline | Difference (points) | 95% interval, resampling questions | EBD higher / lower |", "|---|---|---|---|---|---|---|"]
        for g in GROUPS:
            s = summarize([r for r in kept if r["group"] == g])
            without[g] = {"n": s["n"], "ebd": s["ebd"], "base": s["base"], "diff": s["diff"], "ci_q": list(s["ci_q"]), "hi": s["hi"], "lo": s["lo"]}
            md.append(f"| {GROUP_LABEL[g]} | {s['n']} | {pc(s['ebd'])} | {pc(s['base'])} | {pt(s['diff'])} | {ci(s['ci_q'])} | {s['hi']} / {s['lo']} |")
        c = without["broad"]["diff"] - without["comparison"]["diff"]
        without["contrast"] = {"contrast": c, "interval": list(contrast_ci(kept, "diff_mean"))}
        md += [f"| Broad minus comparison | | | | {pt(c)} | {ci(without['contrast']['interval'])} | |", ""]

    robustness, preset_same = {}, True
    if neon_n:
        three = [r for r in pairs if r["judges"] == len(labels)]
        preset = "all 32, each pair scored by the judges that graded it (the rule fixed before grading)"
        variants = [(preset, pairs, "graded")]
        if not neon_all:
            variants += [(f"the {neon_n} pairs Neon graded, three judges", three, "graded"),
                         (f"the same {neon_n} pairs, Fable 5.2 and Astra", three, "mean")]
        md += ["### By the rule fixed before grading, and on the pairs Neon graded", "",
               "| Pairs and judges | Group | Pairs | Difference (points) | 95% interval, resampling questions | EBD higher / lower |", "|---|---|---|---|---|---|"]
        for name, rows, key in variants:
            for g in GROUPS:
                sub = [r for r in rows if r["group"] == g]
                if not sub:
                    continue
                st = summarize(sub, key)
                robustness[f"{name} | {g}"] = {"n": st["n"], "diff": st["diff"], "ci_q": list(st["ci_q"]), "hi": st["hi"], "lo": st["lo"]}
                md.append(f"| {name} | {GROUP_LABEL[g]} | {st['n']} | {pt(st['diff'])} | {ci(st['ci_q'])} | {st['hi']} / {st['lo']} |")
            if all(any(r["group"] == g for r in rows) for g in GROUPS):
                c = statistics.mean(r[f"diff_{key}"] for r in rows if r["group"] == "broad") - statistics.mean(r[f"diff_{key}"] for r in rows if r["group"] == "comparison")
                robustness[f"{name} | contrast"] = {"contrast": c, "interval": list(contrast_ci(rows, f"diff_{key}"))}
                md.append(f"| {name} | Broad minus comparison | | {pt(c)} | {ci(robustness[f'{name} | contrast']['interval'])} | |")
        p1, p2 = verdict_text(robustness[f"{preset} | broad"]["ci_q"])[0], verdict_text(robustness[f"{preset} | contrast"]["interval"])[0]
        preset_same = (p1, p2) == (v1, v2)
        md += ["", f"By the rule fixed before grading, claim 1 is {p1} and claim 2 is {p2}.", ""]

    # 2. By question.
    md += ["## 2. EBD − baseline by question and model (points)", "",
           "| Question | Group | Domain | Nesting | Exploration | " + " | ".join(MODEL_LABEL[m] for m in MODELS) + " | Mean of the two |", "|---|---|---|---|---|---|---|---|"]
    q_mean = {q: statistics.mean(by[(q, m)]["diff_mean"] for m in MODELS) for q in QS}
    for g in GROUPS:
        for q in QS:
            if questions[q]["group"] == g:
                md.append(f"| {q} | {g} | {questions[q]['domain']} | {questions[q]['logical_nesting']} | {questions[q]['exploration']} | "
                          + " | ".join(f"{pt(by[(q, m)]['diff_mean'])} ({by[(q, m)]['judges_ebd_higher']}/{len(PRIMARY)})" for m in MODELS)
                          + f" | {pt(q_mean[q])} |")
    md += ["", "In parentheses: how many of the two judges scored EBD higher. Scores of every report and judge are in `out/report_scores.csv`.", ""]
    q_sign = {}
    for g in GROUPS:
        qs = [q for q in QS if questions[q]["group"] == g]
        hi, lo = sum(q_mean[q] > 0 for q in qs), sum(q_mean[q] < 0 for q in qs)
        q_sign[g] = [hi, lo, len(qs)]
        md.append(f"- {GROUP_LABEL[g]}: averaging the two models, EBD is higher on {hi} of {len(qs)} questions and lower on {lo}.")
    md.append("")

    # 3. Per model and per judge.
    md += ["## 3. By model and by judge", "", "| Group | Model | Pairs | EBD | Baseline | Difference (points) | EBD higher / lower |", "|---|---|---|---|---|---|---|"]
    per_model = {}
    for g in GROUPS:
        for m in MODELS:
            rows = [r for r in of[g] if r["model"] == m]
            d = [r["diff_mean"] for r in rows]
            per_model[f"{g} | {m}"] = [statistics.mean(d), sum(x > 0 for x in d), sum(x < 0 for x in d)]
            md.append(f"| {GROUP_LABEL[g]} | {MODEL_LABEL[m]} | {len(rows)} | {pc(statistics.mean(r['ebd_mean'] for r in rows))} | "
                      f"{pc(statistics.mean(r['base_mean'] for r in rows))} | {pt(statistics.mean(d))} | {sum(x > 0 for x in d)} / {sum(x < 0 for x in d)} |")
    md += ["", "| Group | Judge | Pairs | EBD | Baseline | Difference (points) | 95% interval, resampling questions | EBD higher / lower |", "|---|---|---|---|---|---|---|---|"]
    per_judge = {}
    for g in GROUPS:
        for label in labels:
            s = summarize(of[g], label)
            per_judge[f"{g} | {label}"] = s
            md.append(f"| {GROUP_LABEL[g]} | {label} | {s['n']} | {pc(s['ebd'])} | {pc(s['base'])} | {pt(s['diff'])} | {ci(s['ci_q'])} | {s['hi']} / {s['lo']} |")
    md.append("")
    judge_contrast = {}
    for label in labels:
        mine = {g: [r[f"diff_{label}"] for r in of[g] if r[f"diff_{label}"] is not None] for g in GROUPS}
        if not all(mine.values()):
            continue
        c = statistics.mean(mine["broad"]) - statistics.mean(mine["comparison"])
        judge_contrast[label] = [c, list(contrast_ci(pairs, f"diff_{label}"))]
        md.append(f"- Broad minus comparison, {label} alone ({len(mine['broad'])} and {len(mine['comparison'])} pairs): {pt(c)} points, "
                  f"interval {ci(judge_contrast[label][1])}.")
    md.append("")

    # 4. The reason given for the guess.
    def avg(rs, k):
        return statistics.mean(float(r[k]) for r in rs)

    md += ["## 4. Checks of the reason: does EBD cover more of a broad question?", "",
           "### What the runs did, by group (means per run, both models)", "",
           "| Group | Pipeline | Runs | Researchers | Most in one run | Rounds | Goals EBD set | Of them necessary | Searches | Report words | Cost (USD) | Time (s) |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    effort = {}
    for g in GROUPS:
        for p in ("baseline", "ebd"):
            rs = [r for r in runs if r["group"] == g and r["pipeline"] == p]
            effort[f"{g} | {p}"] = {k: avg(rs, k) for k in ("researchers_used", "rounds", "searches", "report_words", "cost_usd", "duration_s")}
            goals = f"{avg(rs, 'ebd_goals'):.1f} | {avg(rs, 'ebd_necessary_goals'):.1f}" if p == "ebd" else "– | –"
            if p == "ebd":
                effort[f"{g} | {p}"].update({"goals": avg(rs, "ebd_goals"), "necessary_goals": avg(rs, "ebd_necessary_goals")})
            md.append(f"| {GROUP_LABEL[g]} | {p} | {len(rs)} | {avg(rs, 'researchers_used'):.1f} | {max(int(r['researchers_used']) for r in rs)} | "
                      f"{avg(rs, 'rounds'):.1f} | {goals} | {avg(rs, 'searches'):.1f} | {avg(rs, 'report_words'):.0f} | {avg(rs, 'cost_usd'):.3f} | {avg(rs, 'duration_s'):.0f} |")
    md += ["", "### Coverage", "",
           "Coverage is the share of a rubric's positively weighted criteria that a judge found at least partly met (0.5 or 1), "
           "averaged over Fable 5.2 and Astra. It counts criteria, not weights.", "",
           "| Group | Pairs | EBD | Baseline | Difference (points) | 95% interval, resampling questions | EBD higher / lower |", "|---|---|---|---|---|---|---|"]
    cover = {}
    for g in GROUPS:
        d = [r["diff_coverage"] for r in of[g]]
        cover[g] = {"ebd": statistics.mean(r["ebd_coverage"] for r in of[g]), "base": statistics.mean(r["base_coverage"] for r in of[g]),
                    "diff": statistics.mean(d), "ci_q": list(question_ci(of[g], "diff_coverage")), "hi": sum(x > 0 for x in d), "lo": sum(x < 0 for x in d)}
        md.append(f"| {GROUP_LABEL[g]} | {len(d)} | {pc(cover[g]['ebd'])} | {pc(cover[g]['base'])} | {pt(cover[g]['diff'])} | {ci(cover[g]['ci_q'])} | {cover[g]['hi']} / {cover[g]['lo']} |")
    cover_contrast = [cover["broad"]["diff"] - cover["comparison"]["diff"], list(contrast_ci(pairs, "diff_coverage"))]
    md += [f"| Broad minus comparison | | | | {pt(cover_contrast[0])} | {ci(cover_contrast[1])} | |", ""]

    # 5. Runs.
    md += ["## 5. What the runs did, by model (means per run)", "",
           "| Model | Pipeline | Runs | Researchers | Most in one run | First round | Failed researchers | Rounds | Searches | Report words | Cost (USD) | Time (s) |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in MODELS:
        for p in ("baseline", "ebd"):
            rs = [r for r in runs if r["model"] == m and r["pipeline"] == p]
            effort[f"{m} | {p}"] = {k: avg(rs, k) for k in ("researchers_used", "researchers_first_round", "rounds", "report_words", "cost_usd", "duration_s")}
            md.append(f"| {MODEL_LABEL[m]} | {p} | {len(rs)} | {avg(rs, 'researchers_used'):.1f} | {max(int(r['researchers_used']) for r in rs)} | "
                      f"{avg(rs, 'researchers_first_round'):.1f} | {sum(int(r['researchers_failed']) for r in rs)} | {avg(rs, 'rounds'):.1f} | "
                      f"{avg(rs, 'searches'):.1f} | {avg(rs, 'report_words'):.0f} | {avg(rs, 'cost_usd'):.3f} | {avg(rs, 'duration_s'):.0f} |")
    b_runs, e_runs = [r for r in runs if r["pipeline"] == "baseline"], [r for r in runs if r["pipeline"] == "ebd"]
    kinds = Counter(r["ebd_stop_kind"] for r in e_runs)
    facts = {"baseline_first_round": dict(Counter(int(r["researchers_first_round"]) for r in b_runs)),
             "baseline_over_6": sum(int(r["researchers_used"]) > 6 for r in b_runs), "ebd_over_6": sum(int(r["researchers_used"]) > 6 for r in e_runs),
             "baseline_followup": sum(int(r["rounds"]) > 1 for r in b_runs), "ebd_one_round": sum(int(r["rounds"]) == 1 for r in e_runs),
             "ebd_max": max(int(r["researchers_used"]) for r in e_runs), "ebd_stops": dict(kinds),
             "ebd_open_necessary": sum(r["ebd_necessary_goals_open_at_stop"] not in ("", "0") for r in e_runs),
             "total_cost_usd": sum(float(r["cost_usd"]) for r in runs)}
    md += ["",
           f"- Baseline, researchers planned in the first round: {counts(int(r['researchers_first_round']) for r in b_runs)}. "
           f"{facts['baseline_followup']} of {len(b_runs)} runs had a follow-up round; {facts['baseline_over_6']} used more than six researchers in all.",
           f"- EBD, researchers used: {counts(int(r['researchers_used']) for r in e_runs)}. {facts['ebd_one_round']} of {len(e_runs)} runs stopped "
           f"after their first round; {facts['ebd_over_6']} used more than six researchers; the most in one run was {facts['ebd_max']}.",
           "- Why EBD stopped: " + "; ".join(f"{STOP_TEXT[k]} in {v}" for k, v in kinds.most_common()) + ". "
           f"{facts['ebd_open_necessary']} runs stopped with a necessary goal still open.",
           f"- The 64 graded runs cost {facts['total_cost_usd']:.2f} USD in all."]
    for r in sorted(runs, key=lambda r: (int(r["rubric_id"][1:]), MODELS.index(r["model"]), r["pipeline"])):
        notes = ([f"recorded problem: {r['ebd_problems']}"] if r["ebd_problems"] else []) + \
                ([f"{r['researchers_failed']} researcher(s) failed"] if int(r["researchers_failed"]) else [])
        if notes:
            md.append(f"- {r['rubric_id']} on {MODEL_LABEL[r['model']]} ({r['pipeline']}): " + "; ".join(notes) + ".")
    md.append("")

    # 6. Breadth over all questions run with these settings.
    r4 = [r for r in read_csv(ROOT / "analysis" / "round4" / "out" / "pair_matrix.csv") if r["model"] in MODELS]
    assert len(r4) == 20 and all(r["ceiling"] == "20" for r in r4)
    pooled = [(BREADTH_FIRST_TEN[r["rubric_id"]], 4, r["rubric_id"], statistics.mean(float(r[f"diff_{label}"]) for label in PRIMARY)) for r in r4] + \
             [(questions[r["rubric_id"]]["conceptual_breadth"], 5, r["rubric_id"], r["diff_mean"]) for r in pairs]
    md += ["## 6. Breadth over all 26 questions run with these settings (rounds 4 and 5, Haiku and Luna)", "",
           "| Breadth label | Questions in round 4 | Questions in round 5 | Pairs | Difference (points) | EBD higher / lower |", "|---|---|---|---|---|---|"]
    by_breadth = {}
    for level in ("Simple", "Moderate", "High"):
        rows = [x for x in pooled if x[0] == level]
        d = [x[3] for x in rows]
        q4, q5 = sorted({x[2] for x in rows if x[1] == 4}, key=lambda q: int(q[1:])), {x[2] for x in rows if x[1] == 5}
        by_breadth[level] = [len(q4), len(q5), len(d), statistics.mean(d), sum(x > 0 for x in d), sum(x < 0 for x in d)]
        md.append(f"| {level} | {', '.join(q4) if q4 else '–'} | {len(q5)} | {len(d)} | {pt(statistics.mean(d))} | {sum(x > 0 for x in d)} / {sum(x < 0 for x in d)} |")
    md += ["", "This table is a description, not a test: Q3 and Q4 are the questions that gave rise to the guess, the two rounds were "
           "graded in separate sessions, and EBD's place in the pair was balanced only in round 5. Both rounds are scored here with "
           "Fable 5.2 and Astra, so the round 4 figures differ a little from that round's own tables, which use three judges.", ""]

    # 7. Axes.
    md += ["## 7. EBD − baseline by rubric axis (points; averaged over pairs where the axis exists)", "",
           "| Axis | Broad | Pairs | Comparison | Pairs |", "|---|---|---|---|---|"]
    axis_rows = []
    for a in AXES:
        cells = []
        for g in GROUPS:
            vals = [r[f"axis_{a}"] for r in of[g] if r[f"axis_{a}"] is not None]
            cells += [pt(statistics.mean(vals)) if vals else "–", str(len(vals))]
            axis_rows.append((a, g, statistics.mean(vals) if vals else None, len(vals)))
        md.append(f"| {a} | " + " | ".join(cells) + " |")
    md.append("")

    # 8. Agreement.
    rids = [r["report_id"] for r in runs if len(judges_of(r["report_id"])) == len(labels)]
    keys = [(rid, i) for rid in rids for i in sorted(rubrics[by_id[rid]["rubric_id"]])]
    assert not neon_all or len(keys) == n_criteria * len(MODELS) * 2
    md += ["## 8. Agreement between judges", "", f"{len(keys)} gradings per judge ({len(rids)} reports graded by all three × their rubric's criteria).", "",
           "| Judge pair | Exact agreement | Cohen's κ | Linear-weighted κ | Report-score correlation (r) |", "|---|---|---|---|---|"]
    agree = []
    for a, b in combinations(labels, 2):
        va, vb = [grades[a][k] for k in keys], [grades[b][k] for k in keys]
        agree.append((a, b, sum(x == y for x, y in zip(va, vb)) / len(keys), kappa(va, vb), kappa(va, vb, weights="linear"),
                      pearson([total(a, rid) for rid in rids], [total(b, rid) for rid in rids])))
        md.append(f"| {a} – {b} | {agree[-1][2]:.0%} | {agree[-1][3]:.2f} | {agree[-1][4]:.2f} | {agree[-1][5]:.2f} |")
    alpha = krippendorff_interval([[grades[label][k] for label in labels] for k in keys])
    md += ["", f"Krippendorff's α (interval) across the judges: **{alpha:.2f}** (0.80 in round 4).", ""]

    # 9. Bias checks.
    md += ["## 9. Bias checks", "", "| Judge | Mean score, position 1 | Mean score, position 2 | Corr. score–words |", "|---|---|---|---|"]
    bias = {}
    for label in labels:
        mine = [r for r in runs if r["pair_id"] in graded[label]]
        p1 = [total(label, r["report_id"]) for r in mine if r["position"] == "1"]
        p2 = [total(label, r["report_id"]) for r in mine if r["position"] == "2"]
        rw = pearson([total(label, r["report_id"]) for r in mine], [int(r["report_words"]) for r in mine])
        bias[label] = [statistics.mean(p1), statistics.mean(p2), rw]
        md.append(f"| {label} | {pc(statistics.mean(p1))} | {pc(statistics.mean(p2))} | {rw:+.2f} |")
    md += ["", "Position is the report's place in its pair. In this round EBD is report_1 in exactly half of the pairs, so an effect of "
           "the place cancels in every mean difference above.", "",
           "Within each pair, the score of report_2 minus the score of report_1 (points):", "",
           "| Judge | Pairs | Mean | 95% interval | report_2 higher / lower |", "|---|---|---|---|---|"]
    place = {}
    for key in labels + ["mean"]:
        d = [(1 if r["ebd_position"] == 2 else -1) * r[f"diff_{key}"] for r in pairs if r[f"diff_{key}"] is not None]
        place[key] = [len(d), statistics.mean(d), list(bootstrap_ci(d))]
        md.append(f"| {'Mean of Fable 5.2 and Astra' if key == 'mean' else key} | {len(d)} | {pt(statistics.mean(d))} | {ci(bootstrap_ci(d))} | {sum(x > 0 for x in d)} / {sum(x < 0 for x in d)} |")
    md += ["", "| Group | EBD is report_1: pairs | Difference (points) | EBD is report_2: pairs | Difference (points) |", "|---|---|---|---|---|"]
    by_position = {}
    for g in GROUPS:
        one, two = [r["diff_mean"] for r in of[g] if r["ebd_position"] == 1], [r["diff_mean"] for r in of[g] if r["ebd_position"] == 2]
        by_position[g] = [len(one), statistics.mean(one), len(two), statistics.mean(two)]
        md.append(f"| {GROUP_LABEL[g]} | {len(one)} | {pt(statistics.mean(one))} | {len(two)} | {pt(statistics.mean(two))} |")
    md += ["", "| Group | Pairs | Mean word difference (EBD − baseline) | r(score difference, word difference) |", "|---|---|---|---|"]
    words = {}
    for g in GROUPS:
        wd, sd = [r["word_diff"] for r in of[g]], [r["diff_mean"] for r in of[g]]
        words[g] = [statistics.mean(wd), pearson(sd, wd)]
        md.append(f"| {GROUP_LABEL[g]} | {len(wd)} | {statistics.mean(wd):+.0f} | {pearson(sd, wd):+.2f} |")
    md.append("")

    # 10. Criteria behind the largest differences.
    verdict = lambda rid, i: statistics.mean(grades[label][(rid, i)] for label in PRIMARY)
    md += ["## 10. Criteria behind the largest differences", "",
           "The pairs whose difference is at least 10 points in size, and in them the criteria on which the mean verdict of "
           "Fable 5.2 and Astra differs by 0.5 or more between the two reports.", "",
           "| Question | Group | Model | EBD − baseline (points) | # | Weight | Criterion | Baseline | EBD |", "|---|---|---|---|---|---|---|---|---|"]
    crit_rows = []
    for r in pairs:
        if abs(r["diff_mean"]) >= 0.10:
            for i, c in sorted(rubrics[r["rubric_id"]].items()):
                b, e = verdict(r["baseline_report"], i), verdict(r["ebd_report"], i)
                if abs(e - b) >= 0.5 - 1e-9:
                    t = " ".join(c["criterion"].split()).replace("|", "\\|")
                    t = t if len(t) <= 150 else t[:149] + "…"
                    crit_rows.append([r["rubric_id"], r["model"], i, c["weight"], b, e])
                    md.append(f"| {r['rubric_id']} | {r['group']} | {MODEL_LABEL[r['model']]} | {pt(r['diff_mean'])} | {i} | {c['weight']:+g} | {t} | {b:.2f} | {e:.2f} |")
    md.append("")

    # 11. Limits.
    md += ["## 11. Read with these limits", ""] + [f"- {x}" for x in LIMITS(meta, summary["broad"]["n"], neon_n, len(pair_ids), preset_same)] + [""]
    (HERE / "results.md").write_text("\n".join(md), encoding="utf-8", newline="\n")

    def plain(s):
        return {k: (list(v) if isinstance(v, tuple) else v) for k, v in s.items()}

    json.dump({"claims": {"claim_1": {"verdict": v1, "diff": summary["broad"]["diff"], "interval": list(summary["broad"]["ci_q"])},
                          "claim_2": {"verdict": v2, "contrast": contrast, "interval": list(contrast_interval)}},
               "pairs_graded": {label: len(graded[label]) for label in labels}, "judges_of_the_claims": PRIMARY, "by_the_rule_fixed_before_grading_and_on_neon_pairs": robustness,
               "without_pairs_where_ebd_declined": without,
               "summary": {g: plain(s) for g, s in summary.items()}, "question_mean": q_mean, "questions_higher_lower": q_sign,
               "per_model": per_model, "per_judge": {k: plain(s) for k, s in per_judge.items()}, "judge_contrast": judge_contrast,
               "effort": effort, "coverage": cover, "coverage_contrast": cover_contrast, "run_facts": facts, "by_breadth_rounds_4_and_5": by_breadth,
               "axis_rows": axis_rows, "gradings": len(keys), "agreement": agree, "alpha": alpha, "bias": bias, "report_2_minus_report_1": place,
               "diff_by_ebd_position": by_position, "words": words, "criteria_behind_largest_differences": crit_rows, "pairs": pairs},
              open(OUT / "summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
