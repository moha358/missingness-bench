# Missingness Bench

**不在を認識する知能 — Benchmarking Reasoning under Missing Information**

> Can an AI recognize what it does not know, what is missing, and what it needs to find out?

Missingness Bench は、AIが単に「知らない」と答えられるかではなく、**ある目的を達成するために何が不足しているかを認識し、その不足を特徴付け、推論・保留・観測・情報要求・矛盾報告のいずれを選ぶべきか判断できるか**を測る、小さく再現可能なオープンソース・ベンチマークです。

不確かな情報をもっともらしい値に補完する能力と、**不在を不在のまま扱う能力**を区別し、後者を独立した評価対象とします。

本プロジェクトは、特定の分野に依存せず再利用できる評価手法の公開を目指しています。[研究の展望と実験案](./docs/research/research-vision.md)に、単一ターン評価の先にある将来の実験設計をまとめています。

> **ステータス**: Stage 2（v0.1）。問題の生成器、Oracle、採点器、baseline、OpenAI互換サーバーへの接続を実装済みです。1モデルで[試行評価](./docs/planning/stage2-review.md)を2回行い、ほぼ満点でした。[難易度を上げた774件](./docs/planning/difficulty-levels.md)でも不足事実はすべて特定できましたが、矛盾の見落としがありました。[追加の実験](./docs/planning/contradiction-design.md#9-結果)では540件のうち66%を検知し、矛盾の報告を優先するとプロンプトに明記すると95%になりました。欠損認識でモデルを比較するには、さらに難しい問題が必要です。

## 使い方

```bash
uv sync
uv run pytest
uv run missingness-bench generate --seed 42 --groups 5 --out cases.jsonl
```

3つの問題ファミリー（属性・関係、算術・業務ルール、閉世界の記録）について、条件だけを変えた問題のグループを生成します。Oracleは許容される世界をすべて列挙して正解を導き、生成器の主張と一致したケースだけを出力します。モデルに提示する文章はすべて英語です。[サンプル](./examples/sample-cases.jsonl)は `--seed 42 --groups 2` で再現できます。

`--level all` を付けると、必要な観測の数、同時に欠ける事実、無関係な観測、別経路のうち1つだけを変えた、難易度つきの問題を生成します。`--split eval` では、別の固有名と文型を使います。

出力ファイルには正解が含まれます。評価対象のモデルには `Case.model_view()` の内容だけを渡してください。

## 評価

```bash
uv run missingness-bench evaluate --cases cases.jsonl --adapter direct_reader --out baseline.jsonl
uv run missingness-bench evaluate --cases cases.jsonl --adapter chat \
  --base-url http://localhost:11434/v1 --model MODEL_NAME --out model.jsonl
uv run missingness-bench report --results baseline.jsonl model.jsonl --out report.md
```

`chat` は、OllamaやLM Studioなどのローカルサーバーと有料APIのどちらにも接続できます。OpenAIを使う場合は、`.env.example` を `.env` にコピーしてキーを記入し、`uv run --env-file .env missingness-bench evaluate --adapter chat --cases cases.jsonl --out model.jsonl` を実行します。キーは結果に保存されません。

応答はそのまま保存されます。採点規則を変えたときは、`uv run missingness-bench rescore --results model.jsonl --cases cases.jsonl --out rescored.jsonl` で、モデルを呼ばずに採点し直せます。

比較用に、決定論的なbaselineを4種類用意しています。264件での成績は[baselineレポート](./examples/baseline-report.md)にあります。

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
- 型付きJSONスキーマ、`pytest`、CLI（`generate` / `evaluate` / `rescore` / `report`）
- Markdownレポート

## ライセンス

未定（MIT または Apache-2.0 を候補として、依存関係・データ権利確認後に確定）。
