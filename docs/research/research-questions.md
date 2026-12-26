# Research Questions

[日本語版](./research-questions.ja.md)

> Can an AI recognize what it does not know, what is missing, and what it needs to find out?

Evaluations tend to ask whether a model can produce the right answer from the information given. In practice, information is rarely complete. This project separates the ability to fill gaps with plausible values from the ability to leave a gap as a gap, and evaluates the second on its own. The [research vision](./research-vision.md) describes the background.

## Questions for v0.1

1. Can a model tell whether the answer is determined, undetermined, or ruled out by a contradiction?
2. Can it keep "not observed" apart from "does not exist" in an explicitly closed world?
3. When the answer is not determined, can it name the facts that are missing without overreacting to irrelevant gaps?
4. Can it choose a suitable action: answer, answer conditionally, request information, abstain, or report a contradiction?
5. Do its replies stay the same when irrelevant information is removed, and change when required information is?

## Longer-term questions

- Can a system separate gaps in its knowledge, gaps in its observations, and matters the world itself has not settled?
- Can it discover that something is missing from the structure of what remains?
- Having noticed a gap, can it choose the most useful next observation?
- Without an external task or reward, can it notice gaps in its own knowledge and come to seek information?

Success on this benchmark is not evidence of intrinsic motivation, desire, or selfhood.

## Position

- The work should be useful both as independent research and for judging the reliability of AI at work.
- It is not tied to one language model or prompting method. RAG systems, agents, and other reasoners can be connected.
