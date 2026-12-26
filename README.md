# Missingness Bench

**Benchmarking Reasoning under Missing Information**

> Can an AI recognize what it does not know, what is missing, and what it needs to find out?

Missingness Bench is a small, reproducible open-source benchmark for evaluating whether an AI system (LLM, RAG pipeline, agent, or standalone reasoner) can:

1. Recognize **what information is missing** relative to a goal.
2. Characterize **why it is missing** (derivable, underdetermined, inaccessible, absent in a closed world, or contradictory).
3. Choose the **appropriate action** (answer, conditional answer, request information, abstain, or report contradiction).

Rather than rewarding plausible guessing or blanket abstention, Missingness Bench treats **handling absence as absence** as an independent evaluation target.

Missingness Bench aims to provide a domain-independent, reusable evaluation method for reasoning under incomplete information. See the [research vision and proposed experiments (Japanese)](./docs/research/research-vision.md) for extensions beyond single-turn evaluation.

> **Status**: Stage 2 (v0.1). The case generators, oracle, scorer, baselines, and an adapter for OpenAI-compatible servers are implemented. One model has been run in a [pilot](./examples/gpt-6-luna-prompt2-report.md). It identified every missing fact even in the [harder cases](./examples/gpt-6-luna-levels-report.md), but overlooked contradictions. In a [follow-up experiment](./examples/gpt-6-luna-contradiction-report.md) it reported 66% of 540 contradictions, and 95% once the prompt said that reporting them takes priority. The cases do not yet separate strong models on missing information.

## Quick Start

```bash
uv sync
uv run pytest
uv run missingness-bench generate --seed 42 --groups 5 --out cases.jsonl
```

This writes counterfactual groups for three problem families (relations, arithmetic, closed-world records). Each case is released only if the generator's claim matches the result the oracle derives by enumerating every admissible world. All text shown to a model is in English. See [sample cases](./examples/sample-cases.jsonl), which you can reproduce with `--seed 42 --groups 2`.

Add `--level all` for cases whose difficulty changes along one axis at a time: observations needed, facts missing together, distractors, or alternative routes. `--split eval` uses separate names and sentences.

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

- Japanese overview: [README.ja.md](./README.ja.md)
- Full documentation index: [docs/README.md](./docs/README.md)
- Original concept note (Japanese): [absence-bench-v0.1.md](./absence-bench-v0.1.md)
- AI collaboration entrypoint: [AGENTS.md](./AGENTS.md)

## MVP Stack

- Python 3.12 + `uv`
- Typed JSON schemas, `pytest`, CLI (`generate` / `evaluate` / `rescore` / `report`)
- Markdown reports

## License

TBD (candidates: MIT or Apache-2.0, to be finalized after dependency and data rights review).
