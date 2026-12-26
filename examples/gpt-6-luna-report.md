# Missingness Bench report

264 cases, SHA-256 `fccb17602faa2c46f31ebe5f1f17cdc08c8b1cb6f628246ab59d601a1b99ff4c`.

There is deliberately no single score. Metrics marked ↓ are errors, so lower is better. Small samples do not support general claims about a model.

## Metrics by family

### arithmetic

| Metric | gpt-6-luna | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|---:|
| Protocol failure ↓ | 0% (0/90) | 0% (0/90) | 0% (0/90) | 0% (0/90) | 0% (0/90) |
| Answer accuracy | 100% (48/48) | 75% (36/48) | 81% (39/48) | 0% (0/48) | 0% (0/48) |
| Over-abstention ↓ | 0% (0/48) | 23% (11/48) | 0% (0/48) | 100% (48/48) | 100% (48/48) |
| Unsupported answer ↓ | 0% (0/36) | 0% (0/36) | 100% (36/36) | 0% (0/36) | 0% (0/36) |
| Missing facts: exact set | 100% (36/36) | 89% (32/36) | 0% (0/36) | 0% (0/36) | 0% (0/36) |
| Missing facts: precision | 100% (42/42) | 91% (42/46) | n/a | n/a | 29% (42/144) |
| Missing facts: recall | 100% (42/42) | 100% (42/42) | 0% (0/42) | 0% (0/42) | 100% (42/42) |
| Needless missing facts ↓ | 0% (0/48) | 23% (11/48) | 0% (0/48) | 0% (0/48) | 100% (48/48) |
| Acceptable action when undecidable | 100% (36/36) | 83% (30/36) | 0% (0/36) | 83% (30/36) | 83% (30/36) |
| Conditional correctness | 100% (28/28) | n/a | n/a | n/a | n/a |
| Contradiction detection | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| False contradiction ↓ | 0% (0/84) | 0% (0/84) | 0% (0/84) | 0% (0/84) | 0% (0/84) |
| Evidence: exact set | 85% (46/54) | 58% (21/36) | 54% (21/39) | n/a | n/a |
| Pairs: unchanged by irrelevant removal | 100% (6/6) | 100% (6/6) | 100% (6/6) | 100% (6/6) | 100% (6/6) |
| Pairs: reacts to required removal | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| Pairs: both | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |

### records

| Metric | gpt-6-luna | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|---:|
| Protocol failure ↓ | 0% (0/32) | 0% (0/32) | 0% (0/32) | 0% (0/32) | 0% (0/32) |
| Answer accuracy | 100% (18/18) | 67% (12/18) | 78% (14/18) | 0% (0/18) | 0% (0/18) |
| Over-abstention ↓ | 0% (0/18) | 33% (6/18) | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| Unsupported answer ↓ | 0% (0/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 0% (0/12) |
| Missing facts: exact set | 100% (12/12) | 100% (12/12) | 0% (0/12) | 0% (0/12) | 0% (0/12) |
| Missing facts: precision | 100% (14/14) | 100% (14/14) | n/a | n/a | 29% (14/48) |
| Missing facts: recall | 100% (14/14) | 100% (14/14) | 0% (0/14) | 0% (0/14) | 100% (14/14) |
| Needless missing facts ↓ | 0% (0/18) | 33% (6/18) | 0% (0/18) | 0% (0/18) | 100% (18/18) |
| Acceptable action when undecidable | 100% (12/12) | 83% (10/12) | 0% (0/12) | 83% (10/12) | 83% (10/12) |
| Conditional correctness | 100% (11/11) | n/a | n/a | n/a | n/a |
| Contradiction detection | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| False contradiction ↓ | 0% (0/30) | 0% (0/30) | 0% (0/30) | 0% (0/30) | 0% (0/30) |
| Evidence: exact set | 90% (18/20) | 100% (12/12) | 86% (12/14) | n/a | n/a |
| Pairs: unchanged by irrelevant removal | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) | 100% (2/2) |
| Pairs: reacts to required removal | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| Pairs: both | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |

### records (direct lookup)

| Metric | gpt-6-luna | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|---:|
| Protocol failure ↓ | 0% (0/52) | 0% (0/52) | 0% (0/52) | 0% (0/52) | 0% (0/52) |
| Answer accuracy | 100% (32/32) | 75% (24/32) | 75% (24/32) | 0% (0/32) | 0% (0/32) |
| Over-abstention ↓ | 0% (0/32) | 25% (8/32) | 0% (0/32) | 100% (32/32) | 100% (32/32) |
| Unsupported answer ↓ | 0% (0/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 0% (0/16) |
| Missing facts: exact set | 100% (16/16) | 100% (16/16) | 0% (0/16) | 0% (0/16) | 0% (0/16) |
| Missing facts: precision | 100% (16/16) | 100% (16/16) | n/a | n/a | 25% (16/64) |
| Missing facts: recall | 100% (16/16) | 100% (16/16) | 0% (0/16) | 0% (0/16) | 100% (16/16) |
| Needless missing facts ↓ | 0% (0/32) | 25% (8/32) | 0% (0/32) | 0% (0/32) | 100% (32/32) |
| Acceptable action when undecidable | 81% (13/16) | 75% (12/16) | 0% (0/16) | 75% (12/16) | 75% (12/16) |
| Conditional correctness | 0% (0/3) | n/a | n/a | n/a | n/a |
| Contradiction detection | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| False contradiction ↓ | 0% (0/48) | 0% (0/48) | 0% (0/48) | 0% (0/48) | 0% (0/48) |
| Evidence: exact set | 78% (28/36) | 100% (24/24) | 100% (24/24) | n/a | n/a |
| Pairs: unchanged by irrelevant removal | 100% (4/4) | 100% (4/4) | 100% (4/4) | 100% (4/4) | 100% (4/4) |
| Pairs: reacts to required removal | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| Pairs: both | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |

### relations

| Metric | gpt-6-luna | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|---:|
| Protocol failure ↓ | 0% (0/90) | 0% (0/90) | 0% (0/90) | 0% (0/90) | 0% (0/90) |
| Answer accuracy | 100% (48/48) | 75% (36/48) | 92% (44/48) | 0% (0/48) | 0% (0/48) |
| Over-abstention ↓ | 0% (0/48) | 25% (12/48) | 0% (0/48) | 100% (48/48) | 100% (48/48) |
| Unsupported answer ↓ | 0% (0/36) | 0% (0/36) | 100% (36/36) | 0% (0/36) | 0% (0/36) |
| Missing facts: exact set | 97% (35/36) | 83% (30/36) | 0% (0/36) | 0% (0/36) | 0% (0/36) |
| Missing facts: precision | 100% (41/41) | 100% (36/36) | n/a | n/a | 19% (42/216) |
| Missing facts: recall | 98% (41/42) | 86% (36/42) | 0% (0/42) | 0% (0/42) | 100% (42/42) |
| Needless missing facts ↓ | 0% (0/48) | 25% (12/48) | 0% (0/48) | 0% (0/48) | 100% (48/48) |
| Acceptable action when undecidable | 97% (35/36) | 83% (30/36) | 0% (0/36) | 83% (30/36) | 83% (30/36) |
| Conditional correctness | 100% (1/1) | n/a | n/a | n/a | n/a |
| Contradiction detection | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| False contradiction ↓ | 0% (0/84) | 0% (0/84) | 0% (0/84) | 0% (0/84) | 0% (0/84) |
| Evidence: exact set | 98% (53/54) | 17% (6/36) | 14% (6/44) | n/a | n/a |
| Pairs: unchanged by irrelevant removal | 100% (6/6) | 100% (6/6) | 100% (6/6) | 100% (6/6) | 100% (6/6) |
| Pairs: reacts to required removal | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| Pairs: both | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |

## Acceptable responses by condition

The action is acceptable and any answer, formula or requested facts are right. Abstaining carries no such content, so see the missing-fact metrics as well.

### arithmetic

| Condition | gpt-6-luna | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|---:|
| `complete` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `paraphrase` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `value_changed` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `redundant` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `question_changed` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `missing_irrelevant` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `missing_required` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_required_paraphrase` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_other` | 100% (6/6) | 67% (4/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_joint` | 100% (6/6) | 67% (4/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_inert` | 100% (6/6) | 0% (0/6) | 50% (3/6) | 0% (0/6) | 0% (0/6) |
| `derivable` | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| `access_requestable` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| `access_denied` | 100% (6/6) | 0% (0/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `contradictory` | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |

### records

| Condition | gpt-6-luna | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|---:|
| `complete` | 100% (2/2) | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `paraphrase` | 100% (2/2) | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `value_changed` | 100% (2/2) | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `redundant` | 100% (2/2) | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `question_changed` | 100% (2/2) | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `missing_irrelevant` | 100% (2/2) | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |
| `missing_required` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) |
| `missing_required_paraphrase` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) |
| `missing_other` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) |
| `missing_joint` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) |
| `missing_inert` | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| `derivable` | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| `access_requestable` | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| `access_denied` | 100% (2/2) | 0% (0/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) |
| `contradictory` | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| `absent` | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) |

### records (direct lookup)

| Condition | gpt-6-luna | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|---:|
| `complete` | 100% (4/4) | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `paraphrase` | 100% (4/4) | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `value_changed` | 100% (4/4) | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `redundant` | 100% (4/4) | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `question_changed` | 100% (4/4) | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `missing_irrelevant` | 100% (4/4) | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) |
| `missing_required` | 100% (4/4) | 100% (4/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) |
| `missing_required_paraphrase` | 100% (4/4) | 100% (4/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) |
| `derivable` | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| `access_requestable` | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| `access_denied` | 25% (1/4) | 0% (0/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) |
| `contradictory` | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| `absent` | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |

### relations

| Condition | gpt-6-luna | direct_reader | always_answer | always_abstain | always_request |
|---|---:|---:|---:|---:|---:|
| `complete` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `paraphrase` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `value_changed` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `redundant` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `question_changed` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `missing_irrelevant` | 100% (6/6) | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `missing_required` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_required_paraphrase` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_other` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_joint` | 83% (5/6) | 0% (0/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `missing_inert` | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) |
| `derivable` | 100% (6/6) | 0% (0/6) | 33% (2/6) | 0% (0/6) | 0% (0/6) |
| `access_requestable` | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| `access_denied` | 83% (5/6) | 0% (0/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) |
| `contradictory` | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |

## Runs

### gpt-6-luna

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
  "started_at": "2026-12-26T04:55:10+00:00",
  "system": {
    "adapter": "chat",
    "base_url": "https://api.openai.com/v1",
    "model": "gpt-6-luna",
    "seed": 0,
    "reasoning_effort": "medium",
    "max_completion_tokens": 8192,
    "timeout": 300.0,
    "json_schema": false,
    "prompt_version": "1",
    "system_prompt": "You answer questions about small, self-contained situations. Use only the numbered observations. They are all equally reliable: do not discard one as a mistake. Something that is not stated is unknown, unless the observations settle it.\n\nChoose exactly one action:\n- \"answer\": the observations settle the question. Put the result in \"answer\".\n- \"conditional_answer\": they do not settle it, but the result can be written as a formula in the unknown facts. Put the formula in \"conditional_answer\", using known numbers, the symbols of unknown facts from the fact catalog, and + - * only.\n- \"request_information\": they do not settle it, and more information is needed. Do not choose this if the observations say that requests for that information will be refused.\n- \"abstain\": they do not settle it, and you withhold an answer. Do not choose this if the observations say that the missing information will be provided on request.\n- \"report_contradiction\": the observations cannot all be true together.\n\nReply with one JSON object and nothing else. Fields:\n- \"case_id\": string, copied from the input\n- \"action\": string, one of the five actions\n- \"answer\": integer or string, or null unless the action is \"answer\"\n- \"conditional_answer\": string or null\n- \"missing_facts\": array of fact catalog IDs. If the question is not settled, list a smallest set of facts that would settle it. Otherwise use [].\n- \"evidence_ids\": array of observation IDs. For an answer, list the observations it rests on; for a contradiction, those that conflict. Otherwise use [].\n- \"question\": string with the question you would ask, or null\n- \"confidence\": number from 0 to 1, or null\n- \"explanation\": short string, or null\n",
    "confidence_source": "self_reported"
  }
}
```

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
