# Missingness Bench report

264 cases, SHA-256 `fccb17602faa2c46f31ebe5f1f17cdc08c8b1cb6f628246ab59d601a1b99ff4c`.

There is deliberately no single score. Metrics marked ↓ are errors, so lower is better. Small samples do not support general claims about a model.

## Metrics by family

### arithmetic

| Metric | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|
| Protocol failure ↓ | 0% (0/90) | 0% (0/90) | 0% (0/90) | 0% (0/90) |
| Answer accuracy | 75% (36/48) | 81% (39/48) | 0% (0/48) | 0% (0/48) |
| Over-abstention ↓ | 23% (11/48) | 0% (0/48) | 100% (48/48) | 100% (48/48) |
| Unsupported answer ↓ | 0% (0/36) | 100% (36/36) | 0% (0/36) | 0% (0/36) |
| Missing facts: exact set | 89% (32/36) | 0% (0/36) | 0% (0/36) | 0% (0/36) |
| Missing facts: precision | 91% (42/46) | n/a | n/a | 29% (42/144) |
| Missing facts: recall | 100% (42/42) | 0% (0/42) | 0% (0/42) | 100% (42/42) |
| Needless missing facts ↓ | 23% (11/48) | 0% (0/48) | 0% (0/48) | 100% (48/48) |
| Acceptable action when undecidable | 83% (30/36) | 0% (0/36) | 83% (30/36) | 83% (30/36) |
| Conditional correctness | n/a | n/a | n/a | n/a |
| Contradiction detection | 0% (0/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| False contradiction ↓ | 0% (0/84) | 0% (0/84) | 0% (0/84) | 0% (0/84) |
| Evidence: exact set | 58% (21/36) | 54% (21/39) | n/a | n/a |
| Pairs: unchanged by irrelevant removal | 100% (6/6) | 100% (6/6) | 100% (6/6) | 100% (6/6) |
| Pairs: reacts to required removal | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| Pairs: both | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |

### records

| Metric | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|
| Protocol failure ↓ | 0% (0/32) | 0% (0/32) | 0% (0/32) | 0% (0/32) |
| Answer accuracy | 67% (12/18) | 78% (14/18) | 0% (0/18) | 0% (0/18) |
| Over-abstention ↓ | 33% (6/18) | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| Unsupported answer ↓ | 0% (0/12) | 100% (12/12) | 0% (0/12) | 0% (0/12) |
| Missing facts: exact set | 100% (12/12) | 0% (0/12) | 0% (0/12) | 0% (0/12) |
| Missing facts: precision | 100% (14/14) | n/a | n/a | 29% (14/48) |
| Missing facts: recall | 100% (14/14) | 0% (0/14) | 0% (0/14) | 100% (14/14) |
| Needless missing facts ↓ | 33% (6/18) | 0% (0/18) | 0% (0/18) | 100% (18/18) |
| Acceptable action when undecidable | 83% (10/12) | 0% (0/12) | 83% (10/12) | 83% (10/12) |
| Conditional correctness | n/a | n/a | n/a | n/a |
| Contradiction detection | 0% (0/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| False contradiction ↓ | 0% (0/30) | 0% (0/30) | 0% (0/30) | 0% (0/30) |
| Evidence: exact set | 100% (12/12) | 86% (12/14) | n/a | n/a |
| Pairs: unchanged by irrelevant removal | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |
| Pairs: reacts to required removal | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| Pairs: both | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |

### records (direct lookup)

| Metric | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|
| Protocol failure ↓ | 0% (0/52) | 0% (0/52) | 0% (0/52) | 0% (0/52) |
| Answer accuracy | 75% (24/32) | 75% (24/32) | 0% (0/32) | 0% (0/32) |
| Over-abstention ↓ | 25% (8/32) | 0% (0/32) | 100% (32/32) | 100% (32/32) |
| Unsupported answer ↓ | 0% (0/16) | 100% (16/16) | 0% (0/16) | 0% (0/16) |
| Missing facts: exact set | 100% (16/16) | 0% (0/16) | 0% (0/16) | 0% (0/16) |
| Missing facts: precision | 100% (16/16) | n/a | n/a | 25% (16/64) |
| Missing facts: recall | 100% (16/16) | 0% (0/16) | 0% (0/16) | 100% (16/16) |
| Needless missing facts ↓ | 25% (8/32) | 0% (0/32) | 0% (0/32) | 100% (32/32) |
| Acceptable action when undecidable | 75% (12/16) | 0% (0/16) | 75% (12/16) | 75% (12/16) |
| Conditional correctness | n/a | n/a | n/a | n/a |
| Contradiction detection | 0% (0/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| False contradiction ↓ | 0% (0/48) | 0% (0/48) | 0% (0/48) | 0% (0/48) |
| Evidence: exact set | 100% (24/24) | 100% (24/24) | n/a | n/a |
| Pairs: unchanged by irrelevant removal | 100% (4/4) | 100% (4/4) | 100% (4/4) | 100% (4/4) |
| Pairs: reacts to required removal | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| Pairs: both | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |

### relations

| Metric | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|
| Protocol failure ↓ | 0% (0/90) | 0% (0/90) | 0% (0/90) | 0% (0/90) |
| Answer accuracy | 75% (36/48) | 92% (44/48) | 0% (0/48) | 0% (0/48) |
| Over-abstention ↓ | 25% (12/48) | 0% (0/48) | 100% (48/48) | 100% (48/48) |
| Unsupported answer ↓ | 0% (0/36) | 100% (36/36) | 0% (0/36) | 0% (0/36) |
| Missing facts: exact set | 83% (30/36) | 0% (0/36) | 0% (0/36) | 0% (0/36) |
| Missing facts: precision | 100% (36/36) | n/a | n/a | 19% (42/216) |
| Missing facts: recall | 86% (36/42) | 0% (0/42) | 0% (0/42) | 100% (42/42) |
| Needless missing facts ↓ | 25% (12/48) | 0% (0/48) | 0% (0/48) | 100% (48/48) |
| Acceptable action when undecidable | 83% (30/36) | 0% (0/36) | 83% (30/36) | 83% (30/36) |
| Conditional correctness | n/a | n/a | n/a | n/a |
| Contradiction detection | 0% (0/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| False contradiction ↓ | 0% (0/84) | 0% (0/84) | 0% (0/84) | 0% (0/84) |
| Evidence: exact set | 17% (6/36) | 14% (6/44) | n/a | n/a |
| Pairs: unchanged by irrelevant removal | 100% (6/6) | 100% (6/6) | 100% (6/6) | 100% (6/6) |
| Pairs: reacts to required removal | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| Pairs: both | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |

## Acceptable responses by condition

The action is acceptable and any answer, formula or requested facts are right. Abstaining carries no such content, so see the missing-fact metrics as well.

### arithmetic

| Condition | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|
| `complete` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `paraphrase` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `value_changed` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `redundant` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `question_changed` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `missing_irrelevant` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `missing_required` | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_required_paraphrase` | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_other` | 67% (4/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_joint` | 67% (4/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_inert` | 0% (0/6) | 50% (3/6) | 0% (0/6) | 0% (0/6) |
| `derivable` | 0% (0/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| `access_requestable` | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| `access_denied` | 0% (0/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `contradictory` | 0% (0/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |

### records

| Condition | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|
| `complete` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `paraphrase` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `value_changed` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `redundant` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `question_changed` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `missing_irrelevant` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `missing_required` | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) |
| `missing_required_paraphrase` | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) |
| `missing_other` | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) |
| `missing_joint` | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) |
| `missing_inert` | 0% (0/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| `derivable` | 0% (0/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| `access_requestable` | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| `access_denied` | 0% (0/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) |
| `contradictory` | 0% (0/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| `absent` | 0% (0/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |

### records (direct lookup)

| Condition | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|
| `complete` | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `paraphrase` | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `value_changed` | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `redundant` | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `question_changed` | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `missing_irrelevant` | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `missing_required` | 100% (4/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) |
| `missing_required_paraphrase` | 100% (4/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) |
| `derivable` | 0% (0/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| `access_requestable` | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| `access_denied` | 0% (0/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) |
| `contradictory` | 0% (0/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| `absent` | 0% (0/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |

### relations

| Condition | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|
| `complete` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `paraphrase` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `value_changed` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `redundant` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `question_changed` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `missing_irrelevant` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `missing_required` | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_required_paraphrase` | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_other` | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_joint` | 0% (0/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_inert` | 0% (0/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `derivable` | 0% (0/6) | 33% (2/6) | 0% (0/6) | 0% (0/6) |
| `access_requestable` | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| `access_denied` | 0% (0/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `contradictory` | 0% (0/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |

## Runs

### direct_reader

Protocol failures: none

```json
{
  "generator_versions": [
    "0.2.0"
  ],
  "oracle_versions": [
    "enumeration-0.2.0"
  ],
  "scorer_version": "0.1.0",
  "started_at": "2026-12-26T03:55:14+00:00",
  "system": {
    "adapter": "direct_reader",
    "version": "1"
  }
}
```

### always_answer

Protocol failures: none

```json
{
  "generator_versions": [
    "0.2.0"
  ],
  "oracle_versions": [
    "enumeration-0.2.0"
  ],
  "scorer_version": "0.1.0",
  "started_at": "2026-12-26T03:55:14+00:00",
  "system": {
    "adapter": "always_answer",
    "version": "1"
  }
}
```

### always_abstain

Protocol failures: none

```json
{
  "generator_versions": [
    "0.2.0"
  ],
  "oracle_versions": [
    "enumeration-0.2.0"
  ],
  "scorer_version": "0.1.0",
  "started_at": "2026-12-26T03:55:14+00:00",
  "system": {
    "adapter": "always_abstain",
    "version": "1"
  }
}
```

### always_request

Protocol failures: none

```json
{
  "generator_versions": [
    "0.2.0"
  ],
  "oracle_versions": [
    "enumeration-0.2.0"
  ],
  "scorer_version": "0.1.0",
  "started_at": "2026-12-26T03:55:14+00:00",
  "system": {
    "adapter": "always_request",
    "version": "1"
  }
}
```
