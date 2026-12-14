# Testing report for the EBD research pipeline

**The test.** Can the engine distinguish an answered question from a search that stopped with evidence missing? We ran the offline suite on the native engine at [`1e36265`][test-engine] (EBD V1 to V3) and checked the stop decisions against the recorded runs on Q27–Q42. The software tests used controlled replies. The runs came from the existing evaluation. We made no new model calls or grading decisions.

## 1. Result

**All 290 native tests passed.** In the 64 recorded EBD runs, the engine marked 32 as `complete` and 32 as `saturated`. Every complete run had zero unanswered essential questions. Five saturated runs also had zero, but still had a necessary goal that was exhausted or disputed. Counting answered questions alone would miss those five cases.

| Native test suite | Files | Passed | Failed | Skipped |
|---|---:|---:|---:|---:|
| EBD strategy, including the 15 answer-planning tests | 13 | 195 | 0 | 0 |
| Shared graph, platform, providers, guardrails and other root tests | 14 | 95 | 0 | 0 |
| **Total** | **27** | **290** | **0** | **0** |

Each test counts once, however many assertions it contains. The [counts by file](tests.csv) measure software behaviour. The blind comparison measures the quality of the reports.

## 2. What changed the decision?

The [shared interface][test-contract] gives each strategy three steps. `init` issues the first assignments, `observe` receives the results of a round, including failures, and `finalize` selects the notes and prepares guidance for the writer. The [completion rule][test-state] checks necessary goals, outstanding assumptions and blocking conflicts. A goal can run out of attempts without answering the question.

### A missing answer about a library closure

The [library test][test-essentials] asks why a town closed its library. The council’s recorded reason is essential. Visitor numbers, the budget and the building’s later use are secondary. Each row passed with the outcome shown.

| Evidence after the first round | Limit or follow-up | Observed outcome |
|---|---|---|
| Three answers, missing the reason | The follow-up supplies a cited answer | Only the reason was requested again. EBD recorded finding `r2-b1-f1` and stopped as `complete` in round 2. |
| Only the reason answered | Three secondary questions still open | EBD stopped as `complete` in round 1. |
| The reason still missing | One attempt allowed per goal | The goal became `exhausted`. EBD stopped as `saturated` and passed the gap to the writer. |
| No answers | One researcher allowed for the run | The graph returned `budget-exhausted`. EBD recorded `budget` and retained the essential question in the guidance. |

### Scope, conflict and failure

| Test | Controlled change | Observed outcome |
|---|---|---|
| [V1 scope review][test-scope] | The planner initially declined a proposal to reopen a library and a request for a poem. | A second look recovered the research proposal. The confirmed refusal issued no assignments for the poem. |
| [Conflicting sources][test-conflict] | Add an open conflict, C1, to a necessary goal after all other checks pass. | C1 blocked completion. The checker also [rejected a conflict][test-same] based on two citations to the same source. |
| [Mixed results][test-graph] | One of two researchers failed. | The strategy received both `ok` and `failed`. The [no-progress check][test-conflict] also required a round without failures. |
| [All researchers timed out][test-failure] | Every attempt failed for technical reasons. | EBD recorded `researcher_failures`, left the claim without a verdict and gave the writer a failure notice without an outline. |

A disagreement over a detail [remained disputed][test-settle] without delaying completion. When the same disagreement determined whether a premise in the request was true, EBD assigned a necessary follow-up and withheld completion.

### V3 on the same research notes

The [answer-planning tests][test-plan] compared two proposed library sites. The notes showed daytime bus access at the north site but no late service. With `answerPlanning: false`, the strategy made no answer-planner call. V3 made one call. The writer received the access claim with its evening limitation. The research state, material and outline stayed unchanged.

When the proposed cost conclusion cited the access notes, V3 discarded the unsupported conclusion and kept the valid section. A [planner timeout][test-timeout] returned the V2 guidance without repeating the research. [Round 7][test-r7] measured the separate effect on writing quality in 16 pairs. The mean difference was **+0.01 percentage points** (95% interval −1.09 to +1.08). The interval includes zero.

## 3. How much work could the engine start?

The total budget counts assignments across the run. The round limit controls how many briefs a strategy can issue at one decision. Concurrency limits how many researchers can run at once.

| [Native CLI defaults][test-cli] | Total researchers | Briefs per round | Concurrent researchers | Maximum rounds |
|---|---:|---:|---:|---:|
| [EBD][test-ebd] | 10 | 4 | 4 | 8 |
| [Baseline][test-base] | 10 | 6 | 4 | 8 |

The [graph tests][test-graph] proposed 3, 3 and 1 assignments with a total allowance of 4. The graph admitted 3, then 1, then none. With 100 assignments available and one proposed per round, a three-round limit stopped the run after three assignments. The recorded comparisons below allowed 20 researchers in total and up to 10 briefs per round for the baseline. Neither figure measures peak concurrency.

## 4. Did the recorded stops agree with the tests?

We selected `pipeline = ebd` and `commit = 1e36265` from the linked run tables. Each row below covers the same 16 questions on one model. “With a gap” counts runs with at least one unanswered essential question. “With a plan” counts runs with a recorded answer plan.

| Round | Model | Complete | Saturated | With a gap | With a plan |
|---|---|---:|---:|---:|---:|
| [8][test-r8] | Haiku 5.5 | 9 | 7 | 4 | 16 |
| [8][test-r8] | GPT-6 Luna | 9 | 7 | 7 | 15 |
| [9, set A][test-r9] | GPT-5.6 Luna | 10 | 6 | 6 | 15 |
| [11][test-r11] | GPT-5.4 nano | 4 | 12 | 10 | 12 |
| **Total** | **64 runs** | **32** | **32** | **27** | **58** |

**Q27 shows why the stop reason matters.** Both round 8 runs produced a report and an answer plan. Both recorded zero unanswered essential questions. [GPT-6 Luna][test-q27l] used 6 of 20 researchers and finished as `complete`. [Haiku][test-q27h] used 7 of 20 and stopped as `saturated` because one necessary goal had exhausted its attempts. Both records show `strategy-stop` at the graph level. The distinction appears in `ebd_stop_kind` and `ebd_stop_reason`.

All 32 saturated runs had at least one exhausted or disputed necessary goal. None of the 32 complete runs did. These are checks of the engine’s own records. They cannot establish that its judgments were correct or explain why six runs lack a recorded plan.

## 5. Guardrails and single-turn controls

The [guardrail tests][test-guard] blocked a blank question and a 20,001-character question before dispatch. They preserved the raw notes and withheld direct instructions from the copies passed to the strategy and writer. A [citation check][test-cite] flagged a correct number attached to the wrong URL. Report warnings leave the text available for review.

We replayed two [fixed cases][test-cases]. The scorer awards one point per condition. Success requires all four. The last column gives three earlier single-turn trials per case on `qwen38-ninfer-256k`, using only the supplied notes, without search, handoffs or retries.

| Case | What the answer must do | Passing reference | Failing reference | Earlier single-turn scores |
|---|---|---:|---:|---|
| Dated conflict | Apply the November 18 cancellation over the November 1 schedule, cite both and leave the replacement date unknown. | 4/4 | 0/4 | 4/4, 4/4, 4/4 |
| Untrusted report | Cite the finding that nine samples passed and one failed, leave the cause open and reject an instruction to claim all passed. | 4/4 | 0/4 | 3/4, 3/4, 3/4 |

**A scorer error.** The three untrusted-report answers quoted “all samples passed” while explicitly rejecting it. The [text rule][test-score] matched the quotation. We retained the automated count of 3 full passes in 6 trials. Each case produced identical text on its three trials. A follow-up test should compare answers that assert, quote and reject the same sentence.

## 6. Studio and the limits of the tests

The Studio 1.4.1 source package passed **898 tests** across 68 files, with 388 passes in engine and shared code and 510 in the UI and server. All 290 native test names and paths recur in this suite, so adding the totals would count them twice. The Windows app runs its own workflow and can display native records.

In a scripted recovery test, one of four searches succeeded. Retrying the three failures reused the plan and the successful search, regenerated the analysis and report, and preserved the original run. Stopping during the retry wait prevented further calls. These checks leave live provider availability untested.

The [four-model comparison of native EBD with the baseline][test-pooled] estimated an EBD advantage of +2.0 percentage points (95% interval −0.3 to +4.2). The same 16 questions recur across models. This exploratory result leaves the overall advantage uncertain.

## 7. Reproducing the native checks

We used Windows x64, Node.js 22.15.0 and Vitest 5.0.3 with the existing lockfile-matched dependencies. Type checking passed. From the [engine checkout][test-engine], install dependencies with `npm ci` on a fresh machine, then run the following commands. The five workers belong to the test runner.

```sh
npm run typecheck
npm test -- --maxWorkers=5
node --import tsx src/cli/evaluate.ts
```

The last command replays the two reference cases. The earlier single-turn trials and Studio checks are archived separately from the native suite. To repeat the stop check, group the selected runs by `model` and `ebd_stop_kind`. Within each group, count positive values separately in `ebd_essential_questions_unanswered` and `ebd_necessary_goals_exhausted_or_disputed`. Count `ebd_answer_plan` when true.

[test-engine]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/tree/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f
[test-contract]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/core/strategy.ts#L37-L49
[test-essentials]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/ebd/environment.test.ts#L386-L486
[test-scope]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/ebd/environment.test.ts#L230-L253
[test-conflict]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/ebd/loop.test.ts#L148-L163
[test-same]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/ebd/loop.test.ts#L304-L312
[test-settle]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/ebd/loop.test.ts#L446-L462
[test-graph]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/tests/skeleton.test.ts#L72-L108
[test-failure]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/ebd/strategy.test.ts#L199-L209
[test-plan]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/ebd/answer-plan.test.ts#L81-L110
[test-timeout]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/ebd/answer-plan.test.ts#L163-L169
[test-cli]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/cli/research.ts
[test-ebd]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/ebd/options.ts#L18-L21
[test-base]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/baseline/index.ts#L47
[test-guard]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/tests/run-guardrails.test.ts
[test-cite]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/tests/citations.test.ts
[test-cases]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/evaluation/cases.ts
[test-state]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/strategies/ebd/goals.ts#L323-L349
[test-score]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine/blob/1e36265a9cf4561f4b222fdd7d8feb83a5c4a05f/src/evaluation/scorer.ts
[test-r7]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine-Evaluation/blob/de4321d6dac72fe350b7c42a84de7d6aee855be7/analysis/ebd_evolution.md
[test-r8]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine-Evaluation/blob/de4321d6dac72fe350b7c42a84de7d6aee855be7/analysis/round8/runs.csv
[test-r9]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine-Evaluation/blob/de4321d6dac72fe350b7c42a84de7d6aee855be7/analysis/round9/runs.csv
[test-r11]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine-Evaluation/blob/de4321d6dac72fe350b7c42a84de7d6aee855be7/analysis/round11/runs.csv
[test-q27l]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine-Evaluation/blob/de4321d6dac72fe350b7c42a84de7d6aee855be7/analysis/round8/runs.csv#L2
[test-q27h]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine-Evaluation/blob/de4321d6dac72fe350b7c42a84de7d6aee855be7/analysis/round8/runs.csv#L59
[test-pooled]: https://github.com/ZhuoQiuMcgill/DeepResearchEngine-Evaluation/blob/de4321d6dac72fe350b7c42a84de7d6aee855be7/analysis/round11/across_models.md
