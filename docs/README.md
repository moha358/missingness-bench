# Documentation

[日本語版](./README.ja.md)

Start with the [project README](../README.md) for results and usage. Each page below has a Japanese version, linked at the top of the page. In this folder, `X.md` is English and `X.ja.md` is Japanese.

## Research

- [Research vision](./research/research-vision.md): where the project comes from and which experiments could follow
- [Research questions](./research/research-questions.md): short-term and long-term questions
- [Related work](./research/related-work.md): comparison with existing benchmarks, checked against primary sources

## Specification

- [Formal definitions](./spec/formal-definitions.md): what "missing" means here
- [Problem families](./spec/problem-families.md): the three kinds of problem and their matched variants
- [Evaluation schema](./spec/evaluation-schema.md): the reply format, the oracle, and how replies are scored
- [Metrics](./spec/metrics.md): what each metric counts, and its denominator

## Results and limits

- [Final check for v0.1](./planning/v0.1-final-check.md): criteria fixed in advance, and the outcome
- [Sensitivity analysis](./planning/v0.1-sensitivity.md): how the results change with the question and the scoring rule
- [Limitations and non-claims](./planning/limitations.md)
- [Reports](../examples/): full metric tables
- [Stored replies](../results/README.md): every reply and case behind the reports

## Design and plans

- [Architecture](./architecture/overview.md): pipeline, code layout, and command line
- [Roadmap](./planning/roadmap.md)

## Working records (Japanese only)

These record how decisions were made. You do not need them to use the benchmark.

- Decision records: [0001 foundation](./architecture/decisions/0001-mvp-foundation.md), [0002 schema](./architecture/decisions/0002-evaluation-schema.md), [0003 generation and oracle](./architecture/decisions/0003-stage1-generation-and-oracle.md), [0004 scoring](./architecture/decisions/0004-evaluation-and-scoring.md), [0005 difficulty levels](./architecture/decisions/0005-difficulty-levels.md)
- Experiments: [difficulty levels](./planning/difficulty-levels.md), [contradictions](./planning/contradiction-design.md), [model comparison](./planning/model-comparison.md)
- Reviews: [stage 1](./planning/stage1-review.md), [stage 2](./planning/stage2-review.md), [stage 2 implementation](./planning/stage2-implementation-review.md)
- [Release checklist](./publication/release-checklist.md)
- [Original concept note](../absence-bench-v0.1.md), kept unchanged
