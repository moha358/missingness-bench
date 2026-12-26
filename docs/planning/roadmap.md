# Roadmap

[日本語版](./roadmap.ja.md)

## v0.1

| Stage | Content | Status |
|---|---|---|
| 0 | Survey and definitions | Done. The survey was checked against primary sources, with one paper read only as an abstract and public reviews ([related work](../research/related-work.md)) |
| 1 | Generators and oracle for three problem families | Done |
| 2 | Scorer, baselines, model connection, and evaluation | Done. Two models evaluated, and the [final check](./v0.1-final-check.md) passed |
| 3 | Release | Done. Published on [GitHub](https://github.com/moha358/missingness-bench) |

No further model runs are planned for v0.1.

## Candidates for v0.2 (undecided)

- Make missing information harder to recognize: give no catalog of candidate facts, or add statements that mention the subject of the question but do not help.
- Separate two possible causes of missed contradictions: the number of statements needed, and statements that give a sum.
- Measure how consistently a model reports a contradiction when only the question changes, with repeated runs.
- Ask for missing facts both as a list and as a formula, and compare.
- Fix the ambiguous evaluation sentence, and test how the wording of a complete record affects the results.
- Evaluate more models.

## Longer term

- **Interactive**: how efficiently an agent requests further observations.
- **RAG**: telling a failed search, a nonexistent document, restricted access, and conflicting documents apart.
- **Self-observation**: noticing gaps in the system's own memory or knowledge.
- **Open-ended information seeking**: when a system looks for information without an external task, while checking that rewards or instructions do not cause it.
