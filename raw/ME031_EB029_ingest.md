# ME_031・EB_029 補強カード 取り込み用（元：raw/ME031_EB029_supplement_20261225.md）

登録側で照合。主張文は変更していない。

## ID と欠番

- ME-170 は欠番（作り手が使わなかった番号。用途があれば作り手に確認）。
- SRC-9447・SRC-9448 は欠番（作り手が使わなかった番号）。

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9449 | Sternszus R, Steinert Y, Razack S, Boudreau JD, Snell L, Cruess RL. Being, becoming, and belonging: reconceptualizing professional identity formation in medicine. Front Med (Lausanne). 2024;11:1438082 | 10.3389/fmed.2024.1438082 | 39257893 | CC BY 4.0 | B | OPEN | ME-171 |
| SRC-9450 | de Melo Cunha S, Chiesa D, Viana Barroso Ribeiro L, Esmeraldo AG, Landim MA, Sa HLDC. The professional identity formation of undergraduate and postgraduate medical students: An umbrella review. Med Teach. 2026 | 10.1080/0142159X.2026.2688552 | 42381556 | CC 表示なし（Crossref の license は Taylor & Francis の TDM 用のみ、2026-12-25 登録時） | B | RESTRICTED | ME-172 |
| SRC-9451 | Hejazi F, Tavangar N, Saber A, Moeinfar MS. The Formal–Functional Gap: How Artificial Intelligence Reshapes Medical Professional Identity. Adv Med Educ Pract. 2026 | 10.2147/AMEP.S657560 | 43041233 | CC BY-NC（Crossref は 3.0、PMC の表示は 4.0。規則上 RESTRICTED） | B | RESTRICTED | ME-173 |
| SRC-9452 | Benda NC, Zikmund-Fisher BJ, Sharma MM, Johnson SB, Demetres M, Delgado D, Ancker JS. How Difference Tasks Are Affected by Probability Format, Part 2: A Making Numbers Meaningful Systematic Review. MDM Policy Pract. 2025;10(1) | 10.1177/23814683241310242 | 40094048 | CC BY-NC 4.0 | B | RESTRICTED | EB-058 |
| SRC-9453 | Benda NC, Zikmund-Fisher BJ, Sharma MM, Johnson SB, Demetres M, Delgado D, Ancker JS. How Difference Tasks Are Affected by Probability Format, Part 1: A Making Numbers Meaningful Systematic Review. MDM Policy Pract. 2025;10(1) | 10.1177/23814683241294077 | 39995776 | CC BY-NC 4.0 | B | RESTRICTED | EB-059 |

## カード

```yaml
- id: EB-058
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: 確率の「差」の示し方が受け止め方に及ぼす影響を統合した2025年の系統的レビュー（Making Numbers Meaningful、差の課題の知覚・意図編）では、101件の研究から205件の知見が集められ、相対的な差は絶対的な差よりも効果の感じ方（知覚・実感）を強く動かすという強い証拠と、行動意図も相対的な差によってより強く動くという中等度から強度の証拠が示された。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9452
    source: 'Benda NC, Zikmund-Fisher BJ, Sharma MM, Johnson SB, Demetres M, Delgado D, Ancker JS. How Difference Tasks Are Affected by Probability Format, Part 2: A Making Numbers Meaningful Systematic Review. MDM Policy Pract. 2025;10(1)'
    doi: 10.1177/23814683241310242
    pmid: '40094048'
    pmcid: PMC11907595
    url: https://doi.org/10.1177/23814683241310242
    source_license: CC BY-NC 4.0
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値（研究101件・知見205件）と証拠の強さは PubMed 収載の抄録で確認した範囲に限る。信頼（trust）に関する知見はいずれも証拠不十分とされており、本カードには含めていない。ライセンスは PMC11907595 の表示（CC BY-NC 4.0）で確認した。 登録時（2026-12-25）に、識別子とライセンスを Crossref・PubMed で、主張の内容と数値を PubMed の抄録で照合した。Crossref の license でも CC BY-NC 4.0 を確認した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-25'
    verifier: null
    verified_at: null
    status: draft
- id: EB-059
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: 同じ系統的レビュー（Making Numbers Meaningful、差の課題の認知編、2025年）では、35件の研究から53件の知見が集められ、差の計算は、パーセントや「○人に1人」の表し方よりも、「○○人あたり○人」のような10の累乗あたりの割合の方がしやすいという強い証拠と、数字に図を添えると差の計算がしやすくなるという証拠が示された。一方で、差の識別・想起・分類など他の多くの比較については、証拠は弱いか不十分だった。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9453
    source: 'Benda NC, Zikmund-Fisher BJ, Sharma MM, Johnson SB, Demetres M, Delgado D, Ancker JS. How Difference Tasks Are Affected by Probability Format, Part 1: A Making Numbers Meaningful Systematic Review. MDM Policy Pract. 2025;10(1)'
    doi: 10.1177/23814683241294077
    pmid: '39995776'
    pmcid: PMC11848882
    url: https://doi.org/10.1177/23814683241294077
    source_license: CC BY-NC 4.0
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値（研究35件・知見53件）と証拠の強さは PubMed 収載の抄録で確認した範囲に限る。ライセンスは PMC11848882 の表示（CC BY-NC 4.0）で確認した。 登録時（2026-12-25）に、識別子とライセンスを Crossref・PubMed で、主張の内容と数値を PubMed の抄録で照合した。Crossref の license でも CC BY-NC 4.0 を確認した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-25'
    verifier: null
    verified_at: null
    status: draft
- id: ME-171
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 専門職アイデンティティ形成の捉え方は、Cruessらを含む著者グループによる2024年の再概念化で更新された。社会化は、専門職の規範を批判的に吟味しながら関わる能動的な過程と捉え直され、学習者本人の主体性と、実践共同体への所属や排除が専門職としての自己の感覚に及ぼす影響の重要性が強調された。著者らはこの再概念化を、多様な「あり方・なり方・所属の仕方」を受け入れるアイデンティティの発達を支えるための、根拠に基づく教育ガイドとして提示した。
    condition:
      region: 国際
      対象: 医学生および医師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9449
    source: 'Sternszus R, Steinert Y, Razack S, Boudreau JD, Snell L, Cruess RL. Being, becoming, and belonging: reconceptualizing professional identity formation in medicine. Front Med (Lausanne). 2024;11:1438082'
    doi: 10.3389/fmed.2024.1438082
    pmid: '39257893'
    pmcid: PMC11383779
    url: https://doi.org/10.3389/fmed.2024.1438082
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: 主張は原著の抄録で確認した範囲に限る。原著はPerspective（論考）であり、効果量等の数値は含まない。ライセンスは Frontiers in Medicine の原著ページの表示（CC BY）で確認した。 登録時（2026-12-25）に、識別子とライセンスを Crossref・PubMed で、主張の内容と数値を PubMed の抄録で照合した。Crossref の license でも CC BY 4.0 を確認した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-25'
    verifier: null
    verified_at: null
    status: draft
- id: ME-172
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 専門職アイデンティティ形成に関する初の傘レビュー（アンブレラレビュー、2026年）では、13件のレビューに含まれる1,442件の一次研究が統合され、メンターシップ、指導を伴う省察的実践、長期の臨床実習、ロールモデリングが、形成を促す方略として示された。一方で、ポートフォリオや省察尺度といった評価法は用いられているものの、確かな心理測定的な裏づけは限られるとされた。
    condition:
      region: 国際
      対象: 医学生および医師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9450
    source: 'de Melo Cunha S, Chiesa D, Viana Barroso Ribeiro L, Esmeraldo AG, Landim MA, Sa HLDC. The professional identity formation of undergraduate and postgraduate medical students: An umbrella review. Med Teach. 2026'
    doi: 10.1080/0142159X.2026.2688552
    pmid: '42381556'
    pmcid: null
    url: https://doi.org/10.1080/0142159X.2026.2688552
    source_license: CC 表示なし（Crossref の license は Taylor & Francis の TDM 用のみ、2026-12-25 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値（レビュー13件・一次研究1,442件）は PubMed 収載の抄録で確認した範囲に限る。ライセンスは原著誌の実表示での確認が未了のため暫定とし、登録時に確認する。 登録時（2026-12-25）に、識別子とライセンスを Crossref・PubMed で、主張の内容と数値を PubMed の抄録で照合した。Crossref の license は Taylor & Francis のテキスト・データマイニング用のみで CC 表示がなく、RESTRICTED とした。オンライン先行公表（2026年7月）で、巻号は未確定。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-25'
    verifier: null
    verified_at: null
    status: draft
- id: ME-173
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: AIが医師の専門職アイデンティティをどう変えるかを論じた2026年のナラティブレビューでは、医師は専門知識の独占的な担い手から、広くアクセス可能だが信頼度にばらつきのある情報の検証者へ移りつつあるとされた。臨床責任は形式上医師に残る一方、判断への実質的な影響はAIと分かち合われるというずれは「formal–functional gap」と概念化され、研修医ではスキルの未習熟（never-skilling）、経験のある医師ではデスキリングのリスクが指摘された。ただし、この枠組みは概念的な提案であり、関係性の実証的な検証は今後の課題とされる。
    condition:
      region: 国際
      対象: 医学生および医師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9451
    source: 'Hejazi F, Tavangar N, Saber A, Moeinfar MS. The Formal–Functional Gap: How Artificial Intelligence Reshapes Medical Professional Identity. Adv Med Educ Pract. 2026'
    doi: 10.2147/AMEP.S657560
    pmid: '43041233'
    pmcid: PMC13770766
    url: https://doi.org/10.2147/AMEP.S657560
    source_license: CC BY-NC（Crossref は 3.0、PMC の表示は 4.0。規則上 RESTRICTED）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 主張は原著の抄録で確認した範囲に限る。原著はナラティブレビューで、枠組みは著者らの概念的提案であり実証済みの知見ではない。ライセンスは PMC13770766 の表示（CC BY-NC 4.0）で確認した。 登録時（2026-12-25）に、識別子とライセンスを Crossref・PubMed で、主張の内容と数値を PubMed の抄録で照合した。ライセンスは CC BY-NC で、RESTRICTED（Crossref の登録は CC BY-NC 3.0、作り手は PMC の表示で 4.0 と確認）。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-25'
    verifier: null
    verified_at: null
    status: draft
```
