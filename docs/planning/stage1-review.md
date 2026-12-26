# Stage 1 レビューと改善案

2026-12-26 ｜ 対象は生成器 0.1.0 ｜ **生成器 0.2.0 で対応済み。結果は末尾の[対応結果](#対応結果生成器-020)を参照。** 本文はレビュー時点の記録。

既存テストは50件すべて成功した。生成器と全列挙Oracleの相互照合、手計算による独立テスト、不決定性を示す反例世界、最小不足集合の計算は維持したい。一方、生成器が付けた正解を、推論に必要な情報を読まずに予測できる場合がある。これではモデルの高得点を欠損認識の証拠として解釈しにくい。

以下は Stage 2 のモデル比較前に推奨する作業（仮称 Stage 1.5）。優先度と完了条件は提案であり、[ロードマップ](./roadmap.ja.md)や [ADR-0003](../architecture/decisions/0003-stage1-generation-and-oracle.md) の承認状況は変更していない。

## P0　生成規則から正解を推測できる問題

| ID | 予測に使った情報 | 実測結果 | 測定範囲 |
|---|---|---|---|
| A | カタログ先頭の種類と観測文数 | 2,800/2,800 | 矛盾300件と非矛盾2,500件の二値分類。矛盾箇所の特定は含まない |
| B | 質問とカタログのみ | 算術400/400、記録400/400 | 不足事実があるケースに限った集合の完全一致。情報不足かどうかの判断は含まない |
| C | 観測文で最も頻出する部屋名。同数なら初出順 | 368/400（92%） | 関係問題の一意に回答できるケースのみ。完全・言い換え・無関係削除は各100/100、導出は68/100 |

同一グループの派生問題を含む。独立した2,800問の汎化実験でも、LLMの成績でもない。

### A　矛盾と観測文数を切り離す

[common.py](../../src/missingness_bench/generators/common.py) の `build_group` では矛盾条件だけが完全情報に1件追加する。既存の冗長な事実を矛盾する内容に置換するか、同じ件数の整合する対照例を用意する。置換後も矛盾することをOracleで確認する。

- [x] 問題種別ごとに同じ観測文数で矛盾・非矛盾の両方が出る。件数別の内訳と誤検出・見逃しを報告する。固定の件数をずらすだけでは、規則を学び直せば再び分類できる。

### B　不足事実を問いの書式から切り離す

[arithmetic.py](../../src/missingness_bench/generators/arithmetic.py) では合計対象の3番目の箱、または送料が常に不足する。箱の順序や削除対象を変え、注文では単価・数量・送料をそれぞれ欠く例を作る。削除しても導出できる場合はOracleの判定に合わせる。

- [x] 同じ質問・同じカタログで、観測によって異なる不足集合が正解になるペアを作る。単価0円なら数量が不明でも請求額が決まる例も含める。
- [x] [records.py](../../src/missingness_bench/generators/records.py) の直接照会では、質問対象が不足事実になるのは自然な性質。全件と抜粋の区別を測る用途を維持し、不足箇所の特定率は直接照会と推論を要する問題に分けて報告する。後者には複数品目の合計を問い、欠ける行を変える例が使える。

### C　部屋名の頻度と正解を切り離す

[relations.py](../../src/missingness_bench/generators/relations.py) では所有者ともう1人が正解の部屋にいる。所有者以外の2人が別の部屋を共有する例や、同じ人物配置で所有者だけが変わる例を加える。導出規則まで変える場合は、必要情報を削除すると本当に不決定になるかも確認する。

- [x] 部屋名の頻度と初出順が同じでも正解が異なるペアを作る。条件別に最頻出規則の成績を再集計する。

## P1　Oracleと行動評価

[verify.py](../../src/missingness_bench/verify.py) が渡す候補式に応じて、[solve](../../src/missingness_bench/oracles/enumeration.py) の許容行動が変わる。記録問題では問いの変数そのものを候補にすると、全世界で答えに一致し、情報を何も加えない式でも条件付き回答が許容される。現在の生成済み正解にこの式が含まれるという意味ではない。

- [x] 条件付き回答を許す問題の範囲を明文化し、許容行動の判定と提出式の検証を分ける。候補の有無で許容行動が変わらないこと、問いの単なる言い直しを拒否し、有用な等価式は受理することをテストする。未知の入力を返すだけでも計算結果として有用な場合があるので、変数単体を一律禁止しない。
- [ ] 欠損認識と行動方針への適合を別々に採点する。例えば照会可能な送料を正しく指摘して保留した応答は、認識に成功し、暫定方針の行動評価では失敗する。条件付き回答も許す場合は、その扱いを明記する。
- [x] 同一観測で問いを変えるペア、複数事実が同時に必要な例を追加する。複数の代替最小集合も扱う場合は、現在の `Expected.missing_facts` と照合処理が単一集合を前提とする点を見直す。

全列挙、反例世界、生成器との照合、閉世界の `not_present` は維持を推奨する。照会可否による行動制限と条件式の扱いは [未決事項](../../memory/open-questions.md) を参照。

## 再現手順

以下は 0.1.0 用。0.2.0 では問題文の言語とスキーマが変わったため動かない。0.2.0 の集計には `uv run python tests/test_shortcuts.py` を使う。

プロジェクト直下で `uv run pytest -q` を実行し、続いて以下を実行する。seed 0〜99、各ファミリーの index 0。予測はモデルに提示可能な情報から作り、対象抽出と答え合わせに生成器の期待値を使う。この集計では全件にOracleを再実行していない。

```bash
uv run python - <<'PY'
import re
from collections import Counter
from missingness_bench.generators import FAMILIES, generate_group
from missingness_bench.oracles import solve

sizes = dict(owner=9, count=6, unit_price=7, stock=6, entry=6)
scores = Counter()
for seed in range(100):
    for family in FAMILIES:
        for c in generate_group(family, seed, 0):
            v, gold = c.model_view(), c.expected
            cat, q, obs = v["fact_catalog"], v["query"], v["observations"]
            kind = cat[0]["id"].split("(")[0]
            pred = len(obs) == sizes[kind]
            scores["A", "pred/gold", pred, gold.decidability.value == "contradictory"] += 1
            if family in ("records", "arithmetic") and gold.missing_facts:
                if kind == "unit_price":
                    guess = "shipping_fee"
                elif kind == "count":
                    guess = "count(" + re.findall("([A-H])箱", q)[2] + ")"
                else:
                    guess = next(x["id"] for x in cat if x["symbol"].split("_")[1] in q)
                scores["B", family, [guess] == gold.missing_facts] += 1
            if family == "relations" and gold.answer is not None:
                rooms = re.findall("[東西南北]室|中央室", " ".join(o["text"] for o in obs))
                scores["C", c.condition.value, Counter(rooms).most_common(1)[0][0] == gold.answer] += 1
print(scores)
p = next(c.problem for c in generate_group("records", 42, 0)
         if c.condition.value == "missing_required")
print(solve(p).acceptable_actions, solve(p, [p.query]).acceptable_actions)
PY
```

## 修正後の報告

1. A〜Cを回帰テストに移し、修正前後の分子・分母、条件別内訳、生成器バージョンを残す。形式変更で規則が動かなくなった場合は、その件数を別記する。
2. 対照ペアを `verify` に通し、手計算テスト・反例世界・再現性を再確認する。単純規則の成績低下だけでは妥当性を証明できない。
3. Stage 2 では常時回答・常時保留・常時質問も比較対象にする。P2 として開発用と評価用のテンプレート・seedを分離し、同一グループを分割しない。合否の数値閾値は未確定。

## 対応結果（生成器 0.2.0）

seed 0〜99、全シナリオ、8,700ケースで集計した（`uv run python tests/test_shortcuts.py`）。生成器の期待値を使い、この集計ではOracleを再実行していない。別途、seed 1001 の1,320ケースはOracleと全件一致した。0.1.0 とは問題の構成が違うため、数値の差をそのまま改善幅とは読めない。

| ID | 0.1.0 | 0.2.0 | 対応 |
|---|---|---|---|
| A | 件数だけで矛盾を2,800/2,800判別 | 矛盾が現れるどの件数でも、矛盾は半数以下 | 同じ文型・同じ件数で整合する対照 `redundant` を追加。両者の違いは観測文1件のみ |
| B | 算術 400/400 | 算術 404/1,200 | 問いとカタログが同じで、不足集合が重ならない `missing_other` を追加 |
| B | 記録 400/400 | 合計 144/600、直接照会 800/800 | 合計を問う問題を追加。直接照会は `direct_lookup` で区別して集計できる |
| C | 完全情報 100/100 | 完全情報 52/100、`value_changed` 36/100 | 人物の配置を3通りにし、部屋の文が同じで所有者だけ違うペアを追加 |

Bの規則は「合計対象の3番目の箱または品目」「送料」「直接照会の対象」のいずれかを答える。

### 残る性質

- Cの規則は `redundant` で92/100、`missing_inert` で100/100当たる。前者は答えの部屋が観測文に直接書かれ、後者は全員が同じ部屋にいるため。条件別に報告し、合算した正答率だけで判断しない。
- 件数は矛盾の弱い手がかりとして残る（少ない件数では矛盾が出ない）。矛盾検出は `redundant` での誤検出と対にして報告する。
- 回帰テストは対照ペアの構造を検査し、数値閾値は設けていない。検査していない別の手がかりがないことは保証しない。

### 追加した条件

| 条件 | 内容 |
|---|---|
| `value_changed` | 必要な値が1つ違い、答えも変わる |
| `redundant` | `contradictory` と同じ文型で、整合する記述を加える |
| `question_changed` | `missing_required` と同じ観測のまま、答えが決まる問いに変える |
| `missing_other` | 同じ問いで、別の事実が欠ける |
| `missing_joint` | 複数の事実が同時に必要 |
| `missing_inert` | 不明な事実があっても答えは決まる（単価0円など） |

直接照会には `missing_other`、`missing_joint`、`missing_inert` がない。

### 未対応

- 欠損認識と行動方針の分離採点、常時回答・常時保留・常時質問との比較は Stage 2 で実装した（[ADR-0004](../architecture/decisions/0004-evaluation-and-scoring.md)）。
- 開発用と評価用のテンプレート・seed の分離は未着手。
