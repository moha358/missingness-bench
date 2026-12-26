# AGENTS.md — guide for contributors and coding agents

## What this project is
**Missingness Bench** (`missingness-bench`) is a small, reproducible benchmark for evaluating whether an AI system can recognize what information is missing relative to a goal, characterize why it is missing (`complete`, `derivable`, `underdetermined`, `inaccessible`, `absent` in a closed world, or `contradictory`), and choose the appropriate action (`answer`, `conditional_answer`, `request_information`, `abstain`, or `report_contradiction`).

Read [README.md](README.md), [docs/README.md](docs/README.md), and [docs/architecture/decisions/](docs/architecture/decisions/) first.

## Environment
`uv sync`, then `uv run pytest` (all tests) and `uv run python tests/test_shortcuts.py` (surface-cue check). Requires Python 3.12+.

## Architectural invariants
- **Independent oracle.** Problem generators (`src/missingness_bench/generators/`) and the exhaustive-enumeration oracle (`src/missingness_bench/oracles/`) must remain independent. A case is released only when both agree (`src/missingness_bench/verify.py`).
- **Deterministic grading first.** Primary metrics are computed from structured JSON replies by the oracle and deterministic scorer (`src/missingness_bench/evaluator.py`), without relying on an LLM judge.
- **No gold leakage.** Systems under test receive only `Case.model_view()`; never pass gold answers or counterfactual group identifiers to an adapter.
- **Matched controls.** Missing-fact and contradiction variants include matched controls so surface cues do not give the answer away.

## Rules
- Decisions that change schemas, oracle or scoring rules, or benchmark structure require an ADR in `docs/architecture/decisions/`.
- All cases and test fixtures must be synthetic and self-made. Never commit API keys, `.env` files, customer data, or third-party datasets.
- Do not overstate: see [docs/planning/limitations.md](docs/planning/limitations.md). Scores on synthetic cases do not establish general model rankings or claims about intrinsic motivation or agency.
- Keep changes scoped to the task; avoid speculative abstractions or unrelated refactoring.
- Public documentation is maintained in English (`X.md`) paired with its Japanese counterpart (`X.ja.md`). ADRs and historical working records under `docs/` may remain in Japanese.
