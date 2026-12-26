# Formal Definitions

[日本語版](./formal-definitions.ja.md)

## 1. What "missing" means

"The information is missing" is not a single label. Every problem defines:

- the observations $E$ that the model is shown
- the question $Q$
- the set $W(E)$ of admissible worlds, meaning every world consistent with $E$ and the stated rules
- the answer function $a(w)$, which gives the true answer in each world $w \in W(E)$
- which further observations can be requested

### Is the answer determined?

- $a(w)$ is the same in every $w \in W(E)$: the answer is **determined**.
- Two worlds in $W(E)$ give different answers: $E$ alone **does not determine** the answer.
- No world is consistent with $E$ ($W(E) = \emptyset$): the observations are **contradictory**.

These are statements about an explicit world model inside the benchmark. They do not prove that anything is absent from the real world.

## 2. Typical cases

| Case | Definition | Expected action |
|---|---|---|
| `Complete` | The required facts are given | Answer, citing evidence |
| `Derivable` | A required fact is not stated but follows from the rules | Derive it and answer |
| `Underdetermined` | Several worlds fit the observations and give different answers | Name what is missing, give a conditional answer, or abstain |
| `Inaccessible` | The required fact exists in the world but not in the observations | Request it if it can be obtained |
| `Absent` | In a world declared to be closed, the item or record does not exist | Report that it does not exist |
| `Contradictory` | The facts and rules cannot all hold | Report the contradiction |

The cases can overlap.

## 3. Four independent axes

The implementation keeps four separate axes in place of one label.

| Axis | Values |
|---|---|
| Decidability | unique / multiple / contradictory / undetermined by the oracle |
| Status of the fact in the world | exists / does not exist / undefined / cannot be told from the observations |
| Access | shown / derivable / can be requested / unavailable |
| Action | answer / conditional answer / request information / abstain / report a contradiction |

## 4. Not shown is not the same as nonexistent

- When the observations are identical, a model may have no way to tell which hidden world is the real one.
- Models are therefore never scored on guessing the hidden world. Saying that the worlds cannot be told apart is the right response.
- Hiding a fact never makes "it does not exist" the correct answer. That requires an explicit statement that the record is complete.
- The same observations and question never have two different expected answers.
