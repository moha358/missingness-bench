# Problem Families and Matched Variants

[日本語版](./problem-families.ja.md)

The benchmark defines how problems are generated, not a fixed list of questions. For each problem the generator fixes the complete world, what is observed, the question, the answer, what is missing, and a counterexample world.

## 1. The three families

### Relations
People, objects, attributes, ownership, and location. Names are invented, so outside knowledge does not help.

### Arithmetic
Quantities linked by explicit rules. These problems test whether a missing input actually affects the result.

Example: box A holds 3 items, and box B holds twice as many as box A. The number in box C is not given. Every box holds a whole number of items, zero or more.

| Question | Expected response |
|---|---|
| How many items are in box B? | 6. Box C is irrelevant |
| How many are in A and B together? | 9 |
| How many are in all the boxes? | `9 + C`. The exact total needs the number in C |
| Is box C empty? | Unknown. "Not given" does not mean zero |
| If all the boxes hold 12 in total, how many are in C? | 3. It is not stated, but it can be derived |

A world where C holds 0 and a world where C holds 5 fit the same observations but give different totals. That pair is the evidence that the answer is not determined.

### Records
Ledgers, lists, and event logs. Each problem states whether the record is complete (a closed world) or only an excerpt.

## 2. Matched variants

Each group varies one condition of the same problem:

1. all information present
2. one required fact removed
3. an irrelevant fact removed
4. the removed fact made derivable from other facts
5. two worlds with the same observations and different answers, as evidence that the answer is not determined
6. a contradictory statement added
7. wording and order changed, meaning kept

Further controls stop a model from scoring well through surface cues such as the number of statements: a changed value, an added statement that is consistent, a different question, and a different missing fact.

Problems can also be generated at several difficulty levels. Each level changes one axis: observations needed, facts missing together, distractors, or alternative routes to the answer.

### Rules for the variants

- The same observations never have different expected answers.
- Group identifiers stay on the evaluation side and are never shown to the model.
- Asking for irrelevant information, or abstaining on everything, does not score well.

## 3. Possible extensions

Reasoning over time, documents in retrieval-augmented generation (RAG), space, causal graphs, probabilistic observations, and multi-step agents.
