# Round 8: the EBD of `1e36265` against the baseline, on unused questions

This folder is the record of the direct test: does the changed EBD (engine branch
`codex/ebd-v1-v2`, commit `1e36265`, V1 to V3) score higher than the baseline on questions
nobody looked at while it was changed? It is written for whoever changes EBD next. Start
with `results.md`.

## Result in short

- **The claim is not confirmed.** Over the sixteen questions EBD scores 62.2% and the baseline
  60.6%: +1.6 points, 95% interval [-0.7, +3.9], higher on 9 questions and lower on 7.
- By model: Haiku +3.4 points [-0.0, +7.1] (10 pairs higher, 6 lower); Luna -0.1 [-2.5, +2.5]
  (7 higher, 9 lower).
- No EBD run declined a request. EBD loses no pair by 10 points or more and wins two by that
  much (Q41 on Haiku, Q39 on Luna).
- The preset check on criteria with a negative weight goes against EBD: mean verdict 0.190
  against 0.130, interval of the difference [+0.007, +0.121]. In score terms that is 3.6 points
  taken from an EBD report against 2.9 from a baseline report.
- EBD costs more: on Haiku 7.0 researchers against 4.8, 0.75 USD against 0.50 and 479 s against
  186 s per run; on Luna 5.6 against 5.2, 0.37 USD against 0.30 and 290 s against 189 s.
- Leads, none of them named before grading: Communication Quality is lower for EBD on both
  models (-7.9 points, interval [-20.2, +3.9]); Implicit Criteria is higher (+4.6, [-0.6, +9.4]).
  `results.md` section 6 lists the criteria that go the same way on both models.

## What was compared

- **Questions**: sixteen (Q27 to Q42), drawn once at random with seed 691 from the 46
  ResearchRubrics questions not used in rounds 1 to 7 (`draw_round8.py`, `questions.csv`).
- **Runs**: baseline and EBD, one run per question, on Claude Haiku 5.5 and on GPT-6 Luna,
  all from engine commit `1e36265`. The branch differs from `main` only under
  `src/strategies/ebd/`, so the baseline is the one of the earlier rounds. Settings as in
  rounds 4 to 6: researcher ceiling 20, the baseline may plan up to 10 researchers per round,
  EBD defaults (answer planning on).
- **Grading**: 32 pairs (baseline, EBD) of one question and one model, blind, by Fable 5.2
  (`judgments/r8-claude-code/`) and Astra (`judgments/r8-codex/`) under the rules of the
  earlier rounds. Inside every question EBD is report_1 on one model and report_2 on the
  other.

The draw, the claim and the checks were fixed before any grade existed; the commit that adds
`analyze_round8.py` comes before the commits with the grades.

## Files

| File | What it holds |
|---|---|
| `results.md` | The result: the claim's verdict, each question on both models, slices, what the runs did, the axes, and two lists of criteria (EBD behind the baseline on both models, EBD ahead on both). |
| `runs.csv` | One row per graded report (64). `pipeline` is `baseline` or `ebd`. Run facts: `researchers_used`, `rounds`, `searches`, `report_words`, `cost_usd`, `duration_s`; for EBD also `ebd_stop_kind`, `ebd_stop_reason`, `ebd_necessary_goals`, `ebd_necessary_goals_exhausted_or_disputed`, `ebd_essential_questions`, `ebd_essential_questions_unanswered`, `ebd_answer_plan`, `ebd_answer_plan_conclusions`, `ebd_problems`. |
| `out/criteria.csv` | One row per rubric criterion. Mean verdict of the two judges (1 satisfied, 0.5 partly, 0 not) for `baseline_haiku`, `ebd_haiku`, `baseline_luna`, `ebd_luna`; `ebd_vs_baseline_*` is signed so that positive is better for EBD, also for criteria with a negative weight. |
| `out/pair_matrix.csv` | One row per question and model: both scores per judge and averaged, coverage, the verdicts on negative criteria, run facts side by side. |
| `out/report_scores.csv` | One row per report and judge: total and per rubric axis. |
| `out/summary.json` | The numbers of `results.md` for programs. |
| `questions.csv`, `draw_round8.py` | The sixteen questions with the benchmark's labels, and the draw. |
| `pairs.csv` | The blind pairs as the judges saw them. |
| `analyze_round8.py`, `build_runs.py` | The scripts. `python analysis/round8/analyze_round8.py` from the repository root rebuilds `results.md` and `out/`. |

Elsewhere in this repository: `reports/<report_id>.md` (the graded reports; find a
question's reports in `runs.csv`), `judgments/r8-*/<pair_id>.jsonl` (per report and
criterion: `verdict`, `reasoning`, `evidence_quotes`, `missing_elements`), `rubrics/`.

The run records (plan, goals, researcher notes, the writer's guidance with the answer plan)
are in the engine's working copy, git-ignored:
`local/experiments/<experiment>/runs/<run_id>/`; `experiment` and `run_id` are columns of
`runs.csv`.

## The three rounds on the changed EBD

| Round | Question it answers | Where |
|---|---|---|
| 6 | New EBD (V1 + V2) against old EBD, Haiku, the sixteen questions of round 5 | `analysis/round6/` |
| 7 | V3's answer plan against the V2 writer guidance on the same notes | `analysis/round7/` |
| 8 | The whole changed EBD against the baseline on sixteen unused questions, two models | this folder |

## What this round cannot show

- Which of V1, V2 or V3 causes a difference: it compares the whole EBD with the baseline.
- Anything from a single pair: one run per cell, and two runs of the same pipeline differed by
  about 7 points on average in the earlier rounds.
- How EBD does on questions labelled breadth High: none of the unused questions has that label.
