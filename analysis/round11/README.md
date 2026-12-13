# Round 11: EBD and the baseline on a weaker model (gpt-5.4-nano)

This folder is the record of one test: does EBD help more when the model is weaker? Round 10
showed that gpt-5.4-nano is weaker than gpt-6-luna on the sixteen questions of round 8 with
the baseline (-5.4 points, interval [-8.7, -2.0]). Here EBD runs on that model against the
baseline. Start with `results.md`.

## What was compared

- **Questions**: the sixteen of round 8 (Q27 to Q42; `analysis/round8/questions.csv`).
- **Model**: gpt-5.4-nano for both pipelines (researchers, strategy calls and writer).
- **Pipelines**: EBD and the baseline of engine commit `1e36265`, with the settings of the
  round-8 Luna runs (ceiling of 20 researchers; the baseline with at most 10 per round; EBD
  with its defaults). Nothing was tuned for this model.
- **Runs**: one per question and pipeline. The baseline runs are those of round 10 (their
  reports unchanged, under new ids); the EBD runs were made about an hour later. The engine
  has no profile for this model in its tracked files; the runs used the git-ignored wrapper
  `local/round10/with-model.ts`, which registers a profile `nano54` at run time: the `luna`
  profile with the model id and the prices changed.
- **Grading**: 16 blind pairs, by Fable 5.2 (`judgments/r11-claude-code/`) and Astra
  (`judgments/r11-codex/`) under the rules of the earlier rounds. EBD's report takes the place
  it had in the round-8 Luna pair of the same question (report_1 in eight pairs).

## Fixed before grading

The two claims were written in the header of `analysis/round10/analyze_round10.py` before
round 10 was graded, and are repeated in the header of `analyze_round11.py`, which was
committed before any grade of this round existed:

1. On gpt-5.4-nano EBD scores higher than the baseline (95% interval of the mean difference
   above zero, both places weighted equally).
2. EBD's margin over the baseline is larger on gpt-5.4-nano than it was on gpt-6-luna in
   round 8 (95% interval of the mean per-question difference of the two margins above zero).

## Files

| File | What it holds |
|---|---|
| `results.md` | The result: the two claims, the three models side by side, each question, slices, what the runs did, the axes, and lists of criteria. |
| `runs.csv` | One row per graded report copy (32). `pipeline` is `ebd` or `baseline`; `round10_report_id` is the id a baseline report had in round 10. Run facts as in round 8. |
| `out/question_matrix.csv` | One row per question: the two scores, the difference, the round-8 Luna scores and difference, and run facts for the four runs. |
| `out/criteria.csv` | One row per rubric criterion: mean verdict of the two judges for the two reports here and the two round-8 Luna reports, and `ebd_vs_baseline_*` (positive is better for EBD). |
| `out/report_scores.csv` | One row per report copy and judge: total and per rubric axis. |
| `out/summary.json` | The numbers of `results.md` for programs. |
| `pairs.csv` | The blind pairs as the judges saw them. |
| `analyze_round11.py`, `build_runs.py` | The scripts. `python analysis/round11/analyze_round11.py` from the repository root rebuilds `results.md` and `out/`. |

Elsewhere in this repository: `reports/<report_id>.md` (the graded reports),
`judgments/r11-*/<pair_id>.jsonl`, `rubrics/`, and the records of rounds 8, 9 and 10 in
`analysis/round8/`, `analysis/round9/` and `analysis/round10/`.

The run records are in the engine's working copy, git-ignored:
`local/experiments/<experiment>/runs/<run_id>/`; both are columns of `runs.csv`.
