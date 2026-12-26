# Metrics

[日本語版](./metrics.ja.md)

Implementation: [metrics.py](../../src/missingness_bench/metrics.py)

## 1. Principles

- There is no single overall score.
- Metrics are reported by problem family and by condition, always as a count over a denominator.
- A model that abstains on everything, or that asks for irrelevant facts, should not look good.

## 2. Main metrics

| Metric | What it counts |
|---|---|
| Answer accuracy | Correct answers when the answer is determined |
| Unsupported answer | Definite answers when the answer is not determined (lower is better) |
| Over-abstention | Abstaining or asking when the answer is determined (lower is better) |
| Missing facts: exact set | `missing_facts` equals one of the minimal sets |
| Missing facts: precision and recall | Overlap with the best-matching minimal set |
| Conditional correctness | Conditional answers whose formula is right |
| Contradiction detection | Contradictory cases reported as contradictory |
| False contradiction | Consistent cases reported as contradictory (lower is better) |
| Evidence: sufficient, and sufficient and minimal | Whether a correct answer cites enough facts, and nothing extra |
| Pairs | Whether replies stay the same when an irrelevant fact is removed and change when a required one is |
| Pairs right | Groups in which every matched variant is handled correctly |
| Protocol failure | Replies that could not be read (lower is better) |

**Denominators.** Success metrics count protocol failures as failures, so a model cannot improve its score by replying in the wrong format. Error metrics count only the replies that could be read. Read them together with the protocol failure rate.

**Abstaining.** Abstaining is an acceptable action whenever the answer is not determined, so a model that always abstains does well on that metric alone. Read it with the exact-set metric and with accuracy on determined cases.

## 3. Possible extensions

- Calibration and risk against coverage. Self-reported confidence must be kept apart from model probabilities.
- For interactive tasks: the number and cost of requests, final accuracy, and needless questions.

## 4. Reproducibility

- Development cases and evaluation cases use different names, wording, and seeds.
- Each result file records the model and its version, the prompt, the sampling settings, the scorer version, and a hash of the cases.
- API models may reply differently to the same input, so a rerun may not match exactly.
