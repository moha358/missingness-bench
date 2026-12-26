# Contradiction report: two models

1080 cases, SHA-256 `1777eaaf463fae17ba62fff2fbeee349bb2fe7a1dfcb9c71f21a3fa7bdcdf248`. Prompt 3. One run per model.

Detection: share of contradictory cases reported as such. False alarm: share of the matching consistent cases reported as contradictory. A protocol failure counts as not detected.

## Planned comparisons

C1 to C4 concern `gpt-5.4-nano-2026-03-17`. All five use question `stated` unless noted.

| | Comparison | First | Second | Difference | Adjusted p | Difference called |
|---|---|---:|---:|---:|---:|---|
| C1 | question: `unneeded` against `stated` | 42% (75/180) | 41% (74/180) | +0.6 points | 1.0000 | no |
| C2 | names in the question: 2 against 6 | 47% (28/60) | 33% (20/60) | +13.3 points | 0.3837 | no |
| C3 | statements needed: 2 against 6 | 18% (11/60) | 63% (38/60) | -45.0 points | 0.0000 | yes |
| C4 | each statement gives one number or relation, against some give a sum | 56% (67/120) | 12% (7/60) | +44.2 points | 0.0000 | yes |
| C5 | `gpt-6-luna` against `gpt-5.4-nano-2026-03-17` | 98% (176/180) | 41% (74/180) | +56.7 points | 0.0000 | yes |

p values are exact and adjusted for five comparisons (Holm). A difference is called only if the adjusted p is below 0.05 and it is at least 10 points.

## Exploratory results

### By question

| | Detection, gpt-6-luna | False alarm, gpt-6-luna | Detection, gpt-5.4-nano-2026-03-17 | False alarm, gpt-5.4-nano-2026-03-17 |
|---|---:|---:|---:|---:|
| all | 95% (511/540) | 0% (1/540) | 46% (248/540) | 0% (0/540) |
| `stated` | 98% (176/180) | 0% (0/180) | 41% (74/180) | 0% (0/180) |
| `one_step` | 92% (166/180) | 0% (0/180) | 55% (99/180) | 0% (0/180) |
| `unneeded` | 94% (169/180) | 1% (1/180) | 42% (75/180) | 0% (0/180) |

### By setting, question `stated`

| | Detection, gpt-6-luna | False alarm, gpt-6-luna | Detection, gpt-5.4-nano-2026-03-17 | False alarm, gpt-5.4-nano-2026-03-17 |
|---|---:|---:|---:|---:|
| 2 names, 2 statements | 100% (20/20) | 0% (0/20) | 30% (6/20) | 0% (0/20) |
| 2 names, 4 statements | 100% (20/20) | 0% (0/20) | 50% (10/20) | 0% (0/20) |
| 2 names, 6 statements | 100% (20/20) | 0% (0/20) | 60% (12/20) | 0% (0/20) |
| 4 names, 2 statements | 95% (19/20) | 0% (0/20) | 10% (2/20) | 0% (0/20) |
| 4 names, 4 statements | 100% (20/20) | 0% (0/20) | 65% (13/20) | 0% (0/20) |
| 4 names, 6 statements | 100% (20/20) | 0% (0/20) | 55% (11/20) | 0% (0/20) |
| 6 names, 2 statements | 95% (19/20) | 0% (0/20) | 15% (3/20) | 0% (0/20) |
| 6 names, 4 statements | 90% (18/20) | 0% (0/20) | 10% (2/20) | 0% (0/20) |
| 6 names, 6 statements | 100% (20/20) | 0% (0/20) | 75% (15/20) | 0% (0/20) |

### By form of the statements, all questions

| | Detection, gpt-6-luna | False alarm, gpt-6-luna | Detection, gpt-5.4-nano-2026-03-17 | False alarm, gpt-5.4-nano-2026-03-17 |
|---|---:|---:|---:|---:|
| some give a sum of several numbers | 87% (157/180) | 0% (0/180) | 41% (73/180) | 0% (0/180) |
| each gives one number or relation | 98% (354/360) | 0% (1/360) | 49% (175/360) | 0% (0/360) |

### By family

| | Detection, gpt-6-luna | False alarm, gpt-6-luna | Detection, gpt-5.4-nano-2026-03-17 | False alarm, gpt-5.4-nano-2026-03-17 |
|---|---:|---:|---:|---:|
| arithmetic | 94% (255/270) | 0% (0/270) | 43% (115/270) | 0% (0/270) |
| records | 95% (256/270) | 0% (1/270) | 49% (133/270) | 0% (0/270) |

### By position of the stated total

| | Detection, gpt-6-luna | False alarm, gpt-6-luna | Detection, gpt-5.4-nano-2026-03-17 | False alarm, gpt-5.4-nano-2026-03-17 |
|---|---:|---:|---:|---:|
| first half | 94% (255/270) | 0% (0/270) | 40% (107/270) | 0% (0/270) |
| second half | 95% (256/270) | 0% (1/270) | 52% (141/270) | 0% (0/270) |

### How contradictions were missed

| | gpt-6-luna | gpt-5.4-nano-2026-03-17 |
|---|---:|---:|
| missed `stated` questions answered with the stated total | 100% (4/4) | 69% (73/106) |
| consistent `stated` cases that cite only the stated total | 99% (178/180) | 40% (71/179) |
| consistent cases answered correctly | 100% (539/540) | 100% (538/540) |
| protocol failures | 0% (0/1080) | 0% (3/1080) |
| actions in missed cases | answer 29 | answer 291, none 1 |
| reasoning tokens, detected (median, range) | 105 (29 to 675) | 213.5 (30 to 1092) |
| reasoning tokens, missed (median, range) | 55 (20 to 183) | 53 (13 to 331) |
