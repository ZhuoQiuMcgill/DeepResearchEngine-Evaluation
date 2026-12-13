# Round 10: is gpt-5.4-nano a weaker model on this task?

This folder is the record of a premise check. Round 9 wanted to see EBD and the baseline on a
less capable model, but the model chosen for it (gpt-5.6-luna) scored higher than gpt-6-luna.
So before EBD is run on another model, this round checks whether that model is in fact weaker.
Start with `results.md`.

## Result in short

Scores are percentages of a rubric's weighted requirements; differences are in points; every
score is the mean of two judges (Fable 5.2, Astra); intervals are 95%.

**The premise is shown: gpt-5.4-nano is weaker than gpt-6-luna on this task.** Its baseline
reports score 58.1% against 63.5%, a difference of -5.4 points, interval [-8.7, -2.0], lower
in 13 of 16 questions. Each judge alone says the same (Fable -4.5 [-8.6, -0.7], Astra -6.2
[-9.7, -2.9]). An independent recomputation from the raw grade files gives the same numbers.

- gpt-5.4-nano did more work, not less: 7.0 researchers per run against 5.2, 35 searches
  against 24, reports about 800 words longer, at 0.54 USD per run against 0.30. The extra
  length does not go with the score across the questions (correlation +0.01).
- By rubric axis (a lead, not a finding): it is behind on Implicit Criteria (-10.6,
  [-18.9, -2.8]) and level on Explicit Criteria (-0.2).
- So round 11 runs EBD on gpt-5.4-nano (`analysis/round11/`).

## What was compared

- **Questions**: the sixteen of round 8 (Q27 to Q42, `analysis/round8/questions.csv`).
- **Runs**: the baseline, one run per question, on **gpt-5.4-nano** (snapshot 2026-03-17), from
  engine commit `1e36265` with the settings of the round-8 Luna runs. Only the model differs.
  The engine has no profile for this model in its tracked files; the runs used the git-ignored
  wrapper `local/round10/with-model.ts`, which registers a profile `nano54` at run time: the
  `luna` profile with the model id and the prices changed.
- **Grading**: 16 blind pairs, by Fable 5.2 (`judgments/r10-claude-code/`) and Astra
  (`judgments/r10-codex/`) under the rules of the earlier rounds. Each pair is the baseline's
  report on gpt-5.4-nano and the baseline's report on gpt-6-luna for one question; the
  gpt-6-luna report is the round-8 run's report, unchanged, under a new id.

The premise and what follows from it were fixed before any grade existed; the commit that adds
`analyze_round10.py` comes before the commits with the grades. If the premise is shown, round
11 runs EBD on gpt-5.4-nano (its two claims are in the header of `analyze_round10.py`).

## Files

| File | What it holds |
|---|---|
| `results.md` | The result: the premise, each question, slices, what the runs did, the axes, and lists of criteria. |
| `runs.csv` | One row per graded report copy (32). `model` is `nano54` (gpt-5.4-nano) or `luna` (gpt-6-luna); `round8_report_id` is the id a gpt-6-luna report had in round 8. Run facts as in round 8. |
| `out/question_matrix.csv` | One row per question: the two scores, the difference, the gpt-6-luna report's scores in rounds 8 and 9, and run facts for the two runs. |
| `out/criteria.csv` | One row per rubric criterion: mean verdict of the two judges for the two reports, and `nano_vs_luna` (positive is better for gpt-5.4-nano). |
| `out/report_scores.csv` | One row per report copy and judge: total and per rubric axis. |
| `out/summary.json` | The numbers of `results.md` for programs. |
| `pairs.csv` | The blind pairs as the judges saw them. |
| `analyze_round10.py`, `build_runs.py` | The scripts. `python analysis/round10/analyze_round10.py` from the repository root rebuilds `results.md` and `out/`. |

Elsewhere in this repository: `reports/<report_id>.md` (the graded reports),
`judgments/r10-*/<pair_id>.jsonl`, `rubrics/`, and the records of rounds 8 and 9 in
`analysis/round8/` and `analysis/round9/`.

The run records are in the engine's working copy, git-ignored:
`local/experiments/<experiment>/runs/<run_id>/`; both are columns of `runs.csv`.
