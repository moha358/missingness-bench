# v0.1 の応答データ

[English](./README.md)

v0.1 のレポートの元になった、モデルの全応答と問題のデータ。応答は受け取ったまま保存している。採点器はすべて 0.4.0 なので、そのまま比べられる。

- **`cases-*.jsonl`**：1行に1問。**正解を含む**ため、訓練データに使ったり、評価対象のシステムに見せたりしない。
- **それ以外のファイル**：1行目は実行の記録（モデル、プロンプト、設定、問題ファイルの SHA-256）。2行目以降に、応答（`raw`）、トークン数、採点結果が1件ずつ入る。

| ファイル | モデルまたはbaseline | プロンプト | 問題 | 応答数 |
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

レポートの作り直しと、v0.1 の分析の再計算：

```bash
uv run missingness-bench report --results results/gpt-6-luna-eval-p3.jsonl results/gpt-5.4-nano-eval-p3.jsonl --out report.md
uv run python scripts/final_check.py results/gpt-6-luna-eval-p3.jsonl results/gpt-5.4-nano-eval-p3.jsonl
uv run python scripts/sensitivity.py
```

このフォルダーの新しいファイルは、`.gitignore` に加えない限りGitの対象外になる。
