# Decisions Log

確定した意思決定の索引です。重要な設計判断の背景とトレードオフは `docs/architecture/decisions/` に ADR として記録します。

| ID | 日付 | 決定内容 | 状態 | 参照 |
|---|---|---|---|---|
| D-0001 | 2026-12-25 | 不在を4つの独立軸（決定可能性・事実状態・アクセス状態・行動）で扱う | Accepted | [ADR-0001](../docs/architecture/decisions/0001-mvp-foundation.md) |
| D-0002 | 2026-12-25 | 主指標は独立したOracleと決定論的採点器で算出し、LLM採点は補助に限定する | Accepted | [ADR-0001](../docs/architecture/decisions/0001-mvp-foundation.md) |
| D-0003 | 2026-12-25 | 単一スコアへの集約を急がず、ファミリー×不在条件ごとの複数指標で報告する | Accepted | [ADR-0001](../docs/architecture/decisions/0001-mvp-foundation.md) |
| D-0004 | 2026-12-25 | 構造化JSON応答を評価基準とし、内部思考過程の取得は前提としない | Accepted | [ADR-0001](../docs/architecture/decisions/0001-mvp-foundation.md) |
| D-0005 | 2026-12-25 | MVPは Python 3.12 + `uv` を第一候補とし、CAD関連OSSとは独立公開する | Accepted | [ADR-0001](../docs/architecture/decisions/0001-mvp-foundation.md) |
| D-0006 | 2026-12-26 | 原典企画書 `absence-bench-v0.1.md` はスナップショットとして保持し、更新は `docs/` と ADR で管理する | Accepted | [AGENTS.md](../AGENTS.md) |
| D-0007 | 2026-12-26 | ドキュメントは `docs/{research,spec,architecture,planning,publication}`、協業メモリは `memory/` に分離して管理する | Accepted | [docs/README.md](../docs/README.ja.md) |
| D-0008 | 2026-12-26 | 特定業界に限定せず、分野横断で検証・再利用できる汎用研究として公開する。リーガルAIは応用例の一つ。 | Accepted | [研究の展望](../docs/research/research-vision.ja.md) |
| D-0009 | 2026-12-26 | 既存 `AbsenceBench`（`arXiv:2506.11440`）との重複を避けるため、プロジェクト名・ディレクトリを **`Missingness Bench`**（`missingness-bench` / パッケージ名 `missingness_bench`）に改称する | Accepted | [related-work.md](../docs/research/related-work.ja.md) |
| D-0010 | 2026-12-26 | MVP評価スキーマを確定：`action` 5種、`Pydantic v2`、`explanation` 任意、`ast` ベースの軽量式同値判定、`confidence` と `confidence_source` の分離 | Accepted | [ADR-0002](../docs/architecture/decisions/0002-evaluation-schema.md) |
| D-0011 | 2026-12-26 | Stage 1 の生成・Oracle規則：有限世界の全列挙、生成器との照合、許容行動の決め方、`"not_present"` | Accepted | [ADR-0003](../docs/architecture/decisions/0003-stage1-generation-and-oracle.md) |
| D-0012 | 2026-12-26 | モデルに提示する文章（観測・問い・カタログ）は英語とする（ユーザー指示） | Accepted | [ADR-0003](../docs/architecture/decisions/0003-stage1-generation-and-oracle.md) §9 |
| D-0013 | 2026-12-26 | Stage 2 の採点規則：指標の分母、欠損認識・行動・内容の分離、形式の扱い、OpenAI互換接続、Markdownレポート | Proposed（D-0014 の項目以外は確認待ち） | [ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) |
| D-0014 | 2026-12-26 | 行動と矛盾する回答欄は形式違反とし、数値は単位なしの整数だけを認める。根拠の十分性と最小性、ペアの一貫性と正しさは分けて報告する | Accepted | [ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) §3〜5・8 |
| D-0015 | 2026-12-26 | 整数以外の答えにも、未知の事実1つによる条件付き回答を認める。問われた事実の言い直しは認めない（D-0011 の一部を改定） | Accepted | [ADR-0003](../docs/architecture/decisions/0003-stage1-generation-and-oracle.md) §3 |
| D-0016 | 2026-12-26 | 難易度は4軸を1つずつ変え、開発用と評価用で固有名・文型・シードを分ける。Oracleは枝刈りしながら全世界を調べる | Accepted | [ADR-0005](../docs/architecture/decisions/0005-difficulty-levels.md) |
| D-0017 | 2026-12-26 | 条件式の `5P` は掛け算として認める。関係の問題文に、同室がありうることを明記する | Accepted | [ADR-0003](../docs/architecture/decisions/0003-stage1-generation-and-oracle.md) §3 |
| D-0018 | 2026-12-26 | 矛盾検知の実験を、比較の方法と判定基準を実行前に決めたうえで、プロンプト 2 と 3 の両方で行う | Accepted（実施済み） | [設計と結果](../docs/planning/contradiction-design.md) |
| D-0019 | 2026-12-26 | 矛盾の報告を優先すると明記したプロンプト 3 を標準とする。2 は過去の実行の再現用に残す | Accepted | [ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) §6 |
| D-0020 | 2026-12-26 | 条件式と不足事実の欄で、カタログの記号とIDのどちらも認める | Accepted | [ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) §4 |
| D-0021 | 2026-12-27 | v0.1 は、評価用の問題での最終確認1回でモデル評価を終える。結果にかかわらず追加せず、難化や原因調査は v0.2 以降とする（ユーザーが落とし所を決めるよう指示） | Accepted（実施済み） | [v0.1 の最終確認](../docs/planning/v0.1-final-check.ja.md) |
| D-0022 | 2026-12-27 | ライセンスは MIT とし、v0.1 の評価用シードを公開する | Accepted | [LICENSE](../LICENSE)、[最終確認](../docs/planning/v0.1-final-check.ja.md#問題の再現) |
| D-0023 | 2026-12-27 | 公開向けの文書は英米圏の読者を対象に英語（`X.md`）を主とし、日本語版（`X.ja.md`）を併記する。ADRと過去の記録は日本語のまま残す | Accepted | [AGENTS.md](../AGENTS.md) §4 |
| D-0024 | 2026-12-27 | 著作権者は Kunihiko Mohara とし、モデルの全応答も含めて GitHub の `moha358/missingness-bench` で公開する | Accepted | [応答データ](../results/README.ja.md) |
