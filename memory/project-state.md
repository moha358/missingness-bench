# Project State

- **Last Updated**: 2026-12-26
- **Current Phase**: Stage 2（評価器・モデル接続）— 矛盾検知の実験まで完了、次の方向を確認中
- **Implementation Status**: 生成器 0.3.0、Oracle 0.4.0、採点器 0.3.0、プロンプト 2、baseline 4種、OpenAI互換アダプタ、CLI（`generate` / `evaluate` / `rescore` / `report`）、テスト234件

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
- [x] [Stage 2 実装レビュー](../docs/planning/stage2-implementation-review.md)のP0とP1（難易度を除く）への対応、保存済み応答の再採点、プロンプト 2 での再評価
- [x] 難易度の4軸と、開発用・評価用の分割。774件の試行（[結果](../docs/planning/difficulty-levels.md)）
- [x] 矛盾検知の実験：1,080件 × 2プロンプト（[結果](../docs/planning/contradiction-design.md#9-結果)）

## 現在のブロッカー / 要確認

- プロンプト 3 を標準にするか。現在の既定は 2
- [ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) の未承認の項目

## 次のアクション候補

1. **プロンプトの標準を決める**。その後、合計を述べる観測の影響を調べるか、他のモデルで比べる。
2. **欠損認識を難しくする**。
3. **Stage 3**: 公開準備（[チェックリスト](../docs/publication/release-checklist.md)）。
