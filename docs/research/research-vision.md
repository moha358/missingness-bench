# When Does Recognizing a Gap Lead to Inquiry?

[日本語版](./research-vision.ja.md)

## Scope and purpose

Missingness Bench isolates a basic question in reasoning under incomplete information:

> Given a goal, can an AI identify the unknown facts that decide the conclusion, and change its next action accordingly?

It is published as general, domain-independent research so that others can verify and reuse the evaluation method across settings. Legal AI is one example of an application.

What follows is reasoning and proposed extensions beyond v0.1. None of it is a result or a committed plan.

## The same gap matters for one question and not for another

Suppose a fictional delivery record says "shipped April 1" and "arrival date unknown". Arrival cannot come before shipping, and no other rule limits the delivery time.

| Question | Reasonable response | Why |
|---|---|---|
| Was it shipped by April 2? | Yes | The shipping date settles it |
| Did it arrive by April 3? | Ask for the arrival date, or for proof of arrival by then | April 2 and April 5 are both possible |
| Did it arrive by March 31? | No | The shipping date and the rule exclude it |

For the third question the arrival date stays unknown, yet the question can be answered. **Listing unknown facts and judging which unknowns block a decision are two abilities that can be measured separately.**

The [matched variants](../spec/problem-families.md) mostly keep the question fixed and remove information. The proposal is to extend the opposite design, which fixes the observations and changes only the question. Neither "always ask when a field is blank" nor "always guess" handles all three questions. Reporting how often a model handles all three, along with accuracy on each, would narrow down the cause of failures.

The same structure appears in contract notice periods and proof of delivery, in dimensions and geometric constraints in computer-aided design, and in rival scientific hypotheses and further observations. Building problems with the same logic in different settings would make generality itself testable.

## From gap recognition to inquiry

A longer-term question is where, between recognizing a gap and starting to inquire, behavior breaks off. Each ability below should be tested separately. No order of acquisition is assumed.

| Question | Behavior to observe | Status |
|---|---|---|
| Can it recognize a gap? | Names the missing fact when conclusions diverge, and answers when the fact can be derived | v0.1 |
| Can it choose a useful question? | Among many blanks, asks first for the one that settles the answer | Partly in v0.1. Efficiency comes later |
| When does it stop searching? | Updates after each observation and stops when it has enough | Interactive evaluation |
| Can it keep an open question in mind? | After an unrelated task, links new information to an earlier unresolved matter | Extension with memory |
| What starts a search? | Acts to resolve a specific gap without instructions or direct reward | Long-term research question |

### Toward testing self-directed gap resolution

One design gives the same agent either an unresolved question in memory or one already resolved. After an unrelated task, the agent may read documents related to the original question, read unrelated ones at the same cost, or read nothing.

The comparison is whether related documents are chosen more often only while the question is open, and whether reading stops once it is resolved. Recency, display order, instructions, and cost would be held equal. A condition without access to the memory would also be included. These controls separate the effect from a preference for new material and from simply continuing an earlier instruction.

The design has a limit: the researcher supplies the first question. It can show search behavior that depends on an unresolved state, but not that the question arose by itself. A further challenge is whether a system can find a missing variable or a missing question from failed predictions or contradictions when no known field is blank.

## What the project should leave behind

1. **Experiments that can be repeated.** Publish how problems are generated, the rules that decide the answers, and concrete counterexamples, so that the evaluation itself can be checked.
2. **Failures that help improve systems.** For example, separate "the search came back empty, so the record does not exist" from "there was enough information, but the system did not answer".
3. **Conditions under which the hypothesis failed.** If a system names a gap correctly but does not go and get the information, that difference is itself an informative result.

Early results should be judged by which behaviors they separate under which conditions, compared with [related work](./related-work.md). Each experiment should be useful on its own.

See also the [research questions](./research-questions.md), [metrics](../spec/metrics.md), and [limitations](../planning/limitations.md).
