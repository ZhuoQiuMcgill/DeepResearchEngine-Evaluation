# DeepResearchEngine Evaluation

A blind, rubric-based comparison of two research strategies of
[DeepResearchEngine](https://github.com/ZhuoQiuMcgill/DeepResearchEngine): `ebd` and `baseline`.
The experiments are finished: eleven rounds, run and graded between 2026-11-21 and 2026-12-13.
This repository is their record: the reports that were graded, every judge's grades, and the
analysis of each round.

**If you want the data, start with [`analysis/RECORD.md`](analysis/RECORD.md).** It holds every
round in one file: an index of each round's official results, one table of all 446 graded
report copies and one of all 223 pairs, the grading sessions, the cost of the runs, and each
round's own files copied whole. It is written for programs and agents, not for reading through.

## How it was measured

- Each report answers one research request of the ResearchRubrics benchmark. Each request has an
  expert-written rubric of weighted criteria; the rubrics are the benchmark's, unchanged
  (`rubrics/`, see [`NOTICE.md`](NOTICE.md)).
- Reports were graded in pairs on the same question, blind: the graders were not told which
  strategy or model wrote a report, and each pair went to a grader with an empty context.
- A judge is an AI coding tool that was pointed at a round's package, read its task file and
  [`RULES.md`](RULES.md), graded every pair criterion by criterion on a three-level scale, and
  submitted its grades as a pull request. The judges are Fable 5.2 (Claude Code), Astra (Codex)
  and Neon (Antigravity); Opus 5.5 graded round 1 as a robustness check.
- The score of a report is `sum(weight x verdict) / sum(positive weights)`. A round compares the
  two reports of each pair.
- From round 5 on, each round's claim or premise, with the rule for its verdict, was committed
  before any judge of that round had finished grading.

## Rounds

| Round | What was compared | Questions | Pairs | Judges | Record |
|---|---|---|---|---|---|
| 1 | EBD against the baseline, three models, ceiling of 6 researchers | Q1-Q6 | 18 | 4 | `analysis/results.md` |
| 2 | EBD with a ceiling of 30 researchers against EBD with a ceiling of 6 | Q2-Q4 | 3 | 3 | `analysis/round2/` |
| 3 | EBD against the baseline on four more questions, three models | Q7-Q10 | 12 | 3 | `analysis/round3/` |
| 4 | EBD against the baseline again with a ceiling of 20 researchers, three models | Q1-Q10 | 30 | 3 | `analysis/round4/` |
| 5 | EBD against the baseline on new questions in two groups (broad, comparison), two models | Q11-Q26 | 32 | 3 | `analysis/round5/` |
| 6 | A changed EBD (engine commit `88ad2b6`) against the earlier EBD (`92f037b`) | Q11-Q26 | 16 | 2 | `analysis/round6/` |
| 7 | The changed EBD's answer plan against its earlier writer input, on the same research notes | Q11-Q26 | 16 | 2 | `analysis/round7/` |
| 8 | The changed EBD (`1e36265`) against the baseline on unused questions, two models | Q27-Q42 | 32 | 2 | `analysis/round8/` |
| 9 | EBD against the baseline on gpt-5.6-luna, and that model's baseline against gpt-6-luna's | Q27-Q42 | 32 | 2 | `analysis/round9/` |
| 10 | The baseline on gpt-5.4-nano against the baseline on gpt-6-luna | Q27-Q42 | 16 | 2 | `analysis/round10/` |
| 11 | EBD against the baseline on gpt-5.4-nano | Q27-Q42 | 16 | 2 | `analysis/round11/` |

In round 5 the third judge graded 16 of the 32 pairs.

Each round's folder has `results.md` (the result and its limits), `runs.csv` (which run produced
which report, with run facts), `pairs.csv` (the pairs as the judges saw them) and the script that
produced the result; from round 6 on also a `README.md`.

Rounds 5 to 11 fixed nine claims before grading; none was confirmed. Section 4 of
`analysis/RECORD.md` lists every official estimate with its interval and verdict.

## Where things are

| Path | Contents |
|---|---|
| `analysis/RECORD.md` | Every round's data in one file. Rebuilt by `python analysis/build_record.py`. |
| `analysis/results.md`, `analysis/round<N>/` | The analysis of each round. |
| `reports/<report_id>.md` | The graded reports. A report graded again in a later round has a new id there. |
| `rubrics/<rubric_id>.json` | The rubrics: numbered criteria with text, axis and weight. |
| `judgments/<judge>/<pair_id>.jsonl` | The grades: one line per report and criterion, with the verdict, the reasoning and the quoted evidence; `_meta.json` describes the session. Round 1's folders are named after the tool (`claude-code`, `codex`, ...), later ones `r<N>-<tool>`. |
| `RULES.md` | The grading rules every judge followed, the same text in every round. |
| `JUDGE_TASK.md` | The task file given to the judges of round 1. It was this repository's README while the experiments ran. |
| `tools/validate.py` | The check of a judge's output (format and completeness; it does not grade). |
| `pairs.csv` | The pairs of round 1. |

## Branches

- `main` and `analysis` hold the same commit.
- `round2` to `round11` are the blind packages of those rounds as the judges received them
  (reports, rubrics, pairs, the task file as `README.md`), with the judges' grades merged in after
  the experiments ended. Round 1's package is `main` at commit `62623ee`.
- The judges' branches (`claude-code`, `codex`, `r2-codex`, ...) are their submissions, merged by
  pull requests #1 to #28.

## Rebuilding the numbers

The scripts need Python 3 and no packages. From the repository root:

```
python analysis/build_record.py
python analysis/round11/analyze_round11.py
```

The first rebuilds `analysis/RECORD.md` and checks every score in it against each round's own
score table; the second (and its siblings in the other round folders) rebuilds one round's
`results.md` from the grade files.
