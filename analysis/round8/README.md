# Round 8: the EBD of `1e36265` against the baseline, on unused questions

This folder is the record of the direct test: does the changed EBD (engine branch
`codex/ebd-v1-v2`, commit `1e36265`, V1 to V3) score higher than the baseline on questions
nobody looked at while it was changed? It is written for whoever changes EBD next. Start
with `results.md`.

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
