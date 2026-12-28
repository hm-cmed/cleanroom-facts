# ME_034 v2 対策補強カード 取り込み用（元：raw/ME034v2_supplement_20261228.md）

登録側で照合。主張文は変更していない。ME-212・EB-063 は登録済み（同じ納品文書の前半）。

## ID と欠番

- 仮番号 ME-213〜215・SRC-9499〜9501 は、登録済みの番号・作り手の予約番号（ME-208・EB-060・SRC-9490〜9491）と重ならないことを確かめ、そのまま使う。欠番はなし。
- 同日の IPF_001 v2 補強カード（IL-063・IL-064）が仮出典に使っていた SRC-9497・9498 は、ME-212・EB-063 で使用済み。IL の2枚は届いたときに SRC-9502 以降へ振り直す。

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9499 | Panagioti M, Panagopoulou E, Bower P, Lewith G, Kontopantelis E, Chew-Graham C, Dawson S, van Marwijk H, Geraghty K, Esmail A. Controlled Interventions to Reduce Burnout in Physicians: A Systematic Review and Meta-analysis. JAMA Intern Med. 2017;177(2):195-205 | 10.1001/jamainternmed.2016.7674 | 27918798 | CC 表示なし（© American Medical Association）。2024年に訂正あり（PMID 39186295） | B | RESTRICTED | ME-213 |
| SRC-9500 | Wasson LT, Cusmano A, Meli L, Louh I, Falzon L, Hampsey M, Young G, Shaffer J, Davidson KW. Association Between Learning Environment Interventions and Medical Student Well-being: A Systematic Review. JAMA. 2016;316(21):2237-2252 | 10.1001/jama.2016.17573 | 27923091 | CC 表示なし（© American Medical Association、PMC は著者原稿）。2019年に序論の訂正あり（PMID 30778583） | B | RESTRICTED | ME-214 |
| SRC-9501 | Bennett-Weston A, Keshtkar L, Jones M, Sanders C, Lewis C, Nockels K, Solomon J, Howick J. Interventions to promote medical student well-being: an overview of systematic reviews. BMJ Open. 2024;14(5):e082910 | 10.1136/bmjopen-2023-082910 | 38724055 | CC BY-NC 4.0（Crossref の license 欄と PMC11086405 の表示） | B | RESTRICTED | ME-215 |

## カード

```yaml
- id: ME-213
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医師の燃え尽きへの介入を、対照を置いた研究で評価したメタ解析（Panagiotiら、2017年）では、研究19件の20の比較（医師1,550人）が統合され、介入した群では燃え尽きの程度が対照より下がっていた（標準化平均差 −0.29、95%信頼区間 −0.42〜−0.16。情緒的消耗感の尺度では約3点の差に相当）。種類別に分けると、組織に向けた介入（勤務の組み替えや仕事量の調整、チームや指導体制を話し合う場づくりなど）の方が、個人に向けた介入（マインドフルネスに基づくストレス低減、教育、運動など）より効果が大きかった（標準化平均差は組織向け −0.45、個人向け −0.18）。燃え尽きは個人だけの問題ではなく、組織全体の問題として扱う見方を支える結果である。
    condition:
      region: 国際
      対象: 医師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9499
    source: 'Panagioti M, Panagopoulou E, Bower P, Lewith G, Kontopantelis E, Chew-Graham C, Dawson S, van Marwijk H, Geraghty K, Esmail A. Controlled Interventions to Reduce Burnout in Physicians: A Systematic Review and Meta-analysis. JAMA Intern Med. 2017;177(2):195-205'
    doi: 10.1001/jamainternmed.2016.7674
    pmid: '27918798'
    pmcid: null
    url: https://doi.org/10.1001/jamainternmed.2016.7674
    source_license: CC 表示なし（© American Medical Association。Crossref の license なし、2026-12-28 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値（研究19件・20比較、医師1,550人、標準化平均差 −0.29とその信頼区間、組織向け −0.45、個人向け −0.18）はPubMed収載の抄録で確認した。効果の大きさは全体として小さく、組織向け介入の研究自体は多くなかった。対象は医師であり医学生は含まれない。主張文は事実を自分の言葉で書き直した。登録側の照合（2026-12-28）：数値（19研究・20比較、医師1,550人、SMD −0.29［−0.42〜−0.16］、情緒的消耗感で約3点、組織向け −0.45、個人向け −0.18）と結論をPubMed抄録で確認。この論文には2024年に本文の誤りの訂正（Errors in Text、JAMA Intern Med 2024;184(10):1270、PMID 39186295）が出ているが、訂正の本文は取得できず、内容は要確認。介入の具体例（勤務の組み替え、マインドフルネスに基づくストレス低減など）は抄録になく、本文での確認が要確認。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-28'
    verifier: null
    verified_at: null
    status: draft
- id: ME-214
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医学生の気持ちの健康を高めるための学習環境への介入を集めた系統的レビュー（Wassonら、2016年）では、米国の医学部で行われた研究28件（参加者は少なくとも8,224人）が対象となった。扱われた取り組みは、成績評価を段階制から合否制に変えること（3件）、心の健康を支えるプログラム（4件）、心と体のスキルを学ぶ訓練（7件）、カリキュラムの組み立ての変更（3件）、いくつもの要素を組み合わせた改革（5件）、健康づくりのプログラム（4件）、助言や指導教員（メンター）の仕組み（3件）などである。一部の取り組みでは気持ちの健康が良くなったことが報告されたが、裏づけは限られており、集まった研究全体の質は低いとされた。
    condition:
      region: 米国
      対象: 医学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9500
    source: 'Wasson LT, Cusmano A, Meli L, Louh I, Falzon L, Hampsey M, Young G, Shaffer J, Davidson KW. Association Between Learning Environment Interventions and Medical Student Well-being: A Systematic Review. JAMA. 2016;316(21):2237-2252'
    doi: 10.1001/jama.2016.17573
    pmid: '27923091'
    pmcid: PMC5240821
    url: https://doi.org/10.1001/jama.2016.17573
    source_license: CC 表示なし（© American Medical Association。PMC5240821 は著者原稿。Crossref の license なし、2026-12-28 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値（研究28件、参加者8,224人以上、取り組みの種類別の件数）はPMC収載の著者稿で確認した。対象は米国の医学部の学生で、測られたのは気持ちの健康（well-being）全般であり、燃え尽きだけを取り出した結果ではない。主張文は事実を自分の言葉で書き直した。登録側の照合（2026-12-28）：数値（28件、8,224人以上、種類別の件数3・4・7・3・5・4・3）と結論をPubMed抄録で確認。訂正（JAMA 2019;321(7):709、PMID 30778583）は「Error in Introduction」で、序論の誤りの訂正であり、このカードの数値には関わらない。CrossrefのlicenseなしでCC表示なし。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-28'
    verifier: null
    verified_at: null
    status: draft
- id: ME-215
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医学生の幸福感を高める介入を扱った系統的レビューを、さらに集めて概観した研究（Bennett-Westonら、2024年）では、レビュー13件（重なりを除いた研究94件、学生17,616人）が対象となった。個人レベルの介入であるマインドフルネスと心の健康のプログラム、およびカリキュラムレベルの介入である成績評価の合否化は、学生の幸福感を良くしうると結論づけられた。一方で、多くの介入には効果を確かめるだけの根拠がそろっておらず、レビューの質の評価でも13件中11件が非常に低い、2件が低いとされ、結論は割り引いて受け取る必要がある。
    condition:
      region: 国際
      対象: 医学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9501
    source: 'Bennett-Weston A, Keshtkar L, Jones M, Sanders C, Lewis C, Nockels K, Solomon J, Howick J. Interventions to promote medical student well-being: an overview of systematic reviews. BMJ Open. 2024;14(5):e082910'
    doi: 10.1136/bmjopen-2023-082910
    pmid: '38724055'
    pmcid: PMC11086405
    url: https://doi.org/10.1136/bmjopen-2023-082910
    source_license: CC BY-NC 4.0（Crossref の license 欄と PMC11086405 の表示で確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値（レビュー13件、研究94件、学生17,616人、質の評価が非常に低い11件・低い2件）はPMC収載の全文の抄録で確認した。対象は幸福感（well-being）全般であり、燃え尽きだけの評価ではない。ライセンスはCC BY-NC 4.0をPMCの実表示で確認済み。主張文は事実を自分の言葉で書き直した。登録側の照合（2026-12-28）：数値（13件、94研究、17,616人、非常に低い11件・低い2件）と結論をPubMed抄録で確認。ライセンスはCrossrefのlicense欄でもCC BY-NC 4.0を確認（規則上 RESTRICTED）。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-28'
    verifier: null
    verified_at: null
    status: draft
```
