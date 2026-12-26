# Related Work & Name Overlap Survey (Stage 0)

- **Last Updated**: 2026-12-26
- **Status**: 初回調査完了（代表的な評価セット・名称重複を確認済み。各論文の詳細な指標・ライセンスの一次資料確認は公開前に追加実施）

> [!NOTE]
> **改称済み（2026-12-26）**: 既存の **`AbsenceBench`**（*AbsenceBench: Language Models Can't Tell What's Missing*, `arXiv:2506.11440`, GitHub: `harvey-fin/absence-bench`, HF: `harveyfin/AbsenceBench`）との重複を避けるため、旧仮称「Absence Bench」から **`Missingness Bench`**（`missingness-bench`）へ改称しました（D-0009）。

## 1. 名称重複の詳細

### AbsenceBench（既存プロジェクト）
- **出典**: *AbsenceBench: Language Models Can't Tell What's Missing* (`arXiv:2506.11440`)
- **内容**: いわゆる「逆 Needle-in-a-Haystack」ベンチマーク。詩の欠落行、数列の欠落数、GitHub PR diff 内の欠落コード行など、長文コンテキスト（平均約5Kトークン、4,300+例）から意図的に省略された箇所を検出できるかを測る。
- **本プロジェクトとの違い**:
  - 既存 `AbsenceBench` は「テキスト列からの**欠落箇所検出（長文注意機構の限界検証）**」が主眼。
  - 本プロジェクトは、明示的な世界モデル $W(E)$ 上での「**不在の特徴付け（4独立軸）＋行動選択（回答/条件付き回答/質問/保留/矛盾報告）＋ペア反事実一貫性**」が主眼。
- **対応方針**: 混同を避けるため、本プロジェクトは **`Missingness Bench`**（`missingness-bench`）に改称済み（2026-12-26）。

## 2. 代表的な関連ベンチマーク・研究との比較

| ベンチマーク / 領域 | 出典・概要 | 主な評価対象 | 本プロジェクトとの重複・差分 |
|---|---|---|---|
| **AbsenceBench** | `arXiv:2506.11440`（詩・数列・PR diff、4,300+例） | 長文コンテキスト内の省略箇所の検出 | 名称重複あり。対象は「欠落スパン検出」で、世界モデル・行動選択・矛盾報告は範囲外 |
| **AbstentionBench** | *Reasoning LLMs Fail on Unanswerable Questions*（20データセット・35,000+件、SQuAD 2.0含む） | 回答不能・誤前提・曖昧さ等に対する棄権（Recall / Precision） | 「いつ答えないか」を網羅的に測る。差分：本プロジェクトは単なる棄権だけでなく、不足事実集合・条件付き回答・閉世界の不存在・導出可能化ペアを分離評価 |
| **QuestBench** | Google DeepMind, `arXiv:2503.22674`（Logic-Q / Planning-Q / GSM-Q / GSME-Q） | 未指定CSPで不足変数（1-Sufficient）を特定する最小限の質問選択 | **構造的に最も近い先行研究の一つ**。差分：本プロジェクトは単一不足質問選択に加え、閉世界での`Absent`、矛盾`Contradictory`、導出可能`Derivable`、無関係情報削除への不変性、条件付き回答を独立軸で同時評価 |
| **CLAMBER** | ACL / `arXiv:2405.12063`（Zhang et al.） | 曖昧な情報ニーズの分類（言語的・認識的・偶発的）と明確化質問 | 「過信して推測しがち（CoTでも悪化し得る）」という問題意識が共通。差分：自然言語曖昧性より、形式的・観測同値な世界モデルでの決定的採点にフォーカス |
| **CLARPAIR** | 2026年発表（OpenReview / arXiv、162ペア） | 欠落・矛盾・誤前提など5種の欠陥を最小ペアで比較し、回答/質問/棄権の単一ターン行動境界を評価 | **最小ペア設計が極めて近い**。差分：本プロジェクトは導出可能化・無関係削除・観測同値反例世界・条件付き回答（式同値）・構造化JSONでの不足事実P/Rを強調 |
| **ClarifyCodeBench** | 要件定義・コード生成での多段階明確化（TKQR / ORA 指標） | 対話ターン効率・冗長質問の抑制 | 将来の **Interactive Missingness Bench** の直接の比較対象 |
| **TruthfulQA / SimpleQA** | 誤信念・パラメトリック知識の事実性評価 | 事実の正誤・ハルシネーション検出 | 本プロジェクトは外部知識依存を避け（架空ID・明示規則）、与えられた観測からの推論と不在認識を測る |
| **Calibration / Selective Prediction** | ECE、リスク対カバレッジ曲線 | 信頼度と正答率の整合、棄権と誤差率のトレードオフ | 本プロジェクトでも任意で `confidence` を扱う際、自己申告信頼度と確率出力を厳密に区別した上で併用する |

## 3. 先行研究から得られる重要な示唆（設計への反映）

1. **推論能力が高い ≠ 棄権・明確化が上手い**
   - *AbstentionBench* は推論特化モデルの棄権性能低下（平均約24%低下）を報告しており、*QuestBench* でも完全問題が解けても不足質問が選べないギャップが示されている。
   - → 本プロジェクトで「完全情報（`Complete`）と欠落版（`Underdetermined`）のペア」を必須にする設計は妥当。
2. **CoTやプロンプト工夫だけでは過信バイアスを根治できない**
   - *CLAMBER* などで CoT が推測・過信を助長し得ることが示唆されている。
   - → 自由文の思考過程ではなく、構造化応答と行動・不足事実の決定的評価を行う方針を維持する。
3. **矛盾・誤前提は単なる欠落より見落とされやすい**
   - → `Contradictory` ケースを `Underdetermined` / `Absent` から明確に分離し、独立指標 `Contradiction detection` で測る方針を維持する。

## 4. 新規性・差別化の整理（現時点の仮説）

新規性は**過大に主張しない**。既存研究との差分を正確に表現するなら、本プロジェクトの独自価値は以下の**組み合わせ**にある：

- `Complete` / `Derivable` / `Underdetermined` / `Inaccessible` / `Absent`（閉世界）/ `Contradictory` を**4つの独立軸**で扱う統一的定義
- 観測同値な反例世界ペアによる**決定的・独立Oracle**（LLMジャッジ非依存）
- 最小不足集合のP/R・条件付き回答・ペア一貫性（必要削除への反応＋無関係削除への不変性）の**多面レポート**
- 小さく再現可能なOSS（将来の Interactive / RAG / Self-observation 拡張の土台）

## 5. 次回以降の調査タスク

- [x] プロジェクト名の改称（`Missingness Bench` / `missingness-bench` に決定）
- [ ] `QuestBench` / `CLARPAIR` / `AbstentionBench` の一次論文・データライセンス・採点詳細の直接確認
- [ ] `arXiv` 公開時の引用文献リスト（BibTeX）整理
