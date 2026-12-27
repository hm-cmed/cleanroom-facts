# ME_033・EB_031 補強カード 取り込み用（元：raw/ME033_EB031_supplement_20261227.md）

登録側で照合。主張文は変更していない。

## ID と欠番

- ME-208・EB-060・SRC-9490・SRC-9491 は欠番扱い（作り手の作業コピーで使われているが未納品。届いたらこの番号で登録する）。
- SRC-9495 は欠番（CONSORT 2025 声明は既存の SRC-9419 に寄せた）。

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9492 | Álvarez Villalobos NA, De León Gutiérrez H, Ruiz Hernandez FG, Elizondo Omaña GG, Vaquera Alfaro HA, Carranza Guzmán FJ. Prevalence and associated factors of bullying in medical residents: A systematic review and meta-analysis. J Occup Health. 2023;65(1):e12418 | 10.1002/1348-9585.12418 | 37443455 | CC BY-NC-ND 4.0（PMC10345236 の表示。© 2023 The Authors） | B | RESTRICTED | ME-209 |
| SRC-9493 | Gonzalez CM, Alcegueire K, Mayer G, Shorter S, Greene RE. Structures and Interventions to Address Trainee Mistreatment in Graduate Medical Education: A Scoping Review. J Gen Intern Med. 2026 | 10.1007/s11606-026-10632-y | 42527835 | CC 表示なし（Crossref の license は Springer Nature の TDM 用のみ、2026-12-27 登録時） | B | RESTRICTED | ME-210 |
| SRC-9494 | Molla M, Servis M, Hodgens T, Akinjobi Z, Jain S. The Impact of Organisational Interventions on Student Perceptions of the Learning Environment: A Repeated Cross-Sectional Study. Clin Teach. 2025;22(1):e70026 | 10.1111/tct.70026 | 39788542 | CC BY-NC-ND 4.0（PMC11717492 の表示。© 2025 The Author(s)） | B | RESTRICTED | ME-211 |
| SRC-9496 | Pinheiro-Guedes L, Martinho C, Martins MRO. Logistic Regression: Limitations in the Estimation of Measures of Association with Binary Health Outcomes. Acta Med Port. 2024;37(10):697-705 | 10.20344/amp.21435 | 39366365 | CC BY-NC 4.0（Crossref の license 欄で確認、2026-12-27 登録時。規則上 RESTRICTED） | B | RESTRICTED | EB-062 |

## カード

```yaml
- id: ME-209
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 研修医へのいじめの頻度を統合した2023年の系統的レビューとメタ解析（Álvarez Villalobosら）では、横断研究13件・参加者44,566人の統合で、いじめを受けた割合は51%（95%信頼区間36〜66%）であった。女性の研修医と、マイノリティ集団に属する研修医では、いじめを受けるオッズが高かった。
    condition:
      region: 国際
      対象: 研修医
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9492
    source: 'Álvarez Villalobos NA, De León Gutiérrez H, Ruiz Hernandez FG, Elizondo Omaña GG, Vaquera Alfaro HA, Carranza Guzmán FJ. Prevalence and associated factors of bullying in medical residents: A systematic review and meta-analysis. J Occup Health. 2023;65(1):e12418'
    doi: 10.1002/1348-9585.12418
    pmid: '37443455'
    pmcid: PMC10345236
    url: https://doi.org/10.1002/1348-9585.12418
    source_license: CC BY-NC-ND 4.0（PMC10345236 の表示。© 2023 The Authors）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値（横断研究13件・参加者44,566人、いじめの割合51%と95%信頼区間36〜66%）は PMC 収載の全文と抄録で確認した。対象は研修医に限られ、いじめの定義は持続的な否定的行為と力関係の不均衡を含むものとして各研究で扱われている。ライセンスは CC BY-NC-ND 4.0 のため改変不可であり、主張文は事実を自分の言葉で書き直した。 登録時（2026-12-27）に、識別子とライセンスを Crossref・PubMed で、数値を PubMed の抄録で照合した。Crossref の license でも CC BY-NC-ND 4.0 を確認した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-27'
    verifier: null
    verified_at: null
    status: draft
- id: ME-210
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 卒後医学教育における研修生への不当な扱いへの対策を集めた2026年のスコーピングレビュー（Gonzalezら）では、856件の記録から71件の研究（論文41件・抄録30件）が対象となり、内訳は教育・研修が56件、プログラムや方針が15件であった。研修は延べ3,909人の学習者に届いたが、大半は1回限りの実施であった。著者らは、対策が被害を受けた研修生への事後的な対処の教育に偏り、不当な扱いそのものの予防に向けた取り組みが不足していると指摘している。
    condition:
      region: 国際
      対象: 研修医
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9493
    source: 'Gonzalez CM, Alcegueire K, Mayer G, Shorter S, Greene RE. Structures and Interventions to Address Trainee Mistreatment in Graduate Medical Education: A Scoping Review. J Gen Intern Med. 2026'
    doi: 10.1007/s11606-026-10632-y
    pmid: '42527835'
    pmcid: null
    url: https://doi.org/10.1007/s11606-026-10632-y
    source_license: CC 表示なし（Crossref の license は Springer Nature の TDM 用のみ、2026-12-27 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値（856件の記録、71件の研究と内訳、学習者3,909人）は PubMed 収載の抄録で確認した範囲に限る。対象は米国の英語文献（2015年1月〜2025年7月）であり、日本の研修制度への直接の当てはめはできない。2026年8月に Correction（10.1007/s11606-026-10723-w）が出ている。ライセンスは原著ページの実表示での確認が未了のため暫定とし、登録時に確認が必要である。 登録時（2026-12-27）に、識別子とライセンスを Crossref・PubMed で、数値を PubMed の抄録で照合した。Crossref の license は Springer Nature のテキスト・データマイニング用のみで CC 表示がなく、RESTRICTED とした。Correction（PMID 42608522）は PubMed に抄録がなく、訂正の中身は登録側では確かめていない。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-27'
    verifier: null
    verified_at: null
    status: draft
- id: ME-211
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 学習環境への組織的な介入を評価した2025年の研究（Mollaら）では、教員開発・医師のウェルネス・学習環境委員会の3領域にわたる介入の前後を、卒業時質問票の回答で繰り返し比べた。介入後の時期には、教員のプロフェッショナリズムへの学生の評価は、隠れたカリキュラムに関する項目を除いて有意に改善したが、不当な扱いの出来事の頻度は、個人的な用務を求められる項目を除いて有意な変化がなかった。
    condition:
      region: 国際
      対象: 医学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9494
    source: 'Molla M, Servis M, Hodgens T, Akinjobi Z, Jain S. The Impact of Organisational Interventions on Student Perceptions of the Learning Environment: A Repeated Cross-Sectional Study. Clin Teach. 2025;22(1):e70026'
    doi: 10.1111/tct.70026
    pmid: '39788542'
    pmcid: PMC11717492
    url: https://doi.org/10.1111/tct.70026
    source_license: CC BY-NC-ND 4.0（PMC11717492 の表示。© 2025 The Author(s)）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 内容は PMC 収載の全文と抄録で確認した。単一大学（カリフォルニア大学デービス校）での繰り返し横断研究であり、介入前（2016〜2018年）と介入後（2021〜2023年）の比較で、同じ学生の追跡ではない。ライセンスは CC BY-NC-ND 4.0 のため改変不可であり、主張文は事実を自分の言葉で書き直した。 登録時（2026-12-27）に、識別子とライセンスを Crossref・PubMed で、数値を PubMed の抄録で照合した。Crossref の license でも CC BY-NC-ND 4.0 を確認した。condition.region は「国際」だが、研究は米国の単一大学のものである。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-27'
    verifier: null
    verified_at: null
    status: draft
- id: EB-061
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: ランダム化試験の報告指針であるCONSORTの2025年版（Hopewellら）は30項目のチェックリストからなり、二値アウトカムの結果については、相対的な効果の大きさと絶対的な効果の大きさの両方を示すことが求められている（項目26）。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9419
    source: 'Hopewell S, Chan AW, Collins GS, Hróbjartsson A, Moher D, Schulz KF, Tunn R, Aggarwal R, Berkwits M, Berlin JA, et al. CONSORT 2025 statement: updated guideline for reporting randomized trials. BMJ. 2025;388:e081123'
    doi: 10.1136/bmj-2024-081123
    pmid: '40228833'
    pmcid: PMC11995449
    url: https://doi.org/10.1136/bmj-2024-081123
    source_license: CC BY 4.0（PMC11995449 の表示）
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: 項目26の文言は CONSORT 2025 チェックリスト（BMJ版とJAMA版の補足資料）で確認した。同声明は JAMA（DOI 10.1001/jama.2025.4347）にも同時掲載されている。本カードは二値アウトカムの効果の示し方に関する項目に限る。 登録時（2026-12-27）に、識別子とライセンスを Crossref・PubMed で、数値を PubMed の抄録で照合した。CONSORT 2025 声明は既存の出典 SRC-9419 と同じ文献のため、仮番号 SRC-9495 を SRC-9419 に寄せた（SRC-9495 は欠番）。項目26の文言は抄録には現れず、作り手がチェックリストで確かめた範囲である。CONSORT 2025 の30項目は EB-053 にもある。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-27'
    verifier: null
    verified_at: null
    status: draft
- id: EB-062
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: よくある二値アウトカムを扱った2024年の比較研究（Pinheiro-Guedesら）では、2件の横断研究で、ロジスティック回帰によるオッズ比と、割合の比を直接推定するモデルを比べた。移民の救急医療へのアクセスを調べた研究では、オッズ比は1.584（95%信頼区間1.026〜2.446）だったのに対し、割合の比は1.217（対数二項モデル）と1.130（頑健なポアソン回帰）で、オッズ比の方が大きく出た。著者らは、アウトカムがよくあるほどオッズ比による過大評価が大きくなり、頑健なポアソン回帰が代替になるとしている。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9496
    source: 'Pinheiro-Guedes L, Martinho C, Martins MRO. Logistic Regression: Limitations in the Estimation of Measures of Association with Binary Health Outcomes. Acta Med Port. 2024;37(10):697-705'
    doi: 10.20344/amp.21435
    pmid: '39366365'
    pmcid: null
    url: https://doi.org/10.20344/amp.21435
    source_license: CC BY-NC 4.0（Crossref の license 欄で確認、2026-12-27 登録時。規則上 RESTRICTED）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値（オッズ比1.584と95%信頼区間、割合の比1.217と1.130）は PubMed 収載の抄録と原著ページで確認した。もう1件の研究（大気汚染と精神的健康）ではオッズ比と割合の比はほぼ一致した（1.015と1.012）。ライセンスは原著ページの実表示での確認が未了のため暫定とし、登録時に確認が必要である。 登録時（2026-12-27）に、識別子とライセンスを Crossref・PubMed で、数値を PubMed の抄録で照合した。Crossref の license は CC BY-NC 4.0 で、規則上 RESTRICTED とした。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-27'
    verifier: null
    verified_at: null
    status: draft
```
