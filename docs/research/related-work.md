# Related Work

[日本語版](./related-work.ja.md)

Last checked: 2026-12-27. This is a targeted survey, not a systematic review.

## Summary

The individual ideas behind Missingness Bench are not new. Earlier work covers questions with a missing variable, matched pairs of flawed and answerable requests, conditional answers, and contradictory requests. The project's contribution is a combination:

- problems generated from explicit world models, with answers derived by an independent oracle that enumerates every admissible world
- scoring without a language model as judge
- separate results for missing facts, action, conditional formula, evidence, closed-world absence, and contradiction
- matched variants of the same problem, including gaps that can be derived and gaps that do not matter

Among the works below we did not find one that combines all four. That is a statement about this list, not a claim of priority.

## Closest work

| Work | What it measures | Scoring | Main differences here |
|---|---|---|---|
| [QuestBench](https://arxiv.org/abs/2503.22674) (NeurIPS 2025) | Formalizes problems as constraint satisfaction with one missing variable. The model picks the question that would settle the answer, in logic, planning, and grade-school math | Multiple choice, by accuracy. A separate test measures F1 for saying "not sure" | Covers several facts missing at once, contradictions, and closed-world absence. Missing facts are written out, though from a supplied catalog |
| [CLARPAIR](https://openreview.net/forum?id=lIRrpA0PxP) (submitted to ICLR 2027, under review when checked) | 162 pairs of a defective request and a twin that differs only in the missing piece, across five defect types including contradiction. Scores answering, asking, and declining together | Behavior labels from language models, with audits by the authors | Problems are synthetic and formal, and labels come from an oracle. The requests here are far less natural |
| [Ask, Condition or Abstain](https://arxiv.org/abs/2608.16554) (EMNLP 2026) | Trains models to ask, answer conditionally, or abstain when a premise is missing. Introduces the 274-item Missing-Premise Benchmark | GPT-5 assigns one of five behaviors. Human labels agreed on about 98% and 95% of two samples | Conditional formulas are checked for equivalence, and contradictions and closed worlds are scored separately. No training method is offered here |
| [AbstentionBench](https://arxiv.org/abs/2506.09038) | When models should not answer, across 20 datasets: unknown answers, missing context, false premises, subjective questions, and outdated information | A Llama 3.1 8B judge, 88% accurate on a hand-labeled sample. Reports recall, precision, and F1 | Much narrower in topic. Separates what is missing and which action fits, beyond abstaining |
| [AskBench](https://arxiv.org/abs/2602.11199) | Multi-turn clarification for missing information and false premises | A judge loop that also simulates the user | Single turn only |
| [AbsenceBench](https://arxiv.org/abs/2506.11440) | Finding the pieces deliberately removed from a document, given both the original and the edited text. Poetry, number sequences, and GitHub pull requests | F1 over the removed pieces | A different task: here the model never sees the complete version |

**On the name.** This project was first called "Absence Bench". It was renamed to avoid confusion with AbsenceBench, and the two are unrelated.

## What earlier results suggest

- **Solving a complete problem does not imply knowing what to ask.** QuestBench reports this for fully specified and underspecified versions of the same problems.
- **Contradictions tend to be resolved silently.** CLARPAIR reports appropriate handling of contradictory requests as low as 17%. Missed contradictions were also the largest gap between the two models in [v0.1](../planning/v0.1-final-check.md).
- **The scoring rule can change the conclusion.** CLARPAIR reports that useful conditional answers were counted as guesses under a coarser rubric. Our [sensitivity analysis](../planning/v0.1-sensitivity.md) found a similar effect for missing facts.
- **Reasoning models do not necessarily abstain better.** AbstentionBench reports that reasoning fine-tuning lowered abstention by 24% on average.

## Licenses

Missingness Bench contains no data or code from these projects. The licenses matter only if you combine them.

| Project | Code | Data |
|---|---|---|
| QuestBench | Apache-2.0 | CC BY 4.0. It builds on sources with their own licenses, such as GSM-Plus (CC BY-SA 4.0) |
| AbstentionBench | CC BY-NC 4.0 | Third-party datasets keep their own licenses |
| AbsenceBench | No license found on the repository page | No license found on the dataset page |
| CLARPAIR, Missing-Premise Benchmark, AskBench | Not checked | Not checked |

## How this was checked

- **QuestBench, AbstentionBench, Ask, Condition or Abstain**: the abstract and the passages on scoring in the paper, plus the repositories of the first two.
- **AbsenceBench**: the abstract, repository, and dataset page.
- **AskBench**: the abstract only.
- **CLARPAIR**: the abstract and public reviews, read on a [third-party page](https://acceptodds.com/papers/iclr2027-27868). OpenReview blocked automated access to the paper, so its details still need to be checked against the full text.

Other related areas, which we did not recheck for this version, include clarification of ambiguous requests (CLAMBER), clarification in coding tasks (ClarifyCodeBench), factuality (TruthfulQA, SimpleQA), and calibration and selective prediction.
