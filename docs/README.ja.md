# Documentation Index

[English](./README.md)

Missingness Bench のドキュメント索引です。原典企画書 [absence-bench-v0.1.md](../absence-bench-v0.1.md) はスナップショットとして保持し、今後の仕様更新・設計判断はこの `docs/` 配下で行います。

## Research（研究・調査）

- [research/research-vision.md](./research/research-vision.ja.md) — 汎用研究としての公開目的、欠損の重要性と探究行動に関する将来の実験案
- [research/research-questions.md](./research/research-questions.ja.md) — 短期・長期の研究の問いと関連領域
- [research/related-work.md](./research/related-work.ja.md) — 先行研究・既存評価との比較枠組み（段階0）

## Specification（仕様）

- [spec/formal-definitions.md](./spec/formal-definitions.ja.md) — 不在の操作的定義、6ケース、4つの独立軸
- [spec/problem-families.md](./spec/problem-families.ja.md) — 初期3ファミリー・ペア/反事実テスト・拡張候補
- [spec/evaluation-schema.md](./spec/evaluation-schema.ja.md) — 構造化応答JSON・Oracle仕様・決定論的採点設計
- [spec/metrics.md](./spec/metrics.ja.md) — 評価指標一覧・可視化・漏洩防止・再現性要件

## Architecture（構成・意思決定）

- [architecture/overview.md](./architecture/overview.ja.md) — MVPディレクトリ構成・パイプライン・アダプタ契約・CLI設計
- [architecture/decisions/0001-mvp-foundation.md](./architecture/decisions/0001-mvp-foundation.md) — ADR-0001: MVPの技術基盤と設計原則
- [architecture/decisions/0002-evaluation-schema.md](./architecture/decisions/0002-evaluation-schema.md) — ADR-0002: 評価スキーマ・`Pydantic v2`・軽量式同値判定
- [architecture/decisions/0003-stage1-generation-and-oracle.md](./architecture/decisions/0003-stage1-generation-and-oracle.md) — ADR-0003: 生成器とOracleの照合・許容行動・モデルへの提示内容
- [architecture/decisions/0004-evaluation-and-scoring.md](./architecture/decisions/0004-evaluation-and-scoring.md) — ADR-0004: 採点規則・指標の分母・モデル接続（一部確認待ち）
- [architecture/decisions/0005-difficulty-levels.md](./architecture/decisions/0005-difficulty-levels.md) — ADR-0005: 難易度の軸・データ分割・Oracleの探索方式

## Planning（計画・制約）

- [planning/roadmap.md](./planning/roadmap.ja.md) — 段階0〜3の進め方と完了条件、将来の拡張研究
- [planning/stage1-review.md](./planning/stage1-review.md) — Stage 1 の評価、2,800ケースの再現手順、改善案と回帰テスト候補
- [planning/stage2-implementation-review.md](./planning/stage2-implementation-review.md) — 採点器の誤受理、再現手順、修正後の確認項目
- [planning/stage2-review.md](./planning/stage2-review.md) — Stage 2 試行評価の所見と改善案
- [planning/difficulty-levels.md](./planning/difficulty-levels.md) — 難易度の段階の設計と、774件の試行結果、プロンプト 3 での再測定
- [planning/contradiction-design.md](./planning/contradiction-design.md) — 矛盾の見落としを調べた実験の設計と結果、`gpt-5.4-nano` での追試
- [planning/model-comparison.md](./planning/model-comparison.md) — `gpt-6-luna` と `gpt-5.4-nano` の比較結果と誤りの分類
- [planning/v0.1-sensitivity.md](./planning/v0.1-sensitivity.ja.md) — 探索的分析と再集計コード。問いによる矛盾報告の変化、指定欄と条件式、全件と抜粋
- [planning/v0.1-final-check.md](./planning/v0.1-final-check.ja.md) — v0.1 の完了条件と、評価用の問題による最終確認の結果
- [results/README.ja.md](../results/README.ja.md) — v0.1 の全応答と問題のデータ
- [planning/limitations.md](./planning/limitations.ja.md) — 既知の制約・非主張・過大解釈を防ぐガイドライン

## Publication（公開・発信）

- [publication/release-checklist.md](./publication/release-checklist.md) — GitHub/LinkedIn/note 公開・ライセンス・権利確認チェックリスト
