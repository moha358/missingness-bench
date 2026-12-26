# AGENTS.md — Missingness Bench

このファイルは、AIエージェント（および共同開発者）が **Missingness Bench** で協業するための入口ガイドです。

## 1. プロジェクト概要

**Missingness Bench** は、AIが「知らないと答えるか」ではなく、**ある目的に対して何が不足しているかを認識し、その不在を特徴付け、推論・保留・質問・矛盾報告のいずれを選ぶべきか判断できるか**を測る、小さく再現可能なオープンソース・ベンチマークです。

- 原典企画書: [absence-bench-v0.1.md](./absence-bench-v0.1.md)（v0.1 / 2026-12-25）
- ドキュメント索引: [docs/README.ja.md](./docs/README.ja.md)
- 協業メモリ入口: [memory/README.md](./memory/README.md)

## 2. 作業開始時に読む順序

1. [memory/project-state.md](./memory/project-state.md) — 現在のフェーズ・確定事項・次のアクション
2. [memory/open-questions.md](./memory/open-questions.md) — 未決事項・勝手に決めない論点
3. 作業対象に応じた `docs/` 配下の仕様書（[docs/README.ja.md](./docs/README.ja.md) を参照）

## 3. ディレクトリ構成

| パス | 役割 |
|---|---|
| `absence-bench-v0.1.md` | 原典の研究構想・MVP企画書（原則そのまま保持） |
| `src/missingness_bench/` | 生成器・Oracle・照合・採点器・モデル接続・CLI |
| `tests/` | テスト（手計算の期待値を含む） |
| `examples/` | 生成したサンプル問題（正解を含む）とbaselineレポート |
| `docs/research/` | 研究の問い・先行研究調査の枠組み |
| `docs/spec/` | 不在の操作的定義・評価スキーマ・指標・問題ファミリー仕様 |
| `docs/architecture/` | MVP構成・パイプライン・ADR（意思決定記録） |
| `docs/planning/` | ロードマップ・制約・非主張 |
| `docs/publication/` | 公開・発信・ライセンス確認チェックリスト |
| `memory/` | AI協業用の永続メモリ（状態・決定・未決事項・用語集・作業ログ） |
| `secrets/` | 非公開ディレクトリ（Git管理外：個人的な研究動機・未公開構想・秘匿メモ） |

## 4. 行動原則

- **推測で仕様を確定しない**: 未確定事項（ライセンス、具体モデル、先行研究の引用、細部の閾値など）は [memory/open-questions.md](./memory/open-questions.md) に記載し、必要に応じてユーザーへ確認する。
- **過大な主張を避ける**: 初期ベンチマークの成功は「内発的欲望」や「自我」、あるいは「モデル一般の優劣」を示すものではない（[docs/planning/limitations.ja.md](./docs/planning/limitations.ja.md) を参照）。
- **決定論的・再現可能な設計を優先**: 主指標は独立したOracleと決定論的な採点器で算出し、LLMジャッジに依存しない。
- **原典を尊重**: [absence-bench-v0.1.md](./absence-bench-v0.1.md) はスナップショットとして保持し、仕様の更新は `docs/` 配下と ADR で行う。
- **公開成果と個人的動機の分離**: `secrets/` 配下の個人的な動機・未公開メモの内容は、公開ドキュメント（`README*`, `docs/`, `memory/` 等）へ転記・露出させない。
- **シンプルな構成を維持**: 不要な抽象化や先回りの複雑化を避ける。
- **言語**: ユーザーとのやり取りは日本語で行う。公開向けの文書は英語版（`X.md`）を主とし、日本語版（`X.ja.md`）を必ず一緒に更新する。ADR、過去の実験・レビュー記録、`memory/` は日本語だけでよい。

## 5. 作業終了時の更新ルール

意味のある変更や意思決定を行ったら、以下を最小限の差分で更新する。

1. [memory/project-state.md](./memory/project-state.md) — 進捗と次のアクションを更新
2. [memory/decisions.md](./memory/decisions.md) — 新しい決定を追記（設計上の重要判断は `docs/architecture/decisions/` にADRを作成）
3. [memory/open-questions.md](./memory/open-questions.md) — 解消した項目を整理し、新しい未決事項を追記
4. [memory/session-log.md](./memory/session-log.md) — 作業サマリを1エントリ追記
