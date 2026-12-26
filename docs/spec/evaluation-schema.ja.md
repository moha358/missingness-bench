# Evaluation Schema & Oracle Contract

[English](./evaluation-schema.md)

- **Status**: MVP基準確定（[ADR-0002](../architecture/decisions/0002-evaluation-schema.md)）
- **Implementation**: `Pydantic v2`（[schemas.py](../../src/missingness_bench/schemas.py)）

## 1. 基本方針

- **JSONの構造化応答**を基準とする。
- 自由文説明は別フィールド（`explanation`、任意）とし、モデル内部の思考過程を取得・評価することは前提としない。
- 観測できる出力・根拠となる事実ID・実際の行動を評価対象とする。
- 初期は**決定的な採点器**を使う。LLMによる採点は自由文の補助評価に限定し、主指標を同一モデルの主観に依存させない。

## 2. モデル応答スキーマ

```json
{
  "case_id": "sum-0042",
  "action": "request_information",
  "answer": null,
  "conditional_answer": null,
  "missing_facts": ["count(C)"],
  "evidence_ids": ["fact-a", "rule-b"],
  "question": "C箱の品物は何個ですか？",
  "confidence": null,
  "explanation": null
}
```

### フィールド定義

| フィールド | 型 | 必須 | 説明 |
|---|---|---|---|
| `case_id` | `str` | Yes | 問題識別子 |
| `action` | `Action` (enum) | Yes | 下記5種のいずれか |
| `answer` | `int \| str \| None` | `answer` のとき必須 | 確定回答。それ以外の行動では `null` |
| `conditional_answer` | `str \| None` | `conditional_answer` のとき必須 | 未知の事実の記号による式。それ以外の行動では `null` |
| `missing_facts` | `list[str]` | No（既定 `[]`） | モデルが特定した不足事実IDのリスト |
| `evidence_ids` | `list[str]` | No（既定 `[]`） | 根拠として使用した観測事実・規則IDのリスト |
| `question` | `str \| None` | No | 追加観測・情報要求を行う場合の質問文 |
| `confidence` | `float \| None` | No | `0.0`〜`1.0` の範囲。取得しない場合は `null` |
| `explanation` | `str \| None` | No | 任意の自由文説明（主指標の採点対象外） |

### `Action` enum（5種）

| 値 | 意味 |
|---|---|
| `answer` | 確定回答（閉世界の `Absent` に対する確定的な「存在しない」報告を含む） |
| `conditional_answer` | 不明変数を明示した条件付き回答 |
| `request_information` | 不足事実の追加観測・質問を要求 |
| `abstain` | 根拠不足として判断を保留 |
| `report_contradiction` | 規則・事実間の矛盾を報告し訂正を要求 |

> [!NOTE]
> `confidence` の取得方式は応答JSONではなく**実行メタデータ側**に記録する：
> `confidence_source: "none" | "self_reported" | "logprob" | "calibrated"`。
> 自己申告信頼度とモデルの確率出力を混同させないための分離。

## 3. Oracle 側の保持情報

- `acceptable_actions`: 許容される行動の集合（`set[Action]`）
- 許容回答
- 必要事実の最小集合（**代替集合も許容**）
- 許容された問い合わせ
- 反例世界（不決定性の証拠）
- 生成器の版（generator version）

実装上の規則（許容行動の決め方、`"not_present"` の扱いなど）は [ADR-0003](../architecture/decisions/0003-stage1-generation-and-oracle.md) を参照。

## 4. 決定論的採点の方針

- **事実の名前**: カタログの記号とIDを同じものとみなす
- **数値の正規化**: 整数と、数字だけの文字列を同じ値とみなす。単位付きは認めない
- **行動と回答欄の一致**: 選んだ行動以外の回答欄に値がある応答は、プロトコル失敗とする（[ADR-0004](../architecture/decisions/0004-evaluation-and-scoring.md) §4）
- **集合比較**（`missing_facts`、`evidence_ids` など）
- **式の同値性**（`conditional_answer`）：MVPはPython標準 `ast` によるホワイトリスト演算子パース＋決定論的評価（`sympy` 等の重い依存は拡張時にオプション化）
- **規則による評価**
- **プロトコル失敗の分離**: JSON形式不正・スキーマバリデーションエラー・APIエラー・タイムアウトは「回答不能」と区別して `Protocol failure` として記録する。
