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
| D-0007 | 2026-12-26 | ドキュメントは `docs/{research,spec,architecture,planning,publication}`、協業メモリは `memory/` に分離して管理する | Accepted | [docs/README.md](../docs/README.md) |
| D-0008 | 2026-12-26 | 特定業界に限定せず、分野横断で検証・再利用できる汎用研究として公開する。リーガルAIは応用例の一つ。 | Accepted | [研究の展望](../docs/research/research-vision.md) |
| D-0009 | 2026-12-26 | 既存 `AbsenceBench`（`arXiv:2506.11440`）との重複を避けるため、プロジェクト名・ディレクトリを **`Missingness Bench`**（`missingness-bench` / パッケージ名 `missingness_bench`）に改称する | Accepted | [related-work.md](../docs/research/related-work.md) |
| D-0010 | 2026-12-26 | MVP評価スキーマを確定：`action` 5種、`Pydantic v2`、`explanation` 任意、`ast` ベースの軽量式同値判定、`confidence` と `confidence_source` の分離 | Accepted | [ADR-0002](../docs/architecture/decisions/0002-evaluation-schema.md) |
| D-0011 | 2026-12-26 | Stage 1 の生成・Oracle規則：有限世界の全列挙、生成器との照合、許容行動の決め方、`"not_present"` | Accepted | [ADR-0003](../docs/architecture/decisions/0003-stage1-generation-and-oracle.md) |
| D-0012 | 2026-12-26 | モデルに提示する文章（観測・問い・カタログ）は英語とする（ユーザー指示） | Accepted | [ADR-0003](../docs/architecture/decisions/0003-stage1-generation-and-oracle.md) §9 |
| D-0013 | 2026-12-26 | Stage 2 の採点規則：指標の分母、欠損認識・行動・内容の分離、形式の扱い、OpenAI互換接続、Markdownレポート | Proposed（確認待ち） | [ADR-0004](../docs/architecture/decisions/0004-evaluation-and-scoring.md) |
