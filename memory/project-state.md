# Project State

- **Last Updated**: 2026-12-26
- **Current Phase**: Stage 2（評価器・モデル接続）— 試行評価まで完了、改善案の判断待ち
- **Implementation Status**: 生成器・Oracle 0.2.0、採点器 0.1.0、baseline 4種、OpenAI互換アダプタ、CLI（`generate` / `evaluate` / `report`）、テスト127件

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
- [x] [Stage 1 レビュー](../docs/planning/stage1-review.md)への対応：対照ペア、Oracleによる条件式の導出、問題文の英語化
- [x] ADR-0003 の承認（2026-12-26）
- [x] Stage 2 実装：採点器、baseline、モデル接続、レポート（[baselineの結果](../examples/baseline-report.md)）
- [x] `gpt-6-luna` の試行評価（264件）。ほぼ満点で、問題の難易度が不足（[所見](../docs/planning/stage2-review.md)）

## 現在のブロッカー / 要確認

- [Stage 2 の所見](../docs/planning/stage2-review.md) §4 の改善案と、[ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) の採否

## 次のアクション候補

1. **採点とプロンプトの修正** — [Stage 2 実装レビュー](../docs/planning/stage2-implementation-review.md) のP0を参照。行動と回答欄の矛盾、単位違いの誤受理、条件式の規則不一致を先に検証する。P1で根拠の十分性・最小性とペアの正誤を分け、保存応答を再採点する。改善は未実施。
2. **難易度の追加**: 段階的に難しい問題を生成し、件数を増やして再評価する。
3. **シード・テンプレートの分離方式を決める**（[open-questions.md](./open-questions.md)）。
4. **Stage 3**: 公開準備（[チェックリスト](../docs/publication/release-checklist.md)）。
