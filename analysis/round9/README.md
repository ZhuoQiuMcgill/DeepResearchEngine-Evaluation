# Round 9: EBD and the baseline on the previous Luna

This folder is the record of the last test. Its question was: what happens to EBD and to the
baseline when the model is less capable? The model chosen for it, the previous Luna, turned
out to score higher than the current one, so the round does not answer that question; it
shows EBD and the baseline on one more model. It is written for whoever changes EBD next.
Start with `results.md`.

## Result in short

Scores are percentages of a rubric's weighted requirements; differences are in points; every
score is the mean of two judges (Fable 5.2, Astra); intervals are 95%.

| | Difference | Interval | Higher / lower | Verdict |
|---|---|---|---|---|
| Premise: baseline on gpt-5.6-luna − baseline on gpt-6-luna | +8.8 | [+5.2, +12.5] | 15 / 1 | reversed: the older model scores higher |
| Claim 1: EBD − baseline on gpt-5.6-luna (71.5% vs 68.8%) | +2.7 | [−0.6, +6.4] | 11 / 5 | not confirmed |
| Round 8, same questions: EBD − baseline on gpt-6-luna | −0.1 | [−2.6, +2.6] | 7 / 9 | |
| Claim 2: the margin on gpt-5.6-luna minus the margin on gpt-6-luna | +2.8 | [−0.2, +6.2] | 10 / 6 | not confirmed |

- The previous Luna is not the weaker model here. Its baseline reports score 8.8 points above
  gpt-6-luna's on the same sixteen questions, and each judge alone says so. It costs twice as
  much per token and writes longer reports (about 700 words more), but across the questions
  the extra length does not go with the extra score.
- On it EBD is 2.7 points above the baseline, with an interval that includes zero. Astra alone
  puts EBD ahead (+4.2, [+0.4, +8.3]); Fable alone does not (+1.2, [−3.9, +6.0]).
- No sign that EBD helps more on the weaker model of the pair: the margin is −0.1 on
  gpt-6-luna (the weaker one, as it turned out) and +2.7 on gpt-5.6-luna.
- No EBD run declined. On gpt-5.6-luna EBD used fewer researchers than the baseline (5.2 vs
  5.9) and cost the same (0.394 vs 0.397 USD per run).
- By rubric axis (leads, not findings): EBD is ahead on Implicit Criteria (+9.1,
  [+4.2, +14.3]) and behind on Communication Quality (−5.7, [−13.3, +2.5]), the same
  directions as in round 8.

## What was compared

- **Questions**: the sixteen of round 8 (Q27 to Q42, `analysis/round8/questions.csv`). EBD was
  not changed after round 8, so nothing was tuned on them.
- **Runs**: baseline and EBD, one run per question, on **gpt-5.6-luna**, the previous Luna
  (2026-06), from engine commit `1e36265` with the settings of the round-8 Luna runs. Only the
  model differs. The engine has no profile for this model in its tracked files; the runs
  used the git-ignored wrapper `local/round9/with-luna56.ts`, which registers a profile
  `luna56` at run time: the `luna` profile with the model id and the prices changed.
- **Grading**: 32 blind pairs, by Fable 5.2 (`judgments/r9-claude-code/`) and Astra
  (`judgments/r9-codex/`) under the rules of the earlier rounds.
  - Set A, 16 pairs: EBD against the baseline, both on gpt-5.6-luna.
  - Set B, 16 pairs: the baseline on gpt-5.6-luna against the baseline on gpt-6-luna. The
    gpt-6-luna report is the round-8 run's report, unchanged, under a new id.

The claims were fixed before any grade existed; the commit that adds `analyze_round9.py`
comes before the commits with the grades.

## Files

| File | What it holds |
|---|---|
| `results.md` | The result: the two claims and the premise, each question, slices, what the runs did, the axes, and lists of criteria. |
| `runs.csv` | One row per graded report copy (64). `set` is A or B; `model` is `luna56` (gpt-5.6-luna) or `luna` (gpt-6-luna); `pipeline` is `baseline` or `ebd`. The gpt-5.6-luna baseline report of a question is in both sets under two ids. `round8_report_id` is the id a gpt-6-luna report had in round 8. Run facts as in round 8. |
| `out/question_matrix.csv` | One row per question: the six scores (EBD and baseline on gpt-5.6-luna; the baseline on both models in set B; EBD and baseline on gpt-6-luna with the round-8 grades), the three differences `a`, `b`, `c`, `a_minus_c`, and run facts for the four runs. |
| `out/criteria.csv` | One row per rubric criterion: mean verdict of the two judges for the six reports, and three signed columns (positive is better for the first named): `ebd_vs_baseline_56`, `ebd_vs_baseline_6_round8`, `model_56_vs_6`. |
| `out/report_scores.csv` | One row per report copy and judge: total and per rubric axis. |
| `out/summary.json` | The numbers of `results.md` for programs. |
| `pairs.csv` | The blind pairs as the judges saw them. |
| `analyze_round9.py`, `build_runs.py` | The scripts. `python analysis/round9/analyze_round9.py` from the repository root rebuilds `results.md` and `out/`. |

Elsewhere in this repository: `reports/<report_id>.md` (the graded reports),
`judgments/r9-*/<pair_id>.jsonl` (per report and criterion: `verdict`, `reasoning`,
`evidence_quotes`, `missing_elements`), `rubrics/`, and round 8's record in `analysis/round8/`.

The run records (plan, goals, researcher notes, writer guidance) are in the engine's working
copy, git-ignored: `local/experiments/<experiment>/runs/<run_id>/`; both are columns of
`runs.csv`.

## What this round cannot show

- What a less capable model does: the one older model tested, one version back, scored higher
  than the current one.
- Anything from a single pair: one run per cell.
- Whether EBD could be tuned for a weaker model: nothing was changed for it.
