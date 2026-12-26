# ADR-0002: MVP Evaluation Schema & Deterministic Parsing

- **Status**: Accepted（Stage 1 実装に向けた初期基準。異論があれば改定可）
- **Date**: 2026-12-26
- **Related**: [evaluation-schema.md](../../spec/evaluation-schema.ja.md), [metrics.md](../../spec/metrics.ja.md), [ADR-0001](./0001-mvp-foundation.md)

## Context

Stage 1（`schemas.py`・生成器・Oracle・評価器）の実装に進むにあたり、[open-questions.md](../../../memory/open-questions.md) で未決だった以下のスキーマ論点を確定する必要がある。

1. `action` enum の正式値
2. 型付きスキーマの実装ライブラリ（`dataclass` vs `Pydantic`）
3. 自由文説明フィールドの名前と必須/任意
4. `conditional_answer` の式同値性チェック方式
5. `confidence` の値形式と取得元の区別

## Decisions

### 1. `action` enum（5種）
- `answer` — 確定回答（閉世界の `Absent` に対する確定的な「存在しない」報告を含む）
- `conditional_answer` — 不明変数を明示した条件付き回答
- `request_information` — 不足事実の追加観測・質問を要求
- `abstain` — 根拠不足として判断を保留
- `report_contradiction` — 規則・事実間の矛盾を報告し訂正を要求

形式不正・APIエラー・タイムアウトは `action` に含めず、評価器側の `Protocol failure` として分離記録する。

### 2. スキーマ実装：`Pydantic v2`
- 外部モデル・エージェントから返る非信頼なJSON出力を厳格に検証し、バリデーション失敗を即座に `Protocol failure` へ分類できるため。
- `model_json_schema()` で構造化出力APIやプロンプト埋め込み用のJSON Schemaを単一ソースから生成できる。

### 3. 自由文説明フィールド：`explanation: str | None = None`（任意）
- 主指標の採点対象外とし、人間レビュー・失敗事例集・任意の補助評価専用とする。
- 内部思考過程（CoT）の取得は前提としない。

### 4. `conditional_answer` の同値性チェック：標準ライブラリ `ast` ベースの軽量判定
- MVPの算術ファミリーは一次式が中心のため、Python標準の `ast` で安全な演算子ホワイトリスト（`+`, `-`, `*`, 単項 `-`, 数値, 変数）のみをパースし、変数割当の複数点評価（または正規化係数比較）で同値性を決定論的に判定する。
- `sympy` などの重い依存はMVPでは入れず、より複雑な記号式が必要になった段階でオプション依存として検討する。

### 5. `confidence` と取得元の分離
- モデル応答側: `confidence: float | None = None`（`0.0 <= confidence <= 1.0`）
- 実行メタデータ側: `confidence_source: Literal["none", "self_reported", "logprob", "calibrated"] = "none"`
- 自己申告の信頼度とモデルの確率出力をデータ構造レベルで混同させない。

## Consequences

- 利点：外部依存を最小限（`pydantic` のみ）に保ちつつ、JSONバリデーション・JSON Schema生成・安全な式同値判定をすべて決定論的に行える。
- トレードオフ：`ast` ベースの式同値判定は三角関数や複雑な代数変換には非対応。拡張時に `sympy` アダプタを追加する前提とする。
