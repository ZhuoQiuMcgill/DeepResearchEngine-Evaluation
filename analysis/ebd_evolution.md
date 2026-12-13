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
