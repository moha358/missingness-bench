# Open Questions

未確定事項・ユーザー判断または調査が必要な論点です。**AIエージェントはこれらを勝手に確定させず、必要に応じてユーザーに確認すること。**

## 仕様・スキーマ（Stage 0 → 1）

- （初期スキーマ論点は [ADR-0002](../docs/architecture/decisions/0002-evaluation-schema.md) / D-0010 で確定済み）
- [ ] [ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) の採否。試行評価が終わったため、[所見](../docs/planning/stage2-review.md)をもとに再検討する。実装では次を暫定採用している。
  - 成功の指標はプロトコル失敗を分母に含め、誤りの指標は読み取れた応答だけを分母にする。
  - JSON以外の文章が混じる応答は、修復せずプロトコル失敗とする。
  - 根拠は最小集合との一致で採点する。

## 問題生成・評価（Stage 1 → 2）

- [ ] [Stage 2 実装レビュー](../docs/planning/stage2-implementation-review.md) のP0・P1。行動と回答欄の矛盾を形式違反とするか、別指標で追跡するか。単位付き回答の許容範囲、正誤を含むペア指標、再採点CLIの採否。
- [ ] [Stage 2 の所見](../docs/planning/stage2-review.md) §4 の採否：根拠の採点の分割、整数以外の条件付き回答、難易度の段階。
- [ ] 単純規則による回帰テストの判定基準。現在は対照ペアの構造だけを検査し、数値閾値はない（[対応結果](../docs/planning/stage1-review.md#対応結果生成器-020)）。
- [ ] 初期セットの正確な件数（baselineは seed 42・264件で実施）と、3ファミリー×各条件の配分（暫定目安は100〜300件。1グループは13〜16ケース。`--groups 2` で89件、`--groups 6` で264件）。
- [ ] 公開シードと評価用シード／テンプレートの具体的な分離方式。
- [ ] MVPで接続するローカルモデル 1つの選定（APIモデルはまず `gpt-6-luna` で実施）。
- [ ] レポートは暫定的にMarkdownとした。HTML版が必要か。

## 調査・公開（Stage 0 / Stage 3）

- [ ] `QuestBench` / `CLARPAIR` / `AbstentionBench` の一次論文・データライセンス・採点詳細の直接確認。
- [ ] ライセンスの確定（候補：MIT / Apache-2.0）。
- [ ] Gitリポジトリの初期化タイミングと公開先・コントリビューション方針。
