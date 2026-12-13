# Round 11: EBD and the baseline on a weaker model (gpt-5.4-nano)

This folder is the record of one test: does EBD help more when the model is weaker? Round 10
showed that gpt-5.4-nano is weaker than gpt-6-luna on the sixteen questions of round 8 with
the baseline (-5.4 points, interval [-8.7, -2.0]). Here EBD runs on that model against the
baseline. Start with `results.md`.

## Result in short

Scores are percentages of a rubric's weighted requirements; differences are in points; every
score is the mean of two judges (Fable 5.2, Astra); intervals are 95%.

**Neither claim is confirmed.**

- **Claim 1 (EBD scores higher than the baseline on gpt-5.4-nano): not confirmed.** EBD 59.7%,
  baseline 57.5%, +2.1 points, interval [-3.0, +7.3]; EBD is ahead in 11 of 16 questions.
  Fable alone +1.8 [-4.1, +8.0], Astra alone +2.4 [-2.7, +7.3].
- **Claim 2 (EBD's margin is larger than on gpt-6-luna in round 8, which was -0.1): not
  confirmed.** +2.3 points, interval [-3.9, +8.7]; larger in 10 of 16 questions.
- An independent recomputation from the raw grade files gives the same numbers.
- The result of a single question moves much more on this model: the sixteen differences have
  a standard deviation of 11.1 points, against 5.6 on gpt-6-luna. EBD wins four questions by
  10 points or more (Q31, Q33, Q34, Q41) and loses two by as much (Q29, Q40). That is why the
  interval is wide.
- No EBD run declined a request; criteria with a negative weight show no difference.
- What the runs did: EBD used 8.5 researchers in 3.1 rounds with 43 searches, wrote about
  3,980 words and cost 0.70 USD per run; the baseline 7.0 researchers, 1.7 rounds, 35
  searches, about 3,070 words, 0.54 USD. EBD stopped as saturated in 12 runs and as complete
  in 4 (on gpt-6-luna: 7 and 9), wrote an answer plan in 12 runs (15), and recorded a problem
  with its own procedure in 10 runs (1): mostly researcher sections without the goal id the
  brief asks for, and five fallbacks of the environment analysis or the round analyst.
- Leads, not findings: the six EBD runs with no recorded problem average +6.3 points against
  the baseline, the ten with one -0.4. `across_models.md` puts these sixteen questions on the
  four models tested so far side by side: the margin is +3.4 (Haiku 5.5), +2.7 (gpt-5.6-luna),
  -0.1 (gpt-6-luna) and +2.1 (gpt-5.4-nano), with no order by model strength; which questions
  EBD wins on one model says little about another (correlations between -0.20 and +0.49);
  Q37 and Q39 are won on all four models and Q40 is lost on all four.
- The sixteen baseline reports were graded in round 10 and again here; a report's two scores
  differ by 2.6 points on average.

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
| `across_models.md`, `across_models.py` | Exploratory, made after grading: EBD minus the baseline on these sixteen questions for the four models tested (rounds 8, 9 and 11), per question, and how little one model's result carries over to another. |
| `analyze_round11.py`, `build_runs.py` | The scripts. `python analysis/round11/analyze_round11.py` from the repository root rebuilds `results.md` and `out/`. |

Elsewhere in this repository: `reports/<report_id>.md` (the graded reports),
`judgments/r11-*/<pair_id>.jsonl`, `rubrics/`, and the records of rounds 8, 9 and 10 in
`analysis/round8/`, `analysis/round9/` and `analysis/round10/`.

The run records are in the engine's working copy, git-ignored:
`local/experiments/<experiment>/runs/<run_id>/`; both are columns of `runs.csv`.
