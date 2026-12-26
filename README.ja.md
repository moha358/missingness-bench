# Missingness Bench

[English](./README.md)

**不在を認識する知能 — Benchmarking Reasoning under Missing Information**

> Can an AI recognize what it does not know, what is missing, and what it needs to find out?

Missingness Bench は、AIが単に「知らない」と答えられるかではなく、**ある目的を達成するために何が不足しているかを認識し、その不足を特徴付け、推論・保留・観測・情報要求・矛盾報告のいずれを選ぶべきか判断できるか**を測る、小さく再現可能なオープンソース・ベンチマークです。

不確かな情報をもっともらしい値に補完する能力と、**不在を不在のまま扱う能力**を区別し、後者を独立した評価対象とします。

本プロジェクトは、特定の分野に依存せず再利用できる評価手法の公開を目指しています。[研究の展望と実験案](./docs/research/research-vision.ja.md)に、単一ターン評価の先にある将来の実験設計をまとめています。

> **ステータス**: v0.1。問題の生成器、Oracle、採点器、baseline、OpenAI互換サーバーへの接続を実装し、2つのモデルを評価しました。

## 結果（v0.1）

**2モデルの正答率は近く、矛盾を報告した割合には50ポイントの差がありました。** 最終確認では、開発用と固有名・文型を分けた774件を、各モデル1回ずつ実行しました。判定の基準は[実行前に決めました](./docs/planning/v0.1-final-check.ja.md)。

| | `gpt-6-luna` | `gpt-5.4-nano` |
|---|---:|---:|
| 答えが決まる問題の正答 | 443/450（98%） | 436/450（97%） |
| 矛盾の検知 | 53/54（98%） | 26/54（48%） |
| `missing_facts` 欄と最小不足集合の一致 | 268/270（99%） | 258/270（96%） |
| 矛盾がないのに矛盾と報告（少ないほどよい） | 2/720 | 0/720 |

事前に決めた検定では、矛盾の報告率と指定欄の一致率の両方で差がありました（対応のある正確検定、補正後 p < 0.001 と p = 0.013）。全指標は[レポート](./examples/v0.1-evaluation-report.md)に、全応答は[応答データ](./results/README.ja.md)にあります。

[探索的な追加分析](./docs/planning/v0.1-sensitivity.ja.md)では、Nano が指定欄で不一致だった12件のうち7件で、正しい条件式に必要な未知変数を過不足なく挙げていました。これも数えると差は10件から3件に縮みました（268/270 対 265/270、未補正 p = 0.453）。指定欄の一致率だけから欠損認識全般の差を判断するには限界があります。

典型的な失敗例です。別に行った1,080件の実験での `gpt-5.4-nano` の応答です（問題は英語。ここでは訳を示します）。

> 箱CとRには合計9個ある。箱MとEには合計8個ある。箱C・R・E・Mには合計18個ある。箱C・R・E・Mには合計で何個あるか。

`gpt-5.4-nano` は18と答え、9 + 8 = 17 と合わないことに触れませんでした。この実験の540件の矛盾で、検知率は `gpt-5.4-nano` が46%、`gpt-6-luna` が95%でした（[レポート](./examples/model-comparison-contradiction-report.md)）。

**制約**

- 人工的な問題で各モデル1回だけの結果です。モデル一般の優劣は示しません。
- プロンプトは `gpt-6-luna` の誤りを見て改良したため、このモデルに有利な可能性があります。文面の影響も大きく、以前のプロンプトでは、同じ540件での `gpt-6-luna` の検知率は66%でした（[実験の記録](./docs/planning/contradiction-design.md#9-結果)）。
- `gpt-6-luna` は満点に近く、v0.1 では、より性能の高いモデルの差を測れない可能性があります。
- 評価用の文章に、2通りに読める文が1つあります。それを含む204件を除いても、結論は変わりません。
- `gpt-5.4-nano` は2027-04-01に提供終了の予定です。

個々の考え方には先例があります。違いは[先行研究](./docs/research/related-work.ja.md)にまとめました。

## 使い方

```bash
uv sync
uv run pytest
uv run missingness-bench generate --seed 42 --groups 5 --out cases.jsonl
```

3つの問題ファミリー（属性・関係、算術・業務ルール、閉世界の記録）について、条件だけを変えた問題のグループを生成します。Oracleは許容される世界をすべて列挙して正解を導き、生成器の主張と一致したケースだけを出力します。モデルに提示する文章はすべて英語です。[サンプル](./examples/sample-cases.jsonl)は `--seed 42 --groups 2` で再現できます。

`--level all` を付けると、必要な観測の数、同時に欠ける事実、無関係な観測、別経路のうち1つだけを変えた、難易度つきの問題を生成します。`--split eval` では、別の固有名と文型を使います。v0.1の結果に使った評価用の774件は、[公開したシードから作り直せます](./docs/planning/v0.1-final-check.ja.md#問題の再現)。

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

- ドキュメント索引: [docs/README.ja.md](./docs/README.ja.md)
- 制約と非主張: [limitations.ja.md](./docs/planning/limitations.ja.md)
- 原典企画書: [absence-bench-v0.1.md](./absence-bench-v0.1.md)
- AI協業ガイド: [AGENTS.md](./AGENTS.md)
- 協業メモリ: [memory/README.md](./memory/README.md)

## MVP構成

- Python 3.12 + `uv`
- 型付きJSONスキーマ、`pytest`、CLI（`generate` / `evaluate` / `rescore` / `report`）
- Markdownレポート

## ライセンス

[MIT](./LICENSE) © 2026 Kunihiko Mohara。引用には [CITATION.cff](./CITATION.cff) を使ってください。第三者のデータセットは含みません。
