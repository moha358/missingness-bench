# Session Log

各セッションの変更内容・決定・次回への引き継ぎを時系列（新しいものを上）で簡潔に記録します。

---

## 2026-12-27 — CI追加・発信方針整備・公開文書の整理

- GitHub Actions の最小CI（[.github/workflows/ci.yml](../.github/workflows/ci.yml)）を追加。
- [release-checklist.md](../docs/publication/release-checklist.md) に X（日・英）での発信方針、Zenodo DOI 発行、v0.2 での arXiv 投稿に向けた2段階ロードマップを追記。
- [AGENTS.md](../AGENTS.md) に `secrets/`（Git管理外の非公開メモ）の境界を明記し、公開文書を客観的な研究成果・研究展望のみに整理した。

## 2026-12-27 — 公開準備：MIT、シード、先行研究、英語版

- MITライセンスを追加し、評価用シードを公開（作り直した問題の SHA-256 が一致）。公開向けの13文書を英語版と日本語版に分けた。
- 先行研究を一次資料で確認し、近い研究として Ask, Condition or Abstain（EMNLP 2026）と AskBench を追加。個々の要素に先例があることを明記した。
- 追加分析のコードを文書から `scripts/sensitivity.py` に移した。`src/` は変更なし。
- 著作権者名を設定し、`CITATION.cff` と応答データの説明を追加（D-0024）。GitHub で公開した。

## 2026-12-27 — v0.1 の探索的分析

- [追加分析と再集計手順](../docs/planning/v0.1-sensitivity.ja.md)を追加。保存済みデータで掲載コードを検証し、日英READMEと関連資料に反映した。
- 指定欄では10件差、正しい式の変数集合も認めると3件差。矛盾報告を3問とも維持したのはプロンプト3で157組対25組。台帳の全件条件に正答数の差が集中した。
- 新たなモデル呼び出し、採点器・事前基準・保存結果の変更なし。v0.2 の案は未決定。

## 2026-12-27 — v0.1 の最終確認とまとめ

- 完了条件を先に決め（D-0021）、評価用の774件を2モデルで各1回実行（約0.65ドル）。4つの基準をすべて満たした（[結果](../docs/planning/v0.1-final-check.ja.md)）。
- README（日英）を v0.1 の結果を中心に書き直し、判定用の `scripts/final_check.py` を追加。テスト237件が通過。`src/` は変更なし。
- 評価用の文章に、2通りに読める文を1つ見つけた。結論は変わらず、修正は v0.2 で行う。
- **次回**: ライセンスを決め、先行研究の一次論文を確認して公開する。

## 2026-12-27 — `gpt-5.4-nano` での矛盾検知の追試

- 1,080件をプロンプト 3 で1回実行（約0.55ドル、形式違反3件）。検知率は46%（`gpt-6-luna` は95%）、誤報0件（[結果](../docs/planning/contradiction-design.md#10-gpt-54-nano-での追試)）。
- 集計用に `scripts/compare_contradiction_models.py` を追加。比較方法とハッシュは結果を見る前に記録した。`src/` は変更なし。結果は `results/gpt-5.4-nano-contradiction-p3.jsonl`。
- **次回**: 欠損認識を難しくする設計に進むかを確認する。

## 2026-12-26 — `gpt-5.4-nano` との比較

- `gpt-5.4-nano-2026-03-17` で264件と774件を1回ずつ実行（約0.60ドル、形式の失敗0件）。正しい応答は232件と718件。矛盾の検知は10/18件と23/54件（[結果](../docs/planning/model-comparison.md)）。
- 不正解88件をすべて分類。コードの変更はなし。結果は `results/gpt-5.4-nano-p3.jsonl` と `results/gpt-5.4-nano-levels-p3.jsonl`。
- **次回**: 矛盾検知の1,080件を `gpt-5.4-nano` でも行うかを確認する。

## 2026-12-26 — 記号とIDの両方を認める再採点

- 採点器を 0.4.0 に更新（D-0020）。保存済みの全実行を再採点し、変わったのは取り違えの7件だけ。難易度つきの774件は、プロンプト 3 で771件が正しい応答（[結果](../docs/planning/difficulty-levels.md#採点器-040-での再採点)）。
- テスト237件が通過。Oracleと問題ファイルは変更なし。再採点の結果は `results/*-s4.jsonl`。
- **次回**: 比べるモデルを決める。

## 2026-12-26 — プロンプト 3 への切り替えと再測定

- 既定のプロンプトを 3 に変更（D-0019。2 の文面は変えずに残した）。264件は満点、774件は766件で正しい応答。矛盾の見落としは8件から1件に減少（[結果](../docs/planning/difficulty-levels.md#プロンプト-3-での再測定)）。約0.19ドル。
- テスト234件が通過。残る不正解8件のうち5件は、記号とIDの取り違え。
- **次回**: 取り違えの扱いと、次に調べることを確認する。

## 2026-12-26 — 矛盾検知の実験

- **変更内容**: `generate --level contradiction`、`evaluate --prompt-version`、`contradictions` を実装し、プロンプト 3 を追加。既定のプロンプトは 2 のまま。
- **確認結果**: テスト234件が通過。1,080件 × 2回（約0.40ドル）で、検知率はプロンプト 2 が66%、プロンプト 3 が95%。「答えが書いてあるから見落とす」という仮説は支持されなかった（[結果](../docs/planning/contradiction-design.md#9-結果)）。
- **注意点**: 名前の数の影響は、合計を述べる観測の影響と切り離せていない。
- **次回**: プロンプト 3 を標準にするかを確認する。

## 2026-12-26 — 矛盾検知の設計案

- 保存済みの応答を調べ、見落とした8件中7件で推論トークンが17〜33と少ないことを確認。[設計案](../docs/planning/contradiction-design.md)を Proposed で作成。
- 数式だけの試作324件で、矛盾の組が1通りになることをOracleで確認。コードの変更とAPIの実行はなし。
- **次回**: 設計案の承認後に実装する。

## 2026-12-26 — 難易度の段階と試行

- **変更内容**: 難易度の4軸、`dev` / `eval` の分割、枝刈り式のOracleを実装（ADR-0005、D-0016、D-0017）。`5P` を認め、同室がありうることを問題文に明記。サンプルとbaselineレポートを再生成。
- **確認結果**: テスト224件が通過。新旧のOracleは約13.9万件で一致。`gpt-6-luna` の774件（約0.14ドル）で不足事実は270/270件、矛盾検知は46/54件（[結果](../docs/planning/difficulty-levels.md)）。
- **注意点**: 矛盾の条件は、軸どおりに難しくならない場合がある（54件中12件）。試行の再現のため、生成器は変えていない。
- **次回**: 次の方向をユーザーに確認する。

## 2026-12-26 — Stage 2 実装レビューへの対応

- **変更内容**: 採点器 0.2.0、`rescore`、プロンプト 2 を実装。ADR-0003 §3 を承認に基づき改定し、ADR-0004 を更新（D-0014、D-0015）。サンプルとbaselineレポートを再生成。
- **確認結果**: テスト159件が通過。レビューの改変による誤受理はすべて0件。変更ごとの影響は[対応結果](../docs/planning/stage2-implementation-review.md#対応結果採点器-020プロンプト-2)。再評価は約0.04ドル。
- **注意点**: 各プロンプト1回の実行なので、1件単位の差を効果と読まない。
- **次回**: 難易度の設計を確認してから実装する。

## 2026-12-26 — Stage 2 実装レビューの引き継ぎ

- [Stage 2 実装レビュー](../docs/planning/stage2-implementation-review.md) に優先度、修正後の確認項目、再現コードを記録。保存応答の不決定100件に断定を追加しても95件が受理され、誤った単位の合成回答も94/94件が正解扱い。いずれも意図的な変更による採点器の検査。
- 掲載コードで根拠の最小一致145/164と十分性163/164も再現。次回はP0の回帰テストを優先する案。実装・保存結果の変更なし。D-0013 は Proposed のまま。

## 2026-12-26 — `gpt-6-luna` の試行評価

- `evaluate` に `--concurrency` を追加し、264件を評価（形式違反0件、約0.04ドル）。結果は[レポート](../examples/gpt-6-luna-report.md)、分析は[所見](../docs/planning/stage2-review.md)。
- ほぼ満点で難易度が不足。外した応答の多くは、伝えていない採点規則が原因。採点規則とプロンプトは未変更。
- **次回**: 所見 §4 の採否を確認してから修正する。応答の原本は `results/`（Git対象外）。

## 2026-12-26 — OpenAI APIの設定

- `.env`（Git対象外）と `.env.example` を作成。公式ドキュメントで対応パラメータを確認し、推論モデル向けにアダプタを修正。
- **次回**: `.env` にキーを記入後、`results/cases-seed42.jsonl`（264件）で評価する。ADR-0004 は評価後に再検討。

## 2026-12-26 — Stage 2: 採点器・baseline・モデル接続

- **変更内容**: ADR-0003 を承認に基づき Accepted に変更。採点器、指標集計、baseline 4種、OpenAI互換アダプタ、`evaluate` / `report` を実装。[ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) を Proposed で追加。
- **確認結果**: テスト121件が通過。seed 42 の264件でbaselineを評価し、[レポート](../examples/baseline-report.md)を作成。モデル接続は模擬サーバーでのみ確認。
- **残課題 / 次回**: 評価するモデルを決めて実行する。ADR-0004 の確認。

## 2026-12-26 — Stage 1 レビューへの対応と英語化

- **変更内容**: 生成器とOracleを 0.2.0 に更新。矛盾・不足事実・部屋名の手がかりに対照ペアを追加し、`tests/test_shortcuts.py` で回帰テスト化。条件付き回答の可否を候補式から独立させた。問題文とサンプルを英語化（D-0012）。
- **確認結果**: テスト71件が通過。seed 1001 の1,320ケースで生成器とOracleが全件一致。集計は[対応結果](../docs/planning/stage1-review.md#対応結果生成器-020)。
- **注意点**: 回帰テストが、箱の問題で1つの推測が両方の欠落に当たる組み合わせを検出し、修正した。ADR-0003 は改定したが Proposed のまま。
- **残課題 / 次回**: ADR-0003 と英語の問題文の確認後、Stage 2 へ進む。

## 2026-12-26 — Stage 1 評価の引き継ぎ

- [評価と改善案](../docs/planning/stage1-review.md)を追加し、掲載コマンドで2,800ケースの集計を再現。矛盾分類は2,800/2,800、不足事実の特定は算術・記録で各400/400、関係問題の最頻出規則は368/400。いずれも単純規則の部分評価。
- 記録問題で候補式により許容行動が変わる現象も再現。次回はレビューのP0と対照ペアを参照。実装変更・仕様決定なし。D-0011 は Proposed のまま。

## 2026-12-26 — Stage 1: 生成器とOracleの実装

- **目的**: ロードマップ Stage 1 の成果物を実装する。
- **変更内容**: `pyproject.toml`、`src/missingness_bench/`、`tests/`、`examples/sample-cases.jsonl` を作成。ADR-0003（Proposed）を追加し、関連文書を更新。
- **確認結果**: テスト50件が通過。シード1001の840ケースで生成器とOracleが全件一致。
- **注意点**: 目視確認で、注文問題の請求額の規則が形式制約から漏れていたことを発見し修正した。この種のずれは生成器とOracleの照合では検出できないため、問題文を追加するときは文面も読むこと。
- **残課題 / 次回**: ADR-0003 と問題文の確認後、Stage 2（採点器・baseline・アダプタ）へ進む。

## 2026-12-26 — ADR-0002: MVP評価スキーマ確定

- **目的**: Stage 1 実装前に `open-questions.md` のスキーマ論点を確定し、ADRとして記録する。
- **変更内容**:
  - [ADR-0002](../docs/architecture/decisions/0002-evaluation-schema.md) を作成（`action` 5種、`Pydantic v2`、`explanation` 任意、`ast` ベース軽量式同値判定、`confidence` と `confidence_source` の分離）。
  - [docs/spec/evaluation-schema.md](../docs/spec/evaluation-schema.ja.md)、[docs/README.md](../docs/README.ja.md) を更新。
  - [memory/decisions.md](./decisions.md)（D-0010）、[memory/open-questions.md](./open-questions.md)、[memory/project-state.md](./project-state.md) を更新。
- **残課題 / 次回**:
  - Stage 1 実装：`pyproject.toml`、`src/missingness_bench/schemas.py`、1ファミリー目の生成器・Oracle・テストの作成。

## 2026-12-26 — プロジェクト名を Missingness Bench へ改称

- **目的**: 既存の `AbsenceBench`（`arXiv:2506.11440`）との名称重複を解消するため、プロジェクト名・ディレクトリを `Missingness Bench`（`missingness-bench`）に統一する。
- **変更内容**:
  - ディレクトリを `absence-bench/` → `missingness-bench/` にリネーム。
  - `AGENTS.md`, `README.md`, `README.ja.md`, `docs/` 配下, `memory/` 配下のプロジェクト名・パッケージ名（`missingness_bench`）・CLIコマンド例を更新。
  - 原典企画書 `absence-bench-v0.1.md` と、先行研究 `AbsenceBench` への言及・履歴ログはそのまま保持。
- **決定事項**: D-0009 を `memory/decisions.md` に追記。
- **残課題 / 次回**:
  - Stage 1 準備（JSONスキーマ詳細の確定・ADR作成、または `pyproject.toml` / `schemas.py` の作成）。

## 2026-12-26 — 公開目的と研究展望の明文化

- 汎用研究としての公開目的を D-0008 と研究ノートに記録し、日英README、資料索引、研究の問いから参照できるようにした。
- 観測を固定して問いを変える評価と、未解決の記憶が探索に与える影響の実験は提案段階。MVPの仕様や未決事項に変更なし。

## 2026-12-26 — Stage 0: 先行研究・名称重複調査

- **目的**: 既存ベンチマークとの重複・差分および「Absence Bench」名称重複を調査し、`docs/research/related-work.md` に整理する。
- **変更内容**:
  - [docs/research/related-work.md](../docs/research/related-work.ja.md) を更新（`AbsenceBench`, `AbstentionBench`, `QuestBench`, `CLAMBER`, `CLARPAIR`, `ClarifyCodeBench`, `TruthfulQA/SimpleQA`, `Calibration/Selective Prediction` を比較整理）。
  - [memory/open-questions.md](./open-questions.md)、[memory/project-state.md](./project-state.md)、[docs/publication/release-checklist.md](../docs/publication/release-checklist.md) を更新。
- **重要な発見**:
  - 既存の **`AbsenceBench`**（`arXiv:2506.11440`, `harvey-fin/absence-bench`）が存在。テキスト列の欠落スパン検出（「逆 Needle-in-a-Haystack」）が対象で設計は異なるが、公開前にリネーム検討が必要。
  - 構造的に最も近い先行研究は **`QuestBench`**（未指定CSP）と **`CLARPAIR`**（最小ペア行動境界）。
- **残課題 / 次回**:
  - リネーム要否の判断、および Stage 1 準備（JSONスキーマ詳細の確定・ADR作成）。

## 2026-12-26 — 基盤ドキュメントとAI協業メモリの整備

- **目的**: Absence Bench プロジェクト推進の土台となるドキュメント群をディレクトリ分離して整備し、AI協業用の永続メモリを構築する。
- **変更内容**:
  - ルート入口: `AGENTS.md`, `README.md`, `README.ja.md` を作成。
  - `docs/`: `research/`, `spec/`, `architecture/`（ADR-0001含む）, `planning/`, `publication/` に分割し、索引 `docs/README.md` を作成。
  - `memory/`: `README.md`, `project-state.md`, `decisions.md`, `open-questions.md`, `glossary.md`, `session-log.md` を作成。
  - 原典企画書 `absence-bench-v0.1.md` は未変更のまま保持。
- **決定事項**: D-0006, D-0007 を `memory/decisions.md` に追記。
- **残課題 / 次回**:
  - [open-questions.md](./open-questions.md) の未決事項（特にスキーマ詳細・ライセンス・モデル選定）を整理。
  - Stage 0 の先行研究・名称重複調査、または Stage 1 の `pyproject.toml` / `schemas.py` 実装へ進む。
