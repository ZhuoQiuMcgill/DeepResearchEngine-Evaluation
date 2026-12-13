# Round 7: V3's answer plan against the V2 writer input

This folder is the record of one test: on the same research notes, does the report written
with EBD V3's answer plan (engine branch `codex/ebd-v1-v2`, commit `1e36265`) score higher
than the report written with the V2 guidance? It is written for whoever changes EBD next.
Start with `results.md`.

## What was compared

V3 changes only what the writer is told, so research was not repeated.

- **The notes**: the sixteen round-6 runs (V2, engine `88ad2b6`, Claude Haiku 5.5, questions
  Q11 to Q26). For each run a harness took the strategy state recorded with the run's last
  decision and the material and outline the run saved in `synthesis.json`.
- **v2**: the writer called with the V2 guidance (`answerPlanning: false`). The harness
  checked that this guidance is identical, character for character, to the one the round-6
  run gave its own writer.
- **v3**: the writer called with V3's guidance. The answer planner ran once per run; the
  material and outline are identical to v2's.
- Same question, same date (2026-12-12), same writer model and settings. Engine code at
  `1e36265` for both writer calls.
- Each pair (v3 report, v2 report of the same question) was graded blind by Fable 5.2
  (`judgments/r7-claude-code/`) and Astra (`judgments/r7-codex/`) under the rules of the
  earlier rounds. The v3 report is report_1 in 8 of the 16 pairs.

The harness is `local/round7/rewrite.ts` in the engine's working copy (git-ignored; it calls
the engine's own `finalize`, writer and URL repair and changes no engine file). Its output is
in the engine's `local/experiments/rubric-eval-ebdv3-rewrite-20261213/<task>/`.

The claim and the checks were written into `analyze_round7.py` before any grade existed
(commit `f9a2be1`).

## Files

| File | What it holds |
|---|---|
| `results.md` | The result: the claim's verdict, each question, the place effect, what a second writing of the same input changes, the axes, and three lists of criteria. |
| `guidance/<rubric>-v2.txt`, `guidance/<rubric>-v3.txt` | The guidance each writer call received. The v3 file holds the answer plan: per requirement a line each for Deliver, Proposed conclusion, Support, Counterevidence, Qualification and Other essential evidence. Compare the two files of a question to see what the planner added. |
| `runs.csv` | One row per graded report (32). `version` is `v2` or `v3`. Writer facts (`report_words`, `writer_output_tokens`, `writer_cost_usd`, `writer_diagnostics`) and, on v3 rows, planner facts (`plan_present`, `plan_requirements`, `plan_proposed_conclusions`, `planner_cost_usd`, `planner_duration_s`). `round6_report_id` is the report the round-6 run itself wrote from the same notes. |
| `out/criteria.csv` | One row per rubric criterion. Mean verdict of the two judges (1 satisfied, 0.5 partly, 0 not) for `baseline_round5`, `old_ebd_round5`, `v2_report_round6` (the round-6 run's own report), `v2_rewrite_round7` and `v3_round7`. `v3_vs_v2` and `v3_vs_baseline` are signed so that positive is better for V3, also for criteria with a negative weight. |
| `out/pair_matrix.csv` | One row per question: both scores per judge and averaged, the round-6 and baseline scores, coverage, the verdicts on negative criteria, lengths. |
| `out/report_scores.csv` | One row per report and judge: total and per rubric axis. |
| `out/summary.json` | The numbers of `results.md` for programs. |
| `pairs.csv` | The blind pairs as the judges saw them. |
| `analyze_round7.py`, `build_runs.py` | The scripts. `python analysis/round7/analyze_round7.py` from the repository root rebuilds `results.md` and `out/`. |

Elsewhere in this repository: `reports/<report_id>.md` (the graded reports),
`judgments/r7-*/<pair_id>.jsonl` (per report and criterion: `verdict`, `reasoning`,
`evidence_quotes`, `missing_elements`), `rubrics/`, and `analysis/round6/` (new EBD against
old EBD, where these notes come from).

## How to read a criterion

`out/criteria.csv` has three columns for the same notes: the round-6 run's own report, the
rewritten v2 report and the v3 report. The first two got the same input, so where they
differ the writer's own variation is at work. A criterion where the two v2 columns agree and
v3 differs is the better lead on what the plan changed. To see why, open the question's two
guidance files and the judges' `reasoning` for that criterion.

## What this round cannot show

- Anything about research: the notes are the same in both arms.
- Whether the effect carries over to other questions or models. The sixteen questions are
  the ones whose results were read before V2 and V3 were written, and only Haiku ran.
- One writing per version and question, and one planner call per question.
