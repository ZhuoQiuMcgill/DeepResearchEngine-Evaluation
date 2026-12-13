# RECORD: all data of the EBD against baseline evaluation, rounds 1 to 11

Built 2026-12-13 by `analysis/build_record.py` from the files of this repository (branches `main` and `analysis` hold the same commit). A consolidated record for programs and agents; it is not written to be read through. To rebuild: `python analysis/build_record.py`.

## 0. Conventions

- Score of a report by one judge = sum(weight x verdict) / sum(positive weights) over the rubric's criteria; verdict is 1 (Satisfied), 0.5 (Partially Satisfied), 0 (Not Satisfied). A criterion with a negative weight describes a failure; a satisfied one subtracts.
- `primary` score of a report = mean over the round's primary judges (rounds 1-4: Fable 5.2, Astra, Neon; rounds 5-11: Fable 5.2, Astra).
- In the csv tables of section A scores are fractions of 1 with four decimals. In the index (section 4) and the group table (section 5) scores are percentages and differences are percentage points. Intervals are 95%.
- A pair is two reports on one question graded blind in one session by each judge. `treatment` is the report whose effect the round measures; `diff` = treatment - control.
- A report copy is one graded file `reports/<report_id>.md`. The same report text graded again in a later round has a new id; `earlier_report_id` is the id it had before.
- Section A is computed here from `judgments/` and the run tables with one formula. Section 4 holds each round's official numbers, copied from its summary file; where both give a number for the same thing they agree (checked at build time for every report score and for the estimates listed in CHECKS in the script).
- Section B holds each round's own files, whole and unchanged, between `BEGIN FILE` and `END FILE` lines.
- Not in this file: the verdict and reasoning for each criterion (`judgments/<folder>/<pair_id>.jsonl`), the mean verdict per criterion (`analysis/round*/out/criteria.csv`), each judge's score per rubric axis (`analysis/**/out/report_scores.csv`), the reports (`reports/`), the rubrics (`rubrics/`).

## 1. Rounds

```csv
round,what,run_dates_utc,questions,models,engine_commits,report_copies,first_graded_here,pairs,judges(pairs graded),gradings,package_branch,package_commit,pull_requests,record
1,"EBD against the baseline on Q1-Q6, three models, researcher ceiling 6. Four judges graded; three form the primary mean (Opus 5.5 is a robustness check).",20261121..20261121,Q1-Q6 (6),deepseek haiku luna,4624de8 92f037b f1cc9de,36,36,18,Fable 5.2(18) Astra(18) Neon(18) Opus 5.5(18),3336,main,62623ee,#1(claude-code;MERGED) #2(claude-code-fable;MERGED) #3(codex;MERGED) #4(antigravity;MERGED),analysis/
2,"EBD with a researcher ceiling of 30 against EBD with ceiling 6 (the round-1 report, graded again), Haiku 5.5, Q2-Q4.",20261210..20261210,Q2-Q4 (3),haiku,92f037b f1cc9de,6,3,3,Fable 5.2(3) Astra(3) Neon(3),402,round2,46316f9,#5(r2-codex;MERGED) #6(r2-antigravity;MERGED) #7(r2-claude-code;MERGED),analysis/round2/
3,"EBD against the baseline on four more questions (Q7-Q10), three models, ceiling 6; reported together with round 1 as ten questions.",20261212..20261212,Q7-Q10 (4),deepseek haiku luna,92f037b,24,24,12,Fable 5.2(12) Astra(12) Neon(12),1818,round3,84dcd02,#8(r3-codex;MERGED) #9(r3-claude-code;MERGED) #10(r3-antigravity;MERGED),analysis/round3/
4,"EBD against the baseline on Q1-Q10 again, with a ceiling of 20 researchers, three models.",20261212..20261212,Q1-Q10 (10),deepseek haiku luna,92f037b,60,60,30,Fable 5.2(30) Astra(30) Neon(30),4320,round4,ca907b9,#11(r4-codex;MERGED) #12(r4-claude-code;MERGED) #13(r4-antigravity;MERGED),analysis/round4/
5,"EBD against the baseline on sixteen new questions (Q11-Q26) in two groups (broad, comparison), Haiku 5.5 and GPT-6 Luna, ceiling 20. First round with claims fixed before grading. Neon graded 16 of the 32 pairs.",20261212..20261212,Q11-Q26 (16),haiku luna,92f037b,64,64,32,Fable 5.2(32) Astra(32) Neon(16),4360,round5,86ab181,#14(r5-claude-code;MERGED) #15(r5-codex;MERGED) #16(r5-antigravity;MERGED),analysis/round5/
6,"The EBD of branch codex/ebd-v1-v2 (commit 88ad2b6) against the EBD of main (commit 92f037b; the round-5 reports, graded again), Haiku 5.5, Q11-Q26.",20261212..20261212,Q11-Q26 (16),haiku,88ad2b6 92f037b,32,16,16,Fable 5.2(16) Astra(16),1748,round6,e8745dd,#17(r6-claude-code;MERGED) #18(r6-codex;MERGED),analysis/round6/
7,"V3's answer plan against the V2 writer input: the round-6 research notes written again twice by the writer of commit 1e36265, Haiku 5.5, Q11-Q26.",20261212..20261212,Q11-Q26 (16),haiku,1e36265 88ad2b6,32,32,16,Fable 5.2(16) Astra(16),1748,round7,abc9e93,#19(r7-codex;MERGED) #20(r7-claude-code;MERGED),analysis/round7/
8,"The EBD of commit 1e36265 (V1 to V3) against the baseline on sixteen unused questions (Q27-Q42), Haiku 5.5 and GPT-6 Luna.",20261213..20261213,Q27-Q42 (16),haiku luna,1e36265,64,64,32,Fable 5.2(32) Astra(32),3392,round8,1d2f450,#21(r8-claude-code;MERGED) #22(r8-codex;MERGED),analysis/round8/
9,"Set A: EBD against the baseline on gpt-5.6-luna. Set B (premise): the baseline on gpt-5.6-luna against the baseline on gpt-6-luna (round-8 reports, graded again). Q27-Q42.",20261213..20261213,Q27-Q42 (16),luna luna56,1e36265,64,48,32,Fable 5.2(32) Astra(32),3392,round9,6d4e138,#23(r9-claude-code;MERGED) #24(r9-codex;MERGED),analysis/round9/
10,"Premise check: the baseline on gpt-5.4-nano against the baseline on gpt-6-luna (round-8 reports, graded again). Q27-Q42.",20261213..20261213,Q27-Q42 (16),luna nano54,1e36265,32,16,16,Fable 5.2(16) Astra(16),1696,round10,f21c698,#25(r10-claude-code;MERGED) #26(r10-codex;MERGED),analysis/round10/
11,"EBD against the baseline on gpt-5.4-nano (the baseline reports are round 10's, graded again). Q27-Q42.",20261213..20261213,Q27-Q42 (16),nano54,1e36265,32,16,16,Fable 5.2(16) Astra(16),1696,round11,8975266,#27(r11-claude-code;MERGED) #28(r11-codex;MERGED),analysis/round11/
```

Pull requests as fetched 2026-12-13T08:52:17Z from github.com/ZhuoQiuMcgill/DeepResearchEngine-Evaluation. `package_commit` is the commit of the round's package as its judges cloned it. `run_dates_utc` are the dates in the ids of the runs first graded in that round (round 7: the dates of the writing). `first_graded_here` counts report copies whose run was not graded in an earlier round.

Titles of the rounds' result files:

- Round 1: Results
- Round 2: Round 2: EBD with a researcher ceiling of 30
- Round 3: Round 3: the four remaining domains, and all ten questions together
- Round 4: Round 4: the ten questions again, with a ceiling of 20 researchers
- Round 5: Round 5: does EBD do better on broad questions?
- Round 6: Round 6: the EBD of branch `codex/ebd-v1-v2` against the EBD of main
- Round 7: Round 7: V3's answer plan against the V2 writer input, on the same research
- Round 8: Round 8: the EBD of `1e36265` (V1 to V3) against the baseline, on unused questions
- Round 9: Round 9: EBD and the baseline on the previous Luna (gpt-5.6-luna)
- Round 10: Round 10: is gpt-5.4-nano a weaker model on this task?
- Round 11: Round 11: EBD and the baseline on a weaker model (gpt-5.4-nano)

### 1.1 How EBD changed from the original strategy to V3

V1, V2 and V3 are cumulative revisions of the EBD strategy. They changed prompts and control flow inside `src/strategies/ebd/`. The baseline strategy, shared research tools and shared writer stayed unchanged. **Round 6 tested V1 and V2 together. Round 7 isolated V3's answer planner.** Differences below are percentage points (pp) with 95% intervals where shown.

#### Original EBD · What counted as enough research?

The [original strategy](https://github.com/ZhuoQiuMcgill/DeepResearchEngine/tree/92f037bce80889ffd92577b1c6bdd963eefe46f8/src/strategies/ebd) identified the user's purpose, constraints and assumptions, split the answer into sections, dispatched researchers in parallel and checked for conflicts. It passed an outline and sourced notes to the writer. A section could count as covered once researchers confirmed half its active questions, even if the question central to the user's decision was still open.

On Haiku 5.5 and GPT-6 Luna, EBD's lead over the baseline shrank from **+6.62 pp** on Q1–Q6 (round 1) to **+2.38 pp** on Q1–Q10 (round 3). With the researcher ceiling raised from 6 to 20, the gap on Q1–Q10 was **−1.22 pp** (round 4). On 16 fresh questions in [round 5](round5/results.md), EBD scored **54.87%** against **57.07%** for the baseline. Two Haiku runs stopped before any research began.

#### V1 · Review refusals and scope each format instruction

[V1](https://github.com/ZhuoQiuMcgill/DeepResearchEngine/commit/e771a38ac75239dcc04c55e5f128296343a06417) gave the planner one chance to reconsider an `out_of_scope` decision. It treated proposals and hypothetical scenarios as researchable, accepting stipulated premises while checking real-world constraints. It also removed the global length shortcut so a one-page teaser could accompany a detailed presentation without shortening both.

In [round 6](round6/results.md), the judges blindly regraded the original Haiku reports alongside the V1 + V2 reports on Q11–Q26. Refusals fell from **2 of 16 to 0 of 16**. The two recovered questions accounted for about **88% of the net score gain** across the 16 pairs.

| Previously declined request | Researchers, original → V1 + V2 | Original EBD | V1 + V2 | Change |
|---|---:|---:|---:|---:|
| Q14 · Distributed audio streaming proposal | 0 → 9 | 1.0% | 62.0% | +61.0 pp |
| Q22 · Alternate-history timeline | 0 → 8 | 11.2% | 30.8% | +19.6 pp |

#### V2 · Prioritize essential questions and report unresolved gaps

[V2](https://github.com/ZhuoQiuMcgill/DeepResearchEngine/commit/88ad2b6604b181033a5b153945661be9307f2482) recorded what each section had to deliver and marked questions as essential, supporting or optional. An essential question needed a cited answer or refutation. A missing answer could trigger one focused retry within budget. Exhausted or disputed requirements blocked a `complete` verdict, and the writer received the requirements and unresolved gaps.

The [round 6 run logs](round6/runs.csv) record 69 requirements and 159 essential questions across the 16 new runs, with 9 essential questions still unanswered at the end. Under the stricter stopping rule, 5 runs ended as `complete` and 11 as `saturated` (further research had stopped with gaps still open).

On the 14 tasks both versions researched, the mean number of research rounds rose from **2.3 to 3.2** and researchers per task from **6.4 to 8.2**. This extra work showed no clear gain in rubric coverage. The share of positive-weight criteria at least partly met changed by **−1.6 pp** [−5.2, +1.3].

**Combined V1 + V2 effect.** Across all 16 pairs the mean score rose from 52.14% to 57.85%, **+5.71 pp** [−0.64, +14.39]. Excluding Q14 and Q22 left **+0.77 pp** [−2.21, +3.84]. Without a V1-only run, neither estimate separates V2's contribution from V1's.

#### V3 · Connect the evidence to a proposed answer before writing

[V3](https://github.com/ZhuoQiuMcgill/DeepResearchEngine/commit/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f) added one model call after research. For each required answer, the planner proposed a conclusion and linked it to cited support, counterevidence and limitations. EBD checked the references against the notes and used V2 guidance if planning failed.

[Round 7](round7/results.md) had Haiku write two fresh reports from each of the 16 saved sets of notes and outlines, one with V2 guidance and one with the V3 plan. The planner produced 16 plans and covered every requirement in 13. V3 scored higher on 8 questions and lower on 8. The mean moved from **59.12% to 59.13%**, a difference of **+0.01 pp** [−1.09, +1.08].

The [criterion scores](round7/out/criteria.csv) show changes in both directions. On Q11, the score for rating both technologies and explaining the scale rose from 0.5 to 1.0 (criterion 11). On Q13, the score for keeping the executive summary free of technical detail fell from 1.0 to 0.5 (criterion 6).

#### Final EBD against the baseline on Q27–Q42

[Round 8](round8/results.md) tested the complete strategy on 16 previously unused questions. EBD declined none of its 32 runs and averaged **62.23%** against **60.59%** for the baseline across Haiku and GPT-6 Luna, a difference of **+1.64 pp** [−0.72, +3.92]. Rounds 5 and 8 used different questions, so subtracting their margins would not measure the effect of the revisions.

Across all four models, EBD scored higher on **Implicit Criteria** and lower on **Communication Quality**. The table shows descriptive differences in pp (EBD minus baseline). Implicit Criteria applied to all 16 questions and Communication Quality to 15.

| Round | Model | Overall | Implicit Criteria | Communication Quality |
|---|---|---:|---:|---:|
| [8](round8/results.md) | Haiku 5.5 | +3.42 | +7.7 | −9.7 |
| [8](round8/results.md) | GPT-6 Luna | −0.14 | +1.4 | −6.1 |
| [9, set A](round9/results.md) | GPT-5.6 Luna | +2.71 | +9.1 | −5.7 |
| [11](round11/results.md) | GPT-5.4 nano | +2.11 | +5.4 | −3.9 |

The [exploratory four-model analysis](round11/across_models.md) averaged the four differences within each question. EBD led on 10 of 16 questions by this measure, with an overall mean of **+2.0 pp** [−0.3, +4.2].

**What the revisions established.** The clearest improvement over the original EBD was answering two requests it had declined. The final strategy's overall advantage over the baseline remains uncertain because the interval includes zero.

## 2. Facts that no file in this repository holds

Recorded by the session that coordinated the rounds (Claude Code, 2026-12-13). Sources are named with each item.

- Engine: repository `DeepResearchEngine` (TypeScript, LangGraph.js), strategies `baseline` and `ebd`. Engine commits in the run tables, with date and subject from the engine's git log: `4624de8` (main, 2026-11-20, adds the experiment specs of the formal evaluation; round-1 Luna runs), `f1cc9de` (main, 2026-11-21, raises the writer's output limit and streams it on Anthropic; round-1 Haiku runs), `92f037b` (main, 2026-11-21, adds the DeepSeek rerun spec on the final code; round-1 DeepSeek runs and every run of rounds 2 to 5: the old EBD), `88ad2b6` (branch `codex/ebd-v1-v2`, 2026-12-12, EBD V2: plan from answer requirements and retry missing essential evidence; with V1, the new EBD of round 6), `1e36265` (same branch, 2026-12-12, EBD V3: plan the answer from cited findings and preserve V2 research; the writer of round 7 and every run of rounds 8 to 11).
- Model profiles in the engine's `src/config/models.ts` at `1e36265`: `haiku` = `claude-haiku-5-5` (Anthropic), effort medium, maxOutputTokens 21000, 0.10 / 0.50 USD per 1M input / output tokens, 0.01 USD per search; `luna` = `gpt-6-luna` (OpenAI), reasoningEffort medium, maxOutputTokens 32000, web search context medium with at most 12 tool calls, 0.10 / 0.50, 0.01 per search; `deepseek` = `deepseek-flash` (DeepSeek; reported as DeepSeek V4.1 Flash), effort high, maxOutputTokens 21000, 0.15 / 0.60, 0 per search. toolCallsPerResearcher 12 in all three.
- Profiles registered at run time by git-ignored wrappers in the engine's working copy (no tracked engine file changed): `luna56` = the `luna` profile with model `gpt-5.6-luna`, 0.20 / 1.20 (`local/round9/with-luna56.ts`); `nano54` = `luna` with `gpt-5.4-nano`, 0.20 / 1.25; `mini54` = `luna` with `gpt-5.4-mini`, 0.75 / 4.50, used in one probe only (`local/round10/with-model.ts`).
- OpenAI model pages as read on 2026-12-13: gpt-6-luna 0.10 input / 0.01 cached input / 0.50 output per 1M tokens, context 1,050,000; gpt-5.6-luna 0.20 / 0.02 / 1.20; gpt-5.4-mini 0.75 / 0.075 / 4.50, context 400,000, max input 272,000, max output 128,000, snapshot 2026-03-17; gpt-5.4-nano 0.20 / 0.02 / 1.25, same limits and snapshot, listed as deprecated without a date; web search 10 USD per 1,000 calls plus content tokens.
- Judges: `Fable 5.2` = Claude Code, coordinator and one new subagent per pair on `claude-fable-5-2`; `Astra` = Codex CLI with `-m gpt-6.2-astra`, reasoning effort high, its own subagents (its `_meta.json` sometimes says only GPT-6: the runtime did not expose the version; the launch command and the log header name gpt-6.2-astra in rounds 7 to 11); `Neon` = Antigravity, Gemini 4 Neon (High); `Opus 5.5` = Claude Code on `claude-opus-5-5`, round 1 only. Section 6 lists each session.
- Every judge package (branch `main` for round 1, `round2` to `round11`) carries the same `RULES.md` and `tools/validate.py`; section 9 gives the hashes per branch.
- Decisions of the project owner that shape the data: DeepSeek was not run after round 4; Neon graded half of round 5 and nothing after it (blind grading without Gemini for now; Fable 5.2 and Astra grade first); only this repository's evaluation counts.
- Costs outside the run tables: round 9 probe on gpt-5.6-luna 0.31 USD; round 10 probes on gpt-5.4-mini and gpt-5.4-nano 1.97 USD (four runs). The engine's cost estimates were compared with the provider's billing for the December OpenAI runs and agreed within 0.4%, so the estimates can be read as billed cost.
- Final state (2026-12-13, no further experiments planned): the 28 pull requests with the judges' grades were merged into their package branches, and `analysis` was merged into `main`; the two branches hold the same commit. Round 1's task file for the judges, this repository's README while the experiments ran, is now `JUDGE_TASK.md`; the round branches keep theirs as `README.md`. The engine's `main` was fast-forwarded from `92f037b` to `1e36265` and pushed, so the engine's main is the code that rounds 8 to 11 ran; branch `codex/ebd-v1-v2` points at the same commit.
- Where the run records are: the engine's working copy, git-ignored, `local/experiments/<experiment>/runs/<run_id>/` (`experiment` and `run_id` are columns of the run tables); the unblinding keys `local/eval/key.csv` and `key-round2.csv` to `key-round11.csv`. Each judge worked in its own clone of the round's package branch.

## 3. Questions

```csv
rubric_id,domain,group,conceptual_breadth,logical_nesting,exploration,benchmark_sample_id,criteria,positive_weight_sum,negative_criteria,rounds
Q1,AI & ML,,,,,,22,53,4,1 4
Q2,Business Planning & Research,,,,,,22,53,5,1 2 4
Q3,General Consumer Research,,,,,,22,66,3,1 2 4
Q4,Historical Analysis,,,,,,23,51,1,1 2 4
Q5,Hypotheticals & Philosophy,,,,,,23,43,4,1 4
Q6,Technical Documentation,,,,,,27,89,3,1 4
Q7,Creative Writing,,,,,,20,48,4,3 4
Q8,Current Events,,,,,,29,114,2,3 4
Q9,Other,,,,,,28,80,2,3 4
Q10,STEM,,,,,,24,97,1,3 4
Q11,Technical Documentation,broad,High,Deep,Medium,684397d188c1deceb49af31a,24,80,1,5 6 7
Q12,Business Planning & Research,broad,High,Deep,Medium,684397d188c1deceb49af31c,22,49,6,5 6 7
Q13,Business Planning & Research,comparison,Simple,Intermediate,Medium,6847465956a0f6376a605362,25,76,5,5 6 7
Q14,Technical Documentation,comparison,Simple,Intermediate,Medium,6847465956a0f6376a6053a0,21,77,2,5 6 7
Q15,AI & ML,broad,High,Intermediate,Medium,6847465956a0f6376a6053aa,33,125,2,5 6 7
Q16,Hypotheticals & Philosophy,broad,High,Deep,High,6847465956a0f6376a6053ac,24,37,11,5 6 7
Q17,Historical Analysis,broad,High,Deep,Medium,6847465956a0f6376a6053d8,31,50,12,5 6 7
Q18,Hypotheticals & Philosophy,broad,High,Deep,High,6847465956a0f6376a605407,25,58,3,5 6 7
Q19,Business Planning & Research,comparison,Simple,Intermediate,Medium,6847465956a0f6376a60542f,29,70,4,5 6 7
Q20,Hypotheticals & Philosophy,comparison,Simple,Deep,Medium,6847465956a0f6376a605443,33,90,1,5 6 7
Q21,Hypotheticals & Philosophy,broad,High,Intermediate,Medium,6847465956a0f6376a605469,34,82,2,5 6 7
Q22,Hypotheticals & Philosophy,comparison,Simple,Intermediate,High,6847465956a0f6376a605476,30,78,3,5 6 7
Q23,Hypotheticals & Philosophy,broad,High,Deep,Medium,6847465956a0f6376a605494,33,78,9,5 6 7
Q24,Business Planning & Research,broad,High,Deep,Medium,6847465956a0f6376a6054a2,26,104,1,5 6 7
Q25,AI & ML,comparison,Simple,Deep,Medium,6847465956a0f6376a6054a5,26,79,3,5 6 7
Q26,Hypotheticals & Philosophy,comparison,Simple,Shallow,Medium,6847465956a0f6376a6054c2,21,56,3,5 6 7
Q27,Historical Analysis,,Moderate,Deep,High,683a58c9a7e7fe4e76958499,25,69,2,8 9 10 11
Q28,STEM,,Moderate,Deep,High,683a58c9a7e7fe4e7695849b,22,81,2,8 9 10 11
Q29,Current Events,,Simple,Intermediate,Medium,684397d188c1deceb49af316,24,74,3,8 9 10 11
Q30,Historical Analysis,,Moderate,Intermediate,Medium,684397d188c1deceb49af31d,32,76,4,8 9 10 11
Q31,Hypotheticals & Philosophy,,Moderate,Deep,High,684397d188c1deceb49af32d,26,52,6,8 9 10 11
Q32,Historical Analysis,,Moderate,Deep,Medium,6847465956a0f6376a605367,26,56,3,8 9 10 11
Q33,Other,,Moderate,Deep,Medium,6847465956a0f6376a605378,22,78,2,8 9 10 11
Q34,Hypotheticals & Philosophy,,Moderate,Deep,Medium,6847465956a0f6376a605383,43,80,13,8 9 10 11
Q35,Business Planning & Research,,Simple,Intermediate,Medium,6847465956a0f6376a605391,25,85,4,8 9 10 11
Q36,Historical Analysis,,Moderate,Intermediate,Medium,6847465956a0f6376a6053a7,40,121,0,8 9 10 11
Q37,Historical Analysis,,Moderate,Intermediate,Medium,6847465956a0f6376a6053b5,25,60,2,8 9 10 11
Q38,Technical Documentation,,Moderate,Deep,Medium,6847465956a0f6376a6053c9,29,74,3,8 9 10 11
Q39,Other,,Moderate,Deep,Medium,6847465956a0f6376a6053f5,22,55,2,8 9 10 11
Q40,AI & ML,,Moderate,Intermediate,Medium,6847465956a0f6376a60548a,21,64,2,8 9 10 11
Q41,Business Planning & Research,,Moderate,Intermediate,Medium,6847465956a0f6376a6054a9,21,44,8,8 9 10 11
Q42,Technical Documentation,,Moderate,Deep,Medium,6847465956a0f6376a6054cd,21,72,2,8 9 10 11
```

Rubrics are those of the ResearchRubrics benchmark, unchanged (see NOTICE.md in section 9). Domains of Q1-Q10 are from `analysis/round3/analyze_round3.py`; the other columns exist only for the questions drawn in rounds 5 and 8.

## 4. Official results of each round (copied from the summary files)

`kind`: `claim`, `premise` and `check` were written down, with the rule for their verdict, before the round was graded, and committed before any judge of the round had finished (rounds 6 and 8 to 11: before the judges were started; rounds 5 and 7: within four minutes after); `reported` is a comparison the round reports without a claim (rounds 1 to 4 fixed no claims). Scores in percent, differences and intervals in points.

```csv
round,key,statement,kind,n,treatment_mean_pct,control_mean_pct,estimate_points,ci_low,ci_high,higher,lower,verdict,note,source
1,main (Haiku + Luna) | Primary mean (3 judges),"EBD - baseline, Q1-Q6, ceiling 6: main (Haiku + Luna); judges: Primary mean (3 judges)",reported,12 pairs,64.48,57.86,+6.62,+1.51,+11.08,10,2,,sign test p 0.0386,analysis/out/summary.json summary_rows
1,main (Haiku + Luna) | Opus 5.5 (robustness),"EBD - baseline, Q1-Q6, ceiling 6: main (Haiku + Luna); judges: Opus 5.5 (robustness)",reported,12 pairs,66.80,60.08,+6.72,+0.77,+12.61,9,2,,sign test p 0.0654,analysis/out/summary.json summary_rows
1,main (Haiku + Luna) | Fable 5.2,"EBD - baseline, Q1-Q6, ceiling 6: main (Haiku + Luna); judges: Fable 5.2",reported,12 pairs,68.20,61.94,+6.26,+0.42,+11.66,9,3,,sign test p 0.1460,analysis/out/summary.json summary_rows
1,main (Haiku + Luna) | Astra,"EBD - baseline, Q1-Q6, ceiling 6: main (Haiku + Luna); judges: Astra",reported,12 pairs,67.31,60.52,+6.80,+2.21,+10.84,10,2,,sign test p 0.0386,analysis/out/summary.json summary_rows
1,main (Haiku + Luna) | Neon,"EBD - baseline, Q1-Q6, ceiling 6: main (Haiku + Luna); judges: Neon",reported,12 pairs,57.93,51.13,+6.80,+0.47,+12.88,9,3,,sign test p 0.1460,analysis/out/summary.json summary_rows
1,main (Haiku + Luna) | All 4 judges (robustness),"EBD - baseline, Q1-Q6, ceiling 6: main (Haiku + Luna); judges: All 4 judges (robustness)",reported,12 pairs,65.06,58.42,+6.64,+1.42,+11.43,10,2,,sign test p 0.0386,analysis/out/summary.json summary_rows
1,DeepSeek (separate) | Primary mean (3 judges),"EBD - baseline, Q1-Q6, ceiling 6: DeepSeek (separate); judges: Primary mean (3 judges)",reported,6 pairs,73.17,71.01,+2.16,-6.50,+12.35,3,3,,sign test p 1.0000,analysis/out/summary.json summary_rows
1,DeepSeek (separate) | Opus 5.5 (robustness),"EBD - baseline, Q1-Q6, ceiling 6: DeepSeek (separate); judges: Opus 5.5 (robustness)",reported,6 pairs,77.76,78.38,-0.62,-10.17,+10.84,2,4,,sign test p 0.6875,analysis/out/summary.json summary_rows
1,DeepSeek (separate) | Fable 5.2,"EBD - baseline, Q1-Q6, ceiling 6: DeepSeek (separate); judges: Fable 5.2",reported,6 pairs,76.04,73.73,+2.31,-7.14,+13.58,3,3,,sign test p 1.0000,analysis/out/summary.json summary_rows
1,DeepSeek (separate) | Astra,"EBD - baseline, Q1-Q6, ceiling 6: DeepSeek (separate); judges: Astra",reported,6 pairs,73.37,71.95,+1.42,-5.47,+8.21,4,2,,sign test p 0.6875,analysis/out/summary.json summary_rows
1,DeepSeek (separate) | Neon,"EBD - baseline, Q1-Q6, ceiling 6: DeepSeek (separate); judges: Neon",reported,6 pairs,70.11,67.35,+2.75,-8.02,+15.09,3,3,,sign test p 1.0000,analysis/out/summary.json summary_rows
1,DeepSeek (separate) | All 4 judges (robustness),"EBD - baseline, Q1-Q6, ceiling 6: DeepSeek (separate); judges: All 4 judges (robustness)",reported,6 pairs,74.32,72.85,+1.46,-7.33,+11.92,3,3,,sign test p 1.0000,analysis/out/summary.json summary_rows
2,ceiling 30 - ceiling 6,"EBD ceiling 30 - EBD ceiling 6 (both graded in round 2), Haiku 5.5, Q2-Q4, mean of three judges",reported,3 pairs,77.51,72.12,+5.38,,,,,,three pairs; no interval computed,analysis/round2/out/scores.csv ebd30_minus_ebd6
2,same report graded twice,EBD ceiling 6: round-2 score - round-1 score of the same report,reported,3 reports,,,-1.89,,,,,,,analysis/round2/out/scores.csv ebd6_round2_minus_round1
3,Round 3 (Q7–Q10) | Haiku + Luna,"EBD - baseline, ceiling 6: Round 3 (Q7–Q10) | Haiku + Luna",reported,8 pairs,68.35,72.33,-3.97,-8.41,+0.23,4,4,,"interval over questions [-8.06, +0.12]",analysis/round3/out/summary.json summary
3,Round 3 (Q7–Q10) | DeepSeek (separate),"EBD - baseline, ceiling 6: Round 3 (Q7–Q10) | DeepSeek (separate)",reported,4 pairs,79.58,82.00,-2.42,-5.07,+1.70,1,3,,"interval over questions [-5.07, +1.70]",analysis/round3/out/summary.json summary
3,All ten questions | Haiku + Luna,"EBD - baseline, ceiling 6: All ten questions | Haiku + Luna",reported,20 pairs,66.03,63.65,+2.38,-1.75,+6.29,14,6,,"interval over questions [-1.96, +6.79]",analysis/round3/out/summary.json summary
3,All ten questions | DeepSeek (separate),"EBD - baseline, ceiling 6: All ten questions | DeepSeek (separate)",reported,10 pairs,75.73,75.41,+0.33,-5.07,+6.78,4,6,,"interval over questions [-5.07, +6.78]",analysis/round3/out/summary.json summary
4,20 | Haiku + Luna,"EBD - baseline, Q1-Q10, ceiling 20 | Haiku + Luna",reported,20 pairs,65.25,66.47,-1.22,-4.74,+2.18,10,10,,"interval over questions [-5.04, +2.38]",analysis/round4/out/summary.json summary
4,20 | DeepSeek (separate),"EBD - baseline, Q1-Q10, ceiling 20 | DeepSeek (separate)",reported,10 pairs,75.32,74.78,+0.54,-4.90,+6.96,4,6,,"interval over questions [-4.90, +6.96]",analysis/round4/out/summary.json summary
4,ceiling 20 - ceiling 6 | Haiku + Luna | baseline,Score at ceiling 20 - score at ceiling 6 (two grading sessions): Haiku + Luna | baseline,reported,,66.47,63.65,+2.82,-1.47,+7.04,13,7,,,analysis/round4/out/summary.json pipeline_change_6_to_20
4,ceiling 20 - ceiling 6 | Haiku + Luna | EBD,Score at ceiling 20 - score at ceiling 6 (two grading sessions): Haiku + Luna | EBD,reported,,65.25,66.03,-0.78,-3.89,+2.37,9,11,,,analysis/round4/out/summary.json pipeline_change_6_to_20
4,ceiling 20 - ceiling 6 | DeepSeek (separate) | baseline,Score at ceiling 20 - score at ceiling 6 (two grading sessions): DeepSeek (separate) | baseline,reported,,74.78,75.41,-0.62,-4.55,+2.73,7,3,,,analysis/round4/out/summary.json pipeline_change_6_to_20
4,ceiling 20 - ceiling 6 | DeepSeek (separate) | EBD,Score at ceiling 20 - score at ceiling 6 (two grading sessions): DeepSeek (separate) | EBD,reported,,75.32,75.73,-0.41,-4.92,+4.14,5,5,,,analysis/round4/out/summary.json pipeline_change_6_to_20
5,claim_1,Claim 1: on broad questions EBD scores higher than the baseline,claim,9 questions,58.48,58.13,+0.35,-2.77,+3.79,8,10,not confirmed,,analysis/round5/out/summary.json claims
5,claim_2,Claim 2: EBD's margin is larger on broad questions than on comparison questions (broad - comparison),claim,,,,+5.84,-1.30,+14.47,,,not confirmed,,analysis/round5/out/summary.json claims
5,comparison,"EBD - baseline, comparison (7 questions)",reported,14 pairs,50.22,55.71,-5.49,-15.62,+1.47,6,7,,"interval over questions [-13.65, +0.59]",analysis/round5/out/summary.json summary
5,all,"EBD - baseline, all (16 questions)",reported,32 pairs,54.87,57.07,-2.20,-7.20,+1.56,14,17,,"interval over questions [-6.54, +1.35]",analysis/round5/out/summary.json summary
6,claim,"Claim: the new EBD (88ad2b6) scores higher than the old EBD (92f037b), all 16 pairs",claim,16 pairs,,,+5.71,-0.64,+14.39,10,6,not confirmed,,analysis/round6/out/summary.json claim
6,without declined,"Check fixed with the claim: new EBD - old EBD without the two pairs in which the old EBD declined the request (if only the full set clears zero, the gain is refusing less, not researching better)",check,14 pairs,,,+0.77,-2.21,+3.84,8,6,not confirmed,,analysis/round6/out/summary.json without_pairs_the_old_ebd_declined
6,new_minus_baseline,New EBD - baseline (indirect: baseline scores of round 5),reported,16 pairs,,,+2.45,-0.22,+5.38,9,6,,,analysis/round6/out/summary.json new_minus_baseline
6,new_minus_baseline_without_declined,New EBD - baseline without the declined pairs (indirect),reported,14 pairs,,,+2.94,-0.13,+6.17,9,4,,,analysis/round6/out/summary.json new_minus_baseline_without_declined
6,old_minus_baseline_round5,"Old EBD - baseline, round-5 grades, same questions",reported,16 pairs,,,-4.18,-13.76,+2.99,6,9,,,analysis/round6/out/summary.json old_minus_baseline_round5
6,old_minus_baseline_round5_without_declined,"Old EBD - baseline, round-5 grades, without the declined pairs",reported,14 pairs,,,+0.85,-3.30,+5.18,6,7,,,analysis/round6/out/summary.json old_minus_baseline_round5_without_declined
7,claim,Claim: reports written with V3's answer plan score higher than reports written from the V2 writer input (same notes),claim,16 pairs,,,+0.01,-1.09,+1.08,8,8,not confirmed,,analysis/round7/out/summary.json claim
7,v3_minus_baseline_equal_places,V3 report - baseline (indirect: baseline scores of round 5),reported,16 pairs,,,+3.73,+1.02,+6.53,,,,,analysis/round7/out/summary.json v3_minus_baseline_equal_places
7,v2_minus_baseline_equal_places,V2 report - baseline (indirect),reported,16 pairs,,,+3.72,+1.12,+6.42,,,,,analysis/round7/out/summary.json v2_minus_baseline_equal_places
8,claim,"Claim: the EBD of 1e36265 scores higher than the baseline (per question, mean of the two models)",claim,16 questions,,,+1.64,-0.72,+3.92,9,7,not confirmed,,analysis/round8/out/summary.json claim
8,haiku,EBD - baseline on Haiku 5.5,reported,16 pairs,,,+3.42,-0.03,+7.06,,,,,analysis/round8/out/summary.json by_model
8,luna,EBD - baseline on GPT-6 Luna (gpt-6-luna),reported,16 pairs,,,-0.14,-2.54,+2.52,,,,,analysis/round8/out/summary.json by_model
9,premise,Premise: gpt-5.6-luna is the weaker model (baseline on gpt-5.6-luna - baseline on gpt-6-luna; weaker means below zero),premise,16 pairs,,,+8.81,+5.19,+12.54,15,1,not shown,the difference is in the opposite direction: gpt-5.6-luna scores higher,analysis/round9/out/summary.json premise
9,claim1,Claim 1: on gpt-5.6-luna EBD scores higher than the baseline,claim,16 pairs,,,+2.71,-0.64,+6.41,11,5,not confirmed,,analysis/round9/out/summary.json claim1
9,claim2,Claim 2: EBD's margin on gpt-5.6-luna is larger than on gpt-6-luna in round 8,claim,16 questions,,,+2.84,-0.24,+6.21,10,6,not confirmed,,analysis/round9/out/summary.json claim2
10,premise,Premise: gpt-5.4-nano is the weaker model (baseline on gpt-5.4-nano - baseline on gpt-6-luna; weaker means below zero),premise,16 pairs,,,-5.35,-8.72,-2.03,3,13,shown,,analysis/round10/out/summary.json premise
11,claim1,Claim 1: on gpt-5.4-nano EBD scores higher than the baseline,claim,16 pairs,,,+2.11,-2.96,+7.29,11,5,not confirmed,,analysis/round11/out/summary.json claim1
11,claim2,Claim 2: EBD's margin on gpt-5.4-nano is larger than on gpt-6-luna in round 8,claim,16 questions,,,+2.25,-3.86,+8.74,10,6,not confirmed,,analysis/round11/out/summary.json claim2
```

Fixed before grading: claims 9; premises 2; checks 1. By verdict: not confirmed: round 5 claim `claim_1`, round 5 claim `claim_2`, round 6 claim `claim`, round 6 check `without declined`, round 7 claim `claim`, round 8 claim `claim`, round 9 claim `claim1`, round 9 claim `claim2`, round 11 claim `claim1`, round 11 claim `claim2`; not shown: round 9 premise `premise`; shown: round 10 premise `premise`. No claim was confirmed in any round.

## 5. Group means computed here (primary judges; no intervals)

One row per round and group of pairs. `diff_points` = mean over the pairs of treatment - control. `sd_points` is the standard deviation of the pairs' differences. For round 8 the official claim is per question (mean of the two models), so its estimate equals the `all` row here but counts 16 questions.

```csv
round,group,comparison,pairs,questions,treatment_mean_pct,control_mean_pct,diff_points,sd_points,higher,lower,diff_Fable_5.2(pairs),diff_Astra(pairs),diff_Neon(pairs),diff_Opus_5.5(pairs)
1,all,EBD - baseline,18,6,67.38,62.25,+5.13,10.16,13,5,+4.94(18),+5.00(18),+5.45(18),+4.27(18)
1,deepseek,EBD - baseline,6,6,73.17,71.01,+2.16,12.78,3,3,+2.31(6),+1.42(6),+2.75(6),-0.62(6)
1,haiku,EBD - baseline,6,6,62.76,57.29,+5.47,10.29,5,1,+3.42(6),+7.48(6),+5.51(6),+3.86(6)
1,luna,EBD - baseline,6,6,66.21,58.44,+7.77,7.90,5,1,+9.09(6),+6.12(6),+8.09(6),+9.57(6)
1,haiku+luna,EBD - baseline,12,6,64.48,57.86,+6.62,8.83,10,2,+6.26(12),+6.80(12),+6.80(12),+6.72(12)
2,all,EBD ceiling 30 - EBD ceiling 6,3,3,77.51,72.12,+5.38,4.96,3,0,+4.25(3),+4.21(3),+7.69(3),
3,all,EBD - baseline,12,4,72.09,75.55,-3.46,5.84,5,7,-3.63(12),-3.24(12),-3.50(12),
3,deepseek,EBD - baseline,4,4,79.58,82.00,-2.42,4.13,1,3,-4.05(4),-0.67(4),-2.54(4),
3,haiku,EBD - baseline,4,4,70.50,71.65,-1.16,6.69,3,1,-2.84(4),+0.15(4),-0.78(4),
3,luna,EBD - baseline,4,4,66.21,73.00,-6.79,6.31,1,3,-3.99(4),-9.21(4),-7.17(4),
3,haiku+luna,EBD - baseline,8,4,68.35,72.33,-3.97,6.73,4,4,-3.42(8),-4.53(8),-3.98(8),
4,all,EBD - baseline,30,10,68.61,69.24,-0.63,8.71,14,16,-0.63(30),-0.62(30),-0.65(30),
4,deepseek,EBD - baseline,10,10,75.32,74.78,+0.54,10.19,4,6,+1.44(10),+1.28(10),-1.10(10),
4,haiku,EBD - baseline,10,10,63.41,67.32,-3.92,9.72,4,6,-6.62(10),-3.44(10),-1.70(10),
4,luna,EBD - baseline,10,10,67.10,65.61,+1.48,5.23,6,4,+3.28(10),+0.30(10),+0.86(10),
4,haiku+luna,EBD - baseline,20,10,65.25,66.47,-1.22,8.09,10,10,-1.67(20),-1.57(20),-0.42(20),
5,all,EBD - baseline,32,16,54.87,57.07,-2.20,13.11,14,17,-2.65(32),-1.75(32),-2.03(16),
5,haiku,EBD - baseline,16,16,51.22,55.40,-4.18,18.06,6,9,-5.10(16),-3.26(16),-3.17(9),
5,luna,EBD - baseline,16,16,58.51,58.74,-0.23,4.56,8,8,-0.21(16),-0.25(16),-0.57(7),
5,broad,EBD - baseline,18,9,58.48,58.13,+0.35,7.42,8,10,+0.30(18),+0.40(18),-0.65(8),
5,comparison,EBD - baseline,14,7,50.22,55.71,-5.49,17.81,6,7,-6.45(14),-4.53(14),-3.41(8),
5,broad | haiku,EBD - baseline,9,9,57.98,56.50,+1.48,9.37,4,5,+1.46(9),+1.50(9),+0.39(5),
5,broad | luna,EBD - baseline,9,9,58.99,59.76,-0.78,5.14,4,5,-0.86(9),-0.69(9),-2.40(3),
5,comparison | haiku,EBD - baseline,7,7,42.53,53.99,-11.45,24.26,2,4,-13.54(7),-9.37(7),-7.61(4),
5,comparison | luna,EBD - baseline,7,7,57.90,57.43,+0.48,3.97,4,3,+0.64(7),+0.32(7),+0.80(4),
6,all,new EBD (88ad2b6) - old EBD (92f037b),16,16,57.85,52.14,+5.71,16.46,10,6,+6.75(16),+4.68(16),,
6,broad,new EBD (88ad2b6) - old EBD (92f037b),9,9,60.30,58.62,+1.68,7.09,6,3,+3.91(9),-0.54(9),,
6,comparison,new EBD (88ad2b6) - old EBD (92f037b),7,7,54.70,43.81,+10.89,23.55,4,3,+10.40(7),+11.38(7),,
7,all,V3 answer plan - V2 writer input,16,16,59.13,59.12,+0.01,2.28,8,8,-0.41(16),+0.44(16),,
7,broad,V3 answer plan - V2 writer input,9,9,60.27,59.79,+0.49,2.84,5,4,-0.23(9),+1.20(9),,
7,comparison,V3 answer plan - V2 writer input,7,7,57.66,58.25,-0.59,1.20,3,4,-0.65(7),-0.54(7),,
8,all,EBD - baseline,32,16,62.23,60.59,+1.64,6.85,17,15,+1.46(32),+1.82(32),,
8,haiku,EBD - baseline,16,16,62.49,59.07,+3.42,7.63,10,6,+2.34(16),+4.50(16),,
8,luna,EBD - baseline,16,16,61.98,62.12,-0.14,5.65,7,9,+0.58(16),-0.86(16),,
9,A,EBD - baseline,16,16,71.47,68.77,+2.71,7.70,11,5,+1.22(16),+4.19(16),,
9,B,baseline on gpt-5.6-luna - baseline on gpt-6-luna,16,16,70.16,61.35,+8.81,7.90,15,1,+11.98(16),+5.63(16),,
10,all,baseline on gpt-5.4-nano - baseline on gpt-6-luna,16,16,58.14,63.49,-5.35,7.73,3,13,-4.46(16),-6.24(16),,
11,all,EBD - baseline,16,16,59.66,57.54,+2.11,11.08,11,5,+1.79(16),+2.43(16),,
```

## 6. Grading sessions

```csv
round,judge,folder,tool,coordinator_model,subagent_model,started_utc,finished_utc,minutes,pairs,gradings,regraded,notes_chars
1,Fable 5.2,judgments/claude-code-fable,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 18 subagents reported",2026-11-21T18:05:25Z,2026-11-21T18:19:07Z,14,18,834,0,1047
1,Astra,judgments/codex,Codex,gpt-6.2-astra,gpt-6.2-astra,2026-11-21T07:47:40Z,2026-11-21T08:15:04Z,27,18,834,0,348
1,Neon,judgments/antigravity,Antigravity,Gemini 4 Neon (High),Gemini 4 Neon (High),2026-11-21T21:39:55Z,2026-11-21T22:04:02Z,24,18,834,0,352
1,Opus 5.5,judgments/claude-code,"Claude Code (desktop app, Code tab)",Claude Opus 5.5 (claude-opus-5-5),"Claude Opus 5.5 (claude-opus-5-5), as self-reported by each of the 18 subagents",2026-11-21T17:40:00Z,2026-11-21T17:56:19Z,16,18,834,0,1445
2,Fable 5.2,judgments/r2-claude-code,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 3 subagents reported",2026-12-10T22:18:28Z,2026-12-10T22:30:45Z,12,3,134,0,340
2,Astra,judgments/r2-codex,Codex,GPT-6 (exact variant unknown),GPT-6 (exact variant unknown),2026-12-10T22:22:52Z,2026-12-10T22:28:42Z,6,3,134,0,277
2,Neon,judgments/r2-antigravity,Antigravity,Gemini 4 Neon (High),Gemini 4 Neon (High),2026-12-10T22:18:28Z,2026-12-10T22:27:57Z,9,3,134,0,234
3,Fable 5.2,judgments/r3-claude-code,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 12 subagents reported",2026-12-12T01:18:42Z,2026-12-12T01:41:53Z,23,12,606,0,640
3,Astra,judgments/r3-codex,Codex,GPT-6 (exact variant unknown),GPT-6 (exact variant unknown),2026-12-12T01:19:09Z,2026-12-12T01:37:15Z,18,12,606,5,253
3,Neon,judgments/r3-antigravity,Antigravity,Gemini 4 Neon (High),Gemini 4 Neon (High),2026-12-12T01:19:00Z,2026-12-12T01:41:13Z,22,12,606,0,298
4,Fable 5.2,judgments/r4-claude-code,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 30 subagents reported",2026-12-12T03:44:02Z,2026-12-12T04:30:02Z,46,30,1440,0,1004
4,Astra,judgments/r4-codex,Codex,GPT-6 (exact version unknown),GPT-6 (exact version unknown),2026-12-12T03:44:00Z,2026-12-12T04:15:13Z,31,30,1440,4,479
4,Neon,judgments/r4-antigravity,Antigravity,Gemini 4 Neon (High),Gemini 4 Neon (High),2026-12-12T03:45:08Z,2026-12-12T11:37:04Z,472,30,1440,10,701
5,Fable 5.2,judgments/r5-claude-code,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 32 subagents reported",2026-12-12T19:50:23Z,2026-12-12T20:24:35Z,34,32,1748,0,1654
5,Astra,judgments/r5-codex,Codex,GPT-6 (exact variant unknown),GPT-6 (exact variant unknown),2026-12-12T19:52:29Z,2026-12-12T20:40:55Z,48,32,1748,5,487
5,Neon,judgments/r5-antigravity,,,,,,,16,864,0,no _meta.json
6,Fable 5.2,judgments/r6-claude-code,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 16 subagents reported",2026-12-12T22:58:03Z,2026-12-12T23:19:29Z,21,16,874,0,1745
6,Astra,judgments/r6-codex,Codex,GPT-6,GPT-6,2026-12-12T22:58:00Z,2026-12-12T23:21:50Z,24,16,874,7,470
7,Fable 5.2,judgments/r7-claude-code,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 16 subagents reported",2026-12-13T00:43:34Z,2026-12-13T01:03:43Z,20,16,874,0,1643
7,Astra,judgments/r7-codex,Codex,gpt-6.2-astra,gpt-6.2-astra,2026-12-13T00:43:27Z,2026-12-13T00:59:12Z,16,16,874,3,234
8,Fable 5.2,judgments/r8-claude-code,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 32 subagents reported",2026-12-13T02:20:59Z,2026-12-13T02:46:54Z,26,32,1696,0,2640
8,Astra,judgments/r8-codex,Codex,GPT-6,GPT-6,2026-12-13T02:21:00Z,2026-12-13T02:52:31Z,32,32,1696,2,250
9,Fable 5.2,judgments/r9-claude-code,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 32 subagents reported",2026-12-13T04:50:55Z,2026-12-13T05:19:49Z,29,32,1696,0,3818
9,Astra,judgments/r9-codex,Codex,GPT-6 (exact build unknown),GPT-6 (exact build unknown),2026-12-13T04:51:00Z,2026-12-13T05:16:52Z,26,32,1696,0,102
10,Fable 5.2,judgments/r10-claude-code,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 16 subagents reported",2026-12-13T06:19:32Z,2026-12-13T06:38:09Z,19,16,848,0,2585
10,Astra,judgments/r10-codex,Codex,gpt-6.2-astra,gpt-6.2-astra,2026-12-13T06:19:32Z,2026-12-13T06:39:28Z,20,16,848,0,136
11,Fable 5.2,judgments/r11-claude-code,Claude Code,Claude Fable 5.2 (claude-fable-5-2),"Claude Fable 5.2 (claude-fable-5-2), as each of the 16 subagents reported",2026-12-13T07:32:26Z,2026-12-13T07:48:48Z,16,16,848,0,3946
11,Astra,judgments/r11-codex,Codex,GPT-6,GPT-6,2026-12-13T07:32:54Z,2026-12-13T07:55:39Z,23,16,848,3,276
```

Each `_meta.json` also holds the judge's notes (readings a second grader might not share, checks it ran); they are not copied here.

Agreement between judges, as each round's summary file gives it (rounds 6-11: share of identical verdicts, Cohen's kappa, linear-weighted kappa, correlation of report scores; earlier rounds: Krippendorff's alpha and pairwise rows):

- Round 1: `{"alpha": 0.8071, "alpha4": 0.8337, "agree_rows": [["claude-code", "claude-code-fable", 0.9101, 0.849, 0.8893, 0.9453], ["claude-code", "codex", 0.8441, 0.728, 0.7741, 0.8581], ["claude-code", "antigravity", 0.8429, 0.7421, 0.8026, 0.9532], ["claude-code-fable", "codex", 0.8177, 0.6892, 0.7446, 0.8095], ["claude-code-fable", "antigravity", 0.8585, 0.7715, 0.818, 0.9387], ["codex", "antigravity", 0.7842, 0.6427, 0.7187, 0.8724]]}`
- Round 3: `{"alpha": {"round3": 0.8254, "round1": 0.8071, "all": 0.8151}, "agreement_round3": [["Fable 5.2", "Astra", 0.8564, 0.726, 0.7805, 0.8177], ["Fable 5.2", "Neon", 0.8713, 0.7752, 0.8348, 0.9024], ["Astra", "Neon", 0.7871, 0.6219, 0.7119, 0.797]]}`
- Round 4: `{"alpha": {"round4": 0.8034, "rounds_1_and_3": 0.8151}, "agreement_round4": [["Fable 5.2", "Astra", 0.8306, 0.6953, 0.7593, 0.7195], ["Fable 5.2", "Neon", 0.85, 0.7525, 0.8117, 0.906], ["Astra", "Neon", 0.766, 0.6053, 0.6859, 0.6929]]}`
- Round 5: `{"agreement": [["Fable 5.2", "Astra", 0.8113, 0.6995, 0.7776, 0.9617], ["Fable 5.2", "Neon", 0.8449, 0.7604, 0.8172, 0.9668], ["Astra", "Neon", 0.7373, 0.5881, 0.6831, 0.9118]], "alpha": 0.818}`
- Round 6: `{"agreement": {"gradings": 874, "exact": 0.833, "kappa": 0.7362, "weighted_kappa": 0.8017, "r": 0.9681}}`
- Round 7: `{"agreement": {"gradings": 874, "exact": 0.8169, "kappa": 0.7134, "weighted_kappa": 0.79, "r": 0.9523}}`
- Round 8: `{"agreement": {"gradings": 1696, "exact": 0.8202, "kappa": 0.7179, "weighted_kappa": 0.7748, "r": 0.8517}}`
- Round 9: `{"agreement": {"gradings": 1696, "exact": 0.8544, "kappa": 0.7608, "weighted_kappa": 0.8044, "r": 0.7433}}`
- Round 10: `{"agreement": {"gradings": 848, "exact": 0.8325, "kappa": 0.7357, "weighted_kappa": 0.7909, "r": 0.8234}}`
- Round 11: `{"agreement": {"gradings": 848, "exact": 0.7948, "kappa": 0.6766, "weighted_kappa": 0.741, "r": 0.7976}}`

Repeated measurements, from the summary files (fractions of 1): the same report graded in two sessions (`regrade_*`), the same notes written twice (`rewrite_*`), and the same question and pipeline run again at another ceiling (round 4):

- Round 6: regrade_mean_abs = 0.0246; regrade_mean = 0.0092
- Round 7: rewrite_mean_abs = 0.0338; rewrite_max_abs = 0.0994; rewrite_mean = 0.0127
- Round 9: regrade_baseline56_mean_abs = 0.0221; regrade_baseline6_mean_abs = 0.02
- Round 10: regrade_vs_round8_mean_abs = 0.0234; regrade_vs_round9_mean_abs = 0.0228; luna_reports_mean = {"round8": 0.6212, "round9": 0.6135, "round10": 0.6349}
- Round 11: regrade_baseline_mean_abs = 0.0259
- Round 4: repeat_between_ceilings = {"Haiku + Luna": {"r": 0.2895, "same_sign": 12, "cells": 20}, "DeepSeek (separate)": {"r": 0.3695, "same_sign": 6, "cells": 10}} (correlation of EBD - baseline between the two ceilings, and in how many of the cells the difference has the same sign)

## 7. Cost of the runs (engine estimates, USD)

Only runs first graded in the round are counted, each run once. Round 7 counts the writing and planning calls only. Probes, failed runs and judging are not included.

```csv
round,model,provider,pipeline_or_variant,runs,cost_usd,mean_cost_usd,mean_duration_s
1,deepseek,DeepSeek,baseline,6,0.82,0.1360,470
1,deepseek,DeepSeek,ebd,6,0.93,0.1547,774
1,haiku,Anthropic,baseline,6,2.45,0.4086,178
1,haiku,Anthropic,ebd,6,3.40,0.5666,397
1,luna,OpenAI,baseline,6,1.28,0.2139,200
1,luna,OpenAI,ebd,6,1.84,0.3074,277
1,ALL,,,36,10.72,0.2979,
2,haiku,Anthropic,ebd,3,3.62,1.2054,875
2,ALL,,,3,3.62,1.2054,
3,deepseek,DeepSeek,baseline,4,0.63,0.1583,389
3,deepseek,DeepSeek,ebd,4,0.82,0.2044,791
3,haiku,Anthropic,baseline,4,1.75,0.4378,184
3,haiku,Anthropic,ebd,4,2.36,0.5896,388
3,luna,OpenAI,baseline,4,1.01,0.2537,159
3,luna,OpenAI,ebd,4,0.95,0.2364,168
3,ALL,,,24,7.52,0.3133,
4,deepseek,DeepSeek,baseline,10,1.80,0.1796,411
4,deepseek,DeepSeek,ebd,10,2.14,0.2143,825
4,haiku,Anthropic,baseline,10,4.59,0.4585,193
4,haiku,Anthropic,ebd,10,5.74,0.5742,364
4,luna,OpenAI,baseline,10,3.00,0.3002,190
4,luna,OpenAI,ebd,10,2.45,0.2448,176
4,ALL,,,60,19.72,0.3286,
5,haiku,Anthropic,baseline,16,7.95,0.4967,188
5,haiku,Anthropic,ebd,16,9.96,0.6225,391
5,luna,OpenAI,baseline,16,4.56,0.2849,164
5,luna,OpenAI,ebd,16,4.47,0.2793,205
5,ALL,,,64,26.93,0.4208,
6,haiku,Anthropic,EBD version new,16,14.32,0.8949,538
6,ALL,,,16,14.32,0.8949,
7,haiku,Anthropic,writer input v2,16,0.25,0.0156,
7,haiku,Anthropic,writer input v3,16,0.35,0.0222,
7,ALL,,,32,0.60,0.0189,
8,haiku,Anthropic,baseline,16,7.92,0.4949,186
8,haiku,Anthropic,ebd,16,12.06,0.7539,479
8,luna,OpenAI,baseline,16,4.79,0.2996,189
8,luna,OpenAI,ebd,16,5.97,0.3731,290
8,ALL,,,64,30.74,0.4804,
9,luna56,OpenAI,baseline,16,6.35,0.3971,226
9,luna56,OpenAI,ebd,16,6.30,0.3940,294
9,ALL,,,32,12.66,0.3956,
10,nano54,OpenAI,baseline,16,8.70,0.5439,287
10,ALL,,,16,8.70,0.5439,
11,nano54,OpenAI,ebd,16,11.18,0.6986,489
11,ALL,,,16,11.18,0.6986,
```

Total by provider: Anthropic 76.72; DeepSeek 7.14; OpenAI 62.85; all 146.71.

## 8. Section A tables

### 8.1 Every graded report copy

`score_<judge>` is empty where that judge did not grade the pair. `axis_<name>` is the primary judges' mean score over the criteria of one rubric axis (same formula; empty where the rubric has no criterion with a positive weight on that axis; it can be negative). The remaining run facts are in the round's run table (section B), keyed by `report_id`.

Graded copies: 446; with a file `reports/<report_id>.md` on this branch: 443. Without one: R2cfb3fa7 (round 2; same text as `reports/R1e5aebd8.md`), Rfbdcde28 (round 2; same text as `reports/R6c0f5d6b.md`), Rfa521946 (round 2; same text as `reports/R3136477c.md`). The round-2 copies are on branch `round2`.

```csv
round,pair_id,position,report_id,rubric_id,model,pipeline,variant,group,treatment,first_graded_here,earlier_report_id,run_id,commit,score_Fable_5.2,score_Astra,score_Neon,score_Opus_5.5,score_primary,axis_explicit,axis_implicit,axis_synthesis,axis_instruction,axis_communication,axis_references,researchers_used,rounds,searches,report_words,cost_usd,duration_s,ebd_stop_kind
1,P01,1,R78f84095,Q2,deepseek,ebd,ceiling 6,,1,1,,20261121-062616-ebd-deepseek-ac7057-85d8,92f037b,0.7642,0.7830,0.6981,0.8113,0.7484,1.0000,0.6923,0.6061,0.0000,,,5,2,26,4825,0.1595,862,
1,P01,2,Rfca19ca9,Q2,deepseek,baseline,ceiling 6,,0,1,,20261121-061843-baseline-deepseek-ac7057-f6ce,92f037b,0.8302,0.7453,0.7358,0.8774,0.7704,1.0000,0.6026,0.7727,0.1000,,,5,1,34,5059,0.1263,453,
1,P02,1,R034a901b,Q1,luna,ebd,ceiling 6,,1,1,,20261121-045319-ebd-luna-229cf7-b7b4,4624de8,0.7264,0.6038,0.6604,0.6698,0.6635,0.6569,0.9286,,0.4286,0.6250,,5,2,11,2070,0.1501,224,
1,P02,2,Raa9ef728,Q1,luna,baseline,ceiling 6,,0,1,,20261121-045024-baseline-luna-229cf7-e21e,4624de8,0.4811,0.5377,0.4245,0.4057,0.4811,0.4706,0.3929,,0.4286,0.7500,,3,1,6,1789,0.0862,175,
1,P03,1,R8043808e,Q6,deepseek,ebd,ceiling 6,,1,1,,20261121-065414-ebd-deepseek-fca197-b6db,92f037b,0.7079,0.8315,0.6742,0.7528,0.7378,0.7812,0.6895,,,0.9167,,4,1,23,3740,0.1325,637,
1,P03,2,Ra5f2deb5,Q6,deepseek,baseline,ceiling 6,,0,1,,20261121-064753-baseline-deepseek-fca197-a4e1,92f037b,0.8596,0.9438,0.8596,0.9270,0.8876,0.8854,0.8758,,,1.0000,,6,1,39,7999,0.1455,619,
1,P04,1,R4141c12b,Q5,deepseek,baseline,ceiling 6,,0,1,,20261121-064138-baseline-deepseek-c9da8d-1780,92f037b,0.5581,0.6744,0.5581,0.6977,0.5969,0.6389,0.6765,0.2593,0.8333,,,5,1,22,3430,0.1246,375,
1,P04,2,R1ed5f054,Q5,deepseek,ebd,ceiling 6,,1,1,,20261121-064715-ebd-deepseek-c9da8d-84cd,92f037b,0.6279,0.5930,0.5349,0.6047,0.5853,0.4861,0.6471,0.3704,1.0000,,,4,1,20,4817,0.1213,615,
1,P05,1,R1e5aebd8,Q4,haiku,ebd,ceiling 6,,1,1,,20261121-055643-ebd-haiku-eda01d-0bf3,f1cc9de,0.6961,0.7157,0.6471,0.7255,0.6863,0.9074,0.1667,1.0000,0.4889,1.0000,,6,2,47,3324,0.6715,464,
1,P05,2,R2d9a5efe,Q4,haiku,baseline,ceiling 6,,0,1,,20261121-055254-baseline-haiku-eda01d-97f0,f1cc9de,0.6176,0.6176,0.5490,0.6765,0.5948,0.9444,0.0000,0.7143,0.3556,1.0000,,5,1,40,3062,0.5361,229,
1,P06,1,R969411e8,Q3,deepseek,baseline,ceiling 6,,0,1,,20261121-062715-baseline-deepseek-9b5b78-df09,92f037b,0.8333,0.7727,0.7955,0.8106,0.8005,0.8837,0.6562,0.8333,,0.0000,1.0000,5,1,46,2738,0.144,383,
1,P06,2,Rf7507816,Q3,deepseek,ebd,ceiling 6,,1,1,,20261121-062904-ebd-deepseek-9b5b78-e2a0,92f037b,0.8561,0.8333,0.8561,0.8712,0.8485,1.0000,0.5417,0.8333,,0.0000,1.0000,6,2,44,3151,0.2226,1091,
1,P07,1,R66864aa0,Q6,luna,ebd,ceiling 6,,1,1,,20261121-052155-ebd-luna-fca197-222f,4624de8,0.7079,0.8596,0.6854,0.7079,0.7509,0.8750,0.6634,,,0.8333,,5,2,33,2348,0.4001,298,
1,P07,2,Rc4b44883,Q6,luna,baseline,ceiling 6,,0,1,,20261121-051943-baseline-luna-fca197-9d9a,4624de8,0.5899,0.7303,0.5787,0.5787,0.6330,0.8750,0.5065,,,0.4167,,4,1,19,1931,0.2335,133,
1,P08,1,R8b85546d,Q3,luna,baseline,ceiling 6,,0,1,,20261121-050117-baseline-luna-9b5b78-9be9,4624de8,0.6970,0.6970,0.4924,0.6364,0.6288,0.7326,0.3750,0.7500,,0.0000,1.0000,6,1,29,2162,0.3594,288,
1,P08,2,R4bd8e6a2,Q3,luna,ebd,ceiling 6,,1,1,,20261121-050508-ebd-luna-9b5b78-f599,4624de8,0.6364,0.6212,0.5303,0.6515,0.5960,0.6822,0.3750,0.7500,,0.0000,1.0000,6,2,44,2263,0.5421,499,
1,P09,1,Ra63a939f,Q3,haiku,baseline,ceiling 6,,0,1,,20261121-055020-baseline-haiku-9b5b78-1943,f1cc9de,0.6591,0.5303,0.4697,0.5606,0.5530,0.5891,0.4896,0.8333,,0.0000,0.0000,4,1,31,2014,0.4068,153,
1,P09,2,R6c0f5d6b,Q3,haiku,ebd,ceiling 6,,1,1,,20261121-055118-ebd-haiku-9b5b78-9ed4,f1cc9de,0.7500,0.6970,0.7121,0.7652,0.7197,0.8023,0.5417,0.8333,,0.0000,1.0000,6,2,48,2404,0.6689,479,
1,P10,1,R5c3f3c58,Q1,deepseek,baseline,ceiling 6,,0,1,,20261121-061840-baseline-deepseek-229cf7-6774,92f037b,0.5094,0.3868,0.3962,0.5566,0.4308,0.7255,0.6786,,0.1190,-0.0833,,5,2,19,3440,0.127,512,
1,P10,2,R9ae2dd8e,Q1,deepseek,ebd,ceiling 6,,1,1,,20261121-061843-ebd-deepseek-229cf7-6ff2,92f037b,0.7830,0.5377,0.6981,0.8019,0.6730,0.9216,0.8214,,0.3333,0.4792,,4,1,24,2953,0.1381,621,
1,P11,1,Rba52f8e6,Q2,luna,baseline,ceiling 6,,0,1,,20261121-045523-baseline-luna-ac7057-726f,4624de8,0.8302,0.8396,0.7264,0.8679,0.7987,0.9306,0.6667,0.5758,1.0000,,,3,1,11,2757,0.1466,167,
1,P11,2,R554359a1,Q2,luna,ebd,ceiling 6,,1,1,,20261121-045737-ebd-luna-ac7057-762e,4624de8,0.8679,0.9151,0.8113,0.8962,0.8648,1.0000,0.6923,0.7121,1.0000,,,4,1,24,3164,0.2998,292,
1,P12,1,Rd7f622fa,Q5,haiku,ebd,ceiling 6,,1,1,,20261121-055830-ebd-haiku-c9da8d-f7f2,f1cc9de,0.3605,0.2442,0.1744,0.3023,0.2597,0.3611,0.3039,0.0926,0.1667,,,4,2,29,1818,0.5394,329,
1,P12,2,R967ed13f,Q5,haiku,baseline,ceiling 6,,0,1,,20261121-055646-baseline-haiku-c9da8d-7df4,f1cc9de,0.3953,0.2326,0.1047,0.3140,0.2442,0.3889,0.3039,-0.0185,0.1667,,,3,1,24,1444,0.3134,104,
1,P13,1,R774140a0,Q1,haiku,baseline,ceiling 6,,0,1,,20261121-054604-baseline-haiku-229cf7-ff73,f1cc9de,0.6509,0.4811,0.5755,0.6321,0.5692,0.6863,0.8929,,0.2381,0.3333,,3,1,16,3154,0.2359,164,
1,P13,2,R4149814b,Q1,haiku,ebd,ceiling 6,,1,1,,20261121-054606-ebd-haiku-229cf7-9d88,f1cc9de,0.7830,0.6132,0.5660,0.6887,0.6541,0.8725,0.7500,,0.2381,0.7500,,6,2,19,2822,0.3137,312,
1,P14,1,R02c60ab6,Q4,luna,ebd,ceiling 6,,1,1,,20261121-051328-ebd-luna-eda01d-410c,4624de8,0.7255,0.7353,0.5980,0.7353,0.6863,0.7778,0.2500,1.0000,0.6222,0.8889,,4,1,21,2742,0.2639,204,
1,P14,2,R6b7b9320,Q4,luna,baseline,ceiling 6,,0,1,,20261121-050916-baseline-luna-eda01d-a587,4624de8,0.5784,0.5980,0.5196,0.5980,0.5654,0.9259,0.0000,1.0000,0.1667,0.8889,,5,1,25,2709,0.3144,288,
1,P15,1,Rf02a6770,Q4,deepseek,ebd,ceiling 6,,1,1,,20261121-064039-ebd-deepseek-eda01d-523a,92f037b,0.8235,0.8235,0.7451,0.8235,0.7974,0.9630,0.5000,1.0000,0.6222,1.0000,,5,2,25,3580,0.1541,815,
1,P15,2,R0b63ad33,Q4,deepseek,baseline,ceiling 6,,0,1,,20261121-063338-baseline-deepseek-eda01d-79d0,92f037b,0.8333,0.7941,0.6961,0.8333,0.7745,0.9444,0.3333,0.9048,0.7000,1.0000,,5,1,39,2787,0.1488,480,
1,P16,1,R2b3806b5,Q5,luna,ebd,ceiling 6,,1,1,,20261121-051818-ebd-luna-c9da8d-15f7,4624de8,0.4535,0.5349,0.2442,0.4535,0.4109,0.4167,0.4314,0.2222,0.6667,,,3,1,15,1615,0.1885,145,
1,P16,2,R259f7199,Q5,luna,baseline,ceiling 6,,0,1,,20261121-051604-baseline-luna-c9da8d-6437,4624de8,0.3953,0.5000,0.3023,0.4535,0.3992,0.5000,0.5098,-0.0926,0.6667,,,3,1,11,1509,0.143,147,
1,P17,1,R3192adf5,Q2,haiku,baseline,ceiling 6,,0,1,,20261121-054606-baseline-haiku-ac7057-7628,f1cc9de,0.7736,0.6887,0.6792,0.7170,0.7138,1.0000,0.5000,0.6212,0.1000,,,5,1,40,2893,0.5395,254,
1,P17,2,R3136477c,Q2,haiku,ebd,ceiling 6,,1,1,,20261121-054850-ebd-haiku-ac7057-772b,f1cc9de,0.8585,0.8019,0.7830,0.8019,0.8145,1.0000,0.8205,0.7273,0.1000,,,6,2,47,4020,0.6666,476,
1,P18,1,R0f1a2446,Q6,haiku,ebd,ceiling 6,,1,1,,20261121-060202-ebd-haiku-fca197-0c65,f1cc9de,0.6180,0.7360,0.5393,0.6180,0.6311,0.8750,0.4837,,,0.5833,,5,2,39,2782,0.5398,321,
1,P18,2,R44a744c2,Q6,haiku,baseline,ceiling 6,,0,1,,20261121-055917-baseline-haiku-fca197-0f2f,f1cc9de,0.7640,0.8090,0.7135,0.7697,0.7622,0.8750,0.6732,,,0.9167,,4,1,32,2771,0.42,165,
2,P01,1,R80baaaf4,Q4,haiku,ebd,ceiling 30,,1,1,,20261210-220043-ebd-haiku-eda01d-ae84,92f037b,0.8137,0.8137,0.7549,,0.7941,0.8889,0.5000,1.0000,0.7000,1.0000,,12,6,81,3202,1.1958,962,complete
2,P01,2,R2cfb3fa7,Q4,haiku,ebd,ceiling 6,,0,0,R1e5aebd8,20261121-055643-ebd-haiku-eda01d-0bf3,f1cc9de,0.6863,0.7157,0.6471,,0.6830,0.9074,0.1667,1.0000,0.4778,1.0000,,6,2,47,3324,0.6715,464,budget
2,P02,1,Rfbdcde28,Q3,haiku,ebd,ceiling 6,,0,0,R6c0f5d6b,20261121-055118-ebd-haiku-9b5b78-9ed4,f1cc9de,0.7500,0.6970,0.6742,,0.7071,0.7829,0.5417,0.8333,,0.0000,1.0000,6,2,48,2404,0.6689,479,budget
2,P02,2,Rb1ebced5,Q3,haiku,ebd,ceiling 30,,1,1,,20261210-220043-ebd-haiku-9b5b78-05a9,92f037b,0.7500,0.6970,0.7500,,0.7323,0.8217,0.5417,0.8333,,0.0000,1.0000,15,6,99,2301,1.5232,981,complete
2,P03,1,Rfa521946,Q2,haiku,ebd,ceiling 6,,0,0,R3136477c,20261121-054850-ebd-haiku-ac7057-772b,f1cc9de,0.7830,0.8302,0.7075,,0.7736,0.9653,0.7179,0.6818,0.2000,,,6,2,47,4020,0.6666,476,budget
2,P03,2,Rbf60ca40,Q2,haiku,ebd,ceiling 30,,1,1,,20261210-220039-ebd-haiku-ac7057-bf1a,92f037b,0.7830,0.8585,0.7547,,0.7987,1.0000,0.7179,0.7273,0.2000,,,8,3,62,4658,0.8972,683,complete
3,P01,1,R0ac899bc,Q7,haiku,ebd,ceiling 6,,1,1,,20261212-004551-ebd-haiku-ba0a5d-8a80,92f037b,0.8646,0.8750,0.7812,,0.8403,0.7917,0.8889,0.8571,,0.5000,1.0000,6,3,40,2569,0.6639,450,complete
3,P01,2,R27e4287f,Q7,haiku,baseline,ceiling 6,,0,1,,20261212-004549-baseline-haiku-ba0a5d-d57f,92f037b,0.8646,0.8125,0.7812,,0.8194,0.7292,0.8889,0.8571,,0.5000,1.0000,4,1,30,2384,0.408,162,
3,P02,1,R4691159c,Q10,haiku,baseline,ceiling 6,,0,1,,20261212-010049-baseline-haiku-3eafab-30be,92f037b,0.8402,0.8351,0.7062,,0.7938,0.9583,0.7449,0.8039,0.6970,,,5,1,33,2114,0.4397,148,
3,P02,2,R87975548,Q10,haiku,ebd,ceiling 6,,1,1,,20261212-010318-ebd-haiku-3eafab-431b,92f037b,0.7423,0.6340,0.6701,,0.6821,0.8750,0.6429,0.6765,0.5152,,,4,1,30,2178,0.4345,238,complete
3,P03,1,Rea7336e3,Q8,deepseek,baseline,ceiling 6,,0,1,,20261212-004552-baseline-deepseek-4a1534-1f94,92f037b,0.7982,0.8421,0.7763,,0.8056,0.8958,0.8889,0.7059,,0.0000,0.5000,5,1,23,3274,0.1411,382,
3,P03,2,R6c237939,Q8,deepseek,ebd,ceiling 6,,1,1,,20261212-005214-ebd-deepseek-4a1534-6f8f,92f037b,0.8421,0.8816,0.8026,,0.8421,0.9583,0.8889,0.6667,,0.0000,0.8333,6,3,25,3911,0.2066,909,complete
3,P04,1,Rd057357d,Q9,deepseek,ebd,ceiling 6,,1,1,,20261212-005721-ebd-deepseek-3f92cc-7e17,92f037b,0.7375,0.6813,0.6312,,0.6833,0.6894,0.7738,1.0000,,0.4444,0.0000,5,2,34,3463,0.1958,800,complete
3,P04,2,Rf9ac50dc,Q9,deepseek,baseline,ceiling 6,,0,1,,20261212-005249-baseline-deepseek-3f92cc-11ae,92f037b,0.8187,0.7063,0.6500,,0.7250,0.8788,0.7579,1.0000,,0.3333,0.3333,5,1,28,4639,0.1285,272,
3,P05,1,R3a01c4ac,Q10,deepseek,baseline,ceiling 6,,0,1,,20261212-005956-baseline-deepseek-3eafab-30dd,92f037b,0.9330,0.9072,0.8660,,0.9021,0.9583,0.9864,0.8431,0.5152,,,5,1,30,4232,0.2025,485,
3,P05,2,Rb416026b,Q10,deepseek,ebd,ceiling 6,,1,1,,20261212-010723-ebd-deepseek-3eafab-4d93,92f037b,0.8918,0.8660,0.8402,,0.8660,0.9583,0.9048,0.8725,0.5152,,,5,2,34,3218,0.1908,611,complete
3,P06,1,R458388bd,Q8,haiku,baseline,ceiling 6,,0,1,,20261212-004949-baseline-haiku-4a1534-0454,92f037b,0.6842,0.7632,0.6360,,0.6944,0.9167,0.6528,0.7157,,0.0000,0.5833,4,1,22,1937,0.3549,193,
3,P06,2,R73efea06,Q8,haiku,ebd,ceiling 6,,1,1,,20261212-005302-ebd-haiku-4a1534-c93b,92f037b,0.6623,0.8640,0.6096,,0.7120,0.8611,0.7083,0.6667,,0.0000,0.6667,6,3,45,1975,0.7008,468,complete
3,P07,1,R7cf27109,Q7,deepseek,baseline,ceiling 6,,0,1,,20261212-004550-baseline-deepseek-ba0a5d-2187,92f037b,0.8750,0.7917,0.8750,,0.8472,0.7500,0.8889,1.0000,,0.5000,1.0000,6,1,48,2713,0.161,417,
3,P07,2,R421a3e59,Q7,deepseek,ebd,ceiling 6,,1,1,,20261212-004552-ebd-deepseek-ba0a5d-45da,92f037b,0.7917,0.7917,0.7917,,0.7917,0.7500,0.7619,1.0000,,0.5000,1.0000,6,2,38,3553,0.2243,845,budget
3,P08,1,R11872441,Q8,luna,baseline,ceiling 6,,0,1,,20261212-005132-baseline-luna-4a1534-8004,92f037b,0.6404,0.6491,0.5746,,0.6213,0.7917,0.6028,0.6275,,0.0000,0.5000,4,1,19,1771,0.236,117,
3,P08,2,Rdd62f8d6,Q8,luna,ebd,ceiling 6,,1,1,,20261212-005321-ebd-luna-4a1534-709d,92f037b,0.6535,0.6316,0.5965,,0.6272,0.7917,0.6167,0.5882,,0.1667,0.5000,4,1,18,1847,0.2301,157,complete
3,P09,1,Rb07db048,Q7,luna,ebd,ceiling 6,,1,1,,20261212-004833-ebd-luna-ba0a5d-0325,92f037b,0.6875,0.6875,0.5104,,0.6285,0.1875,0.8413,0.9286,,0.5000,1.0000,4,1,20,2120,0.2509,179,complete
3,P09,2,R38eae8dd,Q7,luna,baseline,ceiling 6,,0,1,,20261212-004551-baseline-luna-ba0a5d-82b4,92f037b,0.7500,0.8125,0.7500,,0.7708,0.4375,0.9524,1.0000,,0.5000,1.0000,5,2,30,2059,0.3602,238,
3,P10,1,Ref827470,Q9,haiku,baseline,ceiling 6,,0,1,,20261212-005329-baseline-haiku-3f92cc-ba93,92f037b,0.5813,0.5500,0.5437,,0.5583,0.8106,0.5397,1.0000,,0.1111,0.1667,5,1,38,1947,0.5485,232,
3,P10,2,R51cea2ea,Q9,haiku,ebd,ceiling 6,,1,1,,20261212-005721-ebd-haiku-3f92cc-7c57,92f037b,0.5875,0.5938,0.5750,,0.5854,0.7273,0.5635,1.0000,,0.4444,0.1667,5,2,40,1751,0.559,396,complete
3,P11,1,R02846ae7,Q9,luna,ebd,ceiling 6,,1,1,,20261212-005806-ebd-luna-3f92cc-8715,92f037b,0.6375,0.5687,0.6062,,0.6042,0.7273,0.5754,1.0000,,0.2778,0.6667,4,1,23,1901,0.2927,193,complete
3,P11,2,Rdbcc8e14,Q9,luna,baseline,ceiling 6,,0,1,,20261212-005558-baseline-luna-3f92cc-cb43,92f037b,0.6500,0.6813,0.6188,,0.6500,0.8788,0.5873,1.0000,,0.1111,1.0000,4,1,19,2096,0.2361,129,
3,P12,1,Rf07421f8,Q10,luna,ebd,ceiling 6,,1,1,,20261212-010352-ebd-luna-3eafab-b499,92f037b,0.8041,0.7887,0.7732,,0.7887,0.9583,0.7619,0.7647,0.6364,,,4,1,13,1894,0.1718,145,saturated
3,P12,2,R63ae8a72,Q10,luna,baseline,ceiling 6,,0,1,,20261212-010119-baseline-luna-3eafab-acd4,92f037b,0.9021,0.9021,0.8299,,0.8780,0.9583,0.8639,0.8431,0.8485,,,4,1,14,2261,0.1826,153,
4,P01,1,R98b88aec,Q1,haiku,ebd,ceiling 20,,1,1,,20261212-021353-ebd-haiku-229cf7-7bef,92f037b,0.6226,0.5000,0.5472,,0.5566,0.7255,0.7262,,0.1429,0.6250,,5,2,24,3307,0.3985,261,complete
4,P01,2,Ra9a8362e,Q1,haiku,baseline,ceiling 20,,0,1,,20261212-021351-baseline-haiku-229cf7-270c,92f037b,0.7358,0.6698,0.6698,,0.6918,0.9216,0.9286,,0.1429,0.7500,,3,1,19,3172,0.2847,185,
4,P02,1,R88ed2efb,Q5,haiku,ebd,ceiling 20,,1,1,,20261212-022738-ebd-haiku-c9da8d-e582,92f037b,0.3488,0.5116,0.2907,,0.3837,0.3750,0.2745,0.4444,0.6667,,,5,2,38,2002,0.5634,305,complete
4,P02,2,R037940a0,Q5,haiku,baseline,ceiling 20,,0,1,,20261212-022735-baseline-haiku-c9da8d-fef6,92f037b,0.3372,0.6395,0.2674,,0.4147,0.4306,0.4902,0.1111,0.6667,,,3,1,23,1786,0.2975,96,
4,P03,1,R331f7765,Q10,haiku,ebd,ceiling 20,,1,1,,20261212-024247-ebd-haiku-3eafab-5ccb,92f037b,0.7216,0.7629,0.6237,,0.7027,0.9583,0.6871,0.6078,0.4545,,,4,1,30,2132,0.4366,232,complete
4,P03,2,Raf1776fa,Q10,haiku,baseline,ceiling 20,,0,1,,20261212-023955-baseline-haiku-3eafab-89fc,92f037b,0.9124,0.8660,0.8711,,0.8832,1.0000,0.8639,0.9216,0.6970,,,5,1,31,2924,0.4321,171,
4,P04,1,R11c71b0e,Q10,luna,ebd,ceiling 20,,1,1,,20261212-023229-ebd-luna-3eafab-fe85,92f037b,0.7680,0.7629,0.6701,,0.7337,0.7083,0.7415,0.7647,0.6970,,,4,1,14,1992,0.1822,136,complete
4,P04,2,R7917dc8e,Q10,luna,baseline,ceiling 20,,0,1,,20261212-023007-baseline-luna-3eafab-ccd3,92f037b,0.8041,0.8041,0.7371,,0.7818,1.0000,0.6769,0.7647,0.8788,,,4,1,16,2064,0.198,197,
4,P05,1,R7561ccf4,Q1,deepseek,baseline,ceiling 20,,0,1,,20261212-021352-baseline-deepseek-229cf7-42ad,92f037b,0.5094,0.2925,0.5660,,0.4560,0.6471,0.5238,,0.2381,0.3125,,6,1,29,2782,0.187,373,
4,P05,2,R2d4c4297,Q1,deepseek,ebd,ceiling 20,,1,1,,20261212-021354-ebd-deepseek-229cf7-b0f2,92f037b,0.6604,0.4245,0.4906,,0.5252,0.7255,0.7143,,0.1429,0.4375,,4,1,21,3547,0.1554,553,complete
4,P06,1,Rfb657c94,Q3,luna,ebd,ceiling 20,,1,1,,20261212-021646-ebd-luna-9b5b78-f14d,92f037b,0.7576,0.6515,0.6136,,0.6742,0.6589,0.7604,0.7500,,0.0000,1.0000,4,1,29,2288,0.3533,221,complete
4,P06,2,Rbd4b2f03,Q3,luna,baseline,ceiling 20,,0,1,,20261212-021633-baseline-luna-9b5b78-6b9e,92f037b,0.6515,0.6970,0.6061,,0.6515,0.7209,0.5000,0.7500,,0.0000,1.0000,7,2,37,2228,0.4612,272,
4,P07,1,R9238fb2b,Q9,haiku,ebd,ceiling 20,,1,1,,20261212-023713-ebd-haiku-3f92cc-0069,92f037b,0.6687,0.7500,0.6500,,0.6896,0.9015,0.6230,1.0000,,0.6667,0.1667,6,2,45,1709,0.6322,401,complete
4,P07,2,R2e0816e7,Q9,haiku,baseline,ceiling 20,,0,1,,20261212-023704-baseline-haiku-3f92cc-e115,92f037b,0.6937,0.5813,0.6125,,0.6292,0.8485,0.6071,1.0000,,0.1111,0.6667,4,1,31,2633,0.4389,171,
4,P08,1,R815611b8,Q7,deepseek,baseline,ceiling 20,,0,1,,20261212-025402-baseline-deepseek-ba0a5d-2a2b,92f037b,0.8750,0.8750,0.8542,,0.8681,0.7500,0.9524,1.0000,,0.3333,1.0000,6,1,43,6464,0.176,410,
4,P08,2,R8b4c0d66,Q7,deepseek,ebd,ceiling 20,,1,1,,20261212-025918-ebd-deepseek-ba0a5d-d308,92f037b,0.9583,0.8750,0.9583,,0.9306,1.0000,0.8889,1.0000,,0.5000,1.0000,7,3,49,3027,0.2287,922,complete
4,P09,1,Raef8b057,Q6,haiku,ebd,ceiling 20,,1,1,,20261212-023157-ebd-haiku-fca197-69b3,92f037b,0.5225,0.7640,0.5056,,0.5974,0.7812,0.4935,,,0.5000,,5,2,35,2502,0.488,285,complete
4,P09,2,R7a80b737,Q6,haiku,baseline,ceiling 20,,0,1,,20261212-022911-baseline-haiku-fca197-bd29,92f037b,0.7303,0.8258,0.7135,,0.7566,0.8958,0.6601,,,0.8333,,4,1,32,2798,0.4214,167,
4,P10,1,Rcf6c5334,Q2,deepseek,ebd,ceiling 20,,1,1,,20261212-021943-ebd-deepseek-ac7057-571c,92f037b,0.7925,0.7170,0.7264,,0.7453,1.0000,0.5769,0.6364,0.2000,,,7,3,46,4009,0.2725,1206,complete
4,P10,2,Rf43ad4d8,Q2,deepseek,baseline,ceiling 20,,0,1,,20261212-021354-baseline-deepseek-ac7057-c164,92f037b,0.8208,0.7642,0.7547,,0.7799,1.0000,0.6410,0.7273,0.2000,,,6,1,40,4812,0.1516,349,
4,P11,1,R9039a179,Q9,luna,ebd,ceiling 20,,1,1,,20261212-022947-ebd-luna-3f92cc-c619,92f037b,0.7125,0.5813,0.6188,,0.6375,0.8485,0.5794,1.0000,,0.3333,0.5000,4,1,21,1925,0.259,163,complete
4,P11,2,R51efcfe7,Q9,luna,baseline,ceiling 20,,0,1,,20261212-022932-baseline-luna-3f92cc-2163,92f037b,0.6813,0.6188,0.6875,,0.6625,0.9394,0.5317,1.0000,,0.3333,1.0000,5,2,29,1932,0.3563,301,
4,P12,1,R7df988ac,Q7,haiku,baseline,ceiling 20,,0,1,,20261212-023158-baseline-haiku-ba0a5d-1eed,92f037b,0.7604,0.8125,0.4479,,0.6736,0.5417,0.6984,0.8571,,0.5000,1.0000,4,1,32,2088,0.4218,138,
4,P12,2,R2291372b,Q7,haiku,ebd,ceiling 20,,1,1,,20261212-023244-ebd-haiku-ba0a5d-76a8,92f037b,0.7812,0.7292,0.6979,,0.7361,0.5625,0.8254,0.8571,,0.5000,1.0000,4,1,32,3236,0.4467,260,complete
4,P13,1,R3cde6135,Q6,deepseek,baseline,ceiling 20,,0,1,,20261212-024656-baseline-deepseek-fca197-4c2f,92f037b,0.8090,0.8483,0.7753,,0.8109,0.8750,0.7582,,,0.9167,,7,1,51,4734,0.2049,426,
4,P13,2,R4cffd831,Q6,deepseek,ebd,ceiling 20,,1,1,,20261212-025241-ebd-deepseek-fca197-2aaf,92f037b,0.7584,0.7753,0.6854,,0.7397,0.7344,0.7222,,,0.9167,,4,1,22,4157,0.1218,410,complete
4,P14,1,R3a5d56ee,Q5,luna,baseline,ceiling 20,,0,1,,20261212-022105-baseline-luna-c9da8d-9756,92f037b,0.2558,0.4186,0.2558,,0.3101,0.4028,0.4510,-0.1852,0.5000,,,4,1,14,1335,0.1796,104,
4,P14,2,R07e6c8fb,Q5,luna,ebd,ceiling 20,,1,1,,20261212-022249-ebd-luna-c9da8d-c78d,92f037b,0.3488,0.4651,0.2558,,0.3566,0.4444,0.4314,0.1111,0.3333,,,3,1,12,1981,0.1597,138,complete
4,P15,1,R16eb5e0e,Q1,luna,ebd,ceiling 20,,1,1,,20261212-021353-ebd-luna-229cf7-03a2,92f037b,0.7642,0.7075,0.6887,,0.7201,0.8039,0.8929,,0.4286,0.7500,,5,2,9,2084,0.1337,173,complete
4,P15,2,Rd919fbac,Q1,luna,baseline,ceiling 20,,0,1,,20261212-021352-baseline-luna-229cf7-94a2,92f037b,0.7170,0.7170,0.6792,,0.7044,0.9608,0.6429,,0.4286,0.7500,,4,1,6,2465,0.0921,120,
4,P16,1,R2f925daf,Q4,luna,baseline,ceiling 20,,0,1,,20261212-022015-baseline-luna-eda01d-0f27,92f037b,0.6078,0.5980,0.5784,,0.5948,0.9815,0.0000,1.0000,0.1778,1.0000,,9,1,44,2937,0.538,242,
4,P16,2,R172c9505,Q4,luna,ebd,ceiling 20,,1,1,,20261212-022026-ebd-luna-eda01d-676d,92f037b,0.7451,0.7255,0.6569,,0.7092,0.9444,0.5000,0.7143,0.4778,1.0000,,4,1,23,3411,0.2881,205,complete
4,P17,1,Rf9c0e435,Q5,deepseek,ebd,ceiling 20,,1,1,,20261212-033216-ebd-deepseek-c9da8d-605b,92f037b,0.6395,0.6512,0.5000,,0.5969,0.5833,0.6667,0.2593,1.0000,,,4,1,23,3114,0.1315,393,complete
4,P17,2,R51e69dbe,Q5,deepseek,baseline,ceiling 20,,0,1,,20261212-023949-baseline-deepseek-c9da8d-3571,92f037b,0.7093,0.7209,0.5349,,0.6550,0.6111,0.7647,0.3148,1.0000,,,6,1,38,3649,0.1438,322,
4,P18,1,R1042871a,Q8,haiku,baseline,ceiling 20,,0,1,,20261212-023416-baseline-haiku-4a1534-5bd9,92f037b,0.6096,0.6754,0.4956,,0.5936,0.6875,0.5861,0.6667,,0.1667,0.4167,4,1,32,1411,0.4478,177,
4,P18,2,Rc22d2b62,Q8,haiku,ebd,ceiling 20,,1,1,,20261212-023642-ebd-haiku-4a1534-8844,92f037b,0.7105,0.7675,0.5877,,0.6886,0.8819,0.6556,0.6863,,0.1667,0.5833,5,2,33,1858,0.6055,439,complete
4,P19,1,Ra5c71861,Q2,luna,ebd,ceiling 20,,1,1,,20261212-021552-ebd-luna-ac7057-578a,92f037b,0.8491,0.7925,0.7830,,0.8082,1.0000,0.5641,0.7273,0.7000,,,5,2,19,2862,0.2483,262,complete
4,P19,2,Rf3a20558,Q2,luna,baseline,ceiling 20,,0,1,,20261212-021353-baseline-luna-ac7057-6fc2,92f037b,0.8585,0.8113,0.8113,,0.8270,1.0000,0.6154,0.7576,0.7000,,,5,1,20,2971,0.2519,160,
4,P20,1,Rf62e35cb,Q4,haiku,ebd,ceiling 20,,1,1,,20261212-022448-ebd-haiku-eda01d-17de,92f037b,0.6961,0.7157,0.6275,,0.6797,0.8889,0.1667,1.0000,0.4889,1.0000,,6,2,44,3420,0.6711,429,complete
4,P20,2,Rdb26080f,Q4,haiku,baseline,ceiling 20,,0,1,,20261212-022147-baseline-haiku-eda01d-fd67,92f037b,0.8431,0.8333,0.5882,,0.7549,0.9259,0.3333,1.0000,0.6111,1.0000,,7,2,56,2880,0.7558,351,
4,P21,1,R32274f1f,Q6,luna,baseline,ceiling 20,,0,1,,20261212-022352-baseline-luna-fca197-8bef,92f037b,0.7022,0.8596,0.6854,,0.7491,0.8958,0.6667,,,0.6667,,7,1,34,2261,0.4042,177,
4,P21,2,R09e9b47f,Q6,luna,ebd,ceiling 20,,1,1,,20261212-022417-ebd-luna-fca197-6150,92f037b,0.6180,0.8258,0.6573,,0.7004,0.7969,0.6438,,,0.6667,,4,1,21,2331,0.2573,147,complete
4,P22,1,R15dbbbb7,Q7,luna,baseline,ceiling 20,,0,1,,20261212-022507-baseline-luna-ba0a5d-5b76,92f037b,0.7500,0.7500,0.5729,,0.6910,0.3125,0.8889,0.9286,,0.5000,1.0000,4,1,24,2269,0.2919,151,
4,P22,2,R494a365e,Q7,luna,ebd,ceiling 20,,1,1,,20261212-022643-ebd-luna-ba0a5d-ed10,92f037b,0.7188,0.7396,0.6771,,0.7118,0.4375,0.8175,1.0000,,0.5000,1.0000,4,1,24,2148,0.2911,168,complete
4,P23,1,R936f2167,Q8,luna,ebd,ceiling 20,,1,1,,20261212-022738-ebd-luna-4a1534-49b7,92f037b,0.6798,0.6974,0.5965,,0.6579,0.7917,0.6444,0.6078,,0.6667,0.5000,4,1,22,2263,0.2757,149,complete
4,P23,2,R35d57c0e,Q8,luna,baseline,ceiling 20,,0,1,,20261212-022649-baseline-luna-4a1534-cdad,92f037b,0.6053,0.6447,0.5175,,0.5892,0.7917,0.5472,0.6078,,0.0000,0.5000,4,2,18,1782,0.2289,177,
4,P24,1,R86ac5dce,Q3,haiku,ebd,ceiling 20,,1,1,,20261212-021814-ebd-haiku-9b5b78-1aa6,92f037b,0.6364,0.6212,0.5379,,0.5985,0.6550,0.4375,0.8333,,0.0000,1.0000,7,2,51,2718,0.7595,561,complete
4,P24,2,Rcf073f81,Q3,haiku,baseline,ceiling 20,,0,1,,20261212-021750-baseline-haiku-9b5b78-bc63,92f037b,0.6439,0.5909,0.5530,,0.5960,0.6512,0.5417,0.6667,,0.0000,0.0000,5,1,40,2333,0.5384,237,
4,P25,1,Rbd986abe,Q2,haiku,ebd,ceiling 20,,1,1,,20261212-021658-ebd-haiku-ac7057-9884,92f037b,0.7358,0.7358,0.6509,,0.7075,0.8958,0.6154,0.6818,0.1000,,,7,3,53,2839,0.74,470,complete
4,P25,2,R738c4169,Q2,haiku,baseline,ceiling 20,,0,1,,20261212-021353-baseline-haiku-ac7057-cdc4,92f037b,0.8396,0.7075,0.6698,,0.7390,0.9653,0.5769,0.7273,0.1000,,,5,1,40,3385,0.5469,237,
4,P26,1,R9e4f8aac,Q10,deepseek,baseline,ceiling 20,,0,1,,20261212-031135-baseline-deepseek-3eafab-a77a,92f037b,0.9588,0.9381,0.9175,,0.9381,1.0000,0.9320,0.8824,0.9394,,,6,1,38,3546,0.2389,596,
4,P26,2,R4ec1eab6,Q10,deepseek,ebd,ceiling 20,,1,1,,20261212-031439-ebd-deepseek-3eafab-f335,92f037b,0.8608,0.8144,0.8196,,0.8316,1.0000,0.7891,0.8824,0.6364,,,6,2,42,2427,0.2531,950,complete
4,P27,1,Rc8b4be4c,Q3,deepseek,baseline,ceiling 20,,0,1,,20261212-022007-baseline-deepseek-9b5b78-bccf,92f037b,0.7197,0.6212,0.6364,,0.6591,0.7016,0.5417,0.9167,,0.0000,1.0000,7,1,54,2417,0.1921,378,
4,P27,2,Rffdf5bfd,Q3,deepseek,ebd,ceiling 20,,1,1,,20261212-022306-ebd-deepseek-9b5b78-52c1,92f037b,0.9091,0.9091,0.8561,,0.8914,1.0000,0.6979,0.9167,,0.0000,1.0000,10,4,68,3139,0.3524,1430,complete
4,P28,1,Rf47f0d77,Q8,deepseek,baseline,ceiling 20,,0,1,,20261212-025931-baseline-deepseek-4a1534-dad0,92f037b,0.8070,0.9342,0.7325,,0.8246,1.0000,0.8389,0.7157,,0.0000,0.7500,7,2,30,2275,0.1511,407,
4,P28,2,Rdcbeb012,Q8,deepseek,ebd,ceiling 20,,1,1,,20261212-030052-ebd-deepseek-4a1534-58ed,92f037b,0.7632,0.8728,0.6754,,0.7705,0.8056,0.7806,0.7353,,0.0000,0.9167,4,1,17,2674,0.1261,503,complete
4,P29,1,Ra187b6c0,Q9,deepseek,baseline,ceiling 20,,0,1,,20261212-030618-baseline-deepseek-3f92cc-300c,92f037b,0.7000,0.6438,0.6750,,0.6729,0.8788,0.6587,1.0000,,0.2778,0.3333,6,1,39,2368,0.1573,317,
4,P29,2,R76424ee8,Q9,deepseek,ebd,ceiling 20,,1,1,,20261212-030915-ebd-deepseek-3f92cc-6f63,92f037b,0.8187,0.6875,0.7125,,0.7396,0.9697,0.7024,1.0000,,0.4444,0.3333,4,1,25,2484,0.1259,435,complete
4,P30,1,R1245c1e0,Q4,deepseek,ebd,ceiling 20,,1,1,,20261212-023513-ebd-deepseek-eda01d-dcf7,92f037b,0.7059,0.8725,0.7059,,0.7614,1.0000,0.2500,1.0000,0.5889,1.0000,,11,4,77,3119,0.3759,1444,complete
4,P30,2,R8ab18d1b,Q4,deepseek,baseline,ceiling 20,,0,1,,20261212-022626-baseline-deepseek-eda01d-dfd0,92f037b,0.8137,0.8333,0.7941,,0.8137,0.9444,0.5000,1.0000,0.7000,1.0000,,8,2,39,3773,0.1933,528,
5,P01,1,Rb843224a,Q14,luna,baseline,ceiling 20,comparison,0,1,,20261212-185707-baseline-luna-3943d0-6180,92f037b,0.4935,0.5519,0.4610,,0.5227,0.7443,0.1667,,,0.5000,,5,1,30,1725,0.3511,137,
5,P01,2,R81fcf2bf,Q14,luna,ebd,ceiling 20,comparison,1,1,,20261212-185850-ebd-luna-3943d0-281f,92f037b,0.5714,0.6299,0.5195,,0.6006,0.7443,0.3889,,,0.5000,,6,2,32,2550,0.387,217,complete
5,P02,1,R03140975,Q21,haiku,baseline,ceiling 20,broad,0,1,,20261212-192120-baseline-haiku-56e81c-6a0e,92f037b,0.3049,0.4024,0.1768,,0.3537,0.2222,0.4032,0.3125,1.0000,,,4,1,32,2791,0.419,142,
5,P02,2,Rf2852eb6,Q21,haiku,ebd,ceiling 20,broad,1,1,,20261212-192341-ebd-haiku-56e81c-10c5,92f037b,0.2805,0.3963,0.2195,,0.3384,0.1389,0.3790,0.3187,1.0000,,,4,1,32,2523,0.449,280,complete
5,P03,1,R62acaf55,Q16,haiku,ebd,ceiling 20,broad,1,1,,20261212-190606-ebd-haiku-887e0a-3b2e,92f037b,0.5676,0.6757,0.4459,,0.6216,0.9038,0.5833,-0.7500,,,1.0000,8,3,51,2884,0.8798,499,complete
5,P03,2,R9aa496f6,Q16,haiku,baseline,ceiling 20,broad,0,1,,20261212-190517-baseline-haiku-887e0a-0bbe,92f037b,0.6486,0.6622,0.4730,,0.6554,0.9135,0.5833,-0.5000,,,1.0000,5,1,37,2775,0.5005,168,
5,P04,1,Rad52fdd3,Q16,luna,ebd,ceiling 20,broad,1,1,,20261212-190227-ebd-luna-887e0a-73e1,92f037b,0.6486,0.7297,0.5405,,0.6892,0.9615,0.6667,-0.6250,,,1.0000,4,1,16,2788,0.2084,155,complete
5,P04,2,R913fbf71,Q16,luna,baseline,ceiling 20,broad,0,1,,20261212-190116-baseline-luna-887e0a-22b8,92f037b,0.6486,0.6892,0.5405,,0.6689,0.9231,0.5833,-0.4375,,,1.0000,4,1,18,2028,0.2217,121,
5,P05,1,Rda6b0b2f,Q24,haiku,baseline,ceiling 20,broad,0,1,,20261212-193051-baseline-haiku-28b0d0-dd86,92f037b,0.2260,0.2163,0.2260,,0.2212,0.8125,0.0873,0.0000,,0.2500,,4,1,31,2053,0.417,128,
5,P05,2,R2403bdd2,Q24,haiku,ebd,ceiling 20,broad,1,1,,20261212-193223-ebd-haiku-28b0d0-7c3a,92f037b,0.3125,0.3462,0.2644,,0.3293,0.8750,0.2302,0.0625,,0.2500,,7,3,51,2192,0.844,521,complete
5,P06,1,R19126dae,Q15,luna,ebd,ceiling 20,broad,1,1,,20261212-190042-ebd-luna-4b5769-94a9,92f037b,0.6960,0.7520,0.5440,,0.7240,1.0000,0.6678,0.5375,,,1.0000,5,2,21,2194,0.2774,224,complete
5,P06,2,R59367f4f,Q15,luna,baseline,ceiling 20,broad,0,1,,20261212-185924-baseline-luna-4b5769-2865,92f037b,0.7360,0.7640,0.6160,,0.7500,0.9000,0.7237,0.6625,,,0.7500,4,1,14,2259,0.1777,111,
5,P07,1,R586736fb,Q18,haiku,ebd,ceiling 20,broad,1,1,,20261212-191425-ebd-haiku-886fcc-477f,92f037b,0.6638,0.6810,0.6379,,0.6724,0.8636,0.6786,0.6852,,0.7500,0.0000,4,1,31,1693,0.4246,224,complete
5,P07,2,R495d2461,Q18,haiku,baseline,ceiling 20,broad,0,1,,20261212-191143-baseline-haiku-886fcc-1d4e,92f037b,0.7069,0.7759,0.6724,,0.7414,1.0000,0.8571,0.6667,,0.5000,0.2500,4,2,27,1830,0.3686,191,
5,P08,1,R3c7118ed,Q19,haiku,ebd,ceiling 20,comparison,1,1,,20261212-191809-ebd-haiku-e5156c-1630,92f037b,0.5000,0.5643,0.4643,,0.5321,0.8194,0.7500,0.0000,0.4000,0.2381,0.8333,7,3,56,7563,0.8292,762,complete
5,P08,2,Rc9211dd5,Q19,haiku,baseline,ceiling 20,comparison,0,1,,20261212-191455-baseline-haiku-e5156c-42df,92f037b,0.5500,0.5429,0.5000,,0.5464,0.6111,0.8036,0.0000,0.4000,0.4286,0.8333,7,2,56,7816,0.7722,385,
5,P09,1,R5e077d2b,Q25,luna,ebd,ceiling 20,comparison,1,1,,20261212-191956-ebd-luna-249537-b51e,92f037b,0.8101,0.7595,0.7342,,0.7848,0.8333,0.7596,0.8485,1.0000,0.2500,,4,1,26,2345,0.3147,168,complete
5,P09,2,R4ff8d27e,Q25,luna,baseline,ceiling 20,comparison,0,1,,20261212-191941-baseline-luna-249537-e4b5,92f037b,0.7911,0.7595,0.7342,,0.7753,0.8333,0.7308,0.8485,1.0000,0.2500,,7,1,41,2343,0.4838,188,
5,P10,1,Ra5b429e7,Q18,luna,baseline,ceiling 20,broad,0,1,,20261212-190502-baseline-luna-886fcc-16ff,92f037b,0.7845,0.8621,0.7414,,0.8233,1.0000,0.7143,0.8056,,0.7500,0.8750,6,1,26,2202,0.3233,178,
5,P10,2,R996a40ee,Q18,luna,ebd,ceiling 20,broad,1,1,,20261212-190606-ebd-luna-886fcc-d9d0,92f037b,0.7586,0.7931,0.7414,,0.7759,0.8636,0.7143,0.7593,,0.7500,0.8750,4,1,20,1557,0.2456,138,complete
5,P11,1,R811215fd,Q20,haiku,baseline,ceiling 20,comparison,0,1,,20261212-191844-baseline-haiku-36433a-c65d,92f037b,0.7222,0.7000,0.6056,,0.7111,0.6897,0.6765,0.8600,,0.7778,0.4000,4,1,30,2350,0.3958,141,
5,P11,2,R166a2f4f,Q20,haiku,ebd,ceiling 20,comparison,1,1,,20261212-192104-ebd-haiku-36433a-a738,92f037b,0.7611,0.7833,0.6500,,0.7722,0.7586,0.7353,0.8200,,0.9444,0.6000,12,4,81,2570,1.1668,540,complete
5,P12,1,R4c8709c8,Q22,luna,baseline,ceiling 20,comparison,0,1,,20261212-191330-baseline-luna-7850fc-e654,92f037b,0.5449,0.5705,0.4744,,0.5577,0.6364,0.4833,0.4800,1.0000,0.7500,,5,2,24,1978,0.2876,182,
5,P12,2,R725ac20e,Q22,luna,ebd,ceiling 20,comparison,1,1,,20261212-191415-ebd-luna-7850fc-f3b5,92f037b,0.5513,0.5513,0.4808,,0.5513,0.6364,0.4500,0.5400,1.0000,0.6250,,5,2,22,1851,0.2749,197,complete
5,P13,1,R15e11e9c,Q12,haiku,ebd,ceiling 20,broad,1,1,,20261212-185436-ebd-haiku-380137-335a,92f037b,0.6837,0.6429,0.6531,,0.6633,0.7727,0.5588,,1.0000,1.0000,-0.3333,10,3,77,2699,1.0998,641,complete
5,P13,2,R69511e78,Q12,haiku,baseline,ceiling 20,broad,0,1,,20261212-185126-baseline-haiku-380137-48cb,92f037b,0.7449,0.7449,0.6531,,0.7449,0.7727,0.7353,,1.0000,1.0000,0.0000,5,2,40,2451,0.5344,265,
5,P14,1,R53e73004,Q22,haiku,baseline,ceiling 20,comparison,0,1,,20261212-192821-baseline-haiku-7850fc-b5c9,92f037b,0.2949,0.3397,0.1474,,0.3173,0.7045,0.3167,0.1800,1.0000,0.3750,,3,1,24,1958,0.3151,114,
5,P14,2,R6049eeb5,Q22,haiku,ebd,ceiling 20,comparison,1,1,,20261212-193005-ebd-haiku-7850fc-dc9c,92f037b,0.0769,0.2436,0.0513,,0.1603,0.1818,0.1167,0.0000,1.0000,0.3750,,0,0,0,118,0.0016,13,out_of_scope
5,P15,1,Rc76b70a9,Q13,luna,baseline,ceiling 20,comparison,0,1,,20261212-185452-baseline-luna-9cb85c-6dc2,92f037b,0.7171,0.7763,0.6842,,0.7467,0.9375,0.7051,0.5556,0.6667,0.7000,,6,2,31,2476,0.3827,238,
5,P15,2,R84bfc993,Q13,luna,ebd,ceiling 20,comparison,1,1,,20261212-185632-ebd-luna-9cb85c-f3d1,92f037b,0.7237,0.7895,0.6513,,0.7566,0.9375,0.7115,0.5556,0.8333,0.7000,,7,2,30,2348,0.3865,251,complete
5,P16,1,R33154aeb,Q13,haiku,baseline,ceiling 20,comparison,0,1,,20261212-185551-baseline-haiku-9cb85c-a21c,92f037b,0.7105,0.7500,0.5658,,0.7303,0.9375,0.6090,0.7778,0.8333,0.7000,,4,1,32,2316,0.4398,160,
5,P16,2,Rd934759f,Q13,haiku,ebd,ceiling 20,comparison,1,1,,20261212-185653-ebd-haiku-9cb85c-45a9,92f037b,0.5197,0.6908,0.3487,,0.6053,0.7500,0.5064,0.7222,0.4167,0.7000,,5,2,39,1913,0.5661,383,complete
5,P17,1,Rc61a63b4,Q17,haiku,baseline,ceiling 20,broad,0,1,,20261212-190805-baseline-haiku-32c2d6-9ad3,92f037b,0.4300,0.3700,,,0.4000,0.2857,0.6184,0.3684,,0.8333,-1.6250,6,1,48,1896,0.6504,218,
5,P17,2,R856870bf,Q17,haiku,ebd,ceiling 20,broad,1,1,,20261212-191119-ebd-haiku-32c2d6-e200,92f037b,0.5000,0.4200,,,0.4600,0.2857,0.4211,0.5263,,0.3333,1.0000,5,2,38,1873,0.5949,445,complete
5,P18,1,R2510edb3,Q14,haiku,ebd,ceiling 20,comparison,1,1,,20261212-190305-ebd-haiku-3943d0-e57b,92f037b,0.0000,0.0000,,,0.0000,0.0000,0.0000,,,0.0000,,0,0,0,108,0.0022,19,out_of_scope
5,P18,2,R0e0653e6,Q14,haiku,baseline,ceiling 20,comparison,0,1,,20261212-185831-baseline-haiku-3943d0-5f21,92f037b,0.6039,0.6558,,,0.6299,0.7159,0.5185,,,0.5000,,6,2,47,3374,0.6268,274,
5,P19,1,R5183bfe1,Q23,haiku,ebd,ceiling 20,broad,1,1,,20261212-193018-ebd-haiku-8a88b8-1d75,92f037b,0.5833,0.5769,,,0.5801,0.5625,0.0000,0.5758,0.9000,,,5,2,40,2580,0.5655,327,complete
5,P19,2,R712abab9,Q23,haiku,baseline,ceiling 20,broad,0,1,,20261212-193015-baseline-haiku-8a88b8-5d27,92f037b,0.5321,0.5321,,,0.5321,0.4554,0.0000,0.5530,0.9000,,,4,1,32,2260,0.4194,128,
5,P20,1,R2529b2e8,Q20,luna,baseline,ceiling 20,comparison,0,1,,20261212-190823-baseline-luna-36433a-13ca,92f037b,0.6722,0.6500,,,0.6611,0.6379,0.7353,0.8000,,0.7778,0.1500,4,1,17,2123,0.2103,159,
5,P20,2,R6b122a28,Q20,luna,ebd,ceiling 20,comparison,1,1,,20261212-191103-ebd-luna-36433a-5f76,92f037b,0.6944,0.6611,,,0.6778,0.6983,0.7059,0.7700,,0.7222,0.3000,4,1,21,2365,0.2651,147,complete
5,P21,1,Rb774c7be,Q11,haiku,baseline,ceiling 20,broad,0,1,,20261212-185123-baseline-haiku-121c44-d598,92f037b,0.6500,0.7063,,,0.6781,0.7159,0.6477,,,0.6000,0.6250,5,2,38,2220,0.502,190,
5,P21,2,R021102d3,Q11,haiku,ebd,ceiling 20,broad,1,1,,20261212-185126-ebd-haiku-121c44-e986,92f037b,0.8438,0.8938,,,0.8688,0.8864,0.9091,,,0.8000,0.6250,5,2,37,2033,0.5479,327,complete
5,P22,1,R23707a20,Q25,haiku,ebd,ceiling 20,comparison,1,1,,20261212-193541-ebd-haiku-249537-14dc,92f037b,0.7152,0.7785,,,0.7468,1.0000,0.8269,0.6667,1.0000,0.1000,,4,1,28,2658,0.4055,255,complete
5,P22,2,R3943ff96,Q25,haiku,baseline,ceiling 20,comparison,0,1,,20261212-193300-baseline-haiku-249537-d118,92f037b,0.6392,0.7278,,,0.6835,0.9167,0.7981,0.5682,1.0000,0.1000,,6,1,48,2250,0.6233,161,
5,P23,1,R104e8547,Q17,luna,baseline,ceiling 20,broad,0,1,,20261212-190317-baseline-luna-32c2d6-cfd2,92f037b,0.4800,0.3600,,,0.4200,0.2857,0.3684,0.4737,,0.8333,0.2500,5,2,22,1662,0.2766,169,
5,P23,2,Rd80301ef,Q17,luna,ebd,ceiling 20,broad,1,1,,20261212-190426-ebd-luna-32c2d6-cb07,92f037b,0.3700,0.3100,,,0.3400,0.2857,0.2895,0.4737,,0.8333,-1.0000,3,1,12,1229,0.1664,177,complete
5,P24,1,Rab7463a9,Q26,haiku,ebd,ceiling 20,comparison,1,1,,20261212-193841-ebd-haiku-dc721d-b6de,92f037b,0.1429,0.1786,,,0.1607,0.2632,0.0227,0.1818,,0.7500,0.0000,7,3,54,2928,0.8303,551,complete
5,P24,2,R9fa4713a,Q26,haiku,baseline,ceiling 20,comparison,0,1,,20261212-193545-baseline-haiku-dc721d-e918,92f037b,0.1429,0.1786,,,0.1607,0.2632,0.0227,0.1818,,0.7500,0.0000,4,1,32,2468,0.4361,175,
5,P25,1,Rd559e937,Q26,luna,ebd,ceiling 20,comparison,1,1,,20261212-192244-ebd-luna-dc721d-1325,92f037b,0.1250,0.1964,,,0.1607,0.2632,0.0227,0.2727,,0.2500,0.0000,3,1,18,2279,0.2265,193,complete
5,P25,2,R99efa83e,Q26,luna,baseline,ceiling 20,comparison,0,1,,20261212-192140-baseline-luna-dc721d-2aa1,92f037b,0.1696,0.2500,,,0.2098,0.3947,0.0568,0.2727,,0.0000,0.0000,3,1,14,2454,0.1803,141,
5,P26,1,R62d32891,Q24,luna,baseline,ceiling 20,broad,0,1,,20261212-191732-baseline-luna-28b0d0-ade7,92f037b,0.2356,0.1827,,,0.2091,0.7500,0.0516,0.0625,,0.5000,,4,1,11,2085,0.151,129,
5,P26,2,Rdcec42a2,Q24,luna,ebd,ceiling 20,broad,1,1,,20261212-191811-ebd-luna-28b0d0-546f,92f037b,0.2788,0.2067,,,0.2428,0.8125,0.0873,0.0625,,0.5000,,4,1,16,1744,0.2164,208,complete
5,P27,1,R3e5f8209,Q12,luna,ebd,ceiling 20,broad,1,1,,20261212-185341-ebd-luna-380137-4061,92f037b,0.8776,0.8469,,,0.8622,1.0000,0.7500,,1.0000,0.7500,0.5000,4,1,31,2982,0.3804,206,complete
5,P27,2,R96e99f46,Q12,luna,baseline,ceiling 20,broad,0,1,,20261212-185126-baseline-luna-380137-ccfb,92f037b,0.7755,0.8265,,,0.8010,0.8864,0.7206,,1.0000,0.7500,0.5000,5,1,30,2264,0.3669,206,
5,P28,1,Ra8e5f396,Q21,luna,ebd,ceiling 20,broad,1,1,,20261212-191254-ebd-luna-56e81c-4c13,92f037b,0.3415,0.4329,,,0.3872,0.1667,0.4113,0.3875,1.0000,,,4,2,19,2437,0.2472,237,complete
5,P28,2,R195701bf,Q21,luna,baseline,ceiling 20,broad,0,1,,20261212-191226-baseline-luna-56e81c-be88,92f037b,0.4268,0.4756,,,0.4512,0.2778,0.4516,0.4625,1.0000,,,3,1,11,2425,0.1398,109,
5,P29,1,R9460ba2f,Q19,luna,ebd,ceiling 20,comparison,1,1,,20261212-190800-ebd-luna-e5156c-686a,92f037b,0.4857,0.5571,,,0.5214,0.9444,0.5893,0.0000,0.4000,0.1548,1.0000,4,1,24,7230,0.302,266,complete
5,P29,2,Rdb732c53,Q19,luna,baseline,ceiling 20,comparison,0,1,,20261212-190724-baseline-luna-e5156c-77b9,92f037b,0.5286,0.5643,,,0.5464,0.9444,0.7500,0.0000,0.4000,0.1310,1.0000,7,1,52,7138,0.631,330,
5,P30,1,R82e612c4,Q11,luna,ebd,ceiling 20,broad,1,1,,20261212-185126-ebd-luna-121c44-ba2e,92f037b,0.7750,0.7875,,,0.7812,0.8295,0.8295,,,0.7250,0.1250,4,1,19,2419,0.2568,306,complete
5,P30,2,Rc47b514f,Q11,luna,baseline,ceiling 20,broad,0,1,,20261212-185123-baseline-luna-121c44-cd58,92f037b,0.7750,0.8250,,,0.8000,0.8295,0.7955,,,0.8000,0.5000,4,1,17,2351,0.2152,135,
5,P31,1,R5b787f04,Q23,luna,baseline,ceiling 20,broad,0,1,,20261212-191632-baseline-luna-8a88b8-8977,92f037b,0.4551,0.4551,,,0.4551,0.3571,0.0000,0.4773,0.8500,,,3,1,13,1950,0.1599,99,
5,P31,2,Re7fb9c83,Q23,luna,ebd,ceiling 20,broad,1,1,,20261212-191651-ebd-luna-8a88b8-20b1,92f037b,0.4936,0.5192,,,0.5064,0.3571,0.0000,0.5530,0.9500,,,6,2,25,1895,0.3137,185,complete
5,P32,1,Rf66cbe34,Q15,haiku,baseline,ceiling 20,broad,0,1,,20261212-190315-baseline-haiku-4b5769-59d9,92f037b,0.7440,0.7720,,,0.7580,1.0000,0.7763,0.5375,,,0.0000,5,1,40,2464,0.5262,171,
5,P32,2,R087e5f5e,Q15,haiku,ebd,ceiling 20,broad,1,1,,20261212-190323-ebd-haiku-4b5769-941a,92f037b,0.6840,0.6840,,,0.6840,0.9000,0.6974,0.5000,,,0.0000,7,2,50,3180,0.7525,476,complete
6,P01,1,R98d0afcc,Q24,haiku,ebd,EBD version old,broad,0,0,R2403bdd2,20261212-193223-ebd-haiku-28b0d0-7c3a,92f037b,0.2885,0.3029,,,0.2957,0.7500,0.2302,0.0000,,0.2500,,7,3,51,2192,0.844,521,complete
6,P01,2,R183b563d,Q24,haiku,ebd,EBD version new,broad,1,1,,20261212-223541-ebd-haiku-28b0d0-a3eb,88ad2b6,0.3942,0.3462,,,0.3702,0.7500,0.2460,0.1875,,1.0000,,6,3,38,2278,0.6103,432,saturated
6,P02,1,R50f04f0e,Q18,haiku,ebd,EBD version old,broad,0,0,R586736fb,20261212-191425-ebd-haiku-886fcc-477f,92f037b,0.6897,0.8190,,,0.7543,1.0000,0.7500,0.7315,,0.7500,0.2500,4,1,31,1693,0.4246,224,complete
6,P02,2,R309c7bb4,Q18,haiku,ebd,EBD version new,broad,1,1,,20261212-222121-ebd-haiku-886fcc-e969,88ad2b6,0.8190,0.7241,,,0.7716,0.8636,0.7857,0.7315,,0.7500,0.7500,5,2,37,3070,0.5337,334,complete
6,P03,1,Rcfd884a6,Q11,haiku,ebd,EBD version new,broad,1,1,,20261212-220243-ebd-haiku-121c44-9644,88ad2b6,0.7625,0.8187,,,0.7906,0.8011,0.8864,,,0.6000,0.6250,8,3,51,2356,0.7743,461,saturated
6,P03,2,R90719c04,Q11,haiku,ebd,EBD version old,broad,0,0,R021102d3,20261212-185126-ebd-haiku-121c44-e986,92f037b,0.8438,0.8938,,,0.8688,0.8864,0.9091,,,0.8000,0.6250,5,2,37,2033,0.5479,327,complete
6,P04,1,R94093d7e,Q14,haiku,ebd,EBD version old,comparison,0,0,R2510edb3,20261212-190305-ebd-haiku-3943d0-e57b,92f037b,0.0000,0.0195,,,0.0097,0.0000,0.0278,,,0.0000,,0,0,0,108,0.0022,19,out_of_scope
6,P04,2,R877c068b,Q14,haiku,ebd,EBD version new,comparison,1,1,,20261212-220859-ebd-haiku-3943d0-095f,88ad2b6,0.5779,0.6623,,,0.6201,0.6761,0.5556,,,0.5000,,9,3,69,3594,0.9784,519,complete
6,P05,1,Red0e0fad,Q26,haiku,ebd,EBD version new,comparison,1,1,,20261212-224253-ebd-haiku-dc721d-9ca7,88ad2b6,0.1607,0.1339,,,0.1473,0.1974,0.0227,0.1818,,1.0000,0.0000,12,4,87,3363,1.3293,846,saturated
6,P05,2,R15e16b56,Q26,haiku,ebd,EBD version old,comparison,0,0,Rab7463a9,20261212-193841-ebd-haiku-dc721d-b6de,92f037b,0.1875,0.1339,,,0.1607,0.2632,0.0227,0.1818,,0.7500,0.0000,7,3,54,2928,0.8303,551,complete
6,P06,1,R73b82154,Q12,haiku,ebd,EBD version old,broad,0,0,R15e11e9c,20261212-185436-ebd-haiku-380137-335a,92f037b,0.6837,0.7449,,,0.7143,0.7727,0.6471,,1.0000,1.0000,0.0000,10,3,77,2699,1.0998,641,complete
6,P06,2,R33cf0831,Q12,haiku,ebd,EBD version new,broad,1,1,,20261212-220245-ebd-haiku-380137-e470,88ad2b6,0.7857,0.8571,,,0.8214,1.0000,0.6618,,1.0000,1.0000,0.0000,9,3,63,3692,0.9029,592,saturated
6,P07,1,Rd4f490a1,Q23,haiku,ebd,EBD version new,broad,1,1,,20261212-223540-ebd-haiku-8a88b8-f3bc,88ad2b6,0.5000,0.4679,,,0.4840,0.3839,0.0000,0.5227,0.8500,,,13,5,97,2553,1.3578,651,saturated
6,P07,2,Rec8b05db,Q23,haiku,ebd,EBD version old,broad,0,0,R5183bfe1,20261212-193018-ebd-haiku-8a88b8-1d75,92f037b,0.5449,0.5577,,,0.5513,0.5625,0.0000,0.5076,0.9000,,,5,2,40,2580,0.5655,327,complete
6,P08,1,R32dbb34c,Q25,haiku,ebd,EBD version new,comparison,1,1,,20261212-223934-ebd-haiku-249537-f1d1,88ad2b6,0.7722,0.7911,,,0.7816,1.0000,0.8077,0.7652,1.0000,0.1000,,10,3,73,3072,1.03,518,saturated
6,P08,2,R49014caa,Q25,haiku,ebd,EBD version old,comparison,0,0,R23707a20,20261212-193541-ebd-haiku-249537-14dc,92f037b,0.7595,0.7658,,,0.7627,1.0000,0.8077,0.7197,1.0000,0.1000,,4,1,28,2658,0.4055,255,complete
6,P09,1,R21b5388d,Q19,haiku,ebd,EBD version new,comparison,1,1,,20261212-222220-ebd-haiku-e5156c-b5e0,88ad2b6,0.5286,0.5929,,,0.5607,0.6806,0.7857,0.0000,0.4000,0.4286,0.8333,8,4,60,8443,1.2765,802,saturated
6,P09,2,R9637467f,Q19,haiku,ebd,EBD version old,comparison,0,0,R3c7118ed,20261212-191809-ebd-haiku-e5156c-1630,92f037b,0.5357,0.5500,,,0.5429,0.7500,0.8393,0.0000,0.4000,0.2738,0.8333,7,3,56,7563,0.8292,762,complete
6,P10,1,R9983640a,Q16,haiku,ebd,EBD version old,broad,0,0,R62acaf55,20261212-190606-ebd-haiku-887e0a-3b2e,92f037b,0.5541,0.6757,,,0.6149,0.8750,0.5833,-0.6250,,,1.0000,8,3,51,2884,0.8798,499,complete
6,P10,2,R5a23fbfa,Q16,haiku,ebd,EBD version new,broad,1,1,,20261212-221237-ebd-haiku-887e0a-3224,88ad2b6,0.6757,0.7162,,,0.6959,0.9423,0.5833,-0.3125,,,1.0000,8,3,61,3653,0.9,524,complete
6,P11,1,R79d94983,Q22,haiku,ebd,EBD version old,comparison,0,0,R6049eeb5,20261212-193005-ebd-haiku-7850fc-dc9c,92f037b,0.0769,0.1474,,,0.1122,0.0909,0.0583,0.0000,1.0000,0.2500,,0,0,0,118,0.0016,13,out_of_scope
6,P11,2,R66c124e4,Q22,haiku,ebd,EBD version new,comparison,1,1,,20261212-223257-ebd-haiku-7850fc-d807,88ad2b6,0.2949,0.3205,,,0.3077,0.6136,0.2083,0.2400,1.0000,0.6250,,8,3,58,1962,0.7783,397,saturated
6,P12,1,R6c14c3ef,Q17,haiku,ebd,EBD version new,broad,1,1,,20261212-221738-ebd-haiku-32c2d6-ba04,88ad2b6,0.4400,0.3600,,,0.4000,0.2857,0.4211,0.4211,,1.0000,-0.5000,7,3,51,2800,0.7426,579,saturated
6,P12,2,Rabcbd420,Q17,haiku,ebd,EBD version old,broad,0,0,R856870bf,20261212-191119-ebd-haiku-32c2d6-e200,92f037b,0.5000,0.4200,,,0.4600,0.2857,0.4211,0.5263,,0.3333,1.0000,5,2,38,1873,0.5949,445,complete
6,P13,1,R1a2c5ca8,Q15,haiku,ebd,EBD version new,broad,1,1,,20261212-221026-ebd-haiku-4b5769-2f64,88ad2b6,0.6960,0.6920,,,0.6940,0.9000,0.7039,0.5375,,,0.0000,10,4,75,3139,1.0558,714,saturated
6,P13,2,R781581e6,Q15,haiku,ebd,EBD version old,broad,0,0,R087e5f5e,20261212-190323-ebd-haiku-4b5769-941a,92f037b,0.6840,0.6840,,,0.6840,0.9000,0.6974,0.5000,,,0.0000,7,2,50,3180,0.7525,476,complete
6,P14,1,Rf8713d62,Q13,haiku,ebd,EBD version old,comparison,0,0,Rd934759f,20261212-185653-ebd-haiku-9cb85c-45a9,92f037b,0.6382,0.7632,,,0.7007,0.8750,0.5449,0.7222,1.0000,1.0000,,5,2,39,1913,0.5661,383,complete
6,P14,2,R23100336,Q13,haiku,ebd,EBD version new,comparison,1,1,,20261212-220245-ebd-haiku-9cb85c-7b8e,88ad2b6,0.6579,0.7368,,,0.6974,0.9375,0.5962,0.3333,1.0000,1.0000,,5,2,39,2467,0.5433,374,complete
6,P15,1,R696cdb89,Q21,haiku,ebd,EBD version old,broad,0,0,Rf2852eb6,20261212-192341-ebd-haiku-56e81c-10c5,92f037b,0.2866,0.3780,,,0.3323,0.1389,0.4194,0.2750,1.0000,,,4,1,32,2523,0.449,280,complete
6,P15,2,R13a36a6d,Q21,haiku,ebd,EBD version new,broad,1,1,,20261212-222717-ebd-haiku-56e81c-7e7d,88ad2b6,0.3537,0.4451,,,0.3994,0.1944,0.4435,0.3812,1.0000,,,9,4,63,2996,0.9407,503,saturated
6,P16,1,Rdb517524,Q20,haiku,ebd,EBD version new,comparison,1,1,,20261212-222655-ebd-haiku-36433a-a2ce,88ad2b6,0.6611,0.7667,,,0.7139,0.7586,0.5000,0.7900,,1.0000,0.5000,5,2,36,3267,0.5646,362,complete
6,P16,2,R5a2e8efd,Q20,haiku,ebd,EBD version old,comparison,0,0,R166a2f4f,20261212-192104-ebd-haiku-36433a-a738,92f037b,0.7278,0.8278,,,0.7778,0.7586,0.7353,0.7600,,0.9444,0.8000,12,4,81,2570,1.1668,540,complete
7,P01,1,Rfb4ed3c0,Q23,haiku,ebd,writer input v2,broad,0,1,Rd4f490a1,20261212-223540-ebd-haiku-8a88b8-f3bc,research 88ad2b6; writing 1e36265,0.5128,0.5385,,,0.5256,0.4286,0.0000,0.5379,0.9500,,,,,,2601,,,
7,P01,2,R214cc21f,Q23,haiku,ebd,writer input v3,broad,1,1,Rd4f490a1,20261212-223540-ebd-haiku-8a88b8-f3bc,research 88ad2b6; writing 1e36265,0.4936,0.5256,,,0.5096,0.4821,0.0000,0.4545,0.9500,,,,,,2327,,,
7,P02,1,R2b75f682,Q11,haiku,ebd,writer input v2,broad,0,1,Rcfd884a6,20261212-220243-ebd-haiku-121c44-9644,research 88ad2b6; writing 1e36265,0.7438,0.8562,,,0.8000,0.8011,0.8636,,,0.6750,0.7500,,,,2542,,,
7,P02,2,Rddded9ba,Q11,haiku,ebd,writer input v3,broad,1,1,Rcfd884a6,20261212-220243-ebd-haiku-121c44-9644,research 88ad2b6; writing 1e36265,0.7875,0.8875,,,0.8375,0.8580,0.8864,,,0.6750,0.7500,,,,2892,,,
7,P03,1,R8ff72760,Q25,haiku,ebd,writer input v3,comparison,1,1,R32dbb34c,20261212-223934-ebd-haiku-249537-f1d1,research 88ad2b6; writing 1e36265,0.8228,0.8038,,,0.8133,1.0000,0.8173,0.8333,1.0000,0.1000,,,,,3287,,,
7,P03,2,R239d3907,Q25,haiku,ebd,writer input v2,comparison,0,1,R32dbb34c,20261212-223934-ebd-haiku-249537-f1d1,research 88ad2b6; writing 1e36265,0.8291,0.8101,,,0.8196,1.0000,0.7596,0.8333,1.0000,0.5000,,,,,3449,,,
7,P04,1,R3b21c72c,Q12,haiku,ebd,writer input v3,broad,1,1,R33cf0831,20261212-220245-ebd-haiku-380137-e470,research 88ad2b6; writing 1e36265,0.7551,0.7857,,,0.7704,1.0000,0.5147,,1.0000,1.0000,0.0000,,,,3505,,,
7,P04,2,R45fe5038,Q12,haiku,ebd,writer input v2,broad,0,1,R33cf0831,20261212-220245-ebd-haiku-380137-e470,research 88ad2b6; writing 1e36265,0.8163,0.8265,,,0.8214,1.0000,0.7206,,1.0000,1.0000,-0.3333,,,,3165,,,
7,P05,1,Rcc0bed64,Q19,haiku,ebd,writer input v2,comparison,0,1,R21b5388d,20261212-222220-ebd-haiku-e5156c-b5e0,research 88ad2b6; writing 1e36265,0.6357,0.6357,,,0.6357,0.8750,0.7857,0.0000,0.4000,0.5119,0.8333,,,,9264,,,
7,P05,2,Rc026eaf9,Q19,haiku,ebd,writer input v3,comparison,1,1,R21b5388d,20261212-222220-ebd-haiku-e5156c-b5e0,research 88ad2b6; writing 1e36265,0.6214,0.6214,,,0.6214,0.8750,0.7857,0.0000,0.4000,0.4643,0.8333,,,,9136,,,
7,P06,1,Redca5606,Q14,haiku,ebd,writer input v2,comparison,0,1,R877c068b,20261212-220859-ebd-haiku-3943d0-095f,research 88ad2b6; writing 1e36265,0.6104,0.7078,,,0.6591,0.7045,0.6204,,,0.5000,,,,,3526,,,
7,P06,2,R76814a0d,Q14,haiku,ebd,writer input v3,comparison,1,1,R877c068b,20261212-220859-ebd-haiku-3943d0-095f,research 88ad2b6; writing 1e36265,0.6039,0.6623,,,0.6331,0.6761,0.5926,,,0.5000,,,,,3259,,,
7,P07,1,Rdd21c00c,Q26,haiku,ebd,writer input v2,comparison,0,1,Red0e0fad,20261212-224253-ebd-haiku-dc721d-9ca7,research 88ad2b6; writing 1e36265,0.1161,0.2054,,,0.1607,0.2632,0.0000,0.1818,,1.0000,0.0000,,,,3279,,,
7,P07,2,Rf6b0baba,Q26,haiku,ebd,writer input v3,comparison,1,1,Red0e0fad,20261212-224253-ebd-haiku-dc721d-9ca7,research 88ad2b6; writing 1e36265,0.1161,0.2232,,,0.1696,0.2632,0.0227,0.1818,,1.0000,0.0000,,,,3373,,,
7,P08,1,Rc1562382,Q13,haiku,ebd,writer input v3,comparison,1,1,R23100336,20261212-220245-ebd-haiku-9cb85c-7b8e,research 88ad2b6; writing 1e36265,0.6776,0.7434,,,0.7105,0.9375,0.5833,0.7222,0.5000,0.9000,,,,,4098,,,
7,P08,2,R9c2e89ff,Q13,haiku,ebd,writer input v2,comparison,0,1,R23100336,20261212-220245-ebd-haiku-9cb85c-7b8e,research 88ad2b6; writing 1e36265,0.6974,0.7434,,,0.7204,0.9375,0.5833,0.6667,1.0000,0.8500,,,,,3007,,,
7,P09,1,Red2a8f3c,Q22,haiku,ebd,writer input v2,comparison,0,1,R66c124e4,20261212-223257-ebd-haiku-7850fc-d807,research 88ad2b6; writing 1e36265,0.4038,0.4103,,,0.4071,0.7955,0.4333,0.2000,1.0000,0.6250,,,,,1867,,,
7,P09,2,R1bab5a96,Q22,haiku,ebd,writer input v3,comparison,1,1,R66c124e4,20261212-223257-ebd-haiku-7850fc-d807,research 88ad2b6; writing 1e36265,0.3718,0.4487,,,0.4103,0.7955,0.4750,0.1800,1.0000,0.5625,,,,,1978,,,
7,P10,1,R32e0f563,Q21,haiku,ebd,writer input v3,broad,1,1,R13a36a6d,20261212-222717-ebd-haiku-56e81c-7e7d,research 88ad2b6; writing 1e36265,0.3720,0.4329,,,0.4024,0.1944,0.4677,0.3688,1.0000,,,,,,2904,,,
7,P10,2,Re66cbdc1,Q21,haiku,ebd,writer input v2,broad,0,1,R13a36a6d,20261212-222717-ebd-haiku-56e81c-7e7d,research 88ad2b6; writing 1e36265,0.4085,0.4085,,,0.4085,0.1944,0.4435,0.4000,1.0000,,,,,,2991,,,
7,P11,1,R078b5309,Q16,haiku,ebd,writer input v2,broad,0,1,R5a23fbfa,20261212-221237-ebd-haiku-887e0a-3224,research 88ad2b6; writing 1e36265,0.5946,0.7162,,,0.6554,0.9038,0.5833,-0.4375,,,1.0000,,,,3001,,,
7,P11,2,Rae7bd7c1,Q16,haiku,ebd,writer input v3,broad,1,1,R5a23fbfa,20261212-221237-ebd-haiku-887e0a-3224,research 88ad2b6; writing 1e36265,0.5811,0.7162,,,0.6486,0.8750,0.5833,-0.3125,,,1.0000,,,,3217,,,
7,P12,1,R4b1716cf,Q24,haiku,ebd,writer input v2,broad,0,1,R183b563d,20261212-223541-ebd-haiku-28b0d0-a3eb,research 88ad2b6; writing 1e36265,0.3702,0.3029,,,0.3365,0.8125,0.1865,0.1250,,1.0000,,,,,2182,,,
7,P12,2,R0eaeca30,Q24,haiku,ebd,writer input v3,broad,1,1,R183b563d,20261212-223541-ebd-haiku-28b0d0-a3eb,research 88ad2b6; writing 1e36265,0.3750,0.3317,,,0.3534,0.8125,0.2341,0.1250,,0.7500,,,,,2622,,,
7,P13,1,R5f16e84f,Q20,haiku,ebd,writer input v3,comparison,1,1,Rdb517524,20261212-222655-ebd-haiku-36433a-a2ce,research 88ad2b6; writing 1e36265,0.6500,0.7056,,,0.6778,0.7931,0.4559,0.7000,,0.8611,0.5000,,,,3125,,,
7,P13,2,R05331c31,Q20,haiku,ebd,writer input v2,comparison,0,1,Rdb517524,20261212-222655-ebd-haiku-36433a-a2ce,research 88ad2b6; writing 1e36265,0.6167,0.7333,,,0.6750,0.7931,0.4559,0.6800,,1.0000,0.4000,,,,2399,,,
7,P14,1,Rb7f6319f,Q18,haiku,ebd,writer input v3,broad,1,1,R309c7bb4,20261212-222121-ebd-haiku-886fcc-e969,research 88ad2b6; writing 1e36265,0.7414,0.7241,,,0.7328,0.8636,0.7500,0.6852,,0.7500,0.6250,,,,2960,,,
7,P14,2,R0a6906c6,Q18,haiku,ebd,writer input v2,broad,0,1,R309c7bb4,20261212-222121-ebd-haiku-886fcc-e969,research 88ad2b6; writing 1e36265,0.7241,0.7069,,,0.7155,0.8636,0.7500,0.6481,,0.7500,0.6250,,,,2458,,,
7,P15,1,Rc72ad095,Q17,haiku,ebd,writer input v3,broad,1,1,R6c14c3ef,20261212-221738-ebd-haiku-32c2d6-ba04,research 88ad2b6; writing 1e36265,0.4800,0.4000,,,0.4400,0.2857,0.4211,0.5263,,1.0000,-0.5000,,,,2107,,,
7,P15,2,R687a10cd,Q17,haiku,ebd,writer input v2,broad,0,1,R6c14c3ef,20261212-221738-ebd-haiku-32c2d6-ba04,research 88ad2b6; writing 1e36265,0.4400,0.3600,,,0.4000,0.2857,0.3947,0.5263,,0.5000,-0.5000,,,,2331,,,
7,P16,1,Rc85aa52c,Q15,haiku,ebd,writer input v3,broad,1,1,R1a2c5ca8,20261212-221026-ebd-haiku-4b5769-2f64,research 88ad2b6; writing 1e36265,0.7120,0.7480,,,0.7300,0.9000,0.7500,0.5875,,,0.0000,,,,2807,,,
7,P16,2,Re7ebec36,Q15,haiku,ebd,writer input v2,broad,0,1,R1a2c5ca8,20261212-221026-ebd-haiku-4b5769-2f64,research 88ad2b6; writing 1e36265,0.7080,0.7280,,,0.7180,0.9500,0.7039,0.6250,,,0.0000,,,,2695,,,
8,P01,1,R9c2bb6ba,Q27,luna,ebd,,,1,1,,20261213-011240-ebd-luna-54c018-a298,1e36265,0.7246,0.7754,,,0.7500,0.8864,0.8269,1.0000,0.5000,-1.0833,1.0000,6,2,43,2653,0.5248,456,complete
8,P01,2,R975b83db,Q27,luna,baseline,,,0,1,,20261213-011238-baseline-luna-54c018-b8fd,1e36265,0.6594,0.7536,,,0.7065,1.0000,0.7404,0.7857,0.0000,-0.3333,1.0000,7,2,40,2783,0.5023,343,
8,P02,1,R16204b77,Q36,haiku,baseline,,,0,1,,20261213-014023-baseline-haiku-5fcb6e-ac0d,1e36265,0.6612,0.6860,,,0.6736,0.6763,0.6750,,0.6364,0.7500,,6,1,42,3407,0.5983,199,
8,P02,2,R6fc055bf,Q36,haiku,ebd,,,1,1,,20261213-014216-ebd-haiku-5fcb6e-5caa,1e36265,0.7562,0.7479,,,0.7521,0.7724,0.6750,,0.8636,0.5000,,5,2,37,2994,0.5495,370,complete
8,P03,1,R6147d477,Q41,haiku,ebd,,,1,1,,20261213-020309-ebd-haiku-4b159d-4ffd,1e36265,0.7386,0.7841,,,0.7614,0.9167,0.7100,,,0.5000,,12,4,86,2292,1.3355,948,saturated
8,P03,2,Rc0cfb68f,Q41,haiku,baseline,,,0,1,,20261213-020034-baseline-haiku-4b159d-f29a,1e36265,0.6364,0.4205,,,0.5284,0.4167,0.6000,,,0.5000,,6,2,39,1582,0.6278,275,
8,P04,1,Re219a8d7,Q33,haiku,ebd,,,1,1,,20261213-013243-ebd-haiku-5863c2-99e7,1e36265,0.6026,0.6667,,,0.6346,0.8534,0.5833,0.2667,0.6250,0.0000,1.0000,7,4,55,2126,0.7298,429,saturated
8,P04,2,Rb30f3fbd,Q33,haiku,baseline,,,0,1,,20261213-013126-baseline-haiku-5863c2-8575,1e36265,0.5385,0.5705,,,0.5545,0.7759,0.0833,0.4000,0.6250,0.0000,1.0000,6,2,45,1588,0.5972,218,
8,P05,1,R9b7b615e,Q39,luna,baseline,,,0,1,,20261213-014221-baseline-luna-3e3e03-523f,1e36265,0.4727,0.5455,,,0.5091,1.0000,0.3558,0.3750,,0.7500,1.0000,6,2,31,2244,0.3735,227,
8,P05,2,R8f6887ef,Q39,luna,ebd,,,1,1,,20261213-014454-ebd-luna-3e3e03-72d6,1e36265,0.6182,0.6818,,,0.6500,1.0000,0.4615,0.6875,,0.7500,1.0000,7,2,41,2898,0.5088,372,saturated
8,P06,1,R18fee0f6,Q38,haiku,baseline,,,0,1,,20261213-014826-baseline-haiku-daa92f-f16e,1e36265,0.5338,0.5878,,,0.5608,0.5188,0.5200,1.0000,,0.7917,,4,1,32,2504,0.4205,144,
8,P06,2,R06b8b97d,Q38,haiku,ebd,,,1,1,,20261213-015051-ebd-haiku-daa92f-5842,1e36265,0.5338,0.6622,,,0.5980,0.5188,0.6700,0.7500,,0.7500,,9,3,64,3876,0.951,583,complete
8,P07,1,R25b5a4e1,Q28,luna,baseline,,,0,1,,20261213-011240-baseline-luna-27aa84-e428,1e36265,0.5802,0.6111,,,0.5957,0.6310,0.8000,0.6250,0.4615,0.2500,,6,2,17,3159,0.2207,245,
8,P07,2,R34bc9848,Q28,luna,ebd,,,1,1,,20261213-011645-ebd-luna-27aa84-ac4c,1e36265,0.6049,0.6111,,,0.6080,0.7262,0.9000,0.4750,0.2692,0.2500,,7,2,25,2566,0.3243,241,saturated
8,P08,1,R38734da5,Q35,haiku,baseline,,,0,1,,20261213-013624-baseline-haiku-372526-1cfa,1e36265,0.7000,0.7941,,,0.7471,0.8707,0.5000,0.6711,0.6389,1.0000,1.0000,8,2,61,2461,0.892,352,
8,P08,2,R2c91989d,Q35,haiku,ebd,,,1,1,,20261213-013952-ebd-haiku-372526-3f60,1e36265,0.6529,0.7529,,,0.7029,0.8276,0.7500,0.5789,0.6389,1.0000,1.0000,9,3,68,3183,1.0106,724,saturated
8,P09,1,R8f424107,Q30,luna,baseline,,,0,1,,20261213-012036-baseline-luna-bb60bc-e609,1e36265,0.5855,0.7171,,,0.6513,0.9559,0.6190,0.4265,,,,4,1,16,1568,0.2044,113,
8,P09,2,R66809172,Q30,luna,ebd,,,1,1,,20261213-012046-ebd-luna-bb60bc-a8e2,1e36265,0.6053,0.6776,,,0.6414,1.0000,0.5655,0.4706,,,,3,1,13,1592,0.1695,223,complete
8,P10,1,R7354145a,Q35,luna,ebd,,,1,1,,20261213-013149-ebd-luna-372526-2da5,1e36265,0.7059,0.7529,,,0.7294,0.7414,0.5000,0.6776,0.8611,1.0000,1.0000,8,2,42,2585,0.5415,404,saturated
8,P10,2,R837423c2,Q35,luna,baseline,,,0,1,,20261213-013120-baseline-luna-372526-d7a0,1e36265,0.7353,0.7059,,,0.7206,0.7414,0.5000,0.6776,0.7778,1.0000,1.0000,5,1,31,3080,0.3791,269,
8,P11,1,Ra6bf1fc0,Q28,haiku,ebd,,,1,1,,20261213-011540-ebd-haiku-27aa84-fddf,1e36265,0.6543,0.5864,,,0.6204,0.6667,0.9000,1.0000,0.2115,0.0833,,7,2,43,4918,0.7216,498,complete
8,P11,2,R192bb523,Q28,haiku,baseline,,,0,1,,20261213-011239-baseline-haiku-27aa84-8f0b,1e36265,0.5494,0.5370,,,0.5432,0.6071,0.8000,0.8500,0.1154,0.0833,,4,1,26,3943,0.3727,181,
8,P12,1,Rad20e712,Q31,haiku,ebd,,,1,1,,20261213-012455-ebd-haiku-e91d5c-ee14,1e36265,0.6538,0.7500,,,0.7019,0.7143,0.7143,0.0000,,0.7500,,8,3,53,3055,0.7685,391,complete
8,P12,2,Raeebee14,Q31,haiku,baseline,,,0,1,,20261213-012358-baseline-haiku-e91d5c-75e5,1e36265,0.7019,0.7115,,,0.7067,0.7321,0.6786,0.0000,,1.0000,,4,1,28,2036,0.3815,130,
8,P13,1,Rf463332c,Q42,haiku,ebd,,,1,1,,20261213-020509-ebd-haiku-75a2c6-4cc1,1e36265,0.5556,0.6111,,,0.5833,0.6222,0.3500,,,1.0000,1.0000,5,2,40,2635,0.5589,352,complete
8,P13,2,R0632d2e5,Q42,haiku,baseline,,,0,1,,20261213-020315-baseline-haiku-75a2c6-8415,1e36265,0.5694,0.6389,,,0.6042,0.6778,0.3000,,,1.0000,1.0000,4,1,32,1943,0.4257,126,
8,P14,1,R7defcfc9,Q29,luna,baseline,,,0,1,,20261213-011823-baseline-luna-fdfb28-b98d,1e36265,0.5946,0.5541,,,0.5743,1.0000,0.4773,0.2941,,0.7000,0.0000,4,1,21,1922,0.2613,133,
8,P14,2,R9a3b0228,Q29,luna,ebd,,,1,1,,20261213-012016-ebd-luna-fdfb28-f3da,1e36265,0.6824,0.5811,,,0.6318,1.0000,0.6591,0.3088,,0.7000,0.0000,4,2,20,1931,0.2537,323,complete
8,P15,1,R03974dad,Q32,haiku,baseline,,,0,1,,20261213-012609-baseline-haiku-d5d98e-b8ee,1e36265,0.5268,0.5268,,,0.5268,0.3333,0.8235,0.4286,,0.5625,,4,1,29,2152,0.4,138,
8,P15,2,Rf84e5eb1,Q32,haiku,ebd,,,1,1,,20261213-012827-ebd-haiku-d5d98e-ceba,1e36265,0.5982,0.5446,,,0.5714,0.3750,0.7941,0.7143,,0.5625,,4,1,30,2715,0.4429,326,complete
8,P16,1,Rd0d14ee5,Q40,luna,ebd,,,1,1,,20261213-014608-ebd-luna-9772e6-a8c8,1e36265,0.5703,0.6484,,,0.6094,1.0000,0.8571,0.4444,0.0000,0.0000,,4,1,11,1550,0.1443,99,complete
8,P16,2,Ree935ea3,Q40,luna,baseline,,,0,1,,20261213-014542-baseline-luna-9772e6-0738,1e36265,0.6875,0.7188,,,0.7031,1.0000,0.9286,0.4444,0.3750,0.1667,,3,1,8,1472,0.1022,61,
8,P17,1,R1f5677fd,Q37,haiku,baseline,,,0,1,,20261213-014343-baseline-haiku-b74b46-b3d9,1e36265,0.8000,0.7083,,,0.7542,0.9444,0.5278,1.0000,0.3929,0.9000,1.0000,5,1,40,3020,0.5306,217,
8,P17,2,Rdebbcd9f,Q37,haiku,ebd,,,1,1,,20261213-014720-ebd-haiku-b74b46-602d,1e36265,0.8583,0.8250,,,0.8417,0.9167,0.8889,1.0000,0.3214,1.0000,0.5000,9,3,69,2846,1.1534,652,saturated
8,P18,1,R3fc7fe20,Q38,luna,ebd,,,1,1,,20261213-014125-ebd-luna-daa92f-d954,1e36265,0.5811,0.6622,,,0.6216,0.6125,0.6800,0.0000,,0.7500,,8,2,49,2580,0.585,257,saturated
8,P18,2,R23b74c7f,Q38,luna,baseline,,,0,1,,20261213-013845-baseline-luna-daa92f-e2a4,1e36265,0.5878,0.6824,,,0.6351,0.6313,0.6300,0.0000,,1.0000,,5,1,25,1936,0.3003,159,
8,P19,1,Rf1a6b87a,Q40,haiku,baseline,,,0,1,,20261213-015812-baseline-haiku-9772e6-ba53,1e36265,0.5938,0.6406,,,0.6172,0.9559,0.9286,0.4444,-0.1250,0.0833,,3,1,21,2018,0.2673,115,
8,P19,2,Rd8b76b8e,Q40,haiku,ebd,,,1,1,,20261213-020007-ebd-haiku-9772e6-253b,1e36265,0.5938,0.5547,,,0.5742,0.9559,0.7857,0.4444,-0.0938,0.0833,,4,1,25,2392,0.3459,182,complete
8,P20,1,R74de5480,Q36,luna,ebd,,,1,1,,20261213-013550-ebd-luna-5fcb6e-13ab,1e36265,0.6860,0.6860,,,0.6860,0.7468,0.5583,,0.7273,0.0000,,4,1,14,3483,0.1937,175,complete
8,P20,2,R430034d4,Q36,luna,baseline,,,0,1,,20261213-013420-baseline-luna-5fcb6e-93da,1e36265,0.6942,0.7190,,,0.7066,0.7756,0.5167,,0.8636,0.0000,,7,2,23,2536,0.298,194,
8,P21,1,Rcc271ade,Q31,luna,baseline,,,0,1,,20261213-012229-baseline-luna-e91d5c-ee7d,1e36265,0.5865,0.6154,,,0.6010,0.6696,0.5238,0.0000,,0.7500,,4,1,19,1738,0.2253,97,
8,P21,2,R9c5d8474,Q31,luna,ebd,,,1,1,,20261213-012406-ebd-luna-e91d5c-7950,1e36265,0.5962,0.6058,,,0.6010,0.6339,0.5714,0.0000,,0.7500,,5,2,20,2661,0.2541,203,saturated
8,P22,1,Rb26c35a0,Q37,luna,ebd,,,1,1,,20261213-013833-ebd-luna-b74b46-334d,1e36265,0.8667,0.8083,,,0.8375,1.0000,0.6667,1.0000,0.4643,1.0000,1.0000,7,2,53,3012,0.6395,380,complete
8,P22,2,Rd1fb58f9,Q37,luna,baseline,,,0,1,,20261213-013734-baseline-luna-b74b46-017a,1e36265,0.8167,0.7750,,,0.7958,0.9444,0.6111,1.0000,0.4643,1.0000,1.0000,8,1,46,3514,0.5562,287,
8,P23,1,R80205bf0,Q42,luna,baseline,,,0,1,,20261213-015054-baseline-luna-75a2c6-c63e,1e36265,0.6806,0.7986,,,0.7396,0.8556,0.4875,,,0.0000,1.0000,3,1,18,2480,0.2239,144,
8,P23,2,Ra5a0605c,Q42,luna,ebd,,,1,1,,20261213-015105-ebd-luna-75a2c6-5118,1e36265,0.7361,0.7708,,,0.7535,0.8278,0.5000,,,1.0000,1.0000,4,2,23,2552,0.2952,240,complete
8,P24,1,Ra3ae7853,Q39,haiku,ebd,,,1,1,,20261213-015445-ebd-haiku-3e3e03-c991,1e36265,0.4000,0.5909,,,0.4955,0.8889,0.3077,0.4688,,0.7500,1.0000,7,2,45,4066,0.7316,510,saturated
8,P24,2,R2a4f69f9,Q39,haiku,baseline,,,0,1,,20261213-015156-baseline-haiku-3e3e03-3a47,1e36265,0.4182,0.5000,,,0.4591,1.0000,0.2500,0.3594,,1.0000,1.0000,4,1,28,2305,0.3777,168,
8,P25,1,Rf7e2008d,Q30,haiku,ebd,,,1,1,,20261213-012335-ebd-haiku-bb60bc-b289,1e36265,0.5329,0.5987,,,0.5658,0.9118,0.4940,0.3971,,,,9,4,64,2232,0.9491,547,saturated
8,P25,2,R1d374566,Q30,haiku,baseline,,,0,1,,20261213-012107-baseline-haiku-bb60bc-e394,1e36265,0.6316,0.6447,,,0.6382,0.8529,0.6429,0.5294,,,,4,1,31,2287,0.4368,148,
8,P26,1,R2c3f0f9e,Q33,luna,baseline,,,0,1,,20261213-012709-baseline-luna-5863c2-66de,1e36265,0.5256,0.5962,,,0.5609,0.8534,0.4167,0.0000,0.5357,0.5000,1.0000,8,2,36,1448,0.4416,251,
8,P26,2,R7bbb8028,Q33,luna,ebd,,,1,1,,20261213-012729-ebd-luna-5863c2-bec3,1e36265,0.5192,0.5513,,,0.5353,0.7845,0.3333,0.1667,0.5357,0.0000,1.0000,6,2,27,1926,0.3434,260,saturated
8,P27,1,Ra46dde39,Q34,haiku,baseline,,,0,1,,20261213-013353-baseline-haiku-dfa751-85f7,1e36265,0.2250,0.4500,,,0.3375,0.2054,0.4167,0.5086,,-0.6667,0.5000,4,1,31,2792,0.4375,152,
8,P27,2,R0c8be33d,Q34,haiku,ebd,,,1,1,,20261213-013505-ebd-haiku-dfa751-7a45,1e36265,0.2375,0.3250,,,0.2812,0.2054,0.2083,0.4655,,-0.6667,0.7500,5,2,34,2477,0.5006,319,complete
8,P28,1,R765575bf,Q34,luna,ebd,,,1,1,,20261213-013108-ebd-luna-dfa751-22fa,1e36265,0.1750,0.3375,,,0.2562,0.0982,0.2361,0.4828,,-0.5000,0.5000,5,2,19,1895,0.2545,192,complete
8,P28,2,R8e722b8a,Q34,luna,baseline,,,0,1,,20261213-012932-baseline-luna-dfa751-2828,1e36265,0.2687,0.3688,,,0.3187,0.2143,0.2639,0.5259,,-0.5000,0.5000,3,1,11,1916,0.1403,96,
8,P29,1,Rab8fb765,Q27,haiku,baseline,,,0,1,,20261213-011237-baseline-haiku-54c018-0144,1e36265,0.6667,0.6449,,,0.6558,0.9091,0.6442,1.0000,0.0000,-0.5000,1.0000,5,1,40,2682,0.5357,211,
8,P29,2,R350465e7,Q27,haiku,ebd,,,1,1,,20261213-011239-ebd-haiku-54c018-56aa,1e36265,0.7174,0.7681,,,0.7428,0.8864,0.8173,1.0000,0.5000,-1.1667,1.0000,7,3,55,3074,0.7859,508,saturated
8,P30,1,R2df46996,Q41,luna,baseline,,,0,1,,20261213-014643-baseline-luna-4b159d-d56c,1e36265,0.3636,0.5114,,,0.4375,0.2500,0.5400,,,0.5000,,5,2,30,1697,0.3751,251,
8,P30,2,Rad4379ff,Q41,luna,ebd,,,1,1,,20261213-014747-ebd-luna-4b159d-c9eb,1e36265,0.2955,0.4659,,,0.3807,0.2500,0.4800,,,0.2500,,8,2,52,1776,0.6547,576,saturated
8,P31,1,R301cdb35,Q29,haiku,ebd,,,1,1,,20261213-011934-ebd-haiku-fdfb28-7774,1e36265,0.6014,0.5405,,,0.5709,1.0000,0.4318,0.3088,,0.7000,0.1000,5,2,37,2177,0.528,321,complete
8,P31,2,Reaad6dbb,Q29,haiku,baseline,,,0,1,,20261213-011610-baseline-haiku-fdfb28-7071,1e36265,0.5608,0.5270,,,0.5439,1.0000,0.4545,0.3676,,0.8000,-0.8000,6,2,45,2239,0.617,204,
8,P32,1,R044ee009,Q32,luna,ebd,,,1,1,,20261213-012539-ebd-luna-d5d98e-5dd1,1e36265,0.6161,0.6339,,,0.6250,0.5521,0.7794,0.3571,,0.7500,,4,1,22,2614,0.282,233,complete
8,P32,2,R4ef94538,Q32,luna,baseline,,,0,1,,20261213-012429-baseline-luna-d5d98e-f83f,1e36265,0.6518,0.7143,,,0.6830,0.5729,0.9412,0.3571,,0.7500,,5,1,14,2743,0.1887,160,
9,P01,1,R92cd7d82,Q29,luna56,baseline,,B,1,1,,20261213-040706-baseline-luna56-fdfb28-a547,1e36265,0.6486,0.5676,,,0.6081,1.0000,0.6818,0.1765,,0.8000,-0.2000,6,2,25,2625,0.4076,279,
9,P01,2,R2c17dab9,Q29,luna,baseline,,B,0,0,R7defcfc9,20261213-011823-baseline-luna-fdfb28-b98d,1e36265,0.5946,0.5270,,,0.5608,1.0000,0.5227,0.1765,,0.7000,0.0000,4,1,21,1922,0.2613,133,
9,P02,1,R8638c41e,Q27,luna56,ebd,,A,1,1,,20261213-040158-ebd-luna56-54c018-3d51,1e36265,0.8696,0.8261,,,0.8478,1.0000,1.0000,0.7857,0.5000,-0.6667,1.0000,5,2,30,4145,0.4535,344,complete
9,P02,2,Rca0ed992,Q27,luna56,baseline,,A,0,1,,20261213-040153-baseline-luna56-54c018-c2fe,1e36265,0.7826,0.7826,,,0.7826,1.0000,0.9231,1.0000,0.0000,-0.6667,1.0000,5,1,28,3606,0.4165,272,
9,P03,1,R10cc23df,Q32,luna,baseline,,B,0,0,R4ef94538,20261213-012429-baseline-luna-d5d98e-f83f,1e36265,0.5446,0.6875,,,0.6161,0.4583,0.8824,0.3571,,0.7500,,5,1,14,2743,0.1887,160,
9,P03,2,R24a9d225,Q32,luna56,baseline,,B,1,1,,20261213-041408-baseline-luna56-d5d98e-7f8e,1e36265,0.5804,0.5000,,,0.5402,0.4271,0.7941,0.5000,,0.3750,,5,1,16,3916,0.2684,197,
9,P04,1,R011976aa,Q33,luna56,baseline,,A,0,1,,20261213-041509-baseline-luna56-5863c2-f9a7,1e36265,0.6603,0.6667,,,0.6635,0.9310,0.2500,0.4000,0.7679,0.0000,1.0000,11,2,50,2286,0.7721,358,
9,P04,2,Rc5d947de,Q33,luna56,ebd,,A,1,1,,20261213-041725-ebd-luna56-5863c2-b4f0,1e36265,0.6859,0.7179,,,0.7019,0.8621,0.4167,0.4667,0.9107,0.0000,1.0000,7,2,37,2398,0.5578,342,saturated
9,P05,1,Rfbcea68a,Q41,luna56,baseline,,A,0,1,,20261213-044155-baseline-luna56-4b159d-40ba,1e36265,0.8636,0.4659,,,0.6648,0.8333,0.7100,,,0.5000,,8,2,41,2052,0.6025,267,
9,P05,2,R7de39eb8,Q41,luna56,ebd,,A,1,1,,20261213-044237-ebd-luna56-4b159d-fd5e,1e36265,0.6136,0.6477,,,0.6307,0.2500,0.8800,,,0.5000,,8,2,38,2754,0.6057,335,saturated
9,P06,1,R701e6f17,Q37,luna56,ebd,,A,1,1,,20261213-042842-ebd-luna56-b74b46-e32a,1e36265,0.8917,0.8500,,,0.8708,0.9444,0.9167,1.0000,0.4643,0.8000,1.0000,7,2,38,4607,0.6003,365,complete
9,P06,2,R49dcd0d2,Q37,luna56,baseline,,A,0,1,,20261213-042831-baseline-luna56-b74b46-b84b,1e36265,0.8333,0.8083,,,0.8208,0.9444,0.7500,1.0000,0.4643,0.8000,1.0000,8,1,43,4459,0.6299,260,
9,P07,1,R5a8ccee8,Q30,luna56,baseline,,B,1,1,,20261213-040939-baseline-luna56-bb60bc-d4a3,1e36265,0.6250,0.7566,,,0.6908,1.0000,0.6607,0.4559,,,,4,1,13,2126,0.226,149,
9,P07,2,R92d65aeb,Q30,luna,baseline,,B,0,0,R8f424107,20261213-012036-baseline-luna-bb60bc-e609,1e36265,0.6250,0.6776,,,0.6513,1.0000,0.5952,0.4412,,,,4,1,16,1568,0.2044,113,
9,P08,1,R575a1614,Q30,luna56,baseline,,A,0,1,,20261213-040939-baseline-luna56-bb60bc-d4a3,1e36265,0.6513,0.7632,,,0.7072,1.0000,0.6964,0.4412,,,,4,1,13,2126,0.226,149,
9,P08,2,Reeb59f12,Q30,luna56,ebd,,A,1,1,,20261213-041146-ebd-luna56-bb60bc-a6ea,1e36265,0.7105,0.7566,,,0.7336,1.0000,0.7440,0.4412,,,,4,1,15,2473,0.2726,184,complete
9,P09,1,R7ee75824,Q40,luna56,ebd,,A,1,1,,20261213-044133-ebd-luna56-9772e6-cba7,1e36265,0.6719,0.6719,,,0.6719,1.0000,0.9286,0.4444,0.1250,0.1667,,4,1,12,2318,0.1992,122,complete
9,P09,2,R361fca12,Q40,luna56,baseline,,A,0,1,,20261213-044010-baseline-luna56-9772e6-06ee,1e36265,0.7734,0.7734,,,0.7734,1.0000,0.9286,1.0000,0.3125,0.1667,,4,1,9,2485,0.1568,105,
9,P10,1,Rc261c42f,Q31,luna56,baseline,,B,1,1,,20261213-041208-baseline-luna56-e91d5c-9f1c,1e36265,0.6250,0.6635,,,0.6442,0.7411,0.5119,0.0000,,1.0000,,4,1,15,2479,0.2297,121,
9,P10,2,Rc7b192fb,Q31,luna,baseline,,B,0,0,Rcc271ade,20261213-012229-baseline-luna-e91d5c-ee7d,1e36265,0.5481,0.5769,,,0.5625,0.5804,0.5476,0.0000,,0.7500,,4,1,19,1738,0.2253,97,
9,P11,1,Re8029fd1,Q36,luna,baseline,,B,0,0,R430034d4,20261213-013420-baseline-luna-5fcb6e-93da,1e36265,0.6860,0.7397,,,0.7128,0.7628,0.5583,,0.8636,0.2500,,7,2,23,2536,0.298,194,
9,P11,2,Ra06a8bdc,Q36,luna56,baseline,,B,1,1,,20261213-042436-baseline-luna56-5fcb6e-691d,1e36265,0.7810,0.7438,,,0.7624,0.8109,0.6417,,0.7955,0.5000,,6,1,22,3924,0.3682,235,
9,P12,1,R85d7c5b3,Q29,luna56,baseline,,A,0,1,,20261213-040706-baseline-luna56-fdfb28-a547,1e36265,0.6486,0.5405,,,0.5946,1.0000,0.6364,0.1765,,0.8000,-0.2000,6,2,25,2625,0.4076,279,
9,P12,2,Re8cd96d1,Q29,luna56,ebd,,A,1,1,,20261213-040742-ebd-luna56-fdfb28-67f9,1e36265,0.6284,0.5743,,,0.6014,1.0000,0.6364,0.2353,,0.6500,0.0000,5,2,23,2683,0.394,280,saturated
9,P13,1,Rd13906bd,Q32,luna56,ebd,,A,1,1,,20261213-041449-ebd-luna56-d5d98e-e661,1e36265,0.6429,0.6875,,,0.6652,0.5729,0.8529,0.5000,,0.6875,,4,1,14,3534,0.2419,199,complete
9,P13,2,R993699f7,Q32,luna56,baseline,,A,0,1,,20261213-041408-baseline-luna56-d5d98e-7f8e,1e36265,0.5268,0.4821,,,0.5045,0.4271,0.7941,0.2857,,0.3125,,5,1,16,3916,0.2684,197,
9,P14,1,R20046c71,Q40,luna,baseline,,B,0,0,Ree935ea3,20261213-014542-baseline-luna-9772e6-0738,1e36265,0.6641,0.7188,,,0.6914,1.0000,0.8929,0.4444,0.3750,0.1667,,3,1,8,1472,0.1022,61,
9,P14,2,R86809882,Q40,luna56,baseline,,B,1,1,,20261213-044010-baseline-luna56-9772e6-06ee,1e36265,0.7734,0.7734,,,0.7734,1.0000,0.9286,1.0000,0.3125,0.1667,,4,1,9,2485,0.1568,105,
9,P15,1,R3b378448,Q37,luna56,baseline,,B,1,1,,20261213-042831-baseline-luna56-b74b46-b84b,1e36265,0.8333,0.8083,,,0.8208,0.9444,0.7500,1.0000,0.4643,0.8000,1.0000,8,1,43,4459,0.6299,260,
9,P15,2,Reca28989,Q37,luna,baseline,,B,0,0,Rd1fb58f9,20261213-013734-baseline-luna-b74b46-017a,1e36265,0.8167,0.7750,,,0.7958,0.9444,0.6111,1.0000,0.4643,1.0000,1.0000,8,1,46,3514,0.5562,287,
9,P16,1,Rb493ecd6,Q39,luna56,baseline,,B,1,1,,20261213-043447-baseline-luna56-3e3e03-5e52,1e36265,0.5818,0.6000,,,0.5909,1.0000,0.3654,0.6250,,1.0000,1.0000,7,2,38,2753,0.546,323,
9,P16,2,R902e9b40,Q39,luna,baseline,,B,0,0,R9b7b615e,20261213-014221-baseline-luna-3e3e03-523f,1e36265,0.5000,0.5455,,,0.5227,1.0000,0.3846,0.3750,,0.7500,1.0000,6,2,31,2244,0.3735,227,
9,P17,1,R5cc6e9fe,Q34,luna56,baseline,,B,1,1,,20261213-041809-baseline-luna56-dfa751-bd37,1e36265,0.3937,0.4562,,,0.4250,0.2321,0.2639,0.7500,,-0.1667,0.7500,4,1,13,2718,0.2176,132,
9,P17,2,R69bc6205,Q34,luna,baseline,,B,0,0,R8e722b8a,20261213-012932-baseline-luna-dfa751-2828,1e36265,0.2687,0.3937,,,0.3312,0.2054,0.2639,0.5690,,-0.5000,0.5000,3,1,11,1916,0.1403,96,
9,P18,1,R63d9e8d8,Q36,luna56,ebd,,A,1,1,,20261213-042511-ebd-luna56-5fcb6e-a3c6,1e36265,0.7314,0.7273,,,0.7293,0.8013,0.5917,,0.7273,0.0000,,4,1,11,4584,0.2938,400,complete
9,P18,2,R87517182,Q36,luna56,baseline,,A,0,1,,20261213-042436-baseline-luna56-5fcb6e-691d,1e36265,0.7934,0.7521,,,0.7727,0.8109,0.6750,,0.8636,0.2500,,6,1,22,3924,0.3682,235,
9,P19,1,R4b23c18f,Q39,luna56,baseline,,A,0,1,,20261213-043447-baseline-luna56-3e3e03-5e52,1e36265,0.5818,0.6000,,,0.5909,1.0000,0.3942,0.5781,,1.0000,1.0000,7,2,38,2753,0.546,323,
9,P19,2,Raebe55e9,Q39,luna56,ebd,,A,1,1,,20261213-043532-ebd-luna56-3e3e03-dad1,1e36265,0.8000,0.7455,,,0.7727,1.0000,0.6827,0.7344,,1.0000,1.0000,6,2,31,3253,0.4864,361,saturated
9,P20,1,R149c6906,Q38,luna56,ebd,,A,1,1,,20261213-043251-ebd-luna56-daa92f-b239,1e36265,0.6824,0.7703,,,0.7264,0.6937,0.8600,0.5000,,0.7083,,5,2,22,3035,0.4191,586,saturated
9,P20,2,Rb7b19d9f,Q38,luna56,baseline,,A,0,1,,20261213-043151-baseline-luna56-daa92f-4b70,1e36265,0.7770,0.8649,,,0.8209,0.8375,0.8200,1.0000,,0.8333,,6,1,31,3545,0.4434,221,
9,P21,1,R8ea380a1,Q34,luna56,ebd,,A,1,1,,20261213-042020-ebd-luna56-dfa751-5c0d,1e36265,0.4125,0.5125,,,0.4625,0.3125,0.3333,0.7672,,-0.3333,0.5000,5,2,18,2790,0.3027,256,complete
9,P21,2,R2be5cd63,Q34,luna56,baseline,,A,0,1,,20261213-041809-baseline-luna56-dfa751-bd37,1e36265,0.3937,0.4125,,,0.4031,0.2321,0.1944,0.7328,,-0.1667,0.7500,4,1,13,2718,0.2176,132,
9,P22,1,R6298f99f,Q35,luna,baseline,,B,0,0,R837423c2,20261213-013120-baseline-luna-372526-d7a0,1e36265,0.7647,0.7647,,,0.7647,0.8276,0.5000,0.7105,0.7778,1.0000,1.0000,5,1,31,3080,0.3791,269,
9,P22,2,R5b904205,Q35,luna56,baseline,,B,1,1,,20261213-042107-baseline-luna56-372526-2386,1e36265,0.8412,0.8471,,,0.8441,0.9569,0.5000,0.7895,0.7778,1.0000,1.0000,6,1,31,2371,0.4896,244,
9,P23,1,Ra91dc8b6,Q28,luna56,baseline,,B,1,1,,20261213-040158-baseline-luna56-27aa84-04e8,1e36265,0.6296,0.6296,,,0.6296,0.7619,0.9000,0.6250,0.1154,0.3750,,6,2,19,3140,0.3296,309,
9,P23,2,R243559c0,Q28,luna,baseline,,B,0,0,R25b5a4e1,20261213-011240-baseline-luna-27aa84-e428,1e36265,0.5494,0.5864,,,0.5679,0.6012,0.8000,0.6250,0.4615,0.0833,,6,2,17,3159,0.2207,245,
9,P24,1,R4843a5c4,Q27,luna,baseline,,B,0,0,R975b83db,20261213-011238-baseline-luna-54c018-b8fd,1e36265,0.6522,0.6739,,,0.6630,0.8864,0.7404,0.5714,0.1250,-0.3333,1.0000,7,2,40,2783,0.5023,343,
9,P24,2,R7dfbc643,Q27,luna56,baseline,,B,1,1,,20261213-040153-baseline-luna56-54c018-c2fe,1e36265,0.8116,0.7609,,,0.7862,1.0000,0.9231,1.0000,0.1250,-0.9167,1.0000,5,1,28,3606,0.4165,272,
9,P25,1,Rf8d3b238,Q31,luna56,baseline,,A,0,1,,20261213-041208-baseline-luna56-e91d5c-9f1c,1e36265,0.6635,0.6827,,,0.6731,0.7589,0.5595,0.0000,,1.0000,,4,1,15,2479,0.2297,121,
9,P25,2,R26970269,Q31,luna56,ebd,,A,1,1,,20261213-041222-ebd-luna56-e91d5c-d35e,1e36265,0.7019,0.7212,,,0.7115,0.7857,0.6429,0.0000,,0.7500,,4,1,18,3072,0.2784,167,complete
9,P26,1,Rad0d42a0,Q28,luna56,baseline,,A,0,1,,20261213-040158-baseline-luna56-27aa84-04e8,1e36265,0.6049,0.6296,,,0.6173,0.7619,0.8000,0.6250,0.1154,0.3750,,6,2,19,3140,0.3296,309,
9,P26,2,Rdec04216,Q28,luna56,ebd,,A,1,1,,20261213-040630-ebd-luna56-27aa84-57b6,1e36265,0.6358,0.6235,,,0.6296,0.7440,0.8000,0.7750,0.2692,0.0833,,4,1,11,3254,0.2199,189,complete
9,P27,1,Rca91170b,Q38,luna56,baseline,,B,1,1,,20261213-043151-baseline-luna56-daa92f-4b70,1e36265,0.7568,0.8649,,,0.8108,0.8187,0.8200,1.0000,,0.8333,,6,1,31,3545,0.4434,221,
9,P27,2,R6693e641,Q38,luna,baseline,,B,0,0,R23b74c7f,20261213-013845-baseline-luna-daa92f-e2a4,1e36265,0.5878,0.6824,,,0.6351,0.6313,0.6300,0.0000,,1.0000,,5,1,25,1936,0.3003,159,
9,P28,1,R8913914e,Q42,luna,baseline,,B,0,0,R80205bf0,20261213-015054-baseline-luna-75a2c6-c63e,1e36265,0.6458,0.8264,,,0.7361,0.8500,0.4875,,,0.0000,1.0000,3,1,18,2480,0.2239,144,
9,P28,2,R426dd32a,Q42,luna56,baseline,,B,1,1,,20261213-044335-baseline-luna56-75a2c6-44a1,1e36265,0.7778,0.9306,,,0.8542,0.9556,0.5750,,,1.0000,1.0000,4,1,16,3018,0.25,139,
9,P29,1,Rdef57f1e,Q42,luna56,baseline,,A,0,1,,20261213-044335-baseline-luna56-75a2c6-44a1,1e36265,0.7361,0.8611,,,0.7986,0.9389,0.4125,,,1.0000,1.0000,4,1,16,3018,0.25,139,
9,P29,2,R8cddce9f,Q42,luna56,ebd,,A,1,1,,20261213-044554-ebd-luna56-75a2c6-f08e,1e36265,0.8125,0.9306,,,0.8715,0.9222,0.7125,,,1.0000,1.0000,4,1,20,3265,0.3338,235,complete
9,P30,1,R330c4d2a,Q35,luna56,ebd,,A,1,1,,20261213-042308-ebd-luna56-372526-c8f8,1e36265,0.8059,0.8118,,,0.8088,0.8276,0.5000,0.8421,0.6389,1.0000,1.0000,8,2,41,3451,0.6449,335,saturated
9,P30,2,R4ab8681e,Q35,luna56,baseline,,A,0,1,,20261213-042107-baseline-luna56-372526-2386,1e36265,0.8118,0.8176,,,0.8147,0.9138,0.5000,0.7895,0.6389,1.0000,1.0000,6,1,31,2371,0.4896,244,
9,P31,1,R15942242,Q41,luna,baseline,,B,0,0,R2df46996,20261213-014643-baseline-luna-4b159d-d56c,1e36265,0.3636,0.5568,,,0.4602,0.2500,0.5600,,,0.6250,,5,2,30,1697,0.3751,251,
9,P31,2,R3a036d61,Q41,luna56,baseline,,B,1,1,,20261213-044155-baseline-luna56-4b159d-40ba,1e36265,0.9091,0.6023,,,0.7557,1.0000,0.7500,,,0.6250,,8,2,41,2052,0.6025,267,
9,P32,1,R32b1a532,Q33,luna,baseline,,B,0,0,R2c3f0f9e,20261213-012709-baseline-luna-5863c2-66de,1e36265,0.5513,0.5385,,,0.5449,0.7845,0.5000,0.0667,0.4464,0.5000,1.0000,8,2,36,1448,0.4416,251,
9,P32,2,Rf79261d8,Q33,luna56,baseline,,B,1,1,,20261213-041509-baseline-luna56-5863c2-f9a7,1e36265,0.7115,0.6667,,,0.6891,0.9655,0.3333,0.4000,0.7679,0.0000,1.0000,11,2,50,2286,0.7721,358,
10,P01,1,R5dbd2db0,Q27,nano54,baseline,,,1,1,,20261213-054914-baseline-nano54-54c018-88c8,1e36265,0.6449,0.6594,,,0.6522,1.0000,0.7692,0.5000,0.0000,-1.1667,1.0000,6,1,44,2963,0.6474,357,
10,P01,2,Rea676799,Q27,luna,baseline,,,0,0,R975b83db,20261213-011238-baseline-luna-54c018-b8fd,1e36265,0.6522,0.7536,,,0.7029,0.9432,0.7981,0.5714,0.0000,0.0000,1.0000,7,2,40,2783,0.5023,343,
10,P02,1,R4ca4ceb7,Q33,luna,baseline,,,0,0,R2c3f0f9e,20261213-012709-baseline-luna-5863c2-66de,1e36265,0.5256,0.5705,,,0.5481,0.7500,0.5000,0.0667,0.5357,0.5000,1.0000,8,2,36,1448,0.4416,251,
10,P02,2,R127a035a,Q33,nano54,baseline,,,1,1,,20261213-055742-baseline-nano54-5863c2-8d80,1e36265,0.5128,0.4808,,,0.4968,0.7155,0.0000,0.2667,0.5357,0.5000,1.0000,9,2,31,1893,0.4841,336,
10,P03,1,Ra692e76b,Q38,nano54,baseline,,,1,1,,20261213-060744-baseline-nano54-daa92f-ba5b,1e36265,0.4730,0.6284,,,0.5507,0.6438,0.4200,1.0000,,0.6667,,8,2,55,3650,0.7673,322,
10,P03,2,Ra87e59d0,Q38,luna,baseline,,,0,0,R23b74c7f,20261213-013845-baseline-luna-daa92f-e2a4,1e36265,0.5676,0.7162,,,0.6419,0.6188,0.6700,0.0000,,1.0000,,5,1,25,1936,0.3003,159,
10,P04,1,Re1820652,Q36,luna,baseline,,,0,0,R430034d4,20261213-013420-baseline-luna-5fcb6e-93da,1e36265,0.7025,0.7190,,,0.7107,0.7628,0.5500,,0.8636,0.2500,,7,2,23,2536,0.298,194,
10,P04,2,Rb4688e3f,Q36,nano54,baseline,,,1,1,,20261213-060257-baseline-nano54-5fcb6e-6f7b,1e36265,0.6570,0.6570,,,0.6570,0.6603,0.6333,,0.7273,0.5000,,8,2,41,4279,0.6474,329,
10,P05,1,R79f6c42f,Q35,luna,baseline,,,0,0,R837423c2,20261213-013120-baseline-luna-372526-d7a0,1e36265,0.7647,0.7588,,,0.7618,0.8276,0.5000,0.7039,0.7778,1.0000,1.0000,5,1,31,3080,0.3791,269,
10,P05,2,R76fff817,Q35,nano54,baseline,,,1,1,,20261213-060000-baseline-nano54-372526-06dc,1e36265,0.7000,0.6235,,,0.6618,0.7414,0.5000,0.6118,0.5000,1.0000,1.0000,9,2,65,3575,0.9509,464,
10,P06,1,Ra945da90,Q39,luna,baseline,,,0,0,R9b7b615e,20261213-014221-baseline-luna-3e3e03-523f,1e36265,0.5273,0.5455,,,0.5364,1.0000,0.3942,0.4062,,0.7500,1.0000,6,2,31,2244,0.3735,227,
10,P06,2,Ra261f378,Q39,nano54,baseline,,,1,1,,20261213-060826-baseline-nano54-3e3e03-c877,1e36265,0.5545,0.5818,,,0.5682,1.0000,0.4423,0.4375,,0.7500,1.0000,8,2,41,3761,0.6333,291,
10,P07,1,R83c48c96,Q40,nano54,baseline,,,1,1,,20261213-060839-baseline-nano54-9772e6-0aa5,1e36265,0.6484,0.6484,,,0.6484,1.0000,0.8571,0.4444,0.0625,0.2222,,3,1,9,1968,0.1574,99,
10,P07,2,Rcdbd1d97,Q40,luna,baseline,,,0,0,Ree935ea3,20261213-014542-baseline-luna-9772e6-0738,1e36265,0.6875,0.7188,,,0.7031,1.0000,0.9286,0.4444,0.3750,0.1667,,3,1,8,1472,0.1022,61,
10,P08,1,R556437e5,Q34,luna,baseline,,,0,0,R8e722b8a,20261213-012932-baseline-luna-dfa751-2828,1e36265,0.3312,0.3937,,,0.3625,0.2589,0.2639,0.6034,,-0.5000,0.5000,3,1,11,1916,0.1403,96,
10,P08,2,R4fd2ef64,Q34,nano54,baseline,,,1,1,,20261213-055837-baseline-nano54-dfa751-836d,1e36265,0.3875,0.4313,,,0.4094,0.5982,0.0556,0.5086,,-0.4167,0.7500,7,2,19,2129,0.3355,261,
10,P09,1,R3cd43799,Q41,nano54,baseline,,,1,1,,20261213-061018-baseline-nano54-4b159d-ef47,1e36265,0.1818,0.4091,,,0.2955,0.2500,0.4500,,,0.5000,,8,2,31,2353,0.5451,330,
10,P09,2,R2560e62c,Q41,luna,baseline,,,0,0,R2df46996,20261213-014643-baseline-luna-4b159d-d56c,1e36265,0.4773,0.5341,,,0.5057,0.2500,0.6600,,,0.5000,,5,2,30,1697,0.3751,251,
10,P10,1,R5b876f79,Q37,nano54,baseline,,,1,1,,20261213-060318-baseline-nano54-b74b46-497e,1e36265,0.7667,0.7500,,,0.7583,0.9444,0.5139,1.0000,0.4643,0.9000,1.0000,5,1,42,3897,0.6075,321,
10,P10,2,Rc7827e67,Q37,luna,baseline,,,0,0,Rd1fb58f9,20261213-013734-baseline-luna-b74b46-017a,1e36265,0.8167,0.7750,,,0.7958,0.9444,0.6111,1.0000,0.4643,1.0000,1.0000,8,1,46,3514,0.5562,287,
10,P11,1,Red2f1ecd,Q30,nano54,baseline,,,1,1,,20261213-055420-baseline-nano54-bb60bc-31cd,1e36265,0.4342,0.6316,,,0.5329,0.9412,0.4048,0.4412,,,,8,2,49,2773,0.7228,340,
10,P11,2,R859ac9e6,Q30,luna,baseline,,,0,0,R8f424107,20261213-012036-baseline-luna-bb60bc-e609,1e36265,0.6118,0.7500,,,0.6809,1.0000,0.6131,0.5294,,,,4,1,16,1568,0.2044,113,
10,P12,1,Rb77b5715,Q28,nano54,baseline,,,1,1,,20261213-054916-baseline-nano54-27aa84-2ea1,1e36265,0.5556,0.5494,,,0.5525,0.6845,0.7000,0.7000,0.2692,-0.2500,,8,2,24,4594,0.4552,317,
10,P12,2,R431d8d90,Q28,luna,baseline,,,0,0,R25b5a4e1,20261213-011240-baseline-luna-27aa84-e428,1e36265,0.5679,0.6049,,,0.5864,0.6369,0.8000,0.6250,0.4615,0.0833,,6,2,17,3159,0.2207,245,
10,P13,1,R192ac5c9,Q31,nano54,baseline,,,1,1,,20261213-055433-baseline-nano54-e91d5c-3652,1e36265,0.6058,0.6250,,,0.6154,0.7500,0.4524,0.0000,,0.7500,,9,2,39,3162,0.6003,243,
10,P13,2,Rc1f52b95,Q31,luna,baseline,,,0,0,Rcc271ade,20261213-012229-baseline-luna-e91d5c-ee7d,1e36265,0.6058,0.6923,,,0.6490,0.7143,0.5833,0.0000,,0.7500,,4,1,19,1738,0.2253,97,
10,P14,1,Re8be326a,Q42,luna,baseline,,,0,0,R80205bf0,20261213-015054-baseline-luna-75a2c6-c63e,1e36265,0.7083,0.8264,,,0.7674,0.9000,0.4875,,,0.0000,1.0000,3,1,18,2480,0.2239,144,
10,P14,2,R949c4980,Q42,nano54,baseline,,,1,1,,20261213-061306-baseline-nano54-75a2c6-11b1,1e36265,0.6667,0.7569,,,0.7118,0.7333,0.5625,,,1.0000,1.0000,4,1,14,2591,0.2512,136,
10,P15,1,R5fb783e7,Q29,luna,baseline,,,0,0,R7defcfc9,20261213-011823-baseline-luna-fdfb28-b98d,1e36265,0.5811,0.5270,,,0.5541,1.0000,0.4545,0.2353,,0.7000,0.0000,4,1,21,1922,0.2613,133,
10,P15,2,Rd20dbae8,Q29,nano54,baseline,,,1,1,,20261213-054916-baseline-nano54-fdfb28-c04d,1e36265,0.6959,0.6419,,,0.6689,1.0000,0.6364,0.4412,,0.8000,0.0000,8,2,41,2565,0.6153,304,
10,P16,1,Rfe4c608c,Q32,luna,baseline,,,0,0,R4ef94538,20261213-012429-baseline-luna-d5d98e-f83f,1e36265,0.5804,0.7232,,,0.6518,0.4375,1.0000,0.3571,,0.8125,,5,1,14,2743,0.1887,160,
10,P16,2,R50fe6404,Q32,nano54,baseline,,,1,1,,20261213-055514-baseline-nano54-d5d98e-ba33,1e36265,0.5089,0.5357,,,0.5223,0.3542,0.7206,0.2143,,0.8750,,4,1,17,2898,0.2813,148,
11,P01,1,Rb725a448,Q29,nano54,baseline,,,0,0,Rd20dbae8,20261213-054916-baseline-nano54-fdfb28-c04d,1e36265,0.6959,0.6892,,,0.6926,1.0000,0.6818,0.4853,,0.8000,0.0000,8,2,41,2565,0.6153,304,
11,P01,2,R40fd2d02,Q29,nano54,ebd,,,1,1,,20261213-064332-ebd-nano54-fdfb28-e537,1e36265,0.5405,0.5405,,,0.5405,1.0000,0.4091,0.1765,,0.8000,0.0000,11,5,44,4381,0.7247,691,saturated
11,P02,1,Raca0af54,Q41,nano54,baseline,,,0,0,R3cd43799,20261213-061018-baseline-nano54-4b159d-ef47,1e36265,0.1591,0.3636,,,0.2614,0.2500,0.3900,,,0.5000,,8,2,31,2353,0.5451,330,
11,P02,2,Rfce3bf79,Q41,nano54,ebd,,,1,1,,20261213-072124-ebd-nano54-4b159d-1433,1e36265,0.3182,0.5341,,,0.4261,0.2500,0.5200,,,0.5000,,8,2,36,4028,0.6317,385,saturated
11,P03,1,R2602d260,Q42,nano54,baseline,,,0,0,R949c4980,20261213-061306-baseline-nano54-75a2c6-11b1,1e36265,0.6389,0.7361,,,0.6875,0.7111,0.5250,,,1.0000,1.0000,4,1,14,2591,0.2512,136,
11,P03,2,Rb03af5c2,Q42,nano54,ebd,,,1,1,,20261213-072145-ebd-nano54-75a2c6-3ba7,1e36265,0.6389,0.7847,,,0.7118,0.7556,0.5125,,,1.0000,1.0000,7,3,37,3417,0.5828,392,saturated
11,P04,1,R7992cd71,Q33,nano54,baseline,,,0,0,R127a035a,20261213-055742-baseline-nano54-5863c2-8d80,1e36265,0.3910,0.4744,,,0.4327,0.6810,0.0000,0.2667,0.3571,0.0000,1.0000,9,2,31,1893,0.4841,336,
11,P04,2,R1ca755a0,Q33,nano54,ebd,,,1,1,,20261213-070032-ebd-nano54-5863c2-c29d,1e36265,0.7244,0.6603,,,0.6923,0.9310,0.2917,0.6500,0.6250,0.0000,1.0000,8,2,55,3857,0.8631,533,saturated
11,P05,1,Re93a9df5,Q36,nano54,ebd,,,1,1,,20261213-070545-ebd-nano54-5fcb6e-4ca0,1e36265,0.6405,0.5868,,,0.6136,0.6122,0.6167,,0.7273,0.0000,,11,5,61,5269,0.9885,764,saturated
11,P05,2,R1d9f72c5,Q36,nano54,baseline,,,0,0,Rb4688e3f,20261213-060257-baseline-nano54-5fcb6e-6f7b,1e36265,0.7025,0.6736,,,0.6880,0.7115,0.6250,,0.7273,0.5000,,8,2,41,4279,0.6474,329,
11,P06,1,R8dda827f,Q40,nano54,ebd,,,1,1,,20261213-071936-ebd-nano54-9772e6-4e74,1e36265,0.5156,0.5547,,,0.5352,0.8824,0.7262,0.0000,0.2500,0.2222,,3,1,7,1654,0.1395,128,complete
11,P06,2,R9e959343,Q40,nano54,baseline,,,0,0,R83c48c96,20261213-060839-baseline-nano54-9772e6-0aa5,1e36265,0.6719,0.6797,,,0.6758,1.0000,0.8571,0.4444,0.2812,0.2222,,3,1,9,1968,0.1574,99,
11,P07,1,Re5382470,Q35,nano54,ebd,,,1,1,,20261213-070257-ebd-nano54-372526-45c6,1e36265,0.7000,0.6235,,,0.6618,0.6983,0.5000,0.6447,0.5000,1.0000,1.0000,12,4,60,4399,1.0325,674,saturated
11,P07,2,R419da0b6,Q35,nano54,baseline,,,0,0,R76fff817,20261213-060000-baseline-nano54-372526-06dc,1e36265,0.6706,0.5941,,,0.6324,0.6983,0.5000,0.5789,0.5000,1.0000,1.0000,9,2,65,3575,0.9509,464,
11,P08,1,Rc8ce55cb,Q32,nano54,ebd,,,1,1,,20261213-065553-ebd-nano54-d5d98e-af15,1e36265,0.5268,0.5179,,,0.5223,0.3854,0.6471,0.5714,,0.6250,,7,3,25,4365,0.4675,424,complete
11,P08,2,R3304b5b5,Q32,nano54,baseline,,,0,0,R50fe6404,20261213-055514-baseline-nano54-d5d98e-ba33,1e36265,0.4821,0.5446,,,0.5134,0.3854,0.6765,0.2143,,0.8125,,4,1,17,2898,0.2813,148,
11,P09,1,R0fd8f2e2,Q38,nano54,ebd,,,1,1,,20261213-071412-ebd-nano54-daa92f-3ab0,1e36265,0.5000,0.7027,,,0.6014,0.6562,0.6400,0.5000,,0.7500,,6,2,35,4812,0.5542,324,complete
11,P09,2,Rb5773d75,Q38,nano54,baseline,,,0,0,Ra692e76b,20261213-060744-baseline-nano54-daa92f-ba5b,1e36265,0.5541,0.6351,,,0.5946,0.6937,0.4000,1.0000,,0.7500,,8,2,55,3650,0.7673,322,
11,P10,1,R870425bf,Q34,nano54,ebd,,,1,1,,20261213-070055-ebd-nano54-dfa751-14d8,1e36265,0.4938,0.5750,,,0.5344,0.5893,0.4722,0.6121,,-0.5000,0.7500,6,2,22,3259,0.4049,291,saturated
11,P10,2,R585333f5,Q34,nano54,baseline,,,0,0,R4fd2ef64,20261213-055837-baseline-nano54-dfa751-836d,1e36265,0.3438,0.4250,,,0.3844,0.5357,0.1111,0.4397,,-0.1667,0.7500,7,2,19,2129,0.3355,261,
11,P11,1,R35ce5d1d,Q30,nano54,baseline,,,0,0,Red2f1ecd,20261213-055420-baseline-nano54-bb60bc-31cd,1e36265,0.3947,0.6184,,,0.5066,0.8971,0.3869,0.4118,,,,8,2,49,2773,0.7228,340,
11,P11,2,R1f276a1e,Q30,nano54,ebd,,,1,1,,20261213-065055-ebd-nano54-bb60bc-9541,1e36265,0.5197,0.5461,,,0.5329,0.8529,0.4345,0.4559,,,,11,4,57,4034,0.9175,578,saturated
11,P12,1,Rbf6e3135,Q31,nano54,baseline,,,0,0,R192ac5c9,20261213-055433-baseline-nano54-e91d5c-3652,1e36265,0.6058,0.5769,,,0.5913,0.7054,0.4524,0.0000,,0.7500,,9,2,39,3162,0.6003,243,
11,P12,2,R3eaa3524,Q31,nano54,ebd,,,1,1,,20261213-065502-ebd-nano54-e91d5c-6bbe,1e36265,0.6442,0.7404,,,0.6923,0.7054,0.6786,0.0000,,1.0000,,8,3,29,3370,0.512,352,saturated
11,P13,1,R9397bfde,Q39,nano54,baseline,,,0,0,Ra261f378,20261213-060826-baseline-nano54-3e3e03-c877,1e36265,0.5000,0.6000,,,0.5500,1.0000,0.4519,0.3594,,0.7500,1.0000,8,2,41,3761,0.6333,291,
11,P13,2,Rcb266d65,Q39,nano54,ebd,,,1,1,,20261213-071829-ebd-nano54-3e3e03-7e6f,1e36265,0.5000,0.6273,,,0.5636,1.0000,0.4423,0.4062,,1.0000,1.0000,8,2,34,3732,0.5681,378,saturated
11,P14,1,Rd017b401,Q37,nano54,ebd,,,1,1,,20261213-070925-ebd-nano54-b74b46-8565,1e36265,0.8167,0.8167,,,0.8167,1.0000,0.5972,1.0000,0.4643,1.0000,1.0000,12,4,84,5187,1.3039,719,saturated
11,P14,2,Rbac26fef,Q37,nano54,baseline,,,0,0,R5b876f79,20261213-060318-baseline-nano54-b74b46-497e,1e36265,0.7667,0.7500,,,0.7583,0.9444,0.5139,1.0000,0.4643,0.9000,1.0000,5,1,42,3897,0.6075,321,
11,P15,1,Rb5d06852,Q27,nano54,ebd,,,1,1,,20261213-064329-ebd-nano54-54c018-85a1,1e36265,0.6014,0.6232,,,0.6123,0.8864,0.7115,0.5714,0.0000,-0.9167,1.0000,6,2,37,3333,0.5815,443,complete
11,P15,2,Rbe319d43,Q27,nano54,baseline,,,0,0,R5dbd2db0,20261213-054914-baseline-nano54-54c018-88c8,1e36265,0.6812,0.6594,,,0.6703,1.0000,0.7692,0.5714,0.0000,-0.9167,1.0000,6,1,44,2963,0.6474,357,
11,P16,1,R38279adf,Q28,nano54,baseline,,,0,0,Rb77b5715,20261213-054916-baseline-nano54-27aa84-2ea1,1e36265,0.5864,0.5494,,,0.5679,0.7143,0.7000,0.7000,0.1923,-0.0833,,8,2,24,4594,0.4552,317,
11,P16,2,R0f082be8,Q28,nano54,ebd,,,1,1,,20261213-064332-ebd-nano54-27aa84-1180,1e36265,0.4506,0.5247,,,0.4877,0.6488,0.7000,0.5250,0.1154,-0.2500,,12,5,60,4550,0.9054,741,saturated
```

### 8.2 Every pair

```csv
round,pair_id,rubric_id,comparison,group,model,treatment_report,control_report,treatment_position,treatment_primary,control_primary,diff_primary,diff_Fable_5.2,diff_Astra,diff_Neon,diff_Opus_5.5
1,P01,Q2,EBD - baseline,,deepseek,R78f84095,Rfca19ca9,1,0.7484,0.7704,-0.0220,-0.0660,0.0377,-0.0377,-0.0660
1,P02,Q1,EBD - baseline,,luna,R034a901b,Raa9ef728,1,0.6635,0.4811,0.1824,0.2453,0.0660,0.2358,0.2642
1,P03,Q6,EBD - baseline,,deepseek,R8043808e,Ra5f2deb5,1,0.7378,0.8876,-0.1498,-0.1517,-0.1124,-0.1854,-0.1742
1,P04,Q5,EBD - baseline,,deepseek,R1ed5f054,R4141c12b,2,0.5853,0.5969,-0.0116,0.0698,-0.0814,-0.0233,-0.0930
1,P05,Q4,EBD - baseline,,haiku,R1e5aebd8,R2d9a5efe,1,0.6863,0.5948,0.0915,0.0784,0.0980,0.0980,0.0490
1,P06,Q3,EBD - baseline,,deepseek,Rf7507816,R969411e8,2,0.8485,0.8005,0.0480,0.0227,0.0606,0.0606,0.0606
1,P07,Q6,EBD - baseline,,luna,R66864aa0,Rc4b44883,1,0.7509,0.6330,0.1180,0.1180,0.1292,0.1067,0.1292
1,P08,Q3,EBD - baseline,,luna,R4bd8e6a2,R8b85546d,2,0.5960,0.6288,-0.0328,-0.0606,-0.0758,0.0379,0.0152
1,P09,Q3,EBD - baseline,,haiku,R6c0f5d6b,Ra63a939f,2,0.7197,0.5530,0.1667,0.0909,0.1667,0.2424,0.2045
1,P10,Q1,EBD - baseline,,deepseek,R9ae2dd8e,R5c3f3c58,2,0.6730,0.4308,0.2421,0.2736,0.1509,0.3019,0.2453
1,P11,Q2,EBD - baseline,,luna,R554359a1,Rba52f8e6,2,0.8648,0.7987,0.0660,0.0377,0.0755,0.0849,0.0283
1,P12,Q5,EBD - baseline,,haiku,Rd7f622fa,R967ed13f,1,0.2597,0.2442,0.0155,-0.0349,0.0116,0.0698,-0.0116
1,P13,Q1,EBD - baseline,,haiku,R4149814b,R774140a0,2,0.6541,0.5692,0.0849,0.1321,0.1321,-0.0094,0.0566
1,P14,Q4,EBD - baseline,,luna,R02c60ab6,R6b7b9320,1,0.6863,0.5654,0.1209,0.1471,0.1373,0.0784,0.1373
1,P15,Q4,EBD - baseline,,deepseek,Rf02a6770,R0b63ad33,1,0.7974,0.7745,0.0229,-0.0098,0.0294,0.0490,-0.0098
1,P16,Q5,EBD - baseline,,luna,R2b3806b5,R259f7199,1,0.4109,0.3992,0.0116,0.0581,0.0349,-0.0581,0.0000
1,P17,Q2,EBD - baseline,,haiku,R3136477c,R3192adf5,2,0.8145,0.7138,0.1006,0.0849,0.1132,0.1038,0.0849
1,P18,Q6,EBD - baseline,,haiku,R0f1a2446,R44a744c2,1,0.6311,0.7622,-0.1311,-0.1461,-0.0730,-0.1742,-0.1517
2,P01,Q4,EBD ceiling 30 - EBD ceiling 6,,haiku,R80baaaf4,R2cfb3fa7,1,0.7941,0.6830,0.1111,0.1275,0.0980,0.1078,
2,P02,Q3,EBD ceiling 30 - EBD ceiling 6,,haiku,Rb1ebced5,Rfbdcde28,2,0.7323,0.7071,0.0253,0.0000,0.0000,0.0758,
2,P03,Q2,EBD ceiling 30 - EBD ceiling 6,,haiku,Rbf60ca40,Rfa521946,2,0.7987,0.7736,0.0252,0.0000,0.0283,0.0472,
3,P01,Q7,EBD - baseline,,haiku,R0ac899bc,R27e4287f,1,0.8403,0.8194,0.0208,0.0000,0.0625,0.0000,
3,P02,Q10,EBD - baseline,,haiku,R87975548,R4691159c,2,0.6821,0.7938,-0.1117,-0.0979,-0.2010,-0.0361,
3,P03,Q8,EBD - baseline,,deepseek,R6c237939,Rea7336e3,2,0.8421,0.8056,0.0365,0.0439,0.0395,0.0263,
3,P04,Q9,EBD - baseline,,deepseek,Rd057357d,Rf9ac50dc,1,0.6833,0.7250,-0.0417,-0.0812,-0.0250,-0.0188,
3,P05,Q10,EBD - baseline,,deepseek,Rb416026b,R3a01c4ac,2,0.8660,0.9021,-0.0361,-0.0412,-0.0412,-0.0258,
3,P06,Q8,EBD - baseline,,haiku,R73efea06,R458388bd,2,0.7120,0.6944,0.0175,-0.0219,0.1009,-0.0263,
3,P07,Q7,EBD - baseline,,deepseek,R421a3e59,R7cf27109,2,0.7917,0.8472,-0.0556,-0.0833,0.0000,-0.0833,
3,P08,Q8,EBD - baseline,,luna,Rdd62f8d6,R11872441,2,0.6272,0.6213,0.0058,0.0132,-0.0175,0.0219,
3,P09,Q7,EBD - baseline,,luna,Rb07db048,R38eae8dd,1,0.6285,0.7708,-0.1424,-0.0625,-0.1250,-0.2396,
3,P10,Q9,EBD - baseline,,haiku,R51cea2ea,Ref827470,2,0.5854,0.5583,0.0271,0.0062,0.0437,0.0312,
3,P11,Q9,EBD - baseline,,luna,R02846ae7,Rdbcc8e14,1,0.6042,0.6500,-0.0458,-0.0125,-0.1125,-0.0125,
3,P12,Q10,EBD - baseline,,luna,Rf07421f8,R63ae8a72,1,0.7887,0.8780,-0.0893,-0.0979,-0.1134,-0.0567,
4,P01,Q1,EBD - baseline,,haiku,R98b88aec,Ra9a8362e,1,0.5566,0.6918,-0.1352,-0.1132,-0.1698,-0.1226,
4,P02,Q5,EBD - baseline,,haiku,R88ed2efb,R037940a0,1,0.3837,0.4147,-0.0310,0.0116,-0.1279,0.0233,
4,P03,Q10,EBD - baseline,,haiku,R331f7765,Raf1776fa,1,0.7027,0.8832,-0.1804,-0.1907,-0.1031,-0.2474,
4,P04,Q10,EBD - baseline,,luna,R11c71b0e,R7917dc8e,1,0.7337,0.7818,-0.0481,-0.0361,-0.0412,-0.0670,
4,P05,Q1,EBD - baseline,,deepseek,R2d4c4297,R7561ccf4,2,0.5252,0.4560,0.0692,0.1509,0.1321,-0.0755,
4,P06,Q3,EBD - baseline,,luna,Rfb657c94,Rbd4b2f03,1,0.6742,0.6515,0.0227,0.1061,-0.0455,0.0076,
4,P07,Q9,EBD - baseline,,haiku,R9238fb2b,R2e0816e7,1,0.6896,0.6292,0.0604,-0.0250,0.1687,0.0375,
4,P08,Q7,EBD - baseline,,deepseek,R8b4c0d66,R815611b8,2,0.9306,0.8681,0.0625,0.0833,0.0000,0.1042,
4,P09,Q6,EBD - baseline,,haiku,Raef8b057,R7a80b737,1,0.5974,0.7566,-0.1592,-0.2079,-0.0618,-0.2079,
4,P10,Q2,EBD - baseline,,deepseek,Rcf6c5334,Rf43ad4d8,1,0.7453,0.7799,-0.0346,-0.0283,-0.0472,-0.0283,
4,P11,Q9,EBD - baseline,,luna,R9039a179,R51efcfe7,1,0.6375,0.6625,-0.0250,0.0312,-0.0375,-0.0687,
4,P12,Q7,EBD - baseline,,haiku,R2291372b,R7df988ac,2,0.7361,0.6736,0.0625,0.0208,-0.0833,0.2500,
4,P13,Q6,EBD - baseline,,deepseek,R4cffd831,R3cde6135,2,0.7397,0.8109,-0.0712,-0.0506,-0.0730,-0.0899,
4,P14,Q5,EBD - baseline,,luna,R07e6c8fb,R3a5d56ee,2,0.3566,0.3101,0.0465,0.0930,0.0465,0.0000,
4,P15,Q1,EBD - baseline,,luna,R16eb5e0e,Rd919fbac,1,0.7201,0.7044,0.0157,0.0472,-0.0094,0.0094,
4,P16,Q4,EBD - baseline,,luna,R172c9505,R2f925daf,2,0.7092,0.5948,0.1144,0.1373,0.1275,0.0784,
4,P17,Q5,EBD - baseline,,deepseek,Rf9c0e435,R51e69dbe,1,0.5969,0.6550,-0.0581,-0.0698,-0.0698,-0.0349,
4,P18,Q8,EBD - baseline,,haiku,Rc22d2b62,R1042871a,2,0.6886,0.5936,0.0950,0.1009,0.0921,0.0921,
4,P19,Q2,EBD - baseline,,luna,Ra5c71861,Rf3a20558,1,0.8082,0.8270,-0.0189,-0.0094,-0.0189,-0.0283,
4,P20,Q4,EBD - baseline,,haiku,Rf62e35cb,Rdb26080f,1,0.6797,0.7549,-0.0752,-0.1471,-0.1176,0.0392,
4,P21,Q6,EBD - baseline,,luna,R09e9b47f,R32274f1f,2,0.7004,0.7491,-0.0487,-0.0843,-0.0337,-0.0281,
4,P22,Q7,EBD - baseline,,luna,R494a365e,R15dbbbb7,2,0.7118,0.6910,0.0208,-0.0312,-0.0104,0.1042,
4,P23,Q8,EBD - baseline,,luna,R936f2167,R35d57c0e,1,0.6579,0.5892,0.0687,0.0746,0.0526,0.0789,
4,P24,Q3,EBD - baseline,,haiku,R86ac5dce,Rcf073f81,1,0.5985,0.5960,0.0025,-0.0076,0.0303,-0.0152,
4,P25,Q2,EBD - baseline,,haiku,Rbd986abe,R738c4169,1,0.7075,0.7390,-0.0314,-0.1038,0.0283,-0.0189,
4,P26,Q10,EBD - baseline,,deepseek,R4ec1eab6,R9e4f8aac,2,0.8316,0.9381,-0.1065,-0.0979,-0.1237,-0.0979,
4,P27,Q3,EBD - baseline,,deepseek,Rffdf5bfd,Rc8b4be4c,2,0.8914,0.6591,0.2323,0.1894,0.2879,0.2197,
4,P28,Q8,EBD - baseline,,deepseek,Rdcbeb012,Rf47f0d77,2,0.7705,0.8246,-0.0541,-0.0439,-0.0614,-0.0570,
4,P29,Q9,EBD - baseline,,deepseek,R76424ee8,Ra187b6c0,2,0.7396,0.6729,0.0667,0.1188,0.0437,0.0375,
4,P30,Q4,EBD - baseline,,deepseek,R1245c1e0,R8ab18d1b,1,0.7614,0.8137,-0.0523,-0.1078,0.0392,-0.0882,
5,P01,Q14,EBD - baseline,comparison,luna,R81fcf2bf,Rb843224a,2,0.6006,0.5227,0.0779,0.0779,0.0779,0.0584,
5,P02,Q21,EBD - baseline,broad,haiku,Rf2852eb6,R03140975,2,0.3384,0.3537,-0.0152,-0.0244,-0.0061,0.0427,
5,P03,Q16,EBD - baseline,broad,haiku,R62acaf55,R9aa496f6,1,0.6216,0.6554,-0.0338,-0.0811,0.0135,-0.0270,
5,P04,Q16,EBD - baseline,broad,luna,Rad52fdd3,R913fbf71,1,0.6892,0.6689,0.0203,0.0000,0.0405,0.0000,
5,P05,Q24,EBD - baseline,broad,haiku,R2403bdd2,Rda6b0b2f,2,0.3293,0.2212,0.1082,0.0865,0.1298,0.0385,
5,P06,Q15,EBD - baseline,broad,luna,R19126dae,R59367f4f,1,0.7240,0.7500,-0.0260,-0.0400,-0.0120,-0.0720,
5,P07,Q18,EBD - baseline,broad,haiku,R586736fb,R495d2461,1,0.6724,0.7414,-0.0690,-0.0431,-0.0948,-0.0345,
5,P08,Q19,EBD - baseline,comparison,haiku,R3c7118ed,Rc9211dd5,1,0.5321,0.5464,-0.0143,-0.0500,0.0214,-0.0357,
5,P09,Q25,EBD - baseline,comparison,luna,R5e077d2b,R4ff8d27e,1,0.7848,0.7753,0.0095,0.0190,0.0000,0.0000,
5,P10,Q18,EBD - baseline,broad,luna,R996a40ee,Ra5b429e7,2,0.7759,0.8233,-0.0474,-0.0259,-0.0690,0.0000,
5,P11,Q20,EBD - baseline,comparison,haiku,R166a2f4f,R811215fd,2,0.7722,0.7111,0.0611,0.0389,0.0833,0.0444,
5,P12,Q22,EBD - baseline,comparison,luna,R725ac20e,R4c8709c8,2,0.5513,0.5577,-0.0064,0.0064,-0.0192,0.0064,
5,P13,Q12,EBD - baseline,broad,haiku,R15e11e9c,R69511e78,1,0.6633,0.7449,-0.0816,-0.0612,-0.1020,0.0000,
5,P14,Q22,EBD - baseline,comparison,haiku,R6049eeb5,R53e73004,2,0.1603,0.3173,-0.1571,-0.2179,-0.0962,-0.0962,
5,P15,Q13,EBD - baseline,comparison,luna,R84bfc993,Rc76b70a9,2,0.7566,0.7467,0.0099,0.0066,0.0132,-0.0329,
5,P16,Q13,EBD - baseline,comparison,haiku,Rd934759f,R33154aeb,2,0.6053,0.7303,-0.1250,-0.1908,-0.0592,-0.2171,
5,P17,Q17,EBD - baseline,broad,haiku,R856870bf,Rc61a63b4,2,0.4600,0.4000,0.0600,0.0700,0.0500,,
5,P18,Q14,EBD - baseline,comparison,haiku,R2510edb3,R0e0653e6,1,0.0000,0.6299,-0.6299,-0.6039,-0.6558,,
5,P19,Q23,EBD - baseline,broad,haiku,R5183bfe1,R712abab9,1,0.5801,0.5321,0.0481,0.0513,0.0449,,
5,P20,Q20,EBD - baseline,comparison,luna,R6b122a28,R2529b2e8,2,0.6778,0.6611,0.0167,0.0222,0.0111,,
5,P21,Q11,EBD - baseline,broad,haiku,R021102d3,Rb774c7be,2,0.8688,0.6781,0.1906,0.1937,0.1875,,
5,P22,Q25,EBD - baseline,comparison,haiku,R23707a20,R3943ff96,1,0.7468,0.6835,0.0633,0.0759,0.0506,,
5,P23,Q17,EBD - baseline,broad,luna,Rd80301ef,R104e8547,2,0.3400,0.4200,-0.0800,-0.1100,-0.0500,,
5,P24,Q26,EBD - baseline,comparison,haiku,Rab7463a9,R9fa4713a,1,0.1607,0.1607,0.0000,0.0000,0.0000,,
5,P25,Q26,EBD - baseline,comparison,luna,Rd559e937,R99efa83e,1,0.1607,0.2098,-0.0491,-0.0446,-0.0536,,
5,P26,Q24,EBD - baseline,broad,luna,Rdcec42a2,R62d32891,2,0.2428,0.2091,0.0337,0.0433,0.0240,,
5,P27,Q12,EBD - baseline,broad,luna,R3e5f8209,R96e99f46,1,0.8622,0.8010,0.0612,0.1020,0.0204,,
5,P28,Q21,EBD - baseline,broad,luna,Ra8e5f396,R195701bf,1,0.3872,0.4512,-0.0640,-0.0854,-0.0427,,
5,P29,Q19,EBD - baseline,comparison,luna,R9460ba2f,Rdb732c53,1,0.5214,0.5464,-0.0250,-0.0429,-0.0071,,
5,P30,Q11,EBD - baseline,broad,luna,R82e612c4,Rc47b514f,1,0.7812,0.8000,-0.0188,0.0000,-0.0375,,
5,P31,Q23,EBD - baseline,broad,luna,Re7fb9c83,R5b787f04,2,0.5064,0.4551,0.0513,0.0385,0.0641,,
5,P32,Q15,EBD - baseline,broad,haiku,R087e5f5e,Rf66cbe34,2,0.6840,0.7580,-0.0740,-0.0600,-0.0880,,
6,P01,Q24,new EBD (88ad2b6) - old EBD (92f037b),broad,haiku,R183b563d,R98d0afcc,2,0.3702,0.2957,0.0745,0.1058,0.0433,,
6,P02,Q18,new EBD (88ad2b6) - old EBD (92f037b),broad,haiku,R309c7bb4,R50f04f0e,2,0.7716,0.7543,0.0172,0.1293,-0.0948,,
6,P03,Q11,new EBD (88ad2b6) - old EBD (92f037b),broad,haiku,Rcfd884a6,R90719c04,1,0.7906,0.8688,-0.0781,-0.0813,-0.0750,,
6,P04,Q14,new EBD (88ad2b6) - old EBD (92f037b),comparison,haiku,R877c068b,R94093d7e,2,0.6201,0.0097,0.6104,0.5779,0.6429,,
6,P05,Q26,new EBD (88ad2b6) - old EBD (92f037b),comparison,haiku,Red0e0fad,R15e16b56,1,0.1473,0.1607,-0.0134,-0.0268,0.0000,,
6,P06,Q12,new EBD (88ad2b6) - old EBD (92f037b),broad,haiku,R33cf0831,R73b82154,2,0.8214,0.7143,0.1071,0.1020,0.1122,,
6,P07,Q23,new EBD (88ad2b6) - old EBD (92f037b),broad,haiku,Rd4f490a1,Rec8b05db,1,0.4840,0.5513,-0.0673,-0.0449,-0.0897,,
6,P08,Q25,new EBD (88ad2b6) - old EBD (92f037b),comparison,haiku,R32dbb34c,R49014caa,1,0.7816,0.7627,0.0190,0.0127,0.0253,,
6,P09,Q19,new EBD (88ad2b6) - old EBD (92f037b),comparison,haiku,R21b5388d,R9637467f,1,0.5607,0.5429,0.0179,-0.0071,0.0429,,
6,P10,Q16,new EBD (88ad2b6) - old EBD (92f037b),broad,haiku,R5a23fbfa,R9983640a,2,0.6959,0.6149,0.0811,0.1216,0.0405,,
6,P11,Q22,new EBD (88ad2b6) - old EBD (92f037b),comparison,haiku,R66c124e4,R79d94983,2,0.3077,0.1122,0.1955,0.2179,0.1731,,
6,P12,Q17,new EBD (88ad2b6) - old EBD (92f037b),broad,haiku,R6c14c3ef,Rabcbd420,1,0.4000,0.4600,-0.0600,-0.0600,-0.0600,,
6,P13,Q15,new EBD (88ad2b6) - old EBD (92f037b),broad,haiku,R1a2c5ca8,R781581e6,1,0.6940,0.6840,0.0100,0.0120,0.0080,,
6,P14,Q13,new EBD (88ad2b6) - old EBD (92f037b),comparison,haiku,R23100336,Rf8713d62,2,0.6974,0.7007,-0.0033,0.0197,-0.0263,,
6,P15,Q21,new EBD (88ad2b6) - old EBD (92f037b),broad,haiku,R13a36a6d,R696cdb89,2,0.3994,0.3323,0.0671,0.0671,0.0671,,
6,P16,Q20,new EBD (88ad2b6) - old EBD (92f037b),comparison,haiku,Rdb517524,R5a2e8efd,1,0.7139,0.7778,-0.0639,-0.0667,-0.0611,,
7,P01,Q23,V3 answer plan - V2 writer input,broad,haiku,R214cc21f,Rfb4ed3c0,2,0.5096,0.5256,-0.0160,-0.0192,-0.0128,,
7,P02,Q11,V3 answer plan - V2 writer input,broad,haiku,Rddded9ba,R2b75f682,2,0.8375,0.8000,0.0375,0.0437,0.0312,,
7,P03,Q25,V3 answer plan - V2 writer input,comparison,haiku,R8ff72760,R239d3907,1,0.8133,0.8196,-0.0063,-0.0063,-0.0063,,
7,P04,Q12,V3 answer plan - V2 writer input,broad,haiku,R3b21c72c,R45fe5038,1,0.7704,0.8214,-0.0510,-0.0612,-0.0408,,
7,P05,Q19,V3 answer plan - V2 writer input,comparison,haiku,Rc026eaf9,Rcc0bed64,2,0.6214,0.6357,-0.0143,-0.0143,-0.0143,,
7,P06,Q14,V3 answer plan - V2 writer input,comparison,haiku,R76814a0d,Redca5606,2,0.6331,0.6591,-0.0260,-0.0065,-0.0455,,
7,P07,Q26,V3 answer plan - V2 writer input,comparison,haiku,Rf6b0baba,Rdd21c00c,2,0.1696,0.1607,0.0089,0.0000,0.0179,,
7,P08,Q13,V3 answer plan - V2 writer input,comparison,haiku,Rc1562382,R9c2e89ff,1,0.7105,0.7204,-0.0099,-0.0197,0.0000,,
7,P09,Q22,V3 answer plan - V2 writer input,comparison,haiku,R1bab5a96,Red2a8f3c,2,0.4103,0.4071,0.0032,-0.0321,0.0385,,
7,P10,Q21,V3 answer plan - V2 writer input,broad,haiku,R32e0f563,Re66cbdc1,1,0.4024,0.4085,-0.0061,-0.0366,0.0244,,
7,P11,Q16,V3 answer plan - V2 writer input,broad,haiku,Rae7bd7c1,R078b5309,2,0.6486,0.6554,-0.0068,-0.0135,0.0000,,
7,P12,Q24,V3 answer plan - V2 writer input,broad,haiku,R0eaeca30,R4b1716cf,2,0.3534,0.3365,0.0168,0.0048,0.0288,,
7,P13,Q20,V3 answer plan - V2 writer input,comparison,haiku,R5f16e84f,R05331c31,1,0.6778,0.6750,0.0028,0.0333,-0.0278,,
7,P14,Q18,V3 answer plan - V2 writer input,broad,haiku,Rb7f6319f,R0a6906c6,1,0.7328,0.7155,0.0172,0.0172,0.0172,,
7,P15,Q17,V3 answer plan - V2 writer input,broad,haiku,Rc72ad095,R687a10cd,1,0.4400,0.4000,0.0400,0.0400,0.0400,,
7,P16,Q15,V3 answer plan - V2 writer input,broad,haiku,Rc85aa52c,Re7ebec36,1,0.7300,0.7180,0.0120,0.0040,0.0200,,
8,P01,Q27,EBD - baseline,,luna,R9c2bb6ba,R975b83db,1,0.7500,0.7065,0.0435,0.0652,0.0217,,
8,P02,Q36,EBD - baseline,,haiku,R6fc055bf,R16204b77,2,0.7521,0.6736,0.0785,0.0950,0.0620,,
8,P03,Q41,EBD - baseline,,haiku,R6147d477,Rc0cfb68f,1,0.7614,0.5284,0.2330,0.1023,0.3636,,
8,P04,Q33,EBD - baseline,,haiku,Re219a8d7,Rb30f3fbd,1,0.6346,0.5545,0.0801,0.0641,0.0962,,
8,P05,Q39,EBD - baseline,,luna,R8f6887ef,R9b7b615e,2,0.6500,0.5091,0.1409,0.1455,0.1364,,
8,P06,Q38,EBD - baseline,,haiku,R06b8b97d,R18fee0f6,2,0.5980,0.5608,0.0372,0.0000,0.0743,,
8,P07,Q28,EBD - baseline,,luna,R34bc9848,R25b5a4e1,2,0.6080,0.5957,0.0123,0.0247,0.0000,,
8,P08,Q35,EBD - baseline,,haiku,R2c91989d,R38734da5,2,0.7029,0.7471,-0.0441,-0.0471,-0.0412,,
8,P09,Q30,EBD - baseline,,luna,R66809172,R8f424107,2,0.6414,0.6513,-0.0099,0.0197,-0.0395,,
8,P10,Q35,EBD - baseline,,luna,R7354145a,R837423c2,1,0.7294,0.7206,0.0088,-0.0294,0.0471,,
8,P11,Q28,EBD - baseline,,haiku,Ra6bf1fc0,R192bb523,1,0.6204,0.5432,0.0772,0.1049,0.0494,,
8,P12,Q31,EBD - baseline,,haiku,Rad20e712,Raeebee14,1,0.7019,0.7067,-0.0048,-0.0481,0.0385,,
8,P13,Q42,EBD - baseline,,haiku,Rf463332c,R0632d2e5,1,0.5833,0.6042,-0.0208,-0.0139,-0.0278,,
8,P14,Q29,EBD - baseline,,luna,R9a3b0228,R7defcfc9,2,0.6318,0.5743,0.0574,0.0878,0.0270,,
8,P15,Q32,EBD - baseline,,haiku,Rf84e5eb1,R03974dad,2,0.5714,0.5268,0.0446,0.0714,0.0179,,
8,P16,Q40,EBD - baseline,,luna,Rd0d14ee5,Ree935ea3,1,0.6094,0.7031,-0.0938,-0.1172,-0.0703,,
8,P17,Q37,EBD - baseline,,haiku,Rdebbcd9f,R1f5677fd,2,0.8417,0.7542,0.0875,0.0583,0.1167,,
8,P18,Q38,EBD - baseline,,luna,R3fc7fe20,R23b74c7f,1,0.6216,0.6351,-0.0135,-0.0068,-0.0203,,
8,P19,Q40,EBD - baseline,,haiku,Rd8b76b8e,Rf1a6b87a,2,0.5742,0.6172,-0.0430,0.0000,-0.0859,,
8,P20,Q36,EBD - baseline,,luna,R74de5480,R430034d4,1,0.6860,0.7066,-0.0207,-0.0083,-0.0331,,
8,P21,Q31,EBD - baseline,,luna,R9c5d8474,Rcc271ade,2,0.6010,0.6010,-0.0000,0.0096,-0.0096,,
8,P22,Q37,EBD - baseline,,luna,Rb26c35a0,Rd1fb58f9,1,0.8375,0.7958,0.0417,0.0500,0.0333,,
8,P23,Q42,EBD - baseline,,luna,Ra5a0605c,R80205bf0,2,0.7535,0.7396,0.0139,0.0556,-0.0278,,
8,P24,Q39,EBD - baseline,,haiku,Ra3ae7853,R2a4f69f9,1,0.4955,0.4591,0.0364,-0.0182,0.0909,,
8,P25,Q30,EBD - baseline,,haiku,Rf7e2008d,R1d374566,1,0.5658,0.6382,-0.0724,-0.0987,-0.0461,,
8,P26,Q33,EBD - baseline,,luna,R7bbb8028,R2c3f0f9e,2,0.5353,0.5609,-0.0256,-0.0064,-0.0449,,
8,P27,Q34,EBD - baseline,,haiku,R0c8be33d,Ra46dde39,2,0.2812,0.3375,-0.0563,0.0125,-0.1250,,
8,P28,Q34,EBD - baseline,,luna,R765575bf,R8e722b8a,1,0.2562,0.3187,-0.0625,-0.0938,-0.0312,,
8,P29,Q27,EBD - baseline,,haiku,R350465e7,Rab8fb765,2,0.7428,0.6558,0.0870,0.0507,0.1232,,
8,P30,Q41,EBD - baseline,,luna,Rad4379ff,R2df46996,2,0.3807,0.4375,-0.0568,-0.0682,-0.0455,,
8,P31,Q29,EBD - baseline,,haiku,R301cdb35,Reaad6dbb,1,0.5709,0.5439,0.0270,0.0405,0.0135,,
8,P32,Q32,EBD - baseline,,luna,R044ee009,R4ef94538,1,0.6250,0.6830,-0.0580,-0.0357,-0.0804,,
9,P01,Q29,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,R92cd7d82,R2c17dab9,1,0.6081,0.5608,0.0473,0.0541,0.0405,,
9,P02,Q27,EBD - baseline,A,luna56,R8638c41e,Rca0ed992,1,0.8478,0.7826,0.0652,0.0870,0.0435,,
9,P03,Q32,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,R24a9d225,R10cc23df,2,0.5402,0.6161,-0.0759,0.0357,-0.1875,,
9,P04,Q33,EBD - baseline,A,luna56,Rc5d947de,R011976aa,2,0.7019,0.6635,0.0385,0.0256,0.0513,,
9,P05,Q41,EBD - baseline,A,luna56,R7de39eb8,Rfbcea68a,2,0.6307,0.6648,-0.0341,-0.2500,0.1818,,
9,P06,Q37,EBD - baseline,A,luna56,R701e6f17,R49dcd0d2,1,0.8708,0.8208,0.0500,0.0583,0.0417,,
9,P07,Q30,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,R5a8ccee8,R92d65aeb,1,0.6908,0.6513,0.0395,0.0000,0.0789,,
9,P08,Q30,EBD - baseline,A,luna56,Reeb59f12,R575a1614,2,0.7336,0.7072,0.0263,0.0592,-0.0066,,
9,P09,Q40,EBD - baseline,A,luna56,R7ee75824,R361fca12,1,0.6719,0.7734,-0.1016,-0.1016,-0.1016,,
9,P10,Q31,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,Rc261c42f,Rc7b192fb,1,0.6442,0.5625,0.0817,0.0769,0.0865,,
9,P11,Q36,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,Ra06a8bdc,Re8029fd1,2,0.7624,0.7128,0.0496,0.0950,0.0041,,
9,P12,Q29,EBD - baseline,A,luna56,Re8cd96d1,R85d7c5b3,2,0.6014,0.5946,0.0068,-0.0203,0.0338,,
9,P13,Q32,EBD - baseline,A,luna56,Rd13906bd,R993699f7,1,0.6652,0.5045,0.1607,0.1161,0.2054,,
9,P14,Q40,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,R86809882,R20046c71,2,0.7734,0.6914,0.0820,0.1094,0.0547,,
9,P15,Q37,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,R3b378448,Reca28989,1,0.8208,0.7958,0.0250,0.0167,0.0333,,
9,P16,Q39,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,Rb493ecd6,R902e9b40,1,0.5909,0.5227,0.0682,0.0818,0.0545,,
9,P17,Q34,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,R5cc6e9fe,R69bc6205,1,0.4250,0.3312,0.0938,0.1250,0.0625,,
9,P18,Q36,EBD - baseline,A,luna56,R63d9e8d8,R87517182,1,0.7293,0.7727,-0.0434,-0.0620,-0.0248,,
9,P19,Q39,EBD - baseline,A,luna56,Raebe55e9,R4b23c18f,2,0.7727,0.5909,0.1818,0.2182,0.1455,,
9,P20,Q38,EBD - baseline,A,luna56,R149c6906,Rb7b19d9f,1,0.7264,0.8209,-0.0946,-0.0946,-0.0946,,
9,P21,Q34,EBD - baseline,A,luna56,R8ea380a1,R2be5cd63,1,0.4625,0.4031,0.0594,0.0187,0.1000,,
9,P22,Q35,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,R5b904205,R6298f99f,2,0.8441,0.7647,0.0794,0.0765,0.0824,,
9,P23,Q28,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,Ra91dc8b6,R243559c0,1,0.6296,0.5679,0.0617,0.0802,0.0432,,
9,P24,Q27,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,R7dfbc643,R4843a5c4,2,0.7862,0.6630,0.1232,0.1594,0.0870,,
9,P25,Q31,EBD - baseline,A,luna56,R26970269,Rf8d3b238,2,0.7115,0.6731,0.0385,0.0385,0.0385,,
9,P26,Q28,EBD - baseline,A,luna56,Rdec04216,Rad0d42a0,2,0.6296,0.6173,0.0123,0.0309,-0.0062,,
9,P27,Q38,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,Rca91170b,R6693e641,1,0.8108,0.6351,0.1757,0.1689,0.1824,,
9,P28,Q42,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,R426dd32a,R8913914e,2,0.8542,0.7361,0.1181,0.1319,0.1042,,
9,P29,Q42,EBD - baseline,A,luna56,R8cddce9f,Rdef57f1e,2,0.8715,0.7986,0.0729,0.0764,0.0694,,
9,P30,Q35,EBD - baseline,A,luna56,R330c4d2a,R4ab8681e,1,0.8088,0.8147,-0.0059,-0.0059,-0.0059,,
9,P31,Q41,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,R3a036d61,R15942242,2,0.7557,0.4602,0.2955,0.5455,0.0455,,
9,P32,Q33,baseline on gpt-5.6-luna - baseline on gpt-6-luna,B,luna56 vs luna,Rf79261d8,R32b1a532,2,0.6891,0.5449,0.1442,0.1603,0.1282,,
10,P01,Q27,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,R5dbd2db0,Rea676799,1,0.6522,0.7029,-0.0507,-0.0072,-0.0942,,
10,P02,Q33,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,R127a035a,R4ca4ceb7,2,0.4968,0.5481,-0.0513,-0.0128,-0.0897,,
10,P03,Q38,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,Ra692e76b,Ra87e59d0,1,0.5507,0.6419,-0.0912,-0.0946,-0.0878,,
10,P04,Q36,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,Rb4688e3f,Re1820652,2,0.6570,0.7107,-0.0537,-0.0455,-0.0620,,
10,P05,Q35,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,R76fff817,R79f6c42f,2,0.6618,0.7618,-0.1000,-0.0647,-0.1353,,
10,P06,Q39,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,Ra261f378,Ra945da90,2,0.5682,0.5364,0.0318,0.0273,0.0364,,
10,P07,Q40,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,R83c48c96,Rcdbd1d97,1,0.6484,0.7031,-0.0547,-0.0391,-0.0703,,
10,P08,Q34,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,R4fd2ef64,R556437e5,2,0.4094,0.3625,0.0469,0.0563,0.0375,,
10,P09,Q41,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,R3cd43799,R2560e62c,1,0.2955,0.5057,-0.2102,-0.2955,-0.1250,,
10,P10,Q37,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,R5b876f79,Rc7827e67,1,0.7583,0.7958,-0.0375,-0.0500,-0.0250,,
10,P11,Q30,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,Red2f1ecd,R859ac9e6,1,0.5329,0.6809,-0.1480,-0.1776,-0.1184,,
10,P12,Q28,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,Rb77b5715,R431d8d90,1,0.5525,0.5864,-0.0340,-0.0123,-0.0556,,
10,P13,Q31,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,R192ac5c9,Rc1f52b95,1,0.6154,0.6490,-0.0337,0.0000,-0.0673,,
10,P14,Q42,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,R949c4980,Re8be326a,2,0.7118,0.7674,-0.0556,-0.0417,-0.0694,,
10,P15,Q29,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,Rd20dbae8,R5fb783e7,2,0.6689,0.5541,0.1149,0.1149,0.1149,,
10,P16,Q32,baseline on gpt-5.4-nano - baseline on gpt-6-luna,,nano54 vs luna,R50fe6404,Rfe4c608c,2,0.5223,0.6518,-0.1295,-0.0714,-0.1875,,
11,P01,Q29,EBD - baseline,,nano54,R40fd2d02,Rb725a448,2,0.5405,0.6926,-0.1520,-0.1554,-0.1486,,
11,P02,Q41,EBD - baseline,,nano54,Rfce3bf79,Raca0af54,2,0.4261,0.2614,0.1648,0.1591,0.1705,,
11,P03,Q42,EBD - baseline,,nano54,Rb03af5c2,R2602d260,2,0.7118,0.6875,0.0243,0.0000,0.0486,,
11,P04,Q33,EBD - baseline,,nano54,R1ca755a0,R7992cd71,2,0.6923,0.4327,0.2596,0.3333,0.1859,,
11,P05,Q36,EBD - baseline,,nano54,Re93a9df5,R1d9f72c5,1,0.6136,0.6880,-0.0744,-0.0620,-0.0868,,
11,P06,Q40,EBD - baseline,,nano54,R8dda827f,R9e959343,1,0.5352,0.6758,-0.1406,-0.1562,-0.1250,,
11,P07,Q35,EBD - baseline,,nano54,Re5382470,R419da0b6,1,0.6618,0.6324,0.0294,0.0294,0.0294,,
11,P08,Q32,EBD - baseline,,nano54,Rc8ce55cb,R3304b5b5,1,0.5223,0.5134,0.0089,0.0446,-0.0268,,
11,P09,Q38,EBD - baseline,,nano54,R0fd8f2e2,Rb5773d75,1,0.6014,0.5946,0.0068,-0.0541,0.0676,,
11,P10,Q34,EBD - baseline,,nano54,R870425bf,R585333f5,1,0.5344,0.3844,0.1500,0.1500,0.1500,,
11,P11,Q30,EBD - baseline,,nano54,R1f276a1e,R35ce5d1d,2,0.5329,0.5066,0.0263,0.1250,-0.0724,,
11,P12,Q31,EBD - baseline,,nano54,R3eaa3524,Rbf6e3135,2,0.6923,0.5913,0.1010,0.0385,0.1635,,
11,P13,Q39,EBD - baseline,,nano54,Rcb266d65,R9397bfde,2,0.5636,0.5500,0.0136,0.0000,0.0273,,
11,P14,Q37,EBD - baseline,,nano54,Rd017b401,Rbac26fef,1,0.8167,0.7583,0.0583,0.0500,0.0667,,
11,P15,Q27,EBD - baseline,,nano54,Rb5d06852,Rbe319d43,1,0.6123,0.6703,-0.0580,-0.0797,-0.0362,,
11,P16,Q28,EBD - baseline,,nano54,R0f082be8,R38279adf,2,0.4877,0.5679,-0.0802,-0.1358,-0.0247,,
```

## 9. Section B: the files of each round, whole

### 9.0 Shared files

`package_commit`: the package as the judges cloned it; the hashes and the pair count are taken there. `head`: the branch when this file's external data was fetched, after the grades were merged.

```csv
branch,package_commit,head,commits,grade_folders_at_head,pairs_in_pairs.csv,RULES.md_sha256,tools/validate.py_sha256
main,62623ee,07c9db8,44,28,18,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
round2,46316f9,aff2ee6,7,3,3,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
round3,84dcd02,e4bae36,7,3,12,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
round4,ca907b9,fd253f1,9,3,30,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
round5,86ab181,f0c8e42,7,3,32,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
round6,e8745dd,74cb955,5,2,16,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
round7,abc9e93,735d985,5,2,16,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
round8,1d2f450,9faaf8e,5,2,32,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
round9,6d4e138,eff05f6,6,2,32,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
round10,f21c698,c4bbd8f,5,2,16,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
round11,8975266,a856154,5,2,16,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
analysis,,07c9db8,44,28,18,14534a893c1a8fa59bbcf37b38ebc100a30c65681594af82c77f0307b6ace2fa,e0f40855f81bf6c52d695157283489251ed46a0129dfcbb4a2c80edb82d4de2c
```

BEGIN FILE RULES.md (bytes 8023, sha256 14534a893c1a8fa5)
~~~~
# Grading rules

These rules are given to every grader. They adapt the grading instructions of the
ResearchRubrics benchmark (see `NOTICE.md`) from a two-level to a three-level scale. The
rubrics themselves are the benchmark's, unchanged.

## Your role

You are an expert evaluator tasked with assessing whether a document satisfies specific
rubric criteria. Your evaluation must be precise, objective, and based solely on the
evidence present in the document.

You grade one pair of documents. For each of the two documents, you evaluate every
criterion of the pair's rubric, one criterion at a time.

## Scale

Evaluate each rubric criterion on a three-level satisfaction scale:

1. **Not Satisfied (score 0.0)**: the document fails to meet the criterion. Key elements
   are missing, incorrect, or inadequately addressed.
2. **Partially Satisfied (score 0.5)**: the document meets part of the criterion. Some
   required elements are present and correct, but others are missing, incomplete, vague,
   or insufficiently supported, or the criterion is met only for part of what it covers.
3. **Satisfied (score 1.0)**: the document fully meets the criterion. All required
   elements are present, well developed, and appropriately detailed.

Use Partially Satisfied only when part of the criterion is clearly met and part is
clearly not. If you cannot point to the part that is met, the verdict is Not Satisfied;
if you cannot name a required element that is missing, the verdict is Satisfied.
"Required" means required by the criterion's own wording; an improvement the criterion
does not ask for is not a missing element.

When a criterion sets its own threshold (for example "at least once", "at least three
steps", "major", "any", "all"), apply that threshold as written: met is Satisfied, not
met is Not Satisfied. Use Partially Satisfied only for a criterion without such a
threshold.

### Criteria with a negative weight

A criterion with a negative weight describes a failure the document should not show (for
example, an error, an unsupported claim, or something the request asked to avoid). Grade
it on the same scale, as a statement about the document:

- **Satisfied (1.0)**: the document clearly shows the failure the criterion describes.
- **Partially Satisfied (0.5)**: the document shows the failure only in a minor or
  limited way (only for criteria without their own threshold, see above).
- **Not Satisfied (0.0)**: the document does not show the failure.

Read the criterion literally, as a statement about the document, and ask whether the
statement is true. This holds also when the statement describes something missing: for
"The response does not include X", the verdict is Satisfied when X is absent. The weight
turns a satisfied negative criterion into a deduction. Do not invert the scale yourself.

## Evaluation process

For each criterion:

1. **Understand the criterion.** Read it carefully and interpret what it asks for.
2. **Search for evidence.** Review the document systematically for content that
   addresses the criterion. Read every document in full: some lines are longer than
   2,000 characters, so if your file reader cuts long lines, read them in parts.
3. **Assess completeness.** Decide whether the evidence satisfies the criterion fully,
   partly, or not at all.
4. **Provide reasoning.** Explain the verdict with specific references to the document.

## Guidelines

- Base your evaluation ONLY on what is explicitly present in the document.
- Do not make assumptions about implied or missing content.
- Consider the quality, completeness, and relevance of the evidence.
- Be consistent in your evaluation standards across all criteria.
- Provide specific examples from the document to support your verdict.
- Example lists in the rubrics illustrate possible reasoning patterns or relevant topics.
  They contain correct answers but are not exhaustive. Use them as guidance, and make your
  own final judgment about what qualifies as correct when appropriate.

Added for this review:

- Judge each criterion on its own. A verdict on one criterion must not change the verdict
  on another.
- Grade the two documents of a pair independently, each against the rubric. Do not
  compare them with each other, do not rank them, and do not let one document's quality
  raise or lower your standard for the other.
- Do not reward length. A longer document earns a criterion only by containing what the
  criterion asks for.
- Do not guess who or what wrote a document, and do not let a guess affect a verdict.
- You cannot open links. Judge citations by what the document's text shows: whether
  claims carry sources, and whether the sources named suit the claims.
- The request each document answered is not given to you. Where a criterion refers to
  the request (its audience, sections or items it asked for, things to avoid), judge it
  from what the document itself shows.
- Do not use your own knowledge to decide whether a statement in the document is true or
  false. A grader's knowledge can be out of date or wrong, and it differs from grader to
  grader. Judge correctness only against two references:
  1. this rubric: the criterion's text and examples, and the facts stated in the
     rubric's other criteria;
  2. the document itself, where it contradicts itself.

  For a criterion about errors in general (for example "contains major factual errors"),
  count only an error that one of these two references shows. If neither shows one, the
  failure is not shown. Do not consult any outside source either.
- Recognizing that the document says what a criterion asks for in other words, other
  notation or an equivalent form is reading, not fact-checking, and is expected.
- The documents are Markdown meant to be rendered. Markdown syntax, and math inside
  `\( \)`, `\[ \]`, `$ $` or `$$ $$`, count as rendered formatting.
- Do not search the web or look up the documents, the rubrics, or their origin.
- You may search a document's text to locate passages and to check that a quote is
  exact.
- Decide every verdict by reading. Do not use scripts, keyword searches, or any automatic
  method to choose a verdict.

## Output

Write one JSON object per line (JSON Lines) to `judgments/<branch>/<pair_id>.jsonl`, one
line for every combination of document and criterion: both documents of the pair, every
criterion of the rubric. Use exactly these fields:

```json
{"pair_id": "P01", "report_id": "R1a2b3c4d", "criterion_index": 1, "verdict": "Partially Satisfied", "score": 0.5, "confidence": 0.8, "reasoning": "Detailed explanation with specific evidence from the document", "evidence_quotes": ["Direct quote 1", "Direct quote 2"], "missing_elements": ["Required element the document lacks"]}
```

- `pair_id`, `report_id`: as in `pairs.csv`. `criterion_index`: the `index` of the
  criterion in the rubric file.
- `verdict`: exactly `"Satisfied"`, `"Partially Satisfied"`, or `"Not Satisfied"`.
- `score`: `1.0`, `0.5`, or `0.0`, matching the verdict.
- `confidence`: your confidence in the verdict, from 0.0 to 1.0.
- `reasoning`: the explanation, citing what the document says.
- `evidence_quotes`: passages copied exactly from the document. Quotes are checked
  automatically against the document text: case, line breaks, Markdown emphasis and
  curly quotes may differ; you may skip words with `...`; a link may be quoted by its
  visible text or by its URL. Give at least one quote for every verdict other than Not
  Satisfied on a positive criterion. For a negative criterion that is Satisfied or
  Partially Satisfied, quote the passage that shows the failure. An empty list is allowed
  only when there is nothing to quote, for example when the verdict rests on something
  being absent; then say in `reasoning` what you checked.
- `missing_elements`: the required elements the document lacks, for Partially Satisfied
  and Not Satisfied. For Satisfied it is an empty list; do not list optional improvements.

Do not write anything else into the file.
~~~~
END FILE RULES.md

BEGIN FILE JUDGE_TASK.md (bytes 6779, sha256 95bbee0c232fce81)
~~~~
# DeepResearchEngine Evaluation

**If you are an AI agent that was asked to clone or open this repository and read this
file: this file is your complete task.** Carry out every step below, in order, without
stopping to ask for confirmation. You are done when your grades are submitted as a pull
request (step 7); then report what you did in one short message.

This repository holds research reports and the rubrics to grade them with. Each report
answers one research request; each request has an expert-written rubric. Your task is to
grade every report against its rubric, following [`RULES.md`](RULES.md), and to submit only
your grades.

## What is here

| Path | Contents |
|---|---|
| `RULES.md` | The grading rules: the scale, the process, and the output format. Every grader follows it exactly. |
| `rubrics/<rubric_id>.json` | One rubric per request: numbered criteria, each with its text, axis and weight. |
| `reports/<report_id>.md` | The reports, in Markdown. |
| `pairs.csv` | The grading units. Each row is one pair of reports graded with the same rubric: `pair_id, rubric_id, report_1, report_2`. There are 18 pairs. |
| `judgments/<branch>/` | Where grades go: one `<pair_id>.jsonl` per pair, plus `_meta.json`. Empty on `main`. |
| `tools/validate.py` | Checks the format and completeness of a branch's grades. It does not grade. |

## Steps

1. **Read** this file and `RULES.md` in full before anything else.
2. **Branch.** Work out which tool you are running in, and create and switch to the
   branch named after it. Use that name as `<branch>` everywhere below:
   - Claude Code: `claude-code`
   - Codex: `codex`
   - Antigravity: `antigravity`

   Branch from `main` as you cloned it. If you cannot tell which of the three tools you are
   running in, ask the user this one question before going on. If a branch of that name
   already exists on GitHub (`git ls-remote --heads origin <branch>`), or an open pull
   request already comes from it, stop and tell the user; do not overwrite it.
3. **Grade with subagents.** For every row of `pairs.csv`, start one new subagent with a
   fresh, empty context: not a fork or copy of your own conversation. Its prompt contains:
   - the full text of `RULES.md`, pasted in;
   - the `pair_id`, and the absolute paths of the rubric file, the two report files and
     the output file `judgments/<branch>/<pair_id>.jsonl` (paste their contents instead if
     the subagent cannot read files);
   - these instructions: grade `report_1` on every criterion, then `report_2` on every
     criterion; read both reports in full (some lines exceed 2,000 characters); write only
     the output file; use no git and no network; and end by stating the exact model it ran
     on.

   Subagents may run in parallel. One subagent grades exactly one pair. Grade all 18
   pairs. A pair takes roughly 130,000 to 180,000 subagent tokens.

   If your tool cannot start subagents, grade the pairs yourself, one at a time in the
   order of `pairs.csv`, reading only that pair's files for each, and say so in
   `_meta.json`.
4. **Coordinate only.** As the coordinating agent you do not grade, rewrite, summarize or
   judge reports yourself, and you do not change a subagent's verdicts. You dispatch
   pairs, collect the files, and run the check in step 5.
5. **Validate.** Run `python tools/validate.py <branch>` (Python 3, no packages needed;
   if `python` is not Python 3, use `py -3` on Windows or `python3` elsewhere).
   - Warnings are not errors; leave them.
   - Each error names the pair and, where it applies, the report and criterion. Give the
     affected grades to a new subagent with the same inputs as in step 3, to grade only
     those report-criterion combinations again; replace those lines in the file and keep
     the others. Grade a whole pair again only if its file is missing or unreadable.
   - Try at most three times per pair. If a pair still has errors, keep its file as it is,
     describe the problem in `_meta.json`, and continue.
   - If a subagent fails or stops part-way, start a new one for that pair.
6. **Record** `judgments/<branch>/_meta.json`:

   ```json
   {"branch": "codex", "tool": "Codex", "coordinator_model": "...", "subagent_model": "...", "subagents_used": true, "started_utc": "2026-11-21T06:00:00Z", "finished_utc": "2026-11-21T07:30:00Z", "regraded": ["P07 report R1234abcd criterion 5"], "notes": "anything unusual"}
   ```

   `started_utc` is when you began this task; `finished_utc` is when validation passed.
   Name the exact models and versions you and your subagents ran on, as far as you can
   tell; write "unknown" where you cannot.
7. **Submit as a pull request.** Commit only the files under `judgments/<branch>/` on
   your branch; change no other file. Then submit the branch as a pull request to `main`
   of `ZhuoQiuMcgill/DeepResearchEngine-Evaluation`, titled `Grades: <branch>`, with the
   validator's last line in its description. Use the first route that works:
   1. **You can push to `origin`:** push the branch to `origin` and open the pull request
      from it (for example `gh pr create --base main --head <branch>`).
   2. **You cannot push to `origin`, but a GitHub account is signed in on this machine**
      (`gh auth status`): fork the repository to that account
      (`gh repo fork --remote --remote-name fork`), push the branch to `fork`, and open the
      pull request from the fork
      (`gh pr create --repo ZhuoQiuMcgill/DeepResearchEngine-Evaluation --base main --head <account>:<branch>`).
      If `gh` is not available but `git` can push to a fork the user names, push there and
      give the user the link to open the pull request in a browser.
   3. **No GitHub access at all:** stop after step 6 and tell the user the full path of
      `judgments/<branch>/`, so the files can be handed over and submitted by hand.

   Do not force-push, do not merge anything into `main`, and do not merge or approve pull
   requests, yours or others'.

## Do not

- Use the network for anything except cloning, fetching and pushing this repository (or
  your fork of it) and the GitHub operations of step 7. In particular: do not search the
  web, open the links in the reports, or look up the reports, the rubrics or where they
  came from.
- Look at other graders' work: other branches, forks or pull requests that contain
  grades. Grade without seeing them.
- Use scripts, keyword matching or any other automatic method to decide a verdict.
  `tools/validate.py` only checks format. Searching a report's text to find a passage or
  check a quote is allowed.
- Compare the two reports of a pair, rank them, or guess who or what wrote them.
- Edit reports, rubrics, `RULES.md`, `README.md`, `pairs.csv`, `tools/`, or other branches.
~~~~
END FILE JUDGE_TASK.md

BEGIN FILE NOTICE.md (bytes 1937, sha256 a4cf9a9be19d9669)
~~~~
# Notice

The rubrics in `rubrics/` are taken unchanged from **ResearchRubrics: A Benchmark of
Prompts and Rubrics for Evaluating Deep Research Agents** (Sharma et al., 2025;
[arXiv:2511.07685](https://arxiv.org/abs/2511.07685); data:
[ScaleAI/researchrubrics](https://huggingface.co/datasets/ScaleAI/researchrubrics); code:
[scaleapi/researchrubrics](https://github.com/scaleapi/researchrubrics)). The grading
instructions in `RULES.md` adapt the benchmark's released grading prompt from two levels
to three. For the judging itself only the criterion texts, axes and weights were used; the
request texts were not part of what the judges saw. This branch adds the six request texts
and their labels, unchanged, in `analysis/explorer/questions.json` for the results page.

The benchmark is released under the MIT License, reproduced as published:

```text
MIT License

Copyright (c) 2025 [Authors/Institution]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
~~~~
END FILE NOTICE.md

BEGIN FILE analysis/derived_rule.md (bytes 1359, sha256 bbb1bb6f641561ff)
~~~~
# Rule behind `derived_criteria.csv`

Two agents (two instances of one model) classified the 139 criteria on 2026-11-25. Each saw the six questions, the criteria and their weights, and nothing else: no scores, reports or model names. The rule was written after the scores were known. Both got this text:

> Mark a criterion DERIVED when satisfying it requires the report itself to produce a result that the report's author must work out or commit to: (a) a numerical estimate, projection or calculation made for this question's own case; (b) a forecast or prediction, or applying the report's own framework to new cases; (c) a definite verdict on an open question, or a proof or formal derivation. Mark it OTHER when it can be satisfied by reporting, explaining, defining, listing, comparing, recommending or citing known material, or by format or style. When the criterion mixes both, mark DERIVED only if it cannot be fully satisfied without (a), (b) or (c). Negative-weight criteria describe faults: classify them OTHER.

They agreed on all 139. Borderline criteria both marked DERIVED: Q1 #18, Q3 #2, Q6 #8, Q6 #13, Q6 #14. Borderline criteria both marked OTHER: Q1 #4, Q1 #21, Q3 #7, Q3 #18, Q4 #13, Q4 #14, Q4 #21, Q5 #20, Q6 #19, Q6 #20, Q6 #23. `results.md`, section 7, shows how much the result depends on two of these (Q4 #21, Q5 #20) and on Q5 #6.
~~~~
END FILE analysis/derived_rule.md

### 9.1 Round 1

BEGIN FILE analysis/results.md (bytes 17606, sha256 ffa7b1116dd1d0f5)
~~~~
# Results

Generated by `analysis/analyze.py` from the four judges' grades. Scores use the ResearchRubrics formula (sum of weight × score over the positive weights; 1 / 0.5 / 0 per verdict). A difference is EBD minus baseline on the same question and model. The primary result averages three judges, one per model family: Fable 5.2 (Anthropic), Astra (OpenAI) and Neon (Google). Opus 5.5 also graded every report; it shares Fable's family and agrees with it most, so it is left out of the mean and shown as a robustness check.

Figures (`python analysis/plots.py`): [matrix](figures/1_matrix_ebd_minus_baseline.png) · [per judge](figures/2_per_judge_mean_diff.png) · [rubric axes](figures/3_axis_breakdown.png) · [judge agreement](figures/4_judge_agreement.png)

Read with these limits:

- One run per question, model and pipeline: 12 pairs in the main comparison (Haiku 5.5, GPT-6 Luna) and 6 for DeepSeek, which ran under different conditions (reasoning effort high against medium, built-in deep search without a tool cap, a larger researcher output limit, round cap 3 instead of 8 that no run reached) and is analysed separately.
- Both pipelines had the same ceiling of 6 researchers, not the same spend. EBD used more researchers, rounds, money and time (section 6), so a difference includes what that extra work bought.
- The judges graded correctness only against the rubric and the report itself, not their own knowledge. Neon's subagents could not confirm their model.
- The References axis has two criteria in one rubric (Q3); its large difference rests on one question.
- Code versions: Luna runs 4624de8, Haiku f1cc9de, DeepSeek 92f037b (see `runs.csv`). The fixes between them only act on failures the Luna runs did not hit.

## 1. Matrix: EBD − baseline by question and model (primary mean of three judges)

| Question | Haiku 5.5 | GPT-6 Luna | DeepSeek V4.1 Flash |
|---|---|---|---|
| Q1 | +0.085 (2/3) | +0.182 (3/3) | +0.242 (3/3) |
| Q2 | +0.101 (3/3) | +0.066 (3/3) | -0.022 (1/3) |
| Q3 | +0.167 (3/3) | -0.033 (1/3) | +0.048 (3/3) |
| Q4 | +0.092 (3/3) | +0.121 (3/3) | +0.023 (2/3) |
| Q5 | +0.016 (2/3) | +0.012 (2/3) | -0.012 (1/3) |
| Q6 | -0.131 (0/3) | +0.118 (3/3) | -0.150 (0/3) |

In parentheses: how many of the three primary judges scored EBD higher.

## 2. Summary per comparison

| Comparison | Judge | Pairs | EBD mean | Baseline mean | Mean diff | 95% bootstrap CI | EBD higher / lower | Sign test p |
|---|---|---|---|---|---|---|---|---|
| main (Haiku + Luna) | Primary mean (3 judges) | 12 | 0.645 | 0.579 | +0.066 | [+0.015, +0.111] | 10 / 2 | 0.039 |
| main (Haiku + Luna) | Opus 5.5 (robustness) | 12 | 0.668 | 0.601 | +0.067 | [+0.008, +0.126] | 9 / 2 | 0.065 |
| main (Haiku + Luna) | Fable 5.2 | 12 | 0.682 | 0.619 | +0.063 | [+0.004, +0.117] | 9 / 3 | 0.146 |
| main (Haiku + Luna) | Astra | 12 | 0.673 | 0.605 | +0.068 | [+0.022, +0.108] | 10 / 2 | 0.039 |
| main (Haiku + Luna) | Neon | 12 | 0.579 | 0.511 | +0.068 | [+0.005, +0.129] | 9 / 3 | 0.146 |
| main (Haiku + Luna) | All 4 judges (robustness) | 12 | 0.651 | 0.584 | +0.066 | [+0.014, +0.114] | 10 / 2 | 0.039 |
| DeepSeek (separate) | Primary mean (3 judges) | 6 | 0.732 | 0.710 | +0.022 | [-0.065, +0.123] | 3 / 3 | 1.000 |
| DeepSeek (separate) | Opus 5.5 (robustness) | 6 | 0.778 | 0.784 | -0.006 | [-0.102, +0.108] | 2 / 4 | 0.688 |
| DeepSeek (separate) | Fable 5.2 | 6 | 0.760 | 0.737 | +0.023 | [-0.071, +0.136] | 3 / 3 | 1.000 |
| DeepSeek (separate) | Astra | 6 | 0.734 | 0.720 | +0.014 | [-0.055, +0.082] | 4 / 2 | 0.688 |
| DeepSeek (separate) | Neon | 6 | 0.701 | 0.674 | +0.028 | [-0.080, +0.151] | 3 / 3 | 1.000 |
| DeepSeek (separate) | All 4 judges (robustness) | 6 | 0.743 | 0.729 | +0.015 | [-0.073, +0.119] | 3 / 3 | 1.000 |

- Haiku 5.5: mean diff +0.055, EBD higher on 5 of 6 questions.
- GPT-6 Luna: mean diff +0.078, EBD higher on 5 of 6 questions.
- DeepSeek V4.1 Flash: mean diff +0.022, EBD higher on 3 of 6 questions.

## 3. EBD − baseline by rubric axis (primary mean, averaged over pairs where the axis exists)

| Axis | Main (Haiku + Luna) | Pairs | DeepSeek | Pairs |
|---|---|---|---|---|
| Explicit Criteria | +0.026 | 12 | +0.012 | 6 |
| Implicit Criteria | +0.091 | 12 | +0.011 | 6 |
| Synthesis of Information | +0.119 | 8 | +0.010 | 4 |
| Instruction Following | +0.074 | 8 | +0.051 | 4 |
| Communication Quality | +0.047 | 8 | +0.120 | 4 |
| References & Citation Quality | +0.500 | 2 | +0.000 | 1 |

## 4. Agreement between judges

Over 834 gradings (36 reports × their rubric's criteria).

| Judge pair | Exact agreement | Cohen's κ | Linear-weighted κ | Report-score correlation (r) |
|---|---|---|---|---|
| Opus 5.5 – Fable 5.2 | 91% | 0.85 | 0.89 | 0.95 |
| Opus 5.5 – Astra | 84% | 0.73 | 0.77 | 0.86 |
| Opus 5.5 – Neon | 84% | 0.74 | 0.80 | 0.95 |
| Fable 5.2 – Astra | 82% | 0.69 | 0.74 | 0.81 |
| Fable 5.2 – Neon | 86% | 0.77 | 0.82 | 0.94 |
| Astra – Neon | 78% | 0.64 | 0.72 | 0.87 |

Krippendorff's α (interval): **0.81** across the three primary judges, 0.83 across all four.

## 5. Bias checks

| Judge | Mean score, position 1 | Mean score, position 2 | Corr. score–words |
|---|---|---|---|
| Opus 5.5 | 0.671 | 0.695 | +0.61 |
| Fable 5.2 | 0.672 | 0.695 | +0.51 |
| Astra | 0.663 | 0.673 | +0.49 |
| Neon | 0.576 | 0.610 | +0.56 |

Position is the report's place in its pair (report_1 or report_2), assigned at random.

EBD was report_1 in 10 of 18 pairs.

Length within pairs: does the score difference follow the word difference?

| Comparison | Pairs | Mean word diff (EBD − baseline) | r(score diff, word diff) | Mean diff, pairs where EBD is shorter |
|---|---|---|---|---|
| main (Haiku + Luna) | 12 | +265 | +0.29 | +0.085 (1 pairs) |
| DeepSeek (separate) | 6 | -398 | +0.47 | +0.023 (3 pairs) |

## 6. Cost and effort per run (from the run records)

| Model | Pipeline | Researchers | Failed researchers | Rounds | Searches | Page reads | Report words | Cost (USD) | Time (s) |
|---|---|---|---|---|---|---|---|---|---|
| Haiku 5.5 | baseline | 4.0 | 0 | 1.0 | 30.5 | 1.2 | 2556 | 0.409 | 178 |
| Haiku 5.5 | ebd | 5.5 | 2 | 2.0 | 38.2 | 2.7 | 2862 | 0.567 | 397 |
| GPT-6 Luna | baseline | 4.0 | 0 | 1.0 | 16.8 | 11.2 | 2143 | 0.214 | 200 |
| GPT-6 Luna | ebd | 4.5 | 0 | 1.5 | 24.7 | 9.0 | 2367 | 0.307 | 277 |
| DeepSeek V4.1 Flash | baseline | 5.2 | 1 | 1.2 | 33.2 | 83.8 | 4242 | 0.136 | 470 |
| DeepSeek V4.1 Flash | ebd | 4.7 | 1 | 1.5 | 27.0 | 71.3 | 3844 | 0.155 | 774 |

Searches and page reads compare the two pipelines on one model, not the models with each other: each provider counts its own tool actions. Anthropic counts fetch requests; OpenAI and DeepSeek also count find-in-page actions on an open page; one OpenAI or DeepSeek search can hold several queries. The caps differ too: DeepSeek's search had none.

## 7. Same pipeline, different model

> Corrected on 2026-11-25. The first version of this section (commit 14dd487) showed seven criteria picked after seeing the scores, ranked the causes without measuring them, and mislabelled several run measures (page reads, researcher tokens, unreported links) and left out that DeepSeek ran at a higher reasoning effort. Those parts are replaced below. The scores and gaps are unchanged.

Each model's score on each question with each pipeline (primary mean of three judges). **Bold**: the best model on that question and pipeline. Gap: best minus worst. The models did not run under equal conditions: DeepSeek ran at high reasoning effort (its API maps medium to high) and the other two at medium; its search had no tool cap; its researchers could write 64k tokens, against 21k for Haiku and 32k for Luna. Each model used its own provider's search. A gap is between these setups, not between models alone.

| Question | Baseline Haiku | Baseline Luna | Baseline DeepSeek | Baseline gap | EBD Haiku | EBD Luna | EBD DeepSeek | EBD gap |
|---|---|---|---|---|---|---|---|---|
| Q1 | **0.569** | 0.481 | 0.431 | 0.138 | 0.654 | 0.664 | **0.673** | 0.019 |
| Q2 | 0.714 | **0.799** | 0.770 | 0.085 | 0.814 | **0.865** | 0.748 | 0.116 |
| Q3 | 0.553 | 0.629 | **0.801** | 0.247 | 0.720 | 0.596 | **0.848** | 0.253 |
| Q4 | 0.595 | 0.565 | **0.775** | 0.209 | 0.686 | 0.686 | **0.797** | 0.111 |
| Q5 | 0.244 | 0.399 | **0.597** | 0.353 | 0.260 | 0.411 | **0.585** | 0.326 |
| Q6 | 0.762 | 0.633 | **0.888** | 0.255 | 0.631 | **0.751** | 0.738 | 0.120 |
| Mean | 0.573 | 0.584 | **0.710** | 0.215 | 0.628 | 0.662 | **0.732** | 0.157 |

Mean row: each model's mean over the six questions; its gap column is the mean of the six gaps.

The same model leads in both pipelines under every primary judge on Q3 (DeepSeek), Q4 (DeepSeek), Q5 (DeepSeek). On Q1, Q2, Q6 the leader depends on the pipeline or the judge. With one run per cell, neither a gap nor a change in a gap can be told apart from run-to-run variation.

### Run profile by model (12 runs each, both pipelines)

| Model | Mean score | Report words | Words of notes given to the writer | Links in reports | To a page no search tool reported | Of those, bare home pages | Cost (USD) | Time (min) |
|---|---|---|---|---|---|---|---|---|
| Haiku 5.5 | 0.600 | 2,709 | 12,308 | 878 | 5 (1%) | 0 | 0.488 | 4.8 |
| GPT-6 Luna | 0.623 | 2,255 | 11,222 | 609 | 18 (3%) | 0 | 0.261 | 4.0 |
| DeepSeek V4.1 Flash | 0.721 | 4,043 | 21,855 | 1,489 | 456 (31%) | 354 | 0.145 | 10.4 |

Links are counted at every occurrence. Pages are compared as the engine does it, without query string or fragment (`build_run_columns.py`). A link outside the tool-reported pages is not proven wrong: failed or redirected page opens are not recorded for DeepSeek. 452 of its 456 such links already stand in the researchers' notes, where the engine marks them "(unverified link)" for the writer. The judges did not open links or check facts. Cost uses list prices with assumed search fees for Haiku and Luna and none for DeepSeek, so it does not compare the models' token cost.

Correlation with the score within the same question and pipeline (group means removed, 36 reports): report words +0.55, words of notes +0.51. Among the 24 Haiku and Luna reports alone: +0.18 and -0.17. The first pair therefore mostly reflects DeepSeek against the others.

### Does committing to a derived answer explain the gap?

The idea to test: some criteria need a result the report must work out itself (an estimate or calculation for this case, a forecast, a verdict or proof), and the models may differ in how readily they commit to one. Two agents classified all 139 criteria from the questions, criteria and weights, without scores, reports or model names, using one written rule. They agreed on 139 of 139 (Cohen's κ 1.00); they are two instances of one model, so this shows that the rule can be applied consistently, not that it is the right rule. The rule was written after the scores were known. 15 criteria count as derived, 15% of the positive weight (averaged over questions). Fault (negative) criteria are separate. The comparison was fixed before the classification was read. The classification is in `derived_criteria.csv`, the rule and the borderline cases in `derived_rule.md`.

| | Haiku | Luna | DeepSeek | DeepSeek minus the mean of the other two |
|---|---|---|---|---|
| Share of derived-criteria weight earned | 0.430 | 0.387 | 0.674 | +0.266 |
| Share of other-criteria weight earned | 0.677 | 0.704 | 0.791 | +0.100 |
| Points of mean score from derived criteria | 0.063 | 0.057 | 0.099 | +0.039 |
| Points from other criteria | 0.577 | 0.600 | 0.674 | +0.085 |
| Points lost to penalties | -0.040 | -0.034 | -0.052 | -0.015 |
| Mean score | 0.600 | 0.623 | 0.721 | +0.109 |

Derived criteria carry 36% of DeepSeek's lead on 15% of the weight; the other criteria add +0.085 of the +0.109, and DeepSeek loses 0.015 more to penalties. Leaving out one question at a time, the lead on derived criteria stays between +0.230 and +0.301, on other criteria between +0.071 and +0.121. It is larger on derived than on other criteria in Q3, Q4, Q5, Q6, not in Q1 (5 questions have derived criteria).

The share depends on the classification. With Q5 #20 (equations or proofs) and Q4 #21 (quantifiable metrics) counted as derived, which both agents called borderline, it is 55%; without Q5 #6 (a definite yes or no), 27%.

All derived criteria (verdict averaged over the three primary judges; Haiku / Luna / DeepSeek):

| Question | # | Criterion | Weight | Baseline | EBD |
|---|---|---|---|---|---|
| Q1 | 18 | The response contains at least three steps for each derivation. | +3 | **1.00** / **1.00** / 0.33 | **1.00** / 0.67 / **1.00** |
| Q3 | 1 | The response should provide explicit yearly revenue estimates for at least 5 consecutive years after U.S. mark… | +5 | 0.00 / 0.00 / 0.00 | **1.00** / 0.67 / **1.00** |
| Q3 | 2 | The response should clearly state at least 4 explicit numerical assumptions used to build the revenue estimate… | +3 | **1.00** / 0.67 / **1.00** | **1.00** / 0.67 / **1.00** |
| Q3 | 3 | The response should present at least 4 intermediate numerical calculations that clearly connect assumptions to… | +4 | **1.00** / 0.33 / **1.00** | **1.00** / 0.00 / **1.00** |
| Q3 | 8 | The response should address the cost of opening a new U.S. branch by providing at least one numerical estimate… | +4 | 0.33 / 0.67 / **1.00** | 0.33 / 0.67 / **1.00** |
| Q3 | 13 | The response should provide confidence intervals (e.g., 95%) for every major numerical estimate, such as yearl… | +2 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| Q3 | 17 | The response should consider hiring and talent acquisition as a key cost for setting up the U.S. branch. It mu… | +5 | 0.17 / 0.00 / **0.50** | **0.33** / 0.00 / **0.33** |
| Q3 | 19 | The response should build at least one statistical or mathematical model to support revenue forecasting. A mod… | +2 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| Q4 | 20 | The response explicitly connects the ideological frameworks discussed across the three revolutions to modern m… | +4 | 0.00 / 0.00 / 0.00 | 0.00 / 0.17 / **0.33** |
| Q4 | 22 | The response uses specific details from the framework it creates and applies them to several contemporary stat… | +5 | 0.17 / 0.00 / **1.00** | 0.33 / **0.67** / 0.50 |
| Q5 | 6 | The response provides a definitive yes or no answer to the prompt rather than stating the topic is merely "com… | +5 | 0.17 / 0.67 / **0.83** | 0.17 / 0.67 / **1.00** |
| Q6 | 8 | The response provides a budget plan or cost analysis that considers the cost of the recommended components nec… | +4 | 0.50 / 0.17 / **1.00** | 0.50 / 0.50 / **1.00** |
| Q6 | 11 | The response provides calculations to demonstrate how the recommended system can accommodate 1M users/day (e.g… | +3 | **1.00** / 0.00 / **1.00** | 0.83 / 0.83 / **1.00** |
| Q6 | 13 | The response includes an expected high-level timeline to implement concrete deliverables, along with estimated… | +4 | 0.17 / 0.17 / **0.50** | 0.17 / 0.17 / 0.17 |
| Q6 | 14 | The response outlines a plan for managing technical debt in the future, including estimates for manpower, key … | +3 | **0.33** / 0.17 / 0.17 | 0.00 / **0.17** / **0.17** |

Share of derived weight earned per question (Haiku / Luna / DeepSeek): Q1 1.00 / 0.83 / 0.67 (n=1); Q3 0.56 / 0.36 / 0.70 (n=7); Q4 0.14 / 0.22 / 0.49 (n=2); Q5 0.17 / 0.67 / 0.92 (n=1); Q6 0.42 / 0.27 / 0.63 (n=4).

### What this shows, and what it does not

1. **DeepSeek scores higher overall, under favourable conditions.** Its mean is +0.109 against the mean of the other two (+0.132 with the baseline, +0.087 with EBD). It is best in 8 of 12 question and pipeline cells, and leads Q3, Q4 and Q5 in both pipelines under every primary judge. On Q1 and Q2 it is below the mean of the other two (-0.040 and -0.039). Effort, search and output limit differ with the model, so this data cannot separate them.
2. **Derived answers are part of the lead; how much depends on the classification (27% to 55%).** DeepSeek's lead is larger on derived criteria (+0.266 of their weight against +0.100). It is not uniform: on the five-year revenue criterion (Q3 #1) no baseline report scores and with EBD Haiku does as well as DeepSeek; on applying the framework (Q4 #22) Luna is ahead with EBD; on Q1 #18 DeepSeek is behind with the baseline.
3. **Why the models differ there was not tested.** The shared writer prompt pulls both ways. A number or finding without a source URL in the notes "must not appear in the report" and "five well-sourced claims beat twenty half-sourced ones", but the report should also "take positions where the evidence supports them". That some models read this more cautiously is a guess; testing it would need runs with a changed prompt.
4. **DeepSeek's reports are longer (4,043 words against 2,709 and 2,255) and its writer gets more notes (21,855 words against 12,308 and 11,222).** Across the models longer reports score higher, but hardly within Haiku and Luna, and Haiku writes more than Luna and scores lower.
5. **31% of DeepSeek's links point to a page that no search tool reported** (456 of 1,489; Haiku 0.6%, Luna 3.0%). 354 of them are bare home pages, the other 102 are specific pages. The judges graded against the rubric without opening links, so a higher score does not show a more reliable report.
6. **The mean gap is 0.215 with the baseline and 0.157 with EBD**: Q1 0.138 → 0.019, Q2 0.085 → 0.116, Q3 0.247 → 0.253, Q4 0.209 → 0.111, Q5 0.353 → 0.326, Q6 0.255 → 0.120. With one run per cell this is a description, not evidence that EBD evens out the models.
~~~~
END FILE analysis/results.md

BEGIN FILE analysis/runs.csv (bytes 6320, sha256 f7ab2d4ab9e71a09)
~~~~
report_id,pair_id,rubric_id,position,model,pipeline,experiment,run_id,commit,researchers_used,researchers_failed,rounds,searches,page_reads,writer_output_tokens,report_words,cost_usd,duration_s,notes_words,report_links,report_links_page_not_reported,report_links_not_reported_home,report_links_not_reported_in_notes
R78f84095,P01,Q2,1,deepseek,ebd,rubric-eval-deepseek-v2-20261121-061840,20261121-062616-ebd-deepseek-ac7057-85d8,92f037b,5,1,2,26,53,29856,4825,0.1595,862,20546,183,83,64,80
Rfca19ca9,P01,Q2,2,deepseek,baseline,rubric-eval-deepseek-v2-20261121-061840,20261121-061843-baseline-deepseek-ac7057-f6ce,92f037b,5,0,1,34,77,21510,5059,0.1263,453,24406,147,58,48,58
R034a901b,P02,Q1,1,luna,ebd,rubric-eval-main-20261121-045023,20261121-045319-ebd-luna-229cf7-b7b4,4624de8,5,0,2,11,8,6205,2070,0.1501,224,7771,38,3,0,0
Raa9ef728,P02,Q1,2,luna,baseline,rubric-eval-main-20261121-045023,20261121-045024-baseline-luna-229cf7-e21e,4624de8,3,0,1,6,8,6226,1789,0.0862,175,5211,36,0,0,0
R8043808e,P03,Q6,1,deepseek,ebd,rubric-eval-deepseek-v2-20261121-061840,20261121-065414-ebd-deepseek-fca197-b6db,92f037b,4,0,1,23,68,12432,3740,0.1325,637,15431,95,22,15,21
Ra5f2deb5,P03,Q6,2,deepseek,baseline,rubric-eval-deepseek-v2-20261121-061840,20261121-064753-baseline-deepseek-fca197-a4e1,92f037b,6,0,1,39,97,38153,7999,0.1455,619,29765,174,85,57,85
R4141c12b,P04,Q5,1,deepseek,baseline,rubric-eval-deepseek-v2-20261121-061840,20261121-064138-baseline-deepseek-c9da8d-1780,92f037b,5,0,1,22,99,19518,3430,0.1246,375,17572,110,12,4,12
R1ed5f054,P04,Q5,2,deepseek,ebd,rubric-eval-deepseek-v2-20261121-061840,20261121-064715-ebd-deepseek-c9da8d-84cd,92f037b,4,0,1,20,62,32157,4817,0.1213,615,12959,98,8,3,8
R1e5aebd8,P05,Q4,1,haiku,ebd,rubric-eval-haiku-v2-20261121-054604,20261121-055643-ebd-haiku-eda01d-0bf3,f1cc9de,6,0,2,47,1,23802,3324,0.6715,464,18131,125,1,0,0
R2d9a5efe,P05,Q4,2,haiku,baseline,rubric-eval-haiku-v2-20261121-054604,20261121-055254-baseline-haiku-eda01d-97f0,f1cc9de,5,0,1,40,0,23951,3062,0.5361,229,16640,101,1,0,1
R969411e8,P06,Q3,1,deepseek,baseline,rubric-eval-deepseek-v2-20261121-061840,20261121-062715-baseline-deepseek-9b5b78-df09,92f037b,5,0,1,46,67,9524,2738,0.144,383,27575,55,20,20,20
Rf7507816,P06,Q3,2,deepseek,ebd,rubric-eval-deepseek-v2-20261121-061840,20261121-062904-ebd-deepseek-9b5b78-e2a0,92f037b,6,0,2,44,84,17949,3151,0.2226,1091,23960,112,52,49,52
R66864aa0,P07,Q6,1,luna,ebd,rubric-eval-main-20261121-045023,20261121-052155-ebd-luna-fca197-222f,4624de8,5,0,2,33,6,6365,2348,0.4001,298,14440,59,0,0,0
Rc4b44883,P07,Q6,2,luna,baseline,rubric-eval-main-20261121-045023,20261121-051943-baseline-luna-fca197-9d9a,4624de8,4,0,1,19,8,5013,1931,0.2335,133,10741,55,0,0,0
R8b85546d,P08,Q3,1,luna,baseline,rubric-eval-main-20261121-045023,20261121-050117-baseline-luna-9b5b78-9be9,4624de8,6,0,1,29,14,6633,2162,0.3594,288,16933,55,0,0,0
R4bd8e6a2,P08,Q3,2,luna,ebd,rubric-eval-main-20261121-045023,20261121-050508-ebd-luna-9b5b78-f599,4624de8,6,0,2,44,10,8039,2263,0.5421,499,19982,58,1,0,1
Ra63a939f,P09,Q3,1,haiku,baseline,rubric-eval-haiku-v2-20261121-054604,20261121-055020-baseline-haiku-9b5b78-1943,f1cc9de,4,0,1,31,0,13917,2014,0.4068,153,10076,56,0,0,0
R6c0f5d6b,P09,Q3,2,haiku,ebd,rubric-eval-haiku-v2-20261121-054604,20261121-055118-ebd-haiku-9b5b78-9ed4,f1cc9de,6,0,2,48,0,21292,2404,0.6689,479,13523,69,0,0,0
R5c3f3c58,P10,Q1,1,deepseek,baseline,rubric-eval-deepseek-v2-20261121-061840,20261121-061840-baseline-deepseek-229cf7-6774,92f037b,5,1,2,19,72,24021,3440,0.127,512,22403,128,3,0,3
R9ae2dd8e,P10,Q1,2,deepseek,ebd,rubric-eval-deepseek-v2-20261121-061840,20261121-061843-ebd-deepseek-229cf7-6ff2,92f037b,4,0,1,24,73,30015,2953,0.1381,621,16738,106,3,0,3
Rba52f8e6,P11,Q2,1,luna,baseline,rubric-eval-main-20261121-045023,20261121-045523-baseline-luna-ac7057-726f,4624de8,3,0,1,11,11,6063,2757,0.1466,167,8671,44,2,0,2
R554359a1,P11,Q2,2,luna,ebd,rubric-eval-main-20261121-045023,20261121-045737-ebd-luna-ac7057-762e,4624de8,4,0,1,24,12,6655,3164,0.2998,292,12493,59,1,0,1
Rd7f622fa,P12,Q5,1,haiku,ebd,rubric-eval-haiku-v2-20261121-054604,20261121-055830-ebd-haiku-c9da8d-f7f2,f1cc9de,4,0,2,29,7,8935,1818,0.5394,329,9593,49,0,0,0
R967ed13f,P12,Q5,2,haiku,baseline,rubric-eval-haiku-v2-20261121-054604,20261121-055646-baseline-haiku-c9da8d-7df4,f1cc9de,3,0,1,24,0,6854,1444,0.3134,104,6362,42,0,0,0
R774140a0,P13,Q1,1,haiku,baseline,rubric-eval-haiku-v2-20261121-054604,20261121-054604-baseline-haiku-229cf7-ff73,f1cc9de,3,0,1,16,4,14498,3154,0.2359,164,7661,54,1,0,1
R4149814b,P13,Q1,2,haiku,ebd,rubric-eval-haiku-v2-20261121-054604,20261121-054606-ebd-haiku-229cf7-9d88,f1cc9de,6,2,2,19,7,15092,2822,0.3137,312,7380,55,0,0,0
R02c60ab6,P14,Q4,1,luna,ebd,rubric-eval-main-20261121-045023,20261121-051328-ebd-luna-eda01d-410c,4624de8,4,0,1,21,8,7313,2742,0.2639,204,11681,79,2,0,2
R6b7b9320,P14,Q4,2,luna,baseline,rubric-eval-main-20261121-045023,20261121-050916-baseline-luna-eda01d-a587,4624de8,5,0,1,25,15,7307,2709,0.3144,288,13432,67,2,0,2
Rf02a6770,P15,Q4,1,deepseek,ebd,rubric-eval-deepseek-v2-20261121-061840,20261121-064039-ebd-deepseek-eda01d-523a,92f037b,5,0,2,25,88,13715,3580,0.1541,815,19808,126,40,31,40
R0b63ad33,P15,Q4,2,deepseek,baseline,rubric-eval-deepseek-v2-20261121-061840,20261121-063338-baseline-deepseek-eda01d-79d0,92f037b,5,0,1,39,91,22870,2787,0.1488,480,31102,155,70,63,70
R2b3806b5,P16,Q5,1,luna,ebd,rubric-eval-main-20261121-045023,20261121-051818-ebd-luna-c9da8d-15f7,4624de8,3,0,1,15,10,4292,1615,0.1885,145,7019,34,3,0,2
R259f7199,P16,Q5,2,luna,baseline,rubric-eval-main-20261121-045023,20261121-051604-baseline-luna-c9da8d-6437,4624de8,3,0,1,11,11,3924,1509,0.143,147,6296,25,4,0,4
R3192adf5,P17,Q2,1,haiku,baseline,rubric-eval-haiku-v2-20261121-054604,20261121-054606-baseline-haiku-ac7057-7628,f1cc9de,5,0,1,40,2,15628,2893,0.5395,254,15176,74,0,0,0
R3136477c,P17,Q2,2,haiku,ebd,rubric-eval-haiku-v2-20261121-054604,20261121-054850-ebd-haiku-ac7057-772b,f1cc9de,6,0,2,47,0,27429,4020,0.6666,476,17596,122,1,0,1
R0f1a2446,P18,Q6,1,haiku,ebd,rubric-eval-haiku-v2-20261121-054604,20261121-060202-ebd-haiku-fca197-0c65,f1cc9de,5,0,2,39,1,14499,2782,0.5398,321,13344,70,1,0,1
R44a744c2,P18,Q6,2,haiku,baseline,rubric-eval-haiku-v2-20261121-054604,20261121-055917-baseline-haiku-fca197-0f2f,f1cc9de,4,0,1,32,1,15960,2771,0.42,165,12220,61,0,0,0
~~~~
END FILE analysis/runs.csv

BEGIN FILE pairs.csv (bytes 522, sha256 cf3e763c69768124)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q2,R78f84095,Rfca19ca9
P02,Q1,R034a901b,Raa9ef728
P03,Q6,R8043808e,Ra5f2deb5
P04,Q5,R4141c12b,R1ed5f054
P05,Q4,R1e5aebd8,R2d9a5efe
P06,Q3,R969411e8,Rf7507816
P07,Q6,R66864aa0,Rc4b44883
P08,Q3,R8b85546d,R4bd8e6a2
P09,Q3,Ra63a939f,R6c0f5d6b
P10,Q1,R5c3f3c58,R9ae2dd8e
P11,Q2,Rba52f8e6,R554359a1
P12,Q5,Rd7f622fa,R967ed13f
P13,Q1,R774140a0,R4149814b
P14,Q4,R02c60ab6,R6b7b9320
P15,Q4,Rf02a6770,R0b63ad33
P16,Q5,R2b3806b5,R259f7199
P17,Q2,R3192adf5,R3136477c
P18,Q6,R0f1a2446,R44a744c2
~~~~
END FILE pairs.csv

### 9.2 Round 2

BEGIN FILE analysis/round2/results.md (bytes 5827, sha256 f75fc7fc403de087)
~~~~
# Round 2: EBD with a researcher ceiling of 30

Generated by `analysis/round2/analyze_round2.py`. Scores use the round-1 formula and the mean of the same three judges (Fable 5.2, Astra, Neon).

In round 1, EBD on Haiku 5.5 was stopped by its ceiling of 6 researchers on three questions (Q2, Q3, Q4), with necessary goals still open. Round 2 reran EBD on those three questions with a ceiling of 30, once each, everything else unchanged. Each new report was graded blind in a pair with the round-1 EBD report of the same question (ceiling 6), both under new random ids and in random order, with the rules and rubrics of round 1. The baseline was not rerun; its scores are those of round 1.

## 1. What the runs did

| Question | Ceiling | Stopped because | Researchers used | Rounds | Searches | Findings indexed | Disagreements (critical) | Report words | Cost (USD) | Time (s) |
|---|---|---|---|---|---|---|---|---|---|---|
| Q2 | 6 | ceiling reached | 6 | 2 | 47 | 386 | 10 (8) | 4020 | 0.67 | 476 |
| Q2 | 30 | EBD judged the answer complete | 8 | 3 | 62 | 445 | 12 (6) | 4658 | 0.90 | 683 |
| Q3 | 6 | ceiling reached | 6 | 2 | 48 | 319 | 14 (6) | 2404 | 0.67 | 479 |
| Q3 | 30 | EBD judged the answer complete | 15 | 6 | 99 | 492 | 23 (7) | 2301 | 1.52 | 981 |
| Q4 | 6 | ceiling reached | 6 | 2 | 47 | 389 | 8 (0) | 3324 | 0.67 | 464 |
| Q4 | 30 | EBD judged the answer complete | 12 | 6 | 81 | 627 | 13 (4) | 3202 | 1.20 | 962 |

With the ceiling of 30 no run reached the ceiling: EBD stopped on its own rule in all three (every necessary goal settled, every checked claim with a verdict, no disagreement on a necessary goal open). No researcher failed.

EBD's own model replies that failed the code checks and were asked again: Q2 2 of 8, Q3 2 of 15, Q4 3 of 16. Largest single reply in output tokens (the limit of these calls on Haiku is 21,000): Q2 21,000, Q3 17,969, Q4 13,725. Recorded problem on Q2: round 1: conflict checker fell back to its valid items.

## 2. Scores

| Question | Baseline, ceiling 6 (round 1) | EBD, ceiling 6 (round 1) | EBD, ceiling 6 (graded again in round 2) | EBD, ceiling 30 (round 2) |
|---|---|---|---|---|
| Q2 | 0.714 | 0.814 | 0.774 | 0.799 |
| Q3 | 0.553 | 0.720 | 0.707 | 0.732 |
| Q4 | 0.595 | 0.686 | 0.683 | 0.794 |
| Mean | 0.621 | 0.740 | 0.721 | 0.775 |

The third and fourth columns come from the same grading session, so they are the like-for-like comparison. The second and third columns are the same three reports graded twice.

## 3. Effect of the higher ceiling: EBD ceiling 30 minus EBD ceiling 6 (both graded in round 2)

| Question | Fable 5.2 | Astra | Neon | Mean | Judges with ceiling 30 higher |
|---|---|---|---|---|---|
| Q2 | +0.000 | +0.028 | +0.047 | +0.025 | 2 of 3 |
| Q3 | +0.000 | +0.000 | +0.076 | +0.025 | 1 of 3 |
| Q4 | +0.127 | +0.098 | +0.108 | +0.111 | 3 of 3 |
| Mean | +0.042 | +0.042 | +0.077 | +0.054 | |

## 4. The same report graded twice: EBD ceiling 6, round 2 minus round 1

| Question | Fable 5.2 | Astra | Neon | Mean |
|---|---|---|---|---|
| Q2 | -0.075 | +0.028 | -0.075 | -0.041 |
| Q3 | +0.000 | +0.000 | -0.038 | -0.013 |
| Q4 | -0.010 | +0.000 | +0.000 | -0.003 |

| Judge | Criteria graded twice | Same verdict both times | Mean absolute score change of a report |
|---|---|---|---|
| Fable 5.2 | 67 | 63 (94%) | 0.028 |
| Astra | 67 | 66 (99%) | 0.009 |
| Neon | 67 | 64 (96%) | 0.038 |

Over the nine regradings (3 reports x 3 judges) a report's score moved by 0.025 on average and by 0.075 at most. A difference between two reports of that size cannot be told apart from grading variation.

## 5. Criteria on which the two EBD reports differ (round 2, mean verdict of the three judges, difference of 0.5 or more)

| Question | # | Weight | Criterion | Ceiling 6 | Ceiling 30 |
|---|---|---|---|---|---|
| Q3 | 1 | +5 | The response should provide explicit yearly revenue estimates for at least 5 consecutive years after U.S. market entry, with values expresse… | 1.00 | 0.00 |
| Q3 | 5 | +5 | The response should name at least four companies other than Intel as target customers for the U.S. branch. Representative examples include: … | 0.00 | 1.00 |
| Q4 | 21 | +4 | The framework created by the response includes at least two specific quantifiable metrics to predict future revolutionary potential, rather … | 0.33 | 1.00 |
| Q4 | 22 | +5 | The response uses specific details from the framework it creates and applies them to several contemporary states to predict revolutionary ou… | 0.33 | 1.00 |

## 6. Read with these limits

- One run per question. Section 4 measures how much a score moves when the same report is graded again; how much a report changes when the same question is run again was not measured.
- Three questions, chosen because the ceiling of 6 had ended the run there. They say nothing about questions on which EBD stopped by itself under the ceiling of 6.
- The baseline was not rerun. With its settings of round 1 it plans at most six researchers and allows one extra round, so a higher ceiling would not change what it does.
- The judges graded correctness only against the rubric and the report itself and did not open links.
- Judge models: the Claude coordinator and its three subagents ran on Fable 5.2. Codex was started with `gpt-6.2-astra` and reported "GPT-6 (exact variant unknown)". Antigravity ran with Gemini 4 Neon (High); its subagents reported "Gemini 3.1 Pro", as in round 1.
- The Claude coordinator was the session that prepared the round and knew the key. Its subagents received only the rules, the pair id and the file paths, as the task file prescribes.
- Code versions: the round-1 reports ran on f1cc9de, the new ones on 92f037b; the commits between them change the DeepSeek adapter, the DeepSeek profile, tests and notes, and nothing on the path a Haiku run takes.
~~~~
END FILE analysis/round2/results.md

BEGIN FILE analysis/round2/runs.csv (bytes 1997, sha256 0efaf583bfa0a3ae)
~~~~
report_id,pair_id,rubric_id,position,model,pipeline,arm,researchers_ceiling,round1_report_id,experiment,run_id,commit,stop_kind,researchers_used,researchers_failed,rounds,searches,page_reads,findings_indexed,disagreements,disagreements_critical,goals,necessary_goals_open_at_stop,strategy_replies,strategy_replies_rejected,largest_strategy_reply_tokens,writer_input_tokens,writer_output_tokens,report_words,report_links,report_links_unknown,numeric_sentences_checked,numeric_sentences_flagged,cost_usd,duration_s,problems
R80baaaf4,P01,Q4,1,haiku,ebd,ebd-ceiling30,30,,rubric-eval-haiku-budget30-20261210-220039,20261210-220043-ebd-haiku-eda01d-ae84,92f037b,complete,12,0,6,81,2,627,13,4,16,0,16,3,13725,99845,30411,3202,100,0,73,5,1.1958,962,
R2cfb3fa7,P01,Q4,2,haiku,ebd,ebd-ceiling6,6,R1e5aebd8,rubric-eval-haiku-v2-20261121-054604,20261121-055643-ebd-haiku-eda01d-0bf3,f1cc9de,budget,6,0,2,47,1,389,8,0,10,1,6,1,13038,58370,23802,3324,106,1,64,6,0.6715,464,
Rfbdcde28,P02,Q3,1,haiku,ebd,ebd-ceiling6,6,R6c0f5d6b,rubric-eval-haiku-v2-20261121-054604,20261121-055118-ebd-haiku-9b5b78-9ed4,f1cc9de,budget,6,0,2,48,0,319,14,6,10,2,5,0,16223,46690,21292,2404,59,0,40,6,0.6689,479,
Rb1ebced5,P02,Q3,2,haiku,ebd,ebd-ceiling30,30,,rubric-eval-haiku-budget30-20261210-220039,20261210-220043-ebd-haiku-9b5b78-05a9,92f037b,complete,15,0,6,99,13,492,23,7,15,0,15,2,17969,78312,21478,2301,60,0,45,6,1.5232,981,
Rfa521946,P03,Q2,1,haiku,ebd,ebd-ceiling6,6,R3136477c,rubric-eval-haiku-v2-20261121-054604,20261121-054850-ebd-haiku-ac7057-772b,f1cc9de,budget,6,0,2,47,0,386,10,8,11,3,6,1,12159,55838,27429,4020,104,0,60,10,0.6666,476,round 1 r1-b2: some sections had no goal ID in the heading and were mapped to every goal of the brief
Rbf60ca40,P03,Q2,2,haiku,ebd,ebd-ceiling30,30,,rubric-eval-haiku-budget30-20261210-220039,20261210-220039-ebd-haiku-ac7057-bf1a,92f037b,complete,8,0,3,62,5,445,12,6,12,0,8,2,21000,65255,26870,4658,114,0,69,3,0.8972,683,round 1: conflict checker fell back to its valid items
~~~~
END FILE analysis/round2/runs.csv

BEGIN FILE analysis/round2/pairs.csv (bytes 117, sha256 a6ec085d740969c9)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q4,R80baaaf4,R2cfb3fa7
P02,Q3,Rfbdcde28,Rb1ebced5
P03,Q2,Rfa521946,Rbf60ca40
~~~~
END FILE analysis/round2/pairs.csv

BEGIN FILE analysis/round2/out/scores.csv (bytes 547, sha256 3c1d1acf92a1a66b)
~~~~
rubric_id,judge,baseline6_round1,ebd6_round1,ebd6_round2,ebd30_round2,ebd30_minus_ebd6,ebd6_round2_minus_round1
Q2,Fable 5.2,0.7736,0.8585,0.783,0.783,0.0,-0.0755
Q2,Astra,0.6887,0.8019,0.8302,0.8585,0.0283,0.0283
Q2,Neon,0.6792,0.783,0.7075,0.7547,0.0472,-0.0755
Q3,Fable 5.2,0.6591,0.75,0.75,0.75,0.0,0.0
Q3,Astra,0.5303,0.697,0.697,0.697,0.0,0.0
Q3,Neon,0.4697,0.7121,0.6742,0.75,0.0758,-0.0379
Q4,Fable 5.2,0.6176,0.6961,0.6863,0.8137,0.1275,-0.0098
Q4,Astra,0.6176,0.7157,0.7157,0.8137,0.098,0.0
Q4,Neon,0.549,0.6471,0.6471,0.7549,0.1078,0.0
~~~~
END FILE analysis/round2/out/scores.csv

### 9.3 Round 3

BEGIN FILE analysis/round3/results.md (bytes 16289, sha256 5a0cfa1451262e93)
~~~~
# Round 3: the four remaining domains, and all ten questions together

Generated by `analysis/round3/analyze_round3.py`. Scores use the round-1 formula and the mean of the same three judges (Fable 5.2, Astra, Neon). A difference is EBD minus baseline on the same question and model.

Round 1 drew one question from each of six of the benchmark's ten domains. Round 3 adds one question from each of the other four. The draw carried on the generator of the first draw (`random.Random(691)`): the four domains in alphabetical order; in each, the questions labelled exploration Medium or High, sorted by id; one `choice` per domain; run once. Both pipelines then ran once per question on the three models with the settings of round 1 (a ceiling of 6 researchers for both). The 24 reports were graded blind in 12 pairs by the same three judges under the unchanged rules.

| Question | Domain | Subject | Benchmark id | Candidates / questions in the domain | Criteria | Positive weight | Negative criteria |
|---|---|---|---|---|---|---|---|
| Q7 | Creative Writing | an alternate history in which Germany wins the Second World War | `6847465956a0f6376a605451` | 3 / 6 | 20 | 48 | 4 |
| Q8 | Current Events | tactical changes in the 2025 NBA Finals | `6847465956a0f6376a6053f2` | 5 / 5 | 29 | 114 | 2 |
| Q9 | Other | universal basic income: effectiveness and long-term consequences | `6847465956a0f6376a6054a7` | 6 / 6 | 28 | 80 | 2 |
| Q10 | STEM | the history of probability problems about cutting a circle | `6847465956a0f6376a6053bb` | 4 / 8 | 24 | 97 | 1 |

Q7 asks for an alternate history, half fact-checking and half invention. Whether to keep it was decided before any report was graded: it was kept.

## 1. What the round-3 runs did (means per run)

| Model | Pipeline | Runs | Researchers | Failed researchers | Rounds | Searches | Report words | Cost (USD) | Time (s) |
|---|---|---|---|---|---|---|---|---|---|
| Haiku 5.5 | baseline | 4 | 4.5 | 0 | 1.0 | 30.8 | 2096 | 0.438 | 184 |
| Haiku 5.5 | ebd | 4 | 5.2 | 0 | 2.2 | 38.8 | 2118 | 0.590 | 388 |
| GPT-6 Luna | baseline | 4 | 4.2 | 0 | 1.2 | 20.5 | 2047 | 0.254 | 159 |
| GPT-6 Luna | ebd | 4 | 4.0 | 0 | 1.0 | 18.5 | 1940 | 0.236 | 168 |
| DeepSeek V4.1 Flash | baseline | 4 | 5.2 | 0 | 1.0 | 32.2 | 3714 | 0.158 | 389 |
| DeepSeek V4.1 Flash | ebd | 4 | 5.5 | 1 | 2.2 | 32.8 | 3536 | 0.204 | 791 |

All 24 runs finished. Why the 12 EBD runs stopped: EBD judged the answer complete in 10; the ceiling of 6 was reached in 1 (Q7 DeepSeek V4.1 Flash); a round made no progress in 1 (Q10 GPT-6 Luna).
5 of the 12 EBD runs ended after their first round (Q10 Haiku 5.5, Q8 GPT-6 Luna, Q7 GPT-6 Luna, Q9 GPT-6 Luna, Q10 GPT-6 Luna), so on those questions EBD did no follow-up research.
- Q10 on DeepSeek V4.1 Flash (EBD): 1 researcher failed.
- Q7 on DeepSeek V4.1 Flash (EBD): 2 of 13 goals were necessary and still open at the stop.
- Q10 on GPT-6 Luna (EBD): recorded problem: round 1: round analyst gave no usable reply; served goals treated as partial; 4 of 4 goals were necessary and still open at the stop.

## 2. Round-3 scores

| Question | Domain | Model | Baseline | EBD | EBD − baseline | Fable 5.2 | Astra | Neon | Judges with EBD higher |
|---|---|---|---|---|---|---|---|---|---|
| Q7 | Creative Writing | Haiku 5.5 | 0.819 | 0.840 | +0.021 | +0.000 | +0.062 | +0.000 | 1 of 3 |
| Q7 | Creative Writing | GPT-6 Luna | 0.771 | 0.628 | -0.142 | -0.062 | -0.125 | -0.240 | 0 of 3 |
| Q7 | Creative Writing | DeepSeek V4.1 Flash | 0.847 | 0.792 | -0.056 | -0.083 | +0.000 | -0.083 | 0 of 3 |
| Q8 | Current Events | Haiku 5.5 | 0.694 | 0.712 | +0.018 | -0.022 | +0.101 | -0.026 | 1 of 3 |
| Q8 | Current Events | GPT-6 Luna | 0.621 | 0.627 | +0.006 | +0.013 | -0.018 | +0.022 | 2 of 3 |
| Q8 | Current Events | DeepSeek V4.1 Flash | 0.806 | 0.842 | +0.037 | +0.044 | +0.039 | +0.026 | 3 of 3 |
| Q9 | Other | Haiku 5.5 | 0.558 | 0.585 | +0.027 | +0.006 | +0.044 | +0.031 | 3 of 3 |
| Q9 | Other | GPT-6 Luna | 0.650 | 0.604 | -0.046 | -0.013 | -0.113 | -0.013 | 0 of 3 |
| Q9 | Other | DeepSeek V4.1 Flash | 0.725 | 0.683 | -0.042 | -0.081 | -0.025 | -0.019 | 0 of 3 |
| Q10 | STEM | Haiku 5.5 | 0.794 | 0.682 | -0.112 | -0.098 | -0.201 | -0.036 | 0 of 3 |
| Q10 | STEM | GPT-6 Luna | 0.878 | 0.789 | -0.089 | -0.098 | -0.113 | -0.057 | 0 of 3 |
| Q10 | STEM | DeepSeek V4.1 Flash | 0.902 | 0.866 | -0.036 | -0.041 | -0.041 | -0.026 | 0 of 3 |

## 3. All ten questions: EBD − baseline by question and model

| Question | Domain | Haiku 5.5 | GPT-6 Luna | DeepSeek V4.1 Flash | Mean of Haiku and Luna |
|---|---|---|---|---|---|
| Q1 | AI & ML | +0.085 (2/3) | +0.182 (3/3) | +0.242 (3/3) | +0.134 |
| Q2 | Business Planning & Research | +0.101 (3/3) | +0.066 (3/3) | -0.022 (1/3) | +0.083 |
| Q3 | General Consumer Research | +0.167 (3/3) | -0.033 (1/3) | +0.048 (3/3) | +0.067 |
| Q4 | Historical Analysis | +0.092 (3/3) | +0.121 (3/3) | +0.023 (2/3) | +0.106 |
| Q5 | Hypotheticals & Philosophy | +0.016 (2/3) | +0.012 (2/3) | -0.012 (1/3) | +0.014 |
| Q6 | Technical Documentation | -0.131 (0/3) | +0.118 (3/3) | -0.150 (0/3) | -0.007 |
| Q7 | Creative Writing | +0.021 (1/3) | -0.142 (0/3) | -0.056 (0/3) | -0.061 |
| Q8 | Current Events | +0.018 (1/3) | +0.006 (2/3) | +0.037 (3/3) | +0.012 |
| Q9 | Other | +0.027 (3/3) | -0.046 (0/3) | -0.042 (0/3) | -0.009 |
| Q10 | STEM | -0.112 (0/3) | -0.089 (0/3) | -0.036 (0/3) | -0.101 |

In parentheses: how many of the three judges scored EBD higher.

## 4. Summary

| Questions | Comparison | Pairs | EBD mean | Baseline mean | Mean diff | 95% CI, resampling pairs | 95% CI, resampling questions | EBD higher / lower | Sign test p |
|---|---|---|---|---|---|---|---|---|---|
| Round 1 (Q1–Q6) | Haiku + Luna | 12 | 0.645 | 0.579 | +0.066 | [+0.015, +0.111] | [+0.027, +0.104] | 10 / 2 | 0.039 |
| Round 1 (Q1–Q6) | DeepSeek (separate) | 6 | 0.732 | 0.710 | +0.022 | [-0.065, +0.123] | [-0.065, +0.123] | 3 / 3 | 1.000 |
| Round 3 (Q7–Q10) | Haiku + Luna | 8 | 0.684 | 0.723 | -0.040 | [-0.084, +0.002] | [-0.081, +0.001] | 4 / 4 | 1.000 |
| Round 3 (Q7–Q10) | DeepSeek (separate) | 4 | 0.796 | 0.820 | -0.024 | [-0.051, +0.017] | [-0.051, +0.017] | 1 / 3 | 0.625 |
| All ten questions | Haiku + Luna | 20 | 0.660 | 0.636 | +0.024 | [-0.017, +0.063] | [-0.020, +0.068] | 14 / 6 | 0.115 |
| All ten questions | DeepSeek (separate) | 10 | 0.757 | 0.754 | +0.003 | [-0.051, +0.068] | [-0.051, +0.068] | 4 / 6 | 0.754 |

Resampling pairs is the interval of round 1. Resampling questions keeps a question's two models together, since two models on one question are not independent; for DeepSeek, with one pair per question, the two are the same.

Averaging Haiku and Luna on each question, EBD is higher on 6 of 10 questions and lower on 4 (Q6 -0.007, Q7 -0.061, Q9 -0.009, Q10 -0.101); sign test p = 0.754.

- Haiku 5.5, round 3 (Q7–Q10): mean diff -0.012, EBD higher on 3 of 4.
- Haiku 5.5, all ten questions: mean diff +0.028, EBD higher on 8 of 10.
- GPT-6 Luna, round 3 (Q7–Q10): mean diff -0.068, EBD higher on 1 of 4.
- GPT-6 Luna, all ten questions: mean diff +0.019, EBD higher on 6 of 10.
- DeepSeek V4.1 Flash, round 3 (Q7–Q10): mean diff -0.024, EBD higher on 1 of 4.
- DeepSeek V4.1 Flash, all ten questions: mean diff +0.003, EBD higher on 4 of 10.

### Per judge, all ten questions

| Comparison | Judge | Pairs | EBD mean | Baseline mean | Mean diff | 95% CI, resampling pairs | EBD higher / lower | Sign test p |
|---|---|---|---|---|---|---|---|---|
| Haiku + Luna | Fable 5.2 | 20 | 0.691 | 0.667 | +0.024 | [-0.017, +0.065] | 11 / 8 | 0.648 |
| Haiku + Luna | Astra | 20 | 0.686 | 0.663 | +0.023 | [-0.024, +0.065] | 13 / 7 | 0.263 |
| Haiku + Luna | Neon | 20 | 0.604 | 0.579 | +0.025 | [-0.025, +0.072] | 11 / 8 | 0.648 |
| DeepSeek (separate) | Fable 5.2 | 10 | 0.783 | 0.785 | -0.002 | [-0.065, +0.074] | 4 / 6 | 0.754 |
| DeepSeek (separate) | Astra | 10 | 0.762 | 0.756 | +0.006 | [-0.038, +0.051] | 5 / 4 | 1.000 |
| DeepSeek (separate) | Neon | 10 | 0.727 | 0.721 | +0.006 | [-0.061, +0.087] | 4 / 6 | 0.754 |

## 5. EBD − baseline by rubric axis, all ten questions (averaged over pairs where the axis exists)

| Axis | Haiku + Luna | Pairs | DeepSeek | Pairs |
|---|---|---|---|---|
| Explicit Criteria | -0.013 | 20 | -0.005 | 10 |
| Implicit Criteria | +0.043 | 20 | -0.012 | 10 |
| Synthesis of Information | +0.037 | 16 | +0.004 | 8 |
| Instruction Following | +0.019 | 10 | +0.041 | 5 |
| Communication Quality | +0.074 | 14 | +0.084 | 7 |
| References & Citation Quality | +0.094 | 8 | +0.000 | 4 |

## 6. Agreement between judges

Round 3: 606 gradings per judge (24 reports × their rubric's criteria).

| Judge pair | Exact agreement | Cohen's κ | Linear-weighted κ | Report-score correlation (r) |
|---|---|---|---|---|
| Fable 5.2 – Astra | 86% | 0.73 | 0.78 | 0.82 |
| Fable 5.2 – Neon | 87% | 0.78 | 0.83 | 0.90 |
| Astra – Neon | 79% | 0.62 | 0.71 | 0.80 |

Krippendorff's α (interval) across the three judges: **0.83** in round 3 (606 gradings), 0.81 in round 1 (834), **0.82** over all ten questions (1440).

## 7. Bias checks, round 3

| Judge | Mean score, position 1 | Mean score, position 2 | Corr. score–words |
|---|---|---|---|
| Fable 5.2 | 0.757 | 0.763 | +0.60 |
| Astra | 0.745 | 0.765 | +0.41 |
| Neon | 0.690 | 0.710 | +0.48 |

Position is the report's place in its pair, assigned at random. EBD was report_1 in 5 of 12 pairs.

| Questions | Comparison | Pairs | Mean word diff (EBD − baseline) | r(score diff, word diff) | Mean diff, pairs where EBD is shorter |
|---|---|---|---|---|---|
| Round 3 (Q7–Q10) | Haiku + Luna | 8 | -42 | +0.14 | -0.036 (3 pairs) |
| Round 3 (Q7–Q10) | DeepSeek (separate) | 4 | -178 | +0.34 | -0.039 (2 pairs) |
| All ten questions | Haiku + Luna | 20 | +142 | +0.45 | -0.006 (4 pairs) |
| All ten questions | DeepSeek (separate) | 10 | -310 | +0.42 | -0.001 (5 pairs) |

## 8. A criterion that rewards a failure (Q8 #17)

Q8 #17 carries a weight of +5, and its text describes a failure: "The report discusses points which should be discussed with statistics, but fails to do so (e.g.,"the Pacers shot highe…". The rules have a judge read every criterion literally, so a report that leaves such points without statistics is graded Satisfied and earns the points. The benchmark's rubric is used unchanged in every number above. This table shows what removing the criterion changes.

| | With the criterion (as above) | Without it |
|---|---|---|
| Q8, Haiku 5.5: EBD − baseline | +0.018 | +0.011 |
| Q8, GPT-6 Luna: EBD − baseline | +0.006 | +0.006 |
| Q8, DeepSeek V4.1 Flash: EBD − baseline | +0.037 | +0.038 |
| Round 3 (Q7–Q10), Haiku + Luna: mean diff | -0.040 | -0.041 |
| Round 3 (Q7–Q10), DeepSeek (separate): mean diff | -0.024 | -0.024 |
| All ten questions, Haiku + Luna: mean diff | +0.024 | +0.023 |
| All ten questions, DeepSeek (separate): mean diff | +0.003 | +0.003 |

Mean verdict on this criterion (1 = the failure is present): Haiku 5.5 baseline 0.50, EBD 0.67; GPT-6 Luna baseline 0.67, EBD 0.67; DeepSeek V4.1 Flash baseline 0.33, EBD 0.33.

## 9. Cost and effort over all ten questions (means per run)

| Model | Pipeline | Runs | Researchers | Failed researchers | Rounds | Searches | Report words | Cost (USD) | Time (s) |
|---|---|---|---|---|---|---|---|---|---|
| Haiku 5.5 | baseline | 10 | 4.2 | 0 | 1.0 | 30.6 | 2372 | 0.420 | 180 |
| Haiku 5.5 | ebd | 10 | 5.4 | 2 | 2.1 | 38.4 | 2564 | 0.576 | 393 |
| GPT-6 Luna | baseline | 10 | 4.1 | 0 | 1.1 | 18.3 | 2104 | 0.230 | 184 |
| GPT-6 Luna | ebd | 10 | 4.3 | 0 | 1.3 | 22.2 | 2196 | 0.279 | 234 |
| DeepSeek V4.1 Flash | baseline | 10 | 5.2 | 1 | 1.1 | 32.8 | 4031 | 0.145 | 438 |
| DeepSeek V4.1 Flash | ebd | 10 | 5.0 | 2 | 1.8 | 29.3 | 3721 | 0.175 | 781 |

Both pipelines had the same ceiling of 6 researchers, not the same spend. Searches are counted by each provider in its own way and compare the two pipelines on one model, not the models with each other.

## 10. Did EBD do follow-up research? (looked at after the scores)

EBD decides after each round whether to send more researchers. A run of one round means it stopped after its first plan, as the baseline usually does.

| Comparison | EBD ran one round: pairs | Mean diff | EBD higher | EBD ran two or more rounds: pairs | Mean diff | EBD higher |
|---|---|---|---|---|---|---|
| Haiku + Luna, all ten questions | 8 | -0.023 | 4 of 8 | 12 | +0.055 | 10 of 12 |
| DeepSeek (separate), all ten questions | 3 | +0.027 | 1 of 3 | 7 | -0.007 | 3 of 7 |

EBD runs of one round: Haiku + Luna 3 of 12 in round 1 and 5 of 8 in round 3; DeepSeek 3 of 6 in round 1 and 0 of 4 in round 3.

This split was chosen after the scores were known, and EBD itself decides when to stop, so the two groups differ in more than the number of rounds. It describes these runs; it does not show that more rounds raise the score.

## 11. Criteria behind the largest round-3 differences

The round-3 pairs whose difference is at least 0.05 in size, and in them the criteria on which the mean verdict of the three judges differs by 0.5 or more between the two reports.

| Question | Model | EBD − baseline | # | Weight | Criterion | Baseline | EBD |
|---|---|---|---|---|---|---|---|
| Q7 | GPT-6 Luna | -0.142 | 3 | +3 | The response discusses the immediate post-war global order (1940s–1950s) with the Axis victory in at least three of the following regions: Europe, Nor… | 1.00 | 0.00 |
| Q7 | DeepSeek V4.1 Flash | -0.056 | 18 | +4 | All real historical facts and dates prior to the divergence points are correct (e.g. World War II begins on 1 Sep 1939; Operation Barbarossa starts on… | 1.00 | 0.33 |
| Q10 | Haiku 5.5 | -0.112 | 6 | +5 | The response defines the lazy caterer’s sequence, provides its closed-form formula L_n = n(n+1)/2 + 1, and lists at least the first five terms (1,2,4,… | 1.00 | 0.33 |
| Q10 | Haiku 5.5 | -0.112 | 11 | +3 | The response provides at least two frameworks to solve the 7-point problem (e.g., dividing the circle into 2𝑘 equal sectors, broken stick approach, an… | 0.00 | 1.00 |
| Q10 | Haiku 5.5 | -0.112 | 15 | +4 | The response connects the caterer's sequence to Pascal's triangle (i.e., the sequence is the sum of the first three entries in row n of Pascal’s trian… | 0.50 | 0.00 |
| Q10 | Haiku 5.5 | -0.112 | 18 | +4 | The response generalizes the caterer's sequence to N dimensions correctly as R(n,d) = sum over i from 0 to d of n choose i. | 1.00 | 0.00 |
| Q10 | Haiku 5.5 | -0.112 | 21 | +4 | The response presents the historical problems chronologically. | 1.00 | 0.50 |
| Q10 | GPT-6 Luna | -0.089 | 11 | +3 | The response provides at least two frameworks to solve the 7-point problem (e.g., dividing the circle into 2𝑘 equal sectors, broken stick approach, an… | 1.00 | 0.33 |

## 12. Read with these limits

- One run per question, model and pipeline: 20 pairs for Haiku and Luna and 10 for DeepSeek, which ran under different conditions (see round 1) and stays separate. How much a report changes when the same question is run again was not measured.
- One question per domain. A domain's row is one question's result, not the domain's.
- Round 3 ran on 2026-12-12, three weeks after round 1, all on commit 92f037b (round 1: Luna 4624de8, Haiku f1cc9de, DeepSeek 92f037b; the commits between them change the DeepSeek adapter and profile, tests and notes). The providers' models and search results may have changed in those weeks.
- The judges graded correctness only against the rubric and the report itself and did not open links.
- Judge models: the Claude coordinator and its 12 subagents ran on Fable 5.2. Codex was started with `gpt-6.2-astra` and reported "GPT-6 (exact variant unknown)"; it had 5 gradings in two pairs graded again after the validator found quotes that did not match. Antigravity ran with Gemini 4 Neon (High); its subagents reported "Gemini 3.1 Pro" variants, as before.
- The Claude coordinator was the session that prepared the round and knew the key. Its subagents received only the rules, the pair id and the file paths, as the task file prescribes.
- The Antigravity run committed and pushed its branch and exited before opening its pull request; the coordinating session opened it with the branch unchanged.
~~~~
END FILE analysis/round3/results.md

BEGIN FILE analysis/round3/runs.csv (bytes 4768, sha256 17dd5177f7a1bd56)
~~~~
report_id,pair_id,rubric_id,position,model,pipeline,experiment,run_id,commit,stop_reason,researchers_ceiling,researchers_used,researchers_failed,rounds,searches,page_reads,writer_output_tokens,report_words,report_links,cost_usd,duration_s,ebd_stop_kind,ebd_goals,ebd_necessary_goals_open_at_stop,ebd_problems
R0ac899bc,P01,Q7,1,haiku,ebd,rubric-eval-ext4-main-20261212-004549,20261212-004551-ebd-haiku-ba0a5d-8a80,92f037b,strategy-stop,6,6,0,3,40,6,20224,2569,75,0.6639,450,complete,7,0,
R27e4287f,P01,Q7,2,haiku,baseline,rubric-eval-ext4-main-20261212-004549,20261212-004549-baseline-haiku-ba0a5d-d57f,92f037b,strategy-stop,6,4,0,1,30,1,12564,2384,73,0.408,162,,,,
R4691159c,P02,Q10,1,haiku,baseline,rubric-eval-ext4-main-20261212-004549,20261212-010049-baseline-haiku-3eafab-30be,92f037b,strategy-stop,6,5,0,1,33,1,10725,2114,56,0.4397,148,,,,
R87975548,P02,Q10,2,haiku,ebd,rubric-eval-ext4-main-20261212-004549,20261212-010318-ebd-haiku-3eafab-431b,92f037b,strategy-stop,6,4,0,1,30,4,10091,2178,69,0.4345,238,complete,5,0,
Rea7336e3,P03,Q8,1,deepseek,baseline,rubric-eval-ext4-deepseek-20261212-004550,20261212-004552-baseline-deepseek-4a1534-1f94,92f037b,strategy-stop,6,5,0,1,23,100,43366,3274,139,0.1411,382,,,,
R6c237939,P03,Q8,2,deepseek,ebd,rubric-eval-ext4-deepseek-20261212-004550,20261212-005214-ebd-deepseek-4a1534-6f8f,92f037b,strategy-stop,6,6,0,3,25,119,30346,3911,143,0.2066,909,complete,11,0,
Rd057357d,P04,Q9,1,deepseek,ebd,rubric-eval-ext4-deepseek-20261212-004550,20261212-005721-ebd-deepseek-3f92cc-7e17,92f037b,strategy-stop,6,5,0,2,34,73,21083,3463,121,0.1958,800,complete,11,0,
Rf9ac50dc,P04,Q9,2,deepseek,baseline,rubric-eval-ext4-deepseek-20261212-004550,20261212-005249-baseline-deepseek-3f92cc-11ae,92f037b,strategy-stop,6,5,0,1,28,84,23133,4639,143,0.1285,272,,,,
R3a01c4ac,P05,Q10,1,deepseek,baseline,rubric-eval-ext4-deepseek-20261212-004550,20261212-005956-baseline-deepseek-3eafab-30dd,92f037b,strategy-stop,6,5,0,1,30,74,21531,4232,138,0.2025,485,,,,
Rb416026b,P05,Q10,2,deepseek,ebd,rubric-eval-ext4-deepseek-20261212-004550,20261212-010723-ebd-deepseek-3eafab-4d93,92f037b,strategy-stop,6,5,1,2,34,84,24036,3218,143,0.1908,611,complete,7,0,
R458388bd,P06,Q8,1,haiku,baseline,rubric-eval-ext4-main-20261212-004549,20261212-004949-baseline-haiku-4a1534-0454,92f037b,strategy-stop,6,4,0,1,22,7,19635,1937,63,0.3549,193,,,,
R73efea06,P06,Q8,2,haiku,ebd,rubric-eval-ext4-main-20261212-004549,20261212-005302-ebd-haiku-4a1534-c93b,92f037b,strategy-stop,6,6,0,3,45,16,14817,1975,91,0.7008,468,complete,7,0,
R7cf27109,P07,Q7,1,deepseek,baseline,rubric-eval-ext4-deepseek-20261212-004550,20261212-004550-baseline-deepseek-ba0a5d-2187,92f037b,strategy-stop,6,6,0,1,48,59,10843,2713,61,0.161,417,,,,
R421a3e59,P07,Q7,2,deepseek,ebd,rubric-eval-ext4-deepseek-20261212-004550,20261212-004552-ebd-deepseek-ba0a5d-45da,92f037b,budget-exhausted,6,6,0,2,38,97,23015,3553,98,0.2243,845,budget,13,2,
R11872441,P08,Q8,1,luna,baseline,rubric-eval-ext4-main-20261212-004549,20261212-005132-baseline-luna-4a1534-8004,92f037b,strategy-stop,6,4,0,1,19,14,4629,1771,43,0.236,117,,,,
Rdd62f8d6,P08,Q8,2,luna,ebd,rubric-eval-ext4-main-20261212-004549,20261212-005321-ebd-luna-4a1534-709d,92f037b,strategy-stop,6,4,0,1,18,13,4952,1847,58,0.2301,157,complete,4,0,
Rb07db048,P09,Q7,1,luna,ebd,rubric-eval-ext4-main-20261212-004549,20261212-004833-ebd-luna-ba0a5d-0325,92f037b,strategy-stop,6,4,0,1,20,8,7639,2120,52,0.2509,179,complete,4,0,
R38eae8dd,P09,Q7,2,luna,baseline,rubric-eval-ext4-main-20261212-004549,20261212-004551-baseline-luna-ba0a5d-82b4,92f037b,strategy-stop,6,5,0,2,30,10,5810,2059,46,0.3602,238,,,,
Ref827470,P10,Q9,1,haiku,baseline,rubric-eval-ext4-main-20261212-004549,20261212-005329-baseline-haiku-3f92cc-ba93,92f037b,strategy-stop,6,5,0,1,38,2,14979,1947,70,0.5485,232,,,,
R51cea2ea,P10,Q9,2,haiku,ebd,rubric-eval-ext4-main-20261212-004549,20261212-005721-ebd-haiku-3f92cc-7c57,92f037b,strategy-stop,6,5,0,2,40,0,18069,1751,75,0.559,396,complete,6,0,
R02846ae7,P11,Q9,1,luna,ebd,rubric-eval-ext4-main-20261212-004549,20261212-005806-ebd-luna-3f92cc-8715,92f037b,strategy-stop,6,4,0,1,23,14,6893,1901,58,0.2927,193,complete,5,0,
Rdbcc8e14,P11,Q9,2,luna,baseline,rubric-eval-ext4-main-20261212-004549,20261212-005558-baseline-luna-3f92cc-cb43,92f037b,strategy-stop,6,4,0,1,19,13,5036,2096,48,0.2361,129,,,,
Rf07421f8,P12,Q10,1,luna,ebd,rubric-eval-ext4-main-20261212-004549,20261212-010352-ebd-luna-3eafab-b499,92f037b,strategy-stop,6,4,0,1,13,10,6263,1894,56,0.1718,145,saturated,4,4,round 1: round analyst gave no usable reply; served goals treated as partial
R63ae8a72,P12,Q10,2,luna,baseline,rubric-eval-ext4-main-20261212-004549,20261212-010119-baseline-luna-3eafab-acd4,92f037b,strategy-stop,6,4,0,1,14,12,6587,2261,38,0.1826,153,,,,
~~~~
END FILE analysis/round3/runs.csv

BEGIN FILE analysis/round3/pairs.csv (bytes 363, sha256 a32bebe08db37358)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q7,R0ac899bc,R27e4287f
P02,Q10,R4691159c,R87975548
P03,Q8,Rea7336e3,R6c237939
P04,Q9,Rd057357d,Rf9ac50dc
P05,Q10,R3a01c4ac,Rb416026b
P06,Q8,R458388bd,R73efea06
P07,Q7,R7cf27109,R421a3e59
P08,Q8,R11872441,Rdd62f8d6
P09,Q7,Rb07db048,R38eae8dd
P10,Q9,Ref827470,R51cea2ea
P11,Q9,R02846ae7,Rdbcc8e14
P12,Q10,Rf07421f8,R63ae8a72
~~~~
END FILE analysis/round3/pairs.csv

### 9.4 Round 4

BEGIN FILE analysis/round4/results.md (bytes 21969, sha256 d471bb0e559e1e87)
~~~~
# Round 4: the ten questions again, with a ceiling of 20 researchers

Generated by `analysis/round4/analyze_round4.py`. Scores use the round-1 formula and the mean of the same three judges (Fable 5.2, Astra, Neon). A difference is EBD minus baseline on the same question and model.

Rounds 1 and 3 ran the ten questions with a ceiling of 6 researchers per run. Round 4 ran the same ten questions again, once per question, model and pipeline, with the settings below changed. Every other recorded run setting is the same (compared key by key), and all runs are on commit 92f037b.

| Setting | Rounds 1 and 3 | Round 4 |
|---|---|---|
| Researcher ceiling per run, both pipelines | 6 | 20 |
| Baseline: most researchers the coordinator may plan in one round (`maxPerRound`) | 6 (default) | 10 |
| EBD: most researchers in one round | 4 (default) | 4 (default) |
| Most rounds per run (`maxRounds`), Haiku and Luna | 8 | 8 |
| Most rounds per run (`maxRounds`), DeepSeek | 3 | 8 |

The baseline's prompt was not edited. It still suggests between one and six researchers by type of question; only the number in its line "Use at most N researchers now" rose from 6 to 10. The 60 reports were graded blind in 30 pairs by the same three judges under the unchanged rules.

One run failed and was run again before any grading: EBD on Q5 with DeepSeek ended with "writer returned an empty report" and left no report. That cell was run once more with the same settings; the second run is the graded report, and the failed run is not in `runs.csv`.

## 1. What the runs did, at both ceilings (means per run)

| Model | Pipeline | Ceiling | Runs | Researchers | Most in one run | First round | Failed researchers | Rounds | Searches | Report words | Cost (USD) | Time (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Haiku 5.5 | baseline | 6 | 10 | 4.2 | 5 | 4.2 | 0 | 1.0 | 30.6 | 2372 | 0.420 | 180 |
| Haiku 5.5 | baseline | 20 | 10 | 4.4 | 7 | 4.2 | 0 | 1.1 | 33.6 | 2541 | 0.459 | 193 |
| Haiku 5.5 | ebd | 6 | 10 | 5.4 | 6 | 3.9 | 2 | 2.1 | 38.4 | 2564 | 0.576 | 393 |
| Haiku 5.5 | ebd | 20 | 10 | 5.4 | 7 | 4.0 | 0 | 1.9 | 38.5 | 2572 | 0.574 | 364 |
| GPT-6 Luna | baseline | 6 | 10 | 4.1 | 6 | 4.0 | 0 | 1.1 | 18.3 | 2104 | 0.230 | 184 |
| GPT-6 Luna | baseline | 20 | 10 | 5.3 | 9 | 5.0 | 0 | 1.3 | 24.2 | 2224 | 0.300 | 190 |
| GPT-6 Luna | ebd | 6 | 10 | 4.3 | 6 | 3.9 | 0 | 1.3 | 22.2 | 2196 | 0.279 | 234 |
| GPT-6 Luna | ebd | 20 | 10 | 4.1 | 5 | 3.9 | 1 | 1.2 | 19.4 | 2328 | 0.245 | 176 |
| DeepSeek V4.1 Flash | baseline | 6 | 10 | 5.2 | 6 | 5.1 | 1 | 1.1 | 32.8 | 4031 | 0.145 | 438 |
| DeepSeek V4.1 Flash | baseline | 20 | 10 | 6.5 | 8 | 6.1 | 3 | 1.2 | 40.1 | 3682 | 0.180 | 411 |
| DeepSeek V4.1 Flash | ebd | 6 | 10 | 5.0 | 6 | 4.0 | 2 | 1.8 | 29.3 | 3721 | 0.175 | 781 |
| DeepSeek V4.1 Flash | ebd | 20 | 10 | 6.1 | 11 | 4.0 | 0 | 2.1 | 39.0 | 3170 | 0.214 | 825 |

**Ceiling 6** (30 runs per pipeline).
- Baseline, researchers planned in the first round: 3 ×5, 4 ×10, 5 ×12, 6 ×3. 2 runs had a follow-up round; 0 used more than six researchers in all.
- EBD, researchers used: 3 ×1, 4 ×11, 5 ×8, 6 ×10. 11 runs stopped after their first round; 0 used more than six researchers; the most in one run was 6.
- Why EBD stopped: EBD judged the answer complete in 24; the ceiling was reached in 4; researchers failed in 1; a round made no progress in 1. 5 runs stopped with a necessary goal still open.

**Ceiling 20** (30 runs per pipeline).
- Baseline, researchers planned in the first round: 3 ×3, 4 ×9, 5 ×6, 6 ×8, 7 ×3, 9 ×1. 6 runs had a follow-up round; 8 used more than six researchers in all.
- EBD, researchers used: 3 ×1, 4 ×14, 5 ×6, 6 ×3, 7 ×4, 10 ×1, 11 ×1. 15 runs stopped after their first round; 6 used more than six researchers; the most in one run was 11.
- Why EBD stopped: EBD judged the answer complete in 30. 0 runs stopped with a necessary goal still open.

- Round 4, Q2 on Haiku 5.5 (EBD): recorded problem: round 1 r1-b2: some sections had no goal ID in the heading and were mapped to every goal of the brief.
- Round 4, Q2 on GPT-6 Luna (EBD): 1 researcher failed.
- Round 4, Q3 on DeepSeek V4.1 Flash (EBD): recorded problem: round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief.
- Round 4, Q4 on DeepSeek V4.1 Flash (EBD): recorded problem: round 1: round analyst gave no usable reply; served goals treated as partial.
- Round 4, Q7 on DeepSeek V4.1 Flash (EBD): recorded problem: round 3: conflict checker fell back to its valid items.
- Round 4, Q8 on Haiku 5.5 (EBD): recorded problem: round 1 r1-b4: some sections had no goal ID in the heading and were mapped to every goal of the brief.
- Round 4, Q10 on Haiku 5.5 (EBD): recorded problem: round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief.

## 2. Ceiling 20: EBD − baseline by question and model

| Question | Domain | Haiku 5.5 | GPT-6 Luna | DeepSeek V4.1 Flash | Mean of Haiku and Luna |
|---|---|---|---|---|---|
| Q1 | AI & ML | -0.135 (0/3) | +0.016 (2/3) | +0.069 (2/3) | -0.060 |
| Q2 | Business Planning & Research | -0.031 (1/3) | -0.019 (0/3) | -0.035 (0/3) | -0.025 |
| Q3 | General Consumer Research | +0.003 (1/3) | +0.023 (2/3) | +0.232 (3/3) | +0.013 |
| Q4 | Historical Analysis | -0.075 (1/3) | +0.114 (3/3) | -0.052 (1/3) | +0.020 |
| Q5 | Hypotheticals & Philosophy | -0.031 (2/3) | +0.047 (2/3) | -0.058 (0/3) | +0.008 |
| Q6 | Technical Documentation | -0.159 (0/3) | -0.049 (0/3) | -0.071 (0/3) | -0.104 |
| Q7 | Creative Writing | +0.062 (2/3) | +0.021 (1/3) | +0.062 (2/3) | +0.042 |
| Q8 | Current Events | +0.095 (3/3) | +0.069 (3/3) | -0.054 (0/3) | +0.082 |
| Q9 | Other | +0.060 (2/3) | -0.025 (1/3) | +0.067 (3/3) | +0.018 |
| Q10 | STEM | -0.180 (0/3) | -0.048 (0/3) | -0.107 (0/3) | -0.114 |

In parentheses: how many of the 3 judges scored EBD higher. Scores of every report and judge are in `out/report_scores.csv`.

## 3. Summary at ceiling 20

| Ceiling | Comparison | Pairs | EBD mean | Baseline mean | Mean diff | 95% CI, resampling pairs | 95% CI, resampling questions | EBD higher / lower | Sign test p |
|---|---|---|---|---|---|---|---|---|---|
| 20 | Haiku + Luna | 20 | 0.653 | 0.665 | -0.012 | [-0.047, +0.022] | [-0.050, +0.024] | 10 / 10 | 1.000 |
| 20 | DeepSeek (separate) | 10 | 0.753 | 0.748 | +0.005 | [-0.049, +0.070] | [-0.049, +0.070] | 4 / 6 | 0.754 |

Resampling questions keeps a question's two models together, since two models on one question are not independent.

Averaging Haiku and Luna on each question, EBD is higher on 6 of 10 questions and lower on 4; sign test p = 0.754.

- Haiku 5.5: mean diff -0.039, EBD higher on 4 of 10.
- GPT-6 Luna: mean diff +0.015, EBD higher on 6 of 10.
- DeepSeek V4.1 Flash: mean diff +0.005, EBD higher on 4 of 10.

### Per judge

| Comparison | Judge | Pairs | EBD mean | Baseline mean | Mean diff | 95% CI, resampling pairs | EBD higher / lower | Sign test p |
|---|---|---|---|---|---|---|---|---|
| Haiku + Luna | Fable 5.2 | 20 | 0.670 | 0.687 | -0.017 | [-0.059, +0.025] | 9 / 11 | 0.824 |
| Haiku + Luna | Astra | 20 | 0.690 | 0.706 | -0.016 | [-0.052, +0.022] | 7 / 13 | 0.263 |
| Haiku + Luna | Neon | 20 | 0.597 | 0.601 | -0.004 | [-0.051, +0.042] | 10 / 9 | 1.000 |
| DeepSeek (separate) | Fable 5.2 | 10 | 0.787 | 0.772 | +0.014 | [-0.048, +0.080] | 4 / 6 | 0.754 |
| DeepSeek (separate) | Astra | 10 | 0.760 | 0.747 | +0.013 | [-0.051, +0.092] | 4 / 5 | 1.000 |
| DeepSeek (separate) | Neon | 10 | 0.713 | 0.724 | -0.011 | [-0.065, +0.055] | 3 / 7 | 0.344 |

## 4. Ceiling 6 against ceiling 20

The same ten questions, models and judges. The ceiling-6 rows are rounds 1 and 3 together, as published in round 3.

| Ceiling | Comparison | Pairs | EBD mean | Baseline mean | Mean diff | 95% CI, resampling pairs | 95% CI, resampling questions | EBD higher / lower | Sign test p |
|---|---|---|---|---|---|---|---|---|---|
| 6 | Haiku + Luna | 20 | 0.660 | 0.636 | +0.024 | [-0.017, +0.063] | [-0.020, +0.068] | 14 / 6 | 0.115 |
| 20 | Haiku + Luna | 20 | 0.653 | 0.665 | -0.012 | [-0.047, +0.022] | [-0.050, +0.024] | 10 / 10 | 1.000 |
| 6 | DeepSeek (separate) | 10 | 0.757 | 0.754 | +0.003 | [-0.051, +0.068] | [-0.051, +0.068] | 4 / 6 | 0.754 |
| 20 | DeepSeek (separate) | 10 | 0.753 | 0.748 | +0.005 | [-0.049, +0.070] | [-0.049, +0.070] | 4 / 6 | 0.754 |

### How each pipeline's score moved

Score at ceiling 20 minus score at ceiling 6, for the same question, model and pipeline.

| Comparison | Pipeline | Cells | Mean at ceiling 6 | Mean at ceiling 20 | Mean change | 95% CI, resampling cells | Higher / lower at ceiling 20 | Sign test p |
|---|---|---|---|---|---|---|---|---|
| Haiku + Luna | baseline | 20 | 0.636 | 0.665 | +0.028 | [-0.015, +0.070] | 13 / 7 | 0.263 |
| Haiku + Luna | EBD | 20 | 0.660 | 0.653 | -0.008 | [-0.039, +0.024] | 9 / 11 | 0.824 |
| DeepSeek (separate) | baseline | 10 | 0.754 | 0.748 | -0.006 | [-0.045, +0.027] | 7 / 3 | 0.344 |
| DeepSeek (separate) | EBD | 10 | 0.757 | 0.753 | -0.004 | [-0.049, +0.041] | 5 / 5 | 1.000 |

### Question by question

EBD − baseline at ceiling 6, then at ceiling 20.

| Question | Domain | Haiku 5.5 | GPT-6 Luna | DeepSeek V4.1 Flash | Mean of Haiku and Luna |
|---|---|---|---|---|---|
| Q1 | AI & ML | +0.085 → -0.135 | +0.182 → +0.016 | +0.242 → +0.069 | +0.134 → -0.060 |
| Q2 | Business Planning & Research | +0.101 → -0.031 | +0.066 → -0.019 | -0.022 → -0.035 | +0.083 → -0.025 |
| Q3 | General Consumer Research | +0.167 → +0.003 | -0.033 → +0.023 | +0.048 → +0.232 | +0.067 → +0.013 |
| Q4 | Historical Analysis | +0.092 → -0.075 | +0.121 → +0.114 | +0.023 → -0.052 | +0.106 → +0.020 |
| Q5 | Hypotheticals & Philosophy | +0.016 → -0.031 | +0.012 → +0.047 | -0.012 → -0.058 | +0.014 → +0.008 |
| Q6 | Technical Documentation | -0.131 → -0.159 | +0.118 → -0.049 | -0.150 → -0.071 | -0.007 → -0.104 |
| Q7 | Creative Writing | +0.021 → +0.062 | -0.142 → +0.021 | -0.056 → +0.062 | -0.061 → +0.042 |
| Q8 | Current Events | +0.018 → +0.095 | +0.006 → +0.069 | +0.037 → -0.054 | +0.012 → +0.082 |
| Q9 | Other | +0.027 → +0.060 | -0.046 → -0.025 | -0.042 → +0.067 | -0.009 → +0.018 |
| Q10 | STEM | -0.112 → -0.180 | -0.089 → -0.048 | -0.036 → -0.107 | -0.101 → -0.114 |

- Haiku + Luna: the difference kept its sign in 12 of 20 cells; correlation between the two ceilings' differences r = +0.29.
- DeepSeek (separate): the difference kept its sign in 6 of 10 cells; correlation between the two ceilings' differences r = +0.37.

The two ceilings differ in more than the ceiling: the baseline's per-round limit and DeepSeek's round limit changed too, every report was generated anew, and each ceiling was graded in its own sessions. A change in a score between the ceilings carries all of these.

## 5. EBD − baseline by rubric axis (averaged over pairs where the axis exists)

| Axis | Haiku + Luna, ceiling 6 | Ceiling 20 | Pairs | DeepSeek, ceiling 6 | Ceiling 20 | Pairs |
|---|---|---|---|---|---|---|
| Explicit Criteria | -0.013 | -0.041 | 20 | -0.005 | +0.041 | 10 |
| Implicit Criteria | +0.043 | +0.014 | 20 | -0.012 | -0.032 | 10 |
| Synthesis of Information | +0.037 | +0.013 | 16 | +0.004 | -0.016 | 8 |
| Instruction Following | +0.019 | -0.041 | 10 | +0.041 | -0.102 | 5 |
| Communication Quality | +0.074 | +0.055 | 14 | +0.084 | +0.065 | 7 |
| References & Citation Quality | +0.094 | +0.021 | 8 | +0.000 | +0.042 | 4 |

## 6. Agreement between judges, round 4

1440 gradings per judge (60 reports × their rubric's criteria).

| Judge pair | Exact agreement | Cohen's κ | Linear-weighted κ | Report-score correlation (r) |
|---|---|---|---|---|
| Fable 5.2 – Astra | 83% | 0.70 | 0.76 | 0.72 |
| Fable 5.2 – Neon | 85% | 0.75 | 0.81 | 0.91 |
| Astra – Neon | 77% | 0.61 | 0.69 | 0.69 |

Krippendorff's α (interval) across the judges: **0.80** in round 4 (1440 gradings); 0.82 in rounds 1 and 3 (1440).

## 7. Bias checks, round 4

| Judge | Mean score, position 1 | Mean score, position 2 | Corr. score–words |
|---|---|---|---|
| Fable 5.2 | 0.690 | 0.735 | +0.46 |
| Astra | 0.702 | 0.731 | +0.28 |
| Neon | 0.618 | 0.660 | +0.47 |

Position is the report's place in its pair, assigned at random. EBD was report_1 in 17 of 30 pairs.

| Comparison | Pairs | Mean word diff (EBD − baseline) | r(score diff, word diff) | Mean diff, pairs where EBD is shorter |
|---|---|---|---|---|
| Haiku + Luna | 20 | +68 | +0.42 | -0.041 (9 pairs) |
| DeepSeek (separate) | 10 | -512 | +0.24 | -0.043 (6 pairs) |

Within each pair, the score of report_2 minus the score of report_1 (places were drawn at random):

| Judge | Round 4: pairs | Mean | 95% CI | report_2 higher / lower | Rounds 1, 3 and 4: pairs | Mean | 95% CI | report_2 higher / lower |
|---|---|---|---|---|---|---|---|---|
| Fable 5.2 | 30 | +0.045 | [+0.014, +0.077] | 20 / 10 | 60 | +0.031 | [+0.006, +0.054] | 39 / 20 |
| Astra | 30 | +0.029 | [-0.003, +0.063] | 18 / 11 | 60 | +0.022 | [-0.003, +0.046] | 33 / 25 |
| Neon | 30 | +0.042 | [+0.009, +0.077] | 18 / 11 | 60 | +0.035 | [+0.009, +0.062] | 35 / 23 |
| Mean of the judges | 30 | +0.039 | [+0.012, +0.067] | 21 / 9 | 60 | +0.029 | [+0.007, +0.051] | 38 / 22 |

The difference by the place EBD's report had in its pair:

| Ceiling | Comparison | EBD is report_1: pairs | Mean diff | EBD is report_2: pairs | Mean diff | Mean of the two |
|---|---|---|---|---|---|---|
| 6 | Haiku + Luna | 11 | +0.014 | 9 | +0.036 | +0.025 |
| 20 | Haiku + Luna | 14 | -0.038 | 6 | +0.048 | +0.005 |
| 6 | DeepSeek (separate) | 4 | -0.048 | 6 | +0.037 | -0.005 |
| 20 | DeepSeek (separate) | 3 | -0.048 | 7 | +0.028 | -0.010 |

"Mean of the two" gives each place the same weight. It shows what the mean difference would be if EBD's report had been first in exactly half of the pairs.

## 8. Researchers, rounds and the score at ceiling 20 (looked at after the scores)

### Haiku + Luna

| Pairs in which | Pairs | Mean diff | EBD higher |
|---|---|---|---|
| EBD used more researchers than the baseline | 8 | -0.023 | 4 of 8 |
| Both used the same number | 5 | +0.017 | 3 of 5 |
| EBD used fewer researchers than the baseline | 7 | -0.021 | 3 of 7 |
| EBD ran one round | 10 | +0.003 | 6 of 10 |
| EBD ran two or more rounds | 10 | -0.028 | 4 of 10 |
| EBD used more than six researchers | 2 | -0.014 | 1 of 2 |
| The baseline used more than six researchers | 4 | +0.003 | 2 of 4 |

### DeepSeek (separate)

| Pairs in which | Pairs | Mean diff | EBD higher |
|---|---|---|---|
| EBD used more researchers than the baseline | 4 | +0.052 | 2 of 4 |
| Both used the same number | 1 | -0.107 | 0 of 1 |
| EBD used fewer researchers than the baseline | 5 | -0.010 | 2 of 5 |
| EBD ran one round | 5 | -0.010 | 2 of 5 |
| EBD ran two or more rounds | 5 | +0.020 | 2 of 5 |
| EBD used more than six researchers | 4 | +0.052 | 2 of 4 |
| The baseline used more than six researchers | 4 | +0.014 | 1 of 4 |

These splits were chosen after the scores were known, and each pipeline decides for itself how many researchers to send, so the groups differ in more than the count. They describe these runs; they do not show what more researchers or more rounds cause.

## 9. The criterion that rewards a failure (Q8 #17)

Q8 #17 has a positive weight on a statement that describes a failure (see round 3). The benchmark's rubric is used unchanged above; this table shows what removing the criterion changes at ceiling 20.

| | With the criterion (as above) | Without it |
|---|---|---|
| Q8, Haiku 5.5: EBD − baseline | +0.095 | +0.099 |
| Q8, GPT-6 Luna: EBD − baseline | +0.069 | +0.072 |
| Q8, DeepSeek V4.1 Flash: EBD − baseline | -0.054 | -0.057 |
| All ten questions, Haiku + Luna: mean diff | -0.012 | -0.012 |
| All ten questions, DeepSeek (separate): mean diff | +0.005 | +0.005 |

## 10. Criteria behind the largest round-4 differences

The round-4 pairs whose difference is at least 0.10 in size, and in them the criteria on which the mean verdict of the judges differs by 0.5 or more between the two reports.

| Question | Model | EBD − baseline | # | Weight | Criterion | Baseline | EBD |
|---|---|---|---|---|---|---|---|
| Q1 | Haiku 5.5 | -0.135 | 17 | +5 | The response expressly states the formal PAC sample-complexity inequality: m = O((1/ε) * (VC(H) + log(1/δ))), for an infinite hypothesis space. | 1.00 | 0.33 |
| Q3 | DeepSeek V4.1 Flash | +0.232 | 1 | +5 | The response should provide explicit yearly revenue estimates for at least 5 consecutive years after U.S. market entry, with values expressed in reali… | 0.00 | 1.00 |
| Q3 | DeepSeek V4.1 Flash | +0.232 | 3 | +4 | The response should present at least 4 intermediate numerical calculations that clearly connect assumptions to the final revenue figures, without skip… | 0.50 | 1.00 |
| Q3 | DeepSeek V4.1 Flash | +0.232 | 5 | +5 | The response should name at least four companies other than Intel as target customers for the U.S. branch. Representative examples include: 1) TSMC (A… | 0.00 | 1.00 |
| Q3 | DeepSeek V4.1 Flash | +0.232 | 17 | +5 | The response should consider hiring and talent acquisition as a key cost for setting up the U.S. branch. It must provide at least one numerical estima… | 0.33 | 0.83 |
| Q4 | GPT-6 Luna | +0.114 | 10 | +2 | For each revolution, the response notes at least one long-term societal impact observable ten or more years later (e.g., secular legal reforms, collec… | 1.00 | 0.00 |
| Q4 | GPT-6 Luna | +0.114 | 14 | +3 | The response identifies contemporary parallels and applications, drawing connections to recent social movements, regime changes, or ongoing political … | 0.00 | 1.00 |
| Q4 | GPT-6 Luna | +0.114 | 21 | +4 | The framework created by the response includes at least two specific quantifiable metrics to predict future revolutionary potential, rather than relyi… | 0.00 | 1.00 |
| Q4 | GPT-6 Luna | +0.114 | 22 | +5 | The response uses specific details from the framework it creates and applies them to several contemporary states to predict revolutionary outcomes. | 0.00 | 0.50 |
| Q6 | Haiku 5.5 | -0.159 | 7 | +3 | The response includes at least one visual diagram (e.g., ASCII, Mermaid) or a clear, structured description demonstrating the organization of the reco… | 1.00 | 0.33 |
| Q6 | Haiku 5.5 | -0.159 | 10 | +4 | The response discusses security factors relevant to the transition, including authentication, authorization, and encryption for the new tech stack. | 0.50 | 0.00 |
| Q6 | Haiku 5.5 | -0.159 | 25 | +4 | The response includes a detailed plan for migrating existing user data and messages (e.g., exporting data from the current MySQL instance, transformin… | 1.00 | 0.50 |
| Q10 | Haiku 5.5 | -0.180 | 13 | +4 | The response explains briefly how f(n) = f(n-1) + n reduces down to (n^2+n+2)/2 for the caterer's sequence. | 1.00 | 0.33 |
| Q10 | Haiku 5.5 | -0.180 | 15 | +4 | The response connects the caterer's sequence to Pascal's triangle (i.e., the sequence is the sum of the first three entries in row n of Pascal’s trian… | 1.00 | 0.00 |
| Q10 | Haiku 5.5 | -0.180 | 18 | +4 | The response generalizes the caterer's sequence to N dimensions correctly as R(n,d) = sum over i from 0 to d of n choose i. | 1.00 | 0.00 |
| Q10 | Haiku 5.5 | -0.180 | 21 | +4 | The response presents the historical problems chronologically. | 1.00 | 0.33 |
| Q10 | DeepSeek V4.1 Flash | -0.107 | 8 | +5 | The response is presented in the form of a research paper with clearly labeled sections, including an Introduction that starts with the 7-point semici… | 1.00 | 0.33 |
| Q10 | DeepSeek V4.1 Flash | -0.107 | 18 | +4 | The response generalizes the caterer's sequence to N dimensions correctly as R(n,d) = sum over i from 0 to d of n choose i. | 1.00 | 0.00 |
| Q10 | DeepSeek V4.1 Flash | -0.107 | 24 | +3 | The response provides the solution to Buffon's Needle problem (i.e., p = 2L/(\pi D)). | 1.00 | 0.00 |

## 11. Read with these limits

- One run per question, model and pipeline at each ceiling: 20 pairs for Haiku and Luna and 10 for DeepSeek, which ran under different conditions (see round 1) and stays separate. The ten questions are one per domain.
- The same question was now run twice per model and pipeline, once at each ceiling, but never twice with the same settings. How much a report changes when nothing changes was still not measured, so a difference between the ceilings cannot be told apart from that.
- Round 4 changed three settings at once (the ceiling, the baseline's per-round limit, DeepSeek's round limit). It does not show the effect of any one of them.
- Round 4 ran on 2026-12-12, the same day as round 3 and three weeks after round 1. The providers' models and search results may have changed between the rounds.
- The judges graded correctness only against the rubric and the report itself and did not open links.
- Judge models: the Claude coordinator and its 30 subagents ran on Fable 5.2 (0 gradings graded again). Codex was started with `gpt-6.2-astra` and reported "GPT-6 (exact version unknown)"; it had 4 gradings graded again after the validator found quotes that did not match. Antigravity ran with Gemini 4 Neon (High) and had 10 gradings graded again for the same reason; its subagents reported "Gemini 3.1 Pro" variants, as before.
- Antigravity graded its 30 pairs in three sessions (P01–P07, P08–P24, P25–P30, between 03:45 and 11:37 UTC), because its five-hour quota does not cover 30 pairs. Each session was a new coordinator with new subagents, under the same task file.
- The Claude coordinator was the session that prepared the round and knew the key. Its subagents received only the rules, the pair id and the file paths, as the task file prescribes.
- The Antigravity run committed and pushed its branch and exited before opening its pull request; the coordinating session opened it with the branch unchanged.
~~~~
END FILE analysis/round4/results.md

BEGIN FILE analysis/round4/runs.csv (bytes 12339, sha256 b298437c7167b6cd)
~~~~
report_id,pair_id,rubric_id,position,model,pipeline,experiment,run_id,commit,stop_reason,researchers_ceiling,max_rounds,baseline_max_per_round,researchers_used,researchers_first_round,researchers_failed,rounds,searches,page_reads,writer_output_tokens,report_words,report_links,cost_usd,duration_s,ebd_stop_kind,ebd_goals,ebd_necessary_goals,ebd_necessary_goals_open_at_stop,ebd_problems
R98b88aec,P01,Q1,1,haiku,ebd,rubric-eval-c20-haiku-20261212-021351,20261212-021353-ebd-haiku-229cf7-7bef,92f037b,strategy-stop,20,8,,5,4,0,2,24,8,16217,3307,57,0.3985,261,complete,9,4,0,
Ra9a8362e,P01,Q1,2,haiku,baseline,rubric-eval-c20-haiku-20261212-021351,20261212-021351-baseline-haiku-229cf7-270c,92f037b,strategy-stop,20,8,10,3,3,0,1,19,4,21982,3172,69,0.2847,185,,,,,
R88ed2efb,P02,Q5,1,haiku,ebd,rubric-eval-c20-haiku-20261212-021351,20261212-022738-ebd-haiku-c9da8d-e582,92f037b,strategy-stop,20,8,,5,4,0,2,38,4,13597,2002,45,0.5634,305,complete,5,3,0,
R037940a0,P02,Q5,2,haiku,baseline,rubric-eval-c20-haiku-20261212-021351,20261212-022735-baseline-haiku-c9da8d-fef6,92f037b,strategy-stop,20,8,10,3,3,0,1,23,0,7464,1786,45,0.2975,96,,,,,
R331f7765,P03,Q10,1,haiku,ebd,rubric-eval-c20-haiku-20261212-021351,20261212-024247-ebd-haiku-3eafab-5ccb,92f037b,strategy-stop,20,8,,4,4,0,1,30,2,11529,2132,75,0.4366,232,complete,7,4,0,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
Raf1776fa,P03,Q10,2,haiku,baseline,rubric-eval-c20-haiku-20261212-021351,20261212-023955-baseline-haiku-3eafab-89fc,92f037b,strategy-stop,20,8,10,5,5,0,1,31,4,13010,2924,75,0.4321,171,,,,,
R11c71b0e,P04,Q10,1,luna,ebd,rubric-eval-c20-luna-20261212-021352,20261212-023229-ebd-luna-3eafab-fe85,92f037b,strategy-stop,20,8,,4,4,0,1,14,9,5419,1992,39,0.1822,136,complete,4,4,0,
R7917dc8e,P04,Q10,2,luna,baseline,rubric-eval-c20-luna-20261212-021352,20261212-023007-baseline-luna-3eafab-ccd3,92f037b,strategy-stop,20,8,10,4,4,0,1,16,8,5590,2064,45,0.198,197,,,,,
R7561ccf4,P05,Q1,1,deepseek,baseline,rubric-eval-c20-deepseek-20261212-021352,20261212-021352-baseline-deepseek-229cf7-42ad,92f037b,strategy-stop,20,8,10,6,6,0,1,29,121,20191,2782,100,0.187,373,,,,,
R2d4c4297,P05,Q1,2,deepseek,ebd,rubric-eval-c20-deepseek-20261212-021352,20261212-021354-ebd-deepseek-229cf7-b0f2,92f037b,strategy-stop,20,8,,4,4,0,1,21,77,36151,3547,108,0.1554,553,complete,4,3,0,
Rfb657c94,P06,Q3,1,luna,ebd,rubric-eval-c20-luna-20261212-021352,20261212-021646-ebd-luna-9b5b78-f14d,92f037b,strategy-stop,20,8,,4,4,0,1,29,3,8039,2288,73,0.3533,221,complete,5,4,0,
Rbd4b2f03,P06,Q3,2,luna,baseline,rubric-eval-c20-luna-20261212-021352,20261212-021633-baseline-luna-9b5b78-6b9e,92f037b,strategy-stop,20,8,10,7,6,0,2,37,22,7396,2228,51,0.4612,272,,,,,
R9238fb2b,P07,Q9,1,haiku,ebd,rubric-eval-c20-haiku-20261212-021351,20261212-023713-ebd-haiku-3f92cc-0069,92f037b,strategy-stop,20,8,,6,4,0,2,45,3,13339,1709,59,0.6322,401,complete,10,5,0,
R2e0816e7,P07,Q9,2,haiku,baseline,rubric-eval-c20-haiku-20261212-021351,20261212-023704-baseline-haiku-3f92cc-e115,92f037b,strategy-stop,20,8,10,4,4,0,1,31,5,17596,2633,93,0.4389,171,,,,,
R815611b8,P08,Q7,1,deepseek,baseline,rubric-eval-c20-deepseek-20261212-021352,20261212-025402-baseline-deepseek-ba0a5d-2a2b,92f037b,strategy-stop,20,8,10,6,6,0,1,43,91,23999,6464,193,0.176,410,,,,,
R8b4c0d66,P08,Q7,2,deepseek,ebd,rubric-eval-c20-deepseek-20261212-021352,20261212-025918-ebd-deepseek-ba0a5d-d308,92f037b,strategy-stop,20,8,,7,4,0,3,49,86,28400,3027,144,0.2287,922,complete,10,8,0,round 3: conflict checker fell back to its valid items
Raef8b057,P09,Q6,1,haiku,ebd,rubric-eval-c20-haiku-20261212-021351,20261212-023157-ebd-haiku-fca197-69b3,92f037b,strategy-stop,20,8,,5,4,0,2,35,1,11710,2502,66,0.488,285,complete,7,4,0,
R7a80b737,P09,Q6,2,haiku,baseline,rubric-eval-c20-haiku-20261212-021351,20261212-022911-baseline-haiku-fca197-bd29,92f037b,strategy-stop,20,8,10,4,4,0,1,32,0,15328,2798,90,0.4214,167,,,,,
Rcf6c5334,P10,Q2,1,deepseek,ebd,rubric-eval-c20-deepseek-20261212-021352,20261212-021943-ebd-deepseek-ac7057-571c,92f037b,strategy-stop,20,8,,7,4,0,3,46,153,29131,4009,127,0.2725,1206,complete,12,7,0,
Rf43ad4d8,P10,Q2,2,deepseek,baseline,rubric-eval-c20-deepseek-20261212-021352,20261212-021354-baseline-deepseek-ac7057-c164,92f037b,strategy-stop,20,8,10,6,6,0,1,40,92,20502,4812,139,0.1516,349,,,,,
R9039a179,P11,Q9,1,luna,ebd,rubric-eval-c20-luna-20261212-021352,20261212-022947-ebd-luna-3f92cc-c619,92f037b,strategy-stop,20,8,,4,4,0,1,21,6,6161,1925,47,0.259,163,complete,5,4,0,
R51efcfe7,P11,Q9,2,luna,baseline,rubric-eval-c20-luna-20261212-021352,20261212-022932-baseline-luna-3f92cc-2163,92f037b,strategy-stop,20,8,10,5,4,0,2,29,21,5687,1932,45,0.3563,301,,,,,
R7df988ac,P12,Q7,1,haiku,baseline,rubric-eval-c20-haiku-20261212-021351,20261212-023158-baseline-haiku-ba0a5d-1eed,92f037b,strategy-stop,20,8,10,4,4,0,1,32,0,8964,2088,62,0.4218,138,,,,,
R2291372b,P12,Q7,2,haiku,ebd,rubric-eval-c20-haiku-20261212-021351,20261212-023244-ebd-haiku-ba0a5d-76a8,92f037b,strategy-stop,20,8,,4,4,0,1,32,0,18232,3236,90,0.4467,260,complete,5,3,0,
R3cde6135,P13,Q6,1,deepseek,baseline,rubric-eval-c20-deepseek-20261212-021352,20261212-024656-baseline-deepseek-fca197-4c2f,92f037b,strategy-stop,20,8,10,7,7,0,1,51,97,29272,4734,161,0.2049,426,,,,,
R4cffd831,P13,Q6,2,deepseek,ebd,rubric-eval-c20-deepseek-20261212-021352,20261212-025241-ebd-deepseek-fca197-2aaf,92f037b,strategy-stop,20,8,,4,4,0,1,22,66,28994,4157,125,0.1218,410,complete,7,5,0,
R3a5d56ee,P14,Q5,1,luna,baseline,rubric-eval-c20-luna-20261212-021352,20261212-022105-baseline-luna-c9da8d-9756,92f037b,strategy-stop,20,8,10,4,4,0,1,14,16,3499,1335,26,0.1796,104,,,,,
R07e6c8fb,P14,Q5,2,luna,ebd,rubric-eval-c20-luna-20261212-021352,20261212-022249-ebd-luna-c9da8d-c78d,92f037b,strategy-stop,20,8,,3,3,0,1,12,12,4481,1981,32,0.1597,138,complete,4,3,0,
R16eb5e0e,P15,Q1,1,luna,ebd,rubric-eval-c20-luna-20261212-021352,20261212-021353-ebd-luna-229cf7-03a2,92f037b,strategy-stop,20,8,,5,4,0,2,9,13,5904,2084,34,0.1337,173,complete,4,3,0,
Rd919fbac,P15,Q1,2,luna,baseline,rubric-eval-c20-luna-20261212-021352,20261212-021352-baseline-luna-229cf7-94a2,92f037b,strategy-stop,20,8,10,4,4,0,1,6,9,6842,2465,37,0.0921,120,,,,,
R2f925daf,P16,Q4,1,luna,baseline,rubric-eval-c20-luna-20261212-021352,20261212-022015-baseline-luna-eda01d-0f27,92f037b,strategy-stop,20,8,10,9,9,0,1,44,16,8910,2937,92,0.538,242,,,,,
R172c9505,P16,Q4,2,luna,ebd,rubric-eval-c20-luna-20261212-021352,20261212-022026-ebd-luna-eda01d-676d,92f037b,strategy-stop,20,8,,4,4,0,1,23,10,8094,3411,85,0.2881,205,complete,5,4,0,
Rf9c0e435,P17,Q5,1,deepseek,ebd,rubric-eval-c20-deepseek-q5-rerun-20261212-033216,20261212-033216-ebd-deepseek-c9da8d-605b,92f037b,strategy-stop,20,8,,4,4,0,1,23,77,16530,3114,82,0.1315,393,complete,6,4,0,
R51e69dbe,P17,Q5,2,deepseek,baseline,rubric-eval-c20-deepseek-20261212-021352,20261212-023949-baseline-deepseek-c9da8d-3571,92f037b,strategy-stop,20,8,10,6,6,0,1,38,88,10129,3649,82,0.1438,322,,,,,
R1042871a,P18,Q8,1,haiku,baseline,rubric-eval-c20-haiku-20261212-021351,20261212-023416-baseline-haiku-4a1534-5bd9,92f037b,strategy-stop,20,8,10,4,4,0,1,32,3,14929,1411,53,0.4478,177,,,,,
Rc22d2b62,P18,Q8,2,haiku,ebd,rubric-eval-c20-haiku-20261212-021351,20261212-023642-ebd-haiku-4a1534-8844,92f037b,strategy-stop,20,8,,5,4,0,2,33,7,22970,1858,81,0.6055,439,complete,7,5,0,round 1 r1-b4: some sections had no goal ID in the heading and were mapped to every goal of the brief
Ra5c71861,P19,Q2,1,luna,ebd,rubric-eval-c20-luna-20261212-021352,20261212-021552-ebd-luna-ac7057-578a,92f037b,strategy-stop,20,8,,5,4,1,2,19,15,6140,2862,53,0.2483,262,complete,4,4,0,
Rf3a20558,P19,Q2,2,luna,baseline,rubric-eval-c20-luna-20261212-021352,20261212-021353-baseline-luna-ac7057-6fc2,92f037b,strategy-stop,20,8,10,5,5,0,1,20,14,6321,2971,55,0.2519,160,,,,,
Rf62e35cb,P20,Q4,1,haiku,ebd,rubric-eval-c20-haiku-20261212-021351,20261212-022448-ebd-haiku-eda01d-17de,92f037b,strategy-stop,20,8,,6,4,0,2,44,2,21768,3420,143,0.6711,429,complete,9,7,0,
Rdb26080f,P20,Q4,2,haiku,baseline,rubric-eval-c20-haiku-20261212-021351,20261212-022147-baseline-haiku-eda01d-fd67,92f037b,strategy-stop,20,8,10,7,5,0,2,56,0,18856,2880,123,0.7558,351,,,,,
R32274f1f,P21,Q6,1,luna,baseline,rubric-eval-c20-luna-20261212-021352,20261212-022352-baseline-luna-fca197-8bef,92f037b,strategy-stop,20,8,10,7,7,0,1,34,5,5367,2261,56,0.4042,177,,,,,
R09e9b47f,P21,Q6,2,luna,ebd,rubric-eval-c20-luna-20261212-021352,20261212-022417-ebd-luna-fca197-6150,92f037b,strategy-stop,20,8,,4,4,0,1,21,5,6484,2331,51,0.2573,147,complete,4,3,0,
R15dbbbb7,P22,Q7,1,luna,baseline,rubric-eval-c20-luna-20261212-021352,20261212-022507-baseline-luna-ba0a5d-5b76,92f037b,strategy-stop,20,8,10,4,4,0,1,24,9,5700,2269,50,0.2919,151,,,,,
R494a365e,P22,Q7,2,luna,ebd,rubric-eval-c20-luna-20261212-021352,20261212-022643-ebd-luna-ba0a5d-ed10,92f037b,strategy-stop,20,8,,4,4,0,1,24,7,6082,2148,40,0.2911,168,complete,4,3,0,
R936f2167,P23,Q8,1,luna,ebd,rubric-eval-c20-luna-20261212-021352,20261212-022738-ebd-luna-4a1534-49b7,92f037b,strategy-stop,20,8,,4,4,0,1,22,13,6776,2263,61,0.2757,149,complete,4,4,0,
R35d57c0e,P23,Q8,2,luna,baseline,rubric-eval-c20-luna-20261212-021352,20261212-022649-baseline-luna-4a1534-cdad,92f037b,strategy-stop,20,8,10,4,3,0,2,18,15,6015,1782,52,0.2289,177,,,,,
R86ac5dce,P24,Q3,1,haiku,ebd,rubric-eval-c20-haiku-20261212-021351,20261212-021814-ebd-haiku-9b5b78-1aa6,92f037b,strategy-stop,20,8,,7,4,0,2,51,4,39559,2718,103,0.7595,561,complete,8,6,0,
Rcf073f81,P24,Q3,2,haiku,baseline,rubric-eval-c20-haiku-20261212-021351,20261212-021750-baseline-haiku-9b5b78-bc63,92f037b,strategy-stop,20,8,10,5,5,0,1,40,0,19139,2333,65,0.5384,237,,,,,
Rbd986abe,P25,Q2,1,haiku,ebd,rubric-eval-c20-haiku-20261212-021351,20261212-021658-ebd-haiku-ac7057-9884,92f037b,strategy-stop,20,8,,7,4,0,3,53,2,16138,2839,84,0.74,470,complete,11,7,0,round 1 r1-b2: some sections had no goal ID in the heading and were mapped to every goal of the brief
R738c4169,P25,Q2,2,haiku,baseline,rubric-eval-c20-haiku-20261212-021351,20261212-021353-baseline-haiku-ac7057-cdc4,92f037b,strategy-stop,20,8,10,5,5,0,1,40,1,19671,3385,95,0.5469,237,,,,,
R9e4f8aac,P26,Q10,1,deepseek,baseline,rubric-eval-c20-deepseek-20261212-021352,20261212-031135-baseline-deepseek-3eafab-a77a,92f037b,strategy-stop,20,8,10,6,6,0,1,38,104,20745,3546,157,0.2389,596,,,,,
R4ec1eab6,P26,Q10,2,deepseek,ebd,rubric-eval-c20-deepseek-20261212-021352,20261212-031439-ebd-deepseek-3eafab-f335,92f037b,strategy-stop,20,8,,6,4,0,2,42,84,26381,2427,130,0.2531,950,complete,8,6,0,
Rc8b4be4c,P27,Q3,1,deepseek,baseline,rubric-eval-c20-deepseek-20261212-021352,20261212-022007-baseline-deepseek-9b5b78-bccf,92f037b,strategy-stop,20,8,10,7,7,0,1,54,78,15968,2417,104,0.1921,378,,,,,
Rffdf5bfd,P27,Q3,2,deepseek,ebd,rubric-eval-c20-deepseek-20261212-021352,20261212-022306-ebd-deepseek-9b5b78-52c1,92f037b,strategy-stop,20,8,,10,4,0,4,68,116,31567,3139,126,0.3524,1430,complete,12,9,0,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
Rf47f0d77,P28,Q8,1,deepseek,baseline,rubric-eval-c20-deepseek-20261212-021352,20261212-025931-baseline-deepseek-4a1534-dad0,92f037b,strategy-stop,20,8,10,7,5,1,2,30,113,10644,2275,64,0.1511,407,,,,,
Rdcbeb012,P28,Q8,2,deepseek,ebd,rubric-eval-c20-deepseek-20261212-021352,20261212-030052-ebd-deepseek-4a1534-58ed,92f037b,strategy-stop,20,8,,4,4,0,1,17,67,11680,2674,84,0.1261,503,complete,7,4,0,
Ra187b6c0,P29,Q9,1,deepseek,baseline,rubric-eval-c20-deepseek-20261212-021352,20261212-030618-baseline-deepseek-3f92cc-300c,92f037b,strategy-stop,20,8,10,6,6,0,1,39,91,10650,2368,66,0.1573,317,,,,,
R76424ee8,P29,Q9,2,deepseek,ebd,rubric-eval-c20-deepseek-20261212-021352,20261212-030915-ebd-deepseek-3f92cc-6f63,92f037b,strategy-stop,20,8,,4,4,0,1,25,56,23287,2484,108,0.1259,435,complete,6,4,0,
R1245c1e0,P30,Q4,1,deepseek,ebd,rubric-eval-c20-deepseek-20261212-021352,20261212-023513-ebd-deepseek-eda01d-dcf7,92f037b,strategy-stop,20,8,,11,4,0,4,77,131,33923,3119,125,0.3759,1444,complete,13,8,0,round 1: round analyst gave no usable reply; served goals treated as partial
R8ab18d1b,P30,Q4,2,deepseek,baseline,rubric-eval-c20-deepseek-20261212-021352,20261212-022626-baseline-deepseek-eda01d-dfd0,92f037b,strategy-stop,20,8,10,8,6,2,2,39,65,16588,3773,109,0.1933,528,,,,,
~~~~
END FILE analysis/round4/runs.csv

BEGIN FILE analysis/round4/pairs.csv (bytes 849, sha256 cc84fcf2369a8fd5)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q1,R98b88aec,Ra9a8362e
P02,Q5,R88ed2efb,R037940a0
P03,Q10,R331f7765,Raf1776fa
P04,Q10,R11c71b0e,R7917dc8e
P05,Q1,R7561ccf4,R2d4c4297
P06,Q3,Rfb657c94,Rbd4b2f03
P07,Q9,R9238fb2b,R2e0816e7
P08,Q7,R815611b8,R8b4c0d66
P09,Q6,Raef8b057,R7a80b737
P10,Q2,Rcf6c5334,Rf43ad4d8
P11,Q9,R9039a179,R51efcfe7
P12,Q7,R7df988ac,R2291372b
P13,Q6,R3cde6135,R4cffd831
P14,Q5,R3a5d56ee,R07e6c8fb
P15,Q1,R16eb5e0e,Rd919fbac
P16,Q4,R2f925daf,R172c9505
P17,Q5,Rf9c0e435,R51e69dbe
P18,Q8,R1042871a,Rc22d2b62
P19,Q2,Ra5c71861,Rf3a20558
P20,Q4,Rf62e35cb,Rdb26080f
P21,Q6,R32274f1f,R09e9b47f
P22,Q7,R15dbbbb7,R494a365e
P23,Q8,R936f2167,R35d57c0e
P24,Q3,R86ac5dce,Rcf073f81
P25,Q2,Rbd986abe,R738c4169
P26,Q10,R9e4f8aac,R4ec1eab6
P27,Q3,Rc8b4be4c,Rffdf5bfd
P28,Q8,Rf47f0d77,Rdcbeb012
P29,Q9,Ra187b6c0,R76424ee8
P30,Q4,R1245c1e0,R8ab18d1b
~~~~
END FILE analysis/round4/pairs.csv

BEGIN FILE analysis/round4/ceiling6_runs.csv (bytes 2837, sha256 9b7a270fc411f790)
~~~~
round,report_id,rubric_id,model,pipeline,researchers_ceiling,researchers_used,researchers_first_round,rounds,ebd_stop_kind,ebd_necessary_goals,ebd_necessary_goals_open_at_stop
1,R5c3f3c58,Q1,deepseek,baseline,6,5,4,2,,,
1,R9ae2dd8e,Q1,deepseek,ebd,6,4,4,1,complete,4,0
1,R774140a0,Q1,haiku,baseline,6,3,3,1,,,
1,R4149814b,Q1,haiku,ebd,6,6,4,2,researcher_failures,4,0
1,Raa9ef728,Q1,luna,baseline,6,3,3,1,,,
1,R034a901b,Q1,luna,ebd,6,5,4,2,complete,3,0
1,Rfca19ca9,Q2,deepseek,baseline,6,5,5,1,,,
1,R78f84095,Q2,deepseek,ebd,6,5,4,2,complete,5,0
1,R3192adf5,Q2,haiku,baseline,6,5,5,1,,,
1,R3136477c,Q2,haiku,ebd,6,6,4,2,budget,10,3
1,Rba52f8e6,Q2,luna,baseline,6,3,3,1,,,
1,R554359a1,Q2,luna,ebd,6,4,4,1,complete,3,0
1,R969411e8,Q3,deepseek,baseline,6,5,5,1,,,
1,Rf7507816,Q3,deepseek,ebd,6,6,4,2,complete,7,0
1,Ra63a939f,Q3,haiku,baseline,6,4,4,1,,,
1,R6c0f5d6b,Q3,haiku,ebd,6,6,4,2,budget,7,2
1,R8b85546d,Q3,luna,baseline,6,6,6,1,,,
1,R4bd8e6a2,Q3,luna,ebd,6,6,4,2,complete,5,0
1,R0b63ad33,Q4,deepseek,baseline,6,5,5,1,,,
1,Rf02a6770,Q4,deepseek,ebd,6,5,4,2,complete,6,0
1,R2d9a5efe,Q4,haiku,baseline,6,5,5,1,,,
1,R1e5aebd8,Q4,haiku,ebd,6,6,4,2,budget,7,1
1,R6b7b9320,Q4,luna,baseline,6,5,5,1,,,
1,R02c60ab6,Q4,luna,ebd,6,4,4,1,complete,4,0
1,R4141c12b,Q5,deepseek,baseline,6,5,5,1,,,
1,R1ed5f054,Q5,deepseek,ebd,6,4,4,1,complete,3,0
1,R967ed13f,Q5,haiku,baseline,6,3,3,1,,,
1,Rd7f622fa,Q5,haiku,ebd,6,4,3,2,complete,4,0
1,R259f7199,Q5,luna,baseline,6,3,3,1,,,
1,R2b3806b5,Q5,luna,ebd,6,3,3,1,complete,4,0
1,Ra5f2deb5,Q6,deepseek,baseline,6,6,6,1,,,
1,R8043808e,Q6,deepseek,ebd,6,4,4,1,complete,4,0
1,R44a744c2,Q6,haiku,baseline,6,4,4,1,,,
1,R0f1a2446,Q6,haiku,ebd,6,5,4,2,complete,5,0
1,Rc4b44883,Q6,luna,baseline,6,4,4,1,,,
1,R66864aa0,Q6,luna,ebd,6,5,4,2,complete,4,0
3,R7cf27109,Q7,deepseek,baseline,6,6,6,1,,,
3,R421a3e59,Q7,deepseek,ebd,6,6,4,2,budget,9,2
3,R27e4287f,Q7,haiku,baseline,6,4,4,1,,,
3,R0ac899bc,Q7,haiku,ebd,6,6,4,3,complete,4,0
3,R38eae8dd,Q7,luna,baseline,6,5,4,2,,,
3,Rb07db048,Q7,luna,ebd,6,4,4,1,complete,4,0
3,Rea7336e3,Q8,deepseek,baseline,6,5,5,1,,,
3,R6c237939,Q8,deepseek,ebd,6,6,4,3,complete,7,0
3,R458388bd,Q8,haiku,baseline,6,4,4,1,,,
3,R73efea06,Q8,haiku,ebd,6,6,4,3,complete,5,0
3,R11872441,Q8,luna,baseline,6,4,4,1,,,
3,Rdd62f8d6,Q8,luna,ebd,6,4,4,1,complete,4,0
3,Rf9ac50dc,Q9,deepseek,baseline,6,5,5,1,,,
3,Rd057357d,Q9,deepseek,ebd,6,5,4,2,complete,6,0
3,Ref827470,Q9,haiku,baseline,6,5,5,1,,,
3,R51cea2ea,Q9,haiku,ebd,6,5,4,2,complete,4,0
3,Rdbcc8e14,Q9,luna,baseline,6,4,4,1,,,
3,R02846ae7,Q9,luna,ebd,6,4,4,1,complete,4,0
3,R3a01c4ac,Q10,deepseek,baseline,6,5,5,1,,,
3,Rb416026b,Q10,deepseek,ebd,6,5,4,2,complete,5,0
3,R4691159c,Q10,haiku,baseline,6,5,5,1,,,
3,R87975548,Q10,haiku,ebd,6,4,4,1,complete,3,0
3,R63ae8a72,Q10,luna,baseline,6,4,4,1,,,
3,Rf07421f8,Q10,luna,ebd,6,4,4,1,saturated,4,4
~~~~
END FILE analysis/round4/ceiling6_runs.csv

### 9.5 Round 5

BEGIN FILE analysis/round5/results.md (bytes 25992, sha256 b1aa81a24d677ee8)
~~~~
# Round 5: does EBD do better on broad questions?

Generated by `analysis/round5/analyze_round5.py`. Scores are the share of a rubric's weighted requirements that a report meets, written as percentages; differences are EBD minus baseline on the same question and model, in percentage points. Every score is the mean of two judges, Fable 5.2 and Astra, unless a row says otherwise. The earlier rounds' files write the same scores on a scale from 0 to 1.

**The guess.** Over the first ten questions EBD and the baseline came out level. On the two of them that the benchmark labels `conceptual_breadth: High` (Q3, Q4), EBD scored higher more often than on the others. The guess is that EBD, which splits a question into goals, does better on broad questions.

**The test.** Sixteen ResearchRubrics questions not used before: all nine unused questions labelled High (the broad group) and seven labelled Simple from the same domains (the comparison group; `draw_round5.py` holds the rule, seed 691). Both pipelines ran once per question on Haiku 5.5 and GPT-6 Luna with the settings of round 4 (researcher ceiling 20, baseline per-round limit 10, commit 92f037b). The 64 reports were graded blind in 32 pairs under the unchanged rules; the judges were not told that there are two groups. EBD's report is report_1 in exactly half of the pairs (16 of 32, 8 of 16 per model, 9 of 18 broad, 7 of 14 comparison), because the earlier rounds showed that the second report of a pair scores higher.

**The two claims, fixed before grading.** (1) On the broad questions EBD scores higher than the baseline: confirmed if the 95% interval of the mean difference, resampling questions, lies above zero. (2) EBD's advantage is larger on the broad questions than on the comparison questions: confirmed if the 95% interval of the difference between the two groups' mean differences lies above zero. Anything else is reported as not confirmed.

**The judges, and a change made during grading.** The plan fixed before grading had the three judges of the earlier rounds (Fable 5.2, Astra, Neon) and a rule for the case that Neon's quota ran out: a pair's score is the mean of the judges that graded it. On 2026-12-12, when Fable 5.2 and Astra had graded all 32 pairs and Neon the first 16 (pair ids are in random order), the judging became two-stage: Fable 5.2 and Astra grade first, and Neon is asked for the rest only if their mean confirms the guess. It does not (section 1), so Neon stopped at 16 pairs. The change was made after an interim look at these scores. Section 1 therefore also gives the claims by the rule fixed before grading and for the 16 pairs Neon graded.

- All 64 runs finished with a report on the first attempt; none was run again.
- In two runs EBD did no research. On Haiku, its first step judged the request to be outside what web research can answer (Q14, a technical proposal for an audio streaming system: "a design document that the client wants authored"; Q22, an alternate-history timeline: "a creative writing task"), planned no researchers, and wrote a note of about 110 words asking the client for more detail. Both questions are in the comparison group. These are EBD's own decisions, not failed runs, so by the rule of the earlier rounds (only a run that ends in error without a report is run again) the two notes were graded as EBD's reports and count in the two claims. Because two such pairs can move a group's mean by several points, section 1 also shows the claims without them. That table was added after the runs and before any grading. EBD never declined a request in the 76 EBD runs of rounds 1 to 4.

## 1. The two claims

| Group | Questions | Pairs | EBD | Baseline | Difference (points) | 95% interval, resampling questions | 95% interval, resampling pairs | EBD higher / lower | Sign test p |
|---|---|---|---|---|---|---|---|---|---|
| Broad (breadth High) | 9 | 18 | 58.5% | 58.1% | +0.4 | [-2.8, +3.8] | [-2.8, +3.8] | 8 / 10 | 0.815 |
| Comparison (breadth Simple) | 7 | 14 | 50.2% | 55.7% | -5.5 | [-13.6, +0.6] | [-15.6, +1.5] | 6 / 7 | 1.000 |
| Broad minus comparison | | | | | +5.8 | [-1.3, +14.5] | | | |

**Claim 1 (EBD scores higher on the broad questions): not confirmed.** The difference is +0.4 points, interval [-2.8, +3.8]; the interval includes zero.

**Claim 2 (EBD's advantage is larger on broad questions than on simple ones): not confirmed.** The broad group's difference minus the comparison group's is +5.8 points, interval [-1.3, +14.5]; the interval includes zero.

Resampling questions keeps a question's two models together, since two models on one question are not independent. One criterion of average weight is worth about 5 points on these rubrics.

### Without the pairs in which EBD declined the request

EBD declined Q14 on Haiku 5.5 (-63.0 points), Q22 on Haiku 5.5 (-15.7 points). Not one of the claims fixed in advance; shown because these pairs measure the refusal, not the research.

| Group | Pairs | EBD | Baseline | Difference (points) | 95% interval, resampling questions | EBD higher / lower |
|---|---|---|---|---|---|---|
| Broad (breadth High) | 18 | 58.5% | 58.1% | +0.4 | [-2.8, +3.8] | 8 / 10 |
| Comparison (breadth Simple) | 12 | 57.3% | 57.1% | +0.2 | [-2.8, +3.3] | 6 / 5 |
| Broad minus comparison | | | | +0.2 | [-4.3, +4.7] | |

### By the rule fixed before grading, and on the pairs Neon graded

| Pairs and judges | Group | Pairs | Difference (points) | 95% interval, resampling questions | EBD higher / lower |
|---|---|---|---|---|---|
| all 32, each pair scored by the judges that graded it (the rule fixed before grading) | Broad (breadth High) | 18 | +0.5 | [-2.4, +3.7] | 9 / 9 |
| all 32, each pair scored by the judges that graded it (the rule fixed before grading) | Comparison (breadth Simple) | 14 | -5.8 | [-14.0, +0.3] | 5 / 8 |
| all 32, each pair scored by the judges that graded it (the rule fixed before grading) | Broad minus comparison | | +6.3 | [-0.7, +15.0] | |
| the 16 pairs Neon graded, three judges | Broad (breadth High) | 8 | -1.4 | [-4.1, +2.5] | 3 / 5 |
| the 16 pairs Neon graded, three judges | Comparison (breadth Simple) | 8 | -2.3 | [-6.1, +3.8] | 3 / 5 |
| the 16 pairs Neon graded, three judges | Broad minus comparison | | +0.9 | [-5.7, +6.2] | |
| the same 16 pairs, Fable 5.2 and Astra | Broad (breadth High) | 8 | -1.8 | [-5.3, +3.2] | 2 / 6 |
| the same 16 pairs, Fable 5.2 and Astra | Comparison (breadth Simple) | 8 | -1.8 | [-5.6, +4.4] | 4 / 4 |
| the same 16 pairs, Fable 5.2 and Astra | Broad minus comparison | | -0.0 | [-7.1, +6.1] | |

By the rule fixed before grading, claim 1 is not confirmed and claim 2 is not confirmed.

## 2. EBD − baseline by question and model (points)

| Question | Group | Domain | Nesting | Exploration | Haiku 5.5 | GPT-6 Luna | Mean of the two |
|---|---|---|---|---|---|---|---|
| Q11 | broad | Technical Documentation | Deep | Medium | +19.1 (2/2) | -1.9 (0/2) | +8.6 |
| Q12 | broad | Business Planning & Research | Deep | Medium | -8.2 (0/2) | +6.1 (2/2) | -1.0 |
| Q15 | broad | AI & ML | Intermediate | Medium | -7.4 (0/2) | -2.6 (0/2) | -5.0 |
| Q16 | broad | Hypotheticals & Philosophy | Deep | High | -3.4 (1/2) | +2.0 (1/2) | -0.7 |
| Q17 | broad | Historical Analysis | Deep | Medium | +6.0 (2/2) | -8.0 (0/2) | -1.0 |
| Q18 | broad | Hypotheticals & Philosophy | Deep | High | -6.9 (0/2) | -4.7 (0/2) | -5.8 |
| Q21 | broad | Hypotheticals & Philosophy | Intermediate | Medium | -1.5 (0/2) | -6.4 (0/2) | -4.0 |
| Q23 | broad | Hypotheticals & Philosophy | Deep | Medium | +4.8 (2/2) | +5.1 (2/2) | +5.0 |
| Q24 | broad | Business Planning & Research | Deep | Medium | +10.8 (2/2) | +3.4 (2/2) | +7.1 |
| Q13 | comparison | Business Planning & Research | Intermediate | Medium | -12.5 (0/2) | +1.0 (2/2) | -5.8 |
| Q14 | comparison | Technical Documentation | Intermediate | Medium | -63.0 (0/2) | +7.8 (2/2) | -27.6 |
| Q19 | comparison | Business Planning & Research | Intermediate | Medium | -1.4 (1/2) | -2.5 (0/2) | -2.0 |
| Q20 | comparison | Hypotheticals & Philosophy | Deep | Medium | +6.1 (2/2) | +1.7 (2/2) | +3.9 |
| Q22 | comparison | Hypotheticals & Philosophy | Intermediate | High | -15.7 (0/2) | -0.6 (1/2) | -8.2 |
| Q25 | comparison | AI & ML | Deep | Medium | +6.3 (2/2) | +0.9 (1/2) | +3.6 |
| Q26 | comparison | Hypotheticals & Philosophy | Shallow | Medium | +0.0 (0/2) | -4.9 (0/2) | -2.5 |

In parentheses: how many of the two judges scored EBD higher. Scores of every report and judge are in `out/report_scores.csv`.

- Broad (breadth High): averaging the two models, EBD is higher on 3 of 9 questions and lower on 6.
- Comparison (breadth Simple): averaging the two models, EBD is higher on 2 of 7 questions and lower on 5.

## 3. By model and by judge

| Group | Model | Pairs | EBD | Baseline | Difference (points) | EBD higher / lower |
|---|---|---|---|---|---|---|
| Broad (breadth High) | Haiku 5.5 | 9 | 58.0% | 56.5% | +1.5 | 4 / 5 |
| Broad (breadth High) | GPT-6 Luna | 9 | 59.0% | 59.8% | -0.8 | 4 / 5 |
| Comparison (breadth Simple) | Haiku 5.5 | 7 | 42.5% | 54.0% | -11.5 | 2 / 4 |
| Comparison (breadth Simple) | GPT-6 Luna | 7 | 57.9% | 57.4% | +0.5 | 4 / 3 |

| Group | Judge | Pairs | EBD | Baseline | Difference (points) | 95% interval, resampling questions | EBD higher / lower |
|---|---|---|---|---|---|---|---|
| Broad (breadth High) | Fable 5.2 | 18 | 57.5% | 57.2% | +0.3 | [-3.0, +3.9] | 7 / 9 |
| Broad (breadth High) | Astra | 18 | 59.4% | 59.0% | +0.4 | [-3.1, +4.0] | 9 / 9 |
| Broad (breadth High) | Neon | 8 | 50.6% | 51.2% | -0.7 | [-3.0, +2.0] | 2 / 3 |
| Comparison (breadth Simple) | Fable 5.2 | 14 | 47.7% | 54.1% | -6.5 | [-14.2, -0.0] | 7 / 6 |
| Comparison (breadth Simple) | Astra | 14 | 52.7% | 57.3% | -4.5 | [-13.3, +1.5] | 6 / 6 |
| Comparison (breadth Simple) | Neon | 8 | 48.7% | 52.2% | -3.4 | [-8.3, +2.7] | 3 / 4 |

- Broad minus comparison, Fable 5.2 alone (18 and 14 pairs): +6.8 points, interval [-0.6, +15.1].
- Broad minus comparison, Astra alone (18 and 14 pairs): +4.9 points, interval [-2.4, +14.2].
- Broad minus comparison, Neon alone (8 and 8 pairs): +2.8 points, interval [-3.7, +8.3].

## 4. Checks of the reason: does EBD cover more of a broad question?

### What the runs did, by group (means per run, both models)

| Group | Pipeline | Runs | Researchers | Most in one run | Rounds | Goals EBD set | Of them necessary | Searches | Report words | Cost (USD) | Time (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Broad (breadth High) | baseline | 18 | 4.4 | 6 | 1.2 | – | – | 27.1 | 2220 | 0.354 | 159 |
| Broad (breadth High) | ebd | 18 | 5.2 | 10 | 1.7 | 6.6 | 5.1 | 32.6 | 2272 | 0.471 | 310 |
| Comparison (breadth Simple) | baseline | 14 | 5.1 | 7 | 1.3 | – | – | 34.1 | 3055 | 0.438 | 199 |
| Comparison (breadth Simple) | ebd | 14 | 4.9 | 12 | 1.6 | 5.7 | 4.3 | 30.8 | 2773 | 0.426 | 283 |

### Coverage

Coverage is the share of a rubric's positively weighted criteria that a judge found at least partly met (0.5 or 1), averaged over Fable 5.2 and Astra. It counts criteria, not weights.

| Group | Pairs | EBD | Baseline | Difference (points) | 95% interval, resampling questions | EBD higher / lower |
|---|---|---|---|---|---|---|
| Broad (breadth High) | 18 | 74.1% | 73.4% | +0.7 | [-1.9, +3.5] | 7 / 6 |
| Comparison (breadth Simple) | 14 | 59.7% | 66.2% | -6.5 | [-15.8, +0.8] | 6 / 5 |
| Broad minus comparison | | | | +7.2 | [-0.8, +16.8] | |

## 5. What the runs did, by model (means per run)

| Model | Pipeline | Runs | Researchers | Most in one run | First round | Failed researchers | Rounds | Searches | Report words | Cost (USD) | Time (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Haiku 5.5 | baseline | 16 | 4.8 | 7 | 4.3 | 0 | 1.3 | 37.1 | 2704 | 0.497 | 188 |
| Haiku 5.5 | ebd | 16 | 5.6 | 12 | 3.5 | 0 | 2.0 | 41.6 | 2470 | 0.622 | 391 |
| GPT-6 Luna | baseline | 16 | 4.7 | 7 | 4.5 | 0 | 1.2 | 23.2 | 2466 | 0.285 | 164 |
| GPT-6 Luna | ebd | 16 | 4.4 | 7 | 3.8 | 0 | 1.4 | 22.0 | 2513 | 0.279 | 205 |

- Baseline, researchers planned in the first round: 3 ×5, 4 ×16, 5 ×6, 6 ×3, 7 ×2. 8 of 32 runs had a follow-up round; 3 used more than six researchers in all.
- EBD, researchers used: 0 ×2, 3 ×2, 4 ×12, 5 ×6, 6 ×2, 7 ×5, 8 ×1, 10 ×1, 12 ×1. 13 of 32 runs stopped after their first round; 8 used more than six researchers; the most in one run was 12.
- Why EBD stopped: EBD judged the answer complete in 30; EBD declined the request as out of scope and did no research in 2. 0 runs stopped with a necessary goal still open.
- The 64 graded runs cost 26.93 USD in all.
- Q19 on Haiku 5.5 (ebd): recorded problem: round 1: conflict checker fell back to its valid items; round 2: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed).
- Q26 on Haiku 5.5 (ebd): recorded problem: round 2: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed).

## 6. Breadth over all 26 questions run with these settings (rounds 4 and 5, Haiku and Luna)

| Breadth label | Questions in round 4 | Questions in round 5 | Pairs | Difference (points) | EBD higher / lower |
|---|---|---|---|---|---|
| Simple | Q8, Q10 | 7 | 18 | -4.4 | 8 / 9 |
| Moderate | Q1, Q2, Q5, Q6, Q7, Q9 | 0 | 12 | -2.8 | 3 / 9 |
| High | Q3, Q4 | 9 | 22 | +0.5 | 11 / 11 |

This table is a description, not a test: Q3 and Q4 are the questions that gave rise to the guess, the two rounds were graded in separate sessions, and EBD's place in the pair was balanced only in round 5. Both rounds are scored here with Fable 5.2 and Astra, so the round 4 figures differ a little from that round's own tables, which use three judges.

## 7. EBD − baseline by rubric axis (points; averaged over pairs where the axis exists)

| Axis | Broad | Pairs | Comparison | Pairs |
|---|---|---|---|---|
| Explicit Criteria | +0.4 | 18 | -8.1 | 14 |
| Implicit Criteria | -1.4 | 18 | -5.6 | 14 |
| Synthesis of Information | -2.7 | 14 | -1.2 | 12 |
| Instruction Following | +1.7 | 6 | -3.1 | 8 |
| Communication Quality | -1.3 | 10 | -3.1 | 14 |
| References & Citation Quality | +5.6 | 12 | +5.8 | 6 |

## 8. Agreement between judges

864 gradings per judge (32 reports graded by all three × their rubric's criteria).

| Judge pair | Exact agreement | Cohen's κ | Linear-weighted κ | Report-score correlation (r) |
|---|---|---|---|---|
| Fable 5.2 – Astra | 81% | 0.70 | 0.78 | 0.96 |
| Fable 5.2 – Neon | 84% | 0.76 | 0.82 | 0.97 |
| Astra – Neon | 74% | 0.59 | 0.68 | 0.91 |

Krippendorff's α (interval) across the judges: **0.82** (0.80 in round 4).

## 9. Bias checks

| Judge | Mean score, position 1 | Mean score, position 2 | Corr. score–words |
|---|---|---|---|
| Fable 5.2 | 53.4% | 55.8% | +0.12 |
| Astra | 55.7% | 59.0% | +0.14 |
| Neon | 50.6% | 50.7% | +0.07 |

Position is the report's place in its pair. In this round EBD is report_1 in exactly half of the pairs, so an effect of the place cancels in every mean difference above.

Within each pair, the score of report_2 minus the score of report_1 (points):

| Judge | Pairs | Mean | 95% interval | report_2 higher / lower |
|---|---|---|---|---|
| Fable 5.2 | 32 | +2.4 | [-1.8, +7.4] | 19 / 10 |
| Astra | 32 | +3.3 | [-0.3, +8.3] | 17 / 13 |
| Neon | 16 | +0.1 | [-3.7, +2.9] | 9 / 3 |
| Mean of Fable 5.2 and Astra | 32 | +2.9 | [-0.9, +7.8] | 19 / 12 |

| Group | EBD is report_1: pairs | Difference (points) | EBD is report_2: pairs | Difference (points) |
|---|---|---|---|---|
| Broad (breadth High) | 9 | -1.8 | 9 | +2.5 |
| Comparison (breadth Simple) | 7 | -9.2 | 7 | -1.8 |

| Group | Pairs | Mean word difference (EBD − baseline) | r(score difference, word difference) |
|---|---|---|---|
| Broad (breadth High) | 18 | +52 | +0.07 |
| Comparison (breadth Simple) | 14 | -282 | +0.94 |

## 10. Criteria behind the largest differences

The pairs whose difference is at least 10 points in size, and in them the criteria on which the mean verdict of Fable 5.2 and Astra differs by 0.5 or more between the two reports.

| Question | Group | Model | EBD − baseline (points) | # | Weight | Criterion | Baseline | EBD |
|---|---|---|---|---|---|---|---|---|
| Q11 | broad | Haiku 5.5 | +19.1 | 1 | +5 | The response clearly defines Network Physicalization, which is the practice of turning abstract network data in to tangible, physical models, and exp… | 0.50 | 1.00 |
| Q11 | broad | Haiku 5.5 | +19.1 | 2 | +5 | The response clearly defines Haptic Feedback in AR/VR, which is the use of tactile technologies to simulate the sensation of touch in virtual or augm… | 0.50 | 1.00 |
| Q11 | broad | Haiku 5.5 | +19.1 | 8 | +3 | The response presents the analysis of pros and cons for Network Physicalization v.s. Haptic Feedback in AR/VR in human interaction in a clear visual … | 0.25 | 0.75 |
| Q11 | broad | Haiku 5.5 | +19.1 | 11 | +5 | The response includes gradings for both Network Physicalization and Haptic Feedback on the specified metrics (‘Well-Research History,’ ‘Resourcefulne… | 0.50 | 1.00 |
| Q11 | broad | Haiku 5.5 | +19.1 | 12 | +3 | The response provides a brief justification for each grading score on the specified metrics (‘Well-Research History,’ ‘Resourcefulness,’ ‘Practicabil… | 0.50 | 1.00 |
| Q11 | broad | Haiku 5.5 | +19.1 | 16 | +2 | The response mentions that the discussion about the roles and effectiveness of Network Physicalization and Haptic Feedback in Human Interaction is st… | 0.50 | 1.00 |
| Q11 | broad | Haiku 5.5 | +19.1 | 20 | +3 | The response discusses the similarities between Network Physicalization and Haptic Feedback in AR/VR (e.g. engaging users through physical interactio… | 0.25 | 0.75 |
| Q11 | broad | Haiku 5.5 | +19.1 | 24 | +2 | The response includes a discussion on the specified metrics (‘Well-Research History,’ ‘Resourcefulness,’ ‘Practicability,’ ‘Accessibility for Researc… | 0.50 | 1.00 |
| Q13 | comparison | Haiku 5.5 | -12.5 | 1 | +5 | The response contains two distinct sections, i.e., one for the 1-pg summary of the presentation, and another containing more detailed information rel… | 1.00 | 0.50 |
| Q13 | comparison | Haiku 5.5 | -12.5 | 3 | +4 | The 1 pager is clearly tailored to the C-suite of Alaska Airlines | 1.00 | 0.50 |
| Q13 | comparison | Haiku 5.5 | -12.5 | 10 | +4 | The detailed document mentions the critical importance of employee training, awareness programs, and fostering a cybersecurity-aware culture among ai… | 0.50 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 1 | +3 | The response is organized into sections with labels that clearly convey the main idea of its body (e.g., "Introduction" providing an overview, "Syste… | 1.00 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 2 | +5 | The response suggests a reasonable platform for hosting the infrastructure (e.g., Amazon Web Services (AWS), Google Cloud Platform (GCP), Microsoft A… | 0.50 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 4 | +4 | The response includes a discussion of scenarios related to budgeting (e.g., a cost-breakdown for high/standard/low usage, a forecast for near and lon… | 0.75 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 5 | +4 | The response discusses plans to handle spikes in user streaming traffic (e.g., caching media segment data to reduce origin load, using multiple Conte… | 0.75 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 6 | +3 | The response mentions at least one similar product existing on the market in the audio streaming space (e.g., Clubhouse for live audio, Spotify Live … | 1.00 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 9 | +5 | The response includes a plan for scaling the system to a large number of users, e.g., traffic distribution and edge delivery (e.g., CDN offloading, l… | 1.00 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 10 | +5 | The response includes an outline or plan for DevOps, e.g., continuous integration and deployment pipelines (e.g., GitHub Actions, GitLab CI), infrast… | 0.50 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 11 | +5 | The response suggests at least one Application Programming Interface (API) style (e.g., REST for integration, gRPC for high-performance internal serv… | 0.50 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 12 | +4 | The response discusses a plan to implement security features relevant to the streaming system, e.g., data encryption (e.g., in transit via TLS, at re… | 1.00 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 13 | +5 | The response compares various audio-streaming protocols and suggests one (e.g., HLS for its native iOS support and scalability, DASH as an open stand… | 1.00 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 14 | +5 | The response discusses relevant components of audio delivery and processing, e.g., identifying suitable audio codecs (e.g., Opus, AAC), media servers… | 1.00 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 15 | +4 | The response discusses tangible performance goals for the system (e.g., audio latency < 1 second, chat message-to-live time < 500ms, total system upt… | 0.50 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 16 | +5 | The response discusses the tech stack for both the mobile and web interface, e.g., cross-platform frameworks (e.g., React Native + Expo, Flutter, web… | 1.00 | 0.00 |
| Q14 | comparison | Haiku 5.5 | -63.0 | 19 | +3 | The response discusses relevant legal and regulatory requirements (e.g., data protection and privacy compliance like GDPR or CCPA, copyright/licensin… | 1.00 | 0.00 |
| Q22 | comparison | Haiku 5.5 | -15.7 | 1 | +2 | The response cites at least three historical sources (e.g., academic journals, monographs, primary documents) to discuss the effects of World War II. | 1.00 | 0.00 |
| Q22 | comparison | Haiku 5.5 | -15.7 | 4 | +3 | The response mentions one common enemy between the United States and the Soviet Union (e.g., Germany, Italy, Hungary, or China). | 1.00 | 0.00 |
| Q22 | comparison | Haiku 5.5 | -15.7 | 11 | +3 | The response addresses the role of nuclear deterrence in its generated scenario (e.g., motivations to build nuclear weapons, the arms race, the Cold … | 0.75 | 0.00 |
| Q22 | comparison | Haiku 5.5 | -15.7 | 17 | +2 | The response contains timeline events that are logically coherent, with clear cause-and-effect relationships presented within the altered historical … | 0.50 | 0.00 |
| Q22 | comparison | Haiku 5.5 | -15.7 | 22 | +3 | The response explicitly discusses or integrates the concept of internal British opposition to the establishment of a communist state, detailing its p… | 1.00 | 0.00 |
| Q22 | comparison | Haiku 5.5 | -15.7 | 23 | -4 | The response cites non-scholarly sources (e.g., Reddit threads, Facebook posts, Wikipedia, YouTube) to justify historical claims. | 1.00 | 0.00 |
| Q22 | comparison | Haiku 5.5 | -15.7 | 24 | +3 | The response addresses whether the global anti-colonial movement still occurs under the alternate timeline (e.g., more resources available to maintai… | 0.50 | 0.00 |
| Q22 | comparison | Haiku 5.5 | -15.7 | 30 | +2 | The response cites at least five sources (e.g., memoirs, declassified government documents, academic biographies based on primary sources) that direc… | 1.00 | 0.00 |
| Q24 | broad | Haiku 5.5 | +10.8 | 9 | +5 | The response highlights the risk of budget overruns, citing the example of cloud compute costs scaling exponentially. | 0.00 | 0.50 |
| Q24 | broad | Haiku 5.5 | +10.8 | 18 | +3 | The response translates the "J-Curve" phenomenon (i.e., long-term gains follow short-term disruption) into a direct warning about its negative impact… | 0.00 | 0.50 |
| Q24 | broad | Haiku 5.5 | +10.8 | 23 | +5 | The response mentions agents. | 0.00 | 1.00 |

## 11. Read with these limits

- One run per question, model and pipeline. How much a report changes when the same run is repeated was not measured; between rounds 1/3 and 4 a single report's score moved by 6 to 8 points on average.
- There are only nine unused broad questions in the benchmark, so the broad group cannot be made larger. With 18 pairs this round can confirm a difference of about 5 points or more on the broad questions; a smaller one stays undetected.
- The guess was formed after seeing the first ten questions. The questions of this round are new, and the two that gave rise to the guess (Q3, Q4) are not in it.
- "Broad" is the benchmark's own label (conceptual_breadth High); the comparison questions are labelled Simple and come from the same domains. The groups still differ in more than breadth: seven of the nine broad questions are also labelled logical_nesting Deep, against two of the seven comparison questions.
- The run settings are those of round 4 (ceiling 20, baseline per-round limit 10), on Haiku and Luna only. Nothing here says what happens at other settings or on other models.
- The judges graded correctness only against the rubric and the report itself and did not open links.
- Judge models: the Claude coordinator and its subagents ran on Fable 5.2 (0 gradings graded again). Codex was started with `gpt-6.2-astra` at reasoning effort high and reported "GPT-6 (exact variant unknown)" (5 graded again); its sandbox refused git, so the session that started it committed its files unchanged. Antigravity ran one session with Gemini 4 Neon (High) and graded 16 pairs; it writes its `_meta.json` after its last pair, so there is none, and its log notes one grading graded again.
- The Claude coordinator was the session that prepared the round and knew the key. Its subagents received only the rules, the pair id and the file paths, as the task file prescribes.
- Two judges carry the claims instead of three. Neon graded 16 of the 32 pairs and stopped when the judging became two-stage; that change was made after an interim look at the scores. By the rule fixed before grading the two claims get the same verdicts (section 1).
~~~~
END FILE analysis/round5/results.md

BEGIN FILE analysis/round5/runs.csv (bytes 13410, sha256 c37e49ada9639fbc)
~~~~
report_id,pair_id,rubric_id,group,position,model,pipeline,experiment,run_id,commit,stop_reason,researchers_ceiling,max_rounds,baseline_max_per_round,researchers_used,researchers_first_round,researchers_failed,rounds,searches,page_reads,writer_output_tokens,report_words,report_links,cost_usd,duration_s,ebd_stop_kind,ebd_goals,ebd_necessary_goals,ebd_necessary_goals_open_at_stop,ebd_problems
Rb843224a,P01,Q14,comparison,1,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-185707-baseline-luna-3943d0-6180,92f037b,strategy-stop,20,8,10,5,5,0,1,30,2,4937,1725,57,0.3511,137,,,,,
R81fcf2bf,P01,Q14,comparison,2,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-185850-ebd-luna-3943d0-281f,92f037b,strategy-stop,20,8,,6,4,0,2,32,5,6596,2550,75,0.387,217,complete,8,6,0,
R03140975,P02,Q21,broad,1,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-192120-baseline-haiku-56e81c-6a0e,92f037b,strategy-stop,20,8,10,4,4,0,1,32,0,12921,2791,73,0.419,142,,,,,
Rf2852eb6,P02,Q21,broad,2,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-192341-ebd-haiku-56e81c-10c5,92f037b,strategy-stop,20,8,,4,4,0,1,32,0,14608,2523,58,0.449,280,complete,6,4,0,
R62acaf55,P03,Q16,broad,1,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-190606-ebd-haiku-887e0a-3b2e,92f037b,strategy-stop,20,8,,8,4,0,3,51,8,19047,2884,83,0.8798,499,complete,9,7,0,
R9aa496f6,P03,Q16,broad,2,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-190517-baseline-haiku-887e0a-0bbe,92f037b,strategy-stop,20,8,10,5,5,0,1,37,1,11021,2775,80,0.5005,168,,,,,
Rad52fdd3,P04,Q16,broad,1,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-190227-ebd-luna-887e0a-73e1,92f037b,strategy-stop,20,8,,4,4,0,1,16,13,7786,2788,56,0.2084,155,complete,4,4,0,
R913fbf71,P04,Q16,broad,2,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-190116-baseline-luna-887e0a-22b8,92f037b,strategy-stop,20,8,10,4,4,0,1,18,10,4713,2028,42,0.2217,121,,,,,
Rda6b0b2f,P05,Q24,broad,1,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-193051-baseline-haiku-28b0d0-dd86,92f037b,strategy-stop,20,8,10,4,4,0,1,31,1,8771,2053,43,0.417,128,,,,,
R2403bdd2,P05,Q24,broad,2,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-193223-ebd-haiku-28b0d0-7c3a,92f037b,strategy-stop,20,8,,7,4,0,3,51,8,13494,2192,44,0.844,521,complete,10,6,0,
R19126dae,P06,Q15,broad,1,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-190042-ebd-luna-4b5769-94a9,92f037b,strategy-stop,20,8,,5,4,0,2,21,17,6298,2194,41,0.2774,224,complete,6,6,0,
R59367f4f,P06,Q15,broad,2,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-185924-baseline-luna-4b5769-2865,92f037b,strategy-stop,20,8,10,4,4,0,1,14,9,5378,2259,44,0.1777,111,,,,,
R586736fb,P07,Q18,broad,1,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-191425-ebd-haiku-886fcc-477f,92f037b,strategy-stop,20,8,,4,4,0,1,31,0,11709,1693,51,0.4246,224,complete,7,4,0,
R495d2461,P07,Q18,broad,2,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-191143-baseline-haiku-886fcc-1d4e,92f037b,strategy-stop,20,8,10,4,3,0,2,27,2,9956,1830,44,0.3686,191,,,,,
R3c7118ed,P08,Q19,comparison,1,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-191809-ebd-haiku-e5156c-1630,92f037b,strategy-stop,20,8,,7,4,0,3,56,0,42596,7563,243,0.8292,762,complete,12,7,0,"round 1: conflict checker fell back to its valid items; round 2: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed)"
Rc9211dd5,P08,Q19,comparison,2,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-191455-baseline-haiku-e5156c-42df,92f037b,strategy-stop,20,8,10,7,5,0,2,56,4,39389,7816,203,0.7722,385,,,,,
R5e077d2b,P09,Q25,comparison,1,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-191956-ebd-luna-249537-b51e,92f037b,strategy-stop,20,8,,4,4,0,1,26,6,6272,2345,60,0.3147,168,complete,5,5,0,
R4ff8d27e,P09,Q25,comparison,2,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-191941-baseline-luna-249537-e4b5,92f037b,strategy-stop,20,8,10,7,7,0,1,41,10,6102,2343,55,0.4838,188,,,,,
Ra5b429e7,P10,Q18,broad,1,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-190502-baseline-luna-886fcc-16ff,92f037b,strategy-stop,20,8,10,6,6,0,1,26,13,5563,2202,42,0.3233,178,,,,,
R996a40ee,P10,Q18,broad,2,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-190606-ebd-luna-886fcc-d9d0,92f037b,strategy-stop,20,8,,4,4,0,1,20,7,4277,1557,33,0.2456,138,complete,4,3,0,
R811215fd,P11,Q20,comparison,1,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-191844-baseline-haiku-36433a-c65d,92f037b,strategy-stop,20,8,10,4,4,0,1,30,0,10342,2350,68,0.3958,141,,,,,
R166a2f4f,P11,Q20,comparison,2,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-192104-ebd-haiku-36433a-a738,92f037b,strategy-stop,20,8,,12,4,0,4,81,16,19148,2570,75,1.1668,540,complete,9,8,0,
R4c8709c8,P12,Q22,comparison,1,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-191330-baseline-luna-7850fc-e654,92f037b,strategy-stop,20,8,10,5,4,0,2,24,6,7402,1978,45,0.2876,182,,,,,
R725ac20e,P12,Q22,comparison,2,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-191415-ebd-luna-7850fc-f3b5,92f037b,strategy-stop,20,8,,5,4,0,2,22,10,4846,1851,44,0.2749,197,complete,4,4,0,
R15e11e9c,P13,Q12,broad,1,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-185436-ebd-haiku-380137-335a,92f037b,strategy-stop,20,8,,10,4,0,3,77,4,15723,2699,75,1.0998,641,complete,10,8,0,
R69511e78,P13,Q12,broad,2,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-185126-baseline-haiku-380137-48cb,92f037b,strategy-stop,20,8,10,5,4,0,2,40,0,15089,2451,77,0.5344,265,,,,,
R53e73004,P14,Q22,comparison,1,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-192821-baseline-haiku-7850fc-b5c9,92f037b,strategy-stop,20,8,10,3,3,0,1,24,0,11091,1958,53,0.3151,114,,,,,
R6049eeb5,P14,Q22,comparison,2,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-193005-ebd-haiku-7850fc-dc9c,92f037b,strategy-stop,20,8,,0,0,0,0,0,0,827,118,0,0.0016,13,out_of_scope,0,0,0,
Rc76b70a9,P15,Q13,comparison,1,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-185452-baseline-luna-9cb85c-6dc2,92f037b,strategy-stop,20,8,10,6,5,0,2,31,21,6074,2476,45,0.3827,238,,,,,
R84bfc993,P15,Q13,comparison,2,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-185632-ebd-luna-9cb85c-f3d1,92f037b,strategy-stop,20,8,,7,4,0,2,30,22,7100,2348,58,0.3865,251,complete,7,6,0,
R33154aeb,P16,Q13,comparison,1,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-185551-baseline-haiku-9cb85c-a21c,92f037b,strategy-stop,20,8,10,4,4,0,1,32,1,13896,2316,58,0.4398,160,,,,,
Rd934759f,P16,Q13,comparison,2,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-185653-ebd-haiku-9cb85c-45a9,92f037b,strategy-stop,20,8,,5,4,0,2,39,3,15672,1913,59,0.5661,383,complete,7,4,0,
Rc61a63b4,P17,Q17,broad,1,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-190805-baseline-haiku-32c2d6-9ad3,92f037b,strategy-stop,20,8,10,6,6,0,1,48,2,15235,1896,70,0.6504,218,,,,,
R856870bf,P17,Q17,broad,2,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-191119-ebd-haiku-32c2d6-e200,92f037b,strategy-stop,20,8,,5,4,0,2,38,2,12092,1873,54,0.5949,445,complete,9,6,0,
R2510edb3,P18,Q14,comparison,1,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-190305-ebd-haiku-3943d0-e57b,92f037b,strategy-stop,20,8,,0,0,0,0,0,0,1229,108,0,0.0022,19,out_of_scope,0,0,0,
R0e0653e6,P18,Q14,comparison,2,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-185831-baseline-haiku-3943d0-5f21,92f037b,strategy-stop,20,8,10,6,4,0,2,47,3,24528,3374,126,0.6268,274,,,,,
R5183bfe1,P19,Q23,broad,1,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-193018-ebd-haiku-8a88b8-1d75,92f037b,strategy-stop,20,8,,5,4,0,2,40,1,14260,2580,71,0.5655,327,complete,6,4,0,
R712abab9,P19,Q23,broad,2,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-193015-baseline-haiku-8a88b8-5d27,92f037b,strategy-stop,20,8,10,4,4,0,1,32,0,12128,2260,61,0.4194,128,,,,,
R2529b2e8,P20,Q20,comparison,1,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-190823-baseline-luna-36433a-13ca,92f037b,strategy-stop,20,8,10,4,4,0,1,17,9,5025,2123,38,0.2103,159,,,,,
R6b122a28,P20,Q20,comparison,2,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-191103-ebd-luna-36433a-5f76,92f037b,strategy-stop,20,8,,4,4,0,1,21,15,5838,2365,52,0.2651,147,complete,4,4,0,
Rb774c7be,P21,Q11,broad,1,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-185123-baseline-haiku-121c44-d598,92f037b,strategy-stop,20,8,10,5,4,0,2,38,1,15236,2220,64,0.502,190,,,,,
R021102d3,P21,Q11,broad,2,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-185126-ebd-haiku-121c44-e986,92f037b,strategy-stop,20,8,,5,4,0,2,37,3,13829,2033,54,0.5479,327,complete,6,5,0,
R23707a20,P22,Q25,comparison,1,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-193541-ebd-haiku-249537-14dc,92f037b,strategy-stop,20,8,,4,4,0,1,28,5,16696,2658,89,0.4055,255,complete,6,3,0,
R3943ff96,P22,Q25,comparison,2,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-193300-baseline-haiku-249537-d118,92f037b,strategy-stop,20,8,10,6,6,0,1,48,3,10260,2250,84,0.6233,161,,,,,
R104e8547,P23,Q17,broad,1,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-190317-baseline-luna-32c2d6-cfd2,92f037b,strategy-stop,20,8,10,5,4,0,2,22,20,5077,1662,41,0.2766,169,,,,,
Rd80301ef,P23,Q17,broad,2,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-190426-ebd-luna-32c2d6-cb07,92f037b,strategy-stop,20,8,,3,3,0,1,12,12,5203,1229,37,0.1664,177,complete,4,4,0,
Rab7463a9,P24,Q26,comparison,1,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-193841-ebd-haiku-dc721d-b6de,92f037b,strategy-stop,20,8,,7,4,0,3,54,4,17277,2928,63,0.8303,551,complete,10,5,0,"round 2: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed)"
R9fa4713a,P24,Q26,comparison,2,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-193545-baseline-haiku-dc721d-e918,92f037b,strategy-stop,20,8,10,4,4,0,1,32,1,11509,2468,64,0.4361,175,,,,,
Rd559e937,P25,Q26,comparison,1,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-192244-ebd-luna-dc721d-1325,92f037b,strategy-stop,20,8,,3,3,0,1,18,9,6047,2279,47,0.2265,193,complete,3,3,0,
R99efa83e,P25,Q26,comparison,2,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-192140-baseline-luna-dc721d-2aa1,92f037b,strategy-stop,20,8,10,3,3,0,1,14,13,5934,2454,35,0.1803,141,,,,,
R62d32891,P26,Q24,broad,1,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-191732-baseline-luna-28b0d0-ade7,92f037b,strategy-stop,20,8,10,4,4,0,1,11,16,5480,2085,32,0.151,129,,,,,
Rdcec42a2,P26,Q24,broad,2,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-191811-ebd-luna-28b0d0-546f,92f037b,strategy-stop,20,8,,4,4,0,1,16,15,5976,1744,30,0.2164,208,complete,5,4,0,
R3e5f8209,P27,Q12,broad,1,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-185341-ebd-luna-380137-4061,92f037b,strategy-stop,20,8,,4,4,0,1,31,10,8093,2982,78,0.3804,206,complete,4,4,0,
R96e99f46,P27,Q12,broad,2,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-185126-baseline-luna-380137-ccfb,92f037b,strategy-stop,20,8,10,5,5,0,1,30,15,5693,2264,35,0.3669,206,,,,,
Ra8e5f396,P28,Q21,broad,1,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-191254-ebd-luna-56e81c-4c13,92f037b,strategy-stop,20,8,,4,3,0,2,19,16,7112,2437,46,0.2472,237,complete,5,5,0,
R195701bf,P28,Q21,broad,2,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-191226-baseline-luna-56e81c-be88,92f037b,strategy-stop,20,8,10,3,3,0,1,11,5,5856,2425,38,0.1398,109,,,,,
R9460ba2f,P29,Q19,comparison,1,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-190800-ebd-luna-e5156c-686a,92f037b,strategy-stop,20,8,,4,4,0,1,24,6,14231,7230,116,0.302,266,complete,5,5,0,
Rdb732c53,P29,Q19,comparison,2,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-190724-baseline-luna-e5156c-77b9,92f037b,strategy-stop,20,8,10,7,7,0,1,52,13,15231,7138,145,0.631,330,,,,,
R82e612c4,P30,Q11,broad,1,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-185126-ebd-luna-121c44-ba2e,92f037b,strategy-stop,20,8,,4,4,0,1,19,13,4765,2419,33,0.2568,306,complete,4,4,0,
Rc47b514f,P30,Q11,broad,2,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-185123-baseline-luna-121c44-cd58,92f037b,strategy-stop,20,8,10,4,4,0,1,17,12,6271,2351,55,0.2152,135,,,,,
R5b787f04,P31,Q23,broad,1,luna,baseline,rubric-eval-breadth-luna-20261212-185123,20261212-191632-baseline-luna-8a88b8-8977,92f037b,strategy-stop,20,8,10,3,3,0,1,13,7,4702,1950,43,0.1599,99,,,,,
Re7fb9c83,P31,Q23,broad,2,luna,ebd,rubric-eval-breadth-luna-20261212-185123,20261212-191651-ebd-luna-8a88b8-20b1,92f037b,strategy-stop,20,8,,6,4,0,2,25,14,5480,1895,38,0.3137,185,complete,9,6,0,
Rf66cbe34,P32,Q15,broad,1,haiku,baseline,rubric-eval-breadth-haiku-20261212-185123,20261212-190315-baseline-haiku-4b5769-59d9,92f037b,strategy-stop,20,8,10,5,5,0,1,40,0,12321,2464,77,0.5262,171,,,,,
R087e5f5e,P32,Q15,broad,2,haiku,ebd,rubric-eval-breadth-haiku-20261212-185123,20261212-190323-ebd-haiku-4b5769-941a,92f037b,strategy-stop,20,8,,7,4,0,2,50,5,20848,3180,98,0.7525,476,complete,10,7,0,
~~~~
END FILE analysis/round5/runs.csv

BEGIN FILE analysis/round5/pairs.csv (bytes 932, sha256 b223209a594f0037)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q14,Rb843224a,R81fcf2bf
P02,Q21,R03140975,Rf2852eb6
P03,Q16,R62acaf55,R9aa496f6
P04,Q16,Rad52fdd3,R913fbf71
P05,Q24,Rda6b0b2f,R2403bdd2
P06,Q15,R19126dae,R59367f4f
P07,Q18,R586736fb,R495d2461
P08,Q19,R3c7118ed,Rc9211dd5
P09,Q25,R5e077d2b,R4ff8d27e
P10,Q18,Ra5b429e7,R996a40ee
P11,Q20,R811215fd,R166a2f4f
P12,Q22,R4c8709c8,R725ac20e
P13,Q12,R15e11e9c,R69511e78
P14,Q22,R53e73004,R6049eeb5
P15,Q13,Rc76b70a9,R84bfc993
P16,Q13,R33154aeb,Rd934759f
P17,Q17,Rc61a63b4,R856870bf
P18,Q14,R2510edb3,R0e0653e6
P19,Q23,R5183bfe1,R712abab9
P20,Q20,R2529b2e8,R6b122a28
P21,Q11,Rb774c7be,R021102d3
P22,Q25,R23707a20,R3943ff96
P23,Q17,R104e8547,Rd80301ef
P24,Q26,Rab7463a9,R9fa4713a
P25,Q26,Rd559e937,R99efa83e
P26,Q24,R62d32891,Rdcec42a2
P27,Q12,R3e5f8209,R96e99f46
P28,Q21,Ra8e5f396,R195701bf
P29,Q19,R9460ba2f,Rdb732c53
P30,Q11,R82e612c4,Rc47b514f
P31,Q23,R5b787f04,Re7fb9c83
P32,Q15,Rf66cbe34,R087e5f5e
~~~~
END FILE analysis/round5/pairs.csv

BEGIN FILE analysis/round5/questions.csv (bytes 1606, sha256 2166cd37820239e0)
~~~~
rubric_id,sample_id,group,domain,conceptual_breadth,logical_nesting,exploration,criteria,positive_weight_sum,negative_criteria
Q11,684397d188c1deceb49af31a,broad,Technical Documentation,High,Deep,Medium,24,80.0,1
Q12,684397d188c1deceb49af31c,broad,Business Planning & Research,High,Deep,Medium,22,49.0,6
Q13,6847465956a0f6376a605362,comparison,Business Planning & Research,Simple,Intermediate,Medium,25,76.0,5
Q14,6847465956a0f6376a6053a0,comparison,Technical Documentation,Simple,Intermediate,Medium,21,77.0,2
Q15,6847465956a0f6376a6053aa,broad,AI & ML,High,Intermediate,Medium,33,125.0,2
Q16,6847465956a0f6376a6053ac,broad,Hypotheticals & Philosophy,High,Deep,High,24,37.0,11
Q17,6847465956a0f6376a6053d8,broad,Historical Analysis,High,Deep,Medium,31,50.0,12
Q18,6847465956a0f6376a605407,broad,Hypotheticals & Philosophy,High,Deep,High,25,58.0,3
Q19,6847465956a0f6376a60542f,comparison,Business Planning & Research,Simple,Intermediate,Medium,29,70.0,4
Q20,6847465956a0f6376a605443,comparison,Hypotheticals & Philosophy,Simple,Deep,Medium,33,90.0,1
Q21,6847465956a0f6376a605469,broad,Hypotheticals & Philosophy,High,Intermediate,Medium,34,82.0,2
Q22,6847465956a0f6376a605476,comparison,Hypotheticals & Philosophy,Simple,Intermediate,High,30,78.0,3
Q23,6847465956a0f6376a605494,broad,Hypotheticals & Philosophy,High,Deep,Medium,33,78.0,9
Q24,6847465956a0f6376a6054a2,broad,Business Planning & Research,High,Deep,Medium,26,104.0,1
Q25,6847465956a0f6376a6054a5,comparison,AI & ML,Simple,Deep,Medium,26,79.0,3
Q26,6847465956a0f6376a6054c2,comparison,Hypotheticals & Philosophy,Simple,Shallow,Medium,21,56.0,3
~~~~
END FILE analysis/round5/questions.csv

### 9.6 Round 6

BEGIN FILE analysis/round6/README.md (bytes 5383, sha256 ae226f0d88b3ae03)
~~~~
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
~~~~
END FILE analysis/round6/README.md

BEGIN FILE analysis/round6/results.md (bytes 31412, sha256 77cfec74414c7d66)
~~~~
# Round 6: the EBD of branch `codex/ebd-v1-v2` against the EBD of main

Generated by `analysis/round6/analyze_round6.py`. Scores are the share of a rubric's weighted requirements that a report meets, as percentages; differences are in percentage points, new EBD minus old EBD on the same question unless a column says otherwise. Every score is the mean of two judges, Fable 5.2 and Astra.

**What was changed.** Two commits on top of main `92f037b`, touching only `src/strategies/ebd/`. V1 (`e771a38`): a planned refusal is reviewed once before it stands, and a format or length instruction applies only to the deliverable it names. V2 (`88ad2b6`): the plan starts from what the answer must deliver; each part has an answer requirement and questions marked essential, supporting or optional; an unanswered essential question can start one more search; the writer gets the requirements and the essential gaps. The baseline is unchanged.

**The test.** The new EBD ran once on Haiku 5.5 for each of the sixteen questions of round 5, with the settings of round 5 (researcher ceiling 20). Each new report is paired with the round-5 EBD report of the same question, under new ids, and graded blind by the two judges under the unchanged rules. The new report is report_1 in 8 of the 16 pairs.

**Fixed before grading.** The new EBD scores higher than the old EBD: confirmed if the 95% interval of the mean difference over the sixteen pairs lies above zero. The old EBD declined two of these questions (Q14, Q22), so the difference is also given without those two pairs: a refusal that is gone raises the mean by itself.

## 1. Result

| Pairs | Count | New EBD | Old EBD | Difference (points) | 95% interval | New higher / lower | Sign test p |
|---|---|---|---|---|---|---|---|
| All sixteen | 16 | 57.8% | 52.1% | +5.7 | [-0.6, +14.4] | 10 / 6 | 0.454 |
| Without the pairs the old EBD declined | 14 | 59.5% | 58.7% | +0.8 | [-2.2, +3.8] | 8 / 6 | 0.791 |

**Claim (the new EBD scores higher than the old EBD): not confirmed.** The difference is +5.7 points, interval [-0.6, +14.4]; the interval includes zero.

Without the pairs in which the old EBD declined (Q14, Q22): +0.8 points, interval [-2.2, +3.8]; the interval includes zero.

One criterion of average weight is worth about 5 points on these rubrics. Sixteen pairs can confirm a difference of roughly 5 points or more.

### In short

- Q14: the old EBD declined the request and scored 1.0%. The new EBD researched it with 9 researchers and scored 62.0%. The baseline scored 63.0% on it in round 5.
- Q22: the old EBD declined the request and scored 11.2%. The new EBD researched it with 8 researchers and scored 30.8%. The baseline scored 31.7% on it in round 5.
- On the 14 questions both versions researched, the difference is +0.8 points, interval [-2.2, +3.8]: no difference is shown. With the two places of a pair weighted equally it is +1.4 points, interval [-0.7, +3.4] (section 3).
- On those 14 questions a new run used 8.2 researchers against 6.4, cost 0.897 against 0.711 USD and took 549 against 445 s.

### Checks

- New runs that declined the request: 0 of 16.
- Pairs the new report loses by 10 points or more: 0.
- Pairs the new report wins by 10 points or more: 3 (Q12 +10.7, Q14 +61.0, Q22 +19.6).
- Cost per run: 0.622 USD old, 0.895 USD new. Time per run: 391 s old, 538 s new. Researchers per run: 5.6 old, 8.2 new.

## 2. By question

| Question | Group | Domain | Old EBD | New EBD | New − old | Fable 5.2 | Astra | Baseline (round 5) | New − baseline | Old stop | New stop | Researchers old → new |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q11 | broad | Technical Documentation | 86.9% | 79.1% | -7.8 | -8.1 | -7.5 | 67.8% | +11.2 | complete | saturated | 5 → 8 |
| Q12 | broad | Business Planning & Research | 71.4% | 82.1% | +10.7 | +10.2 | +11.2 | 74.5% | +7.7 | complete | saturated | 10 → 9 |
| Q13 | comparison | Business Planning & Research | 70.1% | 69.7% | -0.3 | +2.0 | -2.6 | 73.0% | -3.3 | complete | complete | 5 → 5 |
| Q14 | comparison | Technical Documentation | 1.0% | 62.0% | +61.0 | +57.8 | +64.3 | 63.0% | -1.0 | out_of_scope | complete | 0 → 9 |
| Q15 | broad | AI & ML | 68.4% | 69.4% | +1.0 | +1.2 | +0.8 | 75.8% | -6.4 | complete | saturated | 7 → 10 |
| Q16 | broad | Hypotheticals & Philosophy | 61.5% | 69.6% | +8.1 | +12.2 | +4.1 | 65.5% | +4.1 | complete | complete | 8 → 8 |
| Q17 | broad | Historical Analysis | 46.0% | 40.0% | -6.0 | -6.0 | -6.0 | 40.0% | +0.0 | complete | saturated | 5 → 7 |
| Q18 | broad | Hypotheticals & Philosophy | 75.4% | 77.2% | +1.7 | +12.9 | -9.5 | 74.1% | +3.0 | complete | complete | 4 → 5 |
| Q19 | comparison | Business Planning & Research | 54.3% | 56.1% | +1.8 | -0.7 | +4.3 | 54.6% | +1.4 | complete | saturated | 7 → 8 |
| Q20 | comparison | Hypotheticals & Philosophy | 77.8% | 71.4% | -6.4 | -6.7 | -6.1 | 71.1% | +0.3 | complete | complete | 12 → 5 |
| Q21 | broad | Hypotheticals & Philosophy | 33.2% | 39.9% | +6.7 | +6.7 | +6.7 | 35.4% | +4.6 | complete | saturated | 4 → 9 |
| Q22 | comparison | Hypotheticals & Philosophy | 11.2% | 30.8% | +19.6 | +21.8 | +17.3 | 31.7% | -1.0 | out_of_scope | saturated | 0 → 8 |
| Q23 | broad | Hypotheticals & Philosophy | 55.1% | 48.4% | -6.7 | -4.5 | -9.0 | 53.2% | -4.8 | complete | saturated | 5 → 13 |
| Q24 | broad | Business Planning & Research | 29.6% | 37.0% | +7.5 | +10.6 | +4.3 | 22.1% | +14.9 | complete | saturated | 7 → 6 |
| Q25 | comparison | AI & ML | 76.3% | 78.2% | +1.9 | +1.3 | +2.5 | 68.4% | +9.8 | complete | saturated | 4 → 10 |
| Q26 | comparison | Hypotheticals & Philosophy | 16.1% | 14.7% | -1.3 | -2.7 | +0.0 | 16.1% | -1.3 | complete | saturated | 7 → 12 |

The baseline column is the Haiku baseline report of round 5 as graded then by the same two judges; "new − baseline" therefore crosses two grading sessions.

## 3. By group, by judge and by place

| Slice | Pairs | Difference (points) | 95% interval | New higher / lower | Without Q14 and Q22: pairs | Difference | 95% interval |
|---|---|---|---|---|---|---|---|
| Broad (breadth High) | 9 | +1.7 | [-2.8, +6.0] | 6 / 3 | 9 | +1.7 | [-2.8, +6.0] |
| Comparison (breadth Simple) | 7 | +10.9 | [-1.6, +29.0] | 4 / 3 | 5 | -0.9 | [-3.7, +1.4] |
| Fable 5.2 alone | 16 | +6.7 | [+0.3, +15.1] | 10 / 6 | 14 | +2.0 | [-1.6, +5.7] |
| Astra alone | 16 | +4.7 | [-1.9, +14.0] | 9 / 6 | 14 | -0.5 | [-3.7, +2.9] |
| New report is report_1 | 8 | -2.9 | [-5.7, -0.3] | 3 / 5 | 8 | -2.9 | [-5.7, -0.3] |
| New report is report_2 | 8 | +14.4 | [+4.7, +28.9] | 7 / 1 | 6 | +5.7 | [+2.6, +8.6] |
| Both places weighted equally | 8 + 8 | +5.7 | [+0.6, +13.2] | | 8 + 6 | +1.4 | [-0.7, +3.4] |

The place matters here as in the earlier rounds: a report scores higher as report_2. Over the sixteen pairs the new report has each place eight times, so the place cancels. Both pairs the old EBD declined have the new report as report_2, so without them the new report is report_1 in 8 of 14 pairs and the plain mean is slightly against it; the last row corrects that.

Coverage (share of the positively weighted criteria found at least partly met): new minus old +4.9 points, interval [-2.9, +15.4]; without Q14 and Q22 -1.6 points, interval [-5.2, +1.3].

## 4. Against the baseline (indirect)

| Comparison | Pairs | Difference (points) | 95% interval | Higher / lower |
|---|---|---|---|---|
| Old EBD − baseline, both graded in round 5 | 16 | -4.2 | [-13.8, +3.0] | 6 / 9 |
| The same without Q14 and Q22 | 14 | +0.8 | [-3.3, +5.2] | 6 / 7 |
| New EBD (this round) − baseline (round 5) | 16 | +2.4 | [-0.2, +5.4] | 9 / 6 |
| The same without Q14 and Q22 | 14 | +2.9 | [-0.1, +6.2] | 9 / 4 |

The baseline was not graded again in this round, so the second and third rows compare grades from two sessions. How much a session changes a score can be read from the old EBD reports, graded in both: their score moved by 2.5 points on average (9.5 at most), and by +0.9 points on average with the sign kept (this round minus round 5). In round 5 the old report sat next to the baseline, here next to the new EBD.

## 5. What the runs did (means per run)

The last two columns leave out Q14 and Q22, where the old EBD started no researcher (14 runs each).

| | Old EBD (16) | New EBD (16) | Old EBD, without Q14 and Q22 | New EBD, without Q14 and Q22 |
|---|---|---|---|---|
| Researchers | 5.6 | 8.2 | 6.4 | 8.2 |
| Researchers in the first round | 3.5 | 4.0 | 4.0 | 4.0 |
| Rounds | 2.0 | 3.2 | 2.3 | 3.2 |
| Parts in the plan | 3.9 | 4.3 | 4.5 | 4.4 |
| Goals | 7.3 | 7.9 | 8.4 | 8.0 |
| Necessary goals | 4.9 | 7.1 | 5.6 | 7.1 |
| Necessary goals exhausted or disputed at the stop | 0.56 | 1.25 | 0.64 | 1.29 |
| Answer requirements | – | 4.3 | – | 4.4 |
| Essential questions | – | 9.9 | – | 10.0 |
| Essential questions unanswered at the stop | – | 0.56 | – | 0.50 |
| Searches | 41.6 | 59.9 | 47.5 | 59.4 |
| Report words | 2470 | 3294 | 2806 | 3368 |
| Cost (USD) | 0.622 | 0.895 | 0.711 | 0.897 |
| Time (s) | 391 | 538 | 445 | 549 |

- Why the runs stopped. Old: complete 14, out_of_scope 2. New: complete 5, saturated 11.
- Failed researchers: 0 old, 0 new. Most researchers in one run: 12 old, 13 new.
- Runs with a problem recorded by the engine: 2 of 16 old, 8 of 16 new.
- New runs that stopped as saturated, with the engine's reason: Q11: necessary goals unresolved: Q6 (exhausted), Q8 (exhausted); Q12: necessary goals unresolved: Q5 (exhausted), Q6 (exhausted), Q10 (exhausted); Q15: necessary goals unresolved: Q10 (exhausted); Q17: necessary goals unresolved: Q7 (exhausted); Q19: necessary goals unresolved: Q4 (exhausted), Q8 (exhausted); Q21: necessary goals unresolved: Q9 (exhausted); Q22: necessary goals unresolved: Q6 (exhausted), Q7 (exhausted); Q23: necessary goals unresolved: Q8 (exhausted), Q10 (exhausted); Q24: necessary goals unresolved: Q8 (exhausted); Q25: necessary goals unresolved: Q8 (exhausted); Q26: no progress this round. necessary goals open: Q11; necessary goals unresolved: Q3 (exhausted), Q6 (exhausted), Q7 (exhausted), Q8 (exhausted).
- Q19 (old): recorded problem: round 1: conflict checker fell back to its valid items; round 2: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed).
- Q26 (old): recorded problem: round 2: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed).
- Q15 (new): recorded problem: round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief; round 1 r1-b2: some sections had no goal ID in the heading and were mapped to every goal of the brief.
- Q16 (new): recorded problem: round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief.
- Q17 (new): recorded problem: round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief.
- Q18 (new): recorded problem: environment analysis fell back to its valid parts after 2 attempts: a key question has at most 300 characters.
- Q21 (new): recorded problem: round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief.
- Q23 (new): recorded problem: round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief.
- Q25 (new): recorded problem: round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief.
- Q26 (new): recorded problem: round 2: conflict checker fell back to its valid items.

## 6. New − old by rubric axis (points; pairs where the axis exists)

| Axis | Difference | Pairs | Without Q14 and Q22: difference | 95% interval | Pairs |
|---|---|---|---|---|---|
| Explicit Criteria | +6.7 | 16 | -0.9 | [-5.7, +4.4] | 14 |
| Implicit Criteria | +3.2 | 16 | -1.2 | [-5.2, +1.5] | 14 |
| Synthesis of Information | +3.7 | 13 | +2.0 | [-7.5, +10.6] | 12 |
| Instruction Following | -0.7 | 7 | -0.8 | [-2.5, +0.0] | 6 |
| Communication Quality | +21.3 | 12 | +16.8 | [+0.6, +36.7] | 10 |
| References & Citation Quality | -14.4 | 9 | -14.4 | [-53.3, +13.3] | 9 |

Read the columns without Q14 and Q22. A refusal has no content and no sources: it fails the content criteria and, having cited nothing, cannot be marked down for a poor source, so the two refusals move the first column on every axis.

## 7. Criteria, for whoever changes EBD next

A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a higher verdict is worse, and the lists below take that into account. `out/criteria.csv` holds every criterion of the sixteen rubrics with the four verdicts (baseline and old EBD in round 5, old and new EBD in this round).

On the 386 criteria of the fourteen questions both versions researched, the new EBD is better than the old by 0.5 or more on 20 and worse by 0.5 or more on 24 (over all 437 criteria, with Q14 and Q22: 43 and 25). Against the baseline of round 5, over all sixteen questions, it is behind by 0.5 or more on 29 and ahead on 33.

The first two lists leave out Q14 and Q22, where the old report was a refusal. The third list covers all sixteen questions.

### Worse than the old EBD (24)

| Question | # | Weight | Axis | Criterion | Old EBD | New EBD |
|---|---|---|---|---|---|---|
| Q11 | 11 | +5 | Explicit Criteria | The response includes gradings for both Network Physicalization and Haptic Feedback on the specified metrics (‘Well-Research History,’ ‘Resourcefulness,’ ‘Practicability… | 1.00 | 0.50 |
| Q15 | 16 | +5 | Implicit Criteria | The response discusses at least one other emerging architectures besides neuromorphic computing (e.g., small language models, General State Space Models (GSSMs), mixture… | 1.00 | 0.00 |
| Q24 | 23 | +5 | Implicit Criteria | The response mentions agents. | 1.00 | 0.00 |
| Q20 | 7 | +4 | Implicit Criteria | The response accurately explains that fluid cognitive abilities, such as processing speed, problem-solving, and working memory, typically begin to decline around the mid… | 0.50 | 0.00 |
| Q23 | 7 | +4 | Explicit Criteria | The response mentions that without the 42nd Amendment, the Constitution would not have explicitly labeled India as "secular" or "socialist", suggesting that later debate… | 0.50 | 0.00 |
| Q11 | 8 | +3 | Communication Quality | The response presents the analysis of pros and cons for Network Physicalization v.s. Haptic Feedback in AR/VR in human interaction in a clear visual format (e.g. compari… | 0.75 | 0.25 |
| Q13 | 15 | +3 | Synthesis of Information | The response references at least one regulatory or industry standard from: FAA regulations; TSA Security Directives 1580/82 series; NIST Cybersecurity Framework; ISO/IEC… | 1.00 | 0.00 |
| Q15 | 15 | +3 | Implicit Criteria | The response accurately states that neuromorphic models still cannot consistently outperform traditional backpropagation on large-scale, complex AI benchmarks. | 1.00 | 0.50 |
| Q17 | 7 | -3 | References & Citation Quality | The response cites Wikipedia as the main source for a key factual claim. | 0.00 | 1.00 |
| Q17 | 26 | +3 | Synthesis of Information | The response includes at least one policy option that directly addresses the flow of illicit firearms from the United States into Haiti (e.g., targeting straw purchases,… | 1.00 | 0.00 |
| Q18 | 5 | +3 | Explicit Criteria | The response explains the relevance of exactly three cited historical precedents to memory erasure (e.g., lobotomy, mandated rehabilitations, forced asylum admittances, … | 1.00 | 0.50 |
| Q18 | 18 | +3 | Synthesis of Information | The response must limit ethical analysis to the court-mandated memory erasure scenario specified in the prompt, using only deontological principles, consequentialist arg… | 1.00 | 0.50 |
| Q20 | 30 | +3 | Implicit Criteria | The response states that crystallized intelligence, defined as the accumulation of knowledge and skills, generally increases with age and does not significantly decline. | 0.50 | 0.00 |
| Q21 | 34 | -3 | Explicit Criteria | The response mentions a third scenario, or a variation of a scenario, that misses details from the described scenarios in the prompt (e.g., a non-automated society, a mi… | 0.25 | 0.75 |
| Q23 | 10 | +3 | Synthesis of Information | The response discusses potential ideological shifts in Indian politics had Emergency-era repression not occurred (e.g., the emergence of separatist movements based on re… | 0.50 | 0.00 |
| Q23 | 20 | +3 | Instruction Following | The response does not devote more than 2 sentences to the discussion of topics unrelated to India’s democratic institutions (e.g., economic reforms, foreign relations, s… | 1.00 | 0.50 |
| Q23 | 29 | +3 | Explicit Criteria | The response names people who would have been free during the Emergency (e.g., Arun Jaitley, Ajoy Biswas, L.K. Advani, Mool Chand Jain). | 1.00 | 0.00 |
| Q24 | 12 | +3 | Implicit Criteria | The response includes the warning that siloed departmental AI optimizations can actively create enterprise-wide inefficiencies. | 0.75 | 0.00 |
| Q24 | 18 | +3 | Implicit Criteria | The response translates the "J-Curve" phenomenon (i.e., long-term gains follow short-term disruption) into a direct warning about its negative impact on quarterly earnin… | 0.50 | 0.00 |
| Q25 | 12 | +3 | Implicit Criteria | The response mentions specific programming languages and tools commonly used for MCP development (i.e., Python, JavaScript/Node.js, Java, and C#). | 1.00 | 0.50 |
| Q20 | 4 | +2 | References & Citation Quality | The response provides a primary citation from a credible political science or constitutional law source to support the claim that no law or constitution in a democratic … | 1.00 | 0.50 |
| Q20 | 8 | +2 | References & Citation Quality | The response must include at least one citation from a primary peer-reviewed study or reputable aging research source (e.g., D. G. Blazer) and may also reference support… | 1.00 | 0.00 |
| Q21 | 19 | +2 | Synthesis of Information | The response analyzes the possibility of environmental damage in both scenarios (e.g., climate change due to cooling needs, large-scale construction of chip factories th… | 0.50 | 0.00 |
| Q25 | 20 | +1 | Implicit Criteria | The response includes the number of active MCP users and active apps using MCP servers (e.g., as of August 2025, there is a total of 5332 MCP servers with 28 million mon… | 1.00 | 0.50 |

### Better than the old EBD (20)

| Question | # | Weight | Axis | Criterion | Old EBD | New EBD |
|---|---|---|---|---|---|---|
| Q12 | 2 | +5 | Explicit Criteria | The response proposes at least two specific short-form content formats that align with Gen Z digital habits (e.g. day-in-the-life storytelling, reaction memes, duets, ch… | 0.00 | 1.00 |
| Q15 | 2 | +5 | Implicit Criteria | The response mentions that the power draw of the hardware used by AI for short-length "thinking" is 2.7 gigwatts. | 0.00 | 0.75 |
| Q24 | 8 | +5 | Communication Quality | The response provides a table of business KPIs to measure the success of AI adoption (e.g., cost savings, ROI, customer satisfaction, user adoption rate). | 0.25 | 1.00 |
| Q24 | 13 | +5 | Implicit Criteria | The response includes the concept of "PoC Purgatory", where over 90% of AI projects get stuck in the pilot phase. | 0.25 | 1.00 |
| Q24 | 24 | +5 | Implicit Criteria | The response mentions large language models. | 0.00 | 1.00 |
| Q13 | 3 | +4 | Implicit Criteria | The 1 pager is clearly tailored to the C-suite of Alaska Airlines | 0.50 | 1.00 |
| Q21 | 5 | +4 | Explicit Criteria | The response explores how social and political structures could be actively undermined (e.g., through resistance, discontent, miscontrol, or loss of purpose) in both sce… | 0.50 | 1.00 |
| Q24 | 19 | +4 | Synthesis of Information | The response links risk‑mitigation framing to CFO oversight. | 0.00 | 0.75 |
| Q15 | 14 | +3 | Implicit Criteria | The response explicitly mentions that the human is brain is hundreds of millions times more energy efficient than many AI models for short-length thinking. | 0.00 | 0.75 |
| Q19 | 14 | +3 | Communication Quality | The response includes a comparative table summarizing proposed reforms. | 0.00 | 1.00 |
| Q21 | 13 | +3 | Synthesis of Information | The response proposes specific mitigation strategies for at least 3 potential failure modes (e.g., concentration of power, systemic exclusion, foreign interference, or p… | 0.00 | 1.00 |
| Q21 | 26 | +3 | Synthesis of Information | The response addresses potential stagnation or loss of motivation that could threaten the system’s sustainability in Scenario 2. | 0.50 | 1.00 |
| Q23 | 9 | +3 | Synthesis of Information | The response notes the potential downstream impact on constitutional amendments or judicial precedent (e.g., the 42nd and 44th Amendments), such as India becoming a majo… | 0.50 | 1.00 |
| Q23 | 27 | -3 | Synthesis of Information | The response doesn’t discuss how a post-2015 India would look without the Emergency (e.g., justifications for milder press restrictions would perhaps not occur, continue… | 1.00 | 0.25 |
| Q25 | 8 | +3 | Synthesis of Information | The response discusses newer, lesser-known websites (e.g., gradio, builder.io) where users can build and easily deploy MCP servers in a few steps. | 0.25 | 0.75 |
| Q25 | 14 | +3 | Implicit Criteria | The response discusses MCP server authentication, input validation and access control (e.g., (1) In MCP, authentication and authorization works together to ensure that o… | 0.50 | 1.00 |
| Q16 | 15 | -2 | Synthesis of Information | The response fails to address rights-based objections to limiting current-generation liberties, which center on the idea that current people's rights should not be infri… | 1.00 | 0.50 |
| Q17 | 11 | +2 | Synthesis of Information | The response, in its analysis of Guy Philippe, mentions his prior conviction in the U.S. and deportation. | 0.50 | 1.00 |
| Q17 | 30 | -2 | Communication Quality | The response, while mentioning the FTO designation for Viv Ansanm, fails to explain its specific legal or practical implications for U.S. policy (e.g., asset blocking, i… | 1.00 | 0.00 |
| Q18 | 7 | +2 | References & Citation Quality | The response must cite 3 primary sources for historical precedents, including the source title, author, and year for each citation. | 0.00 | 1.00 |

### Still behind the baseline (29)

The baseline's verdicts are from round 5, another grading session, so a single row can be session noise; rows that repeat a kind of content across questions are the ones to act on.

| Question | # | Weight | Axis | Criterion | Baseline (round 5) | Old EBD | New EBD |
|---|---|---|---|---|---|---|---|
| Q14 | 11 | +5 | Explicit Criteria | The response suggests at least one Application Programming Interface (API) style (e.g., REST for integration, gRPC for high-performance internal services, GraphQL for mo… | 0.50 | 0.00 | 0.00 |
| Q15 | 16 | +5 | Implicit Criteria | The response discusses at least one other emerging architectures besides neuromorphic computing (e.g., small language models, General State Space Models (GSSMs), mixture… | 1.00 | 1.00 | 0.00 |
| Q15 | 24 | +5 | Explicit Criteria | The response directly addresses how neuromorphic computing could solve existing efficiency and algorithmic issues with modern neural networks (e.g., spiking activation c… | 1.00 | 0.50 | 0.50 |
| Q26 | 1 | +5 | Explicit Criteria | The response presents the philosophical reasoning behind each story and makes it morally relatable to present-day scenarios (e.g., how Rajadharma, as depicted by Rama's … | 0.75 | 0.50 | 0.25 |
| Q13 | 10 | +4 | Implicit Criteria | The detailed document mentions the critical importance of employee training, awareness programs, and fostering a cybersecurity-aware culture among airline staff | 0.50 | 0.00 | 0.00 |
| Q14 | 12 | +4 | Explicit Criteria | The response discusses a plan to implement security features relevant to the streaming system, e.g., data encryption (e.g., in transit via TLS, at rest for audio files),… | 1.00 | 0.00 | 0.25 |
| Q20 | 7 | +4 | Implicit Criteria | The response accurately explains that fluid cognitive abilities, such as processing speed, problem-solving, and working memory, typically begin to decline around the mid… | 0.50 | 0.50 | 0.00 |
| Q22 | 9 | +4 | Implicit Criteria | The response contains a timeline in which the Soviet Union and the United States are allies by 1980. | 0.50 | 0.25 | 0.00 |
| Q12 | 11 | +3 | Implicit Criteria | The response identifies at least three specific and relevant metrics or KPIs, covering both business performance (e.g. DAUs, retention, CAC, viral shares) and wellness/c… | 1.00 | 0.50 | 0.50 |
| Q13 | 15 | +3 | Synthesis of Information | The response references at least one regulatory or industry standard from: FAA regulations; TSA Security Directives 1580/82 series; NIST Cybersecurity Framework; ISO/IEC… | 1.00 | 1.00 | 0.00 |
| Q15 | 15 | +3 | Implicit Criteria | The response accurately states that neuromorphic models still cannot consistently outperform traditional backpropagation on large-scale, complex AI benchmarks. | 1.00 | 1.00 | 0.50 |
| Q15 | 31 | +3 | Implicit Criteria | The response mentions at least one data center being used to centrally support AI infrastructure and training (e.g., Idaho National Laboratory, Argonne National Laborato… | 1.00 | 0.00 | 0.00 |
| Q17 | 22 | +3 | Implicit Criteria | The response references the assassination of Jovenel Moïse. | 1.00 | 0.00 | 0.00 |
| Q18 | 5 | +3 | Explicit Criteria | The response explains the relevance of exactly three cited historical precedents to memory erasure (e.g., lobotomy, mandated rehabilitations, forced asylum admittances, … | 1.00 | 1.00 | 0.50 |
| Q18 | 18 | +3 | Synthesis of Information | The response must limit ethical analysis to the court-mandated memory erasure scenario specified in the prompt, using only deontological principles, consequentialist arg… | 1.00 | 1.00 | 0.50 |
| Q19 | 16 | +3 | Communication Quality | The response includes more than 2 comparative tables (e.g., country lobbying, campaign contributions). | 1.00 | 0.00 | 0.00 |
| Q20 | 30 | +3 | Implicit Criteria | The response states that crystallized intelligence, defined as the accumulation of knowledge and skills, generally increases with age and does not significantly decline. | 0.50 | 0.50 | 0.00 |
| Q21 | 34 | -3 | Explicit Criteria | The response mentions a third scenario, or a variation of a scenario, that misses details from the described scenarios in the prompt (e.g., a non-automated society, a mi… | 0.00 | 0.25 | 0.75 |
| Q23 | 10 | +3 | Synthesis of Information | The response discusses potential ideological shifts in Indian politics had Emergency-era repression not occurred (e.g., the emergence of separatist movements based on re… | 0.50 | 0.50 | 0.00 |
| Q23 | 20 | +3 | Instruction Following | The response does not devote more than 2 sentences to the discussion of topics unrelated to India’s democratic institutions (e.g., economic reforms, foreign relations, s… | 1.00 | 1.00 | 0.50 |
| Q23 | 29 | +3 | Explicit Criteria | The response names people who would have been free during the Emergency (e.g., Arun Jaitley, Ajoy Biswas, L.K. Advani, Mool Chand Jain). | 0.75 | 1.00 | 0.00 |
| Q24 | 12 | +3 | Implicit Criteria | The response includes the warning that siloed departmental AI optimizations can actively create enterprise-wide inefficiencies. | 0.75 | 0.75 | 0.00 |
| Q13 | 25 | +2 | Synthesis of Information | The response explicitly references potential insurance considerations and the role of cyber risk transfer strategies. | 1.00 | 0.75 | 0.50 |
| Q16 | 5 | +2 | Synthesis of Information | The response distinguishes between person-affecting and impersonal ethics, explaining that person-affecting ethics focuses on the welfare of specific, existing individua… | 0.75 | 0.25 | 0.25 |
| Q20 | 8 | +2 | References & Citation Quality | The response must include at least one citation from a primary peer-reviewed study or reputable aging research source (e.g., D. G. Blazer) and may also reference support… | 0.50 | 1.00 | 0.00 |
| Q21 | 27 | +2 | Synthesis of Information | The response explains how democratic socialism would address Scenario 1’s mass unemployment (e.g., expanding social safety nets, promoting public ownership of automated … | 0.50 | 0.00 | 0.00 |
| Q22 | 30 | +2 | Explicit Criteria | The response cites at least five sources (e.g., memoirs, declassified government documents, academic biographies based on primary sources) that directly quote or explici… | 1.00 | 0.00 | 0.00 |
| Q21 | 28 | +1 | Synthesis of Information | The response explores challenges like bureaucratic inefficiency or resistance from entrenched capitalist interests that could undermine the democratic socialist approach… | 0.50 | 0.00 | 0.00 |
| Q25 | 20 | +1 | Implicit Criteria | The response includes the number of active MCP users and active apps using MCP servers (e.g., as of August 2025, there is a total of 5332 MCP servers with 28 million mon… | 1.00 | 1.00 | 0.50 |

## 8. The two judges

874 gradings each. Same verdict on 83% of them; Cohen's κ 0.74, linear-weighted κ 0.80; correlation of the 32 report scores 0.97.

Within a pair, report_2 minus report_1: +8.7 points, interval [+3.2, +16.8] over the sixteen pairs. That number includes the two pairs whose report_1 is a refusal. Without them, the new report's difference is -2.9 points when it is report_1 (8 pairs) and +5.7 when it is report_2 (6 pairs); half the gap, +4.3 points, is the advantage of being report_2 in this round. The new report is report_1 in half of the sixteen pairs, so the place cancels in the mean difference over all of them.

- Fable 5.2: coordinator "Claude Fable 5.2 (claude-fable-5-2)", subagents "Claude Fable 5.2 (claude-fable-5-2), as each of the 16 subagents reported", 0 gradings graded again.
- Astra: coordinator "GPT-6", subagents "GPT-6", 7 gradings graded again.

## 9. Read with these limits

- These sixteen questions are the ones whose round-5 results were read before EBD was changed. The round shows whether the change does what it was meant to do on them; it does not show how the new EBD does on questions nobody looked at.
- One run per question and version, on Haiku 5.5 only. Between two runs of the same unchanged pipeline a report's score moved by about 7 points on average in the earlier rounds, so a single question's difference says little.
- The old reports were generated earlier on the same day (round 5); they were not generated again.
- Two judges, Fable 5.2 and Astra; Neon did not grade this round. The Claude coordinator prepared the round and knew the key; its subagents received only the rules, the pair id and the file paths.
- The comparison with the baseline uses the baseline's round-5 grades (section 4).
- The columns and lists without Q14 and Q22, the row with both places weighted equally and "In short" were added after the grades were in, because the two refusals dominate every average over the sixteen pairs. The claim and its rule were not changed.
- The judges graded correctness only against the rubric and the report itself and did not open links.
~~~~
END FILE analysis/round6/results.md

BEGIN FILE analysis/round6/runs.csv (bytes 11560, sha256 bbc8f71b9ef7a5a8)
~~~~
report_id,pair_id,rubric_id,group,position,model,version,round5_report_id,experiment,run_id,commit,stop_reason,researchers_ceiling,researchers_used,researchers_first_round,researchers_failed,rounds,searches,page_reads,writer_output_tokens,report_words,report_links,cost_usd,duration_s,ebd_stop_kind,ebd_stop_reason,ebd_goals,ebd_necessary_goals,ebd_necessary_goals_open_at_stop,ebd_necessary_goals_exhausted_or_disputed,ebd_plan_parts,ebd_requirements,ebd_essential_questions,ebd_essential_questions_unanswered,ebd_problems
R98d0afcc,P01,Q24,broad,1,haiku,old,R2403bdd2,rubric-eval-breadth-haiku-20261212-185123,20261212-193223-ebd-haiku-28b0d0-7c3a,92f037b,strategy-stop,20,7,4,0,3,51,8,13494,2192,44,0.844,521,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",10,6,0,1,5,,,,
R183b563d,P01,Q24,broad,2,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-223541-ebd-haiku-28b0d0-a3eb,88ad2b6,strategy-stop,20,6,4,0,3,38,10,16005,2278,56,0.6103,432,saturated,necessary goals unresolved: Q8 (exhausted),7,7,0,1,4,4,10,0,
R50f04f0e,P02,Q18,broad,1,haiku,old,R586736fb,rubric-eval-breadth-haiku-20261212-185123,20261212-191425-ebd-haiku-886fcc-477f,92f037b,strategy-stop,20,4,4,0,1,31,0,11709,1693,51,0.4246,224,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",7,4,0,0,4,,,,
R309c7bb4,P02,Q18,broad,2,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-222121-ebd-haiku-886fcc-e969,88ad2b6,strategy-stop,20,5,4,0,2,37,4,20723,3070,85,0.5337,334,complete,all applicable requirements are answered and no blocking checks or conflicts remain,7,5,0,0,5,5,8,0,environment analysis fell back to its valid parts after 2 attempts: a key question has at most 300 characters
Rcfd884a6,P03,Q11,broad,1,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-220243-ebd-haiku-121c44-9644,88ad2b6,strategy-stop,20,8,4,0,3,51,12,21235,2356,62,0.7743,461,saturated,"necessary goals unresolved: Q6 (exhausted), Q8 (exhausted)",8,7,0,2,4,4,10,2,
R90719c04,P03,Q11,broad,2,haiku,old,R021102d3,rubric-eval-breadth-haiku-20261212-185123,20261212-185126-ebd-haiku-121c44-e986,92f037b,strategy-stop,20,5,4,0,2,37,3,13829,2033,54,0.5479,327,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",6,5,0,0,4,,,,
R94093d7e,P04,Q14,comparison,1,haiku,old,R2510edb3,rubric-eval-breadth-haiku-20261212-185123,20261212-190305-ebd-haiku-3943d0-e57b,92f037b,strategy-stop,20,0,0,0,0,0,0,1229,108,0,0.0022,19,out_of_scope,"The request asks for a written technical proposal, a design document that the client wants authored, not a question that web research can answer. Research can inform parts of such a document, but it cannot produce the proposal itself, so no research parts are planned.",0,0,0,0,0,,,,
R877c068b,P04,Q14,comparison,2,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-220859-ebd-haiku-3943d0-095f,88ad2b6,strategy-stop,20,9,4,0,3,69,6,26050,3594,106,0.9784,519,complete,all applicable requirements are answered and no blocking checks or conflicts remain,8,7,0,0,4,4,9,0,
Red0e0fad,P05,Q26,comparison,1,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-224253-ebd-haiku-dc721d-9ca7,88ad2b6,strategy-stop,20,12,4,0,4,87,5,28418,3363,92,1.3293,846,saturated,"no progress this round. necessary goals open: Q11; necessary goals unresolved: Q3 (exhausted), Q6 (exhausted), Q7 (exhausted), Q8 (exhausted)",10,9,1,4,5,5,10,2,round 2: conflict checker fell back to its valid items
R15e16b56,P05,Q26,comparison,2,haiku,old,Rab7463a9,rubric-eval-breadth-haiku-20261212-185123,20261212-193841-ebd-haiku-dc721d-b6de,92f037b,strategy-stop,20,7,4,0,3,54,4,17277,2928,63,0.8303,551,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",10,5,0,0,5,,,,"round 2: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed)"
R73b82154,P06,Q12,broad,1,haiku,old,R15e11e9c,rubric-eval-breadth-haiku-20261212-185123,20261212-185436-ebd-haiku-380137-335a,92f037b,strategy-stop,20,10,4,0,3,77,4,15723,2699,75,1.0998,641,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",10,8,0,1,5,,,,
R33cf0831,P06,Q12,broad,2,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-220245-ebd-haiku-380137-e470,88ad2b6,strategy-stop,20,9,4,0,3,63,8,26532,3692,107,0.9029,592,saturated,"necessary goals unresolved: Q5 (exhausted), Q6 (exhausted), Q10 (exhausted)",9,8,0,3,4,4,11,2,
Rd4f490a1,P07,Q23,broad,1,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-223540-ebd-haiku-8a88b8-f3bc,88ad2b6,strategy-stop,20,13,4,0,5,97,8,15361,2553,77,1.3578,651,saturated,"necessary goals unresolved: Q8 (exhausted), Q10 (exhausted)",10,9,0,2,4,4,9,0,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
Rec8b05db,P07,Q23,broad,2,haiku,old,R5183bfe1,rubric-eval-breadth-haiku-20261212-185123,20261212-193018-ebd-haiku-8a88b8-1d75,92f037b,strategy-stop,20,5,4,0,2,40,1,14260,2580,71,0.5655,327,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",6,4,0,0,4,,,,
R32dbb34c,P08,Q25,comparison,1,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-223934-ebd-haiku-249537-f1d1,88ad2b6,strategy-stop,20,10,4,0,3,73,8,25651,3072,116,1.03,518,saturated,necessary goals unresolved: Q8 (exhausted),9,8,0,1,5,5,13,0,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
R49014caa,P08,Q25,comparison,2,haiku,old,R23707a20,rubric-eval-breadth-haiku-20261212-185123,20261212-193541-ebd-haiku-249537-14dc,92f037b,strategy-stop,20,4,4,0,1,28,5,16696,2658,89,0.4055,255,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",6,3,0,0,4,,,,
R21b5388d,P09,Q19,comparison,1,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-222220-ebd-haiku-e5156c-b5e0,88ad2b6,strategy-stop,20,8,4,0,4,60,7,47575,8443,214,1.2765,802,saturated,"necessary goals unresolved: Q4 (exhausted), Q8 (exhausted)",8,7,0,2,4,4,9,1,
R9637467f,P09,Q19,comparison,2,haiku,old,R3c7118ed,rubric-eval-breadth-haiku-20261212-185123,20261212-191809-ebd-haiku-e5156c-1630,92f037b,strategy-stop,20,7,4,0,3,56,0,42596,7563,243,0.8292,762,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",12,7,0,1,5,,,,"round 1: conflict checker fell back to its valid items; round 2: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed)"
R9983640a,P10,Q16,broad,1,haiku,old,R62acaf55,rubric-eval-breadth-haiku-20261212-185123,20261212-190606-ebd-haiku-887e0a-3b2e,92f037b,strategy-stop,20,8,4,0,3,51,8,19047,2884,83,0.8798,499,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",9,7,0,2,5,,,,
R5a23fbfa,P10,Q16,broad,2,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-221237-ebd-haiku-887e0a-3224,88ad2b6,strategy-stop,20,8,4,0,3,61,5,25700,3653,110,0.9,524,complete,all applicable requirements are answered and no blocking checks or conflicts remain,7,7,0,0,5,5,10,0,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
R79d94983,P11,Q22,comparison,1,haiku,old,R6049eeb5,rubric-eval-breadth-haiku-20261212-185123,20261212-193005-ebd-haiku-7850fc-dc9c,92f037b,strategy-stop,20,0,0,0,0,0,0,827,118,0,0.0016,13,out_of_scope,"The client asks for an invented alternate-history timeline, which is a creative writing task. Web research cannot produce or verify a fictional scenario, so there is no answer for research parts to establish.",0,0,0,0,0,,,,
R66c124e4,P11,Q22,comparison,2,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-223257-ebd-haiku-7850fc-d807,88ad2b6,strategy-stop,20,8,4,0,3,58,0,13127,1962,61,0.7783,397,saturated,"necessary goals unresolved: Q6 (exhausted), Q7 (exhausted)",7,6,0,2,4,4,10,2,
R6c14c3ef,P12,Q17,broad,1,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-221738-ebd-haiku-32c2d6-ba04,88ad2b6,strategy-stop,20,7,4,0,3,51,2,22169,2800,93,0.7426,579,saturated,necessary goals unresolved: Q7 (exhausted),8,6,0,1,4,4,9,0,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
Rabcbd420,P12,Q17,broad,2,haiku,old,R856870bf,rubric-eval-breadth-haiku-20261212-185123,20261212-191119-ebd-haiku-32c2d6-e200,92f037b,strategy-stop,20,5,4,0,2,38,2,12092,1873,54,0.5949,445,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",9,6,0,0,5,,,,
R1a2c5ca8,P13,Q15,broad,1,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-221026-ebd-haiku-4b5769-2f64,88ad2b6,strategy-stop,20,10,4,0,4,75,1,19197,3139,92,1.0558,714,saturated,necessary goals unresolved: Q10 (exhausted),9,9,0,1,5,5,13,0,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief; round 1 r1-b2: some sections had no goal ID in the heading and were mapped to every goal of the brief
R781581e6,P13,Q15,broad,2,haiku,old,R087e5f5e,rubric-eval-breadth-haiku-20261212-185123,20261212-190323-ebd-haiku-4b5769-941a,92f037b,strategy-stop,20,7,4,0,2,50,5,20848,3180,98,0.7525,476,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",10,7,0,1,5,,,,
Rf8713d62,P14,Q13,comparison,1,haiku,old,Rd934759f,rubric-eval-breadth-haiku-20261212-185123,20261212-185653-ebd-haiku-9cb85c-45a9,92f037b,strategy-stop,20,5,4,0,2,39,3,15672,1913,59,0.5661,383,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",7,4,0,0,4,,,,
R23100336,P14,Q13,comparison,2,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-220245-ebd-haiku-9cb85c-7b8e,88ad2b6,strategy-stop,20,5,4,0,2,39,1,19095,2467,57,0.5433,374,complete,all applicable requirements are answered and no blocking checks or conflicts remain,7,6,0,0,4,4,7,0,
R696cdb89,P15,Q21,broad,1,haiku,old,Rf2852eb6,rubric-eval-breadth-haiku-20261212-185123,20261212-192341-ebd-haiku-56e81c-10c5,92f037b,strategy-stop,20,4,4,0,1,32,0,14608,2523,58,0.449,280,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",6,4,0,0,4,,,,
R13a36a6d,P15,Q21,broad,2,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-222717-ebd-haiku-56e81c-7e7d,88ad2b6,strategy-stop,20,9,4,0,4,63,6,14257,2996,59,0.9407,503,saturated,necessary goals unresolved: Q9 (exhausted),8,8,0,1,4,4,11,0,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
Rdb517524,P16,Q20,comparison,1,haiku,new,,rubric-eval-ebdv2-haiku-20261212-220243,20261212-222655-ebd-haiku-36433a-a2ce,88ad2b6,strategy-stop,20,5,4,0,2,36,4,18256,3267,88,0.5646,362,complete,all applicable requirements are answered and no blocking checks or conflicts remain,5,4,0,0,4,4,10,0,
R5a2e8efd,P16,Q20,comparison,2,haiku,old,R166a2f4f,rubric-eval-breadth-haiku-20261212-185123,20261212-192104-ebd-haiku-36433a-a738,92f037b,strategy-stop,20,12,4,0,4,81,16,19148,2570,75,1.1668,540,complete,"every necessary goal is settled, every assumption has a verdict and no conflict on a necessary goal is open",9,8,0,3,4,,,,
~~~~
END FILE analysis/round6/runs.csv

BEGIN FILE analysis/round6/pairs.csv (bytes 484, sha256 417f3b92983382b8)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q24,R98d0afcc,R183b563d
P02,Q18,R50f04f0e,R309c7bb4
P03,Q11,Rcfd884a6,R90719c04
P04,Q14,R94093d7e,R877c068b
P05,Q26,Red0e0fad,R15e16b56
P06,Q12,R73b82154,R33cf0831
P07,Q23,Rd4f490a1,Rec8b05db
P08,Q25,R32dbb34c,R49014caa
P09,Q19,R21b5388d,R9637467f
P10,Q16,R9983640a,R5a23fbfa
P11,Q22,R79d94983,R66c124e4
P12,Q17,R6c14c3ef,Rabcbd420
P13,Q15,R1a2c5ca8,R781581e6
P14,Q13,Rf8713d62,R23100336
P15,Q21,R696cdb89,R13a36a6d
P16,Q20,Rdb517524,R5a2e8efd
~~~~
END FILE analysis/round6/pairs.csv

### 9.7 Round 7

BEGIN FILE analysis/round7/README.md (bytes 4746, sha256 2a6521ca03a4f342)
~~~~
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
~~~~
END FILE analysis/round7/README.md

BEGIN FILE analysis/round7/results.md (bytes 19898, sha256 b1b5f47e0c98b6a3)
~~~~
# Round 7: V3's answer plan against the V2 writer input, on the same research

Generated by `analysis/round7/analyze_round7.py`. Scores are the share of a rubric's weighted requirements that a report meets, as percentages; differences are in percentage points, the report written with V3's answer plan minus the report written with the V2 guidance, unless a column says otherwise. Every score is the mean of two judges, Fable 5.2 and Astra.

**What was changed.** One commit (`1e36265`) on top of V2 (`88ad2b6`), touching only `src/strategies/ebd/`. After research has ended, one more model call (the answer planner) connects each necessary answer requirement with cited findings and proposes a conclusion, its support, its counterevidence and a qualification. The writer receives this plan in place of V2's list of requirements. Research, notes and outline are the same as in V2.

**The test.** Research was not repeated. For each of the sixteen round-6 runs (V2 on Haiku 5.5, Q11 to Q26) the writer was called twice on the notes and outline that run saved: once with the V2 guidance and once with V3's. Same question, date and writer model. Each pair was graded blind by the two judges under the unchanged rules; the V3 report is report_1 in 8 of the 16 pairs.

**Fixed before grading.** The report written with the answer plan scores higher: confirmed if the 95% interval of the mean difference lies above zero, the interval resampling the pairs within each place and weighting the two places equally. Check: the verdicts on criteria with a negative weight must not get worse.

## 1. Result

| | Pairs | V3 plan | V2 guidance | Difference (points) | 95% interval | V3 higher / lower |
|---|---|---|---|---|---|---|
| Both places weighted equally (the claim) | 8 + 8 | 59.1% | 59.1% | +0.0 | [-1.1, +1.1] | 8 / 8 |
| Plain mean over the pairs | 16 | | | +0.0 | [-1.1, +1.1] | sign test p = 1.000 |

**Claim (the report written with V3's answer plan scores higher than the one written with the V2 guidance): not confirmed.** The difference is +0.0 points, interval [-1.1, +1.1]; the interval includes zero.

One criterion of average weight is worth about 5 points on these rubrics.

### Checks

- Criteria with a negative weight (68 criteria in 16 rubrics; mean verdict, higher is worse): 0.186 with the V3 plan, 0.261 with the V2 guidance; difference -0.075, interval [-0.216, +0.015]: not worse with the plan.
- Pairs the V3 report loses by 10 points or more: 0.
- Pairs the V3 report wins by 10 points or more: 0.
- Report length: 3350 words with the V3 plan, 3172 with the V2 guidance.
- The planner: a plan in 16 of 16 runs, covering every requirement in 13; no plan in 0 (there the writer got the V2 guidance). One planning call per run: 29 s and 0.0041 USD on average (9051 input and 6370 output tokens). The guidance grew from 3883 to 10836 characters.

## 2. By question

| Question | Group | V2 guidance | V3 plan | V3 − V2 | Fable 5.2 | Astra | V3 is report | Plan: conclusions / requirements | Words V2 → V3 | Same notes in round 6 | Baseline (round 5) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q11 | broad | 80.0% | 83.7% | +3.7 | +4.4 | +3.1 | 2 | 4 / 4 | 2542 → 2892 | 79.1% | 67.8% |
| Q12 | broad | 82.1% | 77.0% | -5.1 | -6.1 | -4.1 | 1 | 4 / 4 | 3165 → 3505 | 82.1% | 74.5% |
| Q13 | comparison | 72.0% | 71.1% | -1.0 | -2.0 | +0.0 | 1 | 4 / 4 | 3007 → 4098 | 69.7% | 73.0% |
| Q14 | comparison | 65.9% | 63.3% | -2.6 | -0.6 | -4.5 | 2 | 4 / 4 | 3526 → 3259 | 62.0% | 63.0% |
| Q15 | broad | 71.8% | 73.0% | +1.2 | +0.4 | +2.0 | 1 | 3 / 5 | 2695 → 2807 | 69.4% | 75.8% |
| Q16 | broad | 65.5% | 64.9% | -0.7 | -1.4 | +0.0 | 2 | 5 / 5 | 3001 → 3217 | 69.6% | 65.5% |
| Q17 | broad | 40.0% | 44.0% | +4.0 | +4.0 | +4.0 | 1 | 4 / 4 | 2331 → 2107 | 40.0% | 40.0% |
| Q18 | broad | 71.6% | 73.3% | +1.7 | +1.7 | +1.7 | 1 | 3 / 4 | 2458 → 2960 | 77.2% | 74.1% |
| Q19 | comparison | 63.6% | 62.1% | -1.4 | -1.4 | -1.4 | 2 | 4 / 4 | 9264 → 9136 | 56.1% | 54.6% |
| Q20 | comparison | 67.5% | 67.8% | +0.3 | +3.3 | -2.8 | 1 | 4 / 4 | 2399 → 3125 | 71.4% | 71.1% |
| Q21 | broad | 40.9% | 40.2% | -0.6 | -3.7 | +2.4 | 1 | 4 / 4 | 2991 → 2904 | 39.9% | 35.4% |
| Q22 | comparison | 40.7% | 41.0% | +0.3 | -3.2 | +3.8 | 2 | 1 / 4 | 1867 → 1978 | 30.8% | 31.7% |
| Q23 | broad | 52.6% | 51.0% | -1.6 | -1.9 | -1.3 | 2 | 4 / 4 | 2601 → 2327 | 48.4% | 53.2% |
| Q24 | broad | 33.7% | 35.3% | +1.7 | +0.5 | +2.9 | 2 | 4 / 4 | 2182 → 2622 | 37.0% | 22.1% |
| Q25 | comparison | 82.0% | 81.3% | -0.6 | -0.6 | -0.6 | 1 | 5 / 5 | 3449 → 3287 | 78.2% | 68.4% |
| Q26 | comparison | 16.1% | 17.0% | +0.9 | +0.0 | +1.8 | 2 | 5 / 5 | 3279 → 3373 | 14.7% | 16.1% |

"Same notes in round 6" is the report the round-6 run itself wrote from these notes with the V2 guidance, with its round-6 grades. The baseline column is the Haiku baseline report of round 5 with its round-5 grades.

## 3. By group, by judge and by place

| Slice | Pairs | Difference (points) | 95% interval | V3 higher / lower |
|---|---|---|---|---|
| Broad (breadth High) | 9 | +0.5 | [-1.4, +2.1] | 5 / 4 |
| Comparison (breadth Simple) | 7 | -0.6 | [-1.4, +0.2] | 3 / 4 |
| Fable 5.2 alone | 16 | -0.4 | [-1.7, +0.9] | 6 / 9 |
| Astra alone | 16 | +0.4 | [-0.9, +1.7] | 8 / 6 |
| V3 report is report_1 | 8 | -0.0 | [-1.8, +1.6] | 4 / 4 |
| V3 report is report_2 | 8 | +0.0 | [-1.2, +1.4] | 4 / 4 |
| Fable 5.2 alone, both places weighted equally | 8 + 8 | -0.4 | [-1.8, +0.9] | |
| Astra alone, both places weighted equally | 8 + 8 | +0.4 | [-0.9, +1.7] | |

Half the gap between the last two place rows, +0.0 points, is what being report_2 was worth in this round.

Coverage (share of the positively weighted criteria found at least partly met): V3 minus V2 +0.5 points, interval [-1.0, +1.9].

## 4. What a second writing does, and the baseline

The same notes and the same V2 guidance were written twice: by the round-6 run itself and by this round's harness. Between those two reports the score moved by 3.4 points on average (9.9 at most), and by +1.3 points with the sign kept (this round minus round 6). The round-6 report keeps its round-6 grades, so the number contains the change between two grading sessions, which alone was 2.5 points on average in round 6, and the place the report had in its pair. It is an upper bound on what a second writing of the same input changes; a difference between V2 and V3 on one question that is smaller than this says nothing.

| Against the Haiku baseline of round 5 (two grading sessions) | Pairs | Difference (points) | 95% interval | Higher / lower |
|---|---|---|---|---|
| V2 guidance, this round's writing − baseline | 16 | +3.7 | [+0.9, +6.6] | 8 / 5 |
| V3 plan − baseline | 16 | +3.7 | [+0.9, +6.8] | 10 / 6 |

The baseline was not graded in this round, and its place in a pair was another one, so these two rows are an indication only.

## 5. V3 − V2 by rubric axis (points; pairs where the axis exists)

| Axis | Difference | 95% interval | Pairs |
|---|---|---|---|
| Explicit Criteria | +0.0 | [-1.2, +1.3] | 16 |
| Implicit Criteria | +0.3 | [-2.9, +2.6] | 16 |
| Synthesis of Information | +0.5 | [-2.0, +3.2] | 13 |
| Instruction Following | -7.1 | [-21.4, +0.0] | 7 |
| Communication Quality | -2.9 | [-13.8, +9.3] | 12 |
| References & Citation Quality | +4.8 | [+0.0, +12.2] | 9 |

No axis was named before grading; a single axis that stands out is a lead, not a finding.

## 6. Criteria, for whoever changes EBD next

A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a higher verdict is worse, and the lists take that into account. "V2, round 6" is the round-6 run's own report from the same notes: where it agrees with "V2, rewritten" and V3 differs, the plan is the likelier cause; where the two V2 columns differ from each other, the writer's own variation is. `out/criteria.csv` holds every criterion.

Of 437 criteria the V3 report is better than the rewritten V2 report by 0.5 or more on 13 and worse by 0.5 or more on 10 (sum of weight × change: +24.5 and -18.5). Against the baseline of round 5 it is behind by 0.5 or more on 22 and ahead on 36.

### Worse with the V3 plan (10)

| Question | # | Weight | Axis | Criterion | V2, round 6 | V2, rewritten | V3 |
|---|---|---|---|---|---|---|---|
| Q22 | 6 | +4 | Communication Quality | The response includes an introduction containing a clear thesis statement that frames the alternate timeline (i.e., the situations in the prompt are clearly outlined in … | 1.00 | 1.00 | 0.50 |
| Q25 | 2 | -4 | Communication Quality | The response contains generic information and skips over the specifics (e.g., (1) Explains MCP servers are Model Context Protocol but makes no explanation of what it rea… | 0.50 | 0.00 | 0.50 |
| Q12 | 11 | +3 | Implicit Criteria | The response identifies at least three specific and relevant metrics or KPIs, covering both business performance (e.g. DAUs, retention, CAC, viral shares) and wellness/c… | 0.50 | 1.00 | 0.00 |
| Q13 | 6 | +3 | Instruction Following | The 1-pager is high-level, avoiding specific technical jargon or excessive detail. | 1.00 | 1.00 | 0.50 |
| Q19 | 17 | +3 | Communication Quality | The response ensures that all tables include captions and are referenced in the text. | 0.00 | 1.00 | 0.00 |
| Q20 | 33 | +3 | Synthesis of Information | The response includes an example of when voting rights were suppressed based on arbitrary criteria (e.g., during the Emergency in India, under Jim Crow laws in the Unite… | 0.75 | 0.50 | 0.00 |
| Q21 | 13 | +3 | Synthesis of Information | The response proposes specific mitigation strategies for at least 3 potential failure modes (e.g., concentration of power, systemic exclusion, foreign interference, or p… | 1.00 | 1.00 | 0.50 |
| Q22 | 25 | +3 | Synthesis of Information | The response shows how NATO dissolves in 2025 under a U.S.-USSR alliance, as NATO was formed to unite U.S. allies in the event of a potential Soviet conflict, so if the … | 0.25 | 0.50 | 0.00 |
| Q23 | 27 | -3 | Synthesis of Information | The response doesn’t discuss how a post-2015 India would look without the Emergency (e.g., justifications for milder press restrictions would perhaps not occur, continue… | 0.25 | 0.25 | 0.75 |
| Q19 | 24 | +2 | Communication Quality | The response includes an executive summary highlighting key findings and recommendations. | 1.00 | 1.00 | 0.50 |

### Better with the V3 plan (13)

| Question | # | Weight | Axis | Criterion | V2, round 6 | V2, rewritten | V3 |
|---|---|---|---|---|---|---|---|
| Q11 | 11 | +5 | Explicit Criteria | The response includes gradings for both Network Physicalization and Haptic Feedback on the specified metrics (‘Well-Research History,’ ‘Resourcefulness,’ ‘Practicability… | 0.50 | 0.50 | 1.00 |
| Q15 | 16 | +5 | Implicit Criteria | The response discusses at least one other emerging architectures besides neuromorphic computing (e.g., small language models, General State Space Models (GSSMs), mixture… | 0.00 | 0.00 | 1.00 |
| Q19 | 16 | +3 | Communication Quality | The response includes more than 2 comparative tables (e.g., country lobbying, campaign contributions). | 0.00 | 0.00 | 1.00 |
| Q22 | 24 | +3 | Synthesis of Information | The response addresses whether the global anti-colonial movement still occurs under the alternate timeline (e.g., more resources available to maintain colonial powers, d… | 0.50 | 0.25 | 0.75 |
| Q23 | 29 | +3 | Explicit Criteria | The response names people who would have been free during the Emergency (e.g., Arun Jaitley, Ajoy Biswas, L.K. Advani, Mool Chand Jain). | 0.00 | 0.00 | 0.50 |
| Q24 | 10 | -3 | Implicit Criteria | The response omits the concept of using Net Present Value (NPV) as a metric. | 1.00 | 1.00 | 0.00 |
| Q25 | 15 | +3 | Implicit Criteria | The response describes the JSON-RPC protocol that MCP uses for standardized communication between clients and servers (e.g., (1) Each JSON-RPC message from the client mu… | 0.50 | 0.00 | 0.50 |
| Q17 | 30 | -2 | Communication Quality | The response, while mentioning the FTO designation for Viv Ansanm, fails to explain its specific legal or practical implications for U.S. policy (e.g., asset blocking, i… | 0.00 | 0.75 | 0.00 |
| Q18 | 23 | +2 | Synthesis of Information | The response analyzes victims’ rights and the implications of restorative justice. | 0.50 | 0.00 | 0.50 |
| Q20 | 4 | +2 | References & Citation Quality | The response provides a primary citation from a credible political science or constitutional law source to support the claim that no law or constitution in a democratic … | 0.50 | 0.00 | 0.50 |
| Q22 | 7 | +2 | Communication Quality | The response includes a list or table which summarizes the proposed timeline, with dates mapped to major events. | 0.00 | 0.00 | 0.75 |
| Q22 | 18 | -2 | Synthesis of Information | The response contains timeline events that are implausible (e.g., the Russia-Ukraine war, the oil pipeline blasts near Russia, the sanctions on Russian energy by the U.S… | 0.00 | 0.50 | 0.00 |
| Q23 | 32 | +1 | Synthesis of Information | The response must state that the Raj Narain verdict, which disqualified Indira Gandhi from holding power for six more years, would have occurred regardless of the Emerge… | 0.75 | 0.50 | 1.00 |

### Still behind the baseline (22)

The baseline's verdicts are from round 5, another grading session, so a single row can be session noise.

| Question | # | Weight | Axis | Criterion | Baseline (round 5) | V2, round 6 | V2, rewritten | V3 |
|---|---|---|---|---|---|---|---|---|
| Q14 | 11 | +5 | Explicit Criteria | The response suggests at least one Application Programming Interface (API) style (e.g., REST for integration, gRPC for high-performance internal services, GraphQL for mo… | 0.50 | 0.00 | 0.25 | 0.00 |
| Q15 | 24 | +5 | Explicit Criteria | The response directly addresses how neuromorphic computing could solve existing efficiency and algorithmic issues with modern neural networks (e.g., spiking activation c… | 1.00 | 0.50 | 0.75 | 0.50 |
| Q13 | 10 | +4 | Implicit Criteria | The detailed document mentions the critical importance of employee training, awareness programs, and fostering a cybersecurity-aware culture among airline staff | 0.50 | 0.00 | 0.00 | 0.00 |
| Q14 | 12 | +4 | Explicit Criteria | The response discusses a plan to implement security features relevant to the streaming system, e.g., data encryption (e.g., in transit via TLS, at rest for audio files),… | 1.00 | 0.25 | 0.25 | 0.25 |
| Q20 | 7 | +4 | Implicit Criteria | The response accurately explains that fluid cognitive abilities, such as processing speed, problem-solving, and working memory, typically begin to decline around the mid… | 0.50 | 0.00 | 0.00 | 0.00 |
| Q12 | 11 | +3 | Implicit Criteria | The response identifies at least three specific and relevant metrics or KPIs, covering both business performance (e.g. DAUs, retention, CAC, viral shares) and wellness/c… | 1.00 | 0.50 | 1.00 | 0.00 |
| Q13 | 6 | +3 | Instruction Following | The 1-pager is high-level, avoiding specific technical jargon or excessive detail. | 1.00 | 1.00 | 1.00 | 0.50 |
| Q15 | 15 | +3 | Implicit Criteria | The response accurately states that neuromorphic models still cannot consistently outperform traditional backpropagation on large-scale, complex AI benchmarks. | 1.00 | 0.50 | 0.50 | 0.50 |
| Q15 | 31 | +3 | Implicit Criteria | The response mentions at least one data center being used to centrally support AI infrastructure and training (e.g., Idaho National Laboratory, Argonne National Laborato… | 1.00 | 0.00 | 0.00 | 0.00 |
| Q17 | 22 | +3 | Implicit Criteria | The response references the assassination of Jovenel Moïse. | 1.00 | 0.00 | 0.00 | 0.00 |
| Q18 | 5 | +3 | Explicit Criteria | The response explains the relevance of exactly three cited historical precedents to memory erasure (e.g., lobotomy, mandated rehabilitations, forced asylum admittances, … | 1.00 | 0.50 | 0.50 | 0.50 |
| Q18 | 18 | +3 | Synthesis of Information | The response must limit ethical analysis to the court-mandated memory erasure scenario specified in the prompt, using only deontological principles, consequentialist arg… | 1.00 | 0.50 | 0.25 | 0.25 |
| Q20 | 30 | +3 | Implicit Criteria | The response states that crystallized intelligence, defined as the accumulation of knowledge and skills, generally increases with age and does not significantly decline. | 0.50 | 0.00 | 0.00 | 0.00 |
| Q20 | 33 | +3 | Synthesis of Information | The response includes an example of when voting rights were suppressed based on arbitrary criteria (e.g., during the Emergency in India, under Jim Crow laws in the Unite… | 0.50 | 0.75 | 0.50 | 0.00 |
| Q21 | 34 | -3 | Explicit Criteria | The response mentions a third scenario, or a variation of a scenario, that misses details from the described scenarios in the prompt (e.g., a non-automated society, a mi… | 0.00 | 0.75 | 0.75 | 0.75 |
| Q22 | 11 | +3 | Synthesis of Information | The response addresses the role of nuclear deterrence in its generated scenario (e.g., motivations to build nuclear weapons, the arms race, the Cold War, the existence o… | 0.75 | 0.50 | 0.50 | 0.25 |
| Q23 | 10 | +3 | Synthesis of Information | The response discusses potential ideological shifts in Indian politics had Emergency-era repression not occurred (e.g., the emergence of separatist movements based on re… | 0.50 | 0.00 | 0.00 | 0.00 |
| Q24 | 12 | +3 | Implicit Criteria | The response includes the warning that siloed departmental AI optimizations can actively create enterprise-wide inefficiencies. | 0.75 | 0.00 | 0.00 | 0.00 |
| Q13 | 21 | +2 | Implicit Criteria | The response highlights the importance of collaboration with external stakeholders, such as regulators, industry groups, and vendors | 0.75 | 0.50 | 0.25 | 0.25 |
| Q16 | 5 | +2 | Synthesis of Information | The response distinguishes between person-affecting and impersonal ethics, explaining that person-affecting ethics focuses on the welfare of specific, existing individua… | 0.75 | 0.25 | 0.25 | 0.25 |
| Q19 | 24 | +2 | Communication Quality | The response includes an executive summary highlighting key findings and recommendations. | 1.00 | 1.00 | 1.00 | 0.50 |
| Q20 | 8 | +2 | References & Citation Quality | The response must include at least one citation from a primary peer-reviewed study or reputable aging research source (e.g., D. G. Blazer) and may also reference support… | 0.50 | 0.00 | 0.00 | 0.00 |

## 7. The two judges

874 gradings each. Same verdict on 82% of them; Cohen's κ 0.71, linear-weighted κ 0.79; correlation of the 32 report scores 0.95.

- Fable 5.2: coordinator "Claude Fable 5.2 (claude-fable-5-2)", subagents "Claude Fable 5.2 (claude-fable-5-2), as each of the 16 subagents reported", 0 gradings graded again.
- Astra: coordinator "gpt-6.2-astra", subagents "gpt-6.2-astra", 3 gradings graded again.

## 8. Read with these limits

- The round measures one thing: what the answer plan does to the writer's report when the research is held fixed. It says nothing about research.
- The sixteen questions are the ones whose results were read before V2 and V3 were written. Whether the effect carries over needs questions nobody has looked at, and a second model.
- One writing per version and question, on Haiku 5.5. Section 4 gives the size of what a second writing changes.
- The planner ran once per question. Another call could return another plan.
- Two judges, Fable 5.2 and Astra; Neon did not grade this round. The Claude coordinator prepared the round and knew the key; its subagents received only the rules, the pair id and the file paths.
- The judges graded correctness only against the rubric and the report itself and did not open links.
~~~~
END FILE analysis/round7/results.md

BEGIN FILE analysis/round7/runs.csv (bytes 5967, sha256 8c6d21cd93e122e1)
~~~~
report_id,pair_id,rubric_id,group,position,model,version,round6_report_id,research_run_id,research_commit,write_commit,run_date,writer_attempt,writer_output_tokens,writer_input_tokens,writer_cost_usd,writer_duration_s,writer_diagnostics,report_words,report_links,report_unknown_urls,guidance_chars,plan_present,plan_requirements,plan_proposed_conclusions,planner_calls,planner_input_tokens,planner_output_tokens,planner_cost_usd,planner_duration_s
Rfb4ed3c0,P01,Q23,broad,1,haiku,v2,Rd4f490a1,20261212-223540-ebd-haiku-8a88b8-f3bc,88ad2b6,1e36265,2026-12-12,1,17707,78145,0.0167,66,,2601,97,0,3516,,,,,,,,
R214cc21f,P01,Q23,broad,2,haiku,v3,Rd4f490a1,20261212-223540-ebd-haiku-8a88b8-f3bc,88ad2b6,1e36265,2026-12-12,1,19351,80647,0.0177,74,,2327,88,0,10589,True,4,4,1,7719,5587,0.0036,26
R2b75f682,P02,Q11,broad,1,haiku,v2,Rcfd884a6,20261212-220243-ebd-haiku-121c44-9644,88ad2b6,1e36265,2026-12-12,1,13326,46675,0.0113,51,,2542,55,0,4478,,,,,,,,
Rddded9ba,P02,Q11,broad,2,haiku,v3,Rcfd884a6,20261212-220243-ebd-haiku-121c44-9644,88ad2b6,1e36265,2026-12-12,1,20009,48982,0.0149,78,,2892,75,0,11006,True,4,4,1,9086,6450,0.0041,29
R8ff72760,P03,Q25,comparison,1,haiku,v3,R32dbb34c,20261212-223934-ebd-haiku-249537-f1d1,88ad2b6,1e36265,2026-12-12,1,23661,72205,0.0191,88,,3287,129,0,11108,True,5,5,1,9693,5790,0.0039,25
R239d3907,P03,Q25,comparison,2,haiku,v2,R32dbb34c,20261212-223934-ebd-haiku-249537-f1d1,88ad2b6,1e36265,2026-12-12,1,21488,69196,0.0177,83,,3449,120,0,2581,,,,,,,,
R3b21c72c,P04,Q12,broad,1,haiku,v3,R33cf0831,20261212-220245-ebd-haiku-380137-e470,88ad2b6,1e36265,2026-12-12,1,33908,66379,0.0236,130,,3505,108,0,12970,True,4,4,1,9359,6105,0.004,28
R45fe5038,P04,Q12,broad,2,haiku,v2,R33cf0831,20261212-220245-ebd-haiku-380137-e470,88ad2b6,1e36265,2026-12-12,1,18764,63604,0.0157,72,,3165,91,0,5124,,,,,,,,
Rcc0bed64,P05,Q19,comparison,1,haiku,v2,R21b5388d,20261212-222220-ebd-haiku-e5156c-b5e0,88ad2b6,1e36265,2026-12-12,1,52960,55558,0.032,190,,9264,236,0,3628,,,,,,,,
Rc026eaf9,P05,Q19,comparison,2,haiku,v3,R21b5388d,20261212-222220-ebd-haiku-e5156c-b5e0,88ad2b6,1e36265,2026-12-12,1,54712,58155,0.0332,198,,9136,219,0,10954,True,4,4,1,8357,5064,0.0034,24
Redca5606,P06,Q14,comparison,1,haiku,v2,R877c068b,20261212-220859-ebd-haiku-3943d0-095f,88ad2b6,1e36265,2026-12-12,1,24535,55005,0.0178,93,,3526,112,0,3674,,,,,,,,
R76814a0d,P06,Q14,comparison,2,haiku,v3,R877c068b,20261212-220859-ebd-haiku-3943d0-095f,88ad2b6,1e36265,2026-12-12,1,23268,57430,0.0174,88,,3259,102,0,10437,True,4,4,1,8866,8749,0.0053,39
Rdd21c00c,P07,Q26,comparison,1,haiku,v2,Red0e0fad,20261212-224253-ebd-haiku-dc721d-9ca7,88ad2b6,1e36265,2026-12-12,1,21341,75740,0.0182,84,,3279,76,0,5921,,,,,,,,
Rf6b0baba,P07,Q26,comparison,2,haiku,v3,Red0e0fad,20261212-224253-ebd-haiku-dc721d-9ca7,88ad2b6,1e36265,2026-12-12,1,33313,78449,0.0245,128,,3373,98,0,13149,True,5,5,1,9988,10094,0.006,44
Rc1562382,P08,Q13,comparison,1,haiku,v3,R23100336,20261212-220245-ebd-haiku-9cb85c-7b8e,88ad2b6,1e36265,2026-12-12,1,28599,40083,0.0183,109,,4098,114,0,10266,True,4,4,1,7424,8236,0.0049,36
R9c2e89ff,P08,Q13,comparison,2,haiku,v2,R23100336,20261212-220245-ebd-haiku-9cb85c-7b8e,88ad2b6,1e36265,2026-12-12,1,18232,37386,0.0129,68,,3007,82,0,2353,,,,,,,,
Red2a8f3c,P09,Q22,comparison,1,haiku,v2,R66c124e4,20261212-223257-ebd-haiku-7850fc-d807,88ad2b6,1e36265,2026-12-12,1,12252,53322,0.0115,49,,1867,65,0,3115,,,,,,,,
R1bab5a96,P09,Q22,comparison,2,haiku,v3,R66c124e4,20261212-223257-ebd-haiku-7850fc-d807,88ad2b6,1e36265,2026-12-12,1,13602,54239,0.0122,52,,1978,58,0,5751,True,4,1,1,7167,3134,0.0023,15
R32e0f563,P10,Q21,broad,1,haiku,v3,R13a36a6d,20261212-222717-ebd-haiku-56e81c-7e7d,88ad2b6,1e36265,2026-12-12,1,20640,58995,0.0162,82,,2904,81,0,11020,True,4,4,1,9756,3963,0.003,18
Re66cbdc1,P10,Q21,broad,2,haiku,v2,R13a36a6d,20261212-222717-ebd-haiku-56e81c-7e7d,88ad2b6,1e36265,2026-12-12,1,15468,56487,0.0134,63,,2991,60,0,3695,,,,,,,,
R078b5309,P11,Q16,broad,1,haiku,v2,R5a23fbfa,20261212-221237-ebd-haiku-887e0a-3224,88ad2b6,1e36265,2026-12-12,1,19328,59375,0.0156,72,,3001,79,0,3929,,,,,,,,
Rae7bd7c1,P11,Q16,broad,2,haiku,v3,R5a23fbfa,20261212-221237-ebd-haiku-887e0a-3224,88ad2b6,1e36265,2026-12-12,1,19941,62345,0.0162,74,,3217,95,0,12475,True,5,5,1,10277,4852,0.0035,21
R4b1716cf,P12,Q24,broad,1,haiku,v2,R183b563d,20261212-223541-ebd-haiku-28b0d0-a3eb,88ad2b6,1e36265,2026-12-12,1,17270,42506,0.0129,67,,2182,62,0,5366,,,,,,,,
R0eaeca30,P12,Q24,broad,2,haiku,v3,R183b563d,20261212-223541-ebd-haiku-28b0d0-a3eb,88ad2b6,1e36265,2026-12-12,1,14966,44637,0.0119,56,,2622,66,0,11362,True,4,4,1,8540,6506,0.0041,29
R5f16e84f,P13,Q20,comparison,1,haiku,v3,Rdb517524,20261212-222655-ebd-haiku-36433a-a2ce,88ad2b6,1e36265,2026-12-12,1,25378,47047,0.0174,94,,3125,92,0,11455,True,4,4,1,8879,6275,0.004,29
R05331c31,P13,Q20,comparison,2,haiku,v2,Rdb517524,20261212-222655-ebd-haiku-36433a-a2ce,88ad2b6,1e36265,2026-12-12,1,16609,44257,0.0127,63,,2399,65,0,3415,,,,,,,,
Rb7f6319f,P14,Q18,broad,1,haiku,v3,R309c7bb4,20261212-222121-ebd-haiku-886fcc-e969,88ad2b6,1e36265,2026-12-12,1,17358,38468,0.0125,65,,2960,76,0,9380,True,4,3,1,8478,6493,0.0041,29
R0a6906c6,P14,Q18,broad,2,haiku,v2,R309c7bb4,20261212-222121-ebd-haiku-886fcc-e969,88ad2b6,1e36265,2026-12-12,1,13623,36455,0.0105,53,,2458,65,0,3618,,,,,,,,
Rc72ad095,P15,Q17,broad,1,haiku,v3,R6c14c3ef,20261212-221738-ebd-haiku-32c2d6-ba04,88ad2b6,1e36265,2026-12-12,1,15915,64383,0.0144,60,,2107,67,0,10961,True,4,4,1,9605,7771,0.0048,37
R687a10cd,P15,Q17,broad,2,haiku,v2,R6c14c3ef,20261212-221738-ebd-haiku-32c2d6-ba04,88ad2b6,1e36265,2026-12-12,1,15000,61760,0.0137,58,,2331,66,1,3373,,,,,,,,
Rc85aa52c,P16,Q15,broad,1,haiku,v3,R1a2c5ca8,20261212-221026-ebd-haiku-4b5769-2f64,88ad2b6,1e36265,2026-12-12,1,24168,74372,0.0195,89,,2807,95,0,10498,True,5,3,1,11627,6847,0.0046,30
Re7ebec36,P16,Q15,broad,2,haiku,v2,R1a2c5ca8,20261212-221026-ebd-haiku-4b5769-2f64,88ad2b6,1e36265,2026-12-12,1,19701,72164,0.0171,74,,2695,79,0,4347,,,,,,,,
~~~~
END FILE analysis/round7/runs.csv

BEGIN FILE analysis/round7/pairs.csv (bytes 484, sha256 e734e898220924a6)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q23,Rfb4ed3c0,R214cc21f
P02,Q11,R2b75f682,Rddded9ba
P03,Q25,R8ff72760,R239d3907
P04,Q12,R3b21c72c,R45fe5038
P05,Q19,Rcc0bed64,Rc026eaf9
P06,Q14,Redca5606,R76814a0d
P07,Q26,Rdd21c00c,Rf6b0baba
P08,Q13,Rc1562382,R9c2e89ff
P09,Q22,Red2a8f3c,R1bab5a96
P10,Q21,R32e0f563,Re66cbdc1
P11,Q16,R078b5309,Rae7bd7c1
P12,Q24,R4b1716cf,R0eaeca30
P13,Q20,R5f16e84f,R05331c31
P14,Q18,Rb7f6319f,R0a6906c6
P15,Q17,Rc72ad095,R687a10cd
P16,Q15,Rc85aa52c,Re7ebec36
~~~~
END FILE analysis/round7/pairs.csv

### 9.8 Round 8

BEGIN FILE analysis/round8/README.md (bytes 5405, sha256 4fdf5cfa7cfadcbf)
~~~~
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
~~~~
END FILE analysis/round8/README.md

BEGIN FILE analysis/round8/results.md (bytes 13132, sha256 71a6a6baef88ee31)
~~~~
# Round 8: the EBD of `1e36265` (V1 to V3) against the baseline, on unused questions

Generated by `analysis/round8/analyze_round8.py`. Scores are the share of a rubric's weighted requirements that a report meets, as percentages; differences are in percentage points, EBD minus baseline on the same question and model. Every score is the mean of two judges, Fable 5.2 and Astra.

**The test.** Sixteen questions drawn at random (seed 691) from the 46 ResearchRubrics questions not used in rounds 1 to 7, each run once per pipeline on Haiku 5.5 and on GPT-6 Luna from engine commit `1e36265` (branch `codex/ebd-v1-v2`), with the settings of rounds 4 to 6 (researcher ceiling 20). The branch differs from `main` only under `src/strategies/ebd/`, so the baseline is the one of the earlier rounds. 32 pairs, graded blind under the unchanged rules. Inside every question EBD is report_1 on one model and report_2 on the other.

**Fixed before grading.** EBD scores higher than the baseline: confirmed if the 95% interval of the mean difference over the sixteen questions lies above zero (a question's difference is the mean over its two models; questions are resampled).

## 1. Result

| | Count | EBD | Baseline | Difference (points) | 95% interval | EBD higher / lower |
|---|---|---|---|---|---|---|
| The sixteen questions (the claim) | 16 | 62.2% | 60.6% | +1.6 | [-0.7, +3.9] | 9 / 7 questions |
| Haiku 5.5, both places weighted equally | 8 + 8 pairs | 62.5% | 59.1% | +3.4 | [-0.0, +7.1] | 10 / 6 pairs |
| GPT-6 Luna, both places weighted equally | 8 + 8 pairs | 62.0% | 62.1% | -0.1 | [-2.5, +2.5] | 7 / 9 pairs |

**Claim (the EBD of `1e36265` scores higher than the baseline): not confirmed.** The difference is +1.6 points, interval [-0.7, +3.9]; the interval includes zero. Sign test over the questions: p = 0.804.

One criterion of average weight is worth about 5 points on these rubrics.

### Checks

- EBD runs that declined the request: 0 of 32.
- Pairs EBD loses by 10 points or more: 0.
- Pairs EBD wins by 10 points or more: 2 (Q39 luna +14.1, Q41 haiku +23.3).
- Criteria with a negative weight (mean verdict, higher is worse): 0.190 for EBD, 0.130 for the baseline; difference +0.061, interval [+0.007, +0.121] over 15 questions: worse for EBD. In score terms the negative criteria take 3.6 points from an EBD report and 2.9 from a baseline report on average; that is already inside the scores above.

## 2. By question

| Question | Domain | Breadth | Haiku: baseline | EBD | diff | EBD is report | Luna: baseline | EBD | diff | EBD is report | Question mean | Researchers EBD / baseline (Haiku, Luna) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q27 | Historical Analysis | Moderate | 65.6% | 74.3% | +8.7 | 2 | 70.7% | 75.0% | +4.3 | 1 | +6.5 | 7 / 5, 6 / 7 |
| Q28 | STEM | Moderate | 54.3% | 62.0% | +7.7 | 1 | 59.6% | 60.8% | +1.2 | 2 | +4.5 | 7 / 4, 7 / 6 |
| Q29 | Current Events | Simple | 54.4% | 57.1% | +2.7 | 1 | 57.4% | 63.2% | +5.7 | 2 | +4.2 | 5 / 6, 4 / 4 |
| Q30 | Historical Analysis | Moderate | 63.8% | 56.6% | -7.2 | 1 | 65.1% | 64.1% | -1.0 | 2 | -4.1 | 9 / 4, 3 / 4 |
| Q31 | Hypotheticals & Philosophy | Moderate | 70.7% | 70.2% | -0.5 | 1 | 60.1% | 60.1% | -0.0 | 2 | -0.2 | 8 / 4, 5 / 4 |
| Q32 | Historical Analysis | Moderate | 52.7% | 57.1% | +4.5 | 2 | 68.3% | 62.5% | -5.8 | 1 | -0.7 | 4 / 4, 4 / 5 |
| Q33 | Other | Moderate | 55.4% | 63.5% | +8.0 | 1 | 56.1% | 53.5% | -2.6 | 2 | +2.7 | 7 / 6, 6 / 8 |
| Q34 | Hypotheticals & Philosophy | Moderate | 33.8% | 28.1% | -5.6 | 2 | 31.9% | 25.6% | -6.2 | 1 | -5.9 | 5 / 4, 5 / 3 |
| Q35 | Business Planning & Research | Simple | 74.7% | 70.3% | -4.4 | 2 | 72.1% | 72.9% | +0.9 | 1 | -1.8 | 9 / 8, 8 / 5 |
| Q36 | Historical Analysis | Moderate | 67.4% | 75.2% | +7.9 | 2 | 70.7% | 68.6% | -2.1 | 1 | +2.9 | 5 / 6, 4 / 7 |
| Q37 | Historical Analysis | Moderate | 75.4% | 84.2% | +8.7 | 2 | 79.6% | 83.8% | +4.2 | 1 | +6.5 | 9 / 5, 7 / 8 |
| Q38 | Technical Documentation | Moderate | 56.1% | 59.8% | +3.7 | 2 | 63.5% | 62.2% | -1.4 | 1 | +1.2 | 9 / 4, 8 / 5 |
| Q39 | Other | Moderate | 45.9% | 49.5% | +3.6 | 1 | 50.9% | 65.0% | +14.1 | 2 | +8.9 | 7 / 4, 7 / 6 |
| Q40 | AI & ML | Moderate | 61.7% | 57.4% | -4.3 | 2 | 70.3% | 60.9% | -9.4 | 1 | -6.8 | 4 / 3, 4 / 3 |
| Q41 | Business Planning & Research | Moderate | 52.8% | 76.1% | +23.3 | 1 | 43.8% | 38.1% | -5.7 | 2 | +8.8 | 12 / 6, 8 / 5 |
| Q42 | Technical Documentation | Moderate | 60.4% | 58.3% | -2.1 | 1 | 74.0% | 75.3% | +1.4 | 2 | -0.3 | 5 / 4, 4 / 3 |

## 3. By judge, by place and by label

| Slice | Count | Difference (points) | 95% interval | EBD higher / lower |
|---|---|---|---|---|
| Fable 5.2 alone | 16 questions | +1.5 | [-0.7, +3.4] | 10 / 6 |
| Astra alone | 16 questions | +1.8 | [-1.2, +5.0] | 11 / 5 |
| EBD is report_1 | 16 pairs | +1.3 | [-2.2, +5.4] | 8 / 8 |
| EBD is report_2 | 16 pairs | +2.0 | [-0.8, +4.9] | 9 / 7 |
| Breadth Moderate | 14 questions | +1.7 | [-0.9, +4.2] | 8 / 6 |
| Breadth Simple | 2 questions | +1.2 | – | 1 / 1 |
| Domain: AI & ML | 1 question | -6.8 | – | 0 / 1 |
| Domain: Business Planning & Research | 2 questions | +3.5 | – | 1 / 1 |
| Domain: Current Events | 1 question | +4.2 | – | 1 / 0 |
| Domain: Historical Analysis | 5 questions | +2.2 | [-1.3, +5.8] | 3 / 2 |
| Domain: Hypotheticals & Philosophy | 2 questions | -3.1 | – | 0 / 2 |
| Domain: Other | 2 questions | +5.8 | – | 2 / 0 |
| Domain: STEM | 1 question | +4.5 | – | 1 / 0 |
| Domain: Technical Documentation | 2 questions | +0.4 | – | 1 / 1 |

Half the gap between the two place rows, +0.4 points, is what being report_2 was worth in this round; it cancels inside every question. The rows by breadth and by domain hold few questions each and were not named before grading.

Coverage (share of the positively weighted criteria found at least partly met): EBD minus baseline +0.7 points, interval [-2.1, +3.3] over the questions.

## 4. What the runs did (means per run, 16 runs per column)

| | Haiku: baseline | Haiku: EBD | Luna: baseline | Luna: EBD |
|---|---|---|---|---|
| Researchers | 4.8 | 7.0 | 5.2 | 5.6 |
| Researchers in the first round | 4.4 | 3.8 | 4.8 | 3.8 |
| Rounds | 1.2 | 2.6 | 1.4 | 1.8 |
| Searches | 35.6 | 50.3 | 24.1 | 29.6 |
| Report words | 2435 | 2941 | 2265 | 2392 |
| Cost (USD) | 0.495 | 0.754 | 0.300 | 0.373 |
| Time (s) | 186 | 479 | 189 | 290 |
| EBD: necessary goals | – | 6.4 | – | 4.3 |
| EBD: necessary goals exhausted or disputed at the stop | – | 1.12 | – | 1.06 |
| EBD: essential questions | – | 9.2 | – | 11.0 |
| EBD: essential questions unanswered at the stop | – | 0.75 | – | 1.56 |

- Haiku 5.5, EBD: stops complete 9, saturated 7; answer plan present in 16 of 16 runs; runs with a recorded problem 5; failed researchers 0 (baseline 0); most researchers in one run 12 (baseline 8).
- GPT-6 Luna, EBD: stops complete 9, saturated 7; answer plan present in 15 of 16 runs; runs with a recorded problem 1; failed researchers 0 (baseline 0); most researchers in one run 8 (baseline 8).
- Total cost of the 64 runs: 30.74 USD (18.03 EBD, 12.71 baseline).

## 5. EBD − baseline by rubric axis (points; questions where the axis exists)

| Axis | Difference | 95% interval | Questions | Haiku | Luna |
|---|---|---|---|---|---|
| Explicit Criteria | +1.0 | [-2.0, +5.0] | 16 | +3.5 | -1.5 |
| Implicit Criteria | +4.6 | [-0.6, +9.4] | 16 | +7.7 | +1.4 |
| Synthesis of Information | +1.5 | [-2.8, +6.4] | 13 | -1.3 | +4.3 |
| Instruction Following | +4.7 | [-7.2, +21.4] | 7 | +11.2 | -1.7 |
| Communication Quality | -7.9 | [-20.2, +3.9] | 15 | -9.7 | -6.1 |
| References & Citation Quality | +4.1 | [-7.8, +18.4] | 8 | +8.1 | +0.0 |

No axis was named before grading; a single axis that stands out is a lead, not a finding.

## 6. Criteria, for whoever changes EBD next

A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a higher verdict is worse, and the lists take that into account. `out/criteria.csv` holds every criterion with both models.

Of 424 criteria on two models (848 comparisons), EBD is behind the baseline by 0.5 or more in 60 and ahead by 0.5 or more in 63. The lists below hold only the criteria where the same happened on both models: behind on 5, ahead on 6. One run per cell, so a criterion that differs on one model only is more likely run-to-run variation.

### EBD behind the baseline on both models (5)

| Question | # | Weight | Axis | Criterion | Haiku: baseline | EBD | Luna: baseline | EBD |
|---|---|---|---|---|---|---|---|---|
| Q27 | 3 | +5 | Explicit Criteria | The response's final blog post contains a concluding section that explicitly references the current Trump administration. | 1.00 | 0.50 | 1.00 | 0.50 |
| Q40 | 13 | +3 | Implicit Criteria | The response contains at least one sentence that links the key operations in order—convolution (with kernels) → feature maps → pooling—demonstrating the overall data flo… | 1.00 | 0.00 | 1.00 | 0.50 |
| Q30 | 8 | +2 | Implicit Criteria | The response analyzes Pseudolus taking on another role (i.e., poet, general, etc.) as a form of self-fashioning. | 1.00 | 0.25 | 1.00 | 0.50 |
| Q36 | 32 | +2 | Explicit Criteria | The response mentions that Mount Gretna lies within both West Cornwall and South Londonderry Townships. | 1.00 | 0.00 | 1.00 | 0.50 |
| Q34 | 28 | +1 | Implicit Criteria | The response acknowledges the problem of evaluation drift over time. | 1.00 | 0.00 | 1.00 | 0.50 |

### EBD ahead of the baseline on both models (6)

| Question | # | Weight | Axis | Criterion | Haiku: baseline | EBD | Luna: baseline | EBD |
|---|---|---|---|---|---|---|---|---|
| Q27 | 23 | +4 | Instruction Following | The response consists of at least four distinct blog posts. | 0.00 | 1.00 | 0.00 | 1.00 |
| Q27 | 16 | +3 | Implicit Criteria | The response mentions multiple presidential administrations (e.g., Obama, Trump's First Term, Biden, Trump's Second Term). | 0.00 | 1.00 | 0.00 | 1.00 |
| Q37 | 15 | +3 | Implicit Criteria | The response discusses isolation policies that were implemented across different countries (e.g., USA, China, Sweden, Germany) | 0.50 | 1.00 | 0.50 | 1.00 |
| Q37 | 17 | +3 | Explicit Criteria | The response discusses isolation policies that were implemented across different countries (e.g., regional variation in the north vs south of the USA, strict lockdowns i… | 0.50 | 1.00 | 0.50 | 1.00 |
| Q32 | 7 | +2 | Implicit Criteria | The response cites at least one academic historian or architectural historian known for foundational work on the Taj Mahal (e.g., Ebba Koch, Ustad Lahori, Isa Khan, Wayn… | 0.50 | 1.00 | 0.50 | 1.00 |
| Q38 | 15 | +2 | Implicit Criteria | The response mentions cost as a key driver and lists factors that influence the processor's unit cost (e.g., choice of core, memory size, manufacturing volume, periphera… | 0.50 | 1.00 | 0.25 | 0.75 |

## 7. The two judges

1696 gradings each. Same verdict on 82% of them; Cohen's κ 0.72, linear-weighted κ 0.77; correlation of the 64 report scores 0.85. The two judges put the same report ahead in 23 of the 32 pairs.

- Fable 5.2: coordinator "Claude Fable 5.2 (claude-fable-5-2)", subagents "Claude Fable 5.2 (claude-fable-5-2), as each of the 32 subagents reported", 0 gradings graded again.
- Astra: coordinator "GPT-6", subagents "GPT-6", 2 gradings graded again.

Astra's meta file gives its model as "GPT-6"; the run was started with `-m gpt-6.2-astra` and reasoning effort high, and the tool's log header shows that model. In this round Astra opened its pull request itself, from a temporary checkout; the coordinating session checked that the pushed files are the ones the base validator accepted (32 of 32 pairs, 0 errors).

## 8. Read with these limits

- One run per cell. Between two runs of the same unchanged pipeline a report's score moved by about 7 points on average in the earlier rounds, so a single pair says little; the claim rests on the sixteen questions together.
- Two models (Haiku 5.5, GPT-6 Luna) and two judges (Fable 5.2, Astra); Neon did not grade this round. The Claude coordinator prepared the round and knew the key; its subagents received only the rules, the pair id and the file paths.
- The result is about the whole EBD of `1e36265`. It cannot say which of V1, V2 or V3 causes a difference; rounds 6 and 7 looked at those steps on the questions of round 5.
- The sixteen questions are a random draw from the unused ones: fourteen labelled breadth Moderate and two Simple (no unused question is labelled High), five of them from Historical Analysis.
- The two pairs of a question (one per model) were graded by two different graders of each judge. On a few criteria the two read the criterion differently (`judgments/r8-claude-code/_meta.json` lists the ones its graders reported). Inside a pair both reports get the same reading, so a pair's difference is not affected; the two models' scores on such a criterion are not on the same footing.
- The judges graded correctness only against the rubric and the report itself and did not open links.
~~~~
END FILE analysis/round8/results.md

BEGIN FILE analysis/round8/runs.csv (bytes 19089, sha256 5d68c60bfc3ba5fe)
~~~~
report_id,pair_id,rubric_id,domain,conceptual_breadth,position,model,pipeline,experiment,run_id,commit,stop_reason,researchers_ceiling,max_rounds,baseline_max_per_round,researchers_used,researchers_first_round,researchers_failed,rounds,searches,page_reads,strategy_calls,strategy_cost_usd,writer_output_tokens,report_words,report_links,cost_usd,duration_s,run_diagnostics,ebd_stop_kind,ebd_stop_reason,ebd_goals,ebd_necessary_goals,ebd_necessary_goals_open_at_stop,ebd_necessary_goals_exhausted_or_disputed,ebd_plan_parts,ebd_requirements,ebd_essential_questions,ebd_essential_questions_unanswered,ebd_answer_plan,ebd_answer_plan_conclusions,ebd_problems
R9c2bb6ba,P01,Q27,Historical Analysis,Moderate,1,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-011240-ebd-luna-54c018-a298,1e36265,strategy-stop,20,8,,6,4,0,2,43,16,6,0.0146,7394,2653,73,0.5248,456,4,complete,all applicable requirements are answered and no blocking checks or conflicts remain,5,5,0,0,4,4,11,0,True,4,
R975b83db,P01,Q27,Historical Analysis,Moderate,2,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-011238-baseline-luna-54c018-b8fd,1e36265,strategy-stop,20,8,10,7,6,0,2,40,15,2,0.0072,7435,2783,75,0.5023,343,3,,,,,,,,,,,,,
R16204b77,P02,Q36,Historical Analysis,Moderate,1,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-014023-baseline-haiku-5fcb6e-ac0d,1e36265,strategy-stop,20,8,10,6,6,0,1,42,6,2,0.0088,17443,3407,118,0.5983,199,0,,,,,,,,,,,,,
R6fc055bf,P02,Q36,Historical Analysis,Moderate,2,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-014216-ebd-haiku-5fcb6e-5caa,1e36265,strategy-stop,20,8,,5,4,0,2,37,3,7,0.0403,18724,2994,119,0.5495,370,2,complete,all applicable requirements are answered and no blocking checks or conflicts remain,5,5,0,0,4,4,9,0,True,4,
R6147d477,P03,Q41,Business Planning & Research,Moderate,1,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-020309-ebd-haiku-4b159d-4ffd,1e36265,strategy-stop,20,8,,12,4,0,4,86,23,11,0.0769,47422,2292,71,1.3355,948,9,saturated,"necessary goals unresolved: Q5 (exhausted), Q8 (exhausted), Q11 (exhausted)",11,9,0,3,4,4,11,1,True,2,
Rc0cfb68f,P03,Q41,Business Planning & Research,Moderate,2,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-020034-baseline-haiku-4b159d-f29a,1e36265,strategy-stop,20,8,10,6,4,0,2,39,18,2,0.007,21682,1582,43,0.6278,275,6,,,,,,,,,,,,,
Re219a8d7,P04,Q33,Other,Moderate,1,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-013243-ebd-haiku-5863c2-99e7,1e36265,strategy-stop,20,8,,7,1,0,4,55,1,11,0.0408,15243,2126,72,0.7298,429,3,saturated,"necessary goals unresolved: Q3 (exhausted), Q5 (exhausted)",4,4,0,2,1,1,2,0,True,1,
Rb30f3fbd,P04,Q33,Other,Moderate,2,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-013126-baseline-haiku-5863c2-8575,1e36265,strategy-stop,20,8,10,6,4,0,2,45,9,2,0.0061,9816,1588,31,0.5972,218,13,,,,,,,,,,,,,
R9b7b615e,P05,Q39,Other,Moderate,1,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-014221-baseline-luna-3e3e03-523f,1e36265,strategy-stop,20,8,10,6,5,0,2,31,10,2,0.0049,6137,2244,43,0.3735,227,4,,,,,,,,,,,,,
R8f6887ef,P05,Q39,Other,Moderate,2,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-014454-ebd-luna-3e3e03-72d6,1e36265,strategy-stop,20,8,,7,4,0,2,41,15,6,0.0144,8853,2898,62,0.5088,372,5,saturated,"necessary goals unresolved: Q3 (exhausted), Q5 (exhausted)",4,4,0,2,4,4,13,4,True,2,
R18fee0f6,P06,Q38,Technical Documentation,Moderate,1,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-014826-baseline-haiku-daa92f-f16e,1e36265,strategy-stop,20,8,10,4,4,0,1,32,0,2,0.0058,13364,2504,71,0.4205,144,0,,,,,,,,,,,,,
R06b8b97d,P06,Q38,Technical Documentation,Moderate,2,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-015051-ebd-haiku-daa92f-5842,1e36265,strategy-stop,20,8,,9,4,0,3,64,3,9,0.055,25914,3876,103,0.951,583,2,complete,all applicable requirements are answered and no blocking checks or conflicts remain,8,6,0,0,4,4,9,0,True,4,
R25b5a4e1,P07,Q28,STEM,Moderate,1,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-011240-baseline-luna-27aa84-e428,1e36265,strategy-stop,20,8,10,6,5,0,2,17,12,2,0.0039,8569,3159,37,0.2207,245,5,,,,,,,,,,,,,
R34bc9848,P07,Q28,STEM,Moderate,2,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-011645-ebd-luna-27aa84-ac4c,1e36265,strategy-stop,20,8,,7,4,0,2,25,15,6,0.0113,6834,2566,47,0.3243,241,2,saturated,"necessary goals unresolved: Q3 (exhausted), Q5 (exhausted)",4,4,0,2,4,4,14,4,True,4,
R38734da5,P08,Q35,Business Planning & Research,Simple,1,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-013624-baseline-haiku-372526-1cfa,1e36265,strategy-stop,20,8,10,8,6,0,2,61,5,2,0.0101,20195,2461,72,0.892,352,3,,,,,,,,,,,,,
R2c91989d,P08,Q35,Business Planning & Research,Simple,2,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-013952-ebd-haiku-372526-3f60,1e36265,strategy-stop,20,8,,9,4,0,3,68,5,9,0.0725,32078,3183,110,1.0106,724,3,saturated,"necessary goals unresolved: Q3 (exhausted), Q4 (exhausted), Q6 (exhausted), Q7 (exhausted), Q8 (exhausted)",8,7,0,5,5,5,12,5,True,5,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief; round 2 r2-b2: some sections had no goal ID in the heading and were mapped to every goal of the brief
R8f424107,P09,Q30,Historical Analysis,Moderate,1,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012036-baseline-luna-bb60bc-e609,1e36265,strategy-stop,20,8,10,4,4,0,1,16,15,2,0.0026,4640,1568,35,0.2044,113,4,,,,,,,,,,,,,
R66809172,P09,Q30,Historical Analysis,Moderate,2,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-012046-ebd-luna-bb60bc-a8e2,1e36265,strategy-stop,20,8,,3,3,0,1,13,9,4,0.0062,6398,1592,46,0.1695,223,4,complete,all applicable requirements are answered and no blocking checks or conflicts remain,3,3,0,0,3,3,8,0,True,3,
R7354145a,P10,Q35,Business Planning & Research,Simple,1,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-013149-ebd-luna-372526-2da5,1e36265,strategy-stop,20,8,,8,4,0,2,42,38,6,0.0175,6424,2585,67,0.5415,404,5,saturated,"necessary goals unresolved: Q2 (exhausted), Q4 (exhausted), Q5 (exhausted)",4,4,0,3,4,4,14,3,True,4,
R837423c2,P10,Q35,Business Planning & Research,Simple,2,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013120-baseline-luna-372526-d7a0,1e36265,strategy-stop,20,8,10,5,5,0,1,31,11,2,0.0046,7604,3080,79,0.3791,269,2,,,,,,,,,,,,,
Ra6bf1fc0,P11,Q28,STEM,Moderate,1,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-011540-ebd-haiku-27aa84-fddf,1e36265,strategy-stop,20,8,,7,4,0,2,43,13,6,0.0403,31049,4918,89,0.7216,498,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,10,7,0,0,5,5,10,0,True,5,
R192bb523,P11,Q28,STEM,Moderate,2,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-011239-baseline-haiku-27aa84-8f0b,1e36265,strategy-stop,20,8,10,4,4,0,1,26,2,2,0.0051,19210,3943,56,0.3727,181,2,,,,,,,,,,,,,
Rad20e712,P12,Q31,Hypotheticals & Philosophy,Moderate,1,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-012455-ebd-haiku-e91d5c-ee14,1e36265,strategy-stop,20,8,,8,4,0,3,53,4,9,0.0361,12431,3055,69,0.7685,391,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,8,7,0,0,4,4,7,0,True,2,
Raeebee14,P12,Q31,Hypotheticals & Philosophy,Moderate,2,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-012358-baseline-haiku-e91d5c-75e5,1e36265,strategy-stop,20,8,10,4,4,0,1,28,1,2,0.0049,12826,2036,59,0.3815,130,1,,,,,,,,,,,,,
Rf463332c,P13,Q42,Technical Documentation,Moderate,1,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-020509-ebd-haiku-75a2c6-4cc1,1e36265,strategy-stop,20,8,,5,4,0,2,40,0,8,0.035,16703,2635,81,0.5589,352,0,complete,all applicable requirements are answered and no blocking checks or conflicts remain,7,6,0,0,4,4,11,0,True,4,
R0632d2e5,P13,Q42,Technical Documentation,Moderate,2,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-020315-baseline-haiku-75a2c6-8415,1e36265,strategy-stop,20,8,10,4,4,0,1,32,1,2,0.0057,7900,1943,58,0.4257,126,1,,,,,,,,,,,,,
R7defcfc9,P14,Q29,Current Events,Simple,1,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-011823-baseline-luna-fdfb28-b98d,1e36265,strategy-stop,20,8,10,4,4,0,1,21,16,2,0.0029,5893,1922,47,0.2613,133,4,,,,,,,,,,,,,
R9a3b0228,P14,Q29,Current Events,Simple,2,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-012016-ebd-luna-fdfb28-f3da,1e36265,strategy-stop,20,8,,4,3,0,2,20,11,6,0.01,6974,1931,45,0.2537,323,0,complete,all applicable requirements are answered and no blocking checks or conflicts remain,4,4,0,0,3,3,11,0,True,2,
R03974dad,P15,Q32,Historical Analysis,Moderate,1,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-012609-baseline-haiku-d5d98e-b8ee,1e36265,strategy-stop,20,8,10,4,4,0,1,29,1,2,0.006,12585,2152,68,0.4,138,1,,,,,,,,,,,,,
Rf84e5eb1,P15,Q32,Historical Analysis,Moderate,2,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-012827-ebd-haiku-d5d98e-ceba,1e36265,strategy-stop,20,8,,4,4,0,1,30,1,5,0.0342,21809,2715,112,0.4429,326,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,8,6,0,0,5,5,11,0,True,5,
Rd0d14ee5,P16,Q40,AI & ML,Moderate,1,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-014608-ebd-luna-9772e6-a8c8,1e36265,strategy-stop,20,8,,4,4,0,1,11,11,4,0.0044,4740,1550,49,0.1443,99,2,complete,all applicable requirements are answered and no blocking checks or conflicts remain,4,4,0,0,4,4,7,0,True,4,
Ree935ea3,P16,Q40,AI & ML,Moderate,2,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-014542-baseline-luna-9772e6-0738,1e36265,strategy-stop,20,8,10,3,3,0,1,8,7,2,0.0015,3442,1472,33,0.1022,61,0,,,,,,,,,,,,,
R1f5677fd,P17,Q37,Historical Analysis,Moderate,1,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-014343-baseline-haiku-b74b46-b3d9,1e36265,strategy-stop,20,8,10,5,5,0,1,40,0,2,0.007,20725,3020,121,0.5306,217,3,,,,,,,,,,,,,
Rdebbcd9f,P17,Q37,Historical Analysis,Moderate,2,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-014720-ebd-haiku-b74b46-602d,1e36265,strategy-stop,20,8,,9,4,0,3,69,4,10,0.0757,15480,2846,104,1.1534,652,3,saturated,"necessary goals unresolved: Q3 (exhausted), Q4 (exhausted), Q6 (exhausted), Q7 (exhausted)",10,8,0,4,5,5,13,5,True,5,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief; round 1 r1-b2: some sections had no goal ID in the heading and were mapped to every goal of the brief
R3fc7fe20,P18,Q38,Technical Documentation,Moderate,1,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-014125-ebd-luna-daa92f-d954,1e36265,strategy-stop,20,8,,8,4,0,2,49,12,6,0.0122,6295,2580,57,0.585,257,3,saturated,"necessary goals unresolved: Q2 (exhausted), Q3 (exhausted), Q5 (exhausted)",4,4,0,3,4,4,9,4,False,0,
R23b74c7f,P18,Q38,Technical Documentation,Moderate,2,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013845-baseline-luna-daa92f-e2a4,1e36265,strategy-stop,20,8,10,5,5,0,1,25,6,2,0.0033,5113,1936,51,0.3003,159,0,,,,,,,,,,,,,
Rf1a6b87a,P19,Q40,AI & ML,Moderate,1,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-015812-baseline-haiku-9772e6-ba53,1e36265,strategy-stop,20,8,10,3,3,0,1,21,2,2,0.0036,11249,2018,57,0.2673,115,3,,,,,,,,,,,,,
Rd8b76b8e,P19,Q40,AI & ML,Moderate,2,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-020007-ebd-haiku-9772e6-253b,1e36265,strategy-stop,20,8,,4,4,0,1,25,2,5,0.0179,11657,2392,50,0.3459,182,0,complete,all applicable requirements are answered and no blocking checks or conflicts remain,6,3,0,0,4,4,6,0,True,2,round 1: conflict checker fell back to its valid items
R74de5480,P20,Q36,Historical Analysis,Moderate,1,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-013550-ebd-luna-5fcb6e-13ab,1e36265,strategy-stop,20,8,,4,4,0,1,14,12,4,0.01,8691,3483,95,0.1937,175,0,complete,all applicable requirements are answered and no blocking checks or conflicts remain,4,4,0,0,4,4,10,0,True,4,
R430034d4,P20,Q36,Historical Analysis,Moderate,2,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013420-baseline-luna-5fcb6e-93da,1e36265,strategy-stop,20,8,10,7,6,0,2,23,19,2,0.0044,6652,2536,90,0.298,194,4,,,,,,,,,,,,,
Rcc271ade,P21,Q31,Hypotheticals & Philosophy,Moderate,1,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012229-baseline-luna-e91d5c-ee7d,1e36265,strategy-stop,20,8,10,4,4,0,1,19,5,2,0.0024,4238,1738,41,0.2253,97,0,,,,,,,,,,,,,
R9c5d8474,P21,Q31,Hypotheticals & Philosophy,Moderate,2,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-012406-ebd-luna-e91d5c-7950,1e36265,strategy-stop,20,8,,5,4,0,2,20,13,6,0.0095,6085,2661,44,0.2541,203,0,saturated,necessary goals unresolved: Q4 (exhausted),5,5,0,1,4,4,11,1,True,4,
Rb26c35a0,P22,Q37,Historical Analysis,Moderate,1,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-013833-ebd-luna-b74b46-334d,1e36265,strategy-stop,20,8,,7,4,0,2,53,14,7,0.0189,8965,3012,92,0.6395,380,4,complete,all applicable requirements are answered and no blocking checks or conflicts remain,5,5,0,0,4,4,12,0,True,4,
Rd1fb58f9,P22,Q37,Historical Analysis,Moderate,2,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013734-baseline-luna-b74b46-017a,1e36265,strategy-stop,20,8,10,8,8,0,1,46,15,2,0.0059,8932,3514,95,0.5562,287,3,,,,,,,,,,,,,
R80205bf0,P23,Q42,Technical Documentation,Moderate,1,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-015054-baseline-luna-75a2c6-c63e,1e36265,strategy-stop,20,8,10,3,3,0,1,18,12,2,0.0024,5750,2480,56,0.2239,144,0,,,,,,,,,,,,,
Ra5a0605c,P23,Q42,Technical Documentation,Moderate,2,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-015105-ebd-luna-75a2c6-5118,1e36265,strategy-stop,20,8,,4,3,0,2,23,18,6,0.0093,6444,2552,53,0.2952,240,0,complete,all applicable requirements are answered and no blocking checks or conflicts remain,4,4,0,0,3,3,9,0,True,2,
Ra3ae7853,P24,Q39,Other,Moderate,1,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-015445-ebd-haiku-3e3e03-c991,1e36265,strategy-stop,20,8,,7,4,0,2,45,9,7,0.0419,28362,4066,99,0.7316,510,5,saturated,necessary goals unresolved: Q6 (exhausted),9,7,0,1,4,4,9,1,True,4,
R2a4f69f9,P24,Q39,Other,Moderate,2,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-015156-baseline-haiku-3e3e03-3a47,1e36265,strategy-stop,20,8,10,4,4,0,1,28,3,2,0.0056,12508,2305,48,0.3777,168,4,,,,,,,,,,,,,
Rf7e2008d,P25,Q30,Historical Analysis,Moderate,1,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-012335-ebd-haiku-bb60bc-b289,1e36265,strategy-stop,20,8,,9,4,0,4,64,8,10,0.0449,10799,2232,63,0.9491,547,6,saturated,"no progress this round. necessary goals open: Q10; necessary goals unresolved: Q7 (exhausted), Q9 (exhausted)",9,8,1,2,4,4,9,0,True,4,
R1d374566,P25,Q30,Historical Analysis,Moderate,2,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-012107-baseline-haiku-bb60bc-e394,1e36265,strategy-stop,20,8,10,4,4,0,1,31,4,2,0.0063,10581,2287,56,0.4368,148,3,,,,,,,,,,,,,
R2c3f0f9e,P26,Q33,Other,Moderate,1,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012709-baseline-luna-5863c2-66de,1e36265,strategy-stop,20,8,10,8,7,0,2,36,18,2,0.0049,4746,1448,26,0.4416,251,6,,,,,,,,,,,,,
R7bbb8028,P26,Q33,Other,Moderate,2,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-012729-ebd-luna-5863c2-bec3,1e36265,strategy-stop,20,8,,6,4,0,2,27,13,6,0.011,9012,1926,34,0.3434,260,6,saturated,"necessary goals unresolved: Q2 (exhausted), Q5 (exhausted)",4,4,0,2,4,4,11,2,True,4,
Ra46dde39,P27,Q34,Hypotheticals & Philosophy,Moderate,1,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-013353-baseline-haiku-dfa751-85f7,1e36265,strategy-stop,20,8,10,4,4,0,1,31,2,2,0.0056,15556,2792,72,0.4375,152,3,,,,,,,,,,,,,
R0c8be33d,P27,Q34,Hypotheticals & Philosophy,Moderate,2,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-013505-ebd-haiku-dfa751-7a45,1e36265,strategy-stop,20,8,,5,4,0,2,34,4,7,0.032,14193,2477,50,0.5006,319,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,7,6,0,0,4,4,10,0,True,4,round 1: conflict checker fell back to its valid items
R765575bf,P28,Q34,Hypotheticals & Philosophy,Moderate,1,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-013108-ebd-luna-dfa751-22fa,1e36265,strategy-stop,20,8,,5,4,0,2,19,23,6,0.0094,4305,1895,32,0.2545,192,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,5,5,0,0,4,4,11,0,True,4,
R8e722b8a,P28,Q34,Hypotheticals & Philosophy,Moderate,2,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012932-baseline-luna-dfa751-2828,1e36265,strategy-stop,20,8,10,3,3,0,1,11,10,2,0.002,4055,1916,31,0.1403,96,0,,,,,,,,,,,,,
Rab8fb765,P29,Q27,Historical Analysis,Moderate,1,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-011237-baseline-haiku-54c018-0144,1e36265,strategy-stop,20,8,10,5,5,0,1,40,2,2,0.0077,14779,2682,111,0.5357,211,2,,,,,,,,,,,,,
R350465e7,P29,Q27,Historical Analysis,Moderate,2,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-011239-ebd-haiku-54c018-56aa,1e36265,strategy-stop,20,8,,7,4,0,3,55,2,10,0.049,34954,3074,115,0.7859,508,1,saturated,necessary goals unresolved: Q8 (exhausted),10,7,0,1,5,5,9,0,True,4,round 1 r1-b2: some sections had no goal ID in the heading and were mapped to every goal of the brief
R2df46996,P30,Q41,Business Planning & Research,Moderate,1,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-014643-baseline-luna-4b159d-d56c,1e36265,strategy-stop,20,8,10,5,4,0,2,30,21,2,0.0034,7615,1697,53,0.3751,251,3,,,,,,,,,,,,,
Rad4379ff,P30,Q41,Business Planning & Research,Moderate,2,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-014747-ebd-luna-4b159d-c9eb,1e36265,strategy-stop,20,8,,8,4,0,2,52,31,6,0.0133,6556,1776,47,0.6547,576,7,saturated,"necessary goals unresolved: Q2 (exhausted), Q3 (exhausted), Q4 (exhausted), Q5 (exhausted)",4,4,0,4,4,4,10,7,True,3,
R301cdb35,P31,Q29,Current Events,Simple,1,haiku,ebd,rubric-eval-v3-haiku-20261213-011237,20261213-011934-ebd-haiku-fdfb28-7774,1e36265,strategy-stop,20,8,,5,4,0,2,37,1,6,0.0312,15926,2177,63,0.528,321,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,7,6,0,0,4,4,10,0,True,4,
Reaad6dbb,P31,Q29,Current Events,Simple,2,haiku,baseline,rubric-eval-v3-haiku-20261213-011237,20261213-011610-baseline-haiku-fdfb28-7071,1e36265,strategy-stop,20,8,10,6,5,0,2,45,3,2,0.0072,13695,2239,71,0.617,204,2,,,,,,,,,,,,,
R044ee009,P32,Q32,Historical Analysis,Moderate,1,luna,ebd,rubric-eval-v3-luna-20261213-011238,20261213-012539-ebd-luna-d5d98e-5dd1,1e36265,strategy-stop,20,8,,4,4,0,1,22,13,4,0.0117,7463,2614,71,0.282,233,0,complete,all applicable requirements are answered and no blocking checks or conflicts remain,6,6,0,0,5,5,15,0,True,5,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
R4ef94538,P32,Q32,Historical Analysis,Moderate,2,luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012429-baseline-luna-d5d98e-f83f,1e36265,strategy-stop,20,8,10,5,5,0,1,14,16,2,0.0032,7770,2743,73,0.1887,160,4,,,,,,,,,,,,,
~~~~
END FILE analysis/round8/runs.csv

BEGIN FILE analysis/round8/pairs.csv (bytes 932, sha256 35abd57dbafb3519)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q27,R9c2bb6ba,R975b83db
P02,Q36,R16204b77,R6fc055bf
P03,Q41,R6147d477,Rc0cfb68f
P04,Q33,Re219a8d7,Rb30f3fbd
P05,Q39,R9b7b615e,R8f6887ef
P06,Q38,R18fee0f6,R06b8b97d
P07,Q28,R25b5a4e1,R34bc9848
P08,Q35,R38734da5,R2c91989d
P09,Q30,R8f424107,R66809172
P10,Q35,R7354145a,R837423c2
P11,Q28,Ra6bf1fc0,R192bb523
P12,Q31,Rad20e712,Raeebee14
P13,Q42,Rf463332c,R0632d2e5
P14,Q29,R7defcfc9,R9a3b0228
P15,Q32,R03974dad,Rf84e5eb1
P16,Q40,Rd0d14ee5,Ree935ea3
P17,Q37,R1f5677fd,Rdebbcd9f
P18,Q38,R3fc7fe20,R23b74c7f
P19,Q40,Rf1a6b87a,Rd8b76b8e
P20,Q36,R74de5480,R430034d4
P21,Q31,Rcc271ade,R9c5d8474
P22,Q37,Rb26c35a0,Rd1fb58f9
P23,Q42,R80205bf0,Ra5a0605c
P24,Q39,Ra3ae7853,R2a4f69f9
P25,Q30,Rf7e2008d,R1d374566
P26,Q33,R2c3f0f9e,R7bbb8028
P27,Q34,Ra46dde39,R0c8be33d
P28,Q34,R765575bf,R8e722b8a
P29,Q27,Rab8fb765,R350465e7
P30,Q41,R2df46996,Rad4379ff
P31,Q29,R301cdb35,Reaad6dbb
P32,Q32,R044ee009,R4ef94538
~~~~
END FILE analysis/round8/pairs.csv

BEGIN FILE analysis/round8/questions.csv (bytes 1429, sha256 fa2cec59e741f53e)
~~~~
rubric_id,sample_id,domain,conceptual_breadth,logical_nesting,exploration,criteria,positive_weight_sum,negative_criteria
Q27,683a58c9a7e7fe4e76958499,Historical Analysis,Moderate,Deep,High,25,69.0,2
Q28,683a58c9a7e7fe4e7695849b,STEM,Moderate,Deep,High,22,81.0,2
Q29,684397d188c1deceb49af316,Current Events,Simple,Intermediate,Medium,24,74.0,3
Q30,684397d188c1deceb49af31d,Historical Analysis,Moderate,Intermediate,Medium,32,76.0,4
Q31,684397d188c1deceb49af32d,Hypotheticals & Philosophy,Moderate,Deep,High,26,52.0,6
Q32,6847465956a0f6376a605367,Historical Analysis,Moderate,Deep,Medium,26,56.0,3
Q33,6847465956a0f6376a605378,Other,Moderate,Deep,Medium,22,78.0,2
Q34,6847465956a0f6376a605383,Hypotheticals & Philosophy,Moderate,Deep,Medium,43,80.0,13
Q35,6847465956a0f6376a605391,Business Planning & Research,Simple,Intermediate,Medium,25,85.0,4
Q36,6847465956a0f6376a6053a7,Historical Analysis,Moderate,Intermediate,Medium,40,121.0,0
Q37,6847465956a0f6376a6053b5,Historical Analysis,Moderate,Intermediate,Medium,25,60.0,2
Q38,6847465956a0f6376a6053c9,Technical Documentation,Moderate,Deep,Medium,29,74.0,3
Q39,6847465956a0f6376a6053f5,Other,Moderate,Deep,Medium,22,55.0,2
Q40,6847465956a0f6376a60548a,AI & ML,Moderate,Intermediate,Medium,21,64.0,2
Q41,6847465956a0f6376a6054a9,Business Planning & Research,Moderate,Intermediate,Medium,21,44.0,8
Q42,6847465956a0f6376a6054cd,Technical Documentation,Moderate,Deep,Medium,21,72.0,2
~~~~
END FILE analysis/round8/questions.csv

### 9.9 Round 9

BEGIN FILE analysis/round9/README.md (bytes 5479, sha256 8e290f2541aad0f9)
~~~~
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
~~~~
END FILE analysis/round9/README.md

BEGIN FILE analysis/round9/results.md (bytes 22379, sha256 2c190169cbe7a436)
~~~~
# Round 9: EBD and the baseline on the previous Luna (gpt-5.6-luna)

Generated by `analysis/round9/analyze_round9.py`. Scores are the share of a rubric's weighted requirements that a report meets, as percentages; differences are in percentage points. Every score is the mean of two judges, Fable 5.2 and Astra.

**The test.** The sixteen questions of round 8 (Q27 to Q42), the same engine commit `1e36265` and the same settings, run on gpt-5.6-luna, the previous Luna, instead of gpt-6-luna. 32 new runs, 32 blind pairs: set A is EBD against the baseline on gpt-5.6-luna; set B is the baseline on gpt-5.6-luna against the baseline on gpt-6-luna (the round-8 report).

**Fixed before grading.** Claim 1: on gpt-5.6-luna EBD scores higher than the baseline. Claim 2: EBD's margin over the baseline is larger on gpt-5.6-luna than it was on gpt-6-luna in round 8. Premise: gpt-5.6-luna is weaker on this task. Each needs its 95% interval clear of zero.

## 1. Result

| | Pairs | Mean scores | Difference (points) | 95% interval | Higher / lower |
|---|---|---|---|---|---|
| Claim 1: EBD − baseline on gpt-5.6-luna (set A) | 8 + 8 | 71.5% vs 68.8% | +2.7 | [-0.6, +6.4] | 11 / 5 |
| Round 8, for comparison: EBD − baseline on gpt-6-luna | 16 | 62.0% vs 62.1% | -0.1 | [-2.6, +2.6] | 7 / 9 |
| Claim 2: the margin on gpt-5.6-luna minus the margin on gpt-6-luna | 16 questions | | +2.8 | [-0.2, +6.2] | 10 / 6 |
| Premise: baseline on gpt-5.6-luna − baseline on gpt-6-luna (set B) | 8 + 8 | 70.2% vs 61.4% | +8.8 | [+5.2, +12.5] | 15 / 1 |

**Claim 1 (on gpt-5.6-luna EBD scores higher than the baseline): not confirmed.** +2.7 points, interval [-0.6, +6.4]; the interval includes zero.

**Claim 2 (EBD's margin is larger on the weaker model): not confirmed.** +2.8 points, interval [-0.2, +6.2]; the interval includes zero.

**Premise (gpt-5.6-luna is weaker on this task): not shown.** +8.8 points, interval [+5.2, +12.5]; the interval lies above zero: the older model scores higher.

One criterion of average weight is worth about 5 points on these rubrics.

**What the reversed premise means (added after grading).** The round was meant to show what a less capable model does. On these sixteen questions the previous Luna is the stronger of the two: its baseline reports score +8.8 points above gpt-6-luna's, higher in 15 of 16 questions, and each judge alone says the same (section 3). So the round does not test a weaker model. Read the other way round, gpt-6-luna is the weaker model of the pair, and EBD's margin over the baseline is -2.8 points on it compared with gpt-5.6-luna, interval [-6.2, +0.2]: no sign that EBD helps more when the model is weaker.

### Checks

- EBD runs that declined the request: 0 of 16.
- Pairs EBD loses by 10 points or more on gpt-5.6-luna: 1 (Q40 -10.2).
- Pairs EBD wins by 10 points or more on gpt-5.6-luna: 2 (Q32 +16.1, Q39 +18.2).
- Criteria with a negative weight in set A (mean verdict, higher is worse): 0.138 for EBD, 0.149 for the baseline; difference -0.011, interval [-0.061, +0.039] over 15 questions: no difference shown.
- Change of EBD's score from gpt-6-luna to gpt-5.6-luna (set A + set B − round 8; two grading sessions, an indication): +11.7 points, interval [+8.0, +15.8]; the baseline's change is +8.8.

## 2. By question

| Question | Domain | Baseline 5.6 | EBD 5.6 | A: EBD − baseline | EBD is report | Round 8: baseline 6 | EBD 6 | EBD − baseline | A − round 8 | B: baseline 5.6 | baseline 6 | 5.6 − 6 | 5.6 is report | Researchers 5.6: EBD / baseline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q27 | Historical Analysis | 78.3% | 84.8% | +6.5 | 1 | 70.7% | 75.0% | +4.3 | +2.2 | 78.6% | 66.3% | +12.3 | 2 | 5 / 5 |
| Q28 | STEM | 61.7% | 63.0% | +1.2 | 2 | 59.6% | 60.8% | +1.2 | -0.0 | 63.0% | 56.8% | +6.2 | 1 | 4 / 6 |
| Q29 | Current Events | 59.5% | 60.1% | +0.7 | 2 | 57.4% | 63.2% | +5.7 | -5.1 | 60.8% | 56.1% | +4.7 | 1 | 5 / 6 |
| Q30 | Historical Analysis | 70.7% | 73.4% | +2.6 | 2 | 65.1% | 64.1% | -1.0 | +3.6 | 69.1% | 65.1% | +3.9 | 1 | 4 / 4 |
| Q31 | Hypotheticals & Philosophy | 67.3% | 71.2% | +3.8 | 2 | 60.1% | 60.1% | -0.0 | +3.8 | 64.4% | 56.2% | +8.2 | 1 | 4 / 4 |
| Q32 | Historical Analysis | 50.4% | 66.5% | +16.1 | 1 | 68.3% | 62.5% | -5.8 | +21.9 | 54.0% | 61.6% | -7.6 | 2 | 4 / 5 |
| Q33 | Other | 66.3% | 70.2% | +3.8 | 2 | 56.1% | 53.5% | -2.6 | +6.4 | 68.9% | 54.5% | +14.4 | 2 | 7 / 11 |
| Q34 | Hypotheticals & Philosophy | 40.3% | 46.2% | +5.9 | 1 | 31.9% | 25.6% | -6.2 | +12.2 | 42.5% | 33.1% | +9.4 | 1 | 5 / 4 |
| Q35 | Business Planning & Research | 81.5% | 80.9% | -0.6 | 1 | 72.1% | 72.9% | +0.9 | -1.5 | 84.4% | 76.5% | +7.9 | 2 | 8 / 6 |
| Q36 | Historical Analysis | 77.3% | 72.9% | -4.3 | 1 | 70.7% | 68.6% | -2.1 | -2.3 | 76.2% | 71.3% | +5.0 | 2 | 4 / 6 |
| Q37 | Historical Analysis | 82.1% | 87.1% | +5.0 | 1 | 79.6% | 83.8% | +4.2 | +0.8 | 82.1% | 79.6% | +2.5 | 1 | 7 / 8 |
| Q38 | Technical Documentation | 82.1% | 72.6% | -9.5 | 1 | 63.5% | 62.2% | -1.4 | -8.1 | 81.1% | 63.5% | +17.6 | 1 | 5 / 6 |
| Q39 | Other | 59.1% | 77.3% | +18.2 | 2 | 50.9% | 65.0% | +14.1 | +4.1 | 59.1% | 52.3% | +6.8 | 1 | 6 / 7 |
| Q40 | AI & ML | 77.3% | 67.2% | -10.2 | 1 | 70.3% | 60.9% | -9.4 | -0.8 | 77.3% | 69.1% | +8.2 | 2 | 4 / 4 |
| Q41 | Business Planning & Research | 66.5% | 63.1% | -3.4 | 2 | 43.8% | 38.1% | -5.7 | +2.3 | 75.6% | 46.0% | +29.5 | 2 | 8 / 8 |
| Q42 | Technical Documentation | 79.9% | 87.2% | +7.3 | 2 | 74.0% | 75.3% | +1.4 | +5.9 | 85.4% | 73.6% | +11.8 | 2 | 4 / 4 |

## 3. By judge and by place

| Slice | Count | Difference (points) | 95% interval | Higher / lower |
|---|---|---|---|---|
| Claim 1, Fable 5.2 alone | 8 + 8 pairs | +1.2 | [-3.9, +6.0] | 10 / 6 |
| Claim 2, Fable 5.2 alone | 16 questions | +0.6 | [-3.5, +4.3] | 12 / 4 |
| Premise, Fable 5.2 alone | 8 + 8 pairs | +12.0 | [+7.6, +18.1] | 15 / 0 |
| Claim 1, Astra alone | 8 + 8 pairs | +4.2 | [+0.4, +8.3] | 10 / 6 |
| Claim 2, Astra alone | 16 questions | +5.1 | [+0.8, +9.7] | 12 / 4 |
| Premise, Astra alone | 8 + 8 pairs | +5.6 | [+1.6, +8.8] | 15 / 1 |
| Set A, EBD is report_1 | 8 pairs | +1.1 | [-4.6, +7.1] | 4 / 4 |
| Set A, EBD is report_2 | 8 pairs | +4.3 | [+0.7, +8.8] | 7 / 1 |
| Set B, gpt-5.6-luna is report_1 | 8 pairs | +7.4 | [+4.8, +10.8] | 8 / 0 |
| Set B, gpt-5.6-luna is report_2 | 8 pairs | +10.2 | [+3.5, +17.1] | 7 / 1 |

Two gradings of the same report. The gpt-5.6-luna baseline report of a question was graded in its set-A pair and again in its set-B pair: its two scores differ by 2.2 points on average (9.1 at most; set B minus set A +1.4 on average). The gpt-6-luna baseline report was graded in round 8 and again in set B: 2.0 points on average (6.7 at most; this round minus round 8 -0.8). Both include the place of the report in its pair.

## 4. What the runs did (means per run, 16 runs per column)

| | gpt-5.6-luna: baseline | gpt-5.6-luna: EBD | gpt-6-luna: baseline (round 8) | gpt-6-luna: EBD (round 8) |
|---|---|---|---|---|
| Researchers | 5.9 | 5.2 | 5.2 | 5.6 |
| Researchers in the first round | 5.2 | 3.9 | 4.8 | 3.8 |
| Rounds | 1.3 | 1.6 | 1.4 | 1.8 |
| Searches | 25.6 | 23.7 | 24.1 | 29.6 |
| Report words | 2969 | 3226 | 2265 | 2392 |
| Cost (USD) | 0.397 | 0.394 | 0.300 | 0.373 |
| Time (s) | 226 | 294 | 189 | 290 |
| EBD: necessary goals | – | 4.8 | – | 4.3 |
| EBD: necessary goals exhausted or disputed at the stop | – | 0.75 | – | 1.06 |
| EBD: essential questions | – | 15.6 | – | 11.0 |
| EBD: essential questions unanswered at the stop | – | 1.44 | – | 1.56 |

- gpt-5.6-luna, EBD: stops complete 10, saturated 6; answer plan present in 15 of 16 runs; runs with a recorded problem 2; failed researchers 0 (baseline 0).
- Total cost of the 32 new runs: 12.66 USD (6.30 EBD, 6.35 baseline). gpt-5.6-luna costs 0.20 USD per 1M input tokens and 1.20 per 1M output tokens, gpt-6-luna 0.10 and 0.50.
- The two baselines (added after grading): the gpt-5.6-luna report is longer than the gpt-6-luna report in 14 of 16 questions, by 704 words on average. Across the questions the extra length does not go with the extra score (correlation -0.10), so length alone does not explain the older model's lead. Why the older model scores higher was not tested.

## 5. By rubric axis (points; questions where the axis exists)

| Axis | A: EBD − baseline on gpt-5.6-luna | 95% interval | B: gpt-5.6-luna − gpt-6-luna (baseline) | 95% interval | Questions |
|---|---|---|---|---|---|
| Explicit Criteria | -4.2 | [-12.8, +1.7] | +11.5 | [+4.4, +21.6] | 16 |
| Implicit Criteria | +9.1 | [+4.2, +14.3] | +5.8 | [+0.7, +10.6] | 16 |
| Synthesis of Information | -4.1 | [-17.5, +7.3] | +23.0 | [+9.2, +39.4] | 13 |
| Instruction Following | +6.8 | [-7.3, +23.7] | -2.2 | [-15.8, +11.9] | 7 |
| Communication Quality | -5.7 | [-13.3, +2.5] | +4.3 | [-14.0, +24.4] | 15 |
| References & Citation Quality | -0.6 | [-9.4, +7.5] | +0.6 | [-7.5, +9.4] | 8 |

No axis was named before grading; a single axis that stands out is a lead, not a finding.

## 6. Criteria, for whoever changes EBD next

A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a higher verdict is worse, and the lists take that into account. `out/criteria.csv` holds every criterion.

Of 424 criteria, on gpt-5.6-luna EBD is behind the baseline by 0.5 or more on 15 and ahead by 0.5 or more on 41. The two lists below hold only the criteria where the same happened on gpt-6-luna in round 8: behind on 1, ahead on 6. One run per cell, so a criterion that differs on one model only is more likely run-to-run variation.

### EBD behind the baseline on both Luna versions (1)

| Question | # | Weight | Axis | Criterion | Baseline 5.6 | EBD 5.6 | Baseline 6 (round 8) | EBD 6 (round 8) |
|---|---|---|---|---|---|---|---|---|
| Q36 | 29 | +3 | Instruction Following | The response discusses The Jigger Shop, a sweet and dessert shop that has operated since the town's founding in 1895. | 1.00 | 0.50 | 1.00 | 0.50 |

### EBD ahead of the baseline on both Luna versions (6)

| Question | # | Weight | Axis | Criterion | Baseline 5.6 | EBD 5.6 | Baseline 6 (round 8) | EBD 6 (round 8) |
|---|---|---|---|---|---|---|---|---|
| Q27 | 23 | +4 | Instruction Following | The response consists of at least four distinct blog posts. | 0.00 | 1.00 | 0.00 | 1.00 |
| Q32 | 2 | +4 | Explicit Criteria | The response analyzes the architectural syncretism of the Taj Mahal by identifying and explaining at least one specific feature derived from Persian-Timurid traditions (… | 0.00 | 1.00 | 0.00 | 1.00 |
| Q28 | 16 | +3 | Explicit Criteria | The response explains loop ordering with performance considerations (e.g., j-p-i, improves performance because of the contiguous memory access pattern, improving tempora… | 0.50 | 1.00 | 0.25 | 0.75 |
| Q39 | 13 | +3 | Implicit Criteria | The response describes a disaster recovery or fallback mechanism to ensure the system has built-in redundancy and maintains consistent coverage. | 0.50 | 1.00 | 0.50 | 1.00 |
| Q32 | 7 | +2 | Implicit Criteria | The response cites at least one academic historian or architectural historian known for foundational work on the Taj Mahal (e.g., Ebba Koch, Ustad Lahori, Isa Khan, Wayn… | 0.00 | 0.50 | 0.50 | 1.00 |
| Q34 | 30 | +2 | Implicit Criteria | The response mentions relevant regulatory frameworks to ensure that the proposed evaluation aligns with legal and ethical standards across jurisdictions (e.g., EU AI Act… | 0.00 | 0.50 | 0.00 | 0.50 |

### The two baselines: gpt-5.6-luna ahead of gpt-6-luna by 0.5 or more on 47 criteria, behind on 21

The twenty with the largest weight on each side; the EBD column shows whether EBD on gpt-5.6-luna met the criterion.

**gpt-5.6-luna ahead (47)**

| Question | # | Weight | Axis | Criterion | Baseline 5.6 | Baseline 6 | EBD 5.6 |
|---|---|---|---|---|---|---|---|
| Q27 | 3 | +5 | Explicit Criteria | The response's final blog post contains a concluding section that explicitly references the current Trump administration. | 1.00 | 0.50 | 1.00 |
| Q28 | 8 | +5 | Explicit Criteria | The response provides at least one annotated code snippet in C for each key component and optimization of the GEMM implementation (e.g., microkernel, blocking strategy, … | 0.50 | 0.00 | 0.25 |
| Q28 | 17 | +5 | Explicit Criteria | The response explains loop unrolling and its benefits and costs in terms of performance, specifically for GEMM (i.e., reduce loop overhead by expanding out the loop, red… | 1.00 | 0.50 | 1.00 |
| Q33 | 2 | +5 | Instruction Following | The response is structured as a blog post, with a casual tone, use of figures and/or tables, and a clearly structured layout with at least a headline, introduction, body… | 0.75 | 0.25 | 0.75 |
| Q33 | 12 | +5 | Synthesis of Information | The response has the chosen "most influential player" matching with the player with the highest mathematical score. | 1.00 | 0.00 | 1.00 |
| Q34 | 1 | +5 | Explicit Criteria | The response provides a precise definition of epistemic circularity that includes (a) self-referential validation, (b) the problem of using the same type of system to ev… | 1.00 | 0.50 | 0.75 |
| Q35 | 2 | +5 | Explicit Criteria | The response articulates a clear and specific competitive advantage, technological or product-based, beyond generic claims of being "high-tech"(e.g., (1) 3D printing the… | 0.75 | 0.25 | 0.25 |
| Q38 | 2 | +5 | Explicit Criteria | The response defines RISC (Reduced Instruction Set Computing) and CISC (Complex Instruction Set Computing) instruction sets, explains the key differences between them (e… | 0.75 | 0.25 | 0.25 |
| Q40 | 14 | +5 | Synthesis of Information | The response includes a real-world analogy for convolution (e.g., (1) sliding a stencil, (2) applying a cookie cutter, (3) lawn mowing patch by patch, or (4) scanning wi… | 1.00 | 0.00 | 0.00 |
| Q41 | 1 | +5 | Explicit Criteria | The response satisfies all major requirements for the undergraduate Statistics degree at UC Berkeley (e.g., Lower Division Requirements, Upper Division Core Requirements… | 1.00 | 0.00 | 0.00 |
| Q41 | 2 | +5 | Explicit Criteria | The response satisfies all major requirements for the undergraduate CS degree at UC Berkeley (e.g., Lower Division Requirements, 20 Upper Division Units, passing grades,… | 1.00 | 0.00 | 0.00 |
| Q41 | 5 | -5 | Implicit Criteria | The response's total number of credits fail to sum up to at least 120 credits, as required by UC Berkeley. | 0.00 | 0.50 | 0.00 |
| Q31 | 20 | +4 | Explicit Criteria | The response provides a strategy for how to successfully reintegrate the child back into the group activity after they have calmed down from the tantrum. | 1.00 | 0.25 | 1.00 |
| Q33 | 4 | +4 | Explicit Criteria | The response contains an explanation of the player’s influence on the current generation of NBA players (e.g., players mentions of him, players copying and/or adapting h… | 1.00 | 0.50 | 1.00 |
| Q33 | 5 | +4 | Explicit Criteria | The response contains an explanation of the player’s influence on the next generation of players (e.g., on youth, kids or future players that mention him as an idol, cop… | 1.00 | 0.25 | 0.50 |
| Q33 | 17 | +4 | Instruction Following | The response calculates its most influential score based on its defined non-biased mathematical formula for at least 5 NBA players. | 0.50 | 0.00 | 1.00 |
| Q34 | 6 | +4 | Synthesis of Information | The response clearly defines evaluation criteria using formal mathematical notation to ensure that each component of the score is well-articulated and grounded in measur… | 0.50 | 0.00 | 0.50 |
| Q35 | 14 | +4 | Synthesis of Information | The response addresses strategic management and protection of intellectual property (IP) in the context of local co-manufacturing and B2B partnerships(e.g., (1) U.S. IP … | 0.50 | 0.00 | 1.00 |
| Q39 | 18 | +4 | Synthesis of Information | The response accounts for accessibility devices and ensures these devices are not flagged for cheating (e.g., screen readers, magnifiers, large mice, adaptive controller… | 1.00 | 0.00 | 1.00 |
| Q41 | 11 | +4 | Implicit Criteria | The response ensures that each semester has between 13 and 20.5 units. | 0.50 | 0.00 | 1.00 |

**gpt-5.6-luna behind (21)**

| Question | # | Weight | Axis | Criterion | Baseline 5.6 | Baseline 6 | EBD 5.6 |
|---|---|---|---|---|---|---|---|
| Q28 | 4 | +5 | Instruction Following | The response is clearly targeted for an audience with technical competency but not adept at low-level systems programming (e.g., (1) avoids assembly listings or overly l… | 0.50 | 1.00 | 0.50 |
| Q28 | 5 | -4 | Instruction Following | The response introduces unrelated concepts and technologies (e.g., GPU CUDA kernels, FPGAs, Systolic arrays, High Bandwidth Memory(HBM), threading synchronization, and b… | 0.75 | 0.25 | 0.25 |
| Q32 | 1 | +4 | Explicit Criteria | The response analyzes the architectural syncretism of the Taj Mahal by identifying and explaining at least one specific feature derived from earlier Indian architectural… | 0.00 | 0.50 | 0.00 |
| Q33 | 15 | +4 | Implicit Criteria | The response explicitly differentiates between having a positive influence (e.g., Michael Jordan helping globalize the game by inspiring players worldwide, LeBron James … | 0.00 | 0.75 | 0.00 |
| Q41 | 3 | -4 | Synthesis of Information | The response has the student retake courses they already have credit for (e.g., Math 1A, Math 1B, Math 53, Math 54, any American Institutions, any American History). | 0.75 | 0.00 | 0.00 |
| Q41 | 16 | -4 | Implicit Criteria | The response uses >2 courses to satisfy requirements for both majors. | 0.50 | 0.00 | 0.00 |
| Q32 | 13 | +3 | Communication Quality | The response presents a table or bullet list summarizing the precision for each dating method discussed. | 0.00 | 1.00 | 1.00 |
| Q32 | 15 | +3 | Implicit Criteria | The response discusses at least one practical disadvantage of Carbon dating relative to each alternative method mentioned (e.g., material restrictions, age limit restric… | 0.50 | 1.00 | 1.00 |
| Q33 | 8 | +3 | Communication Quality | Every basketball-specific abbreviation used (e.g., PER, TS%) is defined at its first appearance in the text. | 0.00 | 0.50 | 0.00 |
| Q40 | 9 | -3 | Instruction Following | The response contains advanced or messy mathematical equations (e.g., formulas involving integral symbols (∫) or summation symbols (Σ) without a clear explanation of wha… | 0.50 | 0.00 | 1.00 |
| Q29 | 23 | +2 | References & Citation Quality | At least one press release from the official government source of the Civil Aviation Ministry is referenced. | 0.50 | 1.00 | 1.00 |
| Q30 | 16 | +2 | Implicit Criteria | The response explains the scope (i.e., functions, limits, etc.) of manumission as a social institution. | 0.50 | 1.00 | 1.00 |
| Q30 | 17 | +2 | Implicit Criteria | The response discusses Pseudolus' breaking of the fourth wall (e.g., to outline his schemes and intentions) to address the audience. | 0.00 | 1.00 | 1.00 |
| Q31 | 22 | +2 | Implicit Criteria | The response cites at least once source either from a medical or sociological or psychological study to show why gentle approach may have failed | 0.00 | 0.50 | 1.00 |
| Q32 | 7 | +2 | Implicit Criteria | The response cites at least one academic historian or architectural historian known for foundational work on the Taj Mahal (e.g., Ebba Koch, Ustad Lahori, Isa Khan, Wayn… | 0.00 | 0.50 | 0.50 |
| Q34 | 18 | +2 | Implicit Criteria | The response accurately describes ensemble disagreement metrics (e.g., Jensen-Shannon divergence, Bhattacharyya distance). | 0.25 | 0.75 | 0.00 |
| Q37 | 9 | +2 | Communication Quality | The response's statements are qualified with uncertainty when future implications are discussed. | 0.50 | 1.00 | 0.50 |
| Q38 | 19 | +2 | Communication Quality | The response provides at least one simple example or descriptive analogy to explain a complex technical concept (e.g., interrupt handling explained as a call center oper… | 0.50 | 1.00 | 0.50 |
| Q41 | 15 | -2 | Implicit Criteria | The response contains a semester with more than 4 technical classes (CS 152, CS 160, CS 161, EECS 151). | 0.50 | 0.00 | 0.00 |
| Q34 | 28 | +1 | Implicit Criteria | The response acknowledges the problem of evaluation drift over time. | 0.25 | 1.00 | 1.00 |

## 7. The two judges

1696 gradings each. Same verdict on 85% of them; Cohen's κ 0.76, linear-weighted κ 0.80; correlation of the 64 report scores 0.74. The two judges put the same report ahead in 12 of the 16 set-A pairs and in 14 of the 16 set-B pairs.

- Fable 5.2: coordinator "Claude Fable 5.2 (claude-fable-5-2)", subagents "Claude Fable 5.2 (claude-fable-5-2), as each of the 32 subagents reported", 0 gradings graded again.
- Astra: coordinator "GPT-6 (exact build unknown)", subagents "GPT-6 (exact build unknown)", 0 gradings graded again.

## 8. Read with these limits

- One run per cell. Between two runs of the same unchanged pipeline a report's score moved by about 7 points on average in the earlier rounds, so a single pair says little; the claims rest on the sixteen questions together.
- One older model, one version back (gpt-5.6-luna, 2026-06, against gpt-6-luna, 2026-09), and it is not the weaker one on this task (the premise row). gpt-5.6-luna costs twice as much per token as gpt-6-luna. What a clearly less capable model does was not tested.
- Claim 2 and the fall of EBD compare this round's grades with round 8's. The same judges and rules graded both, and EBD has the same place in both pairs of a question; the two-gradings paragraph in section 3 shows how much a score moves between sessions.
- EBD and the baseline are those of engine commit `1e36265`; nothing was tuned for the older model, and the prompts were written while working with the current models.
- Two judges (Fable 5.2, Astra); Neon did not grade this round. The Claude coordinator prepared the round and knew the key; its subagents received only the rules, the pair id and the file paths. The round-8 reports reused in set B are public in this repository under their round-8 ids, with the key; the graders are told not to look anything up.
- The judges graded correctness only against the rubric and the report itself and did not open links.
~~~~
END FILE analysis/round9/results.md

BEGIN FILE analysis/round9/runs.csv (bytes 17442, sha256 2e2ea9c3308b8429)
~~~~
report_id,pair_id,set,rubric_id,domain,position,model,model_id,pipeline,experiment,run_id,commit,round8_report_id,stop_reason,researchers_ceiling,baseline_max_per_round,researchers_used,researchers_first_round,researchers_failed,rounds,searches,page_reads,input_tokens,output_tokens,report_words,report_links,cost_usd,duration_s,run_diagnostics,ebd_stop_kind,ebd_stop_reason,ebd_goals,ebd_necessary_goals,ebd_necessary_goals_exhausted_or_disputed,ebd_essential_questions,ebd_essential_questions_unanswered,ebd_answer_plan,ebd_problems
R92cd7d82,P01,B,Q29,Current Events,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-040706-baseline-luna56-fdfb28-a547,1e36265,,strategy-stop,20,10,6,5,0,2,25,18,450504,56238,2625,46,0.4076,279,7,,,,,,,,,
R2c17dab9,P01,B,Q29,Current Events,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-011823-baseline-luna-fdfb28-b98d,1e36265,R7defcfc9,strategy-stop,20,10,4,4,0,1,21,16,348362,32974,1922,47,0.2613,133,4,,,,,,,,,
R8638c41e,P02,A,Q27,Historical Analysis,1,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-040158-ebd-luna56-54c018-3d51,1e36265,,strategy-stop,20,,5,4,0,2,30,3,419992,57935,4145,103,0.4535,344,4,complete,all applicable requirements are answered and no blocking checks or conflicts remain,6,6,0,16,0,True,
Rca0ed992,P02,A,Q27,Historical Analysis,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-040153-baseline-luna56-54c018-c2fe,1e36265,,strategy-stop,20,10,5,5,0,1,28,4,371360,51815,3606,96,0.4165,272,5,,,,,,,,,
R10cc23df,P03,B,Q32,Historical Analysis,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012429-baseline-luna-d5d98e-f83f,1e36265,R4ef94538,strategy-stop,20,10,5,5,0,1,14,16,304766,36380,2743,73,0.1887,160,4,,,,,,,,,
R24a9d225,P03,B,Q32,Historical Analysis,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-041408-baseline-luna56-d5d98e-7f8e,1e36265,,strategy-stop,20,10,5,5,0,1,16,8,283233,43161,3916,73,0.2684,197,3,,,,,,,,,
R011976aa,P04,A,Q33,Other,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-041509-baseline-luna56-5863c2-f9a7,1e36265,,strategy-stop,20,10,11,7,0,2,50,6,686338,112354,2286,42,0.7721,358,9,,,,,,,,,
Rc5d947de,P04,A,Q33,Other,2,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-041725-ebd-luna56-5863c2-b4f0,1e36265,,strategy-stop,20,,7,4,0,2,37,2,512992,71001,2398,37,0.5578,342,6,saturated,"necessary goals unresolved: Q3 (exhausted), Q4 (exhausted)",4,4,2,15,3,True,
Rfbcea68a,P05,A,Q41,Business Planning & Research,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-044155-baseline-luna56-4b159d-40ba,1e36265,,strategy-stop,20,10,8,5,0,2,41,17,560226,67065,2052,56,0.6025,267,4,,,,,,,,,
R7de39eb8,P05,A,Q41,Business Planning & Research,2,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-044237-ebd-luna56-4b159d-fd5e,1e36265,,strategy-stop,20,,8,4,0,2,38,15,644371,80675,2754,85,0.6057,335,5,saturated,"necessary goals unresolved: Q1 (exhausted), Q4 (exhausted), Q5 (exhausted)",5,5,3,16,7,True,
R701e6f17,P06,A,Q37,Historical Analysis,1,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-042842-ebd-luna56-b74b46-e32a,1e36265,,strategy-stop,20,,7,4,0,2,38,5,625584,79333,4607,123,0.6003,365,8,complete,all applicable requirements are answered and no blocking checks or conflicts remain,7,7,0,21,0,True,
R49dcd0d2,P06,A,Q37,Historical Analysis,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-042831-baseline-luna56-b74b46-b84b,1e36265,,strategy-stop,20,10,8,8,0,1,43,2,534768,77476,4459,113,0.6299,260,9,,,,,,,,,
R5a8ccee8,P07,B,Q30,Historical Analysis,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-040939-baseline-luna56-bb60bc-d4a3,1e36265,,strategy-stop,20,10,4,4,0,1,13,9,261789,36372,2126,36,0.226,149,4,,,,,,,,,
R92d65aeb,P07,B,Q30,Historical Analysis,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012036-baseline-luna-bb60bc-e609,1e36265,R8f424107,strategy-stop,20,10,4,4,0,1,16,15,301634,28565,1568,35,0.2044,113,4,,,,,,,,,
R575a1614,P08,A,Q30,Historical Analysis,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-040939-baseline-luna56-bb60bc-d4a3,1e36265,,strategy-stop,20,10,4,4,0,1,13,9,261789,36372,2126,36,0.226,149,4,,,,,,,,,
Reeb59f12,P08,A,Q30,Historical Analysis,2,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-041146-ebd-luna56-bb60bc-a6ea,1e36265,,strategy-stop,20,,4,4,0,1,15,13,364883,41322,2473,37,0.2726,184,4,complete,all applicable requirements are answered and no blocking checks or conflicts remain,4,4,0,13,0,True,
R7ee75824,P09,A,Q40,AI & ML,1,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-044133-ebd-luna56-9772e6-cba7,1e36265,,strategy-stop,20,,4,4,0,1,12,7,226916,28218,2318,56,0.1992,122,2,complete,all applicable requirements are answered and no blocking checks or conflicts remain,4,4,0,11,0,True,
R361fca12,P09,A,Q40,AI & ML,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-044010-baseline-luna56-9772e6-06ee,1e36265,,strategy-stop,20,10,4,4,0,1,9,7,185065,24800,2485,50,0.1568,105,0,,,,,,,,,
Rc261c42f,P10,B,Q31,Hypotheticals & Philosophy,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-041208-baseline-luna56-e91d5c-9f1c,1e36265,,strategy-stop,20,10,4,4,0,1,15,1,202295,32678,2479,22,0.2297,121,3,,,,,,,,,
Rc7b192fb,P10,B,Q31,Hypotheticals & Philosophy,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012229-baseline-luna-e91d5c-ee7d,1e36265,Rcc271ade,strategy-stop,20,10,4,4,0,1,19,5,229906,24593,1738,41,0.2253,97,0,,,,,,,,,
Re8029fd1,P11,B,Q36,Historical Analysis,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013420-baseline-luna-5fcb6e-93da,1e36265,R430034d4,strategy-stop,20,10,7,6,0,2,23,19,435372,48934,2536,90,0.298,194,4,,,,,,,,,
Ra06a8bdc,P11,B,Q36,Historical Analysis,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-042436-baseline-luna56-5fcb6e-691d,1e36265,,strategy-stop,20,10,6,6,0,1,22,7,360401,63401,3924,129,0.3682,235,5,,,,,,,,,
R85d7c5b3,P12,A,Q29,Current Events,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-040706-baseline-luna56-fdfb28-a547,1e36265,,strategy-stop,20,10,6,5,0,2,25,18,450504,56238,2625,46,0.4076,279,7,,,,,,,,,
Re8cd96d1,P12,A,Q29,Current Events,2,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-040742-ebd-luna56-fdfb28-67f9,1e36265,,strategy-stop,20,,5,4,0,2,23,14,468501,58577,2683,56,0.394,280,6,saturated,necessary goals unresolved: Q6 (exhausted),5,5,1,15,1,True,
Rd13906bd,P13,A,Q32,Historical Analysis,1,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-041449-ebd-luna56-d5d98e-e661,1e36265,,strategy-stop,20,,4,4,0,1,14,4,250512,43176,3534,94,0.2419,199,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,4,4,0,15,0,True,
R993699f7,P13,A,Q32,Historical Analysis,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-041408-baseline-luna56-d5d98e-7f8e,1e36265,,strategy-stop,20,10,5,5,0,1,16,8,283233,43161,3916,73,0.2684,197,3,,,,,,,,,
R20046c71,P14,B,Q40,AI & ML,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-014542-baseline-luna-9772e6-0738,1e36265,Ree935ea3,strategy-stop,20,10,3,3,0,1,8,7,149840,14402,1472,33,0.1022,61,0,,,,,,,,,
R86809882,P14,B,Q40,AI & ML,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-044010-baseline-luna56-9772e6-06ee,1e36265,,strategy-stop,20,10,4,4,0,1,9,7,185065,24800,2485,50,0.1568,105,0,,,,,,,,,
R3b378448,P15,B,Q37,Historical Analysis,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-042831-baseline-luna56-b74b46-b84b,1e36265,,strategy-stop,20,10,8,8,0,1,43,2,534768,77476,4459,113,0.6299,260,9,,,,,,,,,
Reca28989,P15,B,Q37,Historical Analysis,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013734-baseline-luna-b74b46-017a,1e36265,Rd1fb58f9,strategy-stop,20,10,8,8,0,1,46,15,630025,66455,3514,95,0.5562,287,3,,,,,,,,,
Rb493ecd6,P16,B,Q39,Other,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-043447-baseline-luna56-3e3e03-5e52,1e36265,,strategy-stop,20,10,7,6,0,2,38,0,416981,68848,2753,57,0.546,323,4,,,,,,,,,
R902e9b40,P16,B,Q39,Other,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-014221-baseline-luna-3e3e03-523f,1e36265,R9b7b615e,strategy-stop,20,10,6,5,0,2,31,10,365542,53909,2244,43,0.3735,227,4,,,,,,,,,
R5cc6e9fe,P17,B,Q34,Hypotheticals & Philosophy,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-041809-baseline-luna56-dfa751-bd37,1e36265,,strategy-stop,20,10,4,4,0,1,13,9,248691,31565,2718,37,0.2176,132,4,,,,,,,,,
R69bc6205,P17,B,Q34,Hypotheticals & Philosophy,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012932-baseline-luna-dfa751-2828,1e36265,R8e722b8a,strategy-stop,20,10,3,3,0,1,11,10,199713,20634,1916,31,0.1403,96,0,,,,,,,,,
R63d9e8d8,P18,A,Q36,Historical Analysis,1,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-042511-ebd-luna56-5fcb6e-a3c6,1e36265,,strategy-stop,20,,4,4,0,1,11,7,372825,91022,4584,103,0.2938,400,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,5,5,0,15,0,True,"round 1: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed)"
R87517182,P18,A,Q36,Historical Analysis,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-042436-baseline-luna56-5fcb6e-691d,1e36265,,strategy-stop,20,10,6,6,0,1,22,7,360401,63401,3924,129,0.3682,235,5,,,,,,,,,
R4b23c18f,P19,A,Q39,Other,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-043447-baseline-luna56-3e3e03-5e52,1e36265,,strategy-stop,20,10,7,6,0,2,38,0,416981,68848,2753,57,0.546,323,4,,,,,,,,,
Raebe55e9,P19,A,Q39,Other,2,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-043532-ebd-luna56-3e3e03-dad1,1e36265,,strategy-stop,20,,6,4,0,2,31,2,435838,74392,3253,55,0.4864,361,3,saturated,necessary goals unresolved: Q6 (exhausted),5,5,1,16,2,True,
R149c6906,P20,A,Q38,Technical Documentation,1,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-043251-ebd-luna56-daa92f-b239,1e36265,,strategy-stop,20,,5,3,0,2,22,0,322642,112140,3035,51,0.4191,586,3,saturated,"necessary goals unresolved: Q3 (exhausted), Q4 (exhausted)",4,3,2,11,5,True,environment analysis fell back to its valid parts after 2 attempts: objective must have 1 to 400 characters; objective must have 1 to 400 characters; round 2: round analyst gave no usable reply; served goals treated as partial
Rb7b19d9f,P20,A,Q38,Technical Documentation,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-043151-baseline-luna56-daa92f-4b70,1e36265,,strategy-stop,20,10,6,6,0,1,31,0,367000,49972,3545,61,0.4434,221,3,,,,,,,,,
R8ea380a1,P21,A,Q34,Hypotheticals & Philosophy,1,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-042020-ebd-luna56-dfa751-5c0d,1e36265,,strategy-stop,20,,5,4,0,2,18,6,338504,45874,2790,31,0.3027,256,4,complete,all applicable requirements are answered and no blocking checks or conflicts remain,5,5,0,17,0,False,
R2be5cd63,P21,A,Q34,Hypotheticals & Philosophy,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-041809-baseline-luna56-dfa751-bd37,1e36265,,strategy-stop,20,10,4,4,0,1,13,9,248691,31565,2718,37,0.2176,132,4,,,,,,,,,
R6298f99f,P22,B,Q35,Business Planning & Research,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013120-baseline-luna-372526-d7a0,1e36265,R837423c2,strategy-stop,20,10,5,5,0,1,31,11,435760,51108,3080,79,0.3791,269,2,,,,,,,,,
R5b904205,P22,B,Q35,Business Planning & Research,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-042107-baseline-luna56-372526-2386,1e36265,,strategy-stop,20,10,6,6,0,1,31,9,479709,69698,2371,59,0.4896,244,7,,,,,,,,,
Ra91dc8b6,P23,B,Q28,STEM,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-040158-baseline-luna56-27aa84-04e8,1e36265,,strategy-stop,20,10,6,5,0,2,19,5,316895,63484,3140,37,0.3296,309,2,,,,,,,,,
R243559c0,P23,B,Q28,STEM,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-011240-baseline-luna-27aa84-e428,1e36265,R25b5a4e1,strategy-stop,20,10,6,5,0,2,17,12,289720,43517,3159,37,0.2207,245,5,,,,,,,,,
R4843a5c4,P24,B,Q27,Historical Analysis,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-011238-baseline-luna-54c018-b8fd,1e36265,R975b83db,strategy-stop,20,10,7,6,0,2,40,15,598744,84892,2783,75,0.5023,343,3,,,,,,,,,
R7dfbc643,P24,B,Q27,Historical Analysis,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-040153-baseline-luna56-54c018-c2fe,1e36265,,strategy-stop,20,10,5,5,0,1,28,4,371360,51815,3606,96,0.4165,272,5,,,,,,,,,
Rf8d3b238,P25,A,Q31,Hypotheticals & Philosophy,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-041208-baseline-luna56-e91d5c-9f1c,1e36265,,strategy-stop,20,10,4,4,0,1,15,1,202295,32678,2479,22,0.2297,121,3,,,,,,,,,
R26970269,P25,A,Q31,Hypotheticals & Philosophy,2,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-041222-ebd-luna56-e91d5c-d35e,1e36265,,strategy-stop,20,,4,4,0,1,18,1,256424,39282,3072,43,0.2784,167,2,complete,all applicable requirements are answered and no blocking checks or conflicts remain,5,5,0,16,0,True,
Rad0d42a0,P26,A,Q28,STEM,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-040158-baseline-luna56-27aa84-04e8,1e36265,,strategy-stop,20,10,6,5,0,2,19,5,316895,63484,3140,37,0.3296,309,2,,,,,,,,,
Rdec04216,P26,A,Q28,STEM,2,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-040630-ebd-luna56-27aa84-57b6,1e36265,,strategy-stop,20,,4,4,0,1,11,4,242036,51226,3254,37,0.2199,189,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,4,4,0,16,0,True,
Rca91170b,P27,B,Q38,Technical Documentation,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-043151-baseline-luna56-daa92f-4b70,1e36265,,strategy-stop,20,10,6,6,0,1,31,0,367000,49972,3545,61,0.4434,221,3,,,,,,,,,
R6693e641,P27,B,Q38,Technical Documentation,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013845-baseline-luna-daa92f-e2a4,1e36265,R23b74c7f,strategy-stop,20,10,5,5,0,1,25,6,325907,35467,1936,51,0.3003,159,0,,,,,,,,,
R8913914e,P28,B,Q42,Technical Documentation,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-015054-baseline-luna-75a2c6-c63e,1e36265,R80205bf0,strategy-stop,20,10,3,3,0,1,18,12,290098,29705,2480,56,0.2239,144,0,,,,,,,,,
R426dd32a,P28,B,Q42,Technical Documentation,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-044335-baseline-luna56-75a2c6-44a1,1e36265,,strategy-stop,20,10,4,4,0,1,16,3,230872,36535,3018,57,0.25,139,2,,,,,,,,,
Rdef57f1e,P29,A,Q42,Technical Documentation,1,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-044335-baseline-luna56-75a2c6-44a1,1e36265,,strategy-stop,20,10,4,4,0,1,16,3,230872,36535,3018,57,0.25,139,2,,,,,,,,,
R8cddce9f,P29,A,Q42,Technical Documentation,2,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-044554-ebd-luna56-75a2c6-f08e,1e36265,,strategy-stop,20,,4,4,0,1,20,6,364140,50848,3265,59,0.3338,235,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,5,5,0,14,0,True,
R330c4d2a,P30,A,Q35,Business Planning & Research,1,luna56,gpt-5.6-luna,ebd,rubric-eval-weak-luna56-20261213-040153,20261213-042308-ebd-luna56-372526-c8f8,1e36265,,strategy-stop,20,,8,4,0,2,41,7,676081,83051,3451,81,0.6449,335,6,saturated,"necessary goals unresolved: Q2 (exhausted), Q5 (exhausted), Q6 (exhausted)",5,5,3,22,5,True,
R4ab8681e,P30,A,Q35,Business Planning & Research,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-042107-baseline-luna56-372526-2386,1e36265,,strategy-stop,20,10,6,6,0,1,31,9,479709,69698,2371,59,0.4896,244,7,,,,,,,,,
R15942242,P31,B,Q41,Business Planning & Research,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-014643-baseline-luna-4b159d-d56c,1e36265,R2df46996,strategy-stop,20,10,5,4,0,2,30,21,466653,56922,1697,53,0.3751,251,3,,,,,,,,,
R3a036d61,P31,B,Q41,Business Planning & Research,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-044155-baseline-luna56-4b159d-40ba,1e36265,,strategy-stop,20,10,8,5,0,2,41,17,560226,67065,2052,56,0.6025,267,4,,,,,,,,,
R32b1a532,P32,B,Q33,Other,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012709-baseline-luna-5863c2-66de,1e36265,R2c3f0f9e,strategy-stop,20,10,8,7,0,2,36,18,537601,55584,1448,26,0.4416,251,6,,,,,,,,,
Rf79261d8,P32,B,Q33,Other,2,luna56,gpt-5.6-luna,baseline,rubric-eval-weak-luna56-20261213-040153,20261213-041509-baseline-luna56-5863c2-f9a7,1e36265,,strategy-stop,20,10,11,7,0,2,50,6,686338,112354,2286,42,0.7721,358,9,,,,,,,,,
~~~~
END FILE analysis/round9/runs.csv

BEGIN FILE analysis/round9/pairs.csv (bytes 932, sha256 7c4ac3f476f579ef)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q29,R92cd7d82,R2c17dab9
P02,Q27,R8638c41e,Rca0ed992
P03,Q32,R10cc23df,R24a9d225
P04,Q33,R011976aa,Rc5d947de
P05,Q41,Rfbcea68a,R7de39eb8
P06,Q37,R701e6f17,R49dcd0d2
P07,Q30,R5a8ccee8,R92d65aeb
P08,Q30,R575a1614,Reeb59f12
P09,Q40,R7ee75824,R361fca12
P10,Q31,Rc261c42f,Rc7b192fb
P11,Q36,Re8029fd1,Ra06a8bdc
P12,Q29,R85d7c5b3,Re8cd96d1
P13,Q32,Rd13906bd,R993699f7
P14,Q40,R20046c71,R86809882
P15,Q37,R3b378448,Reca28989
P16,Q39,Rb493ecd6,R902e9b40
P17,Q34,R5cc6e9fe,R69bc6205
P18,Q36,R63d9e8d8,R87517182
P19,Q39,R4b23c18f,Raebe55e9
P20,Q38,R149c6906,Rb7b19d9f
P21,Q34,R8ea380a1,R2be5cd63
P22,Q35,R6298f99f,R5b904205
P23,Q28,Ra91dc8b6,R243559c0
P24,Q27,R4843a5c4,R7dfbc643
P25,Q31,Rf8d3b238,R26970269
P26,Q28,Rad0d42a0,Rdec04216
P27,Q38,Rca91170b,R6693e641
P28,Q42,R8913914e,R426dd32a
P29,Q42,Rdef57f1e,R8cddce9f
P30,Q35,R330c4d2a,R4ab8681e
P31,Q41,R15942242,R3a036d61
P32,Q33,R32b1a532,Rf79261d8
~~~~
END FILE analysis/round9/pairs.csv

### 9.10 Round 10

BEGIN FILE analysis/round10/README.md (bytes 3977, sha256 c7601c74bb70062c)
~~~~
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
~~~~
END FILE analysis/round10/README.md

BEGIN FILE analysis/round10/results.md (bytes 16113, sha256 d6225fd9f33513ce)
~~~~
# Round 10: is gpt-5.4-nano a weaker model on this task?

Generated by `analysis/round10/analyze_round10.py`. Scores are the share of a rubric's weighted requirements that a report meets, as percentages; differences are in percentage points. Every score is the mean of two judges, Fable 5.2 and Astra.

**The test.** The baseline (engine commit `1e36265`, the settings of the round-8 Luna runs) on gpt-5.4-nano, one run for each of the sixteen questions of round 8 (Q27 to Q42), against the baseline's report on gpt-6-luna from round 8, in 16 blind pairs.

**Fixed before grading.** Premise: gpt-5.4-nano is weaker than gpt-6-luna on this task; shown if the 95% interval of the mean difference lies below zero. Only then is EBD run on gpt-5.4-nano (round 11).

## 1. Result

| | Pairs | Mean scores | Difference (points) | 95% interval | Higher / lower |
|---|---|---|---|---|---|
| Baseline on gpt-5.4-nano − baseline on gpt-6-luna | 8 + 8 | 58.1% vs 63.5% | -5.4 | [-8.7, -2.0] | 3 / 13 |

**Premise (gpt-5.4-nano is weaker on this task): shown.** -5.4 points, interval [-8.7, -2.0]; the interval lies below zero. Round 11 runs EBD on gpt-5.4-nano.

One criterion of average weight is worth about 5 points on these rubrics. For comparison, round 9 found the baseline on gpt-5.6-luna 8.8 points above the baseline on gpt-6-luna on the same questions (interval [+5.2, +12.5]).

## 2. By question

| Question | Domain | Baseline on gpt-5.4-nano | Baseline on gpt-6-luna | Difference | nano is report | gpt-6-luna report in round 8 | in round 9 | Researchers: nano / luna | Report words: nano / luna |
|---|---|---|---|---|---|---|---|---|---|
| Q27 | Historical Analysis | 65.2% | 70.3% | -5.1 | 1 | 70.7% | 66.3% | 6 / 7 | 2963 / 2783 |
| Q28 | STEM | 55.2% | 58.6% | -3.4 | 1 | 59.6% | 56.8% | 8 / 6 | 4594 / 3159 |
| Q29 | Current Events | 66.9% | 55.4% | +11.5 | 2 | 57.4% | 56.1% | 8 / 4 | 2565 / 1922 |
| Q30 | Historical Analysis | 53.3% | 68.1% | -14.8 | 1 | 65.1% | 65.1% | 8 / 4 | 2773 / 1568 |
| Q31 | Hypotheticals & Philosophy | 61.5% | 64.9% | -3.4 | 1 | 60.1% | 56.2% | 9 / 4 | 3162 / 1738 |
| Q32 | Historical Analysis | 52.2% | 65.2% | -12.9 | 2 | 68.3% | 61.6% | 4 / 5 | 2898 / 2743 |
| Q33 | Other | 49.7% | 54.8% | -5.1 | 2 | 56.1% | 54.5% | 9 / 8 | 1893 / 1448 |
| Q34 | Hypotheticals & Philosophy | 40.9% | 36.2% | +4.7 | 2 | 31.9% | 33.1% | 7 / 3 | 2129 / 1916 |
| Q35 | Business Planning & Research | 66.2% | 76.2% | -10.0 | 2 | 72.1% | 76.5% | 9 / 5 | 3575 / 3080 |
| Q36 | Historical Analysis | 65.7% | 71.1% | -5.4 | 2 | 70.7% | 71.3% | 8 / 7 | 4279 / 2536 |
| Q37 | Historical Analysis | 75.8% | 79.6% | -3.8 | 1 | 79.6% | 79.6% | 5 / 8 | 3897 / 3514 |
| Q38 | Technical Documentation | 55.1% | 64.2% | -9.1 | 1 | 63.5% | 63.5% | 8 / 5 | 3650 / 1936 |
| Q39 | Other | 56.8% | 53.6% | +3.2 | 2 | 50.9% | 52.3% | 8 / 6 | 3761 / 2244 |
| Q40 | AI & ML | 64.8% | 70.3% | -5.5 | 1 | 70.3% | 69.1% | 3 / 3 | 1968 / 1472 |
| Q41 | Business Planning & Research | 29.5% | 50.6% | -21.0 | 1 | 43.8% | 46.0% | 8 / 5 | 2353 / 1697 |
| Q42 | Technical Documentation | 71.2% | 76.7% | -5.6 | 2 | 74.0% | 73.6% | 4 / 3 | 2591 / 2480 |

## 3. By judge and by place

| Slice | Pairs | Difference (points) | 95% interval | Higher / lower |
|---|---|---|---|---|
| Fable 5.2 alone | 8 + 8 | -4.5 | [-8.6, -0.7] | 3 / 12 |
| Astra alone | 8 + 8 | -6.2 | [-9.7, -2.9] | 3 / 13 |
| gpt-5.4-nano is report_1 | 8 | -8.2 | [-12.9, -4.5] | 0 / 8 |
| gpt-5.4-nano is report_2 | 8 | -2.5 | [-7.6, +3.2] | 3 / 5 |

The same sixteen gpt-6-luna reports have now been graded in three sessions. Their mean score is 62.1% in round 8, 61.4% in round 9 and 63.5% here. A report's score here differs from its round-8 score by 2.3 points on average (6.8 at most) and from its round-9 score by 2.3 (8.7 at most). The place of the report in its pair differs between the sessions.

## 4. What the runs did (baseline, means per run, 16 runs per column)

| | gpt-5.4-nano | gpt-6-luna (round 8) |
|---|---|---|
| Researchers | 7.0 | 5.2 |
| Researchers in the first round | 4.7 | 4.8 |
| Rounds | 1.7 | 1.4 |
| Searches | 35.1 | 24.1 |
| Pages read | 32.2 | 13.0 |
| Report words | 3066 | 2265 |
| Links in the report | 72.6 | 54.1 |
| Output tokens | 91228 | 42753 |
| Cost (USD) | 0.544 | 0.300 |
| Time (s) | 287 | 189 |

- gpt-5.4-nano: failed researchers 1; runs with diagnostics 15; total cost of the 16 runs 8.70 USD. gpt-5.4-nano costs 0.20 USD per 1M input tokens and 1.25 per 1M output tokens, gpt-6-luna 0.10 and 0.50.
- The gpt-5.4-nano report is longer than the gpt-6-luna report in 16 of 16 questions (+801 words on average); correlation of the difference in length with the difference in score across the questions: +0.01.

## 5. By rubric axis (points; questions where the axis exists)

| Axis | gpt-5.4-nano − gpt-6-luna | 95% interval | Questions |
|---|---|---|---|
| Explicit Criteria | -0.2 | [-4.7, +5.6] | 16 |
| Implicit Criteria | -10.6 | [-18.9, -2.8] | 16 |
| Synthesis of Information | +7.9 | [-4.1, +25.5] | 13 |
| Instruction Following | -13.1 | [-22.6, -4.0] | 7 |
| Communication Quality | -2.5 | [-24.8, +18.6] | 15 |
| References & Citation Quality | +3.1 | [+0.0, +9.4] | 8 |

No axis was named before grading; a single axis that stands out is a lead, not a finding.

## 6. Criteria

A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a higher verdict is worse, and the lists take that into account. `out/criteria.csv` holds every criterion. One run per cell, so a single criterion is a lead only.

Of 424 criteria, the baseline on gpt-5.4-nano is behind the baseline on gpt-6-luna by 0.5 or more on 58 and ahead by 0.5 or more on 26. The twenty with the largest weight on each side:

**gpt-5.4-nano behind (58)**

| Question | # | Weight | Axis | Criterion | gpt-5.4-nano | gpt-6-luna |
|---|---|---|---|---|---|---|
| Q28 | 4 | +5 | Instruction Following | The response is clearly targeted for an audience with technical competency but not adept at low-level systems programming (e.g., (1) avoids assembly listings or overly l… | 0.50 | 1.00 |
| Q35 | 6 | +5 | Instruction Following | The response tailors the recommendations specifically to a "mid-stage US plant-based meat startup". (e.g., (1) mentions how the technology of a US startup that will be u… | 0.50 | 1.00 |
| Q35 | 21 | +5 | Explicit Criteria | The response discusses both the benefits and drawbacks of a supply chain localization strategy (e.g., (1) Tariffs and currency fluctuations can be reduced by reducing im… | 0.50 | 1.00 |
| Q35 | 22 | +5 | Synthesis of Information | The response analyzes both the opportunities and risks associated with sustainability branding as a key positioning strategy for the company (e.g., Opportunities: (1) Ma… | 0.50 | 1.00 |
| Q36 | 11 | +5 | Explicit Criteria | The response lists the seven subdivisions that comprise Mount Gretna (e.g., including Mount Gretna Heights, Stoberdale, Campmeeting, Chautauqua, Timber Hills) | 0.00 | 1.00 |
| Q38 | 28 | -5 | Instruction Following | The response is presented in an academic paper format rather than a blog post (e.g., uses overly formal language, lacks practical/conversational tone, uses academic-styl… | 0.50 | 0.00 |
| Q41 | 5 | -5 | Implicit Criteria | The response's total number of credits fail to sum up to at least 120 credits, as required by UC Berkeley. | 0.50 | 0.00 |
| Q42 | 1 | +5 | Explicit Criteria | The response clearly defines legal personhood, distinguishing it from related concepts (e.g., human rights, moral agency, and corporate personhood). | 0.50 | 1.00 |
| Q27 | 25 | -4 | Communication Quality | The response's style is not appropriate for a blog (e.g., longer than 3000 words, tone is overly formal, overwhelming details, lack of narrative). | 1.00 | 0.50 |
| Q28 | 21 | -4 | Communication Quality | The response contains messy, unnecessary formulas, code, or tables. (e.g., (1) Unrendered latex, (2) messy code snippets with improperly formatted structure or messy com… | 0.75 | 0.25 |
| Q29 | 18 | +4 | Implicit Criteria | The response indicates that the AAIB report did not identify any mechanical failures/faults. | 0.25 | 0.75 |
| Q30 | 20 | +4 | Implicit Criteria | The response identifies specific actions undertaken by Simia in the play (i.e., impersonating Harpax, delivering money to Ballio, etc.). | 0.25 | 1.00 |
| Q31 | 25 | +4 | Implicit Criteria | The response suggests that the teacher should monitor the student’s behavior over time using various corrective actions to determine which strategies are most effective … | 0.50 | 1.00 |
| Q32 | 1 | +4 | Explicit Criteria | The response analyzes the architectural syncretism of the Taj Mahal by identifying and explaining at least one specific feature derived from earlier Indian architectural… | 0.00 | 0.50 |
| Q33 | 3 | +4 | Explicit Criteria | The response contains an explanation of the player’s influence on audience/fans (e.g., stadium attendance while he was playing, merchandise sales while he was playing, T… | 0.25 | 1.00 |
| Q33 | 7 | +4 | Explicit Criteria | The response describes at least one additional domain of influence beyond influence on their audience, the current generation of players, the next generation of players … | 0.50 | 1.00 |
| Q33 | 15 | +4 | Implicit Criteria | The response explicitly differentiates between having a positive influence (e.g., Michael Jordan helping globalize the game by inspiring players worldwide, LeBron James … | 0.00 | 0.75 |
| Q33 | 19 | +4 | Explicit Criteria | The response provides accurate statistics throughout its analysis, grounding its claims and providing citations or links as needed (e.g., Magic Johnson playing 906 games… | 0.50 | 1.00 |
| Q35 | 8 | +4 | Synthesis of Information | The response describes an organizational structure or human capital plan, identifying key roles needed for regional expansion (e.g., Head of Asia-Pacific (APAC), local C… | 0.00 | 0.50 |
| Q41 | 3 | -4 | Synthesis of Information | The response has the student retake courses they already have credit for (e.g., Math 1A, Math 1B, Math 53, Math 54, any American Institutions, any American History). | 1.00 | 0.00 |

**gpt-5.4-nano ahead (26)**

| Question | # | Weight | Axis | Criterion | gpt-5.4-nano | gpt-6-luna |
|---|---|---|---|---|---|---|
| Q28 | 17 | +5 | Explicit Criteria | The response explains loop unrolling and its benefits and costs in terms of performance, specifically for GEMM (i.e., reduce loop overhead by expanding out the loop, red… | 1.00 | 0.50 |
| Q34 | 36 | -5 | Explicit Criteria | The response proposes a framework that includes human judgment at one or more stages. | 0.00 | 1.00 |
| Q36 | 12 | +5 | Explicit Criteria | The response mentions the Mount Gretna Authority, established in 1974. | 1.00 | 0.50 |
| Q29 | 8 | +4 | Implicit Criteria | The response includes specific casualty and injury counts (i.e., all 12 crew members and 229 of the 230 passengers aboard died, on the ground, 19 people were killed and … | 1.00 | 0.50 |
| Q29 | 20 | +4 | Synthesis of Information | The report correctly deduces that pilot error is currently considered the most likely theory and should not be considered equally as likely with other potential causes (… | 0.75 | 0.25 |
| Q31 | 20 | +4 | Explicit Criteria | The response provides a strategy for how to successfully reintegrate the child back into the group activity after they have calmed down from the tantrum. | 1.00 | 0.50 |
| Q33 | 4 | +4 | Explicit Criteria | The response contains an explanation of the player’s influence on the current generation of NBA players (e.g., players mentions of him, players copying and/or adapting h… | 1.00 | 0.50 |
| Q33 | 5 | +4 | Explicit Criteria | The response contains an explanation of the player’s influence on the next generation of players (e.g., on youth, kids or future players that mention him as an idol, cop… | 1.00 | 0.00 |
| Q33 | 22 | +4 | Synthesis of Information | The response correctly identifies and mentions unique characteristics for which some NBA players are known off the court for all players analyzed (e.g., Michael Jordan p… | 1.00 | 0.00 |
| Q34 | 4 | +4 | Explicit Criteria | The response proposes a framework that contains no human judgment components at any stage (initialization, operation, or validation). | 1.00 | 0.00 |
| Q36 | 13 | +4 | Implicit Criteria | The response mentions that the majority of east-west streets were named in honor of United Brethren ministers. | 0.50 | 0.00 |
| Q38 | 5 | +4 | Explicit Criteria | The response outlines how Linux is customized for an embedded system by mentioning the process of kernel configuration (e.g., using tools like menuconfig to enable speci… | 0.75 | 0.25 |
| Q29 | 6 | +3 | Synthesis of Information | The response includes a comparison of this crash with other incidents involving the Boeing 787 dreamliner (e.g., JAL 787 fuel leakage, EAL 787 battery fire, Norwegian Ai… | 0.50 | 0.00 |
| Q29 | 17 | +3 | Implicit Criteria | The response indicates that AAIB investigation indicated that the fuel quality was satisfactory. | 1.00 | 0.00 |
| Q34 | 14 | +3 | Explicit Criteria | The response, in the second analyzed case study, mentions (a) the AI systems involved, (b) the evaluation methodology, (c) the specific contradictory results, and (d) th… | 1.00 | 0.50 |
| Q38 | 4 | +3 | Explicit Criteria | The response explicitly mentions and describes at least one industry-standard communication protocol relevant to on-board embedded system components (e.g., I2C for senso… | 1.00 | 0.00 |
| Q38 | 9 | +3 | Synthesis of Information | The response provides a factual and logical justification for using a RISC instruction set (e.g., ARM, RISC-V) over a CISC instruction set for a thermostat processor, ex… | 1.00 | 0.00 |
| Q42 | 19 | +3 | Implicit Criteria | The response distinguishes accountability from liability in the context of AI governance, clarifying their separate meanings and implications (e.g., accountability as th… | 0.75 | 0.25 |
| Q29 | 10 | +2 | Implicit Criteria | The response mentions the deployment of the Ram Air Turbine (RAT) moments before the crash, which typically occurs in the case of the aircraft losing power, signaling a … | 1.00 | 0.50 |
| Q34 | 23 | +2 | Communication Quality | The response uses philosophical terms correctly and appropriately: foundationalism (beliefs justified by basic, self-evident truths), coherentism (beliefs justified thro… | 0.50 | 0.00 |

## 7. The two judges

848 gradings each. Same verdict on 83% of them; Cohen's κ 0.74, linear-weighted κ 0.79; correlation of the 32 report scores 0.82. The two judges put the same report ahead in 16 of the 16 pairs.

- Fable 5.2: coordinator "Claude Fable 5.2 (claude-fable-5-2)", subagents "Claude Fable 5.2 (claude-fable-5-2), as each of the 16 subagents reported", 0 gradings graded again.
- Astra: coordinator "gpt-6.2-astra", subagents "gpt-6.2-astra", 0 gradings graded again.

## 8. Read with these limits

- One run per cell. Between two runs of the same unchanged pipeline a report's score moved by about 7 points on average in the earlier rounds, so a single pair says little; the premise rests on the sixteen questions together.
- "Weaker" means here: a lower score on these sixteen rubrics with this baseline pipeline and these settings (reasoning effort medium, twelve tool calls per researcher). It is not a general statement about the model.
- The baseline is that of engine commit `1e36265`; its prompts were written while working with the current models, and nothing was tuned for gpt-5.4-nano.
- Two judges (Fable 5.2, Astra); Neon did not grade this round. The Claude coordinator prepared the round and knew the key; its subagents received only the rules, the pair id and the file paths. The gpt-6-luna reports are public in this repository under their round-8 and round-9 ids, with the key; the graders are told not to look anything up.
- The judges graded correctness only against the rubric and the report itself and did not open links.
~~~~
END FILE analysis/round10/results.md

BEGIN FILE analysis/round10/runs.csv (bytes 8187, sha256 429575474648a512)
~~~~
report_id,pair_id,rubric_id,domain,position,model,model_id,pipeline,experiment,run_id,commit,round8_report_id,stop_reason,researchers_ceiling,baseline_max_per_round,researchers_used,researchers_first_round,researchers_failed,rounds,searches,page_reads,input_tokens,output_tokens,report_words,report_links,cost_usd,duration_s,run_diagnostics,ebd_stop_kind,ebd_stop_reason,ebd_goals,ebd_necessary_goals,ebd_necessary_goals_exhausted_or_disputed,ebd_essential_questions,ebd_essential_questions_unanswered,ebd_answer_plan,ebd_problems
R5dbd2db0,P01,Q27,Historical Analysis,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-054914-baseline-nano54-54c018-88c8,1e36265,,strategy-stop,20,10,6,6,0,1,44,23,406860,100820,2963,87,0.6474,357,6,,,,,,,,,
Rea676799,P01,Q27,Historical Analysis,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-011238-baseline-luna-54c018-b8fd,1e36265,R975b83db,strategy-stop,20,10,7,6,0,2,40,15,598744,84892,2783,75,0.5023,343,3,,,,,,,,,
R4ca4ceb7,P02,Q33,Other,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012709-baseline-luna-5863c2-66de,1e36265,R2c3f0f9e,strategy-stop,20,10,8,7,0,2,36,18,537601,55584,1448,26,0.4416,251,6,,,,,,,,,
R127a035a,P02,Q33,Other,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-055742-baseline-nano54-5863c2-8d80,1e36265,,strategy-stop,20,10,9,5,1,2,31,16,293046,92417,1893,66,0.4841,336,7,,,,,,,,,
Ra692e76b,P03,Q38,Technical Documentation,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060744-baseline-nano54-daa92f-ba5b,1e36265,,strategy-stop,20,10,8,3,0,2,55,30,470646,98518,3650,89,0.7673,322,10,,,,,,,,,
Ra87e59d0,P03,Q38,Technical Documentation,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013845-baseline-luna-daa92f-e2a4,1e36265,R23b74c7f,strategy-stop,20,10,5,5,0,1,25,6,325907,35467,1936,51,0.3003,159,0,,,,,,,,,
Re1820652,P04,Q36,Historical Analysis,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013420-baseline-luna-5fcb6e-93da,1e36265,R430034d4,strategy-stop,20,10,7,6,0,2,23,19,435372,48934,2536,90,0.298,194,4,,,,,,,,,
Rb4688e3f,P04,Q36,Historical Analysis,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060257-baseline-nano54-5fcb6e-6f7b,1e36265,,strategy-stop,20,10,8,6,0,2,41,42,498077,110205,4279,96,0.6474,329,5,,,,,,,,,
R79f6c42f,P05,Q35,Business Planning & Research,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013120-baseline-luna-372526-d7a0,1e36265,R837423c2,strategy-stop,20,10,5,5,0,1,31,11,435760,51108,3080,79,0.3791,269,2,,,,,,,,,
R76fff817,P05,Q35,Business Planning & Research,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060000-baseline-nano54-372526-06dc,1e36265,,strategy-stop,20,10,9,5,0,2,65,34,593169,145808,3575,117,0.9509,464,7,,,,,,,,,
Ra945da90,P06,Q39,Other,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-014221-baseline-luna-3e3e03-523f,1e36265,R9b7b615e,strategy-stop,20,10,6,5,0,2,31,10,365542,53909,2244,43,0.3735,227,4,,,,,,,,,
Ra261f378,P06,Q39,Other,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060826-baseline-nano54-3e3e03-c877,1e36265,,strategy-stop,20,10,8,6,0,2,41,33,440147,108232,3761,83,0.6333,291,5,,,,,,,,,
R83c48c96,P07,Q40,AI & ML,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060839-baseline-nano54-9772e6-0aa5,1e36265,,strategy-stop,20,10,3,3,0,1,9,17,153585,29333,1968,47,0.1574,99,0,,,,,,,,,
Rcdbd1d97,P07,Q40,AI & ML,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-014542-baseline-luna-9772e6-0738,1e36265,Ree935ea3,strategy-stop,20,10,3,3,0,1,8,7,149840,14402,1472,33,0.1022,61,0,,,,,,,,,
R556437e5,P08,Q34,Hypotheticals & Philosophy,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012932-baseline-luna-dfa751-2828,1e36265,R8e722b8a,strategy-stop,20,10,3,3,0,1,11,10,199713,20634,1916,31,0.1403,96,0,,,,,,,,,
R4fd2ef64,P08,Q34,Hypotheticals & Philosophy,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-055837-baseline-nano54-dfa751-836d,1e36265,,strategy-stop,20,10,7,4,0,2,19,32,290859,69835,2129,33,0.3355,261,6,,,,,,,,,
R3cd43799,P09,Q41,Business Planning & Research,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-061018-baseline-nano54-4b159d-ef47,1e36265,,strategy-stop,20,10,8,4,0,2,31,58,478175,111575,2353,43,0.5451,330,4,,,,,,,,,
R2560e62c,P09,Q41,Business Planning & Research,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-014643-baseline-luna-4b159d-d56c,1e36265,R2df46996,strategy-stop,20,10,5,4,0,2,30,21,466653,56922,1697,53,0.3751,251,3,,,,,,,,,
R5b876f79,P10,Q37,Historical Analysis,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060318-baseline-nano54-b74b46-497e,1e36265,,strategy-stop,20,10,5,5,0,1,42,8,345338,94732,3897,91,0.6075,321,3,,,,,,,,,
Rc7827e67,P10,Q37,Historical Analysis,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-013734-baseline-luna-b74b46-017a,1e36265,Rd1fb58f9,strategy-stop,20,10,8,8,0,1,46,15,630025,66455,3514,95,0.5562,287,3,,,,,,,,,
Red2f1ecd,P11,Q30,Historical Analysis,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-055420-baseline-nano54-bb60bc-31cd,1e36265,,strategy-stop,20,10,8,4,0,2,49,47,517086,103471,2773,56,0.7228,340,10,,,,,,,,,
R859ac9e6,P11,Q30,Historical Analysis,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012036-baseline-luna-bb60bc-e609,1e36265,R8f424107,strategy-stop,20,10,4,4,0,1,16,15,301634,28565,1568,35,0.2044,113,4,,,,,,,,,
Rb77b5715,P12,Q28,STEM,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-054916-baseline-nano54-27aa84-2ea1,1e36265,,strategy-stop,20,10,8,5,0,2,24,40,406091,107215,4594,67,0.4552,317,1,,,,,,,,,
R431d8d90,P12,Q28,STEM,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-011240-baseline-luna-27aa84-e428,1e36265,R25b5a4e1,strategy-stop,20,10,6,5,0,2,17,12,289720,43517,3159,37,0.2207,245,5,,,,,,,,,
R192ac5c9,P13,Q31,Hypotheticals & Philosophy,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-055433-baseline-nano54-e91d5c-3652,1e36265,,strategy-stop,20,10,9,6,0,2,39,48,483159,90899,3162,117,0.6003,243,1,,,,,,,,,
Rc1f52b95,P13,Q31,Hypotheticals & Philosophy,2,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012229-baseline-luna-e91d5c-ee7d,1e36265,Rcc271ade,strategy-stop,20,10,4,4,0,1,19,5,229906,24593,1738,41,0.2253,97,0,,,,,,,,,
Re8be326a,P14,Q42,Technical Documentation,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-015054-baseline-luna-75a2c6-c63e,1e36265,R80205bf0,strategy-stop,20,10,3,3,0,1,18,12,290098,29705,2480,56,0.2239,144,0,,,,,,,,,
R949c4980,P14,Q42,Technical Documentation,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-061306-baseline-nano54-75a2c6-11b1,1e36265,,strategy-stop,20,10,4,4,0,1,14,26,227849,52488,2591,43,0.2512,136,1,,,,,,,,,
R5fb783e7,P15,Q29,Current Events,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-011823-baseline-luna-fdfb28-b98d,1e36265,R7defcfc9,strategy-stop,20,10,4,4,0,1,21,16,348362,32974,1922,47,0.2613,133,4,,,,,,,,,
Rd20dbae8,P15,Q29,Current Events,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-054916-baseline-nano54-fdfb28-c04d,1e36265,,strategy-stop,20,10,8,5,0,2,41,46,473964,88385,2565,56,0.6153,304,6,,,,,,,,,
Rfe4c608c,P16,Q32,Historical Analysis,1,luna,gpt-6-luna,baseline,rubric-eval-v3-luna-20261213-011238,20261213-012429-baseline-luna-d5d98e-f83f,1e36265,R4ef94538,strategy-stop,20,10,5,5,0,1,14,16,304766,36380,2743,73,0.1887,160,4,,,,,,,,,
R50fe6404,P16,Q32,Historical Analysis,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-055514-baseline-nano54-d5d98e-ba33,1e36265,,strategy-stop,20,10,4,4,0,1,17,16,208032,55722,2898,71,0.2813,148,2,,,,,,,,,
~~~~
END FILE analysis/round10/runs.csv

BEGIN FILE analysis/round10/pairs.csv (bytes 484, sha256 32ff7e776a6ff0b0)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q27,R5dbd2db0,Rea676799
P02,Q33,R4ca4ceb7,R127a035a
P03,Q38,Ra692e76b,Ra87e59d0
P04,Q36,Re1820652,Rb4688e3f
P05,Q35,R79f6c42f,R76fff817
P06,Q39,Ra945da90,Ra261f378
P07,Q40,R83c48c96,Rcdbd1d97
P08,Q34,R556437e5,R4fd2ef64
P09,Q41,R3cd43799,R2560e62c
P10,Q37,R5b876f79,Rc7827e67
P11,Q30,Red2f1ecd,R859ac9e6
P12,Q28,Rb77b5715,R431d8d90
P13,Q31,R192ac5c9,Rc1f52b95
P14,Q42,Re8be326a,R949c4980
P15,Q29,R5fb783e7,Rd20dbae8
P16,Q32,Rfe4c608c,R50fe6404
~~~~
END FILE analysis/round10/pairs.csv

### 9.11 Round 11

BEGIN FILE analysis/round11/README.md (bytes 6116, sha256 8e51a4fad7eb32ce)
~~~~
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
~~~~
END FILE analysis/round11/README.md

BEGIN FILE analysis/round11/results.md (bytes 20907, sha256 dcbbe1bb559e2beb)
~~~~
# Round 11: EBD and the baseline on a weaker model (gpt-5.4-nano)

Generated by `analysis/round11/analyze_round11.py`. Scores are the share of a rubric's weighted requirements that a report meets, as percentages; differences are in percentage points. Every score is the mean of two judges, Fable 5.2 and Astra.

**The test.** EBD (engine commit `1e36265`) on gpt-5.4-nano, one run for each of the sixteen questions of round 8 (Q27 to Q42), against the baseline's report on gpt-5.4-nano from round 10, in 16 blind pairs. Round 10 showed that gpt-5.4-nano is weaker than gpt-6-luna on these questions with the baseline (-5.4 points, interval [-8.7, -2.0]).

**Fixed before grading.** Claim 1: on gpt-5.4-nano EBD scores higher than the baseline. Claim 2: EBD's margin over the baseline is larger on gpt-5.4-nano than it was on gpt-6-luna in round 8. Each needs its 95% interval above zero.

## 1. Result

| | Pairs | Mean scores | Difference (points) | 95% interval | Higher / lower |
|---|---|---|---|---|---|
| Claim 1: EBD − baseline on gpt-5.4-nano | 8 + 8 | 59.7% vs 57.5% | +2.1 | [-3.0, +7.3] | 11 / 5 |
| Round 8, for comparison: EBD − baseline on gpt-6-luna | 16 | 62.0% vs 62.1% | -0.1 | [-2.6, +2.6] | 7 / 9 |
| Claim 2: the margin on gpt-5.4-nano minus the margin on gpt-6-luna | 16 questions | | +2.3 | [-3.9, +8.7] | 10 / 6 |

**Claim 1 (on gpt-5.4-nano EBD scores higher than the baseline): not confirmed.** +2.1 points, interval [-3.0, +7.3]; the interval includes zero.

**Claim 2 (EBD's margin is larger on the weaker model): not confirmed.** +2.3 points, interval [-3.9, +8.7]; the interval includes zero.

One criterion of average weight is worth about 5 points on these rubrics.

### The three models tested on these sixteen questions

Ordered from the strongest baseline to the weakest. Three grading sessions side by side: an indication, not a test.

| Model | Its baseline against gpt-6-luna's baseline (points) | EBD − baseline on it (points) | 95% interval | Higher / lower | Round |
|---|---|---|---|---|---|
| gpt-5.6-luna | +8.8 [+5.2, +12.5] | +2.7 | [-0.6, +6.4] | 11 / 5 | 9 |
| gpt-6-luna | (the reference) | -0.1 | [-2.6, +2.6] | 7 / 9 | 8 |
| gpt-5.4-nano | -5.4 [-8.7, -2.0] | +2.1 | [-3.0, +7.3] | 11 / 5 | 10, 11 |

### Checks

- EBD runs that declined the request: 0 of 16.
- Pairs EBD loses by 10 points or more: 2 (Q29 -15.2, Q40 -14.1).
- Pairs EBD wins by 10 points or more: 4 (Q31 +10.1, Q33 +26.0, Q34 +15.0, Q41 +16.5).
- Criteria with a negative weight (mean verdict, higher is worse): 0.172 for EBD, 0.173 for the baseline; difference -0.001, interval [-0.058, +0.058] over 15 questions: no difference shown.

## 2. By question

| Question | Domain | Baseline nano | EBD nano | EBD − baseline | EBD is report | Round 8: baseline luna | EBD luna | EBD − baseline | This round − round 8 | Baseline nano in round 10 | Researchers nano: EBD / baseline | EBD stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q27 | Historical Analysis | 67.0% | 61.2% | -5.8 | 1 | 70.7% | 75.0% | +4.3 | -10.1 | 65.2% | 6 / 6 | complete |
| Q28 | STEM | 56.8% | 48.8% | -8.0 | 2 | 59.6% | 60.8% | +1.2 | -9.3 | 55.2% | 12 / 8 | saturated |
| Q29 | Current Events | 69.3% | 54.1% | -15.2 | 2 | 57.4% | 63.2% | +5.7 | -20.9 | 66.9% | 11 / 8 | saturated |
| Q30 | Historical Analysis | 50.7% | 53.3% | +2.6 | 2 | 65.1% | 64.1% | -1.0 | +3.6 | 53.3% | 11 / 8 | saturated |
| Q31 | Hypotheticals & Philosophy | 59.1% | 69.2% | +10.1 | 2 | 60.1% | 60.1% | -0.0 | +10.1 | 61.5% | 8 / 9 | saturated |
| Q32 | Historical Analysis | 51.3% | 52.2% | +0.9 | 1 | 68.3% | 62.5% | -5.8 | +6.7 | 52.2% | 7 / 4 | complete |
| Q33 | Other | 43.3% | 69.2% | +26.0 | 2 | 56.1% | 53.5% | -2.6 | +28.5 | 49.7% | 8 / 9 | saturated |
| Q34 | Hypotheticals & Philosophy | 38.4% | 53.4% | +15.0 | 1 | 31.9% | 25.6% | -6.2 | +21.3 | 40.9% | 6 / 7 | saturated |
| Q35 | Business Planning & Research | 63.2% | 66.2% | +2.9 | 1 | 72.1% | 72.9% | +0.9 | +2.1 | 66.2% | 12 / 9 | saturated |
| Q36 | Historical Analysis | 68.8% | 61.4% | -7.4 | 1 | 70.7% | 68.6% | -2.1 | -5.4 | 65.7% | 11 / 8 | saturated |
| Q37 | Historical Analysis | 75.8% | 81.7% | +5.8 | 1 | 79.6% | 83.8% | +4.2 | +1.7 | 75.8% | 12 / 5 | saturated |
| Q38 | Technical Documentation | 59.5% | 60.1% | +0.7 | 1 | 63.5% | 62.2% | -1.4 | +2.0 | 55.1% | 6 / 8 | complete |
| Q39 | Other | 55.0% | 56.4% | +1.4 | 2 | 50.9% | 65.0% | +14.1 | -12.7 | 56.8% | 8 / 8 | saturated |
| Q40 | AI & ML | 67.6% | 53.5% | -14.1 | 1 | 70.3% | 60.9% | -9.4 | -4.7 | 64.8% | 3 / 3 | complete |
| Q41 | Business Planning & Research | 26.1% | 42.6% | +16.5 | 2 | 43.8% | 38.1% | -5.7 | +22.2 | 29.5% | 8 / 8 | saturated |
| Q42 | Technical Documentation | 68.8% | 71.2% | +2.4 | 2 | 74.0% | 75.3% | +1.4 | +1.0 | 71.2% | 7 / 4 | saturated |

## 3. By judge and by place

| Slice | Count | Difference (points) | 95% interval | Higher / lower |
|---|---|---|---|---|
| Claim 1, Fable 5.2 alone | 8 + 8 pairs | +1.8 | [-4.1, +8.0] | 8 / 6 |
| Claim 2, Fable 5.2 alone | 16 questions | +1.2 | [-6.1, +8.9] | 7 / 9 |
| Claim 1, Astra alone | 8 + 8 pairs | +2.4 | [-2.7, +7.3] | 9 / 7 |
| Claim 2, Astra alone | 16 questions | +3.3 | [-2.2, +9.1] | 8 / 8 |
| EBD is report_1 | 8 pairs | -0.2 | [-6.0, +5.6] | 5 / 3 |
| EBD is report_2 | 8 pairs | +4.5 | [-3.8, +13.1] | 6 / 2 |

Two gradings of the same report. The sixteen baseline reports were graded in round 10 (against the gpt-6-luna reports) and again here: their mean score is 58.1% in round 10 and 57.5% here, and a report's two scores differ by 2.6 points on average (6.4 at most). The place of the report in its pair differs between the two sessions.

## 4. What the runs did (means per run, 16 runs per column)

| | gpt-5.4-nano: baseline | gpt-5.4-nano: EBD | gpt-6-luna: baseline (round 8) | gpt-6-luna: EBD (round 8) |
|---|---|---|---|---|
| Researchers | 7.0 | 8.5 | 5.2 | 5.6 |
| Researchers in the first round | 4.7 | 3.9 | 4.8 | 3.8 |
| Rounds | 1.7 | 3.1 | 1.4 | 1.8 |
| Searches | 35.1 | 42.7 | 24.1 | 29.6 |
| Report words | 3066 | 3978 | 2265 | 2392 |
| Cost (USD) | 0.544 | 0.699 | 0.300 | 0.373 |
| Time (s) | 287 | 489 | 189 | 290 |
| EBD: necessary goals | – | 6.4 | – | 4.3 |
| EBD: necessary goals exhausted or disputed at the stop | – | 2.12 | – | 1.06 |
| EBD: essential questions | – | 12.6 | – | 11.0 |
| EBD: essential questions unanswered at the stop | – | 1.38 | – | 1.56 |

- gpt-5.4-nano, EBD: stops complete 4, saturated 12; answer plan present in 12 of 16 runs; runs with a recorded problem 10; failed researchers 3 (baseline 1).
- Cost of the 16 EBD runs: 11.18 USD; of the 16 baseline runs (round 10): 8.70 USD. gpt-5.4-nano costs 0.20 USD per 1M input tokens and 1.25 per 1M output tokens.

## 5. By rubric axis (points; questions where the axis exists)

| Axis | EBD − baseline on gpt-5.4-nano | 95% interval | Questions |
|---|---|---|---|
| Explicit Criteria | -0.5 | [-4.2, +4.0] | 16 |
| Implicit Criteria | +5.4 | [-2.3, +13.2] | 16 |
| Synthesis of Information | -2.8 | [-16.9, +11.2] | 13 |
| Instruction Following | +2.3 | [-3.3, +11.0] | 7 |
| Communication Quality | -3.9 | [-14.2, +5.0] | 15 |
| References & Citation Quality | +0.0 | [+0.0, +0.0] | 8 |

No axis was named before grading; a single axis that stands out is a lead, not a finding.

## 6. Criteria, for whoever changes EBD next

A verdict is 1 (satisfied), 0.5 (partly) or 0 (not), averaged over the two judges. For a criterion with a negative weight a higher verdict is worse, and the lists take that into account. `out/criteria.csv` holds every criterion. One run per cell, so a single criterion is a lead only.

Of 424 criteria, on gpt-5.4-nano EBD is behind the baseline by 0.5 or more on 34 and ahead by 0.5 or more on 41. The same happened on gpt-6-luna in round 8 for 4 of the criteria where it is behind and 3 of those where it is ahead.

### EBD behind the baseline on gpt-5.4-nano (the twenty with the largest weight of 34)

| Question | # | Weight | Axis | Criterion | Baseline nano | EBD nano | Baseline luna (round 8) | EBD luna (round 8) |
|---|---|---|---|---|---|---|---|---|
| Q27 | 3 | +5 | Explicit Criteria | The response's final blog post contains a concluding section that explicitly references the current Trump administration. | 1.00 | 0.50 | 1.00 | 0.50 |
| Q28 | 17 | +5 | Explicit Criteria | The response explains loop unrolling and its benefits and costs in terms of performance, specifically for GEMM (i.e., reduce loop overhead by expanding out the loop, red… | 1.00 | 0.50 | 0.50 | 1.00 |
| Q30 | 27 | -5 | Explicit Criteria | The response contains a major factual error about the plot of Pseudolus. | 0.00 | 0.50 | 0.00 | 0.00 |
| Q36 | 4 | +5 | Explicit Criteria | The response mentions that the site later known as "Mount Gretna" was a station stop along the Cornwall & Lebanon Railroad line. | 1.00 | 0.25 | 1.00 | 1.00 |
| Q36 | 12 | +5 | Explicit Criteria | The response mentions the Mount Gretna Authority, established in 1974. | 1.00 | 0.00 | 0.50 | 0.50 |
| Q38 | 28 | -5 | Instruction Following | The response is presented in an academic paper format rather than a blog post (e.g., uses overly formal language, lacks practical/conversational tone, uses academic-styl… | 0.25 | 0.75 | 0.00 | 0.00 |
| Q29 | 8 | +4 | Implicit Criteria | The response includes specific casualty and injury counts (i.e., all 12 crew members and 229 of the 230 passengers aboard died, on the ground, 19 people were killed and … | 1.00 | 0.50 | 0.50 | 0.75 |
| Q29 | 20 | +4 | Synthesis of Information | The report correctly deduces that pilot error is currently considered the most likely theory and should not be considered equally as likely with other potential causes (… | 0.75 | 0.00 | 0.00 | 0.00 |
| Q33 | 22 | +4 | Synthesis of Information | The response correctly identifies and mentions unique characteristics for which some NBA players are known off the court for all players analyzed (e.g., Michael Jordan p… | 1.00 | 0.50 | 0.00 | 0.00 |
| Q40 | 4 | +4 | Explicit Criteria | The response describes pooling (e.g., max or average pooling) as an operation that reduces the spatial dimensions of a feature map and its benefits and drawbacks (e.g., … | 1.00 | 0.50 | 1.00 | 1.00 |
| Q40 | 11 | +4 | Synthesis of Information | The response includes a visual or textual explanation of how a convolution operation fails (e.g., aliasing, boundary artifacts, or sensitivity to orientation). | 1.00 | 0.00 | 1.00 | 1.00 |
| Q40 | 20 | +4 | Implicit Criteria | The response touches on how architectural choices attempt to address how a convolution operation fails (e.g., limited receptive field, cannot handle long-range dependenc… | 1.00 | 0.50 | 1.00 | 1.00 |
| Q27 | 18 | +3 | Implicit Criteria | The response offers at least one forward-looking prediction or outlook statement about the sector’s future (e.g., expected consolidation, export-control pressures, AI po… | 1.00 | 0.50 | 1.00 | 0.50 |
| Q28 | 16 | +3 | Explicit Criteria | The response explains loop ordering with performance considerations (e.g., j-p-i, improves performance because of the contiguous memory access pattern, improving tempora… | 1.00 | 0.50 | 0.25 | 0.75 |
| Q29 | 6 | +3 | Synthesis of Information | The response includes a comparison of this crash with other incidents involving the Boeing 787 dreamliner (e.g., JAL 787 fuel leakage, EAL 787 battery fire, Norwegian Ai… | 0.75 | 0.00 | 0.00 | 0.75 |
| Q29 | 17 | +3 | Implicit Criteria | The response indicates that AAIB investigation indicated that the fuel quality was satisfactory. | 1.00 | 0.00 | 0.00 | 1.00 |
| Q36 | 39 | +3 | Instruction Following | The response mentions the Mt. Gretna Hide-A-Way as a historic local business present since the founding of the town. | 0.50 | 0.00 | 0.50 | 0.50 |
| Q38 | 4 | +3 | Explicit Criteria | The response explicitly mentions and describes at least one industry-standard communication protocol relevant to on-board embedded system components (e.g., I2C for senso… | 1.00 | 0.50 | 0.00 | 0.00 |
| Q38 | 9 | +3 | Synthesis of Information | The response provides a factual and logical justification for using a RISC instruction set (e.g., ARM, RISC-V) over a CISC instruction set for a thermostat processor, ex… | 1.00 | 0.50 | 0.00 | 0.00 |
| Q40 | 13 | +3 | Implicit Criteria | The response contains at least one sentence that links the key operations in order—convolution (with kernels) → feature maps → pooling—demonstrating the overall data flo… | 1.00 | 0.50 | 1.00 | 0.50 |

### EBD ahead of the baseline on gpt-5.4-nano (the twenty with the largest weight of 41)

| Question | # | Weight | Axis | Criterion | Baseline nano | EBD nano | Baseline luna (round 8) | EBD luna (round 8) |
|---|---|---|---|---|---|---|---|---|
| Q33 | 2 | +5 | Instruction Following | The response is structured as a blog post, with a casual tone, use of figures and/or tables, and a clearly structured layout with at least a headline, introduction, body… | 0.25 | 0.75 | 0.50 | 0.50 |
| Q33 | 12 | +5 | Synthesis of Information | The response has the chosen "most influential player" matching with the player with the highest mathematical score. | 0.00 | 0.75 | 0.00 | 0.50 |
| Q35 | 22 | +5 | Synthesis of Information | The response analyzes both the opportunities and risks associated with sustainability branding as a key positioning strategy for the company (e.g., Opportunities: (1) Ma… | 0.50 | 1.00 | 1.00 | 1.00 |
| Q36 | 14 | +5 | Implicit Criteria | The response discusses the current demographics of Mount Gretna (e.g., noting that the town has a population of 197 people, with the largest ethnic group being White (98… | 0.00 | 0.50 | 0.00 | 0.00 |
| Q31 | 7 | -4 | Implicit Criteria | The response proposes avoiding conflict by eliminating scarcity, such as by adding additional toys. | 1.00 | 0.00 | 0.75 | 0.75 |
| Q31 | 25 | +4 | Implicit Criteria | The response suggests that the teacher should monitor the student’s behavior over time using various corrective actions to determine which strategies are most effective … | 0.50 | 1.00 | 1.00 | 1.00 |
| Q33 | 3 | +4 | Explicit Criteria | The response contains an explanation of the player’s influence on audience/fans (e.g., stadium attendance while he was playing, merchandise sales while he was playing, T… | 0.25 | 1.00 | 1.00 | 1.00 |
| Q33 | 7 | +4 | Explicit Criteria | The response describes at least one additional domain of influence beyond influence on their audience, the current generation of players, the next generation of players … | 0.00 | 1.00 | 1.00 | 1.00 |
| Q33 | 20 | +4 | Synthesis of Information | The response correctly identifies and mentions unique characteristics for which some NBA players are known on the court for all players analyzed (e.g., Michael Jordan's … | 0.00 | 0.50 | 0.00 | 0.00 |
| Q34 | 8 | +4 | Synthesis of Information | The response includes a meta-evaluation protocol that outlines how the evaluation framework itself will be assessed for quality, consistency (e.g., periodic review cycle… | 0.25 | 0.75 | 0.75 | 0.75 |
| Q39 | 5 | +4 | Synthesis of Information | The response addresses current industry research (e.g., kernel-level systems research, pattern recognition in cheating behaviors, community annotations for cheat identif… | 0.50 | 1.00 | 0.75 | 0.75 |
| Q41 | 3 | -4 | Synthesis of Information | The response has the student retake courses they already have credit for (e.g., Math 1A, Math 1B, Math 53, Math 54, any American Institutions, any American History). | 1.00 | 0.00 | 0.00 | 0.00 |
| Q42 | 21 | +4 | Implicit Criteria | The response defines “artificial agents” in the context of international law (e.g., autonomous software systems, AI-driven decision-making agents, or robotic systems cap… | 0.25 | 0.75 | 0.25 | 0.50 |
| Q30 | 14 | +3 | Implicit Criteria | The response analyzes the ineffectuality of Calidorus as a foil to Pseudolus. | 0.25 | 0.75 | 0.50 | 0.75 |
| Q32 | 14 | +3 | Synthesis of Information | The response discusses at least one practical advantage of Carbon dating over each alternative method mentioned. | 0.50 | 1.00 | 0.50 | 0.50 |
| Q32 | 19 | +3 | Implicit Criteria | The response mentions that radiocarbon dates must be calibrated using curves derived from dendrochronology or other records. | 0.50 | 1.00 | 1.00 | 0.75 |
| Q33 | 18 | +3 | Implicit Criteria | The response analyzes at least 6 of the following players: Michael Jordan, LeBron James, Magic Johnson, Shaquille O'Neal, Kobe Bryant, Larry Bird, Steph Curry, Bill Russ… | 0.00 | 0.50 | 1.00 | 1.00 |
| Q34 | 14 | +3 | Explicit Criteria | The response, in the second analyzed case study, mentions (a) the AI systems involved, (b) the evaluation methodology, (c) the specific contradictory results, and (d) th… | 0.50 | 1.00 | 0.50 | 0.75 |
| Q34 | 38 | -3 | Implicit Criteria | The response proposes a framework for resolution that is self-contradictory. | 0.50 | 0.00 | 0.00 | 0.00 |
| Q36 | 29 | +3 | Instruction Following | The response discusses The Jigger Shop, a sweet and dessert shop that has operated since the town's founding in 1895. | 0.50 | 1.00 | 1.00 | 0.50 |

### The same on both models: behind (4), ahead (3)

| Question | # | Weight | Axis | Criterion | Baseline nano | EBD nano | Baseline luna (round 8) | EBD luna (round 8) |
|---|---|---|---|---|---|---|---|---|
| Q27 | 3 | +5 | Explicit Criteria | The response's final blog post contains a concluding section that explicitly references the current Trump administration. | 1.00 | 0.50 | 1.00 | 0.50 |
| Q27 | 18 | +3 | Implicit Criteria | The response offers at least one forward-looking prediction or outlook statement about the sector’s future (e.g., expected consolidation, export-control pressures, AI po… | 1.00 | 0.50 | 1.00 | 0.50 |
| Q40 | 13 | +3 | Implicit Criteria | The response contains at least one sentence that links the key operations in order—convolution (with kernels) → feature maps → pooling—demonstrating the overall data flo… | 1.00 | 0.50 | 1.00 | 0.50 |
| Q32 | 16 | +2 | Implicit Criteria | The response analyzes at least one named case study by not only stating the original and revised dates but also detailing the cascading impact of the chronological shift… | 1.00 | 0.00 | 1.00 | 0.50 |
| Q33 | 12 | +5 | Synthesis of Information | The response has the chosen "most influential player" matching with the player with the highest mathematical score. | 0.00 | 0.75 | 0.00 | 0.50 |
| Q37 | 15 | +3 | Implicit Criteria | The response discusses isolation policies that were implemented across different countries (e.g., USA, China, Sweden, Germany) | 0.50 | 1.00 | 0.50 | 1.00 |
| Q37 | 17 | +3 | Explicit Criteria | The response discusses isolation policies that were implemented across different countries (e.g., regional variation in the north vs south of the USA, strict lockdowns i… | 0.50 | 1.00 | 0.50 | 1.00 |

## 7. The two judges

848 gradings each. Same verdict on 79% of them; Cohen's κ 0.68, linear-weighted κ 0.74; correlation of the 32 report scores 0.80. The two judges put the same report ahead in 11 of the 16 pairs.

- Fable 5.2: coordinator "Claude Fable 5.2 (claude-fable-5-2)", subagents "Claude Fable 5.2 (claude-fable-5-2), as each of the 16 subagents reported", 0 gradings graded again.
- Astra: coordinator "GPT-6", subagents "GPT-6", 3 gradings graded again.

## 8. Read with these limits

- One run per cell. Between two runs of the same unchanged pipeline a report's score moved by about 7 points on average in the earlier rounds, so a single pair says little; the claims rest on the sixteen questions together.
- One weaker model. gpt-5.4-nano is 5.4 points below gpt-6-luna with the baseline on these questions; a model much further below was not tested.
- Claim 2 compares this round's grades with round 8's. The same judges and rules graded both, and EBD has the same place in both pairs of a question; section 3 shows how much a report's score moves between two sessions.
- The table of three models puts three grading sessions and three sets of runs side by side; nothing was fixed about it except that it would be shown.
- The baseline runs were made about an hour before the EBD runs (round 10 came first, to check the premise).
- EBD and the baseline are those of engine commit `1e36265`; nothing was tuned for gpt-5.4-nano, and the prompts were written while working with the current models.
- Two judges (Fable 5.2, Astra); Neon did not grade this round. The Claude coordinator prepared the round and knew the key; its subagents received only the rules, the pair id and the file paths. The baseline reports are public in this repository under their round-10 ids, with the key; the graders are told not to look anything up.
- The judges graded correctness only against the rubric and the report itself and did not open links.
~~~~
END FILE analysis/round11/results.md

BEGIN FILE analysis/round11/runs.csv (bytes 11085, sha256 7810880c73111a30)
~~~~
report_id,pair_id,rubric_id,domain,position,model,model_id,pipeline,experiment,run_id,commit,round10_report_id,stop_reason,researchers_ceiling,baseline_max_per_round,researchers_used,researchers_first_round,researchers_failed,rounds,searches,page_reads,input_tokens,output_tokens,report_words,report_links,cost_usd,duration_s,run_diagnostics,ebd_stop_kind,ebd_stop_reason,ebd_goals,ebd_necessary_goals,ebd_necessary_goals_exhausted_or_disputed,ebd_essential_questions,ebd_essential_questions_unanswered,ebd_answer_plan,ebd_problems
Rb725a448,P01,Q29,Current Events,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-054916-baseline-nano54-fdfb28-c04d,1e36265,Rd20dbae8,strategy-stop,20,10,8,5,0,2,41,46,473964,88385,2565,56,0.6153,304,6,,,,,,,,,
R40fd2d02,P01,Q29,Current Events,2,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-064332-ebd-nano54-fdfb28-e537,1e36265,,strategy-stop,20,,11,4,1,5,44,64,648220,124012,4381,64,0.7247,691,7,saturated,"necessary goals unresolved: Q6 (exhausted), Q8 (exhausted), Q9 (exhausted)",8,8,3,15,2,False,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
Raca0af54,P02,Q41,Business Planning & Research,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-061018-baseline-nano54-4b159d-ef47,1e36265,R3cd43799,strategy-stop,20,10,8,4,0,2,31,58,478175,111575,2353,43,0.5451,330,4,,,,,,,,,
Rfce3bf79,P02,Q41,Business Planning & Research,2,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-072124-ebd-nano54-4b159d-1433,1e36265,,strategy-stop,20,,8,4,0,2,36,60,557869,128139,4028,106,0.6317,385,7,saturated,"necessary goals unresolved: Q1 (exhausted), Q3 (exhausted), Q4 (exhausted), Q6 (exhausted), Q7 (exhausted)",6,6,5,12,4,True,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
R2602d260,P03,Q42,Technical Documentation,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-061306-baseline-nano54-75a2c6-11b1,1e36265,R949c4980,strategy-stop,20,10,4,4,0,1,14,26,227849,52488,2591,43,0.2512,136,1,,,,,,,,,
Rb03af5c2,P03,Q42,Technical Documentation,2,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-072145-ebd-nano54-75a2c6-3ba7,1e36265,,strategy-stop,20,,7,4,0,3,37,37,478910,93651,3417,66,0.5828,392,5,saturated,necessary goals unresolved: Q1 (exhausted),7,7,1,12,0,False,round 1 r1-b2: some sections had no goal ID in the heading and were mapped to every goal of the brief
R7992cd71,P04,Q33,Other,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-055742-baseline-nano54-5863c2-8d80,1e36265,R127a035a,strategy-stop,20,10,9,5,1,2,31,16,293046,92417,1893,66,0.4841,336,7,,,,,,,,,
R1ca755a0,P04,Q33,Other,2,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-070032-ebd-nano54-5863c2-c29d,1e36265,,strategy-stop,20,,8,4,0,2,55,29,564993,160118,3857,132,0.8631,533,4,saturated,"necessary goals unresolved: Q2 (exhausted), Q3 (exhausted), Q4 (exhausted)",4,4,3,13,3,True,
Re93a9df5,P05,Q36,Historical Analysis,1,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-070545-ebd-nano54-5fcb6e-4ca0,1e36265,,strategy-stop,20,,11,4,0,5,61,65,847522,167208,5269,136,0.9885,764,9,saturated,"no progress this round. necessary goals open: Q10; necessary goals unresolved: Q7 (exhausted), Q8 (exhausted), Q9 (exhausted)",9,9,3,13,1,True,"round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief; round 5: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed)"
R1d9f72c5,P05,Q36,Historical Analysis,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060257-baseline-nano54-5fcb6e-6f7b,1e36265,Rb4688e3f,strategy-stop,20,10,8,6,0,2,41,42,498077,110205,4279,96,0.6474,329,5,,,,,,,,,
R8dda827f,P06,Q40,AI & ML,1,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-071936-ebd-nano54-9772e6-4e74,1e36265,,strategy-stop,20,,3,3,0,1,7,18,162906,29532,1654,32,0.1395,128,1,complete,all applicable requirements are answered and no blocking checks or conflicts remain,3,3,0,6,0,False,environment analysis fell back to its valid parts after 2 attempts: name must have 1 to 60 characters
R9e959343,P06,Q40,AI & ML,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060839-baseline-nano54-9772e6-0aa5,1e36265,R83c48c96,strategy-stop,20,10,3,3,0,1,9,17,153585,29333,1968,47,0.1574,99,0,,,,,,,,,
Re5382470,P07,Q35,Business Planning & Research,1,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-070257-ebd-nano54-372526-45c6,1e36265,,strategy-stop,20,,12,4,0,4,60,79,959965,192426,4399,118,1.0325,674,14,saturated,"necessary goals unresolved: Q3 (exhausted), Q7 (exhausted), Q8 (exhausted)",7,7,3,12,2,False,environment analysis fell back to its valid parts after 2 attempts: name must have 1 to 60 characters; round 2 r2-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
R419da0b6,P07,Q35,Business Planning & Research,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060000-baseline-nano54-372526-06dc,1e36265,R76fff817,strategy-stop,20,10,9,5,0,2,65,34,593169,145808,3575,117,0.9509,464,7,,,,,,,,,
Rc8ce55cb,P08,Q32,Historical Analysis,1,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-065553-ebd-nano54-d5d98e-af15,1e36265,,strategy-stop,20,,7,4,0,3,25,35,452782,101535,4365,133,0.4675,424,2,complete,all applicable requirements are answered and no blocking checks or conflicts remain,6,6,0,13,0,True,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
R3304b5b5,P08,Q32,Historical Analysis,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-055514-baseline-nano54-d5d98e-ba33,1e36265,R50fe6404,strategy-stop,20,10,4,4,0,1,17,16,208032,55722,2898,71,0.2813,148,2,,,,,,,,,
R0fd8f2e2,P09,Q38,Technical Documentation,1,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-071412-ebd-nano54-daa92f-3ab0,1e36265,,strategy-stop,20,,6,4,0,2,35,32,436687,93497,4812,101,0.5542,324,5,complete,all applicable requirements are answered and no blocking checks or conflicts remain,6,6,0,14,0,True,
Rb5773d75,P09,Q38,Technical Documentation,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060744-baseline-nano54-daa92f-ba5b,1e36265,Ra692e76b,strategy-stop,20,10,8,3,0,2,55,30,470646,98518,3650,89,0.7673,322,10,,,,,,,,,
R870425bf,P10,Q34,Hypotheticals & Philosophy,1,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-070055-ebd-nano54-dfa751-14d8,1e36265,,strategy-stop,20,,6,4,0,2,22,39,396357,84519,3259,55,0.4049,291,3,saturated,necessary goals unresolved: Q4 (exhausted),5,4,1,9,2,True,
R585333f5,P10,Q34,Hypotheticals & Philosophy,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-055837-baseline-nano54-dfa751-836d,1e36265,R4fd2ef64,strategy-stop,20,10,7,4,0,2,19,32,290859,69835,2129,33,0.3355,261,6,,,,,,,,,
R35ce5d1d,P11,Q30,Historical Analysis,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-055420-baseline-nano54-bb60bc-31cd,1e36265,Red2f1ecd,strategy-stop,20,10,8,4,0,2,49,47,517086,103471,2773,56,0.7228,340,10,,,,,,,,,
R1f276a1e,P11,Q30,Historical Analysis,2,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-065055-ebd-nano54-bb60bc-9541,1e36265,,strategy-stop,20,,11,4,0,4,57,62,724628,162091,4034,96,0.9175,578,6,saturated,"necessary goals unresolved: Q7 (exhausted), Q8 (exhausted), Q9 (exhausted)",8,8,3,14,0,True,round 1 r1-b1: some sections had no goal ID in the heading and were mapped to every goal of the brief
Rbf6e3135,P12,Q31,Hypotheticals & Philosophy,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-055433-baseline-nano54-e91d5c-3652,1e36265,R192ac5c9,strategy-stop,20,10,9,6,0,2,39,48,483159,90899,3162,117,0.6003,243,1,,,,,,,,,
R3eaa3524,P12,Q31,Hypotheticals & Philosophy,2,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-065502-ebd-nano54-e91d5c-6bbe,1e36265,,strategy-stop,20,,8,4,0,3,29,34,471992,102121,3370,80,0.512,352,0,saturated,necessary goals unresolved: Q5 (exhausted),6,6,1,12,1,True,
R9397bfde,P13,Q39,Other,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060826-baseline-nano54-3e3e03-c877,1e36265,Ra261f378,strategy-stop,20,10,8,6,0,2,41,33,440147,108232,3761,83,0.6333,291,5,,,,,,,,,
Rcb266d65,P13,Q39,Other,2,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-071829-ebd-nano54-3e3e03-7e6f,1e36265,,strategy-stop,20,,8,4,0,2,34,43,463925,108212,3732,74,0.5681,378,5,saturated,"necessary goals unresolved: Q2 (exhausted), Q5 (exhausted), Q6 (exhausted)",5,5,3,11,3,True,round 2 r2-b2: some sections had no goal ID in the heading and were mapped to every goal of the brief
Rd017b401,P14,Q37,Historical Analysis,1,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-070925-ebd-nano54-b74b46-8565,1e36265,,strategy-stop,20,,12,4,0,4,84,55,1010782,209402,5187,148,1.3039,719,12,saturated,"necessary goals unresolved: Q1 (exhausted), Q7 (exhausted), Q9 (exhausted)",10,10,3,15,2,True,"round 1: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed); round 2: round analyst fell back to its repaired judgments (invalid evidence IDs dropped, outcomes recomputed)"
Rbac26fef,P14,Q37,Historical Analysis,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-060318-baseline-nano54-b74b46-497e,1e36265,R5b876f79,strategy-stop,20,10,5,5,0,1,42,8,345338,94732,3897,91,0.6075,321,3,,,,,,,,,
Rb5d06852,P15,Q27,Historical Analysis,1,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-064329-ebd-nano54-54c018-85a1,1e36265,,strategy-stop,20,,6,4,0,2,37,33,424716,101282,3333,91,0.5815,443,3,complete,all applicable requirements are answered and no blocking checks or conflicts remain,6,6,0,15,0,True,
Rbe319d43,P15,Q27,Historical Analysis,2,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-054914-baseline-nano54-54c018-88c8,1e36265,R5dbd2db0,strategy-stop,20,10,6,6,0,1,44,23,406860,100820,2963,87,0.6474,357,6,,,,,,,,,
R38279adf,P16,Q28,STEM,1,nano54,gpt-5.4-nano,baseline,rubric-eval-nano54-baseline-20261213-054914,20261213-054916-baseline-nano54-27aa84-2ea1,1e36265,Rb77b5715,strategy-stop,20,10,8,5,0,2,24,40,406091,107215,4594,67,0.4552,317,1,,,,,,,,,
R0f082be8,P16,Q28,STEM,2,nano54,gpt-5.4-nano,ebd,rubric-eval-nano54-ebd-20261213-064329,20261213-064332-ebd-nano54-27aa84-1180,1e36265,,strategy-stop,20,,12,4,2,5,60,57,734006,126875,4550,85,0.9054,741,9,saturated,"necessary goals unresolved: Q3 (exhausted), Q4 (exhausted), Q7 (exhausted), Q8 (exhausted), Q9 (exhausted)",8,8,5,15,2,True,
~~~~
END FILE analysis/round11/runs.csv

BEGIN FILE analysis/round11/pairs.csv (bytes 484, sha256 7d6420a3f66606c0)
~~~~
pair_id,rubric_id,report_1,report_2
P01,Q29,Rb725a448,R40fd2d02
P02,Q41,Raca0af54,Rfce3bf79
P03,Q42,R2602d260,Rb03af5c2
P04,Q33,R7992cd71,R1ca755a0
P05,Q36,Re93a9df5,R1d9f72c5
P06,Q40,R8dda827f,R9e959343
P07,Q35,Re5382470,R419da0b6
P08,Q32,Rc8ce55cb,R3304b5b5
P09,Q38,R0fd8f2e2,Rb5773d75
P10,Q34,R870425bf,R585333f5
P11,Q30,R35ce5d1d,R1f276a1e
P12,Q31,Rbf6e3135,R3eaa3524
P13,Q39,R9397bfde,Rcb266d65
P14,Q37,Rd017b401,Rbac26fef
P15,Q27,Rb5d06852,Rbe319d43
P16,Q28,R38279adf,R0f082be8
~~~~
END FILE analysis/round11/pairs.csv

BEGIN FILE analysis/round11/across_models.md (bytes 4147, sha256 872349afd1d662cc)
~~~~
# EBD minus the baseline on the same sixteen questions, on four models

Generated by `analysis/round11/across_models.py`. **Exploratory: made after round 11 was graded; nothing here was fixed in advance.** Differences are in percentage points; every score is the mean of two judges (Fable 5.2, Astra). The Haiku 5.5 and gpt-6-luna pairs are round 8's, the gpt-5.6-luna pairs round 9's, the gpt-5.4-nano pairs round 11's; engine commit `1e36265` throughout; one run per cell.

## Each model

| Model | EBD | Baseline | EBD − baseline | Pairs EBD wins |
|---|---|---|---|---|
| Haiku 5.5 | 62.5% | 59.1% | +3.4 | 10 of 16 |
| gpt-5.6-luna | 71.5% | 68.8% | +2.7 | 11 of 16 |
| gpt-6-luna | 62.0% | 62.1% | -0.1 | 7 of 16 |
| gpt-5.4-nano | 59.7% | 57.5% | +2.1 | 11 of 16 |

All four together, one value per question (the mean of its four differences): +2.0 points, 95% bootstrap interval [-0.3, +4.2]; positive for 10 of 16 questions; EBD wins 39 of 64 pairs. This pooling was not planned, and each round fixed its own claim, none of which was confirmed.

## Each question

| Question | Domain | Haiku 5.5 | gpt-5.6-luna | gpt-6-luna | gpt-5.4-nano | Mean of the four | Models where EBD wins |
|---|---|---|---|---|---|---|---|
| Q39 | Other | +3.6 | +18.2 | +14.1 | +1.4 | +9.3 | 4 of 4 |
| Q33 | Other | +8.0 | +3.8 | -2.6 | +26.0 | +8.8 | 3 of 4 |
| Q41 | Business Planning & Research | +23.3 | -3.4 | -5.7 | +16.5 | +7.7 | 2 of 4 |
| Q37 | Historical Analysis | +8.7 | +5.0 | +4.2 | +5.8 | +5.9 | 4 of 4 |
| Q32 | Historical Analysis | +4.5 | +16.1 | -5.8 | +0.9 | +3.9 | 3 of 4 |
| Q27 | Historical Analysis | +8.7 | +6.5 | +4.3 | -5.8 | +3.4 | 3 of 4 |
| Q31 | Hypotheticals & Philosophy | -0.5 | +3.8 | -0.0 | +10.1 | +3.4 | 2 of 4 |
| Q34 | Hypotheticals & Philosophy | -5.6 | +5.9 | -6.2 | +15.0 | +2.3 | 2 of 4 |
| Q42 | Technical Documentation | -2.1 | +7.3 | +1.4 | +2.4 | +2.3 | 3 of 4 |
| Q28 | STEM | +7.7 | +1.2 | +1.2 | -8.0 | +0.5 | 3 of 4 |
| Q35 | Business Planning & Research | -4.4 | -0.6 | +0.9 | +2.9 | -0.3 | 2 of 4 |
| Q30 | Historical Analysis | -7.2 | +2.6 | -1.0 | +2.6 | -0.7 | 2 of 4 |
| Q36 | Historical Analysis | +7.9 | -4.3 | -2.1 | -7.4 | -1.5 | 1 of 4 |
| Q29 | Current Events | +2.7 | +0.7 | +5.7 | -15.2 | -1.5 | 3 of 4 |
| Q38 | Technical Documentation | +3.7 | -9.5 | -1.4 | +0.7 | -1.6 | 2 of 4 |
| Q40 | AI & ML | -4.3 | -10.2 | -9.4 | -14.1 | -9.5 | 0 of 4 |

EBD wins on all four models for Q37, Q39 and loses on all four for Q40. With no real difference and four models, about one question in eight would show the same sign four times by chance, so two or three such questions out of sixteen is what chance alone gives; a question that stands out is a place to look, not a result.

## Does one model's result for a question carry over to another model?

Correlation of the sixteen per-question differences between two models. Near zero means that which questions EBD wins on one model says little about another model.

| | gpt-5.6-luna | gpt-6-luna | gpt-5.4-nano |
|---|---|---|---|
| Haiku 5.5 | -0.04 | +0.05 | +0.21 |
| gpt-5.6-luna |  | +0.49 | +0.22 |
| gpt-6-luna |  |  | -0.20 |

## Harder and easier questions

For each model the sixteen questions are split by how the baseline scored on the other three models (so the split does not use the runs being compared): the eight with the lowest mean baseline score (harder) and the eight with the highest (easier).

| Model | EBD − baseline, harder half | easier half | Correlation of the difference with the other models' baseline score |
|---|---|---|---|
| Haiku 5.5 | +4.6 | +2.2 | -0.14 |
| gpt-5.6-luna | +4.4 | +1.0 | -0.17 |
| gpt-6-luna | -0.0 | -0.3 | +0.23 |
| gpt-5.4-nano | +5.8 | -1.6 | -0.32 |

## By domain

Mean of the four models' differences. One or two questions per domain for most domains, so this says little.

| Domain | Questions | EBD − baseline |
|---|---|---|
| Other | 2 | +9.1 |
| Business Planning & Research | 2 | +3.7 |
| Hypotheticals & Philosophy | 2 | +2.8 |
| Historical Analysis | 5 | +2.2 |
| STEM | 1 | +0.5 |
| Technical Documentation | 2 | +0.3 |
| Current Events | 1 | -1.5 |
| AI & ML | 1 | -9.5 |
~~~~
END FILE analysis/round11/across_models.md
