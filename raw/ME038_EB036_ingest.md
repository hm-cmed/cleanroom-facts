# ME_038・EB_036 補強カード 取り込み用（元：raw/ME038_EB036_supplement_20270101.md）

登録側で照合。主張文は変更していない。

## ID と欠番

- ME-218・EB-066・SRC-9538 は、登録済みの番号と重ならないことを確かめ、そのまま使う。ME-216・217、EB-064・065 は作り手の作業コピーで使われている可能性があるため空けておく。
- EB-066 の出典は、同じ論文が SRC-9419 として登録済みのため既存の番号を使う。作り手が付けた仮の出典番号は割り当てない。

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9538 | Duff JP, Morse KJ, Seelandt J, Gross IT, Lydston M, Sargeant J, Dieckmann P, Allen JA, Rudolph JW, Kolbe M. Debriefing Methods for Simulation in Healthcare: A Systematic Review. Simul Healthc. 2024;19(1S):S112-S121 | 10.1097/SIH.0000000000000765 | 38240623 | CC 表示なし（Wolters Kluwer） | B | RESTRICTED | ME-218 |

## カード

```yaml
- id: ME-218
  domain: ME
  subdomain: ティーチング＆ラーニング
  assertion:
    plain_statement_ja: 医療シミュレーションのデブリーフィング方法を比べた研究を集めた系統的レビュー（Duffら、2024年）では、ある進め方と別の進め方を比較した研究70件が対象となった。著者らは、現在使われているデブリーフィングの進め方や枠組みや技法は、確かな実証的裏づけの上に成り立っているとは言えないと結論づけた。質の高い研究や多施設の研究が少なく、どの方法が優れるかを判断できる証拠は現時点では不十分だとされた。
    condition:
      region: 国際
      対象: 教育者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9538
    source: 'Duff JP, Morse KJ, Seelandt J, Gross IT, Lydston M, Sargeant J, Dieckmann P, Allen JA, Rudolph JW, Kolbe M. Debriefing Methods for Simulation in Healthcare: A Systematic Review. Simul Healthc. 2024;19(1S):S112-S121'
    doi: 10.1097/SIH.0000000000000765
    pmid: '38240623'
    pmcid: null
    url: https://doi.org/10.1097/SIH.0000000000000765
    source_license: CC 表示なし（Wolters Kluwer・Society for Simulation in Healthcare。Crossref の license なし、2027-01-01 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 比較研究の不足を指摘するレビューであり、デブリーフィング自体の無効を示すものではない。登録側の照合（2027-01-01）：対象70件と、現在のデブリーフィングの進め方・枠組み・技法が確かな実証的裏づけに基づかないという結論はPubMed抄録で確認した。「質の高い研究や多施設の研究が少なく、どの方法が優れるか判断できる証拠は不十分」の部分は抄録になく、本文（購読誌）を登録側で読めないため要確認。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2027-01-01'
    verifier: null
    verified_at: null
    status: draft
- id: EB-066
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: ランダム化試験の報告指針 CONSORT 2025 では、サブグループ解析を含む追加の解析について、方法（項目21d）と結果（項目28）の両方で、事前に決めていた解析か、データを見てから行った解析かを区別して報告するよう求めている。グループごとに効果が違うかどうかは、各群の有意かどうかを比べるのではなく相互作用の検定で確かめ、行う場合は群の間の効果の差の推定値と信頼区間を示し、p値だけにしないことも求めている。同じデータを何度も解析すると偶然の有意が出やすくなるため、サブグループ解析を数多く行う誘惑に抵抗すべきだとし、事前に決めた解析の方がデータから示唆された解析より信頼できるとしている。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9419
    source: 'Hopewell S, Chan AW, Collins GS, et al. CONSORT 2025 statement: updated guideline for reporting randomised trials. BMJ. 2025;389:e081123'
    doi: 10.1136/bmj-2024-081123
    pmid: '40228833'
    pmcid: PMC11995449
    url: https://doi.org/10.1136/bmj-2024-081123
    source_license: CC BY 4.0（PMC11995449 の表示と Crossref の license 欄で確認）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9389（CONSORT 2025 explanation and elaboration、item 21d・28 の解説）
  uncertainty: 報告の指針であり、サブグループの差そのものの有無を判定するものではない。相互作用の検定は検出力が低いことが多いとも解説されている。登録側の照合（2027-01-01）：項目21d（追加の解析の方法、事前に決めたものと事後のものを区別）と項目28（追加の解析の結果、同じく区別）は声明の本文（PMC11995449）のチェックリストで確認した。相互作用の検定、群の間の効果の差の推定値と信頼区間、多重解析の偽陽性、多数のサブグループ解析の誘惑への抵抗、事前に決めた解析の方が信頼できること、相互作用の検定の検出力が低いことは、声明ではなく説明・詳述の論文（SRC-9389、PMC11995452）の項目28の解説で確認したため、SRC-9389 を裏づけに加えた。出典は既存の SRC-9419 を使う（作り手が付けた仮の出典番号は使わない）。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2027-01-01'
    verifier: null
    verified_at: null
    status: draft
```
