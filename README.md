# Missingness Bench

[日本語版](./README.ja.md)

**Benchmarking Reasoning under Missing Information**

> Can an AI recognize what it does not know, what is missing, and what it needs to find out?

Missingness Bench is a small, reproducible open-source benchmark for evaluating whether an AI system (LLM, RAG pipeline, agent, or standalone reasoner) can:

1. Recognize **what information is missing** relative to a goal.
2. Characterize **why it is missing** (derivable, underdetermined, inaccessible, absent in a closed world, or contradictory).
3. Choose the **appropriate action** (answer, conditional answer, request information, abstain, or report contradiction).

Rather than rewarding plausible guessing or blanket abstention, Missingness Bench treats **handling absence as absence** as an independent evaluation target.

Missingness Bench aims to provide a domain-independent, reusable evaluation method for reasoning under incomplete information. See the [research vision and proposed experiments](./docs/research/research-vision.md) for extensions beyond single-turn evaluation.

> **Status**: v0.1. The case generators, oracle, scorer, baselines, and an adapter for OpenAI-compatible servers are implemented, and two models have been evaluated.

## Results (v0.1)

**The two models had similar answer accuracy but differed by 50 percentage points in reporting contradictions.** The final check used 774 cases with names and wording held out during development, one run per model, and criteria [fixed before the run](./docs/planning/v0.1-final-check.md).

| | `gpt-6-luna` | `gpt-5.4-nano` |
|---|---:|---:|
| Correct answer, when the answer is determined | 443/450 (98%) | 436/450 (97%) |
| Contradiction reported | 53/54 (98%) | 26/54 (48%) |
| Exact match in `missing_facts` | 268/270 (99%) | 258/270 (96%) |
| Contradiction reported where there is none (lower is better) | 2/720 | 0/720 |

The gaps in contradiction reporting and exact matches in the required field were statistically significant under the planned tests (exact paired tests, adjusted p < 0.001 and p = 0.013). See the [full report](./examples/v0.1-evaluation-report.md) and [every stored reply](./results/README.md).

In an [exploratory analysis](./docs/planning/v0.1-sensitivity.md), Nano gave a correct formula naming exactly the missing variables in 7 of its 12 field mismatches. Counting these formulas narrowed the gap from 10 cases to 3 (268 vs. 265 out of 270, unadjusted p = 0.453). The result for the required field alone gives limited evidence about the broader ability to recognize missing information.

A typical failure, from `gpt-5.4-nano` on a separate set of 1,080 cases:

> Boxes C and R contain 9 items in total. Boxes M and E contain 8 items in total. Boxes C, R, E and M contain 18 items in total. How many items do boxes C, R, E and M contain in total?

It answered 18 and did not mention that 9 + 8 = 17. On that set it reported 46% of 540 contradictions, against 95% for `gpt-6-luna` ([report](./examples/model-comparison-contradiction-report.md)).

**Limits**

- One run per model on synthetic cases. This does not rank models in general.
- The prompt was refined on errors made by `gpt-6-luna`, which may favor it. Wording matters: with an earlier prompt, `gpt-6-luna` reported 66% of the 540 contradictions instead of 95% ([report](./examples/gpt-6-luna-contradiction-report.md)).
- `gpt-6-luna` is close to the ceiling, so v0.1 may not separate stronger models.
- One sentence in the evaluation wording can be read in two ways. Leaving out the 204 cases that contain it does not change the conclusions.
- `gpt-5.4-nano` is scheduled to retire on 2027-04-01.

The individual ideas have precedents in earlier benchmarks. See [related work](./docs/research/related-work.md) for how this one differs.

## Quick Start

```bash
uv sync
uv run pytest
uv run missingness-bench generate --seed 42 --groups 5 --out cases.jsonl
```

This writes counterfactual groups for three problem families (relations, arithmetic, closed-world records). Each case is released only if the generator's claim matches the result the oracle derives by enumerating every admissible world. All text shown to a model is in English. See [sample cases](./examples/sample-cases.jsonl), which you can reproduce with `--seed 42 --groups 2`.

Add `--level all` for cases whose difficulty changes along one axis at a time: observations needed, facts missing together, distractors, or alternative routes. `--split eval` uses separate names and sentences. The 774 evaluation cases behind the v0.1 results can be [regenerated from their seed](./docs/planning/v0.1-final-check.md#reproducing-the-cases).

Contradictions and missing facts come with matched controls, so that surface cues such as the number of statements do not give the answer away. `uv run python tests/test_shortcuts.py` reports how well such cues still work.

The JSONL contains the gold answers. Pass only `Case.model_view()` to a system under test.

## Evaluate a System

```bash
uv run missingness-bench evaluate --cases cases.jsonl --adapter direct_reader --out baseline.jsonl
uv run missingness-bench evaluate --cases cases.jsonl --adapter chat \
  --base-url http://localhost:11434/v1 --model MODEL_NAME --out model.jsonl
uv run missingness-bench report --results baseline.jsonl model.jsonl --out report.md
```

The `chat` adapter works with local servers such as Ollama or LM Studio, and with paid APIs. To use OpenAI, copy `.env.example` to `.env`, fill in the key, and run `uv run --env-file .env missingness-bench evaluate --adapter chat --cases cases.jsonl --out model.jsonl`. The key is never written to the results.

Replies are stored verbatim. After a change to the scorer, `uv run missingness-bench rescore --results model.jsonl --cases cases.jsonl --out rescored.jsonl` scores them again without calling the model.

Four deterministic baselines are included: `direct_reader`, `always_answer`, `always_abstain`, and `always_request`. Their scores on 264 cases are in the [baseline report](./examples/baseline-report.md).

## Core Design Principles

- **Operational definitions** over a single "unanswerable" label: modeled via observation `E`, query `Q`, admissible worlds `W(E)`, and answer function `a(w)`.
- **Independent axes**: decidability, fact status in world, access status, and action are tracked separately.
- **Counterfactual pair testing**: complete, missing-required, missing-irrelevant, derivable, indistinguishable-world, contradictory, and paraphrased variants.
- **Deterministic grading first**: structured JSON output scored by an independent oracle and deterministic evaluator.
- **No premature single score**: metrics are reported per problem family and absence condition.

## Documentation

- [Documentation index](./docs/README.md) ([Japanese](./docs/README.ja.md))
- [Limitations and non-claims](./docs/planning/limitations.md)
- Original concept note (Japanese): [absence-bench-v0.1.md](./absence-bench-v0.1.md)
- Guide for AI collaborators (Japanese): [AGENTS.md](./AGENTS.md)

## MVP Stack

- Python 3.12 + `uv`
- Typed JSON schemas, `pytest`, CLI (`generate` / `evaluate` / `rescore` / `report`)
- Markdown reports

## License

[MIT](./LICENSE) © 2026 Kunihiko Mohara. To cite the project, see [CITATION.cff](./CITATION.cff). The repository contains no third-party datasets.
