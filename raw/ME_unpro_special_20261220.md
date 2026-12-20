# ME アンプロフェッショナル特集 新規事実カード（ME-163〜ME-169、計7枚）

- 作成日：2026-12-20。全件 status は draft。
- 企画書 `video_studio/unprofessional_special_plan.md` §3-3「新規に事実カードが必要な範囲（案）」の7件に対応する。
- 番号は Claude 側の指定に従う。カード番号は ME-163〜169（ME第7弾 ME-143〜162 の続きとして指定）、出典番号は SRC-9440〜9446（正式に空いている範囲として指定）。いずれも仮番号ではないが、レポジトリへの登録手続き自体は未実施で、全カードの status は draft のままである。
- 同一文献には同一の出典番号を再利用した（Mak 2017 = SRC-9440 を ME-163・ME-167・ME-169 で共用）。
- 本書は raw Markdown の納品文書であり、登録は本人経由で Claude が受け入れ検査のうえで行う。

## 出典表

| 出典 | 文献 | DOI | PMID | ライセンス（3欄） |
|---|---|---|---|---|
| SRC-9440 | Mak-van der Vossen M, et al. BMC Med Educ. 2017;17:164 | 10.1186/s12909-017-0997-x | 28915870 | CC BY 4.0／B／OPEN（PMC全文の表示で確認） |
| SRC-9441 | Papadakis MA, et al. Acad Med. 2004;79(3):244-249 | 10.1097/00001888-200403000-00011 | 14985199 | 仮表記／B／RESTRICTED |
| SRC-9442 | Papadakis MA, et al. N Engl J Med. 2005;353(25):2673-2682 | 10.1056/NEJMsa052596 | 16371633 | 仮表記／B／RESTRICTED |
| SRC-9443 | Ziring D, et al. Acad Med. 2015;90(7):913-920 | 10.1097/ACM.0000000000000737 | 25922920 | 仮表記／B／RESTRICTED |
| SRC-9444 | Mak-van der Vossen M, et al. Med Teach. 2020;42(4):372-379 | 10.1080/0142159X.2019.1692130 | 31880194 | 仮表記／B／RESTRICTED |
| SRC-9445 | Kazley AS, et al. Med Teach. 2025;47(5):894-898 | 10.1080/0142159X.2024.2385667 | 39099009 | 仮表記／B／RESTRICTED |
| SRC-9446 | Lymar L, et al. BMC Med Educ. 2025;25:1496 | 10.1186/s12909-025-08100-y | 41146155 | CC BY 4.0（BMCのOA誌）／B／OPEN |

## カード本体（YAML全文）

```yaml
- id: ME-163
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医学生のアンプロフェッショナル行動について、Mak-van der Vossenらの系統的レビュー（BMC Medical Education、2017年）では、46件の実証研究から、実際に目撃された、または学生が自認した行動の記述205件を抽出し、30の記述子（descriptors）にまとめ、4つのテーマに分類した。テーマは、関与の欠如（failure to engage：割り当てられた活動への欠席・遅刻、締切を守らない、手抜き、チームワークの不足など）、誠実さの欠如（dishonest behaviour：試験での不正、嘘、盗用、データの捏造・改ざん、規則・規程の不遵守など）、対人関係の欠如（disrespectful behaviour：不適切な言葉・非言語コミュニケーション、SNSの不適切な使用、プライバシー・守秘の違反、いじめ、差別、セクシャルハラスメントなど）、内省の欠如（poor self-awareness：フィードバックの回避・拒否、自分の不備でなく外的要因のせいにすること、自分の限界への無自覚など）である。後のAMEEガイド（2020年）では、この4テーマは「4つのIの欠如」（Involvement、Integrity、Interaction、Introspection）として提示された。
    condition:
      region: 国際
      対象: 医学生（医学部の学生）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9440
    source: 'Mak-van der Vossen M, van Mook W, van der Burgt S, Kors J, Ket JCF, Croiset G, Kusurkar R. Descriptors for unprofessional behaviours of medical students: a systematic review and categorisation. BMC Med Educ. 2017;17:164'
    doi: 10.1186/s12909-017-0997-x
    pmid: '28915870'
    pmcid: PMC5603020
    url: https://doi.org/10.1186/s12909-017-0997-x
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: '番号はClaude側の指定（ME-163・SRC-9440）。登録手続きは未実施。出典内の位置：件数（検索11,963件から46件、記述205件、30記述子、4テーマ）は抄録と本文で確認し、各テーマの記述子の内容は本文の各テーマの節で確認した。「4つのI」の呼称は原典のテーマ名そのものではなく、AMEEガイド（ME-166の出典）での再提示による。日本語のテーマ名は企画書（video_studio/unprofessional_special_plan.md）の訳に従った。ライセンスは PMC 全文のライセンス表示で CC BY 4.0 を確認した。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-20'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-20'
    by: muse
    change: 新規作成
- id: ME-164
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医師免許の処分を受けた医師と対照とを比べた症例対照研究（Papadakisら、New England Journal of Medicine、2005年）では、医学生時代にアンプロフェッショナル行動の記録があった者は、後の処分との関連が強かった（オッズ比3.0、95%信頼区間1.9〜4.8）。学生時代の行動は8つの類型に分類され、処分との関連が最も強かったのは、重度の無責任（オッズ比8.5、95%信頼区間1.8〜40.1）と、自己改善能力の重度の低下（オッズ比3.1、95%信頼区間1.2〜8.2）であった。対象は3つの医学部の卒業生で、1990年から2003年に40の州の医師会から処分を受けた235人と、対照469人である。
    condition:
      region: 米国
      対象: 医学生（医学部の学生）と卒業後の医師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9442
    source: 'Papadakis MA, Teherani A, Banach MA, Knettler TR, Rattner SL, Stern DT, Veloski JJ, Hodgson CS. Disciplinary action by medical boards and prior behavior in medical school. N Engl J Med. 2005;353(25):2673-2682'
    doi: 10.1056/NEJMsa052596
    pmid: '16371633'
    pmcid: null
    url: https://doi.org/10.1056/NEJMsa052596
    source_license: © Massachusetts Medical Society（仮表記、実際の表示文は未確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: 先行研究として、カリフォルニア大学サンフランシスコ校の卒業生を対象とした症例対照研究（Papadakisら、Academic Medicine、2004年、出典 SRC-9441）でも、学生時代の評価記録に懸念以上の否定的記述があった者は後の処分と関連した（処分例68人・対照196人、オッズ比2.15、95%信頼区間1.15〜4.02）
  uncertainty: '番号はClaude側の指定（ME-164・SRC-9442／SRC-9441）。登録手続きは未実施。出典内の位置：数値（オッズ比3.0・8.5・3.1、対象数）は主出典の抄録で確認し、裏づけの数値は Academic Medicine 2004年論文の抄録で確認した。8類型の個別の名称は原典全文（有料）に基づく企画段階の確認記録によるもので、本カードの主張には類型の総数のみを含めた。ライセンスの実際の表示文は未確認のため仮表記とした。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-20'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-20'
    by: muse
    change: 新規作成
- id: ME-165
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 米国・カナダの医学部を対象とした調査（Ziringら、Academic Medicine、2015年）では、LCME認定校153校のうち93校（60.8%）が回答し、79.6%の学校がプロフェッショナリズムのラプス（逸脱）に関する具体的な方針と手続きを持っていた。各校が挙げた最も多いラプスをPapadakisの行動領域で集計すると、頻度順に、責任（遅刻・欠席、締切の遅れ）、医療環境との関係（試験の不正、データの偽造、チームとのコミュニケーション不良）、自己改善能力の低下（傲慢・敵対的・防御的な態度）、患者との関係であった。一部の学校では、重罪、患者情報の偽造、入学・研修の出願書類の虚偽、処方箋の偽造が退学事由になりうるとされた。是正の方法として多かったのは、メンタルヘルス評価の義務づけ（82.2%）、是正課題（73.3%）、プロフェッショナリズムのメンター付け（73.3%）であり、制度の強みとして、小さな違反を早期に捉えることが挙げられた。
    condition:
      region: 米国・カナダ
      対象: 医学部（LCME認定校）と医学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9443
    source: 'Ziring D, Danoff D, Grosseman S, Langer D, Esposito A, Jan MK, Rosenzweig S, Novack D. How do medical schools identify and remediate professionalism lapses in medical students? A study of U.S. and Canadian medical schools. Acad Med. 2015;90(7):913-920'
    doi: 10.1097/ACM.0000000000000737
    pmid: '25922920'
    pmcid: null
    url: https://doi.org/10.1097/ACM.0000000000000737
    source_license: © Lippincott Williams & Wilkins（仮表記、実際の表示文は未確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '番号はClaude側の指定（ME-165・SRC-9443）。登録手続きは未実施。出典内の位置：調査規模（93校・60.8%、79.6%）と是正方法の割合は抄録で確認した。ラプスの頻度順と退学事由の例は、原典全文に基づく Academy for Professionalism in Health Care の要約および原典を引用した総説で照合した（原典全文は有料で、本検証では直接読めていない）。「責任に関するラプスが56%」とする二次資料もあるが、原典での確認が取れていないため本カードには含めていない。是正方法の割合の分母は、是正の実績を報告した90校である。ライセンスの実際の表示文は未確認のため仮表記とした。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-20'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-20'
    by: muse
    change: 新規作成
- id: ME-166
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: AMEEガイド（Mak-van der Vossenら、Medical Teacher、2020年）は、医学生のアンプロフェッショナル行動の同定に「4つのIの欠如」（関与・誠実さ・対人関係・内省）の枠組みを用いることを示し、あわせて学生の行動プロファイルを、省察（reflectiveness）と適応（adaptability）の2つの次元で分けた4類型で捉えることを示した。4類型は、偶発的（accidental）、困難を抱えた（struggling）、制度を逆手に取る（gaming-the-system：省察を伴わず、合格のために行動だけを合わせる）、否認する（disavowing：省察も適応も示さない）である。プロファイルによって必要な指導が異なるため、行動そのものの分類に加えて、学生がどのプロファイルかを見立てることが、報告と是正の出発点になる。
    condition:
      region: 国際
      対象: 医学生（医学部の学生）と医学教育者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9444
    source: 'Mak-van der Vossen M, Teherani A, van Mook W, Croiset G, Kusurkar RA. How to identify, address and report students'' unprofessional behaviour in medical school. Med Teach. 2020;42(4):372-379'
    doi: 10.1080/0142159X.2019.1692130
    pmid: '31880194'
    pmcid: null
    url: https://doi.org/10.1080/0142159X.2019.1692130
    source_license: © Taylor & Francis（仮表記、実際の表示文は未確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '番号はClaude側の指定（ME-166・SRC-9444）。登録手続きは未実施。出典内の位置：4プロファイルと2次元は、AMEEガイド全文（フローニンゲン大学のリポジトリ掲載版）で確認した。プロファイルのモデル自体は、同じ著者らの先行研究（Advances in Health Sciences Education、2019年、DOI 10.1007/s10459-018-9861-y）で提示され、AMEEガイドに取り込まれたものである。各プロファイルの指導上の含意の細部は本カードに含めていない。ライセンスの実際の表示文は未確認のため仮表記とした。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-20'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-20'
    by: muse
    change: 新規作成
- id: ME-167
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医学生のSNSの不適切な使用は、アンプロフェッショナル行動の分類（Mak-van der Vossenら、BMC Medical Education、2017年）では「対人関係の欠如」に含まれる記述子である。同レビューでは、近年の研究で報告が増えた例として、患者との臨床経験について投稿すること、実習先や大学を否定的に書くこと、同級生の不名誉な写真を投稿することが挙げられている。投稿の内容によっては、患者が特定されることで守秘・プライバシーの違反にもつながる行動である。
    condition:
      region: 国際
      対象: 医学生（医学部の学生）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9440
    source: 'Mak-van der Vossen M, van Mook W, van der Burgt S, Kors J, Ket JCF, Croiset G, Kusurkar R. Descriptors for unprofessional behaviours of medical students: a systematic review and categorisation. BMC Med Educ. 2017;17:164'
    doi: 10.1186/s12909-017-0997-x
    pmid: '28915870'
    pmcid: PMC5603020
    url: https://doi.org/10.1186/s12909-017-0997-x
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: '番号はClaude側の指定（ME-167）。登録手続きは未実施。主出典は ME-163 と同じ文献のため、既存の出典 SRC-9440 を再利用した。出典内の位置：SNSの3つの例は本文の disrespectful behaviour の節で確認した。国内の大学・医学部が定めるSNS利用の指針の内容は本カードには含めていない（追加確認が必要）。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-20'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-20'
    by: muse
    change: 新規作成
- id: ME-168
  domain: ME
  subdomain: ICTを用いた教育
  assertion:
    plain_statement_ja: 生成AIの利用が不正に当たるかどうかについて、医療系学生の認識は割れている。医療専門職の大学院プログラムの学生ら約400人を対象とした調査（Kazleyら、Medical Teacher、2025年）では、多くの学生が、テストや論文など成績評価される課題での生成AIの使用には学問的誠実さへの懸念があると認める一方、評価の対象でない学習での使用は許容できると考える学生も多かった。ウクライナの単一大学の医学生・研修医・博士課程学生244人を対象とした調査（Lymarら、BMC Medical Education、2025年）では、84%が学業目的でAIを使っており、エッセイの作成に使ったと認めた者が14%、既製の課題をそのまま提出したと認めた者が9%いた。AIの使用を不正と考える者は36%、許容できると考える者は26%、判断がつかない者は38%であった。
    condition:
      region: 米国・ウクライナ
      対象: 医療系の学生（医学生を含む）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9445
    source: 'Kazley AS, Andresen C, Mund A, Blankenship C, Segal R. Is use of ChatGPT cheating? Students of health professions perceptions. Med Teach. 2025;47(5):894-898'
    doi: 10.1080/0142159X.2024.2385667
    pmid: '39099009'
    pmcid: null
    url: https://doi.org/10.1080/0142159X.2024.2385667
    source_license: © Taylor & Francis（仮表記、実際の表示文は未確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: 数値の裏づけとして、ウクライナの調査（Lymarら、BMC Medical Education、2025年、出典 SRC-9446、DOI 10.1186/s12909-025-08100-y、PMID 41146155）の抄録で、AI使用率84%、エッセイ作成14%、既製課題の提出9%、不正と考える36%・許容26%・未判断38%を確認した
  uncertainty: '番号はClaude側の指定（ME-168・SRC-9445／SRC-9446）。登録手続きは未実施。出典内の位置：数値は両論文とも抄録で確認した。対象は、Kazleyらが米国の医療専門職の大学院プログラム（学部医学生に限らない）、Lymarらがウクライナの単一大学であり、日本の医学生の実態を直接示すものではない。生成AIに関する国内の制度と大学の対応は ME-062・ME-068 が扱う。ライセンスの実際の表示文は主出典について未確認のため仮表記とした（裏づけ出典は BMC のオープンアクセス誌）。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-20'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-20'
    by: muse
    change: 新規作成
- id: ME-169
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医学生によるハラスメントに当たる行動は、アンプロフェッショナル行動の分類（Mak-van der Vossenら、BMC Medical Education、2017年）では「対人関係の欠如」に位置づけられ、いじめ、差別、セクシャルハラスメントが記述子として挙げられている。これらの行動の対象は、教員やスタッフ、患者とその家族、同級生に及ぶ。文化・宗教への無配慮も、同じテーマの中で報告されている。
    condition:
      region: 国際
      対象: 医学生（医学部の学生）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9440
    source: 'Mak-van der Vossen M, van Mook W, van der Burgt S, Kors J, Ket JCF, Croiset G, Kusurkar R. Descriptors for unprofessional behaviours of medical students: a systematic review and categorisation. BMC Med Educ. 2017;17:164'
    doi: 10.1186/s12909-017-0997-x
    pmid: '28915870'
    pmcid: PMC5603020
    url: https://doi.org/10.1186/s12909-017-0997-x
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: '番号はClaude側の指定（ME-169）。登録手続きは未実施。主出典は ME-163 と同じ文献のため、既存の出典 SRC-9440 を再利用した。出典内の位置：いじめ・差別・セクシャルハラスメントの記述子と、対象が教員・スタッフ・患者と家族・同級生に及ぶことは本文の disrespectful behaviour の節で確認した。学生が被害を受ける側の実態（指導する側からのハラスメント等）は本分類の対象ではなく、国内の医学部における実態調査の数値は本カードには含めていない（追加調査が必要）。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-20'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-20'
    by: muse
    change: 新規作成

```

## 独立検証の結果（要約）

作成と分けた独立検証を実施した。書誌は PubMed・Crossref・原典（全文または抄録）で照合し、数値・分類項目は原典と突き合わせた。詳細は `UP_cards_verification.md`。

- 問題なし：5枚（ME-163、ME-166、ME-167、ME-168、ME-169）
- 要修正：1枚（ME-165。是正方法の割合の分母の明記を uncertainty に追記して反映済み。頻度順の裏づけ範囲の限定は未解決側にも記載）
- 未解決：2枚分（ME-164：8類型の個別名称は原典全文（有料）未確認のため主張に含めていない。ME-165：頻度順・退学事由は原典全文でなく原典に基づく要約・引用総説で照合）

## 未解決事項（解消扱いにしない）

1. SRC-9441〜SRC-9445 のライセンス実際の表示文が未確認で、カード内は仮表記。登録時に実際の表示で確認すること。
2. ME-165 のラプス頻度順と退学事由の例は、原典全文（有料）を直接読めていない。Academy for Professionalism in Health Care の原典要約と、原典を引用した総説（Irby & Hamstra 2016）で一致を確認した範囲。
3. ME-164 の Papadakis 8類型の個別名称は、企画段階の全文確認記録による。カードの主張には総数のみを含めた。
4. ME-167・ME-169 とも、国内の指針・実態調査の数値は含めていない（企画書でも追加調査が必要とされた範囲）。
