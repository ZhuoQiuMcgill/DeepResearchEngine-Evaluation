"""Round 3: the four domains not drawn from in round 1, and all ten questions together. Standard library only.

Usage (from the repository root): python analysis/round3/analyze_round3.py

Reads analysis/runs.csv (the round-1 key), analysis/round3/runs.csv (the round-3 key),
rubrics/*.json and the three primary judges' grades of both rounds in judgments/. Writes
analysis/round3/results.md and analysis/round3/out/*.

The score formula, the bootstrap, the sign test and the agreement measures are those of
round 1, imported from analysis/analyze.py.
"""
import csv
import json
import random
import statistics
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round3"
OUT = HERE / "out"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "analysis"))
from analyze import AXES, MODELS, MODEL_LABEL, SEED, bootstrap_ci, kappa, krippendorff_interval, pearson, sign_test, weighted  # noqa: E402

# The same three judges in both rounds: (label, round-1 directory, round-3 directory).
JUDGES = [("Fable 5.2", "claude-code-fable", "r3-claude-code"), ("Astra", "codex", "r3-codex"), ("Neon", "antigravity", "r3-antigravity")]
LABELS = [j[0] for j in JUDGES]
QS = [f"Q{i}" for i in range(1, 11)]
NEW = ["Q7", "Q8", "Q9", "Q10"]
DOMAIN = {"Q1": "AI & ML", "Q2": "Business Planning & Research", "Q3": "General Consumer Research", "Q4": "Historical Analysis",
          "Q5": "Hypotheticals & Philosophy", "Q6": "Technical Documentation", "Q7": "Creative Writing", "Q8": "Current Events",
          "Q9": "Other", "Q10": "STEM"}
# The round-3 draw: benchmark id, candidates (exploration Medium or High), questions in the domain, subject.
DRAW = {"Q7": ("6847465956a0f6376a605451", 3, 6, "an alternate history in which Germany wins the Second World War"),
        "Q8": ("6847465956a0f6376a6053f2", 5, 5, "tactical changes in the 2025 NBA Finals"),
        "Q9": ("6847465956a0f6376a6054a7", 6, 6, "universal basic income: effectiveness and long-term consequences"),
        "Q10": ("6847465956a0f6376a6053bb", 4, 8, "the history of probability problems about cutting a circle")}
GROUPS = {"Haiku + Luna": ["haiku", "luna"], "DeepSeek (separate)": ["deepseek"]}
SLICES = [("Round 1 (Q1–Q6)", lambda r: r["round"] == 1), ("Round 3 (Q7–Q10)", lambda r: r["round"] == 3), ("All ten questions", lambda r: True)]
ODD = ("Q8", 17)  # a positive weight on a statement that describes a failure (section 8)


def read_csv(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


def cluster_ci(rows, key, reps=10000, seed=SEED):
    """95% bootstrap interval of the mean difference, resampling questions instead of pairs."""
    groups = defaultdict(list)
    for r in rows:
        groups[r["rubric_id"]].append(r[f"diff_{key}"])
    g = list(groups.values())
    rng = random.Random(seed)
    means = sorted(statistics.mean(x for grp in rng.choices(g, k=len(g)) for x in grp) for _ in range(reps))
    return means[int(0.025 * reps)], means[int(0.975 * reps) - 1]


def summarize(rows, key="mean"):
    e, b, d = ([r[f"{k}_{key}"] for r in rows] for k in ("ebd", "base", "diff"))
    hi, lo = sum(x > 0 for x in d), sum(x < 0 for x in d)
    return {"n": len(rows), "ebd": statistics.mean(e), "base": statistics.mean(b), "diff": statistics.mean(d),
            "ci": bootstrap_ci(d), "ci_q": cluster_ci(rows, key), "hi": hi, "lo": lo, "p": sign_test(hi, lo)}


def ci(c):
    return f"[{c[0]:+.3f}, {c[1]:+.3f}]"


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    OUT.mkdir(exist_ok=True)
    runs = [dict(r, round=1) for r in read_csv(ROOT / "analysis" / "runs.csv")] + [dict(r, round=3) for r in read_csv(HERE / "runs.csv")]
    by_id = {r["report_id"]: r for r in runs}
    assert len(by_id) == len(runs) == 60
    rubrics = {q: {c["index"]: c for c in json.load(open(ROOT / "rubrics" / f"{q}.json", encoding="utf-8"))["criteria"]} for q in QS}
    grades = {label: {} for label in LABELS}  # label -> (report_id, criterion_index) -> score
    for label, d1, d3 in JUDGES:
        for d in (d1, d3):
            for f in sorted((ROOT / "judgments" / d).glob("P*.jsonl")):
                for line in open(f, encoding="utf-8"):
                    if line.strip():
                        r = json.loads(line)
                        grades[label][(r["report_id"], r["criterion_index"])] = float(r["score"])

    def total(label, rid, drop=()):
        q = by_id[rid]["rubric_id"]
        idx = [i for i in sorted(rubrics[q]) if (q, i) not in drop]
        return weighted([rubrics[q][i] for i in idx], [grades[label][(rid, i)] for i in idx])

    def axis(label, rid, a):
        q = by_id[rid]["rubric_id"]
        sub = [i for i in sorted(rubrics[q]) if rubrics[q][i]["axis"] == a]
        return weighted([rubrics[q][i] for i in sub], [grades[label][(rid, i)] for i in sub]) if sub else None

    cell = {(r["rubric_id"], r["model"], r["pipeline"]): r["report_id"] for r in runs}

    def build_pairs(drop=()):
        rows = []
        for q in QS:
            for m in MODELS:
                e, b = cell[(q, m, "ebd")], cell[(q, m, "baseline")]
                assert by_id[e]["pair_id"] == by_id[b]["pair_id"] and by_id[e]["round"] == by_id[b]["round"]
                row = {"round": by_id[e]["round"], "rubric_id": q, "model": m, "pair_id": by_id[e]["pair_id"],
                       "ebd_report": e, "baseline_report": b}
                for label in LABELS:
                    row[f"ebd_{label}"], row[f"base_{label}"] = total(label, e, drop), total(label, b, drop)
                    row[f"diff_{label}"] = row[f"ebd_{label}"] - row[f"base_{label}"]
                row["ebd_mean"] = statistics.mean(row[f"ebd_{label}"] for label in LABELS)
                row["base_mean"] = statistics.mean(row[f"base_{label}"] for label in LABELS)
                row["diff_mean"] = row["ebd_mean"] - row["base_mean"]
                row["judges_ebd_higher"] = sum(row[f"diff_{label}"] > 0 for label in LABELS)
                row["word_diff"] = int(by_id[e]["report_words"]) - int(by_id[b]["report_words"])
                row["ebd_position"] = int(by_id[e]["position"])
                for a in AXES:
                    ds = [axis(label, e, a) - axis(label, b, a) for label in LABELS if axis(label, e, a) is not None]
                    row[f"axis_{a}"] = statistics.mean(ds) if ds else None
                rows.append(row)
        return rows

    pairs = build_pairs()
    by = {(r["rubric_id"], r["model"]): r for r in pairs}

    # Round 1 must come out as published in analysis/out/summary.json.
    published = {(s[0], s[1]): s for s in json.load(open(ROOT / "analysis" / "out" / "summary.json", encoding="utf-8"))["summary_rows"]}
    for old, ms in (("main (Haiku + Luna)", ["haiku", "luna"]), ("DeepSeek (separate)", ["deepseek"])):
        s = summarize([r for r in pairs if r["round"] == 1 and r["model"] in ms])
        ref = published[(old, "Primary mean (3 judges)")]
        assert abs(s["ebd"] - ref[3]) < 1e-9 and abs(s["base"] - ref[4]) < 1e-9 and abs(s["diff"] - ref[5]) < 1e-9, old

    with open(OUT / "report_scores.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["round", "report_id", "pair_id", "rubric_id", "model", "pipeline", "judge", "total"] + AXES)
        for r in sorted(runs, key=lambda r: (r["round"], r["pair_id"], r["pipeline"])):
            for label in LABELS:
                ax = [axis(label, r["report_id"], a) for a in AXES]
                w.writerow([r["round"], r["report_id"], r["pair_id"], r["rubric_id"], r["model"], r["pipeline"], label,
                            round(total(label, r["report_id"]), 4)] + ["" if x is None else round(x, 4) for x in ax])
    with open(OUT / "pair_matrix.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(pairs[0]), lineterminator="\n")
        w.writeheader()
        for r in pairs:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})

    md = ["# Round 3: the four remaining domains, and all ten questions together", "",
          "Generated by `analysis/round3/analyze_round3.py`. Scores use the round-1 formula and the mean of the same three "
          "judges (Fable 5.2, Astra, Neon). A difference is EBD minus baseline on the same question and model.", "",
          "Round 1 drew one question from each of six of the benchmark's ten domains. Round 3 adds one question from each of "
          "the other four. The draw carried on the generator of the first draw (`random.Random(691)`): the four domains in "
          "alphabetical order; in each, the questions labelled exploration Medium or High, sorted by id; one `choice` per "
          "domain; run once. Both pipelines then ran once per question on the three models with the settings of round 1 "
          "(a ceiling of 6 researchers for both). The 24 reports were graded blind in 12 pairs by the same three judges "
          "under the unchanged rules.", "",
          "| Question | Domain | Subject | Benchmark id | Candidates / questions in the domain | Criteria | Positive weight | Negative criteria |",
          "|---|---|---|---|---|---|---|---|"]
    for q in NEW:
        sid, pool, n, subject = DRAW[q]
        ws = [c["weight"] for c in rubrics[q].values()]
        md.append(f"| {q} | {DOMAIN[q]} | {subject} | `{sid}` | {pool} / {n} | {len(ws)} | {sum(w for w in ws if w > 0):g} | {sum(w < 0 for w in ws)} |")
    md += ["", "Q7 asks for an alternate history, half fact-checking and half invention. Whether to keep it was decided before any "
           "report was graded: it was kept.", ""]

    # 1. Runs.
    r3 = [r for r in runs if r["round"] == 3]

    def effort(rows_, title):
        out = [title, "",
               "| Model | Pipeline | Runs | Researchers | Failed researchers | Rounds | Searches | Report words | Cost (USD) | Time (s) |",
               "|---|---|---|---|---|---|---|---|---|---|"]
        for m in MODELS:
            for p in ("baseline", "ebd"):
                rs = [r for r in rows_ if r["model"] == m and r["pipeline"] == p]
                avg = lambda k: statistics.mean(float(r[k]) for r in rs)
                out.append(f"| {MODEL_LABEL[m]} | {p} | {len(rs)} | {avg('researchers_used'):.1f} | {sum(int(r['researchers_failed']) for r in rs)} | "
                           f"{avg('rounds'):.1f} | {avg('searches'):.1f} | {avg('report_words'):.0f} | {avg('cost_usd'):.3f} | {avg('duration_s'):.0f} |")
        return out + [""]

    md += effort(r3, "## 1. What the round-3 runs did (means per run)")
    stop_text = {"complete": "EBD judged the answer complete", "budget": "the ceiling of 6 was reached", "saturated": "a round made no progress"}
    ebd3 = [r for r in r3 if r["pipeline"] == "ebd"]
    kinds = defaultdict(list)
    for r in ebd3:
        kinds[r["ebd_stop_kind"]].append(f"{r['rubric_id']} {MODEL_LABEL[r['model']]}")
    md.append("All 24 runs finished. Why the 12 EBD runs stopped: " + "; ".join(
        f"{stop_text.get(k, k)} in {len(v)}" + ("" if k == "complete" else f" ({', '.join(v)})") for k, v in sorted(kinds.items(), key=lambda kv: -len(kv[1]))) + ".")
    one = [r for r in ebd3 if r["rounds"] == "1"]
    md.append(f"{len(one)} of the 12 EBD runs ended after their first round ({', '.join(r['rubric_id'] + ' ' + MODEL_LABEL[r['model']] for r in one)}), "
              "so on those questions EBD did no follow-up research.")
    for r in ebd3:
        notes = []
        if r["ebd_problems"]:
            notes.append(f"recorded problem: {r['ebd_problems']}")
        if r["ebd_necessary_goals_open_at_stop"] not in ("", "0"):
            notes.append(f"{r['ebd_necessary_goals_open_at_stop']} of {r['ebd_goals']} goals were necessary and still open at the stop")
        if int(r["researchers_failed"]):
            notes.append(f"{r['researchers_failed']} researcher failed")
        if notes:
            md.append(f"- {r['rubric_id']} on {MODEL_LABEL[r['model']]} (EBD): " + "; ".join(notes) + ".")
    md.append("")

    # 2. Round-3 scores.
    md += ["## 2. Round-3 scores", "",
           "| Question | Domain | Model | Baseline | EBD | EBD − baseline | " + " | ".join(LABELS) + " | Judges with EBD higher |",
           "|---|---|---|---|---|---|" + "---|" * (len(LABELS) + 1)]
    for q in NEW:
        for m in MODELS:
            r = by[(q, m)]
            md.append(f"| {q} | {DOMAIN[q]} | {MODEL_LABEL[m]} | {r['base_mean']:.3f} | {r['ebd_mean']:.3f} | {r['diff_mean']:+.3f} | "
                      + " | ".join(f"{r[f'diff_{label}']:+.3f}" for label in LABELS) + f" | {r['judges_ebd_higher']} of {len(LABELS)} |")
    md.append("")

    # 3. Matrix over ten questions.
    md += ["## 3. All ten questions: EBD − baseline by question and model", "",
           "| Question | Domain | " + " | ".join(MODEL_LABEL[m] for m in MODELS) + " | Mean of Haiku and Luna |", "|---|---|" + "---|" * (len(MODELS) + 1)]
    q_main = {}
    for q in QS:
        q_main[q] = statistics.mean(by[(q, m)]["diff_mean"] for m in GROUPS["Haiku + Luna"])
        md.append(f"| {q} | {DOMAIN[q]} | " + " | ".join(f"{by[(q, m)]['diff_mean']:+.3f} ({by[(q, m)]['judges_ebd_higher']}/{len(LABELS)})" for m in MODELS)
                  + f" | {q_main[q]:+.3f} |")
    md += ["", "In parentheses: how many of the three judges scored EBD higher.", ""]

    # 4. Summary.
    md += ["## 4. Summary", "",
           "| Questions | Comparison | Pairs | EBD mean | Baseline mean | Mean diff | 95% CI, resampling pairs | 95% CI, resampling questions | EBD higher / lower | Sign test p |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    summary = {}
    for name, keep in SLICES:
        for g, ms in GROUPS.items():
            s = summarize([r for r in pairs if keep(r) and r["model"] in ms])
            summary[(name, g)] = s
            md.append(f"| {name} | {g} | {s['n']} | {s['ebd']:.3f} | {s['base']:.3f} | {s['diff']:+.3f} | {ci(s['ci'])} | {ci(s['ci_q'])} | {s['hi']} / {s['lo']} | {s['p']:.3f} |")
    hi_q = [q for q in QS if q_main[q] > 0]
    lo_q = [q for q in QS if q_main[q] < 0]
    md += ["", "Resampling pairs is the interval of round 1. Resampling questions keeps a question's two models together, since two "
           "models on one question are not independent; for DeepSeek, with one pair per question, the two are the same.", "",
           f"Averaging Haiku and Luna on each question, EBD is higher on {len(hi_q)} of 10 questions and lower on {len(lo_q)}"
           + (f" ({', '.join(f'{q} {q_main[q]:+.3f}' for q in lo_q)})" if lo_q else "") + f"; sign test p = {sign_test(len(hi_q), len(lo_q)):.3f}.", ""]
    for m in MODELS:
        for name, keep in SLICES[1:]:
            d = [r["diff_mean"] for r in pairs if r["model"] == m and keep(r)]
            md.append(f"- {MODEL_LABEL[m]}, {name[0].lower() + name[1:]}: mean diff {statistics.mean(d):+.3f}, EBD higher on {sum(x > 0 for x in d)} of {len(d)}.")
    md += ["", "### Per judge, all ten questions", "",
           "| Comparison | Judge | Pairs | EBD mean | Baseline mean | Mean diff | 95% CI, resampling pairs | EBD higher / lower | Sign test p |", "|---|---|---|---|---|---|---|---|---|"]
    per_judge = {}
    for g, ms in GROUPS.items():
        for label in LABELS:
            s = summarize([r for r in pairs if r["model"] in ms], label)
            per_judge[(g, label)] = s
            md.append(f"| {g} | {label} | {s['n']} | {s['ebd']:.3f} | {s['base']:.3f} | {s['diff']:+.3f} | {ci(s['ci'])} | {s['hi']} / {s['lo']} | {s['p']:.3f} |")
    md.append("")

    # 5. Axes.
    md += ["## 5. EBD − baseline by rubric axis, all ten questions (averaged over pairs where the axis exists)", "",
           "| Axis | Haiku + Luna | Pairs | DeepSeek | Pairs |", "|---|---|---|---|---|"]
    axis_rows = []
    for a in AXES:
        cells = []
        for g, ms in GROUPS.items():
            vals = [r[f"axis_{a}"] for r in pairs if r["model"] in ms and r[f"axis_{a}"] is not None]
            cells += [f"{statistics.mean(vals):+.3f}" if vals else "–", str(len(vals))]
            axis_rows.append((a, g, statistics.mean(vals) if vals else None, len(vals)))
        md.append(f"| {a} | " + " | ".join(cells) + " |")
    md.append("")

    # 6. Agreement.
    def agreement(rids):
        keys = [(rid, i) for rid in rids for i in sorted(rubrics[by_id[rid]["rubric_id"]])]
        rows_ = []
        for a, b in combinations(LABELS, 2):
            va, vb = [grades[a][k] for k in keys], [grades[b][k] for k in keys]
            rows_.append((a, b, sum(x == y for x, y in zip(va, vb)) / len(keys), kappa(va, vb), kappa(va, vb, weights="linear"),
                          pearson([total(a, rid) for rid in rids], [total(b, rid) for rid in rids])))
        return len(keys), rows_, krippendorff_interval([[grades[label][k] for label in LABELS] for k in keys])

    ids3, ids1, ids_all = [r["report_id"] for r in r3], [r["report_id"] for r in runs if r["round"] == 1], [r["report_id"] for r in runs]
    n3, agree3, alpha3 = agreement(ids3)
    n1, _, alpha1 = agreement(ids1)
    n_all, _, alpha_all = agreement(ids_all)
    md += ["## 6. Agreement between judges", "",
           f"Round 3: {n3} gradings per judge (24 reports × their rubric's criteria).", "",
           "| Judge pair | Exact agreement | Cohen's κ | Linear-weighted κ | Report-score correlation (r) |", "|---|---|---|---|---|"]
    for a, b, exact, k0, k1, r in agree3:
        md.append(f"| {a} – {b} | {exact:.0%} | {k0:.2f} | {k1:.2f} | {r:.2f} |")
    md += ["", f"Krippendorff's α (interval) across the three judges: **{alpha3:.2f}** in round 3 ({n3} gradings), {alpha1:.2f} in round 1 "
           f"({n1}), **{alpha_all:.2f}** over all ten questions ({n_all}).", ""]

    # 7. Bias checks.
    md += ["## 7. Bias checks, round 3", "", "| Judge | Mean score, position 1 | Mean score, position 2 | Corr. score–words |", "|---|---|---|---|"]
    for label in LABELS:
        p1 = [total(label, r["report_id"]) for r in r3 if r["position"] == "1"]
        p2 = [total(label, r["report_id"]) for r in r3 if r["position"] == "2"]
        rw = pearson([total(label, r["report_id"]) for r in r3], [int(r["report_words"]) for r in r3])
        md.append(f"| {label} | {statistics.mean(p1):.3f} | {statistics.mean(p2):.3f} | {rw:+.2f} |")
    first = sum(1 for r in pairs if r["round"] == 3 and r["ebd_position"] == 1)
    md += ["", f"Position is the report's place in its pair, assigned at random. EBD was report_1 in {first} of 12 pairs.", "",
           "| Questions | Comparison | Pairs | Mean word diff (EBD − baseline) | r(score diff, word diff) | Mean diff, pairs where EBD is shorter |", "|---|---|---|---|---|---|"]
    for name, keep in SLICES[1:]:
        for g, ms in GROUPS.items():
            rows_ = [r for r in pairs if keep(r) and r["model"] in ms]
            wd, sd = [r["word_diff"] for r in rows_], [r["diff_mean"] for r in rows_]
            shorter = [s for s, w in zip(sd, wd) if w < 0]
            md.append(f"| {name} | {g} | {len(rows_)} | {statistics.mean(wd):+.0f} | {pearson(sd, wd):+.2f} | "
                      + (f"{statistics.mean(shorter):+.3f} ({len(shorter)} pairs)" if shorter else "–") + " |")
    md.append("")

    # 8. The odd criterion.
    q, i = ODD
    c = rubrics[q][i]
    text = " ".join(c["criterion"].split())
    without = {(r["rubric_id"], r["model"]): r for r in build_pairs(drop={ODD})}
    md += [f"## 8. A criterion that rewards a failure ({q} #{i})", "",
           f"{q} #{i} carries a weight of {c['weight']:+g}, and its text describes a failure: \"{text[:118]}…\". The rules have a judge read "
           "every criterion literally, so a report that leaves such points without statistics is graded Satisfied and earns the "
           "points. The benchmark's rubric is used unchanged in every number above. This table shows what removing the criterion "
           "changes.", "",
           "| | With the criterion (as above) | Without it |", "|---|---|---|"]
    for m in MODELS:
        md.append(f"| {q}, {MODEL_LABEL[m]}: EBD − baseline | {by[(q, m)]['diff_mean']:+.3f} | {without[(q, m)]['diff_mean']:+.3f} |")
    odd_rows = {}
    for name, keep in SLICES[1:]:
        for g, ms in GROUPS.items():
            a = statistics.mean(r["diff_mean"] for r in pairs if keep(r) and r["model"] in ms)
            b = statistics.mean(r["diff_mean"] for r in without.values() if keep(r) and r["model"] in ms)
            odd_rows[(name, g)] = (a, b)
            md.append(f"| {name}, {g}: mean diff | {a:+.3f} | {b:+.3f} |")
    verdicts = " ".join(f"{MODEL_LABEL[m]} baseline {statistics.mean(grades[label][(cell[(q, m, 'baseline')], i)] for label in LABELS):.2f}, "
                        f"EBD {statistics.mean(grades[label][(cell[(q, m, 'ebd')], i)] for label in LABELS):.2f};" for m in MODELS)
    md += ["", f"Mean verdict on this criterion (1 = the failure is present): {verdicts[:-1]}.", ""]

    # 9. Effort over all ten.
    md += effort(runs, "## 9. Cost and effort over all ten questions (means per run)")
    md += ["Both pipelines had the same ceiling of 6 researchers, not the same spend. Searches are counted by each provider in its "
           "own way and compare the two pipelines on one model, not the models with each other.", ""]

    # 10. Follow-up rounds (post hoc).
    ebd_rounds = lambda r: int(by_id[r["ebd_report"]]["rounds"])
    md += ["## 10. Did EBD do follow-up research? (looked at after the scores)", "",
           "EBD decides after each round whether to send more researchers. A run of one round means it stopped after its first plan, "
           "as the baseline usually does.", "",
           "| Comparison | EBD ran one round: pairs | Mean diff | EBD higher | EBD ran two or more rounds: pairs | Mean diff | EBD higher |",
           "|---|---|---|---|---|---|---|"]
    rounds_split = {}
    for g, ms in GROUPS.items():
        a = [r["diff_mean"] for r in pairs if r["model"] in ms and ebd_rounds(r) == 1]
        b = [r["diff_mean"] for r in pairs if r["model"] in ms and ebd_rounds(r) >= 2]
        rounds_split[g] = {"one": [len(a), statistics.mean(a), sum(x > 0 for x in a)], "more": [len(b), statistics.mean(b), sum(x > 0 for x in b)]}
        md.append(f"| {g}, all ten questions | {len(a)} | {statistics.mean(a):+.3f} | {sum(x > 0 for x in a)} of {len(a)} | "
                  f"{len(b)} | {statistics.mean(b):+.3f} | {sum(x > 0 for x in b)} of {len(b)} |")
    count = lambda rd, ms: (sum(1 for r in pairs if r["round"] == rd and r["model"] in ms and ebd_rounds(r) == 1),
                            sum(1 for r in pairs if r["round"] == rd and r["model"] in ms))
    md += ["", "EBD runs of one round: " + "; ".join(
        f"{g.split(' (')[0]} {count(1, ms)[0]} of {count(1, ms)[1]} in round 1 and {count(3, ms)[0]} of {count(3, ms)[1]} in round 3" for g, ms in GROUPS.items()) + ".", "",
           "This split was chosen after the scores were known, and EBD itself decides when to stop, so the two groups differ in "
           "more than the number of rounds. It describes these runs; it does not show that more rounds raise the score.", ""]

    # 11. Criteria behind the largest round-3 differences.
    verdict = lambda rid, i: statistics.mean(grades[label][(rid, i)] for label in LABELS)
    md += ["## 11. Criteria behind the largest round-3 differences", "",
           "The round-3 pairs whose difference is at least 0.05 in size, and in them the criteria on which the mean verdict of the "
           "three judges differs by 0.5 or more between the two reports.", "",
           "| Question | Model | EBD − baseline | # | Weight | Criterion | Baseline | EBD |", "|---|---|---|---|---|---|---|---|"]
    crit_rows = []
    for r in pairs:
        if r["round"] == 3 and abs(r["diff_mean"]) >= 0.05:
            for i, c in sorted(rubrics[r["rubric_id"]].items()):
                b, e = verdict(r["baseline_report"], i), verdict(r["ebd_report"], i)
                if abs(e - b) >= 0.5 - 1e-9:
                    t = " ".join(c["criterion"].split()).replace("|", "\\|")
                    crit_rows.append([r["rubric_id"], r["model"], i, c["weight"], b, e])
                    md.append(f"| {r['rubric_id']} | {MODEL_LABEL[r['model']]} | {r['diff_mean']:+.3f} | {i} | {c['weight']:+g} | "
                              f"{t[:150]}{'…' if len(t) > 150 else ''} | {b:.2f} | {e:.2f} |")
    md.append("")

    # 12. Limits.
    meta = {d: json.load(open(ROOT / "judgments" / d / "_meta.json", encoding="utf-8")) for _, _, d in JUDGES}
    regraded = meta["r3-codex"]["regraded"]
    md += ["## 12. Read with these limits", "",
           "- One run per question, model and pipeline: 20 pairs for Haiku and Luna and 10 for DeepSeek, which ran under different "
           "conditions (see round 1) and stays separate. How much a report changes when the same question is run again was not measured.",
           "- One question per domain. A domain's row is one question's result, not the domain's.",
           "- Round 3 ran on 2026-12-12, three weeks after round 1, all on commit 92f037b (round 1: Luna 4624de8, Haiku f1cc9de, "
           "DeepSeek 92f037b; the commits between them change the DeepSeek adapter and profile, tests and notes). The providers' "
           "models and search results may have changed in those weeks.",
           "- The judges graded correctness only against the rubric and the report itself and did not open links.",
           f"- Judge models: the Claude coordinator and its 12 subagents ran on Fable 5.2. Codex was started with `gpt-6.2-astra` and "
           f"reported \"{meta['r3-codex']['coordinator_model']}\"; it had {len(regraded)} gradings in two pairs graded again after the validator "
           "found quotes that did not match. Antigravity ran with Gemini 4 Neon (High); its subagents reported \"Gemini 3.1 Pro\" "
           "variants, as before.",
           "- The Claude coordinator was the session that prepared the round and knew the key. Its subagents received only the "
           "rules, the pair id and the file paths, as the task file prescribes.",
           "- The Antigravity run committed and pushed its branch and exited before opening its pull request; the coordinating "
           "session opened it with the branch unchanged.", ""]

    (HERE / "results.md").write_text("\n".join(md), encoding="utf-8", newline="\n")
    json.dump({"pairs": pairs, "summary": {f"{k[0]} | {k[1]}": {**v, "ci": list(v["ci"]), "ci_q": list(v["ci_q"])} for k, v in summary.items()},
               "per_judge": {f"{k[0]} | {k[1]}": {**v, "ci": list(v["ci"]), "ci_q": list(v["ci_q"])} for k, v in per_judge.items()},
               "question_mean_haiku_luna": q_main, "questions_higher": hi_q, "questions_lower": lo_q,
               "alpha": {"round3": alpha3, "round1": alpha1, "all": alpha_all}, "gradings": {"round3": n3, "round1": n1, "all": n_all},
               "agreement_round3": agree3, "axis_rows": axis_rows, "ebd_rounds_split": rounds_split, "criteria_behind_largest_differences": crit_rows,
               "without_odd_criterion": {f"{k[0]} | {k[1]}": v for k, v in odd_rows.items()}},
              open(OUT / "summary.json", "w", encoding="utf-8"), indent=1, default=float)
    print("\n".join(md))


if __name__ == "__main__":
    main()
