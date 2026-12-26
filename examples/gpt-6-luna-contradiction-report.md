# Contradiction report

1080 cases, SHA-256 `1777eaaf463fae17ba62fff2fbeee349bb2fe7a1dfcb9c71f21a3fa7bdcdf248`. Model: `gpt-6-luna`.

Detection: share of contradictory cases reported as such. False alarm: share of the matching consistent cases reported as contradictory. A protocol failure counts as not detected.

## Planned comparisons

| | Comparison | First | Second | Difference | Adjusted p | Difference called |
|---|---|---:|---:|---:|---:|---|
| H1 | question: `unneeded` against `stated` | 58% (105/180) | 71% (128/180) | -12.8 points | 0.0103 | yes |
| H2 | names in the question: 2 against 6 | 87% (52/60) | 48% (29/60) | +38.3 points | 0.0000 | yes |
| H3 | statements needed: 2 against 6 | 62% (37/60) | 75% (45/60) | -13.3 points | 0.1691 | no |
| H4 | prompt 3 against prompt 2 | 98% (176/180) | 71% (128/180) | +26.7 points | 0.0000 | yes |

p values are exact and adjusted for four comparisons (Holm). A difference is called only if the adjusted p is below 0.05 and it is at least 10% points. Otherwise the data do not settle the question.

## Exploratory results

### By question

| | Detection, prompt 2 | False alarm, prompt 2 | Detection, prompt 3 | False alarm, prompt 3 |
|---|---:|---:|---:|---:|
| all | 66% (355/540) | 0% (1/540) | 95% (511/540) | 0% (1/540) |
| `stated` | 71% (128/180) | 0% (0/180) | 98% (176/180) | 0% (0/180) |
| `one_step` | 68% (122/180) | 1% (1/180) | 92% (166/180) | 0% (0/180) |
| `unneeded` | 58% (105/180) | 0% (0/180) | 94% (169/180) | 1% (1/180) |

### By setting, question `stated`

| | Detection, prompt 2 | False alarm, prompt 2 | Detection, prompt 3 | False alarm, prompt 3 |
|---|---:|---:|---:|---:|
| 2 names, 2 statements | 100% (20/20) | 0% (0/20) | 100% (20/20) | 0% (0/20) |
| 2 names, 4 statements | 95% (19/20) | 0% (0/20) | 100% (20/20) | 0% (0/20) |
| 2 names, 6 statements | 65% (13/20) | 0% (0/20) | 100% (20/20) | 0% (0/20) |
| 4 names, 2 statements | 70% (14/20) | 0% (0/20) | 95% (19/20) | 0% (0/20) |
| 4 names, 4 statements | 100% (20/20) | 0% (0/20) | 100% (20/20) | 0% (0/20) |
| 4 names, 6 statements | 65% (13/20) | 0% (0/20) | 100% (20/20) | 0% (0/20) |
| 6 names, 2 statements | 15% (3/20) | 0% (0/20) | 95% (19/20) | 0% (0/20) |
| 6 names, 4 statements | 35% (7/20) | 0% (0/20) | 90% (18/20) | 0% (0/20) |
| 6 names, 6 statements | 95% (19/20) | 0% (0/20) | 100% (20/20) | 0% (0/20) |

### By family

| | Detection, prompt 2 | False alarm, prompt 2 | Detection, prompt 3 | False alarm, prompt 3 |
|---|---:|---:|---:|---:|
| arithmetic | 64% (174/270) | 0% (1/270) | 94% (255/270) | 0% (0/270) |
| records | 67% (181/270) | 0% (0/270) | 95% (256/270) | 0% (1/270) |

### By form of the statements, question `stated`

| | Detection, prompt 2 | False alarm, prompt 2 | Detection, prompt 3 | False alarm, prompt 3 |
|---|---:|---:|---:|---:|
| some give a sum of several numbers | 40% (24/60) | 0% (0/60) | 93% (56/60) | 0% (0/60) |
| each gives one number or relation | 87% (104/120) | 0% (0/120) | 100% (120/120) | 0% (0/120) |

### By position of the stated total

| | Detection, prompt 2 | False alarm, prompt 2 | Detection, prompt 3 | False alarm, prompt 3 |
|---|---:|---:|---:|---:|
| first half | 66% (178/270) | 0% (1/270) | 94% (255/270) | 0% (0/270) |
| second half | 66% (177/270) | 0% (0/270) | 95% (256/270) | 0% (1/270) |

### How contradictions were missed

| | Prompt 2 | Prompt 3 |
|---|---:|---:|
| missed `stated` questions answered with the stated total | 100% (52/52) | 100% (4/4) |
| consistent `stated` cases that cite only the stated total | 100% (180/180) | 99% (178/180) |
| consistent cases answered correctly | 100% (539/540) | 100% (539/540) |
| protocol failures | 0% (0/1080) | 0% (0/1080) |
| reasoning tokens, detected (median, range) | 117 (28 to 547) | 105 (29 to 675) |
| reasoning tokens, missed (median, range) | 37 (15 to 697) | 55 (20 to 183) |
