"""Round 4: the ten questions run again with a ceiling of 20 researchers. Standard library only.

Usage (from the repository root): python analysis/round4/analyze_round4.py

Reads the run tables of rounds 1, 3 and 4 (analysis/runs.csv, analysis/round3/runs.csv,
analysis/round4/runs.csv, analysis/round4/ceiling6_runs.csv), rubrics/*.json and the three
primary judges' grades of the three rounds in judgments/. Writes analysis/round4/results.md
and analysis/round4/out/*.

The score formula, the bootstrap, the sign test and the agreement measures are those of
round 1 (analysis/analyze.py); the question-level bootstrap is that of round 3.
"""
import csv
import json
import statistics
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round4"
OUT = HERE / "out"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "analysis"))
sys.path.insert(0, str(ROOT / "analysis" / "round3"))
from analyze import AXES, MODELS, MODEL_LABEL, bootstrap_ci, kappa, krippendorff_interval, pearson, sign_test, weighted  # noqa: E402
from analyze_round3 import DOMAIN, GROUPS, ODD, QS, ci, read_csv, summarize  # noqa: E402

# The same three judges in every round: (label, directories of rounds 1 and 3, directory of round 4).
JUDGES = [("Fable 5.2", ("claude-code-fable", "r3-claude-code"), "r4-claude-code"),
          ("Astra", ("codex", "r3-codex"), "r4-codex"),
          ("Neon", ("antigravity", "r3-antigravity"), "r4-antigravity")]
CEILINGS = (6, 20)
STOP_TEXT = {"complete": "EBD judged the answer complete", "budget": "the ceiling was reached",
             "saturated": "a round made no progress", "researcher_failures": "researchers failed"}


def LIMITS(meta):
    """The limits section; the judges' own notes come from their _meta.json files."""
    regraded = {d: len(m.get("regraded") or []) for d, m in meta.items()}
    return [
        "One run per question, model and pipeline at each ceiling: 20 pairs for Haiku and Luna and 10 for DeepSeek, which "
        "ran under different conditions (see round 1) and stays separate. The ten questions are one per domain.",
        "The same question was now run twice per model and pipeline, once at each ceiling, but never twice with the same "
        "settings. How much a report changes when nothing changes was still not measured, so a difference between the "
        "ceilings cannot be told apart from that.",
        "Round 4 changed three settings at once (the ceiling, the baseline's per-round limit, DeepSeek's round limit). It "
        "does not show the effect of any one of them.",
        "Round 4 ran on 2026-12-12, the same day as round 3 and three weeks after round 1. The providers' models and search "
        "results may have changed between the rounds.",
        "The judges graded correctness only against the rubric and the report itself and did not open links.",
        f"Judge models: the Claude coordinator and its 30 subagents ran on Fable 5.2 ({regraded['r4-claude-code']} gradings graded again). "
        f"Codex was started with `gpt-6.2-astra` and reported \"{meta['r4-codex']['coordinator_model']}\"; it had "
        f"{regraded['r4-codex']} gradings graded again after the validator found quotes that did not match. Antigravity ran with "
        f"Gemini 4 Neon (High) and had {regraded['r4-antigravity']} gradings graded again for the same reason; its subagents "
        "reported \"Gemini 3.1 Pro\" variants, as before.",
        "Antigravity graded its 30 pairs in three sessions (P01–P07, P08–P24, P25–P30, between 03:45 and 11:37 UTC), because "
        "its five-hour quota does not cover 30 pairs. Each session was a new coordinator with new subagents, under the same "
        "task file.",
        "The Claude coordinator was the session that prepared the round and knew the key. Its subagents received only the "
        "rules, the pair id and the file paths, as the task file prescribes.",
        "The Antigravity run committed and pushed its branch and exited before opening its pull request; the coordinating "
        "session opened it with the branch unchanged.",
    ]


def verify_ceiling6(rows):
    """The ceiling-6 pairs must come out as published for all ten questions in round 3."""
    published = json.load(open(ROOT / "analysis" / "round3" / "out" / "summary.json", encoding="utf-8"))["summary"]
    for g, ms in GROUPS.items():
        s, ref = summarize([r for r in rows if r["model"] in ms]), published[f"All ten questions | {g}"]
        assert all(abs(s[k] - ref[k]) < 1e-9 for k in ("ebd", "base", "diff")), g


def counts(values):
    return ", ".join(f"{k} ×{v}" for k, v in sorted(Counter(values).items()))


def main():
    labels = [j[0] for j in JUDGES]
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    OUT.mkdir(exist_ok=True)
    extra = {r["report_id"]: r for r in read_csv(HERE / "ceiling6_runs.csv")}
    runs = ([{**r, **extra[r["report_id"]], "round": 1, "ceiling": 6} for r in read_csv(ROOT / "analysis" / "runs.csv")]
            + [{**r, **extra[r["report_id"]], "round": 3, "ceiling": 6} for r in read_csv(ROOT / "analysis" / "round3" / "runs.csv")]
            + [{**r, "round": 4, "ceiling": 20} for r in read_csv(HERE / "runs.csv")])
    by_id = {r["report_id"]: r for r in runs}
    assert len(by_id) == len(runs) == 120
    assert all(int(r["researchers_ceiling"]) == r["ceiling"] for r in runs)
    r4 = [r for r in runs if r["round"] == 4]
    rubrics = {q: {c["index"]: c for c in json.load(open(ROOT / "rubrics" / f"{q}.json", encoding="utf-8"))["criteria"]} for q in QS}
    grades = {label: {} for label in labels}  # label -> (report_id, criterion_index) -> score
    for label, old, new in JUDGES:
        for d in (*old, new):
            for f in sorted((ROOT / "judgments" / d).glob("P*.jsonl")):
                for line in open(f, encoding="utf-8"):
                    if line.strip():
                        r = json.loads(line)
                        grades[label][(r["report_id"], r["criterion_index"])] = float(r["score"])
    for label in labels:
        missing = [(r["report_id"], i) for r in runs for i in rubrics[r["rubric_id"]] if (r["report_id"], i) not in grades[label]]
        assert not missing, f"{label}: {len(missing)} gradings missing, first {missing[0]}"

    def total(label, rid, drop=()):
        q = by_id[rid]["rubric_id"]
        idx = [i for i in sorted(rubrics[q]) if (q, i) not in drop]
        return weighted([rubrics[q][i] for i in idx], [grades[label][(rid, i)] for i in idx])

    def axis(label, rid, a):
        q = by_id[rid]["rubric_id"]
        sub = [i for i in sorted(rubrics[q]) if rubrics[q][i]["axis"] == a]
        return weighted([rubrics[q][i] for i in sub], [grades[label][(rid, i)] for i in sub]) if sub else None

    cell = {(r["ceiling"], r["rubric_id"], r["model"], r["pipeline"]): r["report_id"] for r in runs}
    assert len(cell) == 120

    def build_pairs(ceiling, drop=()):
        rows = []
        for q in QS:
            for m in MODELS:
                e, b = cell[(ceiling, q, m, "ebd")], cell[(ceiling, q, m, "baseline")]
                assert by_id[e]["pair_id"] == by_id[b]["pair_id"] and by_id[e]["round"] == by_id[b]["round"]
                row = {"ceiling": ceiling, "round": by_id[e]["round"], "rubric_id": q, "model": m, "pair_id": by_id[e]["pair_id"],
                       "ebd_report": e, "baseline_report": b}
                for label in labels:
                    row[f"ebd_{label}"], row[f"base_{label}"] = total(label, e, drop), total(label, b, drop)
                    row[f"diff_{label}"] = row[f"ebd_{label}"] - row[f"base_{label}"]
                row["ebd_mean"] = statistics.mean(row[f"ebd_{label}"] for label in labels)
                row["base_mean"] = statistics.mean(row[f"base_{label}"] for label in labels)
                row["diff_mean"] = row["ebd_mean"] - row["base_mean"]
                row["judges_ebd_higher"] = sum(row[f"diff_{label}"] > 0 for label in labels)
                row["word_diff"] = int(by_id[e]["report_words"]) - int(by_id[b]["report_words"])
                row["ebd_position"] = int(by_id[e]["position"])
                row["ebd_researchers"], row["base_researchers"] = int(by_id[e]["researchers_used"]), int(by_id[b]["researchers_used"])
                row["ebd_rounds"], row["base_rounds"] = int(by_id[e]["rounds"]), int(by_id[b]["rounds"])
                for a in AXES:
                    ds = [axis(label, e, a) - axis(label, b, a) for label in labels if axis(label, e, a) is not None]
                    row[f"axis_{a}"] = statistics.mean(ds) if ds else None
                rows.append(row)
        return rows

    pairs = {c: build_pairs(c) for c in CEILINGS}
    by = {(r["ceiling"], r["rubric_id"], r["model"]): r for c in CEILINGS for r in pairs[c]}
    verify_ceiling6(pairs[6])
    p4 = pairs[20]

    with open(OUT / "report_scores.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["report_id", "pair_id", "rubric_id", "model", "pipeline", "judge", "total"] + AXES)
        for r in sorted(r4, key=lambda r: (r["pair_id"], r["pipeline"])):
            for label in labels:
                ax = [axis(label, r["report_id"], a) for a in AXES]
                w.writerow([r["report_id"], r["pair_id"], r["rubric_id"], r["model"], r["pipeline"], label,
                            round(total(label, r["report_id"]), 4)] + ["" if x is None else round(x, 4) for x in ax])
    with open(OUT / "pair_matrix.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(p4[0]), lineterminator="\n")
        w.writeheader()
        for r in p4:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})

    md = ["# Round 4: the ten questions again, with a ceiling of 20 researchers", "",
          "Generated by `analysis/round4/analyze_round4.py`. Scores use the round-1 formula and the mean of the same three "
          "judges (Fable 5.2, Astra, Neon). A difference is EBD minus baseline on the same question and model.", "",
          "Rounds 1 and 3 ran the ten questions with a ceiling of 6 researchers per run. Round 4 ran the same ten questions "
          "again, once per question, model and pipeline, with the settings below changed. Every other recorded run setting "
          "is the same (compared key by key), and all runs are on commit 92f037b.", "",
          "| Setting | Rounds 1 and 3 | Round 4 |", "|---|---|---|",
          "| Researcher ceiling per run, both pipelines | 6 | 20 |",
          "| Baseline: most researchers the coordinator may plan in one round (`maxPerRound`) | 6 (default) | 10 |",
          "| EBD: most researchers in one round | 4 (default) | 4 (default) |",
          "| Most rounds per run (`maxRounds`), Haiku and Luna | 8 | 8 |",
          "| Most rounds per run (`maxRounds`), DeepSeek | 3 | 8 |", "",
          "The baseline's prompt was not edited. It still suggests between one and six researchers by type of question; "
          "only the number in its line \"Use at most N researchers now\" rose from 6 to 10. The 60 reports were graded "
          "blind in 30 pairs by the same three judges under the unchanged rules.", "",
          "One run failed and was run again before any grading: EBD on Q5 with DeepSeek ended with \"writer returned an "
          "empty report\" and left no report. That cell was run once more with the same settings; the second run is the "
          "graded report, and the failed run is not in `runs.csv`.", ""]

    # 1. Runs.
    def avg(rs, k):
        return statistics.mean(float(r[k]) for r in rs)

    md += ["## 1. What the runs did, at both ceilings (means per run)", "",
           "| Model | Pipeline | Ceiling | Runs | Researchers | Most in one run | First round | Failed researchers | Rounds | Searches | Report words | Cost (USD) | Time (s) |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    effort = {}
    for m in MODELS:
        for p in ("baseline", "ebd"):
            for c in CEILINGS:
                rs = [r for r in runs if r["model"] == m and r["pipeline"] == p and r["ceiling"] == c]
                effort[f"{m} | {p} | {c}"] = {k: avg(rs, k) for k in ("researchers_used", "researchers_first_round", "rounds", "report_words", "cost_usd", "duration_s")}
                md.append(f"| {MODEL_LABEL[m]} | {p} | {c} | {len(rs)} | {avg(rs, 'researchers_used'):.1f} | {max(int(r['researchers_used']) for r in rs)} | "
                          f"{avg(rs, 'researchers_first_round'):.1f} | {sum(int(r['researchers_failed']) for r in rs)} | {avg(rs, 'rounds'):.1f} | "
                          f"{avg(rs, 'searches'):.1f} | {avg(rs, 'report_words'):.0f} | {avg(rs, 'cost_usd'):.3f} | {avg(rs, 'duration_s'):.0f} |")
    md.append("")
    facts = {}
    for c in CEILINGS:
        b = [r for r in runs if r["ceiling"] == c and r["pipeline"] == "baseline"]
        e = [r for r in runs if r["ceiling"] == c and r["pipeline"] == "ebd"]
        kinds = Counter(r["ebd_stop_kind"] for r in e)
        facts[c] = {"baseline_first_round": dict(Counter(int(r["researchers_first_round"]) for r in b)),
                    "baseline_over_6": sum(int(r["researchers_used"]) > 6 for r in b), "ebd_over_6": sum(int(r["researchers_used"]) > 6 for r in e),
                    "baseline_followup": sum(int(r["rounds"]) > 1 for r in b), "ebd_one_round": sum(int(r["rounds"]) == 1 for r in e),
                    "ebd_max": max(int(r["researchers_used"]) for r in e), "ebd_stops": dict(kinds),
                    "ebd_open_necessary": sum(r["ebd_necessary_goals_open_at_stop"] not in ("", "0") for r in e)}
        md += [f"**Ceiling {c}** (30 runs per pipeline).",
               f"- Baseline, researchers planned in the first round: {counts(int(r['researchers_first_round']) for r in b)}. "
               f"{facts[c]['baseline_followup']} runs had a follow-up round; {facts[c]['baseline_over_6']} used more than six researchers in all.",
               f"- EBD, researchers used: {counts(int(r['researchers_used']) for r in e)}. {facts[c]['ebd_one_round']} runs stopped after "
               f"their first round; {facts[c]['ebd_over_6']} used more than six researchers; the most in one run was {facts[c]['ebd_max']}.",
               "- Why EBD stopped: " + "; ".join(f"{STOP_TEXT[k]} in {v}" for k, v in kinds.most_common()) + ". "
               f"{facts[c]['ebd_open_necessary']} runs stopped with a necessary goal still open.", ""]
    for r in sorted((r for r in r4 if r["pipeline"] == "ebd"), key=lambda r: (int(r["rubric_id"][1:]), MODELS.index(r["model"]))):
        notes = ([f"recorded problem: {r['ebd_problems']}"] if r["ebd_problems"] else []) + \
                ([f"{r['researchers_failed']} researcher failed"] if int(r["researchers_failed"]) else [])
        if notes:
            md.append(f"- Round 4, {r['rubric_id']} on {MODEL_LABEL[r['model']]} (EBD): " + "; ".join(notes) + ".")
    md.append("")

    # 2. Round-4 scores.
    md += ["## 2. Ceiling 20: EBD − baseline by question and model", "",
           "| Question | Domain | " + " | ".join(MODEL_LABEL[m] for m in MODELS) + " | Mean of Haiku and Luna |", "|---|---|" + "---|" * (len(MODELS) + 1)]
    q_main = {c: {q: statistics.mean(by[(c, q, m)]["diff_mean"] for m in GROUPS["Haiku + Luna"]) for q in QS} for c in CEILINGS}
    for q in QS:
        md.append(f"| {q} | {DOMAIN[q]} | " + " | ".join(f"{by[(20, q, m)]['diff_mean']:+.3f} ({by[(20, q, m)]['judges_ebd_higher']}/{len(labels)})" for m in MODELS)
                  + f" | {q_main[20][q]:+.3f} |")
    md += ["", f"In parentheses: how many of the {len(labels)} judges scored EBD higher. Scores of every report and judge are in `out/report_scores.csv`.", ""]

    # 3. Summary at ceiling 20.
    head = ["| Ceiling | Comparison | Pairs | EBD mean | Baseline mean | Mean diff | 95% CI, resampling pairs | 95% CI, resampling questions | EBD higher / lower | Sign test p |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    summary = {(c, g): summarize([r for r in pairs[c] if r["model"] in ms]) for c in CEILINGS for g, ms in GROUPS.items()}

    def summary_row(c, g):
        s = summary[(c, g)]
        return f"| {c} | {g} | {s['n']} | {s['ebd']:.3f} | {s['base']:.3f} | {s['diff']:+.3f} | {ci(s['ci'])} | {ci(s['ci_q'])} | {s['hi']} / {s['lo']} | {s['p']:.3f} |"

    md += ["## 3. Summary at ceiling 20", ""] + head + [summary_row(20, g) for g in GROUPS]
    hi_q, lo_q = [q for q in QS if q_main[20][q] > 0], [q for q in QS if q_main[20][q] < 0]
    md += ["", "Resampling questions keeps a question's two models together, since two models on one question are not independent.", "",
           f"Averaging Haiku and Luna on each question, EBD is higher on {len(hi_q)} of 10 questions and lower on {len(lo_q)}; "
           f"sign test p = {sign_test(len(hi_q), len(lo_q)):.3f}.", ""]
    per_model = {}
    for m in MODELS:
        d = [r["diff_mean"] for r in p4 if r["model"] == m]
        per_model[m] = [statistics.mean(d), sum(x > 0 for x in d), sum(x < 0 for x in d)]
        md.append(f"- {MODEL_LABEL[m]}: mean diff {statistics.mean(d):+.3f}, EBD higher on {sum(x > 0 for x in d)} of {len(d)}.")
    md += ["", "### Per judge", "",
           "| Comparison | Judge | Pairs | EBD mean | Baseline mean | Mean diff | 95% CI, resampling pairs | EBD higher / lower | Sign test p |", "|---|---|---|---|---|---|---|---|---|"]
    per_judge = {}
    for g, ms in GROUPS.items():
        for label in labels:
            s = summarize([r for r in p4 if r["model"] in ms], label)
            per_judge[(g, label)] = s
            md.append(f"| {g} | {label} | {s['n']} | {s['ebd']:.3f} | {s['base']:.3f} | {s['diff']:+.3f} | {ci(s['ci'])} | {s['hi']} / {s['lo']} | {s['p']:.3f} |")
    md.append("")

    # 4. Ceiling 6 against ceiling 20.
    md += ["## 4. Ceiling 6 against ceiling 20", "",
           "The same ten questions, models and judges. The ceiling-6 rows are rounds 1 and 3 together, as published in round 3.", ""]
    md += head + [summary_row(c, g) for g in GROUPS for c in CEILINGS]
    md += ["", "### How each pipeline's score moved", "",
           "Score at ceiling 20 minus score at ceiling 6, for the same question, model and pipeline.", "",
           "| Comparison | Pipeline | Cells | Mean at ceiling 6 | Mean at ceiling 20 | Mean change | 95% CI, resampling cells | Higher / lower at ceiling 20 | Sign test p |",
           "|---|---|---|---|---|---|---|---|---|"]
    moved = {}
    for g, ms in GROUPS.items():
        for name, key in (("baseline", "base_mean"), ("EBD", "ebd_mean")):
            a = [by[(6, q, m)][key] for q in QS for m in ms]
            b = [by[(20, q, m)][key] for q in QS for m in ms]
            d = [y - x for x, y in zip(a, b)]
            hi, lo = sum(x > 0 for x in d), sum(x < 0 for x in d)
            moved[f"{g} | {name}"] = {"at6": statistics.mean(a), "at20": statistics.mean(b), "change": statistics.mean(d), "ci": list(bootstrap_ci(d)), "hi": hi, "lo": lo}
            md.append(f"| {g} | {name} | {len(d)} | {statistics.mean(a):.3f} | {statistics.mean(b):.3f} | {statistics.mean(d):+.3f} | {ci(bootstrap_ci(d))} | {hi} / {lo} | {sign_test(hi, lo):.3f} |")
    md += ["", "### Question by question", "",
           "EBD − baseline at ceiling 6, then at ceiling 20.", "",
           "| Question | Domain | " + " | ".join(MODEL_LABEL[m] for m in MODELS) + " | Mean of Haiku and Luna |", "|---|---|" + "---|" * (len(MODELS) + 1)]
    for q in QS:
        md.append(f"| {q} | {DOMAIN[q]} | " + " | ".join(f"{by[(6, q, m)]['diff_mean']:+.3f} → {by[(20, q, m)]['diff_mean']:+.3f}" for m in MODELS)
                  + f" | {q_main[6][q]:+.3f} → {q_main[20][q]:+.3f} |")
    repeat = {}
    md.append("")
    for g, ms in GROUPS.items():
        a = [by[(6, q, m)]["diff_mean"] for q in QS for m in ms]
        b = [by[(20, q, m)]["diff_mean"] for q in QS for m in ms]
        same = sum((x > 0) == (y > 0) for x, y in zip(a, b))
        repeat[g] = {"r": pearson(a, b), "same_sign": same, "cells": len(a)}
        md.append(f"- {g}: the difference kept its sign in {same} of {len(a)} cells; correlation between the two ceilings' differences r = {pearson(a, b):+.2f}.")
    md += ["", "The two ceilings differ in more than the ceiling: the baseline's per-round limit and DeepSeek's round limit changed "
           "too, every report was generated anew, and each ceiling was graded in its own sessions. A change in a score between "
           "the ceilings carries all of these.", ""]

    # 5. Axes.
    md += ["## 5. EBD − baseline by rubric axis (averaged over pairs where the axis exists)", "",
           "| Axis | Haiku + Luna, ceiling 6 | Ceiling 20 | Pairs | DeepSeek, ceiling 6 | Ceiling 20 | Pairs |", "|---|---|---|---|---|---|---|"]
    axis_rows = []
    for a in AXES:
        cells = []
        for g, ms in GROUPS.items():
            for c in CEILINGS:
                vals = [r[f"axis_{a}"] for r in pairs[c] if r["model"] in ms and r[f"axis_{a}"] is not None]
                cells.append(f"{statistics.mean(vals):+.3f}" if vals else "–")
                axis_rows.append((a, g, c, statistics.mean(vals) if vals else None, len(vals)))
            cells.append(str(len(vals)))
        md.append(f"| {a} | " + " | ".join(cells) + " |")
    md.append("")

    # 6. Agreement.
    def agreement(rids):
        keys = [(rid, i) for rid in rids for i in sorted(rubrics[by_id[rid]["rubric_id"]])]
        rows_ = []
        for a, b in combinations(labels, 2):
            va, vb = [grades[a][k] for k in keys], [grades[b][k] for k in keys]
            rows_.append((a, b, sum(x == y for x, y in zip(va, vb)) / len(keys), kappa(va, vb), kappa(va, vb, weights="linear"),
                          pearson([total(a, rid) for rid in rids], [total(b, rid) for rid in rids])))
        return len(keys), rows_, krippendorff_interval([[grades[label][k] for label in labels] for k in keys])

    n4, agree4, alpha4 = agreement([r["report_id"] for r in r4])
    n6, _, alpha6 = agreement([r["report_id"] for r in runs if r["ceiling"] == 6])
    md += ["## 6. Agreement between judges, round 4", "",
           f"{n4} gradings per judge (60 reports × their rubric's criteria).", "",
           "| Judge pair | Exact agreement | Cohen's κ | Linear-weighted κ | Report-score correlation (r) |", "|---|---|---|---|---|"]
    for a, b, exact, k0, k1, r in agree4:
        md.append(f"| {a} – {b} | {exact:.0%} | {k0:.2f} | {k1:.2f} | {r:.2f} |")
    md += ["", f"Krippendorff's α (interval) across the judges: **{alpha4:.2f}** in round 4 ({n4} gradings); {alpha6:.2f} in rounds 1 and 3 ({n6}).", ""]

    # 7. Bias checks.
    md += ["## 7. Bias checks, round 4", "", "| Judge | Mean score, position 1 | Mean score, position 2 | Corr. score–words |", "|---|---|---|---|"]
    bias = {}
    for label in labels:
        p1 = [total(label, r["report_id"]) for r in r4 if r["position"] == "1"]
        p2 = [total(label, r["report_id"]) for r in r4 if r["position"] == "2"]
        rw = pearson([total(label, r["report_id"]) for r in r4], [int(r["report_words"]) for r in r4])
        bias[label] = [statistics.mean(p1), statistics.mean(p2), rw]
        md.append(f"| {label} | {statistics.mean(p1):.3f} | {statistics.mean(p2):.3f} | {rw:+.2f} |")
    first = sum(1 for r in p4 if r["ebd_position"] == 1)
    md += ["", f"Position is the report's place in its pair, assigned at random. EBD was report_1 in {first} of 30 pairs.", "",
           "| Comparison | Pairs | Mean word diff (EBD − baseline) | r(score diff, word diff) | Mean diff, pairs where EBD is shorter |", "|---|---|---|---|---|"]
    for g, ms in GROUPS.items():
        rows_ = [r for r in p4 if r["model"] in ms]
        wd, sd = [r["word_diff"] for r in rows_], [r["diff_mean"] for r in rows_]
        shorter = [s for s, w in zip(sd, wd) if w < 0]
        md.append(f"| {g} | {len(rows_)} | {statistics.mean(wd):+.0f} | {pearson(sd, wd):+.2f} | "
                  + (f"{statistics.mean(shorter):+.3f} ({len(shorter)} pairs)" if shorter else "–") + " |")
    # Within a pair, the report in second place minus the report in first place. Places were drawn at random, so without
    # an effect of the place this is zero on average.
    def second_minus_first(rows_, key):
        return [(1 if r["ebd_position"] == 2 else -1) * r[f"diff_{key}"] for r in rows_]

    md += ["", "Within each pair, the score of report_2 minus the score of report_1 (places were drawn at random):", "",
           "| Judge | Round 4: pairs | Mean | 95% CI | report_2 higher / lower | Rounds 1, 3 and 4: pairs | Mean | 95% CI | report_2 higher / lower |",
           "|---|---|---|---|---|---|---|---|---|"]
    place = {}
    for key in labels + ["mean"]:
        cells = []
        for rows_ in (p4, pairs[6] + p4):
            d = second_minus_first(rows_, key)
            cells += [str(len(d)), f"{statistics.mean(d):+.3f}", ci(bootstrap_ci(d)), f"{sum(x > 0 for x in d)} / {sum(x < 0 for x in d)}"]
            place.setdefault(key, []).append([len(d), statistics.mean(d), list(bootstrap_ci(d))])
        md.append(f"| {'Mean of the judges' if key == 'mean' else key} | " + " | ".join(cells) + " |")
    md += ["", "The difference by the place EBD's report had in its pair:", "",
           "| Ceiling | Comparison | EBD is report_1: pairs | Mean diff | EBD is report_2: pairs | Mean diff | Mean of the two |", "|---|---|---|---|---|---|---|"]
    by_position = {}
    for g, ms in GROUPS.items():
        for c in CEILINGS:
            one = [r["diff_mean"] for r in pairs[c] if r["model"] in ms and r["ebd_position"] == 1]
            two = [r["diff_mean"] for r in pairs[c] if r["model"] in ms and r["ebd_position"] == 2]
            balanced = (statistics.mean(one) + statistics.mean(two)) / 2
            by_position[f"{c} | {g}"] = [len(one), statistics.mean(one), len(two), statistics.mean(two), balanced]
            md.append(f"| {c} | {g} | {len(one)} | {statistics.mean(one):+.3f} | {len(two)} | {statistics.mean(two):+.3f} | {balanced:+.3f} |")
    md += ["", "\"Mean of the two\" gives each place the same weight. It shows what the mean difference would be if EBD's report had "
           "been first in exactly half of the pairs.", ""]

    # 8. Researchers and rounds (post hoc).
    def split_row(name, rows_):
        d = [r["diff_mean"] for r in rows_]
        return f"| {name} | {len(d)} | " + (f"{statistics.mean(d):+.3f} | {sum(x > 0 for x in d)} of {len(d)} |" if d else "– | – |")

    md += ["## 8. Researchers, rounds and the score at ceiling 20 (looked at after the scores)", ""]
    splits = {}
    for g, ms in GROUPS.items():
        rows_ = [r for r in p4 if r["model"] in ms]
        groups = [("EBD used more researchers than the baseline", [r for r in rows_ if r["ebd_researchers"] > r["base_researchers"]]),
                  ("Both used the same number", [r for r in rows_ if r["ebd_researchers"] == r["base_researchers"]]),
                  ("EBD used fewer researchers than the baseline", [r for r in rows_ if r["ebd_researchers"] < r["base_researchers"]]),
                  ("EBD ran one round", [r for r in rows_ if r["ebd_rounds"] == 1]),
                  ("EBD ran two or more rounds", [r for r in rows_ if r["ebd_rounds"] >= 2]),
                  ("EBD used more than six researchers", [r for r in rows_ if r["ebd_researchers"] > 6]),
                  ("The baseline used more than six researchers", [r for r in rows_ if r["base_researchers"] > 6])]
        splits[g] = {name: [len(x), statistics.mean(r["diff_mean"] for r in x) if x else None, sum(r["diff_mean"] > 0 for r in x)] for name, x in groups}
        md += [f"### {g}", "", "| Pairs in which | Pairs | Mean diff | EBD higher |", "|---|---|---|---|"] + [split_row(name, x) for name, x in groups] + [""]
    md += ["These splits were chosen after the scores were known, and each pipeline decides for itself how many researchers to "
           "send, so the groups differ in more than the count. They describe these runs; they do not show what more "
           "researchers or more rounds cause.", ""]

    # 9. The odd criterion.
    q, i = ODD
    without = {(r["rubric_id"], r["model"]): r for r in build_pairs(20, drop={ODD})}
    md += [f"## 9. The criterion that rewards a failure ({q} #{i})", "",
           f"{q} #{i} has a positive weight on a statement that describes a failure (see round 3). The benchmark's rubric is used "
           "unchanged above; this table shows what removing the criterion changes at ceiling 20.", "",
           "| | With the criterion (as above) | Without it |", "|---|---|---|"]
    for m in MODELS:
        md.append(f"| {q}, {MODEL_LABEL[m]}: EBD − baseline | {by[(20, q, m)]['diff_mean']:+.3f} | {without[(q, m)]['diff_mean']:+.3f} |")
    odd_rows = {}
    for g, ms in GROUPS.items():
        a = statistics.mean(r["diff_mean"] for r in p4 if r["model"] in ms)
        b = statistics.mean(r["diff_mean"] for r in without.values() if r["model"] in ms)
        odd_rows[g] = (a, b)
        md.append(f"| All ten questions, {g}: mean diff | {a:+.3f} | {b:+.3f} |")
    md.append("")

    # 10. Criteria behind the largest differences.
    verdict = lambda rid, i: statistics.mean(grades[label][(rid, i)] for label in labels)
    md += ["## 10. Criteria behind the largest round-4 differences", "",
           "The round-4 pairs whose difference is at least 0.10 in size, and in them the criteria on which the mean verdict of the "
           "judges differs by 0.5 or more between the two reports.", "",
           "| Question | Model | EBD − baseline | # | Weight | Criterion | Baseline | EBD |", "|---|---|---|---|---|---|---|---|"]
    crit_rows = []
    for r in p4:
        if abs(r["diff_mean"]) >= 0.10:
            for i, c in sorted(rubrics[r["rubric_id"]].items()):
                b, e = verdict(r["baseline_report"], i), verdict(r["ebd_report"], i)
                if abs(e - b) >= 0.5 - 1e-9:
                    t = " ".join(c["criterion"].split()).replace("|", "\\|")
                    crit_rows.append([r["rubric_id"], r["model"], i, c["weight"], b, e])
                    md.append(f"| {r['rubric_id']} | {MODEL_LABEL[r['model']]} | {r['diff_mean']:+.3f} | {i} | {c['weight']:+g} | "
                              f"{t[:150]}{'…' if len(t) > 150 else ''} | {b:.2f} | {e:.2f} |")
    md.append("")

    # 11. Limits.
    meta = {new: json.load(open(ROOT / "judgments" / new / "_meta.json", encoding="utf-8")) for _, _, new in JUDGES}
    md += ["## 11. Read with these limits", ""] + [f"- {line}" for line in LIMITS(meta)] + [""]

    (HERE / "results.md").write_text("\n".join(md), encoding="utf-8", newline="\n")
    flat = lambda d: {f"{k[0]} | {k[1]}": {**v, "ci": list(v["ci"]), "ci_q": list(v["ci_q"])} for k, v in d.items()}
    json.dump({"pairs_ceiling20": p4, "summary": flat(summary), "per_judge_ceiling20": flat(per_judge), "per_model_ceiling20": per_model,
               "question_mean_haiku_luna": {str(c): q_main[c] for c in CEILINGS}, "questions_higher": hi_q, "questions_lower": lo_q,
               "pipeline_change_6_to_20": moved, "repeat_between_ceilings": repeat, "run_facts": {str(c): facts[c] for c in CEILINGS},
               "effort": effort, "alpha": {"round4": alpha4, "rounds_1_and_3": alpha6}, "gradings": {"round4": n4, "rounds_1_and_3": n6},
               "agreement_round4": agree4, "bias_round4": bias, "ebd_report_1_in": first, "diff_by_ebd_position": by_position, "report_2_minus_report_1": place, "axis_rows": axis_rows, "splits_ceiling20": splits,
               "criteria_behind_largest_differences": crit_rows, "without_odd_criterion": odd_rows},
              open(OUT / "summary.json", "w", encoding="utf-8"), indent=1, default=float)
    print("\n".join(md))


if __name__ == "__main__":
    main()
