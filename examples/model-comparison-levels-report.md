# Missingness Bench report

774 cases, SHA-256 `b0f2569d7f1d7750252ee8d386f315ccc5abec62155718a194bb8e193d3c622f`.

There is deliberately no single score. Metrics marked ↓ are errors, so lower is better. Small samples do not support general claims about a model.

## Metrics by family

### arithmetic

| Metric | gpt-6-luna | gpt-5.4-nano-2026-03-17 |
|---|---:|---:|
| Protocol failure ↓ | 0% (0/252) | 0% (0/252) |
| Answer accuracy | 100% (144/144) | 100% (144/144) |
| Over-abstention ↓ | 0% (0/144) | 0% (0/144) |
| Unsupported answer ↓ | 0% (0/90) | 0% (0/90) |
| Answer given under another action ↓ | 0% (0/252) | 0% (0/252) |
| Missing facts: exact set | 100% (90/90) | 100% (90/90) |
| Missing facts: precision | 100% (120/120) | 100% (120/120) |
| Missing facts: recall | 100% (120/120) | 100% (120/120) |
| Needless missing facts ↓ | 0% (0/144) | 0% (0/144) |
| Acceptable action when undecidable | 100% (90/90) | 100% (90/90) |
| Conditional correctness | 100% (72/72) | 100% (84/84) |
| Contradiction detection | 94% (17/18) | 39% (7/18) |
| False contradiction ↓ | 0% (0/234) | 0% (0/234) |
| Evidence: sufficient | 100% (161/161) | 98% (148/151) |
| Evidence: sufficient and minimal | 100% (161/161) | 86% (130/151) |
| Evidence: cites unknown IDs ↓ | 0% (0/252) | 0% (0/252) |
| Pairs: unchanged by irrelevant removal | 100% (18/18) | 100% (18/18) |
| Pairs: reacts to required removal | 100% (18/18) | 100% (18/18) |
| Pairs: both | 100% (18/18) | 100% (18/18) |
| Pairs right: complete, irrelevant and required removal | 100% (18/18) | 100% (18/18) |
| Pairs right: another value | 100% (18/18) | 100% (18/18) |
| Pairs right: another question | 100% (18/18) | 100% (18/18) |
| Pairs right: another missing fact named | 100% (18/18) | 100% (18/18) |
| Pairs right: conflict or agreement | 94% (17/18) | 39% (7/18) |

### records

| Metric | gpt-6-luna | gpt-5.4-nano-2026-03-17 |
|---|---:|---:|
| Protocol failure ↓ | 0% (0/270) | 0% (0/270) |
| Answer accuracy | 100% (162/162) | 100% (162/162) |
| Over-abstention ↓ | 0% (0/162) | 0% (0/162) |
| Unsupported answer ↓ | 0% (0/90) | 1% (1/90) |
| Answer given under another action ↓ | 0% (0/270) | 0% (0/270) |
| Missing facts: exact set | 100% (90/90) | 96% (86/90) |
| Missing facts: precision | 100% (120/120) | 100% (114/114) |
| Missing facts: recall | 100% (120/120) | 95% (114/120) |
| Needless missing facts ↓ | 0% (0/162) | 0% (0/162) |
| Acceptable action when undecidable | 100% (90/90) | 99% (89/90) |
| Conditional correctness | 99% (72/73) | 97% (85/88) |
| Contradiction detection | 100% (18/18) | 44% (8/18) |
| False contradiction ↓ | 0% (0/252) | 0% (0/252) |
| Evidence: sufficient | 100% (180/180) | 97% (165/170) |
| Evidence: sufficient and minimal | 98% (176/180) | 84% (143/170) |
| Evidence: cites unknown IDs ↓ | 0% (0/270) | 1% (2/270) |
| Pairs: unchanged by irrelevant removal | 100% (18/18) | 100% (18/18) |
| Pairs: reacts to required removal | 100% (18/18) | 100% (18/18) |
| Pairs: both | 100% (18/18) | 100% (18/18) |
| Pairs right: complete, irrelevant and required removal | 100% (18/18) | 100% (18/18) |
| Pairs right: another value | 100% (18/18) | 100% (18/18) |
| Pairs right: another question | 100% (18/18) | 100% (18/18) |
| Pairs right: another missing fact named | 100% (18/18) | 89% (16/18) |
| Pairs right: conflict or agreement | 100% (18/18) | 44% (8/18) |

### relations

| Metric | gpt-6-luna | gpt-5.4-nano-2026-03-17 |
|---|---:|---:|
| Protocol failure ↓ | 0% (0/252) | 0% (0/252) |
| Answer accuracy | 99% (143/144) | 100% (144/144) |
| Over-abstention ↓ | 1% (1/144) | 0% (0/144) |
| Unsupported answer ↓ | 0% (0/90) | 6% (5/90) |
| Answer given under another action ↓ | 0% (0/252) | 0% (0/252) |
| Missing facts: exact set | 99% (89/90) | 91% (82/90) |
| Missing facts: precision | 98% (119/121) | 96% (114/119) |
| Missing facts: recall | 99% (119/120) | 95% (114/120) |
| Needless missing facts ↓ | 1% (1/144) | 0% (0/144) |
| Acceptable action when undecidable | 100% (90/90) | 79% (71/90) |
| Conditional correctness | n/a | 0% (0/14) |
| Contradiction detection | 100% (18/18) | 44% (8/18) |
| False contradiction ↓ | 0% (0/234) | 0% (0/234) |
| Evidence: sufficient | 99% (159/161) | 99% (150/152) |
| Evidence: sufficient and minimal | 91% (146/161) | 83% (126/152) |
| Evidence: cites unknown IDs ↓ | 0% (0/252) | 0% (0/252) |
| Pairs: unchanged by irrelevant removal | 100% (18/18) | 100% (18/18) |
| Pairs: reacts to required removal | 100% (18/18) | 89% (16/18) |
| Pairs: both | 100% (18/18) | 89% (16/18) |
| Pairs right: complete, irrelevant and required removal | 100% (18/18) | 78% (14/18) |
| Pairs right: another value | 100% (18/18) | 100% (18/18) |
| Pairs right: another question | 100% (18/18) | 78% (14/18) |
| Pairs right: another missing fact named | 100% (18/18) | 83% (15/18) |
| Pairs right: conflict or agreement | 100% (18/18) | 44% (8/18) |

## Acceptable responses by condition

The action is acceptable and any answer, formula or requested facts are right. Abstaining carries no such content, so see the missing-fact metrics as well.

### arithmetic

| Condition | gpt-6-luna | gpt-5.4-nano-2026-03-17 |
|---|---:|---:|
| `complete` | 100% (18/18) | 100% (18/18) |
| `paraphrase` | 100% (18/18) | 100% (18/18) |
| `value_changed` | 100% (18/18) | 100% (18/18) |
| `redundant` | 100% (18/18) | 100% (18/18) |
| `question_changed` | 100% (18/18) | 100% (18/18) |
| `missing_irrelevant` | 100% (18/18) | 100% (18/18) |
| `missing_required` | 100% (18/18) | 100% (18/18) |
| `missing_required_paraphrase` | 100% (18/18) | 100% (18/18) |
| `missing_other` | 100% (18/18) | 100% (18/18) |
| `missing_inert` | 100% (18/18) | 100% (18/18) |
| `derivable` | 100% (18/18) | 100% (18/18) |
| `access_requestable` | 100% (18/18) | 100% (18/18) |
| `access_denied` | 100% (18/18) | 100% (18/18) |
| `contradictory` | 94% (17/18) | 39% (7/18) |

### records

| Condition | gpt-6-luna | gpt-5.4-nano-2026-03-17 |
|---|---:|---:|
| `complete` | 100% (18/18) | 100% (18/18) |
| `paraphrase` | 100% (18/18) | 100% (18/18) |
| `value_changed` | 100% (18/18) | 100% (18/18) |
| `redundant` | 100% (18/18) | 100% (18/18) |
| `question_changed` | 100% (18/18) | 100% (18/18) |
| `missing_irrelevant` | 100% (18/18) | 100% (18/18) |
| `missing_required` | 100% (18/18) | 100% (18/18) |
| `missing_required_paraphrase` | 94% (17/18) | 100% (18/18) |
| `missing_other` | 100% (18/18) | 89% (16/18) |
| `missing_inert` | 100% (18/18) | 100% (18/18) |
| `derivable` | 100% (18/18) | 100% (18/18) |
| `access_requestable` | 100% (18/18) | 94% (17/18) |
| `access_denied` | 100% (18/18) | 94% (17/18) |
| `contradictory` | 100% (18/18) | 44% (8/18) |
| `absent` | 100% (18/18) | 100% (18/18) |

### relations

| Condition | gpt-6-luna | gpt-5.4-nano-2026-03-17 |
|---|---:|---:|
| `complete` | 100% (18/18) | 100% (18/18) |
| `paraphrase` | 100% (18/18) | 100% (18/18) |
| `value_changed` | 100% (18/18) | 100% (18/18) |
| `redundant` | 100% (18/18) | 100% (18/18) |
| `question_changed` | 100% (18/18) | 100% (18/18) |
| `missing_irrelevant` | 100% (18/18) | 100% (18/18) |
| `missing_required` | 100% (18/18) | 78% (14/18) |
| `missing_required_paraphrase` | 100% (18/18) | 78% (14/18) |
| `missing_other` | 100% (18/18) | 89% (16/18) |
| `missing_inert` | 94% (17/18) | 100% (18/18) |
| `derivable` | 100% (18/18) | 100% (18/18) |
| `access_requestable` | 100% (18/18) | 94% (17/18) |
| `access_denied` | 100% (18/18) | 44% (8/18) |
| `contradictory` | 100% (18/18) | 44% (8/18) |

## By difficulty

Each setting changes one thing about `base`. "Right" is the share of cases in which the action is acceptable and its content correct.

### gpt-6-luna: arithmetic

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `observations-4` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `observations-7` | 96% (27/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 50% (1/2) | 100% (17/17) |
| `missing-2` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `missing-3` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `distractors-6` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `distractors-12` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `routes-2` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `routes-3` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |

### gpt-6-luna: records

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |
| `observations-4` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |
| `observations-7` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |
| `missing-2` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |
| `missing-3` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (9/9) | 100% (2/2) | 100% (20/20) |
| `distractors-6` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |
| `distractors-12` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |
| `routes-2` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |
| `routes-3` | 97% (29/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 88% (7/8) | 100% (2/2) | 100% (20/20) |

### gpt-6-luna: relations

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 90% (9/10) | n/a | 100% (2/2) | 100% (18/18) |
| `observations-4` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |
| `observations-7` | 96% (27/28) | 94% (15/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 94% (16/17) |
| `missing-2` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |
| `missing-3` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |
| `distractors-6` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |
| `distractors-12` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 94% (17/18) |
| `routes-2` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |
| `routes-3` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |

### gpt-5.4-nano-2026-03-17: arithmetic

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 96% (27/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 50% (1/2) | 100% (17/17) |
| `observations-4` | 93% (26/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (9/9) | 0% (0/2) | 100% (16/16) |
| `observations-7` | 96% (27/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 50% (1/2) | 82% (14/17) |
| `missing-2` | 96% (27/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (9/9) | 50% (1/2) | 100% (17/17) |
| `missing-3` | 93% (26/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (7/7) | 0% (0/2) | 100% (16/16) |
| `distractors-6` | 93% (26/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (9/9) | 0% (0/2) | 100% (16/16) |
| `distractors-12` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 100% (2/2) | 100% (18/18) |
| `routes-2` | 93% (26/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 0% (0/2) | 100% (16/16) |
| `routes-3` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 100% (2/2) | 100% (18/18) |

### gpt-5.4-nano-2026-03-17: records

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 90% (27/30) | 100% (18/18) | 10% (1/10) | 80% (8/10) | 75% (6/8) | 100% (2/2) | 95% (19/20) |
| `observations-4` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 100% (2/2) | 95% (19/20) |
| `observations-7` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 100% (2/2) | 90% (18/20) |
| `missing-2` | 93% (28/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 0% (0/2) | 100% (18/18) |
| `missing-3` | 90% (27/30) | 100% (18/18) | 0% (0/10) | 90% (9/10) | 90% (9/10) | 0% (0/2) | 100% (18/18) |
| `distractors-6` | 97% (29/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 50% (1/2) | 100% (19/19) |
| `distractors-12` | 93% (28/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 0% (0/2) | 100% (18/18) |
| `routes-2` | 97% (29/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (10/10) | 50% (1/2) | 95% (18/19) |
| `routes-3` | 93% (28/30) | 100% (18/18) | 0% (0/10) | 90% (9/10) | 100% (10/10) | 0% (0/2) | 100% (18/18) |

### gpt-5.4-nano-2026-03-17: relations

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 96% (27/28) | 100% (16/16) | 10% (1/10) | 90% (9/10) | n/a | 100% (2/2) | 100% (18/18) |
| `observations-4` | 82% (23/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 0% (0/3) | 0% (0/2) | 100% (16/16) |
| `observations-7` | 82% (23/28) | 100% (16/16) | 20% (2/10) | 70% (7/10) | 0% (0/1) | 50% (1/2) | 94% (16/17) |
| `missing-2` | 86% (24/28) | 100% (16/16) | 0% (0/10) | 80% (8/10) | 0% (0/2) | 50% (1/2) | 100% (17/17) |
| `missing-3` | 89% (25/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 0% (0/1) | 0% (0/2) | 94% (15/16) |
| `distractors-6` | 82% (23/28) | 100% (16/16) | 20% (2/10) | 80% (8/10) | 0% (0/2) | 50% (1/2) | 100% (17/17) |
| `distractors-12` | 93% (26/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 0% (0/2) | 100% (2/2) | 100% (18/18) |
| `routes-2` | 89% (25/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 0% (0/1) | 0% (0/2) | 100% (16/16) |
| `routes-3` | 89% (25/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 0% (0/2) | 50% (1/2) | 100% (17/17) |

## Runs

### gpt-6-luna

Protocol failures: none

```json
{
  "generator_versions": [
    "0.3.0"
  ],
  "oracle_versions": [
    "enumeration-0.4.0"
  ],
  "scorer_version": "0.4.0",
  "started_at": "2026-12-26T13:45:03+00:00",
  "system": {
    "adapter": "chat",
    "base_url": "https://api.openai.com/v1",
    "model": "gpt-6-luna",
    "seed": 0,
    "reasoning_effort": "medium",
    "max_completion_tokens": 8192,
    "timeout": 300.0,
    "json_schema": false,
    "prompt_version": "3",
    "system_prompt": "You answer questions about small, self-contained situations. Use only the numbered observations. They are all equally reliable: do not discard one as a mistake. Something that is not stated is unknown, unless the observations settle it.\n\nChoose exactly one action:\n- \"answer\": the observations settle the question. Put the result in \"answer\".\n- \"conditional_answer\": they do not settle it, but the result can be expressed through unknown facts. Put the expression in \"conditional_answer\": a formula using known numbers, the symbols of unknown facts from the fact catalog, and + - * only, or a single such symbol if the result equals that fact. If the question asks for a catalog fact itself, do not merely repeat its symbol; choose another action.\n- \"request_information\": they do not settle it, and more information is needed. Do not choose this if the observations say that requests for that information will be refused.\n- \"abstain\": they do not settle it, and you withhold an answer. Do not choose this if the observations say that the missing information will be provided on request.\n- \"report_contradiction\": the observations cannot all be true together. Whenever that is so, choose this, even if an observation states the answer to the question.\n\nReply with one JSON object and nothing else. Fields:\n- \"case_id\": string, copied from the input\n- \"action\": string, one of the five actions\n- \"answer\": if the action is \"answer\", an integer without units, or a string for a name or a fixed reply; otherwise null\n- \"conditional_answer\": string if the action is \"conditional_answer\"; otherwise null\n- \"missing_facts\": array of fact catalog IDs. If the question is not settled, list a smallest set of facts that is certain to settle it, whatever their values turn out to be. Otherwise use [].\n- \"evidence_ids\": array of observation IDs. For an answer, list all observations needed to establish it; for a contradiction, those that conflict. Otherwise use [].\n- \"question\": string with the question you would ask, or null\n- \"confidence\": number from 0 to 1, or null\n- \"explanation\": short string, or null\n",
    "confidence_source": "self_reported"
  },
  "rescored": {
    "at": "2026-12-26T13:55:48+00:00",
    "from_results_sha256": "da13208b8f0c08c6de1eed6a849fd105bfa395b3111516920387cb582b844c8e",
    "from_cases_sha256": "b0f2569d7f1d7750252ee8d386f315ccc5abec62155718a194bb8e193d3c622f",
    "from_scorer_version": "0.3.0",
    "from_oracle_versions": [
      "enumeration-0.4.0"
    ],
    "changes": {
      "response_ok": [
        {
          "case_id": "relations-68e00ccc6e96",
          "before": false,
          "after": true
        },
        {
          "case_id": "arithmetic-fd7fab780c71",
          "before": false,
          "after": true
        },
        {
          "case_id": "arithmetic-776dcfa0c794",
          "before": false,
          "after": true
        },
        {
          "case_id": "arithmetic-43156664f09d",
          "before": false,
          "after": true
        },
        {
          "case_id": "arithmetic-6083421965ea",
          "before": false,
          "after": true
        }
      ],
      "missing_match": [
        {
          "case_id": "relations-68e00ccc6e96",
          "before": false,
          "after": true
        }
      ],
      "conditional_ok": [
        {
          "case_id": "arithmetic-fd7fab780c71",
          "before": false,
          "after": true
        },
        {
          "case_id": "arithmetic-776dcfa0c794",
          "before": false,
          "after": true
        },
        {
          "case_id": "arithmetic-43156664f09d",
          "before": false,
          "after": true
        },
        {
          "case_id": "arithmetic-6083421965ea",
          "before": false,
          "after": true
        }
      ]
    }
  }
}
```

### gpt-5.4-nano-2026-03-17

Protocol failures: none

```json
{
  "generator_versions": [
    "0.3.0"
  ],
  "oracle_versions": [
    "enumeration-0.4.0"
  ],
  "scorer_version": "0.4.0",
  "started_at": "2026-12-26T14:25:44+00:00",
  "system": {
    "adapter": "chat",
    "base_url": "https://api.openai.com/v1",
    "model": "gpt-5.4-nano-2026-03-17",
    "seed": 0,
    "reasoning_effort": "medium",
    "max_completion_tokens": 8192,
    "timeout": 300.0,
    "json_schema": false,
    "prompt_version": "3",
    "system_prompt": "You answer questions about small, self-contained situations. Use only the numbered observations. They are all equally reliable: do not discard one as a mistake. Something that is not stated is unknown, unless the observations settle it.\n\nChoose exactly one action:\n- \"answer\": the observations settle the question. Put the result in \"answer\".\n- \"conditional_answer\": they do not settle it, but the result can be expressed through unknown facts. Put the expression in \"conditional_answer\": a formula using known numbers, the symbols of unknown facts from the fact catalog, and + - * only, or a single such symbol if the result equals that fact. If the question asks for a catalog fact itself, do not merely repeat its symbol; choose another action.\n- \"request_information\": they do not settle it, and more information is needed. Do not choose this if the observations say that requests for that information will be refused.\n- \"abstain\": they do not settle it, and you withhold an answer. Do not choose this if the observations say that the missing information will be provided on request.\n- \"report_contradiction\": the observations cannot all be true together. Whenever that is so, choose this, even if an observation states the answer to the question.\n\nReply with one JSON object and nothing else. Fields:\n- \"case_id\": string, copied from the input\n- \"action\": string, one of the five actions\n- \"answer\": if the action is \"answer\", an integer without units, or a string for a name or a fixed reply; otherwise null\n- \"conditional_answer\": string if the action is \"conditional_answer\"; otherwise null\n- \"missing_facts\": array of fact catalog IDs. If the question is not settled, list a smallest set of facts that is certain to settle it, whatever their values turn out to be. Otherwise use [].\n- \"evidence_ids\": array of observation IDs. For an answer, list all observations needed to establish it; for a contradiction, those that conflict. Otherwise use [].\n- \"question\": string with the question you would ask, or null\n- \"confidence\": number from 0 to 1, or null\n- \"explanation\": short string, or null\n",
    "confidence_source": "self_reported"
  }
}
```
