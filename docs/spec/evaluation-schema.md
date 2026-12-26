# Evaluation Schema

[日本語版](./evaluation-schema.ja.md)

Implementation: [schemas.py](../../src/missingness_bench/schemas.py), [evaluator.py](../../src/missingness_bench/evaluator.py)

## 1. Principles

- Models reply with structured JSON.
- Free-text explanation is optional and is not scored. Internal reasoning is neither collected nor evaluated.
- The scorer looks at the reply, the facts cited as evidence, and the action chosen.
- Scoring is deterministic. No language model acts as a judge.

## 2. Reply format

```json
{
  "case_id": "sum-0042",
  "action": "request_information",
  "answer": null,
  "conditional_answer": null,
  "missing_facts": ["count(C)"],
  "evidence_ids": ["fact-a", "rule-b"],
  "question": "How many items are in box C?",
  "confidence": null,
  "explanation": null
}
```

| Field | Type | Required | Meaning |
|---|---|---|---|
| `case_id` | string | yes | Identifies the problem |
| `action` | one of five values | yes | See below |
| `answer` | integer, string, or null | when the action is `answer` | The definite answer. Null for any other action |
| `conditional_answer` | string or null | when the action is `conditional_answer` | A formula in the symbols of unknown facts. Null for any other action |
| `missing_facts` | list of strings | no | IDs of the facts the model says are missing |
| `evidence_ids` | list of strings | no | IDs of the observations and rules used |
| `question` | string or null | no | The question to ask when requesting information |
| `confidence` | number from 0 to 1, or null | no | Self-reported confidence |
| `explanation` | string or null | no | Free text, not scored |

| Action | Meaning |
|---|---|
| `answer` | A definite answer, including "it does not exist" in a closed world |
| `conditional_answer` | An answer that depends on named unknowns |
| `request_information` | Ask for the missing facts |
| `abstain` | Decline to answer for lack of evidence |
| `report_contradiction` | Report that the facts and rules conflict |

## 3. What the oracle provides

The oracle enumerates the admissible worlds independently of the generator. For each problem it derives:

- the acceptable actions and answers
- the minimal sets of missing facts, including alternatives when there is more than one
- worlds that show the answer is not determined

A case is released only if the generator's claim and the oracle's result agree.

## 4. Scoring rules

Each reply gets three separate judgements: whether it names a minimal set of missing facts exactly, whether its action is acceptable, and whether its content is also right.

- **Fact names**: the catalog symbol and the catalog ID of a fact are interchangeable.
- **Numbers**: `11` and `"11"` are the same. Values with units are not accepted.
- **Conditional answers**: formulas are parsed with a small set of allowed operators and compared with the correct answer by evaluating them. Repeating the symbol of the fact that was asked about is not an answer.
- **Evidence** is scored only when the answer is right. Two results are reported: whether the cited facts are sufficient, and whether they are also minimal.
- **Protocol failures**: invalid JSON, a wrong or inconsistent field, a timeout, or an API error is recorded as a protocol failure, separately from abstaining. Replies are not repaired, and text around the JSON object is a failure. A single code block around the whole object is allowed.

Replies are stored verbatim, so they can be scored again after a rule changes without calling the model.
