# Limitations and Non-Claims

[日本語版](./limitations.ja.md)

## 1. Scope of the definitions

"Determined", "undetermined", "absent", and "contradictory" refer to an explicit world model inside the benchmark. They do not prove that anything is absent from the real world.

## 2. Reading the results

- v0.1 covers two models with one run each on small synthetic sets. It does not rank models in general, and variation between runs was not measured.
- The prompt was refined on errors made by `gpt-6-luna`, which may favor it.
- Wording may affect the results. Both models handled all 18 closed-world cases in the development wording, but only 14 and 8 of 18 in the evaluation wording. Names and seeds changed as well, so the cause is not isolated.
- One evaluation sentence can be read in two ways. The planned conclusions hold without the cases that contain it ([details](./v0.1-final-check.md#noticed-after-seeing-the-results-exploratory)).
- The metric for missing facts depends on where the model writes them ([sensitivity analysis](./v0.1-sensitivity.md)).
- `gpt-6-luna` scored near the ceiling, so v0.1 may not separate stronger models.
- API models may reply differently to the same input.

## 3. What we do not claim

- **Novelty of the individual parts.** Matched pairs, missing variables, conditional answers, and contradictions all appear in [earlier work](../research/related-work.md).
- **Desire, motivation, or selfhood.** Doing well on this benchmark shows none of these.

## 4. Out of scope

- Collecting or scoring a model's internal reasoning.
- Using a language model as the judge for the main metrics.
- Distributing customer data, confidential data, or API keys.
