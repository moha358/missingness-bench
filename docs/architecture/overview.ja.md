# Architecture Overview (MVP)

[English](./overview.md)

## 1. 評価パイプライン

```mermaid
flowchart LR
    W[World specification] --> G[World generator]
    G --> O[Observation / omission operator]
    G --> R[Independent oracle]
    O --> P[Prompt / evidence]
    P --> M[Model or agent]
    M --> A[Structured response]
    R --> S[Evaluator]
    A --> S
    S --> V[Report / failure atlas]
```

## 2. ディレクトリ構成

`configs/` は必要になった時点で作成する。

```text
missingness-bench/
  README.md
  README.ja.md
  pyproject.toml
  src/missingness_bench/
    schemas.py
    expr.py        # 式のホワイトリスト検証と評価
    generators/    # 3ファミリーとペア生成、難易度つきの問題
    oracles/       # 枝刈りしながらの全列挙による判定
    verify.py      # 生成器とOracleの照合
    adapters/
    prompt.py      # モデルに渡す指示文
    evaluator.py   # 応答の解析と1件ごとの採点
    metrics.py     # 指標の集計
    contradictions.py  # 矛盾検知の実験の分析
    report.py
    cli.py
  configs/
  scripts/                 # 実験用の集計スクリプト
  tests/
  examples/
  docs/
  memory/
```

## 3. 技術スタック候補

- Python 3.12 + `uv`（第一候補）
- 型付きJSON（`Pydantic v2`）
- `pytest`
- CLI
- Markdownレポート

## 4. モデルアダプタ契約

特定のLLMやプロンプト方式に依存せず、RAG・エージェント・独立した推論器も接続できるように、最小契約で分離する。

- 入力: 観測・問いを含む入力テキスト（および必要なケースメタデータ。ペアIDは渡さない）
- 出力: 構造化結果（[spec/evaluation-schema.md](../spec/evaluation-schema.ja.md)）
- メタデータ: モデル名・版・プロンプト・temperature・seed・最大出力・エラー情報

### 初期の接続候補

1. 決定的なルールベース baseline
2. ローカルモデル 1つ（具体的なモデルは未定）
3. 任意のAPIモデル 1つ（実行者が明示的に選択）

> [!WARNING]
> APIキーや顧客データはリポジトリに保存しない。

## 5. CLI

`--adapter` には `direct_reader`、`always_answer`、`always_abstain`、`always_request`、`chat` を指定できる。`chat` はOpenAI互換サーバーに接続する。

```bash
uv sync
uv run missingness-bench generate --family arithmetic --seed 42 --groups 5 --out cases.jsonl
uv run missingness-bench generate --seed 101 --groups 2 --level all --out levels.jsonl
uv run missingness-bench evaluate --cases cases.jsonl --adapter direct_reader --out baseline.jsonl
uv run missingness-bench evaluate --cases cases.jsonl --adapter chat \
  --base-url http://localhost:11434/v1 --model MODEL_NAME --out model.jsonl
uv run missingness-bench generate --seed 20271 --groups 10 --level contradiction --out contradictions.jsonl
uv run missingness-bench rescore --results model.jsonl --cases cases.jsonl --out rescored.jsonl
uv run missingness-bench report --results baseline.jsonl model.jsonl --out report.md
```

モデルに渡す指示文は `evaluate --prompt-version` で選ぶ（既定は 3）。`contradictions` は、プロンプト 2 と 3 の結果から[矛盾検知の実験](../planning/contradiction-design.md)の分析を作る。

`rescore` はAPIを呼ばず、保存済みの応答を現在の採点器で採点し直す。正解の規則が変わった問題を使うときは、元の問題を `--original-cases` で渡す。
