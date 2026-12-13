"""Round 10: is gpt-5.4-nano a weaker model on this task? Standard library only.

Usage (from the repository root): python analysis/round10/analyze_round10.py

Background. Round 9 was meant to show EBD and the baseline on a less capable model. The model
chosen, gpt-5.6-luna, scored 8.8 points higher than gpt-6-luna, so nothing was learned about a
weaker model. This time the premise is checked first, before EBD is run.

The test. The baseline (engine commit 1e36265, the settings of the round-8 Luna runs) on
gpt-5.4-nano (2026-03; engine profile nano54 = the luna profile with another model id), one
run for each of the sixteen questions of round 8 (Q27 to Q42). 16 blind pairs: that report
against the baseline's report on gpt-6-luna from round 8 (unchanged, under a new id). The
gpt-5.4-nano report is report_1 in eight questions drawn at random. Graded by Fable 5.2 and
Astra under the unchanged rules.

Fixed before grading:
  Premise. gpt-5.4-nano is weaker than gpt-6-luna on this task: shown if the 95% interval of
           the mean difference (gpt-5.4-nano minus gpt-6-luna, both places weighted equally,
           resampling within each place) lies below zero.
  What follows. If the premise is shown, round 11 runs EBD on gpt-5.4-nano on the same
           sixteen questions and grades 16 pairs (EBD against this round's baseline runs, EBD
           in the place it had in the round-8 Luna pair), with these claims: (1) on
           gpt-5.4-nano EBD scores higher than the baseline, confirmed if the 95% interval of
           the mean difference lies above zero; (2) EBD's margin over the baseline is larger
           than it was on gpt-6-luna in round 8, confirmed if the 95% bootstrap interval of
           the per-question difference of the two margins lies above zero. If the premise is
           not shown, EBD is not run on this model.
  Also reported: each judge alone; each place; the gpt-6-luna reports' scores in this session
  against their scores in round 8 and in round 9 (the same sixteen reports, graded three
  times); what the runs did; rubric axes and single criteria (leads, not claims).

Known limits, also fixed here: one run per cell (two runs of one unchanged pipeline differed by
about 7 points on average in the earlier rounds); sixteen questions; two judges; the
coordinator knew the key; the gpt-6-luna reports are public in this repository under their
round-8 and round-9 ids.

This script was written before any grade of this round existed.
"""
import csv
import json
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
HERE = ROOT / "analysis" / "round10"
OUT = HERE / "out"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "analysis"))
sys.path.insert(0, str(ROOT / "analysis" / "round5"))
from analyze import AXES, bootstrap_ci, kappa, pearson, sign_test, weighted  # noqa: E402
from analyze_round5 import ci, pc, pt  # noqa: E402

JUDGES = [("Fable 5.2", "r10-claude-code", "r9-claude-code", "r8-claude-code"), ("Astra", "r10-codex", "r9-codex", "r8-codex")]
COMMIT = "1e36265"
NEW, OLD = "gpt-5.4-nano", "gpt-6-luna"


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
    assert len(runs) == 32 and all(r["commit"] == COMMIT and r["researchers_ceiling"] == "20" and r["pipeline"] == "baseline" for r in runs)
    run = {(r["rubric_id"], r["model"]): r for r in runs}
    assert len(run) == 32 and {k[0] for k in run} == set(QS)
    runs9 = {r["round8_report_id"]: r for r in read_csv(ROOT / "analysis" / "round9" / "runs.csv") if r["set"] == "B" and r["model"] == "luna"}
    assert len(runs9) == 16
    rubrics = {q: {c["index"]: c for c in json.load(open(ROOT / "rubrics" / f"{q}.json", encoding="utf-8"))["criteria"]} for q in QS}
    g = {label: load(folder) for label, folder, _, _ in JUDGES}
    g9 = {label: load(folder) for label, _, folder, _ in JUDGES}
    g8 = {label: load(folder) for label, _, _, folder in JUDGES}
    meta = {}
    for label, folder, _, _ in JUDGES:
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

    def verdict(rid, i):
        return statistics.mean(g[label][(rid, i)] for label in labels)

    rows = []
    for q in QS:
        n, o = run[(q, "nano54")], run[(q, "luna")]
        assert n["pair_id"] == o["pair_id"] and o["round8_report_id"], q
        r9 = runs9[o["round8_report_id"]]
        row = {"rubric_id": q, "domain": questions[q]["domain"], "pair_id": n["pair_id"], "new_position": int(n["position"]),
               "new": both(n["report_id"], q), "old": both(o["report_id"], q),
               "old_round8": both(o["round8_report_id"], q, g8), "old_round9": both(r9["report_id"], q, g9)}
        row["diff"] = row["new"] - row["old"]
        for label in labels:
            row[f"diff_{label}"] = total(g, label, n["report_id"], q) - total(g, label, o["report_id"], q)
        for k in ("researchers_used", "researchers_first_round", "rounds", "searches", "page_reads", "report_words", "report_links", "output_tokens", "cost_usd", "duration_s"):
            row[f"new_{k}"], row[f"old_{k}"] = n[k], o[k]
        for a in AXES:
            d = [axis(label, n["report_id"], q, a) - axis(label, o["report_id"], q, a) for label in labels if axis(label, n["report_id"], q, a) is not None]
            row[f"axis_{a}"] = statistics.mean(d) if d else None
        rows.append(row)
    assert sum(r["new_position"] == 1 for r in rows) == 8

    with open(OUT / "question_matrix.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else "" if v is None else v) for k, v in r.items()})
    with open(OUT / "report_scores.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["report_id", "pair_id", "rubric_id", "model", "pipeline", "judge", "total"] + AXES)
        for r in sorted(runs, key=lambda r: (r["pair_id"], r["position"])):
            for label in labels:
                ax = [axis(label, r["report_id"], r["rubric_id"], a) for a in AXES]
                w.writerow([r["report_id"], r["pair_id"], r["rubric_id"], r["model"], r["pipeline"], label,
                            round(total(g, label, r["report_id"], r["rubric_id"]), 4)] + ["" if x is None else round(x, 4) for x in ax])
    crit = []
    for q in QS:
        n, o = run[(q, "nano54")], run[(q, "luna")]
        for i, c in sorted(rubrics[q].items()):
            s = 1 if c["weight"] > 0 else -1  # for a negative criterion a higher verdict is worse
            row = {"rubric_id": q, "domain": questions[q]["domain"], "criterion_index": i, "weight": c["weight"], "axis": c["axis"],
                   "baseline_nano": verdict(n["report_id"], i), "baseline_luna": verdict(o["report_id"], i)}
            row["nano_vs_luna"] = s * (row["baseline_nano"] - row["baseline_luna"])
            row["criterion"] = " ".join(c["criterion"].split())
            crit.append(row)
    with open(OUT / "criteria.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(crit[0]), lineterminator="\n")
        w.writeheader()
        for r in crit:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})

    def by_place(key):
        return [r[key] for r in rows if r["new_position"] == 1], [r[key] for r in rows if r["new_position"] == 2]

    premise = equal_places(*by_place("diff"))
    if premise["ci"][1] < 0:
        vp, wp, nxt = "shown", "the interval lies below zero", "Round 11 runs EBD on gpt-5.4-nano."
    elif premise["ci"][0] > 0:
        vp, wp, nxt = "not shown", "the interval lies above zero: gpt-5.4-nano scores higher", "EBD is not run on this model."
    else:
        vp, wp, nxt = "not shown", "the interval includes zero", "EBD is not run on this model."
    one_criterion = statistics.mean(1 / sum(1 for c in rubrics[q].values() if c["weight"] > 0) for q in QS)
    re8 = [r["old"] - r["old_round8"] for r in rows]
    re9 = [r["old"] - r["old_round9"] for r in rows]

    def mean(key):
        return statistics.mean(r[key] for r in rows)

    md = ["# Round 10: is gpt-5.4-nano a weaker model on this task?", "",
          "Generated by `analysis/round10/analyze_round10.py`. Scores are the share of a rubric's weighted requirements that a report meets, as "
          "percentages; differences are in percentage points. Every score is the mean of two judges, Fable 5.2 and Astra.", "",
          f"**The test.** The baseline (engine commit `{COMMIT}`, the settings of the round-8 Luna runs) on gpt-5.4-nano, one run for each of the sixteen "
          "questions of round 8 (Q27 to Q42), against the baseline's report on gpt-6-luna from round 8, in 16 blind pairs.", "",
          "**Fixed before grading.** Premise: gpt-5.4-nano is weaker than gpt-6-luna on this task; shown if the 95% interval of the mean difference lies "
          "below zero. Only then is EBD run on gpt-5.4-nano (round 11).", "",
          "## 1. Result", "",
          "| | Pairs | Mean scores | Difference (points) | 95% interval | Higher / lower |", "|---|---|---|---|---|---|",
          f"| Baseline on gpt-5.4-nano − baseline on gpt-6-luna | 8 + 8 | {pc(mean('new'))} vs {pc(mean('old'))} | {pt(premise['diff'])} | {ci(premise['ci'])} | {premise['hi']} / {premise['lo']} |", "",
          f"**Premise (gpt-5.4-nano is weaker on this task): {vp}.** {pt(premise['diff'])} points, interval {ci(premise['ci'])}; {wp}. {nxt}", "",
          f"One criterion of average weight is worth about {100 * one_criterion:.0f} points on these rubrics. For comparison, round 9 found the baseline on "
          "gpt-5.6-luna 8.8 points above the baseline on gpt-6-luna on the same questions (interval [+5.2, +12.5]).", ""]

    md += ["## 2. By question", "",
           "| Question | Domain | Baseline on gpt-5.4-nano | Baseline on gpt-6-luna | Difference | nano is report | gpt-6-luna report in round 8 | in round 9 | Researchers: nano / luna | Report words: nano / luna |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['rubric_id']} | {r['domain']} | {pc(r['new'])} | {pc(r['old'])} | {pt(r['diff'])} | {r['new_position']} | {pc(r['old_round8'])} | {pc(r['old_round9'])} | "
                  f"{r['new_researchers_used']} / {r['old_researchers_used']} | {r['new_report_words']} / {r['old_report_words']} |")
    md.append("")

    md += ["## 3. By judge and by place", "", "| Slice | Pairs | Difference (points) | 95% interval | Higher / lower |", "|---|---|---|---|---|"]
    slices = {}

    def add(name, s):
        slices[name] = {"diff": s["diff"], "ci": list(s["ci"]), "hi": s["hi"], "lo": s["lo"]}
        n = s["n"] if "n" in s else f"{s['n1']} + {s['n2']}"
        md.append(f"| {name} | {n} | {pt(s['diff'])} | {ci(s['ci'])} | {s['hi']} / {s['lo']} |")
    for label in labels:
        add(f"{label} alone", equal_places(*by_place(f"diff_{label}")))
    add("gpt-5.4-nano is report_1", summarize([r["diff"] for r in rows if r["new_position"] == 1]))
    add("gpt-5.4-nano is report_2", summarize([r["diff"] for r in rows if r["new_position"] == 2]))
    md += ["", "The same sixteen gpt-6-luna reports have now been graded in three sessions. Their mean score is "
           f"{pc(mean('old_round8'))} in round 8, {pc(mean('old_round9'))} in round 9 and {pc(mean('old'))} here. A report's score here differs from its round-8 score by "
           f"{100 * statistics.mean(abs(x) for x in re8):.1f} points on average ({100 * max(abs(x) for x in re8):.1f} at most) and from its round-9 score by "
           f"{100 * statistics.mean(abs(x) for x in re9):.1f} ({100 * max(abs(x) for x in re9):.1f} at most). The place of the report in its pair differs between the sessions.", ""]

    cols = [("gpt-5.4-nano", [run[(q, "nano54")] for q in QS]), ("gpt-6-luna (round 8)", [run[(q, "luna")] for q in QS])]

    def line(name, k, f="{:.1f}"):
        return f"| {name} | " + " | ".join(f.format(statistics.mean(float(x[k]) for x in rs)) for _, rs in cols) + " |"
    md += ["## 4. What the runs did (baseline, means per run, 16 runs per column)", "",
           "| | " + " | ".join(c for c, _ in cols) + " |", "|---|---|---|",
           line("Researchers", "researchers_used"), line("Researchers in the first round", "researchers_first_round"), line("Rounds", "rounds"),
           line("Searches", "searches"), line("Pages read", "page_reads"), line("Report words", "report_words", "{:.0f}"), line("Links in the report", "report_links"),
           line("Output tokens", "output_tokens", "{:.0f}"), line("Cost (USD)", "cost_usd", "{:.3f}"), line("Time (s)", "duration_s", "{:.0f}"), ""]
    nano = cols[0][1]
    words = [float(run[(q, "nano54")]["report_words"]) - float(run[(q, "luna")]["report_words"]) for q in QS]
    md += [f"- gpt-5.4-nano: failed researchers {sum(int(x['researchers_failed']) for x in nano)}; runs with diagnostics {sum(int(x['run_diagnostics']) > 0 for x in nano)}; "
           f"total cost of the 16 runs {sum(float(x['cost_usd']) for x in nano):.2f} USD. gpt-5.4-nano costs 0.20 USD per 1M input tokens and 1.25 per 1M output tokens, "
           "gpt-6-luna 0.10 and 0.50.",
           f"- The gpt-5.4-nano report is longer than the gpt-6-luna report in {sum(w > 0 for w in words)} of 16 questions ({statistics.mean(words):+.0f} words on average); "
           f"correlation of the difference in length with the difference in score across the questions: {pearson(words, [r['diff'] for r in rows]):+.2f}.", ""]

    md += ["## 5. By rubric axis (points; questions where the axis exists)", "", "| Axis | gpt-5.4-nano − gpt-6-luna | 95% interval | Questions |", "|---|---|---|---|"]
    axis_rows = []
    for a in AXES:
        v = [r[f"axis_{a}"] for r in rows if r[f"axis_{a}"] is not None]
        axis_rows.append({"axis": a, "diff": statistics.mean(v) if v else None, "ci": list(bootstrap_ci(v)) if len(v) > 1 else None, "n": len(v)})
        md.append(f"| {a} | {pt(statistics.mean(v)) if v else '–'} | {ci(bootstrap_ci(v)) if len(v) > 1 else '–'} | {len(v)} |")
    md += ["", "No axis was named before grading; a single axis that stands out is a lead, not a finding.", ""]

    def crit_table(sel):
        out = ["| Question | # | Weight | Axis | Criterion | gpt-5.4-nano | gpt-6-luna |", "|---|---|---|---|---|---|---|"]
        for r in sel:
            t = r["criterion"].replace("|", "\\|")
            t = t if len(t) <= 170 else t[:169] + "…"
            out.append(f"| {r['rubric_id']} | {r['criterion_index']} | {r['weight']:+g} | {r['axis']} | {t} | {r['baseline_nano']:.2f} | {r['baseline_luna']:.2f} |")
        return out
    order = lambda r: (-abs(r["weight"]), int(r["rubric_id"][1:]), r["criterion_index"])
    E = 1e-9
    behind = sorted([r for r in crit if r["nano_vs_luna"] <= -0.5 + E], key=order)
    ahead = sorted([r for r in crit if r["nano_vs_luna"] >= 0.5 - E], key=order)
    md += ["## 6. Criteria", "",
           "A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a higher verdict is worse, "
           "and the lists take that into account. `out/criteria.csv` holds every criterion. One run per cell, so a single criterion is a lead only.", "",
           f"Of {len(crit)} criteria, the baseline on gpt-5.4-nano is behind the baseline on gpt-6-luna by 0.5 or more on {len(behind)} and ahead by 0.5 or more on {len(ahead)}. "
           "The twenty with the largest weight on each side:", "",
           f"**gpt-5.4-nano behind ({len(behind)})**", ""] + crit_table(behind[:20]) + ["", f"**gpt-5.4-nano ahead ({len(ahead)})**", ""] + crit_table(ahead[:20]) + [""]

    keys = [(r["report_id"], i) for r in runs for i in sorted(rubrics[r["rubric_id"]])]
    la, lb = labels
    va, vb = [g[la][k] for k in keys], [g[lb][k] for k in keys]
    agree = {"gradings": len(keys), "exact": sum(x == y for x, y in zip(va, vb)) / len(keys), "kappa": kappa(va, vb), "weighted_kappa": kappa(va, vb, weights="linear"),
             "r": pearson([total(g, la, r["report_id"], r["rubric_id"]) for r in runs], [total(g, lb, r["report_id"], r["rubric_id"]) for r in runs])}
    same = sum((r[f"diff_{la}"] > 0) == (r[f"diff_{lb}"] > 0) for r in rows)
    md += ["## 7. The two judges", "",
           f"{agree['gradings']} gradings each. Same verdict on {agree['exact']:.0%} of them; Cohen's κ {agree['kappa']:.2f}, linear-weighted κ "
           f"{agree['weighted_kappa']:.2f}; correlation of the 32 report scores {agree['r']:.2f}. The two judges put the same report ahead in {same} of the 16 pairs.", ""]
    for label in labels:
        m = meta[label]
        if m:
            md.append(f"- {label}: coordinator \"{m.get('coordinator_model', '')}\", subagents \"{m.get('subagent_model', '')}\", "
                      f"{len(m.get('regraded') or [])} gradings graded again.")
    md.append("")

    md += ["## 8. Read with these limits", "",
           "- One run per cell. Between two runs of the same unchanged pipeline a report's score moved by about 7 points on average in the earlier rounds, "
           "so a single pair says little; the premise rests on the sixteen questions together.",
           "- \"Weaker\" means here: a lower score on these sixteen rubrics with this baseline pipeline and these settings (reasoning effort medium, twelve "
           "tool calls per researcher). It is not a general statement about the model.",
           "- The baseline is that of engine commit `1e36265`; its prompts were written while working with the current models, and nothing was tuned for gpt-5.4-nano.",
           "- Two judges (Fable 5.2, Astra); Neon did not grade this round. The Claude coordinator prepared the round and knew the key; its subagents "
           "received only the rules, the pair id and the file paths. The gpt-6-luna reports are public in this repository under their round-8 and round-9 "
           "ids, with the key; the graders are told not to look anything up.",
           "- The judges graded correctness only against the rubric and the report itself and did not open links.", ""]
    (HERE / "results.md").write_text("\n".join(md), encoding="utf-8", newline="\n")

    plain = lambda s: {k: (list(x) if isinstance(x, tuple) else x) for k, x in s.items()}
    json.dump({"premise": {"verdict": vp, **plain(premise)}, "slices": slices,
               "luna_reports_mean": {"round8": mean("old_round8"), "round9": mean("old_round9"), "round10": mean("old")},
               "regrade_vs_round8_mean_abs": statistics.mean(abs(x) for x in re8), "regrade_vs_round9_mean_abs": statistics.mean(abs(x) for x in re9),
               "axis_rows": axis_rows, "agreement": agree, "criteria_counts": {"criteria": len(crit), "nano_behind": len(behind), "nano_ahead": len(ahead)},
               "questions": rows},
              open(OUT / "summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
