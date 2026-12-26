# Project State

- **Last Updated**: 2026-12-26
- **Current Phase**: Stage 1（生成器・Oracle）— 実装済み、ユーザー確認待ち
- **Implementation Status**: 生成器3種・Oracle・照合・`generate` CLI・テスト50件。評価器とモデル接続は未着手

## 完了済み

- [x] 原典企画書 [absence-bench-v0.1.md](../absence-bench-v0.1.md) の作成（2026-12-25）
- [x] プロジェクト入口（`AGENTS.md`, `README.md`, `README.ja.md`）の作成
- [x] `docs/` の責務別ディレクトリ構成と初期ドキュメント群の作成
- [x] AI協業用メモリ `memory/` の整備
- [x] Stage 0 初回調査：名称重複・先行研究ベンチマーク比較（[docs/research/related-work.md](../docs/research/related-work.md)）
- [x] プロジェクト名・ディレクトリを **`Missingness Bench`**（`missingness-bench`）へ改称（D-0009）
- [x] 分野横断的な公開目的と[研究の展望](../docs/research/research-vision.md)を記録。
- [x] MVP評価スキーマの確定・ADR化（[ADR-0002](../docs/architecture/decisions/0002-evaluation-schema.md) / D-0010）
- [x] Stage 1 実装：3ファミリーの生成器、全列挙Oracle、相互照合、ペア生成、手計算の期待値によるテスト

## 現在のブロッカー / 要確認

- [ADR-0003](../docs/architecture/decisions/0003-stage1-generation-and-oracle.md) の採否（特に許容行動の表と `"not_present"`）
- [サンプル問題](../examples/sample-cases.jsonl) の文面に曖昧さがないかの人による確認

## 次のアクション候補

1. **Stage 1 の改善候補** — [レビューと再現手順](../docs/planning/stage1-review.md)を参照。観測文数と矛盾、質問と不足対象、部屋名の頻度と正解の関係を優先して検証し、対照ペアで改善を確認する。改善は未実施。ADR-0003 は上記2点と条件式の扱いを確認後に採否を判断する。
2. **Stage 2**: 決定論的な採点器、ルールベースbaseline、モデルアダプタ1つ、`evaluate` CLI を作成する。
3. **残り論点の決定**: 件数配分、シード分離方式、接続モデル、レポート形式（[open-questions.md](./open-questions.md)）。
