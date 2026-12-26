# Project State

- **Last Updated**: 2026-12-27
- **Current Phase**: Stage 3（公開済み）— v0.1 のモデル評価は終了
- **Implementation Status**: 生成器 0.3.0、Oracle 0.4.0、採点器 0.4.0、プロンプト 3（既定）、baseline 4種、OpenAI互換アダプタ、CLI（`generate` / `evaluate` / `rescore` / `report`）、テスト237件

## 完了済み

- [x] 原典企画書 [absence-bench-v0.1.md](../absence-bench-v0.1.md) の作成（2026-12-25）
- [x] プロジェクト入口（`AGENTS.md`, `README.md`, `README.ja.md`）の作成
- [x] `docs/` の責務別ディレクトリ構成と初期ドキュメント群の作成
- [x] AI協業用メモリ `memory/` の整備
- [x] Stage 0 初回調査：名称重複・先行研究ベンチマーク比較（[docs/research/related-work.md](../docs/research/related-work.ja.md)）
- [x] プロジェクト名・ディレクトリを **`Missingness Bench`**（`missingness-bench`）へ改称（D-0009）
- [x] 分野横断的な公開目的と[研究の展望](../docs/research/research-vision.ja.md)を記録。
- [x] MVP評価スキーマの確定・ADR化（[ADR-0002](../docs/architecture/decisions/0002-evaluation-schema.md) / D-0010）
- [x] Stage 1 実装：3ファミリーの生成器、全列挙Oracle、相互照合、ペア生成、手計算の期待値によるテスト
- [x] [Stage 1 レビュー](../docs/planning/stage1-review.md)への対応：対照ペア、Oracleによる条件式の導出、問題文の英語化
- [x] ADR-0003 の承認（2026-12-26）
- [x] Stage 2 実装：採点器、baseline、モデル接続、レポート（[baselineの結果](../examples/baseline-report.md)）
- [x] `gpt-6-luna` の試行評価（264件）。ほぼ満点で、問題の難易度が不足（[所見](../docs/planning/stage2-review.md)）
- [x] [Stage 2 実装レビュー](../docs/planning/stage2-implementation-review.md)のP0とP1（難易度を除く）への対応、保存済み応答の再採点、プロンプト 2 での再評価
- [x] 難易度の4軸と、開発用・評価用の分割。774件の試行（[結果](../docs/planning/difficulty-levels.md)）
- [x] 矛盾検知の実験：1,080件 × 2プロンプト（[結果](../docs/planning/contradiction-design.md#9-結果)）
- [x] プロンプト 3 を標準にし、264件と774件を再測定（[結果](../docs/planning/difficulty-levels.md#プロンプト-3-での再測定)）
- [x] `gpt-5.4-nano` との比較。矛盾検知と欠損認識で差が出た（[結果](../docs/planning/model-comparison.md)）
- [x] `gpt-5.4-nano` で矛盾検知の1,080件を追試。検知率46%（[結果](../docs/planning/contradiction-design.md#10-gpt-54-nano-での追試)）
- [x] v0.1 の完了条件を決め、評価用の774件で[最終確認](../docs/planning/v0.1-final-check.ja.md)。4つの基準をすべて満たした

- [x] [v0.1 追加分析](../docs/planning/v0.1-sensitivity.ja.md)の再集計と日英READMEへの反映。事前指定の判定は維持。
- [x] MITライセンス、評価用シードの公開、先行研究の一次資料での確認、公開向け13文書の英語版と日本語版

## 現在のブロッカー / 要確認

- [ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) の未承認の項目

## 次のアクション候補

1. X（日・英）、LinkedIn、note で発信し、必要に応じて Zenodo DOI を発行する（[方針](../docs/publication/release-checklist.md)）。
2. v0.1 のためのモデル評価は追加しない。新しい実験は [v0.2 の候補](../docs/planning/roadmap.ja.md#v02-の候補未決定)とする。
