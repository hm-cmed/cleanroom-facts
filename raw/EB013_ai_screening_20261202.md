# EB 新規カード提案：AI（LLM）によるスクリーニング支援（仮 ID：EB-013）

作成：2026-12-02。EB_011（スクリーニングの二重化）の作り直しに先立ち、「最近の AI によるスクリーニングの結果」を根拠カード化するための提案パッケージ。取り込み・登録はレポジトリ側の通常手順（承認票＋チャット承認）に委ねる。本ファイルは EB1_evidence_methods.md には未統合。

なお、EB1 の引き継ぎメモ §4 では「EB_016（AIスクリーニング）は報告規範の公開状況が確定してから着手する」とされていた。本提案は、その後に出た査読済みの方法論的系統的レビュー（SRC-5516、CC BY）を主出典としてカード化が可能になったと判断したものである。動画テーマとの対応づけはレポジトリ側の判断に委ねる。

## 1. 出典の選定と理由

### 主出典（採用）：Laignelot et al. 2026（SRC-5516）

- LLM の性能をレビューの各工程で評価した研究を集めた、方法論的系統的レビュー（PROSPERO 登録 CRD42024594795）。このテーマで査読誌に載った系統的レビューとして現時点で最も包括的（研究63件・性能評価148件、検索は2025年1月14日まで）。
- タイトル・抄録スクリーニングについて、感度・特異度に相当する一致率（陽性一致率 PPA／陰性一致率 NPA）の中央値と四分位範囲を本文の表（Table 3）と結果節で確認できる。
- ライセンスは論文自体に CC BY 4.0 の表示があり OPEN。全文（出版社 PDF）を直接読んで数値を検証できた。

### 裏づけ（採用）：Delgado-Chaves et al. 2025（SRC-5517）

- 主出典のレビューは作業量の削減を定量していないため、作業量については一次評価研究を裏づけに使う。既存レビュー3件・文献6,469件相当（4,662／1,741／66件）に対して18の LLM を当てた大規模な一次評価で、1人分のスクリーニング作業の削減幅を本文（Discussion）で確認できる。
- ライセンスは PMC の論文ページに CC BY 4.0 の表示があり OPEN。

### 検討したが採用しなかった候補

- **Xie C et al. Performance of Large Language Models in Automated Medical Literature Screening: A Systematic Review and Meta-Analysis. J Evid Based Med. 2026（DOI: 10.1111/jebm.70166）**：診断精度のメタ解析で統合感度0.92・特異度0.94と魅力的だが、誌面版（2026年9月号）のライセンス表示と全文での数値検証が本作業では確定できず（自由に読めるのは medRxiv プレプリント版）、主出典にしなかった。
- **Tran VT et al.（GPT-3.5 のスクリーニング評価、5レビュー・22,666件、統合感度97.1%・特異度37.7%、シミュレーションで作業量65%減）**：単一の旧世代モデル（GPT-3.5）の評価であり、掲載誌（Annals of Internal Medicine）は CC BY ではなく全文の開放的な検証もできないため不採用。
- **Lieberum J-L et al. J Clin Epidemiol. 2025;181:111746（CC BY）**：スコーピングレビューで分野の地図としては良いが、スクリーニング性能の統合値を持たないため不採用。
- **J Med Artif Intell の LLM スクリーニング メタ解析（AME 刊）**：自作ツールの開発と混在し、AME 誌のライセンスは CC BY-NC-ND 系で RESTRICTED 扱いになるため不採用。

### 重複照合

- SRC-5516（DOI: 10.1016/j.jclinepi.2026.112221、PMID: 41831731）と SRC-5517（DOI: 10.1073/pnas.2411962122、PMID: 39761403、PMCID: PMC11745399）は、EB-001〜012 の既存出典（SRC-5500〜5515）の DOI・PMID と重複しないことを確認した。
- 利用者の未発表のレビューデータは一切使っていない。

## 2. 出典表（追加分）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-5516 | Laignelot F, Martin GL, Ossman M, Pingeon O, Boubaker A, Picovschi E, Kim J, Tannier X, Cohen JF, Dechartres A. Large language models show promising performance for some systematic review tasks but call for cautious implementation: a systematic review. Journal of Clinical Epidemiology. 2026;194:112221 | 10.1016/j.jclinepi.2026.112221 | 41831731 | CC BY 4.0（論文自体に「© 2026 The Author(s). Published by Elsevier Inc. This is an open access article under the CC BY license」と表示） | B | OPEN | EB-013 |
| SRC-5517 | Delgado-Chaves FM, Jennings MJ, Atalaia A, Wolff J, Horvath R, Mamdouh ZM, Baumbach J, Baumbach L. Transforming literature screening: The emerging role of large language models in systematic reviews. Proceedings of the National Academy of Sciences of the United States of America. 2025;122(2):e2411962122 | 10.1073/pnas.2411962122 | 39761403 | CC BY 4.0（PMC11745399 の license 表示） | B | OPEN | EB-013（裏づけ） |

## 3. 事実カード（YAML、仮 ID：EB-013）

```yaml
- id: EB-013
  domain: EB
  subdomain: レビュー論文の作成
  assertion:
    plain_statement_ja: システマティックレビューのタイトル・抄録スクリーニングに大規模言語モデル（LLM）を使う方法の評価が進んでいる。LLMの性能を人間のレビュアーと比べた研究を集めた方法論的系統的レビュー（研究63件、性能評価148件、うちタイトル・抄録スクリーニングは78件）では、人間が採用とした文献をLLMも採用とする割合（感度に相当する陽性一致率）の中央値は0.92（四分位範囲0.69〜0.98）、人間が除外とした文献をLLMも除外とする割合（特異度に相当する陰性一致率）の中央値は0.89（同0.72〜0.95）だった。ばらつきは大きく、モデルの世代でも差があり、陰性一致率の中央値はGPT-4より後の世代で0.91、それ以前の世代で0.58だった。作業量については、既存のレビュー3件で18のLLMを試した評価研究で、LLMと判断が食い違う文献と分類できなかった文献だけを人間が読む形にすると、1人分のスクリーニング作業がレビューごとに平均40〜92%減り、モデルごとの幅を含めた全体では33〜93%の削減だった。ただしLLMの出力は同じ指示でも再現性が保証されず、関連する文献を見落とすこともある。著者らは、LLMは人間のレビュアーのうち1人の代わりにはなりうるが、検証と人間の監視のもとで使う補助として位置づけており、二重スクリーニングをそのまま置き換える段階にはないとしている。
    condition:
      region: 国際
      対象: 研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5516
    source: 'Laignelot F, Martin GL, Ossman M, Pingeon O, Boubaker A, Picovschi E, Kim J, Tannier X, Cohen JF, Dechartres A. Large language models show promising performance for some systematic review tasks but call for cautious implementation: a systematic review. Journal of Clinical Epidemiology. 2026;194:112221'
    doi: 10.1016/j.jclinepi.2026.112221
    pmid: '41831731'
    pmcid: null
    url: https://doi.org/10.1016/j.jclinepi.2026.112221
    source_license: CC BY 4.0（論文自体に「© 2026 The Author(s). Published by Elsevier Inc. This is an open access article under the CC BY license（creativecommons.org/licenses/by/4.0）」と表示）
    legal_basis: B
    source_class: OPEN
    corroboration: '作業量の削減幅（レビューごとに平均40〜92%、全体で33〜93%）は、既存レビュー3件（文献4,662件・1,741件・66件）で18のLLMを評価した一次研究 Delgado-Chaves FM et al. Proc Natl Acad Sci U S A. 2025（SRC-5517、CC BY 4.0）で裏づけられる。同研究では、採用・除外基準の文言を事前に整えることで性能が上がることも示されている'
  uncertainty: '陽性一致率・陰性一致率は、人間の判定を基準とした一致の指標であり、正解との一致（精度そのもの）ではない。中央値のもとになった評価は方法も報告もばらばらで、四分位範囲が広い。主出典のレビュー自体の限界として、同じ研究に複数の評価がある場合は最も高い陽性一致率の評価を選んだことによる楽観バイアスと、報告バイアスの可能性が著者らによって挙げられている。対象研究のバイアスリスクは、少なくとも1領域が高リスクと判定されたものが25%、不明が57%だった。検索は2025年1月14日までで、モデルの進歩が速い分野のため数値はその時点の姿である。作業量の削減幅は一次研究1件（レビュー3件、その1件は文献66件と小規模）に基づく。数値の確認箇所は本提案ファイル §4 に記録した。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-02'
    verifier: null
    verified_at: null
    status: draft
```

## 4. 数値の全文検証記録（2026-12-02）

### SRC-5516（Laignelot et al. 2026、出版社 PDF 全文で確認）

- 研究63件・定量研究52件・性能評価148件：Results §3.1（5,408件から重複除去後3,889件、最終的に63件を選定）と Table 2、および §3.3（定量研究52件で148件の評価）。
- タイトル・抄録スクリーニング78件（53%）：§3.3.1 と Table 2。
- 陽性一致率の中央値0.92（IQR 0.69〜0.98）、陰性一致率の中央値0.89（IQR 0.72〜0.95）：§3.4.1 本文と Table 3（評価78件のうち69件が一致率を報告）。
- 世代差（陰性一致率：後世代0.91［0.85〜0.96］対 旧世代0.58［0.40〜0.87］）：§3.4.1 本文と Table 3。
- 対象研究のバイアスリスク（高リスク25%・不明57%・全領域低リスク19%）：§3.2。
- 留保（再現性が保証されないこと、ハルシネーション、楽観バイアス・報告バイアスの可能性、検索期限2025年1月14日）：Discussion および Limitations、Methods §2.1。
- ライセンス：論文1ページ目に CC BY 4.0 の表示を確認。書誌（誌名・巻・論文番号112221・著者・DOI）は PubMed（PMID: 41831731）とも照合した。PMCID は PubMed レコードに表示がなく null とした。

### SRC-5517（Delgado-Chaves et al. 2025、PMC 全文で確認）

- レビュー3件の文献数（4,662件・1,741件・66件）と採用数：Table 1 と抄録。
- 作業量の削減（レビューごとに平均92%［368件対4,662件］・88%［202件対1,741件］・40%［40件対66件］、モデルごとの幅89〜93%・83〜90%・33〜56%、全体の結論として33〜93%）：Discussion（本文）。
- 採用・除外基準の文言を整えると性能が上がること、関連文献が除外されうること：Discussion（本文）。
- ライセンス：PMC の論文ページに「Creative Commons Attribution License 4.0 (CC BY)」の表示を確認。書誌（PMID: 39761403、PMCID: PMC11745399、DOI）は PubMed・PMC で照合した。

## 5. 未解決事項

1. **仮 ID の確定**：EB-013 は仮置きである。EB1 §3-4 では EB-008 の分割先として EB-013 の番号が言及された経緯があり、取り込み側で番号の重なりがないか確認をお願いしたい（重なる場合は次の空き番号へずらす）。
2. **SRC-5516 の PMCID**：PubMed レコードに PMCID の表示がなく null とした。登録時に PMC 収載状況の再確認をお願いしたい。
3. **動画テーマとの対応**：EB1 §4 のメモでは AI スクリーニングは動画テーマ EB_016 に対応づけられていた。本カードを EB_011 の作り直し（スクリーニング二重化の動画への AI 追加）に使うか、独立テーマに使うかは本人の判断事項として残す。
