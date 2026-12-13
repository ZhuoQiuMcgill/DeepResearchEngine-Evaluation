# Round 6: new EBD against old EBD

This folder is the record of one test: does the EBD of engine branch `codex/ebd-v1-v2`
(commit `88ad2b6`, "V1 and V2") write better reports than the EBD of `main` (`92f037b`)?
It is written for whoever changes EBD next. Start with `results.md`.

## What was compared

- **New EBD**: branch `codex/ebd-v1-v2` at `88ad2b6`, one run per question on Claude Haiku 5.5,
  researcher ceiling 20, the sixteen questions of round 5 (Q11 to Q26).
- **Old EBD**: the round-5 Haiku reports of the same questions, generated on `main` `92f037b`
  with the same settings. They were not generated again.
- Each pair (new report, old report of the same question) was graded blind by two judges,
  Fable 5.2 (`judgments/r6-claude-code/`) and Astra (`judgments/r6-codex/`), under the rules
  of the earlier rounds (`RULES.md` on branch `round6`). The new report is report_1 in 8 of
  the 16 pairs.
- The baseline did not run and was not graded in this round. Where a file shows the
  baseline, it is the round-5 Haiku baseline report with its round-5 grades from the same
  two judges.

The claim and the checks were written into `analyze_round6.py` before any grade existed
(commit `bbd5661`). The numbers without Q14 and Q22 in the later sections, and the row with
both places weighted equally, were added after the grades were in; the script's header says why.

## Files

| File | What it holds |
|---|---|
| `results.md` | The result: the claim's verdict, each question, the runs, the axes, and three lists of criteria (worse than the old EBD, better than it, still behind the baseline). The old EBD declined Q14 and Q22, so most tables also give their numbers without those two questions, and the first two criterion lists leave them out. |
| `runs.csv` | One row per graded report (32). `version` is `new` or `old`. Run facts: `ebd_stop_kind`, `ebd_stop_reason`, `researchers_used`, `rounds`, `ebd_goals`, `ebd_necessary_goals`, `ebd_necessary_goals_exhausted_or_disputed`, `report_words`, `cost_usd`, `duration_s`. For the new version also `ebd_requirements`, `ebd_essential_questions` and `ebd_essential_questions_unanswered` (essential questions still `assumed` at the stop). `round5_report_id` is the id the old report had in round 5. |
| `out/criteria.csv` | One row per rubric criterion (all sixteen rubrics). Mean verdict of the two judges (1 satisfied, 0.5 partly, 0 not) for `baseline_round5`, `old_ebd_round5`, `old_ebd_round6`, `new_ebd_round6`. `new_vs_old` and `new_vs_baseline` are signed so that positive is better for the new EBD, also for criteria with a negative weight. |
| `out/pair_matrix.csv` | One row per question: scores of both versions, per judge and averaged, the baseline's round-5 score, coverage, and the run facts side by side. |
| `out/report_scores.csv` | One row per report and judge: total and per rubric axis. |
| `out/summary.json` | The numbers of `results.md` for programs. |
| `pairs.csv` | The blind pairs as the judges saw them. |
| `analyze_round6.py`, `build_runs.py` | The scripts. `python analysis/round6/analyze_round6.py` from the repository root rebuilds `results.md` and `out/`. |

Elsewhere in this repository:

- `reports/<report_id>.md`: the graded reports. Find a question's two reports in `runs.csv`.
- `judgments/r6-claude-code/<pair_id>.jsonl` and `judgments/r6-codex/<pair_id>.jsonl`: one
  line per report and criterion with `verdict`, `reasoning`, `evidence_quotes` and
  `missing_elements`. To see why a criterion was lost, filter the pair's file by
  `report_id` and `criterion_index` and read `reasoning` and `missing_elements`.
- `rubrics/<rubric_id>.json`: the criteria with weights and axes.
- `analysis/round5/`: the round in which the old EBD met the baseline, including the Luna
  runs and the baseline's reports.

The run records (plan, goals, researcher notes, what the writer was told) are not in this
repository. They are in the engine's working copy, git-ignored:
`local/experiments/<experiment>/runs/<run_id>/` with `events.jsonl`, `synthesis.json`,
`results/` and `report.md`; `experiment` and `run_id` are columns of `runs.csv`. For the
new version, the plan's answer requirements and question priorities are in the last
`decision` event of `events.jsonl` under `strategyState.map.events[]`.

## How to use this for the next change

1. Read section 1 of `results.md` for the verdict and section 2 for the questions that moved.
2. Section 7 lists the criteria to act on. A single criterion on a single question is one
   run and two judges, so treat it as a lead and open the report and the judges' reasoning
   before changing anything for it. A kind of content that is missing across several
   questions is the stronger signal.
3. Check the cost side in section 5 before adding more searches.

## What this round cannot show

- The sixteen questions are the ones whose round-5 results were read before EBD was
  changed. A gain here shows the change does what it was meant to do on these questions.
  Whether it carries over needs questions nobody has looked at (46 of the benchmark's
  questions are unused) and a second model (Luna).
- One run per question. In the earlier rounds, two runs of the same unchanged pipeline
  differed by about 7 points on average, so one question's difference is weak evidence.
- "New EBD minus baseline" compares grades from two grading sessions.
