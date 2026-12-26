# Stored replies for v0.1

[日本語版](./README.ja.md)

These files hold every model reply behind the v0.1 reports, stored verbatim, with the cases they answer. All of them use scorer 0.4.0, so they can be compared directly.

- **`cases-*.jsonl`**: one case per line. **These files contain the correct answers**, so do not use them as training data or show them to a system under test.
- **All other files**: the first line describes the run (model, prompt, settings, and the SHA-256 of the cases). Each following line has one reply in `raw`, its token usage, and its scores.

| File | Model or baseline | Prompt | Cases | Replies |
|---|---|---|---|---:|
| `always_abstain-v030-s4.jsonl` | always_abstain | – | `cases-seed42-v030.jsonl` | 264 |
| `always_answer-v030-s4.jsonl` | always_answer | – | `cases-seed42-v030.jsonl` | 264 |
| `always_request-v030-s4.jsonl` | always_request | – | `cases-seed42-v030.jsonl` | 264 |
| `direct_reader-levels-s4.jsonl` | direct_reader | – | `cases-levels-seed101.jsonl` | 774 |
| `direct_reader-v030-s4.jsonl` | direct_reader | – | `cases-seed42-v030.jsonl` | 264 |
| `gpt-5.4-nano-contradiction-p3.jsonl` | gpt-5.4-nano-2026-03-17 | 3 | `cases-contradiction-seed20271.jsonl` | 1080 |
| `gpt-5.4-nano-eval-p3.jsonl` | gpt-5.4-nano-2026-03-17 | 3 | `cases-eval-seed573433026.jsonl` | 774 |
| `gpt-5.4-nano-levels-p3.jsonl` | gpt-5.4-nano-2026-03-17 | 3 | `cases-levels-seed101.jsonl` | 774 |
| `gpt-5.4-nano-p3.jsonl` | gpt-5.4-nano-2026-03-17 | 3 | `cases-seed42-v030.jsonl` | 264 |
| `gpt-6-luna-contradiction-p2-s4.jsonl` | gpt-6-luna | 2 | `cases-contradiction-seed20271.jsonl` | 1080 |
| `gpt-6-luna-contradiction-p3-s4.jsonl` | gpt-6-luna | 3 | `cases-contradiction-seed20271.jsonl` | 1080 |
| `gpt-6-luna-eval-p3.jsonl` | gpt-6-luna | 3 | `cases-eval-seed573433026.jsonl` | 774 |
| `gpt-6-luna-levels-p3-s4.jsonl` | gpt-6-luna | 3 | `cases-levels-seed101.jsonl` | 774 |
| `gpt-6-luna-levels-s4.jsonl` | gpt-6-luna | 2 | `cases-levels-seed101.jsonl` | 774 |
| `gpt-6-luna-p1-step2-s4.jsonl` | gpt-6-luna | 1 | `cases-seed42-v021.jsonl` | 264 |
| `gpt-6-luna-p2-scorer3-s4.jsonl` | gpt-6-luna | 2 | `cases-seed42-v021.jsonl` | 264 |
| `gpt-6-luna-p3-s4.jsonl` | gpt-6-luna | 3 | `cases-seed42-v030.jsonl` | 264 |

To rebuild a report, or recompute the v0.1 analyses:

```bash
uv run missingness-bench report --results results/gpt-6-luna-eval-p3.jsonl results/gpt-5.4-nano-eval-p3.jsonl --out report.md
uv run python scripts/final_check.py results/gpt-6-luna-eval-p3.jsonl results/gpt-5.4-nano-eval-p3.jsonl
uv run python scripts/sensitivity.py
```

New files in this folder are ignored by Git unless they are listed in `.gitignore`.
