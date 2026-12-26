# AI Collaboration Memory

このディレクトリは、複数のセッションや複数のAIエージェント・人間が **Missingness Bench** で一貫して協業するための**永続メモリ**です。

## ファイル一覧と責務

| ファイル | 役割 | 更新頻度 |
|---|---|---|
| [project-state.md](./project-state.md) | 現在のフェーズ・達成状況・ブロッカー・次のアクション | 毎セッション |
| [decisions.md](./decisions.md) | 確定した意思決定の索引（詳細はADRへリンク） | 決定時 |
| [open-questions.md](./open-questions.md) | 未確定事項・検証・ユーザー判断が必要な論点 | 随時 |
| [glossary.md](./glossary.md) | 日英用語・操作的定義の統一辞書 | 用語追加時 |
| [session-log.md](./session-log.md) | セッション単位の簡潔な作業ログ・引き継ぎ | 毎セッション |

## 運用ルール

1. **短く・最新に保つ**: 詳細な仕様は `docs/` に書き、`memory/` には要約とリンクを置く（二重管理を避ける）。
2. **推測を書かない**: 確定していないことは `decisions.md` ではなく `open-questions.md` に入れる。
3. **履歴を消さない**: `decisions.md` で方針変更があった場合は旧決定を上書きせず、`Superseded` と記して新決定を追加する。
4. **秘匿情報を書かない**: APIキー、トークン、顧客データ、個人情報は絶対に記録しない。
5. **作業開始時**: `project-state.md` と `open-questions.md` を最初に確認する。
