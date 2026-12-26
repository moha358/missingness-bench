# Stage 2 実装レビューと回帰テスト案

2026-12-26 ｜ 生成器・Oracle 0.2.0、採点器 0.1.0、プロンプト 1 ｜ seed 42、各ファミリー6グループ

[試行評価の所見](./stage2-review.md)を補う実装AI向けの記録。**まず採点の誤受理を修正し、同じ応答で差を確認してから難易度を上げる**ことを推奨する。以下の優先度と完了条件はレビュー時点の提案。すべて対応済み（[対応結果](#対応結果採点器-020プロンプト-2)、[難易度](./difficulty-levels.md)）。[ADR-0004](../architecture/decisions/0004-evaluation-and-scoring.md) は Proposed のまま。

## 検証できたこと

- 既存テスト127件成功。CLIで264件を再生成し、[既存レポート](../../examples/baseline-report.md)のデータハッシュと一致。4種のbaselineの結果1,056件も一致し、レポートの差は実行日時のみ。
- [モデル試行](../../examples/gpt-6-luna-report.md)の保存済み応答264件を再採点し、全件一致。新しいAPI呼び出しは行っていない。正答146/146、矛盾検知18/18、最小不足集合の一致99/100。
- 前回の対照ペア追加と、Oracleが候補式に依存せず式を導出する変更を確認。[単純規則の検査](../../tests/test_shortcuts.py)では質問とカタログによる不足事実の予測が1,348/2,600、最頻出の部屋による正答が435/700。旧版とは条件構成が異なるため、同条件の改善率として扱わない。

## P0　採点とプロンプトの整合性

### A　保留・質問と断定の同居

[evaluator.py](../../src/missingness_bench/evaluator.py) の `score` は選択された行動以外のフィールドを十分に検査しない。[metrics.py](../../src/missingness_bench/metrics.py) の `Unsupported answer` も行動名だけを見る。

- 不決定100件に `action="abstain", answer=99999` を与えると82件が `response_ok=True`。
- 保存済みの不決定100件すべてに `answer=99999` を追加しても、受理数は95件から変化しない。**元の100件にはこの余計な断定はない。** 以下の単位違いも意図的に作ったテスト入力である。

改善案は `answer` なら整数または文字列の回答のみ、`conditional_answer` なら空でない式のみ、それ以外なら両欄とも省略またはnullとする。schema、プロンプト、採点器の規則を合わせる。

- [x] 5行動について必須値なし、余計な値、両欄あり、回答が0の場合をテスト。矛盾した応答を成功に数えず、上記の誤受理を両方0件にする。
- [x] 形式違反とするか、行動との不整合を個別に集計するかを決める。形式違反を誤り指標の分母から外す場合も、余計な断定の件数を追跡できるようにする。

### B　単位の違いが消える

`normalize` は問題の種類によらず数値の接尾辞を除く。正解値に算術では `:00`、記録では ` dollars` を付けると、それぞれ48/48、46/46が正解になった。元の94件の回答はすべて整数だった。

- [x] 問いごとに個数・金額・時刻などの意味を指定し、対応する単位だけを正規化する。ファミリー内でも問いにより単位が変わる点に注意。
- [x] 上記94件の誤受理が0件になり、整数と許容する同義表記が引き続き通ることを確認する。代案として整数のみ受理する場合はプロンプトとADRにも反映する。

### C　条件付き回答の許容範囲

実際の試行で行動・内容が不一致だった5件のうち、4件に規則の伝達不足が関係する。記録3件は問いの対象変数の言い直し。関係1件の `room_Quilda` は式検証が通り、行動判定で拒否された。

- [x] [プロンプト](../../src/missingness_bench/prompt.py)に言い直しの禁止を明記。別の未知変数を使う有用な式と区別する。
- [x] 非整数の条件式を認めるか決め、[Oracle](../../src/missingness_bench/oracles/enumeration.py) の許容行動・提出式判定・プロンプトの三者が一致するテストを作る。プロンプト変更後のモデルの反応は別実行で測る。

## P1　指標と再現性

- [x] **根拠の十分性と最小性を併記する。** 現行の対象164件で、背景説明を除く最小集合との一致は145件。いずれかの最小集合を包含するものは163件。追加引用18件と根拠不足1件を識別できるテストを作る。存在しないIDは別途検出する。
- [x] **行動の一貫性と正しさを分ける。** 現行の `Pairs: both` は同じ誤答を2回返して必要情報削除時だけ保留しても成立する。現行値を保ち、全ケースの内容も正しい割合を併記する。対象に `question_changed`、`value_changed`、`missing_other`、`redundant` の各対照も加える。
- [x] **再採点CLIを検討する。** 問題ハッシュ、ケースIDの重複・欠落を確認し、生応答と通信失敗の記録を保持する。旧結果を上書きせず、採点器版と変更前後の差を記録する。採点規則の変更とプロンプト変更の効果を混ぜない。
- [x] **難易度とデータ分割。** 欠損数、推論段数、無関係情報量、代替経路、観測範囲を一軸ずつ変える。開発用と評価用のseed・テンプレートを分離し、同一グループはまとめて扱う。

## 将来の拡張につながる二つの事例

**正答しても根拠が不足する例**（`relations-42-4 / missing_inert`）。Ibrix の所有者候補全員が East Room にいる。応答は正解だが、引用は所有者との同室規則と Quilda の所在だけだった。所有者が未知のまま結論を保証するには、残る候補の所在も要る。自己申告の確信度は1.0。引用の不足から内部の思考過程までは断定できない。

**一括で必要な集合と最初の質問が異なる例**（`relations-42-1 / missing_joint`）。一括で解決を保証するには `owner(Dovar)` と `room(Osmi)` が必要。モデルは所有者だけを質問した。現行の一括評価では不足だが、対話なら所有者がOsmiの場合だけ追加質問すればよい。3人が等確率で各事実の取得費用が等しければ、期待取得数は 1 + 1/3。P2で複数モデル比較や対話型評価に進む際には、一括の最小集合と逐次取得の効率を別に測る。

## 対応結果（採点器 0.2.0、プロンプト 2）

2026-12-26。採否はユーザーが承認した。A は形式違反とし、余計な断定の件数も別に数える。B は整数のみ受理。C は `room_Quilda` のような式を認め、言い直しだけを禁止し、プロンプトに明記した。

**誤受理**：上の再現コードと同じ改変で、余計な断定は 82/100 と 95/100 から 0/100 と 0/100 に、誤った単位は 94/94 から 0/94 になった。数字だけの文字列は 94/94 が引き続き通る。

**変更ごとの影響**（同じ264問。前の3列は同じ応答で、APIは呼んでいない）：

| 指標 | 修正前 | 採点の変更 | ＋正解の規則（C） | ＋プロンプト 2（再実行） |
|---|---:|---:|---:|---:|
| 行動と内容が正しい | 259/264 | 259/264 | 260/264 | 260/264 |
| 正答 | 146/146 | 146/146 | 146/146 | 146/146 |
| 根拠なき断定 | 0/100 | 0/100 | 0/100 | 1/100 |
| 最小不足集合の一致 | 99/100 | 99/100 | 99/100 | 99/100 |
| 条件付き回答の正しさ | 40/43 | 40/43 | 40/43 | 43/46 |
| 根拠が十分 | — | 163/164 | 163/164 | 164/164 |
| 根拠が十分かつ最小 | 145/164 | 145/164 | 145/164 | 153/164 |

- 採点の変更で判定が変わった応答はない。保存済みの応答には、余計な断定も単位付きの回答もなかったため。
- プロンプト 2 では、以前外した4件（言い直し3件、所有者だけの要求1件）がすべて正解になり、別の4件を外した。
  - 3件は `5P+40` のように `*` を省いた式。`*` を補えばすべて正しい。能力の誤りではなく書式の違反。その後ユーザーの承認を得て受理することにし、採点器 0.3.0 で同じ応答を再採点すると、条件付き回答は46/46、全体は263/264になった。
  - 1件は `relations-42-3` の `missing_other`。「各人はちょうど1つの部屋にいる」を「1部屋に1人」と読み、残った部屋を Quilda の部屋と断定した。問題文は同室を禁じておらず、モデルの誤りだが、同室がありうることも明記していなかった。生成器 0.3.0 で明記した。
- **読み方の注意**：各プロンプトで1回しか実行しておらず、応答は毎回変わりうる。1件単位の差をプロンプトの効果とは断定できない。
- 詳細は[レポート](../../examples/gpt-6-luna-prompt2-report.md)（#1 が再採点したプロンプト 1、#2 がプロンプト 2）。使用量は入力192,002・出力47,274トークン（約0.04ドル）。

## 再現手順

次の集計コードは修正前の採点器（コミット `4ea29c3`）用。現在の採点器では `evidence_ok` がなくなったため動かない。同じ条件は `tests/test_evaluator.py` で検査している。


プロジェクト直下で `uv run pytest -q` と `uv run python tests/test_shortcuts.py` を実行する。次の集計はローカルの保存済み試行を読み、入力をメモリ上だけで変更する。外部APIやファイルへの書き込みは不要。生応答のない環境では `generate --seed 42 --groups 6` で問題を作り、Aの固定保留とBの単位テストを独立に実行できる。

```bash
uv run python - <<'PY'
import hashlib, json
from collections import Counter
from pathlib import Path
from missingness_bench.evaluator import parse, score
from missingness_bench.report import load
from missingness_bench.schemas import Case

data = Path("results/cases-seed42.jsonl").read_bytes()
run, results = load(Path("results/gpt-6-luna.jsonl"))
assert hashlib.sha256(data).hexdigest() == run["cases_sha256"]
counts = Counter()
for line, saved in zip(data.splitlines(), results, strict=True):
    c = Case.model_validate_json(line)
    assert c.case_id == saved.case_id
    r = score(c, saved.raw)
    m, failure, _ = parse(saved.raw, c.case_id)
    assert not failure
    def probe(**fields):
        return score(c, json.dumps(dict(case_id=c.case_id, **fields)))
    if c.oracle.decidability == "multiple":
        counts["multiple"] += 1
        counts["extra_original"] += int(m.answer is not None)
        counts["original_ok"] += bool(r.response_ok)
        counts["abstain_extra_ok"] += bool(probe(action="abstain", answer=99999).response_ok)
        changed = m.model_dump(mode="json")
        changed["answer"] = 99999
        counts["modified_ok"] += bool(score(c, json.dumps(changed)).response_ok)
    if c.oracle.decidability == "unique" and type(c.oracle.answer) is int:
        unit = ":00" if c.family == "arithmetic" else " dollars"
        counts["integer_original"] += int(type(m.answer) is int)
        wrong = probe(action="answer", answer=str(c.oracle.answer) + unit)
        counts["wrong_unit_ok", c.family] += bool(wrong.answer_ok)
    if r.evidence_ok is not None:
        counts["evidence_total"] += 1
        counts["exact"] += r.evidence_ok
        counts["sufficient"] += any(set(s) <= set(m.evidence_ids)
                                    for s in c.oracle.minimal_evidence_sets)
print(counts)
PY
```

将来の回帰テストは保存済みモデル応答に依存させず、小さな合成例で同じ条件を再現する。
