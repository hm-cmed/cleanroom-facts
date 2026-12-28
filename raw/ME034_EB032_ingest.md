# ME_034・EB_032 補強カード 取り込み用（元：raw/ME034_EB032_supplement_20261228.md）

登録側で照合。主張文は変更していない。

## ID と欠番

- 仮番号 ME-212・EB-063・SRC-9497・SRC-9498 は、登録済みの番号・作り手の予約番号（ME-208・EB-060・SRC-9490〜9491）と重ならないことを確かめ、そのまま使う。欠番はなし。

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9497 | Di Vincenzo M, Arsenio E, Della Rocca B, Rosa A, Tretola L, Toricco R, Boiano A, Catapano P, Cavaliere S, Volpicelli A, Sampogna G, Fiorillo A. Is There a Burnout Epidemic among Medical Students? Results from a Systematic Review. Medicina (Kaunas). 2024;60(4):575 | 10.3390/medicina60040575 | 38674221 | CC BY 4.0（Crossref の license 欄と PMC11052230 の表示で確認） | B | OPEN | ME-212 |
| SRC-9498 | Latour CD, Su IH, Delgado M, Pate V, Poole C, Edwards JK, Stürmer T, Lund JL, Jonsson Funk M. Hazard Ratios and Alternative Effect Measures: An Applied Illustration. Pharmacoepidemiol Drug Saf. 2024;33(9):e5885 | 10.1002/pds.5885 | 39212064 | CC 表示なし（© 2024 John Wiley & Sons Ltd.。PMC は著者原稿） | B | RESTRICTED | EB-063 |

## カード

```yaml
- id: ME-212
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医学生の燃え尽きを扱った2024年の系統的レビュー（Di Vincenzoら）では、妥当性が確認された尺度を用い頻度を示した研究64件が集められた。各研究の対象は51人から2,682人で、報告された燃え尽きの頻度は5.6%から88%まで幅があった。予測に関わる要因として、医学教育をやめたいという考え、つらい出来事、支えの不足、不満、意欲の低さが挙げられた。
    condition:
      region: 国際
      対象: 医学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9497
    source: Di Vincenzo M, Arsenio E, Della Rocca B, Rosa A, Tretola L, Toricco R, Boiano A, Catapano P, Cavaliere S, Volpicelli A, Sampogna G, Fiorillo A. Is There a Burnout Epidemic among Medical Students? Results from a Systematic Review. Medicina (Kaunas). 2024;60(4):575
    doi: 10.3390/medicina60040575
    pmid: '38674221'
    pmcid: PMC11052230
    url: https://doi.org/10.3390/medicina60040575
    source_license: CC BY 4.0（Crossref の license 欄と PMC11052230 の表示で確認、© 2024 by the authors）
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: 数値（研究64件、対象51人から2,682人、頻度5.6%から88%）はPubMed収載の抄録で確認した。このレビューは頻度を1つの値に統合しておらず、研究間の幅の大きさを示すものとして使う。主張文は事実を自分の言葉で書き直した。登録側の照合（2026-12-28）：数値（研究64件、51〜2,682人、5.6〜88%）と予測因子をPubMed抄録で確認。ライセンスはCrossrefのlicense欄とPMC11052230の表示でCC BY 4.0を確認。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-28'
    verifier: null
    verified_at: null
    status: draft
- id: EB-063
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: ハザード比と他の効果指標を比べた2024年の応用論文（Latourら）では、大腸がんの臨床試験2件のデータを用い、無増悪生存についてハザード比は0.82（95%信頼区間0.71〜0.93）であったのに対し、累積の発生割合の比（リスク比）は0.99（95%信頼区間0.96〜1.02）で、2つの指標は異なる結論を示した。比例ハザードからのずれも大きく、治療でハザードが下がったのは最初の約1.75年で、その後は上がっていた。著者らは、複数の効果指標で効果を示す価値を指摘している。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9498
    source: 'Latour CD, Su IH, Delgado M, Pate V, Poole C, Edwards JK, Stürmer T, Lund JL, Jonsson Funk M. Hazard Ratios and Alternative Effect Measures: An Applied Illustration. Pharmacoepidemiol Drug Saf. 2024;33(9):e5885'
    doi: 10.1002/pds.5885
    pmid: '39212064'
    pmcid: PMC12955805
    url: https://doi.org/10.1002/pds.5885
    source_license: CC 表示なし（PMC12955805 の表示は © 2024 John Wiley & Sons Ltd.、Crossref の license は Wiley の利用規約のみ。2026-12-28 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値（ハザード比0.82と95%信頼区間0.71〜0.93、リスク比0.99と95%信頼区間0.96〜1.02、約1.75年）はPMC収載の全文で確認した。対象は転移性大腸がんの試験2件の応用例であり、薬剤の効果そのものを一般化するものではない。主張文は事実を自分の言葉で書き直した。登録側の照合（2026-12-28）：数値（HR 0.82［0.71〜0.93］、リスク比0.99［0.96〜1.02］、約1.75年）をPubMed抄録で確認。PMC12955805の表示は© 2024 John Wiley & Sons Ltd.でCC表示なし、Crossrefのlicense欄はWileyの利用規約のみのためRESTRICTED。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-28'
    verifier: null
    verified_at: null
    status: draft
```
