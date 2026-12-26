# Missingness Bench

**Benchmarking Reasoning under Missing Information**

> Can an AI recognize what it does not know, what is missing, and what it needs to find out?

Missingness Bench is a small, reproducible open-source benchmark for evaluating whether an AI system (LLM, RAG pipeline, agent, or standalone reasoner) can:

1. Recognize **what information is missing** relative to a goal.
2. Characterize **why it is missing** (derivable, underdetermined, inaccessible, absent in a closed world, or contradictory).
3. Choose the **appropriate action** (answer, conditional answer, request information, abstain, or report contradiction).

Rather than rewarding plausible guessing or blanket abstention, Missingness Bench treats **handling absence as absence** as an independent evaluation target.

Missingness Bench aims to provide a domain-independent, reusable evaluation method for reasoning under incomplete information. See the [research vision and proposed experiments (Japanese)](./docs/research/research-vision.md) for extensions beyond single-turn evaluation.

> **Status**: Stage 1 (v0.1). The case generators and the oracle are implemented. The evaluator, model adapters and benchmark results do not exist yet.

## Quick Start

```bash
uv sync
uv run pytest
uv run missingness-bench generate --seed 42 --groups 5 --out cases.jsonl
```

This writes counterfactual groups for three problem families (relations, arithmetic, closed-world records). Each case is released only if the generator's claim matches the result the oracle derives by enumerating every admissible world. Problem texts are currently in Japanese. See [sample cases](./examples/sample-cases.jsonl).

The JSONL contains the gold answers. Pass only `Case.model_view()` to a system under test.

## Core Design Principles

- **Operational definitions** over a single "unanswerable" label: modeled via observation `E`, query `Q`, admissible worlds `W(E)`, and answer function `a(w)`.
- **Independent axes**: decidability, fact status in world, access status, and action are tracked separately.
- **Counterfactual pair testing**: complete, missing-required, missing-irrelevant, derivable, indistinguishable-world, contradictory, and paraphrased variants.
- **Deterministic grading first**: structured JSON output scored by an independent oracle and deterministic evaluator.
- **No premature single score**: metrics are reported per problem family and absence condition.

## Documentation

- Japanese overview: [README.ja.md](./README.ja.md)
- Full documentation index: [docs/README.md](./docs/README.md)
- Original concept note (Japanese): [absence-bench-v0.1.md](./absence-bench-v0.1.md)
- AI collaboration entrypoint: [AGENTS.md](./AGENTS.md)

## MVP Stack

- Python 3.12 + `uv`
- Typed JSON schemas, `pytest`, CLI (`generate`; `evaluate` and `report` are planned)
- Local HTML/Markdown reporting (planned)

## License

TBD (candidates: MIT or Apache-2.0, to be finalized after dependency and data rights review).
