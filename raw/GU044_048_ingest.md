# TORS_001 補強カード 取り込み用（元：raw/GU044_048_supplement_20261229.md）

登録側で照合。主張文は変更していない。

## ID と欠番

- 仮番号 GU-044〜048・SRC-9504〜9508 は、登録済みの番号と重ならないことを確かめ、そのまま使う。
- SRC-9502・SRC-9503 は欠番扱い（IPF_001 v2 の IL-063・IL-064 の出典として空けておく。届いたらこの番号で登録する）。

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9504 | George AO, Olalekan A, Omiko R, et al. Trends in the Management of Testicular Torsion: A Scoping Review of Delays and Outcomes. Cureus. 2025;17(9):e92624 | 10.7759/cureus.92624 | 41111774 | ライセンスを API で確認できず（Cureus は通常 CC BY 4.0、要確認） | B | UNKNOWN | GU-044 |
| SRC-9505 | Pogorelić Z, Mrklić I, Jurić I. Do not forget to include testicular torsion in differential diagnosis of lower acute abdominal pain in young males. J Pediatr Urol. 2013;9(6 Pt B):1161-1165 | 10.1016/j.jpurol.2013.04.018 | 23743132 | CC 表示なし（Elsevier） | B | RESTRICTED | GU-045 |
| SRC-9506 | European Association of Urology. EAU Guidelines on Paediatric Urology. EAU Guidelines Office.（第8章 Acute Scrotum、uroweb 掲載版、2026-12-29 確認） |  |  | © EAU、CC 表示なし | B | RESTRICTED | GU-046 |
| SRC-9507 | Barbosa JA, Tiseo BC, Barayan GA, Rosman BM, Torricelli FCM, Passerotti CC, et al. Development and initial validation of a scoring system to diagnose testicular torsion in children. J Urol. 2013;189(5):1859-1864 | 10.1016/j.juro.2012.10.056 | 23103800 | CC 表示なし（Elsevier）。2014年に訂正あり | B | RESTRICTED | GU-047 |
| SRC-9508 | Adelman WP, Joffe A. The adolescent with a painful scrotum. Contemporary Pediatrics. 2000;3:111（電子版、2000-03-01） |  |  | © Contemporary Pediatrics、CC 表示なし | B | RESTRICTED | GU-048 |

## カード

```yaml
- id: GU-044
  domain: GU
  subdomain: 精巣捻転症
  assertion:
    plain_statement_ja: 精巣捻転症の遅れと転帰を調べた2025年のスコーピングレビューでは、対象10研究・急性陰嚢痛1,910人（捻転が確定したのは1,529人）で、精巣を残せた割合は研究ごとに12%から82%と幅があり、全体では41.5%にとどまった。残せた割合は発症から6時間以内で最も高く、その後は急に下がり、遅れが転帰を決める最も大きな要因だった。
    condition:
      region: 国際
      study: スコーピングレビュー（2010〜2025年の研究10件、Cureus 2025年）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9504
    source: 'George AO, Olalekan A, Omiko R, et al. Trends in the Management of Testicular Torsion: A Scoping Review of Delays and Outcomes. Cureus. 2025;17(9):e92624'
    doi: 10.7759/cureus.92624
    pmid: '41111774'
    pmcid: PMC12535219
    url: https://doi.org/10.7759/cureus.92624
    source_license: ライセンスは API で確認できず（Crossref の license 欄が空、PMC の表示は「Copyright © 2025, George et al.」のみ取得。2026-12-29 登録時）
    legal_basis: B
    source_class: UNKNOWN
    corroboration: null
  uncertainty: 数値はPubMed収載の抄録で確認し、全体で残せた割合41.5%と6時間以内で最も高い点は複数の紹介ページでも一致した。主張文は事実表から自分の言葉で組み立てた。登録側の照合（2026-12-29）：数値（10研究、1,910人、捻転確定1,529人、12〜82%、全体41.5%、6時間以内で最も高い）と結論をPubMed抄録とPMC全文で確認。Cureus誌は通常CC BY 4.0で公表され、既存のCureusの出典はOPENとしているが、この論文のライセンスはAPIの応答で確認できなかったため、source_classはUNKNOWNとし、PMCの論文ページでライセンス表示を確かめることが要確認。なお本文の方法の節では検索期間を2011年1月〜2025年7月としており、抄録の「2010〜2025年」と食い違う。
  curriculum:
    core_curriculum: 'PS-02-10-05 (id: JkxnuSA)；TBL-01-00-351 (id: JlvnmAQ)'
    kokushi: 医学各論 Ⅷ-10-B-⑥（精巣捻転症、a）
  publication_info:
    created: '2026-12-29'
    verifier: null
    verified_at: null
    status: draft
- id: GU-045
  domain: GU
  subdomain: 精巣捻転症
  assertion:
    plain_statement_ja: 小児の精巣捻転症では、精巣の痛みではなく下腹部の痛みだけを訴えて受診することがある。捻転で手術した小児84例の後ろ向き検討では、初めは腹痛だけで陰嚢の痛みがなかった例が9例（11%）あり、そのうち6例は最初の診察で精巣を診察されておらず、9例のうち5例で精巣が失われた。残せた例で症状の持続は平均4時間、失った例では平均39時間だった。急性の下腹部痛を訴える小児・思春期の男子では、精巣を含む外陰部の診察が欠かせない。
    condition:
      region: クロアチア
      study: 精巣捻転症で手術した小児の後ろ向き検討（単一施設、1999〜2012年）
      population: 精巣捻転症で手術した小児84例
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9505
    source: Pogorelić Z, Mrklić I, Jurić I. Do not forget to include testicular torsion in differential diagnosis of lower acute abdominal pain in young males. J Pediatr Urol. 2013;9(6 Pt B):1161-1165
    doi: 10.1016/j.jpurol.2013.04.018
    pmid: '23743132'
    pmcid: null
    url: https://doi.org/10.1016/j.jpurol.2013.04.018
    source_license: CC 表示なし（Elsevier。Crossref の license は TDM 用のみ、2026-12-29 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 単一施設の後ろ向き検討であり、腹痛の有無の記録には情報バイアスの可能性があると著者らも述べている。別の後ろ向き検討（Moran GW ら、Pediatr Emerg Care. 2024）でも非典型的な症状・病歴は41%で、腹痛が26%と最も多く、本カードの方向性と一致する。主張文は事実表から自分の言葉で組み立てた。登録側の照合（2026-12-29）：対象84例のうち腹痛のみ9例（9/84＝約11%）、最初の診察で精巣を診ていない6例、温存4例・喪失5例、症状の持続4時間・39時間をPubMed抄録で確認。Moranら2024の数値は登録側では照合していない。
  curriculum:
    core_curriculum: 'PS-02-10-05 (id: JkxnuSA)；TBL-01-00-351 (id: JlvnmAQ)'
    kokushi: 医学各論 Ⅷ-10-B-⑥（精巣捻転症、a）
  publication_info:
    created: '2026-12-29'
    verifier: null
    verified_at: null
    status: draft
- id: GU-046
  domain: GU
  subdomain: 精巣捻転症
  assertion:
    plain_statement_ja: 小児の急性陰嚢症について、欧州泌尿器科学会の小児泌尿器ガイドラインは、精巣捻転症の診断は病歴と身体所見に基づくと位置づける。捻転では精巣が横向きの異常な位置にあることが精巣上体炎より多く、精巣挙筋反射の消失は感度100%・特異度66%とされる。陰嚢を持ち上げると痛みが和らぐのは精巣上体炎で、捻転では和らがない（Prehn徴候）。所見を点数化するTWISTのようなスコアは判断の助けにはなるが、それだけで捻転を証明も否定もできない。
    condition:
      region: 欧州
      study: ガイドライン（EAU Guidelines on Paediatric Urology、Acute Scrotum の章）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9506
    source: European Association of Urology. EAU Guidelines on Paediatric Urology. EAU Guidelines Office.（第8章 Acute Scrotum、uroweb 掲載版、2026-12-29 確認）
    doi: null
    pmid: null
    pmcid: null
    url: https://uroweb.org/guidelines/paediatric-urology/chapter/acute-scrotum
    source_license: © European Association of Urology（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: uroweb 掲載版を2026-12-29に確認した。感度・特異度はガイドラインが引用する一次研究の値である。主張文は自分の言葉で組み立てた。登録側の照合（2026-12-29）：uroweb 掲載の急性陰嚢症の章で、診断は症状と身体所見に基づくこと、異常な（水平の）精巣の位置が精巣上体炎より捻転で多いこと、精巣挙筋反射の消失の感度100%・特異度66%、Prehn徴候、TWISTなどのスコアは捻転を証明も否定もできないことを確認した。ページに版の年次の表示はなく、同じガイドラインの別の章は SRC-4723（2026年版）として登録済み。識別子のない資料のため API での照合はできない。
  curriculum:
    core_curriculum: 'PS-02-10-05 (id: JkxnuSA)；TBL-01-00-351 (id: JlvnmAQ)'
    kokushi: 医学各論 Ⅷ-10-B-⑥（精巣捻転症、a）
  publication_info:
    created: '2026-12-29'
    verifier: null
    verified_at: null
    status: draft
- id: GU-047
  domain: GU
  subdomain: 精巣捻転症
  assertion:
    plain_statement_ja: TWISTスコアは、急性陰嚢症の小児で精巣捻転症を点数で見分ける道具で、精巣の腫れ2点、触って硬い精巣2点、精巣挙筋反射の消失1点、吐き気・嘔吐1点、高い位置の精巣1点の、合計7点で評価する。急性陰嚢痛の小児338人を前向きに集めた開発研究では、2点以下では捻転がなく（陰性的中率100%）、5点以上は全例が捻転だった（陽性的中率100%）。中間の3〜4点では超音波検査が勧められる。
    condition:
      region: 米国
      study: スコアの開発と初期検証（前向き338人、うち捻転51人。ボストン小児病院）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9507
    source: Barbosa JA, Tiseo BC, Barayan GA, Rosman BM, Torricelli FCM, Passerotti CC, et al. Development and initial validation of a scoring system to diagnose testicular torsion in children. J Urol. 2013;189(5):1859-1864
    doi: 10.1016/j.juro.2012.10.056
    pmid: '23103800'
    pmcid: null
    url: https://doi.org/10.1016/j.juro.2012.10.056
    source_license: CC 表示なし（Elsevier。Crossref の license は TDM 用のみ、2026-12-29 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 開発研究の構成要素と的中率は、抄録の二次資料（ACR の根拠一覧、Nat Rev Urol の紹介、総説）で一致を確認した。後の系統的レビューとメタ解析（Qin KR, Qu LG. J Urol. 2022;208(1):62-70）でも Barbosa の3区分が最も正確で AUC は 0.924 とされた。5点のカットオフの感度・特異度の細部は二次資料間で表記が揺れるため主張には入れていない。主張文は事実表から自分の言葉で組み立てた。登録側の照合（2026-12-29）：構成要素と配点、前向き338人（捻転51人）、2点と5点のカットオフでの陰性・陽性的中率100%、中間リスクだけに超音波を勧めることをPubMed抄録で確認。この論文には訂正（J Urol. 2014;192(2):619）が出ているが、訂正の内容は取得できず、要確認。Qin・Qu 2022 の数値は登録側では照合していない。
  curriculum:
    core_curriculum: 'PS-02-10-05 (id: JkxnuSA)；TBL-01-00-351 (id: JlvnmAQ)'
    kokushi: 医学各論 Ⅷ-10-B-⑥（精巣捻転症、a）
  publication_info:
    created: '2026-12-29'
    verifier: null
    verified_at: null
    status: draft
- id: GU-048
  domain: GU
  subdomain: 精巣捻転症
  assertion:
    plain_statement_ja: 陰嚢にペンライトなどの光を当てる透光試験は、水がたまった陰嚢水腫では光を通すため、その見分けに使われる。一方、痛みを伴う陰嚢の診察では当てにできない。精巣捻転症の早期には光を通さず、時間がたって反応性の水腫が生じると一部が光を通すことがあるため、光を通したかどうかで捻転を否定することはできない。
    condition:
      region: 米国
      study: 思春期の痛みのある陰嚢に関する総説（Contemporary Pediatrics、2000年）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9508
    source: Adelman WP, Joffe A. The adolescent with a painful scrotum. Contemporary Pediatrics. 2000;3:111（電子版、2000-03-01）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.contemporarypediatrics.com/view/adolescent-painful-scrotum
    source_license: © Contemporary Pediatrics（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 水腫が透光性を示す点は既存カード GU-035（Tiemstra 2008）とも一致する。EAU 小児泌尿器ガイドラインの急性陰嚢症の章は透光試験に触れておらず、捻転の評価の中心には置かれていない。主張文は自分の言葉で組み立てた。登録側の照合（2026-12-29）：電子版で、早期の捻転では光を通さないこと、後に反応性の水腫が生じると一部が光を通しうること、痛みのある陰嚢では透光試験はあまり役に立たないことを確認した（2000年3月1日掲載、ページ上の書誌は「Contemporary Pediatrics 2000;3:111」）。識別子のない資料のため API での照合はできない。
  curriculum:
    core_curriculum: 'PS-02-10-05 (id: JkxnuSA)；TBL-01-00-351 (id: JlvnmAQ)'
    kokushi: 医学各論 Ⅷ-10-B-⑥（精巣捻転症、a）
  publication_info:
    created: '2026-12-29'
    verifier: null
    verified_at: null
    status: draft
```
