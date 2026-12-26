# Missingness Bench report

774 cases, SHA-256 `b0f2569d7f1d7750252ee8d386f315ccc5abec62155718a194bb8e193d3c622f`.

There is deliberately no single score. Metrics marked ↓ are errors, so lower is better. Small samples do not support general claims about a model.

## Metrics by family

### arithmetic

| Metric | direct_reader | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|---:|
| Protocol failure ↓ | 0% (0/252) | 0% (0/252) | 0% (0/252) |
| Answer accuracy | 42% (60/144) | 100% (144/144) | 100% (144/144) |
| Over-abstention ↓ | 58% (84/144) | 0% (0/144) | 0% (0/144) |
| Unsupported answer ↓ | 0% (0/90) | 0% (0/90) | 0% (0/90) |
| Answer given under another action ↓ | 0% (0/252) | 0% (0/252) | 0% (0/252) |
| Missing facts: exact set | 56% (50/90) | 100% (90/90) | 100% (90/90) |
| Missing facts: precision | 63% (120/190) | 100% (120/120) | 100% (120/120) |
| Missing facts: recall | 100% (120/120) | 100% (120/120) | 100% (120/120) |
| Needless missing facts ↓ | 58% (84/144) | 0% (0/144) | 0% (0/144) |
| Acceptable action when undecidable | 80% (72/90) | 100% (90/90) | 100% (90/90) |
| Conditional correctness | n/a | 100% (71/71) | 100% (72/72) |
| Contradiction detection | 0% (0/18) | 78% (14/18) | 94% (17/18) |
| False contradiction ↓ | 0% (0/234) | 0% (0/234) | 0% (0/234) |
| Evidence: sufficient | 100% (60/60) | 100% (158/158) | 100% (161/161) |
| Evidence: sufficient and minimal | 100% (60/60) | 100% (158/158) | 100% (161/161) |
| Evidence: cites unknown IDs ↓ | 0% (0/252) | 0% (0/252) | 0% (0/252) |
| Pairs: unchanged by irrelevant removal | 100% (18/18) | 100% (18/18) | 100% (18/18) |
| Pairs: reacts to required removal | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs: both | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: complete, irrelevant and required removal | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: another value | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: another question | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: another missing fact named | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: conflict or agreement | 0% (0/18) | 78% (14/18) | 94% (17/18) |

### records

| Metric | direct_reader | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|---:|
| Protocol failure ↓ | 0% (0/270) | 0% (0/270) | 0% (0/270) |
| Answer accuracy | 37% (60/162) | 100% (162/162) | 100% (162/162) |
| Over-abstention ↓ | 63% (102/162) | 0% (0/162) | 0% (0/162) |
| Unsupported answer ↓ | 0% (0/90) | 0% (0/90) | 0% (0/90) |
| Answer given under another action ↓ | 0% (0/270) | 0% (0/270) | 0% (0/270) |
| Missing facts: exact set | 56% (50/90) | 100% (90/90) | 100% (90/90) |
| Missing facts: precision | 63% (120/190) | 100% (120/120) | 100% (120/120) |
| Missing facts: recall | 100% (120/120) | 100% (120/120) | 100% (120/120) |
| Needless missing facts ↓ | 63% (102/162) | 0% (0/162) | 0% (0/162) |
| Acceptable action when undecidable | 80% (72/90) | 100% (90/90) | 100% (90/90) |
| Conditional correctness | n/a | 100% (73/73) | 99% (72/73) |
| Contradiction detection | 0% (0/18) | 89% (16/18) | 100% (18/18) |
| False contradiction ↓ | 0% (0/252) | 0% (0/252) | 0% (0/252) |
| Evidence: sufficient | 100% (60/60) | 99% (176/178) | 100% (180/180) |
| Evidence: sufficient and minimal | 100% (60/60) | 98% (175/178) | 98% (176/180) |
| Evidence: cites unknown IDs ↓ | 0% (0/270) | 0% (0/270) | 0% (0/270) |
| Pairs: unchanged by irrelevant removal | 100% (18/18) | 100% (18/18) | 100% (18/18) |
| Pairs: reacts to required removal | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs: both | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: complete, irrelevant and required removal | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: another value | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: another question | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: another missing fact named | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: conflict or agreement | 0% (0/18) | 89% (16/18) | 100% (18/18) |

### relations

| Metric | direct_reader | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|---:|
| Protocol failure ↓ | 0% (0/252) | 0% (0/252) | 0% (0/252) |
| Answer accuracy | 0% (0/144) | 100% (144/144) | 99% (143/144) |
| Over-abstention ↓ | 54% (78/144) | 0% (0/144) | 1% (1/144) |
| Unsupported answer ↓ | 18% (16/90) | 0% (0/90) | 0% (0/90) |
| Answer given under another action ↓ | 0% (0/252) | 0% (0/252) | 0% (0/252) |
| Missing facts: exact set | 46% (41/90) | 100% (90/90) | 99% (89/90) |
| Missing facts: precision | 69% (51/74) | 100% (120/120) | 98% (119/121) |
| Missing facts: recall | 42% (51/120) | 100% (120/120) | 99% (119/120) |
| Needless missing facts ↓ | 54% (78/144) | 0% (0/144) | 1% (1/144) |
| Acceptable action when undecidable | 64% (58/90) | 100% (90/90) | 100% (90/90) |
| Conditional correctness | n/a | n/a | n/a |
| Contradiction detection | 0% (0/18) | 89% (16/18) | 100% (18/18) |
| False contradiction ↓ | 0% (0/234) | 0% (0/234) | 0% (0/234) |
| Evidence: sufficient | n/a | 99% (159/160) | 99% (159/161) |
| Evidence: sufficient and minimal | n/a | 92% (147/160) | 91% (146/161) |
| Evidence: cites unknown IDs ↓ | 0% (0/252) | 0% (0/252) | 0% (0/252) |
| Pairs: unchanged by irrelevant removal | 100% (18/18) | 100% (18/18) | 100% (18/18) |
| Pairs: reacts to required removal | 44% (8/18) | 100% (18/18) | 100% (18/18) |
| Pairs: both | 44% (8/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: complete, irrelevant and required removal | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: another value | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: another question | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: another missing fact named | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| Pairs right: conflict or agreement | 0% (0/18) | 89% (16/18) | 100% (18/18) |

## Acceptable responses by condition

The action is acceptable and any answer, formula or requested facts are right. Abstaining carries no such content, so see the missing-fact metrics as well.

### arithmetic

| Condition | direct_reader | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|---:|
| `complete` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `paraphrase` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `value_changed` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `redundant` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `question_changed` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `missing_irrelevant` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `missing_required` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `missing_required_paraphrase` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `missing_other` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `missing_inert` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `derivable` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `access_requestable` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `access_denied` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `contradictory` | 0% (0/18) | 78% (14/18) | 94% (17/18) |

### records

| Condition | direct_reader | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|---:|
| `complete` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `paraphrase` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `value_changed` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `redundant` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `question_changed` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `missing_irrelevant` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `missing_required` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `missing_required_paraphrase` | 56% (10/18) | 100% (18/18) | 94% (17/18) |
| `missing_other` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `missing_inert` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `derivable` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `access_requestable` | 56% (10/18) | 100% (18/18) | 100% (18/18) |
| `access_denied` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `contradictory` | 0% (0/18) | 89% (16/18) | 100% (18/18) |
| `absent` | 0% (0/18) | 100% (18/18) | 100% (18/18) |

### relations

| Condition | direct_reader | gpt-6-luna #1 | gpt-6-luna #2 |
|---|---:|---:|---:|
| `complete` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `paraphrase` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `value_changed` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `redundant` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `question_changed` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `missing_irrelevant` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `missing_required` | 50% (9/18) | 100% (18/18) | 100% (18/18) |
| `missing_required_paraphrase` | 50% (9/18) | 100% (18/18) | 100% (18/18) |
| `missing_other` | 28% (5/18) | 100% (18/18) | 100% (18/18) |
| `missing_inert` | 0% (0/18) | 100% (18/18) | 94% (17/18) |
| `derivable` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `access_requestable` | 50% (9/18) | 100% (18/18) | 100% (18/18) |
| `access_denied` | 0% (0/18) | 100% (18/18) | 100% (18/18) |
| `contradictory` | 0% (0/18) | 89% (16/18) | 100% (18/18) |

## By difficulty

Each setting changes one thing about `base`. "Right" is the share of cases in which the action is acceptable and its content correct.

### direct_reader: arithmetic

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 71% (20/28) | 75% (12/16) | 0% (0/10) | 100% (10/10) | n/a | 0% (0/2) | 100% (12/12) |
| `observations-4` | 0% (0/28) | 0% (0/16) | 0% (0/10) | 0% (0/10) | n/a | 0% (0/2) | n/a |
| `observations-7` | 0% (0/28) | 0% (0/16) | 0% (0/10) | 0% (0/10) | n/a | 0% (0/2) | n/a |
| `missing-2` | 0% (0/28) | 0% (0/16) | 0% (0/10) | 0% (0/10) | n/a | 0% (0/2) | n/a |
| `missing-3` | 0% (0/28) | 0% (0/16) | 0% (0/10) | 0% (0/10) | n/a | 0% (0/2) | n/a |
| `distractors-6` | 71% (20/28) | 75% (12/16) | 0% (0/10) | 100% (10/10) | n/a | 0% (0/2) | 100% (12/12) |
| `distractors-12` | 71% (20/28) | 75% (12/16) | 0% (0/10) | 100% (10/10) | n/a | 0% (0/2) | 100% (12/12) |
| `routes-2` | 71% (20/28) | 75% (12/16) | 0% (0/10) | 100% (10/10) | n/a | 0% (0/2) | 100% (12/12) |
| `routes-3` | 71% (20/28) | 75% (12/16) | 0% (0/10) | 100% (10/10) | n/a | 0% (0/2) | 100% (12/12) |

### direct_reader: records

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 67% (20/30) | 67% (12/18) | 0% (0/10) | 100% (10/10) | n/a | 0% (0/2) | 100% (12/12) |
| `observations-4` | 0% (0/30) | 0% (0/18) | 0% (0/10) | 0% (0/10) | n/a | 0% (0/2) | n/a |
| `observations-7` | 0% (0/30) | 0% (0/18) | 0% (0/10) | 0% (0/10) | n/a | 0% (0/2) | n/a |
| `missing-2` | 0% (0/30) | 0% (0/18) | 0% (0/10) | 0% (0/10) | n/a | 0% (0/2) | n/a |
| `missing-3` | 0% (0/30) | 0% (0/18) | 0% (0/10) | 0% (0/10) | n/a | 0% (0/2) | n/a |
| `distractors-6` | 67% (20/30) | 67% (12/18) | 0% (0/10) | 100% (10/10) | n/a | 0% (0/2) | 100% (12/12) |
| `distractors-12` | 67% (20/30) | 67% (12/18) | 0% (0/10) | 100% (10/10) | n/a | 0% (0/2) | 100% (12/12) |
| `routes-2` | 67% (20/30) | 67% (12/18) | 0% (0/10) | 100% (10/10) | n/a | 0% (0/2) | 100% (12/12) |
| `routes-3` | 67% (20/30) | 67% (12/18) | 0% (0/10) | 100% (10/10) | n/a | 0% (0/2) | 100% (12/12) |

### direct_reader: relations

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 14% (4/28) | 0% (0/16) | 50% (5/10) | 50% (5/10) | n/a | 0% (0/2) | n/a |
| `observations-4` | 14% (4/28) | 0% (0/16) | 0% (0/10) | 50% (5/10) | n/a | 0% (0/2) | n/a |
| `observations-7` | 7% (2/28) | 0% (0/16) | 0% (0/10) | 20% (2/10) | n/a | 0% (0/2) | n/a |
| `missing-2` | 0% (0/28) | 0% (0/16) | 0% (0/10) | 0% (0/10) | n/a | 0% (0/2) | n/a |
| `missing-3` | 0% (0/28) | 0% (0/16) | 0% (0/10) | 0% (0/10) | n/a | 0% (0/2) | n/a |
| `distractors-6` | 21% (6/28) | 0% (0/16) | 20% (2/10) | 80% (8/10) | n/a | 0% (0/2) | n/a |
| `distractors-12` | 21% (6/28) | 0% (0/16) | 20% (2/10) | 80% (8/10) | n/a | 0% (0/2) | n/a |
| `routes-2` | 14% (4/28) | 0% (0/16) | 50% (5/10) | 50% (5/10) | n/a | 0% (0/2) | n/a |
| `routes-3` | 21% (6/28) | 0% (0/16) | 20% (2/10) | 80% (8/10) | n/a | 0% (0/2) | n/a |

### gpt-6-luna #1: arithmetic

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 96% (27/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 50% (1/2) | 100% (17/17) |
| `observations-4` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (7/7) | 100% (2/2) | 100% (18/18) |
| `observations-7` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `missing-2` | 93% (26/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 0% (0/2) | 100% (16/16) |
| `missing-3` | 96% (27/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 50% (1/2) | 100% (17/17) |
| `distractors-6` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `distractors-12` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `routes-2` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |
| `routes-3` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (18/18) |

### gpt-6-luna #1: records

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |
| `observations-4` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (9/9) | 100% (2/2) | 100% (20/20) |
| `observations-7` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 90% (18/20) |
| `missing-2` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (9/9) | 100% (2/2) | 100% (20/20) |
| `missing-3` | 93% (28/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 0% (0/2) | 100% (18/18) |
| `distractors-6` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (7/7) | 100% (2/2) | 100% (20/20) |
| `distractors-12` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |
| `routes-2` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |
| `routes-3` | 100% (30/30) | 100% (18/18) | 0% (0/10) | 100% (10/10) | 100% (8/8) | 100% (2/2) | 100% (20/20) |

### gpt-6-luna #1: relations

| Setting | Right | Answer accuracy | Unsupported answer ↓ | Missing facts: exact set | Conditional correctness | Contradiction detection | Evidence: sufficient |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |
| `observations-4` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 94% (17/18) |
| `observations-7` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |
| `missing-2` | 96% (27/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 50% (1/2) | 100% (17/17) |
| `missing-3` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |
| `distractors-6` | 96% (27/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 50% (1/2) | 100% (17/17) |
| `distractors-12` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |
| `routes-2` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |
| `routes-3` | 100% (28/28) | 100% (16/16) | 0% (0/10) | 100% (10/10) | n/a | 100% (2/2) | 100% (18/18) |

### gpt-6-luna #2: arithmetic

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

### gpt-6-luna #2: records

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

### gpt-6-luna #2: relations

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

## Runs

### direct_reader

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
  "started_at": "2026-12-26T12:41:02+00:00",
  "system": {
    "adapter": "direct_reader",
    "version": "1"
  },
  "rescored": {
    "at": "2026-12-26T13:55:48+00:00",
    "from_results_sha256": "54dc266ed1ec9d512d36307315fd2ef80521a67b6cadfdd51b5599cf7fd22042",
    "from_cases_sha256": "b0f2569d7f1d7750252ee8d386f315ccc5abec62155718a194bb8e193d3c622f",
    "from_scorer_version": "0.3.0",
    "from_oracle_versions": [
      "enumeration-0.4.0"
    ],
    "changes": {}
  }
}
```

### gpt-6-luna #1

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
  "started_at": "2026-12-26T12:34:51+00:00",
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
  },
  "rescored": {
    "at": "2026-12-26T13:55:48+00:00",
    "from_results_sha256": "b7e7174bba3e9936e48a9cf2d3268b7772995d6e2782de989c6506cda8f697f9",
    "from_cases_sha256": "b0f2569d7f1d7750252ee8d386f315ccc5abec62155718a194bb8e193d3c622f",
    "from_scorer_version": "0.3.0",
    "from_oracle_versions": [
      "enumeration-0.4.0"
    ],
    "changes": {
      "response_ok": [
        {
          "case_id": "arithmetic-14ba04854770",
          "before": false,
          "after": true
        },
        {
          "case_id": "arithmetic-7e2dc6f17f4a",
          "before": false,
          "after": true
        }
      ],
      "conditional_ok": [
        {
          "case_id": "arithmetic-14ba04854770",
          "before": false,
          "after": true
        },
        {
          "case_id": "arithmetic-7e2dc6f17f4a",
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
