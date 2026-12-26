# Architecture Overview (MVP)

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

`adapters/`、`evaluator.py`、`report.py`、`configs/` は Stage 2 以降で作成する。

```text
missingness-bench/
  README.md
  README.ja.md
  pyproject.toml
  src/missingness_bench/
    schemas.py
    expr.py        # 式のホワイトリスト検証と評価
    generators/    # 3ファミリーとペア生成
    oracles/       # 世界の全列挙による判定
    verify.py      # 生成器とOracleの照合
    adapters/
    evaluator.py
    report.py
    cli.py
  configs/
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
- ローカルHTMLまたはMarkdownレポート

## 4. モデルアダプタ契約

特定のLLMやプロンプト方式に依存せず、RAG・エージェント・独立した推論器も接続できるように、最小契約で分離する。

- 入力: 観測・問いを含む入力テキスト（および必要なケースメタデータ。ペアIDは渡さない）
- 出力: 構造化結果（[spec/evaluation-schema.md](../spec/evaluation-schema.md)）
- メタデータ: モデル名・版・プロンプト・temperature・seed・最大出力・エラー情報

### 初期の接続候補

1. 決定的なルールベース baseline
2. ローカルモデル 1つ（具体的なモデルは未定）
3. 任意のAPIモデル 1つ（実行者が明示的に選択）

> [!WARNING]
> APIキーや顧客データはリポジトリに保存しない。

## 5. CLI

`generate` は実装済み。`evaluate` と `report` は構想段階。

```bash
uv sync
uv run missingness-bench generate --family arithmetic --seed 42 --groups 5 --out cases.jsonl
uv run missingness-bench evaluate --cases cases.jsonl --adapter local --out results.jsonl
uv run missingness-bench report --results results.jsonl --out report.html
```
