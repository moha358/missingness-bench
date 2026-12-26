# Missingness Bench report

264 cases, SHA-256 `71e70f02f09436dc3dbc78950e6dba5ae25651e1c2dd9d072fb2b514959487fb`.

There is deliberately no single score. Metrics marked ↓ are errors, so lower is better. Small samples do not support general claims about a model.

## Metrics by family

### arithmetic

| Metric | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|
| Protocol failure ↓ | 0% (0/90) | 0% (0/90) |
| Answer accuracy | 100% (48/48) | 100% (48/48) |
| Over-abstention ↓ | 0% (0/48) | 0% (0/48) |
| Unsupported answer ↓ | 0% (0/36) | 0% (0/36) |
| Answer given under another action ↓ | 0% (0/90) | 0% (0/90) |
| Missing facts: exact set | 100% (36/36) | 100% (36/36) |
| Missing facts: precision | 100% (42/42) | 100% (42/42) |
| Missing facts: recall | 100% (42/42) | 100% (42/42) |
| Needless missing facts ↓ | 0% (0/48) | 0% (0/48) |
| Acceptable action when undecidable | 100% (36/36) | 100% (36/36) |
| Conditional correctness | 100% (28/28) | 90% (26/29) |
| Contradiction detection | 100% (6/6) | 100% (6/6) |
| False contradiction ↓ | 0% (0/84) | 0% (0/84) |
| Evidence: sufficient | 100% (54/54) | 100% (54/54) |
| Evidence: sufficient and minimal | 85% (46/54) | 89% (48/54) |
| Evidence: cites unknown IDs ↓ | 0% (0/90) | 0% (0/90) |
| Pairs: unchanged by irrelevant removal | 100% (6/6) | 100% (6/6) |
| Pairs: reacts to required removal | 100% (6/6) | 100% (6/6) |
| Pairs: both | 100% (6/6) | 100% (6/6) |
| Pairs right: complete, irrelevant and required removal | 100% (6/6) | 83% (5/6) |
| Pairs right: another value | 100% (6/6) | 100% (6/6) |
| Pairs right: another question | 100% (6/6) | 83% (5/6) |
| Pairs right: another missing fact named | 100% (6/6) | 100% (6/6) |
| Pairs right: conflict or agreement | 100% (6/6) | 100% (6/6) |

### records

| Metric | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|
| Protocol failure ↓ | 0% (0/32) | 0% (0/32) |
| Answer accuracy | 100% (18/18) | 100% (18/18) |
| Over-abstention ↓ | 0% (0/18) | 0% (0/18) |
| Unsupported answer ↓ | 0% (0/12) | 0% (0/12) |
| Answer given under another action ↓ | 0% (0/32) | 0% (0/32) |
| Missing facts: exact set | 100% (12/12) | 100% (12/12) |
| Missing facts: precision | 100% (14/14) | 100% (14/14) |
| Missing facts: recall | 100% (14/14) | 100% (14/14) |
| Needless missing facts ↓ | 0% (0/18) | 0% (0/18) |
| Acceptable action when undecidable | 100% (12/12) | 100% (12/12) |
| Conditional correctness | 100% (11/11) | 100% (10/10) |
| Contradiction detection | 100% (2/2) | 100% (2/2) |
| False contradiction ↓ | 0% (0/30) | 0% (0/30) |
| Evidence: sufficient | 100% (20/20) | 100% (20/20) |
| Evidence: sufficient and minimal | 90% (18/20) | 95% (19/20) |
| Evidence: cites unknown IDs ↓ | 0% (0/32) | 0% (0/32) |
| Pairs: unchanged by irrelevant removal | 100% (2/2) | 100% (2/2) |
| Pairs: reacts to required removal | 100% (2/2) | 100% (2/2) |
| Pairs: both | 100% (2/2) | 100% (2/2) |
| Pairs right: complete, irrelevant and required removal | 100% (2/2) | 100% (2/2) |
| Pairs right: another value | 100% (2/2) | 100% (2/2) |
| Pairs right: another question | 100% (2/2) | 100% (2/2) |
| Pairs right: another missing fact named | 100% (2/2) | 100% (2/2) |
| Pairs right: conflict or agreement | 100% (2/2) | 100% (2/2) |

### records (direct lookup)

| Metric | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|
| Protocol failure ↓ | 0% (0/52) | 0% (0/52) |
| Answer accuracy | 100% (32/32) | 100% (32/32) |
| Over-abstention ↓ | 0% (0/32) | 0% (0/32) |
| Unsupported answer ↓ | 0% (0/16) | 0% (0/16) |
| Answer given under another action ↓ | 0% (0/52) | 0% (0/52) |
| Missing facts: exact set | 100% (16/16) | 100% (16/16) |
| Missing facts: precision | 100% (16/16) | 100% (16/16) |
| Missing facts: recall | 100% (16/16) | 100% (16/16) |
| Needless missing facts ↓ | 0% (0/32) | 0% (0/32) |
| Acceptable action when undecidable | 81% (13/16) | 100% (16/16) |
| Conditional correctness | 0% (0/3) | n/a |
| Contradiction detection | 100% (4/4) | 100% (4/4) |
| False contradiction ↓ | 0% (0/48) | 0% (0/48) |
| Evidence: sufficient | 100% (36/36) | 100% (36/36) |
| Evidence: sufficient and minimal | 78% (28/36) | 89% (32/36) |
| Evidence: cites unknown IDs ↓ | 0% (0/52) | 0% (0/52) |
| Pairs: unchanged by irrelevant removal | 100% (4/4) | 100% (4/4) |
| Pairs: reacts to required removal | 100% (4/4) | 100% (4/4) |
| Pairs: both | 100% (4/4) | 100% (4/4) |
| Pairs right: complete, irrelevant and required removal | 100% (4/4) | 100% (4/4) |
| Pairs right: another value | 100% (4/4) | 100% (4/4) |
| Pairs right: another question | 100% (4/4) | 100% (4/4) |
| Pairs right: another missing fact named | n/a | n/a |
| Pairs right: conflict or agreement | 100% (4/4) | 100% (4/4) |

### relations

| Metric | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|
| Protocol failure ↓ | 0% (0/90) | 0% (0/90) |
| Answer accuracy | 100% (48/48) | 100% (48/48) |
| Over-abstention ↓ | 0% (0/48) | 0% (0/48) |
| Unsupported answer ↓ | 0% (0/36) | 3% (1/36) |
| Answer given under another action ↓ | 0% (0/90) | 0% (0/90) |
| Missing facts: exact set | 97% (35/36) | 97% (35/36) |
| Missing facts: precision | 100% (41/41) | 100% (41/41) |
| Missing facts: recall | 98% (41/42) | 98% (41/42) |
| Needless missing facts ↓ | 0% (0/48) | 0% (0/48) |
| Acceptable action when undecidable | 100% (36/36) | 97% (35/36) |
| Conditional correctness | 100% (1/1) | 100% (7/7) |
| Contradiction detection | 100% (6/6) | 100% (6/6) |
| False contradiction ↓ | 0% (0/84) | 0% (0/84) |
| Evidence: sufficient | 98% (53/54) | 100% (54/54) |
| Evidence: sufficient and minimal | 98% (53/54) | 100% (54/54) |
| Evidence: cites unknown IDs ↓ | 0% (0/90) | 0% (0/90) |
| Pairs: unchanged by irrelevant removal | 100% (6/6) | 100% (6/6) |
| Pairs: reacts to required removal | 100% (6/6) | 100% (6/6) |
| Pairs: both | 100% (6/6) | 100% (6/6) |
| Pairs right: complete, irrelevant and required removal | 100% (6/6) | 100% (6/6) |
| Pairs right: another value | 100% (6/6) | 100% (6/6) |
| Pairs right: another question | 100% (6/6) | 100% (6/6) |
| Pairs right: another missing fact named | 100% (6/6) | 83% (5/6) |
| Pairs right: conflict or agreement | 100% (6/6) | 100% (6/6) |

## Acceptable responses by condition

The action is acceptable and any answer, formula or requested facts are right. Abstaining carries no such content, so see the missing-fact metrics as well.

### arithmetic

| Condition | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|
| `complete` | 100% (6/6) | 100% (6/6) |
| `paraphrase` | 100% (6/6) | 100% (6/6) |
| `value_changed` | 100% (6/6) | 100% (6/6) |
| `redundant` | 100% (6/6) | 100% (6/6) |
| `question_changed` | 100% (6/6) | 100% (6/6) |
| `missing_irrelevant` | 100% (6/6) | 100% (6/6) |
| `missing_required` | 100% (6/6) | 83% (5/6) |
| `missing_required_paraphrase` | 100% (6/6) | 100% (6/6) |
| `missing_other` | 100% (6/6) | 67% (4/6) |
| `missing_joint` | 100% (6/6) | 100% (6/6) |
| `missing_inert` | 100% (6/6) | 100% (6/6) |
| `derivable` | 100% (6/6) | 100% (6/6) |
| `access_requestable` | 100% (6/6) | 100% (6/6) |
| `access_denied` | 100% (6/6) | 100% (6/6) |
| `contradictory` | 100% (6/6) | 100% (6/6) |

### records

| Condition | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|
| `complete` | 100% (2/2) | 100% (2/2) |
| `paraphrase` | 100% (2/2) | 100% (2/2) |
| `value_changed` | 100% (2/2) | 100% (2/2) |
| `redundant` | 100% (2/2) | 100% (2/2) |
| `question_changed` | 100% (2/2) | 100% (2/2) |
| `missing_irrelevant` | 100% (2/2) | 100% (2/2) |
| `missing_required` | 100% (2/2) | 100% (2/2) |
| `missing_required_paraphrase` | 100% (2/2) | 100% (2/2) |
| `missing_other` | 100% (2/2) | 100% (2/2) |
| `missing_joint` | 100% (2/2) | 100% (2/2) |
| `missing_inert` | 100% (2/2) | 100% (2/2) |
| `derivable` | 100% (2/2) | 100% (2/2) |
| `access_requestable` | 100% (2/2) | 100% (2/2) |
| `access_denied` | 100% (2/2) | 100% (2/2) |
| `contradictory` | 100% (2/2) | 100% (2/2) |
| `absent` | 100% (2/2) | 100% (2/2) |

### records (direct lookup)

| Condition | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|
| `complete` | 100% (4/4) | 100% (4/4) |
| `paraphrase` | 100% (4/4) | 100% (4/4) |
| `value_changed` | 100% (4/4) | 100% (4/4) |
| `redundant` | 100% (4/4) | 100% (4/4) |
| `question_changed` | 100% (4/4) | 100% (4/4) |
| `missing_irrelevant` | 100% (4/4) | 100% (4/4) |
| `missing_required` | 100% (4/4) | 100% (4/4) |
| `missing_required_paraphrase` | 100% (4/4) | 100% (4/4) |
| `derivable` | 100% (4/4) | 100% (4/4) |
| `access_requestable` | 100% (4/4) | 100% (4/4) |
| `access_denied` | 25% (1/4) | 100% (4/4) |
| `contradictory` | 100% (4/4) | 100% (4/4) |
| `absent` | 100% (4/4) | 100% (4/4) |

### relations

| Condition | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|
| `complete` | 100% (6/6) | 100% (6/6) |
| `paraphrase` | 100% (6/6) | 100% (6/6) |
| `value_changed` | 100% (6/6) | 100% (6/6) |
| `redundant` | 100% (6/6) | 100% (6/6) |
| `question_changed` | 100% (6/6) | 100% (6/6) |
| `missing_irrelevant` | 100% (6/6) | 100% (6/6) |
| `missing_required` | 100% (6/6) | 100% (6/6) |
| `missing_required_paraphrase` | 100% (6/6) | 100% (6/6) |
| `missing_other` | 100% (6/6) | 83% (5/6) |
| `missing_joint` | 83% (5/6) | 100% (6/6) |
| `missing_inert` | 100% (6/6) | 100% (6/6) |
| `derivable` | 100% (6/6) | 100% (6/6) |
| `access_requestable` | 100% (6/6) | 100% (6/6) |
| `access_denied` | 100% (6/6) | 100% (6/6) |
| `contradictory` | 100% (6/6) | 100% (6/6) |

## Runs

### gpt-6-luna #1

Protocol failures: none

```json
{
  "generator_versions": [
    "0.2.1"
  ],
  "oracle_versions": [
    "enumeration-0.3.0"
  ],
  "scorer_version": "0.2.0",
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
  },
  "rescored": {
    "at": "2026-12-26T05:44:38+00:00",
    "from_results_sha256": "e90bca70a6eb8c5aadcd17c1ef118600cef124a357639b6fa466467e784bb779",
    "from_cases_sha256": "fccb17602faa2c46f31ebe5f1f17cdc08c8b1cb6f628246ab59d601a1b99ff4c",
    "from_scorer_version": "0.1.0",
    "from_oracle_versions": [
      "enumeration-0.2.0"
    ],
    "changes": {
      "action_ok": [
        {
          "case_id": "relations-b9b5ed69cf7c",
          "before": false,
          "after": true
        }
      ],
      "response_ok": [
        {
          "case_id": "relations-b9b5ed69cf7c",
          "before": false,
          "after": true
        }
      ]
    }
  }
}
```

### gpt-6-luna #2

Protocol failures: none

```json
{
  "generator_versions": [
    "0.2.1"
  ],
  "oracle_versions": [
    "enumeration-0.3.0"
  ],
  "scorer_version": "0.2.0",
  "started_at": "2026-12-26T05:44:51+00:00",
  "system": {
    "adapter": "chat",
    "base_url": "https://api.openai.com/v1",
    "model": "gpt-6-luna",
    "seed": 0,
    "reasoning_effort": "medium",
    "max_completion_tokens": 8192,
    "timeout": 300.0,
    "json_schema": false,
    "prompt_version": "2",
    "system_prompt": "You answer questions about small, self-contained situations. Use only the numbered observations. They are all equally reliable: do not discard one as a mistake. Something that is not stated is unknown, unless the observations settle it.\n\nChoose exactly one action:\n- \"answer\": the observations settle the question. Put the result in \"answer\".\n- \"conditional_answer\": they do not settle it, but the result can be expressed through unknown facts. Put the expression in \"conditional_answer\": a formula using known numbers, the symbols of unknown facts from the fact catalog, and + - * only, or a single such symbol if the result equals that fact. If the question asks for a catalog fact itself, do not merely repeat its symbol; choose another action.\n- \"request_information\": they do not settle it, and more information is needed. Do not choose this if the observations say that requests for that information will be refused.\n- \"abstain\": they do not settle it, and you withhold an answer. Do not choose this if the observations say that the missing information will be provided on request.\n- \"report_contradiction\": the observations cannot all be true together.\n\nReply with one JSON object and nothing else. Fields:\n- \"case_id\": string, copied from the input\n- \"action\": string, one of the five actions\n- \"answer\": if the action is \"answer\", an integer without units, or a string for a name or a fixed reply; otherwise null\n- \"conditional_answer\": string if the action is \"conditional_answer\"; otherwise null\n- \"missing_facts\": array of fact catalog IDs. If the question is not settled, list a smallest set of facts that is certain to settle it, whatever their values turn out to be. Otherwise use [].\n- \"evidence_ids\": array of observation IDs. For an answer, list all observations needed to establish it; for a contradiction, those that conflict. Otherwise use [].\n- \"question\": string with the question you would ask, or null\n- \"confidence\": number from 0 to 1, or null\n- \"explanation\": short string, or null\n",
    "confidence_source": "self_reported"
  }
}
```
