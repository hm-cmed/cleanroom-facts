<!-- 取り込み用の写し：出典番号を SRC-4976〜4984 → SRC-5712〜5720 に機械的に置き換えた（原本は raw/IN_crc_screening_20261206.md） -->
# 大腸がん検診の深掘り資料 — 事実カード登録パッケージ（2026-12-06）

## 冒頭メモ（取り込み側への申し送り）

- 本パッケージは、2026-12-06 の調査（日本の大腸がん死亡の動向、米国の死亡率低下と検診の寄与、内視鏡検診の無作為化試験エビデンス）で新たに集めた根拠資料を、IN章（大腸癌）の事実カードとして登録するための raw Markdown です。
- **カード番号（IN-115〜IN-122）と出典番号（SRC-5712〜SRC-5720）はすべて仮番号**です。ローカルミラー（repo_current2）の IN章の最大番号 IN-114、出典マスターの最大番号 SRC-4975 の続きとして付けました。実リポジトリの現行最大番号と照合のうえ、正式番号への振り直しをお願いします（振り直した場合は出典表・引き継ぎ内の番号も同じ対応表で置換してください）。
- 既存カードとの関係：日本の直近の絶対数（2023年罹患154,039例・2024年死亡54,416人）は既存の IN-054 に収載済みのため、新規カードでは重複させていません。新規8枚は「長期の動向（実数と年齢調整率）」「米国の低下と検診の寄与」「検診方式ごとの無作為化試験エビデンス」に限っています。
- 出典の重複確認：候補9出典すべてについて、DOI・PMID で出典マスター（2,360件）と照合し、既存登録はありませんでした（Edwards・Siegel 等の同姓の別論文のみヒットし、いずれも別出典です）。
- curriculum の2欄（core_curriculum・kokushi）は、同じ大腸がん検診の既存カード IN-056 の値を仮置きしました。登録表での確認をお願いします（未解決事項1）。

## カード

```yaml
- id: IN-115
  domain: IN
  subdomain: 大腸癌
  assertion:
    plain_statement_ja: 日本の大腸がんの罹患数と死亡数は長期に増加している。罹患数は1975年の約1.8万人から2019年には155,625例（男性87,872例、女性67,753例）となり部位別で最も多く、死亡数は2022年に53,088人（男性28,099人、女性24,989人）で、女性ではがん死亡の第1位である。国立がん研究センターは、増加の背景に高齢化を挙げている。
    condition:
      region: 日本
      guideline: null
    differential: null
    common_misconception: 年齢調整死亡率も増え続けている
  provenance:
    source_ref: SRC-5712
    source: 国立がん研究センターがん対策研究所『大腸がんファクトシート 2024』第2章「日本の大腸がん罹患・死亡の動向」
    doi: null
    pmid: null
    pmcid: null
    url: https://www.ncc.go.jp/jp/icc/crcfactsheet/index.html
    source_license: 国立がん研究センターのウェブサイト利用条件に従う（要確認）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
    id_check:
      checked_at: '2026-12-06'
      doi_resolved: false
      pmid_matched: null
      license_from_crossref: null
      notes: 識別子なし（公的資料）。ページ本文で数値を確認（2026-12-06）
  uncertainty: 直近の絶対数（2023年罹患154,039例・2024年死亡54,416人）は既存カード IN-054 に収載済みのため、本カードではファクトシート掲載の年次（2019年罹患・2022年死亡）を用いた。
  curriculum:
    core_curriculum: 'PS-03-04-14 (id: JkxnuYE)；TBL-01-00-650 (id: Jlvnmc0)；TBL-02-07-020 (id: JlAKpkk)'
    kokushi: 医学各論 Ⅵ-3-C-②（結腸癌、a）；医学各論 Ⅵ-4-C-①（直腸癌、a）
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: IN-116
  domain: IN
  subdomain: 大腸癌
  assertion:
    plain_statement_ja: 日本の大腸がんの年齢調整死亡率は1990年代半ばをピークに緩やかに低下し、1995年の人口10万人あたり18.5人から2017年には15.8人となった（男性24.4→20.5人、女性14.1→11.8人）。ただし、米国や英国のような明らかな減少傾向はみられない。
    condition:
      region: 日本
      guideline: 大腸内視鏡スクリーニングとサーベイランスガイドライン
    differential: null
    common_misconception: 大腸がん死亡は率でも増え続けている
  provenance:
    source_ref: SRC-5713
    source: 日本消化器内視鏡学会『大腸内視鏡スクリーニングとサーベイランスガイドライン』背景知識1「大腸がんの疫学」（消化器内視鏡 2020;62(8)）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.jstage.jst.go.jp/article/gee/62/8/62_1519/_html/-char/en
    source_license: © 日本消化器内視鏡学会（要確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
    id_check:
      checked_at: '2026-12-06'
      doi_resolved: false
      pmid_matched: null
      license_from_crossref: null
      notes: 識別子なし（学会ガイドライン）。J-STAGE 掲載本文で数値を確認（2026-12-06）
  uncertainty: 年齢調整死亡率は昭和60年モデル人口による。直近単年（2022年以降）の年齢調整死亡率の具体値は本出典では確認できていない。
  curriculum:
    core_curriculum: 'PS-03-04-14 (id: JkxnuYE)；TBL-01-00-650 (id: Jlvnmc0)；TBL-02-07-020 (id: JlAKpkk)'
    kokushi: 医学各論 Ⅵ-3-C-②（結腸癌、a）；医学各論 Ⅵ-4-C-①（直腸癌、a）
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: IN-117
  domain: IN
  subdomain: 大腸癌
  assertion:
    plain_statement_ja: 米国の大腸がんの年齢調整死亡率は長期に大きく低下し、SEER統計では1975年の人口10万人あたり28.08人から2023年には12.67人となった。
    condition:
      region: 米国
      guideline: null
    differential: null
    common_misconception: 米国の大腸がん死亡数（実数）も大きく減っている
  provenance:
    source_ref: SRC-5714
    source: 'National Cancer Institute, SEER Program. Cancer Stat Facts: Colorectal Cancer'
    doi: null
    pmid: null
    pmcid: null
    url: https://seer.cancer.gov/statfacts/html/colorect.html
    source_license: 米国政府資料（パブリックドメイン）
    legal_basis: B
    source_class: GOV_US
    corroboration: 米国がん協会『Colorectal Cancer Facts & Figures 2023-2025』では、年齢調整死亡率は1970年29.2人から2020年12.6人へ57%低下したとされる。
    id_check:
      checked_at: '2026-12-06'
      doi_resolved: false
      pmid_matched: null
      license_from_crossref: null
      notes: 識別子なし（公的統計ページ）。ページ本文で数値を確認（2026-12-06）
  uncertainty: 米国の絶対死亡数は人口増・高齢化のため5万人台で推移しており、「大幅な減少」は年齢調整死亡率（率）の話である。
  curriculum:
    core_curriculum: 'PS-03-04-14 (id: JkxnuYE)；TBL-01-00-650 (id: Jlvnmc0)；TBL-02-07-020 (id: JlAKpkk)'
    kokushi: 医学各論 Ⅵ-3-C-②（結腸癌、a）；医学各論 Ⅵ-4-C-①（直腸癌、a）
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: IN-118
  domain: IN
  subdomain: 大腸癌
  assertion:
    plain_statement_ja: 米国のモデル解析では、1975年から2000年にかけての大腸がん死亡率の低下（26%）のうち、53%が検診、35%が危険因子の変化、12%が治療の改善に帰属すると推定された。
    condition:
      region: 米国
      guideline: null
    differential: null
    common_misconception: 死亡率低下の主因は治療の進歩である
  provenance:
    source_ref: SRC-5716
    source: Edwards BK, Ward E, Kohler BA, et al. Annual report to the nation on the status of cancer, 1975-2006, featuring colorectal cancer trends and impact of interventions (risk factors, screening, and treatment) to reduce future rates. Cancer. 2010;116(3):544-573
    doi: 10.1002/cncr.24760
    pmid: '19998273'
    pmcid: PMC3619726
    url: https://pubmed.ncbi.nlm.nih.gov/19998273/
    source_license: © American Cancer Society（PMCで全文公開）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
    id_check:
      checked_at: '2026-12-06'
      doi_resolved: true
      pmid_matched: true
      license_from_crossref: null
      notes: DOI・PMID・PMCID を PubMed レコードで照合（2026-12-06）
  uncertainty: マイクロシミュレーションによるモデル推定であり、実測値ではない。帰属割合は反実仮想（介入がなかった場合）の仮定に依存する。
  curriculum:
    core_curriculum: 'PS-03-04-14 (id: JkxnuYE)；TBL-01-00-650 (id: Jlvnmc0)；TBL-02-07-020 (id: JlAKpkk)'
    kokushi: 医学各論 Ⅵ-3-C-②（結腸癌、a）；医学各論 Ⅵ-4-C-①（直腸癌、a）
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: IN-119
  domain: IN
  subdomain: 大腸癌
  assertion:
    plain_statement_ja: 米国のモデル解析では、1975年から2020年に回避された大腸がん死亡940,000件のうち、79%が検診と前がんポリープの切除・早期発見に、21%が治療の進歩に帰属すると推定された。
    condition:
      region: 米国
      guideline: null
    differential: null
    common_misconception: 回避された死亡の79%が検診によることは実測で示された
  provenance:
    source_ref: SRC-5717
    source: Goddard KAB, Feuer EJ, Mandelblatt JS, et al. Estimation of Cancer Deaths Averted From Prevention, Screening, and Treatment Efforts, 1975-2020. JAMA Oncol. 2025;11(2):162-167
    doi: 10.1001/jamaoncol.2024.5381
    pmid: '39636625'
    pmcid: PMC11622066
    url: https://pubmed.ncbi.nlm.nih.gov/39636625/
    source_license: PMCで全文公開（ライセンス表示は要確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
    id_check:
      checked_at: '2026-12-06'
      doi_resolved: true
      pmid_matched: true
      license_from_crossref: null
      notes: DOI・PMID・PMCID を PubMed レコードで照合（2026-12-06）
  uncertainty: CISNETモデルによる推定であり実測値ではない。IN-118（Edwards 2010）とは対象期間と分母（死亡率の低下幅か、回避された死亡数か）が異なるため、53%と79%を単純に比較することはできない。
  curriculum:
    core_curriculum: 'PS-03-04-14 (id: JkxnuYE)；TBL-01-00-650 (id: Jlvnmc0)；TBL-02-07-020 (id: JlAKpkk)'
    kokushi: 医学各論 Ⅵ-3-C-②（結腸癌、a）；医学各論 Ⅵ-4-C-①（直腸癌、a）
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: IN-120
  domain: IN
  subdomain: 大腸癌
  assertion:
    plain_statement_ja: S状結腸鏡による検診は、4つの無作為化比較試験の統合解析（対象274,952人、15年追跡）で、大腸がんの罹患率比0.79（95%信頼区間0.75〜0.83）、死亡率比0.80（95%信頼区間0.72〜0.88）と、罹患と死亡のいずれも低下させた。効果は主に遠位結腸にみられ、女性では死亡の低下が有意ではなかった（死亡率比0.91、95%信頼区間0.77〜1.17）。
    condition:
      region: 欧米
      guideline: null
    differential: null
    common_misconception: 内視鏡検診の効果は近位結腸でも同様に示されている
  provenance:
    source_ref: SRC-5719
    source: 'Juul FE, Cross AJ, Schoen RE, et al. 15-Year Benefits of Sigmoidoscopy Screening on Colorectal Cancer Incidence and Mortality: A Pooled Analysis of Randomized Trials. Ann Intern Med. 2022;175(11):1525-1533'
    doi: 10.7326/M22-0835
    pmid: '36215714'
    pmcid: null
    url: https://pubmed.ncbi.nlm.nih.gov/36215714/
    source_license: © American College of Physicians（要確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
    id_check:
      checked_at: '2026-12-06'
      doi_resolved: true
      pmid_matched: true
      license_from_crossref: null
      notes: DOI・PMID を PubMed レコードで照合（2026-12-06）
  uncertainty: 対象は55〜64歳で、受診率は試験により58〜84%だった。全死亡の低下は2%と小さい。
  curriculum:
    core_curriculum: 'PS-03-04-14 (id: JkxnuYE)；TBL-01-00-650 (id: Jlvnmc0)；TBL-02-07-020 (id: JlAKpkk)'
    kokushi: 医学各論 Ⅵ-3-C-②（結腸癌、a）；医学各論 Ⅵ-4-C-①（直腸癌、a）
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: IN-121
  domain: IN
  subdomain: 大腸癌
  assertion:
    plain_statement_ja: 全大腸内視鏡による検診への招待は、NordICC試験（55〜64歳84,585人、招待群の受診率42%）の10年追跡で、大腸がん罹患のリスク比0.82（95%信頼区間0.70〜0.93）と罹患を低下させたが、大腸がん死亡のリスク比は0.90（95%信頼区間0.64〜1.16）で有意な低下は示されず、全死亡にも差はなかった。
    condition:
      region: 欧州
      guideline: null
    differential: null
    common_misconception: 全大腸内視鏡検診は大腸がん死亡を半分にすることが無作為化試験で示された
  provenance:
    source_ref: SRC-5718
    source: Bretthauer M, Løberg M, Wieszczy P, et al. Effect of Colonoscopy Screening on Risks of Colorectal Cancer and Related Death. N Engl J Med. 2022;387(17):1547-1556
    doi: 10.1056/NEJMoa2208375
    pmid: '36214590'
    pmcid: null
    url: https://pubmed.ncbi.nlm.nih.gov/36214590/
    source_license: © Massachusetts Medical Society
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
    id_check:
      checked_at: '2026-12-06'
      doi_resolved: true
      pmid_matched: true
      license_from_crossref: null
      notes: DOI・PMID を PubMed レコードおよび NEJM 掲載本文で照合（2026-12-06）
  uncertainty: 実際に受診した人に限った調整解析では大腸がん死亡のリスク比0.50（95%信頼区間0.27〜0.77）だったが、受診した人という自己選択された集団の比較であり、効果を過大評価しうる。15年追跡の解析が予定されている。
  curriculum:
    core_curriculum: 'PS-03-04-14 (id: JkxnuYE)；TBL-01-00-650 (id: Jlvnmc0)；TBL-02-07-020 (id: JlAKpkk)'
    kokushi: 医学各論 Ⅵ-3-C-②（結腸癌、a）；医学各論 Ⅵ-4-C-①（直腸癌、a）
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: IN-122
  domain: IN
  subdomain: 大腸癌
  assertion:
    plain_statement_ja: グアヤック法便潜血検査による検診は、4つの無作為化比較試験の統合（コクランレビュー、対象32万人超）で、大腸がん死亡の相対リスクを0.84（95%信頼区間0.78〜0.90）に低下させたが、全死亡には差がなかった（相対リスク1.00）。
    condition:
      region: 欧米
      guideline: null
    differential: null
    common_misconception: 便潜血検査には大腸がん死亡を減らす効果はない
  provenance:
    source_ref: SRC-5720
    source: 'Hewitson P, Glasziou P, Watson E, Towler B, Irwig L. Cochrane systematic review of colorectal cancer screening using the fecal occult blood test (hemoccult): an update. Am J Gastroenterol. 2008;103(6):1541-1549'
    doi: 10.1111/j.1572-0241.2008.01875.x
    pmid: '18479499'
    pmcid: null
    url: https://pubmed.ncbi.nlm.nih.gov/18479499/
    source_license: © The American College of Gastroenterology／Cochrane（要確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
    id_check:
      checked_at: '2026-12-06'
      doi_resolved: true
      pmid_matched: true
      license_from_crossref: null
      notes: DOI・PMID を PubMed レコードで照合（2026-12-06）
  uncertainty: 免疫法便潜血検査（FIT）自体を対象に大腸がん死亡を評価した大規模な無作為化比較試験の完了報告はない。日本の対策型検診で用いられるのは免疫法である。
  curriculum:
    core_curriculum: 'PS-03-04-14 (id: JkxnuYE)；TBL-01-00-650 (id: Jlvnmc0)；TBL-02-07-020 (id: JlAKpkk)'
    kokushi: 医学各論 Ⅵ-3-C-②（結腸癌、a）；医学各論 Ⅵ-4-C-①（直腸癌、a）
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-5712 | 国立がん研究センターがん対策研究所『大腸がんファクトシート 2024』 | なし | なし | 国立がん研究センターのウェブサイト利用条件に従う（要確認） | B | GOV_JP | IN-115 |
| SRC-5713 | 日本消化器内視鏡学会『大腸内視鏡スクリーニングとサーベイランスガイドライン』（消化器内視鏡 2020;62(8)） | なし | なし | © 日本消化器内視鏡学会（要確認） | B | RESTRICTED | IN-116 |
| SRC-5714 | National Cancer Institute, SEER Program. Cancer Stat Facts: Colorectal Cancer | なし | なし | 米国政府資料（パブリックドメイン） | B | GOV_US | IN-117 |
| SRC-5715 | American Cancer Society. Colorectal Cancer Facts & Figures 2023-2025 | なし | なし | © American Cancer Society（要確認） | B | RESTRICTED | IN-117（裏づけ） |
| SRC-5716 | Edwards BK, et al. Cancer. 2010;116(3):544-573 | 10.1002/cncr.24760 | 19998273 | © American Cancer Society（PMCで全文公開） | B | RESTRICTED | IN-118 |
| SRC-5717 | Goddard KAB, et al. JAMA Oncol. 2025;11(2):162-167 | 10.1001/jamaoncol.2024.5381 | 39636625 | PMCで全文公開（ライセンス表示は要確認） | B | RESTRICTED | IN-119 |
| SRC-5718 | Bretthauer M, et al. N Engl J Med. 2022;387(17):1547-1556 | 10.1056/NEJMoa2208375 | 36214590 | © Massachusetts Medical Society | B | RESTRICTED | IN-121 |
| SRC-5719 | Juul FE, et al. Ann Intern Med. 2022;175(11):1525-1533 | 10.7326/M22-0835 | 36215714 | © American College of Physicians（要確認） | B | RESTRICTED | IN-120 |
| SRC-5720 | Hewitson P, et al. Am J Gastroenterol. 2008;103(6):1541-1549 | 10.1111/j.1572-0241.2008.01875.x | 18479499 | © The American College of Gastroenterology／Cochrane（要確認） | B | RESTRICTED | IN-122 |

## 独立検証の結果（2026-12-06、作成とは別の観点で実施）

| 項目 | 結果 |
|---|---|
| 書誌・識別子 | 論文5件すべての DOI・PMID を PubMed レコードで照合し一致。NordICC は NEJM 掲載本文（PDF）でも DOI と主要数値（罹患 RR 0.82、死亡 RR 0.90、受診率42%）を確認 |
| 数値の出典対応 | 各カードの数値は、調査レポート（research_notes/crc-screening-japan-us-endoscopy-20261206-0127/report.md）の出典対応表と1件ずつ照合し一致 |
| 既存出典との重複 | DOI・PMID でマスター全体と照合し重複なし。本パッケージ内でも DOI の重複なし |
| 主張文の根拠 | モデル推定（IN-118・IN-119）は「推定された」と明記し、実測と混同しない形にした。NordICC の per-protocol 値（死亡 RR 0.50）は主張文に入れず uncertainty に留保つきで記載 |
| 件数照合 | カード8枚（IN-115〜IN-122、欠番なし）、出典9件（SRC-5712〜SRC-5720、欠番なし） |

## 未解決事項・引き継ぎ

1. curriculum（core_curriculum・kokushi）は IN-056 からの仮置きです。登録表での確認をお願いします。
2. ライセンス表示の確定：SRC-5712（国立がん研究センターの利用条件）、SRC-5715（ACS）、SRC-5717（PMC 全文のライセンス種別）、SRC-5719・SRC-5720 は表示文の実物確認が未了のため「要確認」としました。確定後に source_license の更新をお願いします。
3. 日本の年齢調整死亡率の直近単年値（2022年以降）は原表で確認できておらず、IN-116 は2017年までの値です。がん情報サービスの年次推移データで確認できれば、IN-116 の更新候補になります。
4. FIT と内視鏡の直接比較RCT（COLONPREV・CONFIRM 等）の最新結果は今回未確認です。公表されれば IN-120〜IN-122 の裏づけ・更新候補になります。
5. 本パッケージの数値は、2026-12-06 の調査で一次資料・公的統計・論文抄録／本文から確認したものです。取り込み時にファクトシートと SEER ページの最新版で再照合いただけると安全です（数値が更新される資料のため）。
