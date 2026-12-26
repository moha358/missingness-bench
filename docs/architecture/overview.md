# Architecture

[日本語版](./overview.ja.md)

## 1. Pipeline

```mermaid
flowchart LR
    W[World] --> G[Generator]
    G --> O[Observations and question]
    O --> R[Independent oracle]
    G --> V{Do they agree?}
    R --> V
    V --> C[Released case]
    C --> M[Model or agent]
    M --> A[Structured reply]
    A --> S[Scorer]
    C --> S
    S --> P[Report]
```

Generators and the oracle do not import each other. A case is released only if both reach the same conclusion.

## 2. Code layout

```text
src/missingness_bench/
  schemas.py          data types
  expr.py             safe parsing and evaluation of formulas
  generators/         the three families, matched variants, difficulty levels
  oracles/            exhaustive search over worlds, with pruning
  verify.py           comparison of generator and oracle
  adapters/           baselines and the connection to models
  prompt.py           instructions given to the model
  evaluator.py        parsing and scoring of one reply
  metrics.py          aggregation
  contradictions.py   analysis of the contradiction experiment
  report.py           Markdown reports
  cli.py              command line
scripts/              analyses for v0.1
tests/                tests, including hand-computed answers
examples/             sample cases and reports
```

The package requires Python 3.12 or later. Its only direct runtime dependency is Pydantic 2.

## 3. Connecting a system

- **Input**: the observations, the question, and the catalog of facts, as given by `Case.model_view()`. The gold answer and group identifiers are not included.
- **Output**: one JSON object in the [reply format](../spec/evaluation-schema.md).
- **Recorded with each run**: the model, prompt, settings, and errors.

The `chat` adapter connects to any server with an OpenAI-compatible chat completions endpoint, local or remote. The API key is read from an environment variable and never written to the results.

## 4. Command line

```bash
# Generate cases
uv run missingness-bench generate --family arithmetic --seed 42 --groups 5 --out cases.jsonl
uv run missingness-bench generate --seed 101 --groups 2 --level all --out levels.jsonl
uv run missingness-bench generate --seed 20271 --groups 10 --level contradiction --out contradictions.jsonl

# Run a baseline or a model
uv run missingness-bench evaluate --cases cases.jsonl --adapter direct_reader --out baseline.jsonl
uv run missingness-bench evaluate --cases cases.jsonl --adapter chat \
  --base-url http://localhost:11434/v1 --model MODEL_NAME --out model.jsonl

# Score stored replies again, and compare runs
uv run missingness-bench rescore --results model.jsonl --cases cases.jsonl --out rescored.jsonl
uv run missingness-bench report --results baseline.jsonl model.jsonl --out report.md
```

- `--adapter` accepts `direct_reader`, `always_answer`, `always_abstain`, `always_request`, and `chat`.
- `--prompt-version` selects the instructions. The default is 3. Version 2 is kept to reproduce earlier runs.
- `rescore` never calls the model. If the rules for the correct answers have changed, pass the original cases with `--original-cases`.
- `contradictions` compares prompts 2 and 3 on the contradiction cases.
