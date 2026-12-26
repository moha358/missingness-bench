# Missingness Bench

**不在を認識する知能 — Benchmarking Reasoning under Missing Information**

> Can an AI recognize what it does not know, what is missing, and what it needs to find out?

Missingness Bench は、AIが単に「知らない」と答えられるかではなく、**ある目的を達成するために何が不足しているかを認識し、その不足を特徴付け、推論・保留・観測・情報要求・矛盾報告のいずれを選ぶべきか判断できるか**を測る、小さく再現可能なオープンソース・ベンチマークです。

不確かな情報をもっともらしい値に補完する能力と、**不在を不在のまま扱う能力**を区別し、後者を独立した評価対象とします。

本プロジェクトは、特定の分野に依存せず再利用できる評価手法の公開を目指しています。[研究の展望と実験案](./docs/research/research-vision.md)に、単一ターン評価の先にある将来の実験設計をまとめています。

> **ステータス**: Stage 1（v0.1）。問題の生成器とOracleを実装済みです。評価器・モデル接続・評価結果は未作成です。

## 使い方

```bash
uv sync
uv run pytest
uv run missingness-bench generate --seed 42 --groups 5 --out cases.jsonl
```

3つの問題ファミリー（属性・関係、算術・業務ルール、閉世界の記録）について、条件だけを変えた問題のグループを生成します。Oracleは許容される世界をすべて列挙して正解を導き、生成器の主張と一致したケースだけを出力します。[サンプル](./examples/sample-cases.jsonl)も参照してください。

出力ファイルには正解が含まれます。評価対象のモデルには `Case.model_view()` の内容だけを渡してください。

## 設計の特徴

- **不在の操作的定義**: 観測 $E$・問い $Q$・許容世界集合 $W(E)$・回答関数 $a(w)$ に基づき定義する。
- **4つの独立軸**: 決定可能性／世界内の事実の状態／アクセス状態／行動を分離して扱う。
- **ペア・反事実テスト**: 完全情報・必要情報削除・無関係情報削除・導出可能化・観測同値世界・矛盾追加・表現変更で一貫性を検証する。
- **決定論的採点**: JSON構造化応答を、独立したOracleと決定論的な採点器で評価する。
- **多面的指標**: 単一スコアに集約せず、問題ファミリーと不在条件ごとに報告する。

## ドキュメント

- 英語入口: [README.md](./README.md)
- ドキュメント索引: [docs/README.md](./docs/README.md)
- 原典企画書: [absence-bench-v0.1.md](./absence-bench-v0.1.md)
- AI協業ガイド: [AGENTS.md](./AGENTS.md)
- 協業メモリ: [memory/README.md](./memory/README.md)

## MVP構成

- Python 3.12 + `uv`
- 型付きJSONスキーマ、`pytest`、CLI（`generate`。`evaluate` / `report` は予定）
- ローカルHTMLまたはMarkdownレポート（予定）

## ライセンス

未定（MIT または Apache-2.0 を候補として、依存関係・データ権利確認後に確定）。
