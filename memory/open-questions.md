# Open Questions

未確定事項・ユーザー判断または調査が必要な論点です。**AIエージェントはこれらを勝手に確定させず、必要に応じてユーザーに確認すること。**

## 仕様・スキーマ（Stage 0 → 1）

- （初期スキーマ論点は [ADR-0002](../docs/architecture/decisions/0002-evaluation-schema.md) / D-0010 で確定済み）
- [ ] [ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) の未承認の項目の採否。実装では次を暫定採用している。
  - 成功の指標はプロトコル失敗を分母に含め、誤りの指標は読み取れた応答だけを分母にする。
  - JSON以外の文章が混じる応答は、修復せずプロトコル失敗とする。

## 問題生成・評価（Stage 1 → 2）

- [ ] 複数の値の合計を述べる観測で矛盾の見落としが増えるか。`gpt-5.4-nano` では、答えが書いてある問いだけで増えた。観測の数の影響とは切り離せていない（[結果](../docs/planning/contradiction-design.md#10-gpt-54-nano-での追試)）。
- [ ] [追加分析](../docs/planning/v0.1-sensitivity.ja.md)を踏まえ、v0.2 で同一観測に対する矛盾報告の一貫性、指定欄と条件式の一致、全件を示す表現の影響をどう測るか。
- [ ] v0.2 の方向：欠損認識をさらに難しくする方法（[比較結果](../docs/planning/model-comparison.md)、[案](../docs/planning/difficulty-levels.md#次の案未決定)）。
- [ ] 単純規則による回帰テストの判定基準。現在は対照ペアの構造だけを検査し、数値閾値はない（[対応結果](../docs/planning/stage1-review.md#対応結果生成器-020)）。
- [ ] 初期セットの正確な件数（baselineは seed 42・264件で実施）と、3ファミリー×各条件の配分（暫定目安は100〜300件。1グループは13〜16ケース。`--groups 2` で89件、`--groups 6` で264件）。
- [ ] 部屋の記号を人数の式に使った条件付き回答の扱い。現在は不正解とし、`gpt-5.4-nano` で14件あった。
- [ ] MVPで接続するローカルモデル 1つの選定（APIモデルは `gpt-6-luna` と `gpt-5.4-nano` で実施）。
- [ ] レポートは暫定的にMarkdownとした。HTML版が必要か。

## 調査・公開（Stage 0 / Stage 3）

- [ ] CLARPAIR の論文本文での確認。OpenReview が自動アクセスを受け付けず、要旨と公開査読だけを確認した。
