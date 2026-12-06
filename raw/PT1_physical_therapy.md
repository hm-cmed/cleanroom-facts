# 理学療法 第1陣（PT1）— BS・KN・AS・ET・PA・MS・NP・CP・LF・AT・DP・PM（34件）

依頼：`docs/tasks/round_PT1_request.md`（三原弘、2026-12-06）。もとになる分割案：`proposals/new_professions/BATCH1_PROPOSAL_20261206.md` 第2部 理学療法。レポジトリ側の検討：`proposals/new_professions/review_batch1_20261206.md`。受け入れ仕様：`docs/tasks/specs/roundPT1.yaml`（目標25〜45件）。

- 作成は34件（BS 3、KN 1、AS 5、ET 4、PA 2、MS 4、NP 3、CP 2、LF 2、AT 2、DP 5、PM 1）。
- 出典は新規23件（SRC-5900〜5999 の範囲内）と再利用6件。未使用の番号は SRC-5907〜5919、SRC-5923〜5939、SRC-5942〜5959、SRC-5965〜5974、SRC-5981〜5999 で、今後も使わない。
- 組み立て時に直した点：理学療法士及び作業療法士法がパートA（BS-001）とパートE（PM-001）で別々に新規登録されていたため、SRC-5900 に一本化した（旧 SRC-5981 は未使用）。
- kokushi は全34件に記入した（出題基準・令和6年版の原典で確認）。core_curriculum は全件 null（協会のモデル・コア・カリキュラムの番号・項目名を原典で確認できなかったため。§3 参照）。

## §1 出典表

### 既存出典（再利用）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-312 | 日本循環器学会・日本心臓リハビリテーション学会ほか. 心血管疾患におけるリハビリテーションに関するガイドライン（2021年改訂版）. 2021年3月27日発行 | null | null | （無断転載を禁ずる）© 日本循環器学会・日本心臓リハビリテーション学会 | B | RESTRICTED | AS-005、ET-001、ET-002、ET-004 |
| SRC-1666 | 日本神経学会（監修）, 「パーキンソン病診療ガイドライン」作成委員会（編）. パーキンソン病診療ガイドライン2018. 医学書院; 2018 | null | null | 医学書院（パーキンソン病診療ガイドライン2018、CC表示なし） | B | RESTRICTED | NP-003 |
| SRC-1789 | 日本整形外科学会・日本腰痛学会 監修、日本整形外科学会診療ガイドライン委員会・腰痛診療ガイドライン策定委員会 編. 腰痛診療ガイドライン2019 改訂第2版. 南江堂. 2019 | null | null | 書籍（南江堂）、CC 表示なし | B | RESTRICTED | MS-003 |
| SRC-2009 | Palisano R, et al. Development and reliability of a system to classify gross motor function in children with cerebral palsy. Dev Med Child Neurol. 1997;39(4):214-223 | 10.1111/j.1469-8749.1997.tb07414.x | 9183258 | Developmental Medicine and Child Neurology（Wiley、CC表示なし） | B | RESTRICTED | DP-005（裏づけ） |
| SRC-4431 | 日本脳卒中学会 脳卒中ガイドライン委員会 編. 脳卒中治療ガイドライン2021〔改訂2025〕（第3版）. 協和企画. 2025（ISBN 978-4-87794-241-0） | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | PA-001、NP-001、NP-002 |
| SRC-5803 | 介護保険法（平成9年法律第123号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LF-002（裏づけ） |

### 新規出典（SRC-5900〜5999）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-5900 | 理学療法士及び作業療法士法（昭和40年法律第137号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | BS-001、PM-001 |
| SRC-5901 | 公益社団法人日本理学療法士協会（監修）、一般社団法人日本理学療法学会連合理学療法標準化検討委員会ガイドライン部会（編）. 理学療法ガイドライン 第2版. 医学書院. 2021年. ISBN 978-4-260-04697-8 | null | null | ライセンス表示を確認できず（書籍） | B | RESTRICTED | BS-002、BS-003 |
| SRC-5902 | 日本整形外科学会・日本リハビリテーション医学会・日本足の外科学会. 関節可動域表示ならびに測定法（2022年4月改訂）. 日本整形外科学会雑誌. 2022;96:75-86 | null | null | ライセンス表示を確認できず | B | RESTRICTED | AS-001 |
| SRC-5903 | ATS Committee on Proficiency Standards for Clinical Pulmonary Function Laboratories. ATS Statement: Guidelines for the Six-Minute Walk Test. Am J Respir Crit Care Med. 2002;166(1):111-117 | 10.1164/ajrccm.166.1.at1102 | 12091180 | 出版社の標準的な再利用条件（Crossref のライセンス情報による。CC 等のオープンライセンスではない） | B | RESTRICTED | AS-002 |
| SRC-5904 | Berg KO, Wood-Dauphinee SL, Williams JI, Maki B. Measuring balance in the elderly: validation of an instrument. Can J Public Health. 1992;83 Suppl 2:S7-11 | null | 1468055 | ライセンス表示を確認できず | B | RESTRICTED | AS-003 |
| SRC-5905 | Podsiadlo D, Richardson S. The timed "Up & Go": a test of basic functional mobility for frail elderly persons. J Am Geriatr Soc. 1991;39(2):142-148 | 10.1111/j.1532-5415.1991.tb01616.x | 1991946 | 出版社（Wiley）の標準的な利用条件（Crossref のライセンス情報による。オープンライセンスではない） | B | RESTRICTED | AS-004 |
| SRC-5906 | Liu Y, Lu K, Yan S, Sun M, Lester DK, Zhang K. Gait phase varies over velocities. Gait Posture. 2014;39(2):756-760 | 10.1016/j.gaitpost.2013.10.009 | 24192276 | 出版社（Elsevier）の標準的な利用条件（オープンライセンスの表示なし） | B | RESTRICTED | KN-001 |
| SRC-5920 | 日本整形外科学会 監修、日本整形外科学会診療ガイドライン委員会・変形性膝関節症診療ガイドライン策定委員会 編. 変形性膝関節症診療ガイドライン2023. 南江堂. 2023 | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | PA-002、MS-002 |
| SRC-5921 | 日本整形外科学会・日本骨折治療学会 監修、日本整形外科学会診療ガイドライン委員会・大腿骨頚部/転子部骨折診療ガイドライン策定委員会 編. 大腿骨頚部/転子部骨折診療ガイドライン2021（改訂第3版）. 南江堂. 2021（ISBN 978-4-524-22913-0） | null | null | 本書の無断複写を禁じます（© 日本整形外科学会、2021） | B | RESTRICTED | MS-001、MS-004 |
| SRC-5922 | 厚生労働省. 健康づくりのための身体活動・運動ガイド2023 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | ET-003 |
| SRC-5940 | 日本糖尿病学会 編. 糖尿病診療ガイドライン2024. 南江堂. 2024 | 10.15106/9784524204250 | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | CP-001 |
| SRC-5941 | 日本リハビリテーション医学会診療ガイドライン委員会 がんのリハビリテーション診療ガイドライン委員会 編. がんのリハビリテーション診療ガイドライン 第3版. 診断と治療社. 2026（ISBN 978-4-7878-2725-8） | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | CP-002 |
| SRC-5960 | Mahoney FI, Barthel DW. Functional evaluation: the Barthel Index. Maryland State Medical Journal. 1965;14:61-65 | null | 14258950 | Maryland State Medical Society が著作権を保持し、非商用目的では出典明記により自由使用可とされるが、CC BY ではない | B | RESTRICTED | LF-001 |
| SRC-5961 | 厚生省. 住宅改修の種類（平成11年3月31日 厚生省告示第95号） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LF-002 |
| SRC-5962 | 厚生労働省. 福祉用具・住宅改修の概要（介護保険における住宅改修の概要を含む、介護保険福祉用具・住宅改修評価検討会資料） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | LF-002（裏づけ） |
| SRC-5963 | 補装具の種目、購入又は修理に要する費用の額の算定等に関する基準（平成18年9月29日 厚生労働省告示第528号、令和8年8月31日 こども家庭庁・厚生労働省告示第9号による第18次改正までを反映した現行版） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | AT-001、AT-002 |
| SRC-5964 | 補装具の適切な支給実現のための制度・仕組みの提案に関する研究班. 補装具費支給判定基準マニュアル ―支援者のための―. 平成28年3月（平成27年度厚生労働科学研究費補助金（障害者対策総合研究事業）、国立障害者リハビリテーションセンター研究所） | null | null | 厚生労働科学研究費補助金による研究報告書（ライセンス表示を確認できず） | B | GOV_JP | AT-002（裏づけ） |
| SRC-5975 | WHO Multicentre Growth Reference Study Group. WHO Motor Development Study: Windows of achievement for six gross motor development milestones. Acta Paediatr Suppl. 2006;450:86-95 | 10.1111/j.1651-2227.2006.tb02379.x | 16817682 | Acta Paediatrica（Wiley、CC表示なし） | B | RESTRICTED | DP-001 |
| SRC-5976 | Satake S, Arai H. The revised Japanese version of the Cardiovascular Health Study criteria (revised J-CHS criteria). Geriatr Gerontol Int. 2020;20(10):992-993 | 10.1111/ggi.14005 | 33003255 | Geriatrics & Gerontology International（Wiley、CC表示なし） | B | RESTRICTED | DP-002 |
| SRC-5977 | Chen LK, Hsiao FY, Akishita M, et al. A focus shift from sarcopenia to muscle health in the Asian Working Group for Sarcopenia 2025 Consensus Update. Nat Aging. 2025;5(11):2164-2175 | 10.1038/s43587-025-01004-y | 41188603 | Nature Aging（Springer Nature、CC表示なし） | B | RESTRICTED | DP-003 |
| SRC-5978 | Chen LK, et al. Asian Working Group for Sarcopenia: 2019 Consensus Update on Sarcopenia Diagnosis and Treatment. J Am Med Dir Assoc. 2020;21(3):300-307.e2 | 10.1016/j.jamda.2019.12.012 | 32033882 | Journal of the American Medical Directors Association（Elsevier、CC表示なし） | B | RESTRICTED | DP-003（裏づけ） |
| SRC-5979 | 日本整形外科学会. ロコモ度を判定する「臨床判断値」に「ロコモ度3」を追加（2020年9月10日公表） | null | null | 日本整形外科学会の公表資料（CC表示なし） | B | RESTRICTED | DP-004 |
| SRC-5980 | Palisano R, Rosenbaum P, Bartlett D, Livingston M. Gross Motor Function Classification System – Expanded and Revised (GMFCS-E&R). CanChild Centre for Childhood Disability Research, McMaster University. 2007 | null | null | CanChild（McMaster University、個人利用は無償だが商用利用には許諾が必要で、CC表示なし） | B | RESTRICTED | DP-005 |

## §2 カード

```yaml
- id: BS-001
  domain: BS
  subdomain: 法的定義
  assertion:
    plain_statement_ja: 理学療法は、理学療法士及び作業療法士法（昭和40年法律第137号）第2条第1項で、身体に障害のある者に対し、主としてその基本的動作能力の回復を図るため、治療体操その他の運動を行なわせ、及び電気刺激、マッサージ、温熱その他の物理的手段を加えることと定義される。理学療法士は同条第3項で、厚生労働大臣の免許を受けて、理学療法士の名称を用いて、医師の指示の下に理学療法を行なうことを業とする者と定められる。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5900
    source: 理学療法士及び作業療法士法（昭和40年法律第137号）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/340AC0000000137
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：理学療法士及び作業療法士法 第2条第1項（理学療法の定義）、第2条第3項（理学療法士の定義）。e-Gov 法令検索の現行法で条文を確認した（2026-12-06）。条文では「マツサージ」と表記されるが、本カードでは現代表記「マッサージ」で記した。
  curriculum:
    kokushi: PT国試R6 保健医療福祉とリハビリテーションの理念 保健医療福祉
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: BS-002
  domain: BS
  subdomain: 理学療法過程
  assertion:
    plain_statement_ja: 理学療法は、評価から再評価へと循環する一連の過程（理学療法過程）として進められる。情報収集と検査・測定による評価を行い、その結果を統合と解釈によって整理して問題点を抽出し、目標を設定してプログラムを立案し、介入を実施した後に再評価を行い、計画の修正と次の評価へつなげる。この循環を繰り返すことで、介入の効果を確かめながら目標の達成を目指すのが理学療法の基本的な進め方である。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5901
    source: 公益社団法人日本理学療法士協会（監修）、一般社団法人日本理学療法学会連合理学療法標準化検討委員会ガイドライン部会（編）. 理学療法ガイドライン 第2版. 医学書院. 2021年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: ライセンス表示を確認できず（書籍）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：理学療法ガイドライン第2版が臨床実践の基盤として前提する理学療法の進め方。ただし、書籍本文における理学療法過程の定義や図示の逐語的な確認は、公開されている範囲ではできなかった（§4）。段階の呼称は、理学療法士国家試験出題基準（令和6年版）の理学療法評価学「時期と手順」の中項目（評価計画の立案と説明、評価の実施、解釈、統合、問題点・利点の抽出、目標設定、治療計画立案）とも一致する。
  curriculum:
    kokushi: PT国試R6 理学療法評価学 時期と手順
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: BS-003
  domain: BS
  subdomain: 診療ガイドラインの活用
  assertion:
    plain_statement_ja: 理学療法ガイドライン第2版は、Minds（公益財団法人日本医療機能評価機構）の診療ガイドライン作成の方法に準じて作成され、21領域・41疾患/外傷について195のクリニカルクエスチョン（CQ）を扱い、推奨文129とステートメント66が示される。各CQへの回答は、システマティックレビューに基づく「推奨文」と、作成班とSR班を中心に理学療法の専門家としての見解を述べた「ステートメント」の2つの形式でまとめられる。臨床で参照する際は、その記述が推奨文かステートメントかを見分け、ステートメントは専門家の合意に基づく意見であってシステマティックレビューの結果そのものではない点に留意する。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5901
    source: 公益社団法人日本理学療法士協会（監修）、一般社団法人日本理学療法学会連合理学療法標準化検討委員会ガイドライン部会（編）. 理学療法ガイドライン 第2版. 医学書院. 2021年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: ライセンス表示を確認できず（書籍）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：書籍の作成経過（「策定にあたって」、ガイドライン部会長による解説。医学書院の書籍紹介ページで公開）で、Minds の作成方法に準じて作成されたこと、各CQが推奨文とステートメントの2形式でまとめられたこと、領域数・疾患数・CQ数を確認した。推奨の強さやエビデンスの確実性の表記の詳細は、書籍本文では未照合である（§4）。
  curriculum:
    kokushi: PT国試R6 基礎理学療法学 理学療法の基本
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: KN-001
  domain: KN
  subdomain: 歩行
  assertion:
    plain_statement_ja: 歩行の1周期は、足が接地している立脚相と、足が地面を離れて前方へ進む遊脚相から構成され、立脚相の初めと終わりには両足が接地する二重支持期が含まれる。健常成人95人を対象とした測定研究（Liuら、2014）では、各相が1周期に占める割合は歩行速度によって変わり、通常の速さでは立脚相が約63パーセントを占めた。速度が上がると荷重応答期・立脚中期・前遊脚期といった立脚相を構成する相の割合は低下し（二重支持期は短くなり）、速度が下がると立脚相の割合は増えた。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5906
    source: 'Liu Y, Lu K, Yan S, Sun M, Lester DK, Zhang K. Gait phase varies over velocities. Gait Posture. 2014;39(2):756-760'
    doi: 10.1016/j.gaitpost.2013.10.009
    pmid: '24192276'
    pmcid: null
    url: https://doi.org/10.1016/j.gaitpost.2013.10.009
    source_license: 出版社（Elsevier）の標準的な利用条件（オープンライセンスの表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録（対象と方法、主な結果）。抄録で確認できるのは、立脚中期の割合が遅い歩行の35.30パーセントから速い歩行の25.33パーセントへ低下したこと、荷重応答期・立脚中期・前遊脚期の割合と速度との相関係数がマイナス0.75からマイナス0.84であったことである。立脚相全体の割合（通常速度で62.87パーセント）は原著の結果表に基づく値で、表そのものの照合は本検証では行えていない（§4）。通常速度で立脚相が約6割という水準は、二次資料経由で伝えられる Murray らの測定（自由速度で立脚相61パーセント・二重支持22パーセント、速歩で立脚相57パーセント・二重支持14パーセント）とも整合する。
  curriculum:
    kokushi: PT国試R6 基礎理学療法学 理学療法学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AS-001
  domain: AS
  subdomain: 関節可動域測定
  assertion:
    plain_statement_ja: 関節可動域の表示と測定法は、日本整形外科学会・日本リハビリテーション医学会・日本足の外科学会による「関節可動域表示ならびに測定法」（2022年4月改訂）に定められる。基本肢位は、ニュートラルゼロ開始肢位を修正した直立位（両側の足部長軸を平行とし、概ね解剖学的肢位をとる。一部の関節には例外がある）とし、測定値は基本肢位を0度として表示する。表記は原則として他動運動の測定値とし、通常5度刻みで表す。各関節について基本軸・移動軸・測定肢位が定められ、角度は正常値とはせず「参考可動域」として示される。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5902
    source: 日本整形外科学会・日本リハビリテーション医学会・日本足の外科学会. 関節可動域表示ならびに測定法（2022年4月改訂）. 日本整形外科学会雑誌. 2022;96:75-86
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=00tc6600&dataType=1
    source_license: ライセンス表示を確認できず
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：本文の総論部分（基本肢位の定義、表示の原則、参考可動域の考え方）。日本リハビリテーション医学会誌 2021;58:1188-1200 と日本足の外科学会雑誌 2021;42:S372-S385 にも同じ改訂版が掲載された。2022年改訂の主眼は足関節・足部・趾の用語の整理で、内がえし・外がえしは前額面の運動、回外・回内は3平面の複合運動として国際的な定義に合わせられた。個別の関節の参考可動域角度は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 理学療法評価学 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AS-002
  domain: AS
  subdomain: 運動耐容能の評価
  assertion:
    plain_statement_ja: 6分間歩行試験は、米国胸部学会（ATS）のステートメント（2002）に基づき、屋内の平坦で直線の30メートルの廊下を使い、折り返し地点にコーンを置いて実施する。開始前に被検者は椅子に座って少なくとも10分間安静にし、歩行中の声かけは標準化した言い方を1分ごとに均一な調子で行い、それ以外の励ましは用いない。絶対禁忌は過去1か月以内の不安定狭心症と心筋梗塞であり、相対禁忌は安静時心拍数120毎分を超えること、収縮期血圧180mmHgを超えること、拡張期血圧100mmHgを超えることである。胸痛、耐えがたい呼吸困難、下肢のけいれん、ふらつき、発汗、蒼白または灰色の顔色が現れた場合は直ちに中止する。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5903
    source: 'ATS Committee on Proficiency Standards for Clinical Pulmonary Function Laboratories. ATS Statement: Guidelines for the Six-Minute Walk Test. Am J Respir Crit Care Med. 2002;166(1):111-117'
    doi: 10.1164/ajrccm.166.1.at1102
    pmid: '12091180'
    pmcid: null
    url: https://doi.org/10.1164/ajrccm.166.1.at1102
    source_license: 出版社の標準的な再利用条件（Crossref のライセンス情報による。CC 等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：本文の歩行路の設定（30メートル、3メートルごとの目盛り、折り返し点のコーン）、検査前の安静、標準化した声かけ、禁忌（絶対禁忌・相対禁忌）、即時中止の理由の各項で確認した。歩行距離の解釈（予測式や下限値）は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 理学療法評価学 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AS-003
  domain: AS
  subdomain: バランスの評価
  assertion:
    plain_statement_ja: Berg Balance Scale は、高齢者のバランスを評価する尺度で、14の項目について各項目0点から4点の5段階で採点し、合計56点満点とする。原著（Bergら、1992）では尺度の妥当性が検証され、得点がその後の複数回の転倒の予測と関連することが示された。合計45点未満は、転倒リスクが高まる目安として臨床で広く用いられている。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5904
    source: 'Berg KO, Wood-Dauphinee SL, Williams JI, Maki B. Measuring balance in the elderly: validation of an instrument. Can J Public Health. 1992;83 Suppl 2:S7-11'
    doi: null
    pmid: '1468055'
    pmcid: null
    url: null
    source_license: ライセンス表示を確認できず
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録（尺度の開発と妥当性の検証、転倒予測との関連）。14項目・各項目0点から4点・合計56点満点は、尺度の評価票の様式で確認した（項目文そのものは転記していない）。45点未満という目安の数値そのものは原著の抄録では確認できておらず、原著以降の臨床的な運用として広く伝えられる値である（§4）。
  curriculum:
    kokushi: PT国試R6 理学療法評価学 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AS-004
  domain: AS
  subdomain: バランスの評価
  assertion:
    plain_statement_ja: Timed Up and Go は、虚弱な高齢者の基本的な機能的移動能力を調べる検査で、肘掛け椅子に座った状態から立ち上がり、3メートル先まで歩いて方向を変え、歩いて戻って再び椅子に座るまでの一連の動作を観察し、その所要時間を測定する（Podsiadlo と Richardson、1991）。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5905
    source: 'Podsiadlo D, Richardson S. The timed "Up & Go": a test of basic functional mobility for frail elderly persons. J Am Geriatr Soc. 1991;39(2):142-148'
    doi: 10.1111/j.1532-5415.1991.tb01616.x
    pmid: '1991946'
    pmcid: null
    url: https://doi.org/10.1111/j.1532-5415.1991.tb01616.x
    source_license: 出版社（Wiley）の標準的な利用条件（Crossref のライセンス情報による。オープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録（検査の手順と対象）。所要時間のカットオフ値（転倒リスクの判定など）は原著の主張の範囲を超えるため、本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 理学療法評価学 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AS-005
  domain: AS
  subdomain: 運動強度の評価と処方
  assertion:
    plain_statement_ja: 心臓リハビリテーションの運動処方では、運動負荷試験が実施できない場合の運動強度の設定に自覚的運動強度（Borg指数）が用いられる。心血管疾患におけるリハビリテーションに関するガイドライン（2021年改訂版）では、その目安として Borg指数12から13が示され、心不全例では11から13とされる。Borg指数11は「楽である」、13は「ややつらい」に相当する強さである。レジスタンストレーニングについても、Borg指数11から13を上限の目安とすることが示されている。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-312
    source: 日本循環器学会・日本心臓リハビリテーション学会ほか. 心血管疾患におけるリハビリテーションに関するガイドライン（2021年改訂版）. 2021年3月27日発行
    doi: null
    pmid: null
    pmcid: null
    url: https://www.j-circ.or.jp/cms/wp-content/uploads/2021/03/JCS2021_Makita.pdf
    source_license: （無断転載を禁ずる）© 日本循環器学会・日本心臓リハビリテーション学会
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：表17（有酸素運動の強度区分。低強度は Borg指数9から11、中強度は12から13、高強度は14から17）、表18（運動負荷試験を実施できない場合の運動強度設定。自覚的運動強度は Borg指数12から13、心不全例では11から13）、図9（Borg指数と主観的強度。11は「楽である」、13は「ややつらい」）、レジスタンストレーニングの項（Borg指数11から13を上限の目安とする）。
  curriculum:
    kokushi: PT国試R6 理学療法治療学 運動療法
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ET-001
  domain: ET
  subdomain: 運動処方
  assertion:
    plain_statement_ja: 心血管疾患の運動療法の処方は、頻度（F）・強度（I）・時間（T）・種類（T）の4要素に、量（V）と進行・見直し（P）を加えた FITT-VP の枠組みで組み立てる。有酸素運動の強度設定には、心拍数予備能（最高心拍数から安静時心拍数を引いた値）を用いる Karvonen 法があり、目標心拍数は（最高心拍数−安静時心拍数）×k＋安静時心拍数で求める。k は通常0.6とし、高リスク例では0.4〜0.5、心不全例では0.3〜0.5とする。中強度の目安は心拍数予備能の40〜59％で、Borg指数12〜13が対応する。1回の運動は、ウォームアップ5〜10分、主運動、クールダウン5〜10分で構成する。最高心拍数の予測値は誤差が大きいため、可能であれば運動負荷試験で実測した最高心拍数を用いる。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-312
    source: 日本循環器学会・日本心臓リハビリテーション学会ほか. 心血管疾患におけるリハビリテーションに関するガイドライン（2021年改訂版）. 2021年3月27日発行
    doi: null
    pmid: null
    pmcid: null
    url: https://www.j-circ.or.jp/cms/wp-content/uploads/2021/03/JCS2021_Makita.pdf
    source_license: （無断転載を禁ずる）© 日本循環器学会・日本心臓リハビリテーション学会
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：第3章「運動療法」§1 運動処方（表15 FITT-VP、表16 運動強度の設定法、表17 有酸素運動の方法）。k の値と強度区分は同節で確認した。既存カード CX-017 が使う URL（jacr.jp 掲載 PDF）と版・発行日は同一で、本カードの数値は日本循環器学会ホームページ掲載の公式 PDF で照合した。β遮断薬やジギタリスを服用している場合は心拍数による強度設定に注意が要り、その場合は Borg指数などの併用が要る旨も同節にある。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 運動療法
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ET-002
  domain: ET
  subdomain: 運動療法の安全管理
  assertion:
    plain_statement_ja: 心血管疾患の運動療法では、あらかじめ定めた中止基準に当てはまる所見が出たら運動を中止する。ただちに中止する基準は、患者が中止を希望すること、危険な症状を察知できないと判断される場合や意識状態の悪化、心停止・高度徐脈・致死的不整脈（心室頻拍・心室細動）の出現またはそれが否定できない場合、バイタルサインの急激な悪化や強い胸痛・腹痛・背部痛、てんかん発作、意識消失、血圧低下、強い関節痛・筋肉痛などの自覚症状、心電図で Q 波のない誘導に1mm以上の ST 上昇（aVR・aVL・V1 を除く）、事故の発生である。相対的な中止基準は、同じ強度か強度を弱めても胸部やその他の症状（低血糖発作、不整脈、めまい、頭痛、下肢痛、強い疲労感、気分不良、関節痛・筋肉痛）が悪化すること、SpO2 が90％未満への低下または安静時から5％以上の低下、新たな不整脈の出現や1mm以上の ST 低下、収縮期血圧80mmHg未満への低下または収縮期250mmHg以上・拡張期115mmHg以上への上昇、心拍数40/分以下の徐脈、指示を守れない・転倒の危険など継続が困難と判断される場合であり、相対的中止基準が2項目以上同時に現れた場合は、ただちに中止する基準と同等に扱う。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-312
    source: 日本循環器学会・日本心臓リハビリテーション学会ほか. 心血管疾患におけるリハビリテーションに関するガイドライン（2021年改訂版）. 2021年3月27日発行
    doi: null
    pmid: null
    pmcid: null
    url: https://www.j-circ.or.jp/cms/wp-content/uploads/2021/03/JCS2021_Makita.pdf
    source_license: （無断転載を禁ずる）© 日本循環器学会・日本心臓リハビリテーション学会
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：第3章 §3.1 と表25「運動療法実施中の中止基準」。本カードは実施中の中止基準を扱う。運動負荷試験そのものの絶対的・相対的禁忌は同ガイドライン第3章 §2.2（表23）に別に定められており、積極的な運動療法の禁忌（表24）も別にあるため、負荷試験の適応判断はそちらを参照する。数値は日本循環器学会ホームページ掲載の公式 PDF で照合した（既存カード CX-017 の URL とは版・発行日が同一）。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 運動療法
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ET-003
  domain: ET
  subdomain: 身体活動の推奨
  assertion:
    plain_statement_ja: 成人の健康づくりでは、強度が3メッツ以上の身体活動を週23メッツ・時以上行うことが推奨され、具体的には歩行またはそれと同等以上の強度の身体活動を1日60分以上行う（1日約8,000歩以上に相当）。運動については、強度が3メッツ以上の運動を週4メッツ・時以上、具体的には息が弾み汗をかく程度の運動を週60分以上行うことが推奨され、筋力トレーニングは週2〜3日行うことが推奨される（筋力トレーニングは週4メッツ・時の運動に含めてもよい）。座りっぱなしの時間が長くなりすぎないように注意することも求められる。取り組む際は個人差（健康状態、体力レベル、身体機能など）を踏まえて強度や量を調整し、可能なものから始める。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5922
    source: 厚生労働省. 健康づくりのための身体活動・運動ガイド2023
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/001194020.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：ガイド本体の成人の推奨事項（対象者別の推奨）。数値はガイド本体 PDF と、厚生労働省 e-ヘルスネットの推奨シート（成人版）の両方で一致を確認した。本カードは成人の推奨であり、高齢者（身体活動は週15メッツ・時以上、1日40分以上・約6,000歩が目安）と子どもには別の推奨がある。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 運動療法
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ET-004
  domain: ET
  subdomain: 筋力増強運動
  assertion:
    plain_statement_ja: 急性心筋梗塞後の心臓リハビリテーションで行うレジスタンストレーニングの運動処方は、上肢運動は1RMの30〜40％、下肢運動は1RMの50〜60％の負荷とし、1セット10〜15回反復できる負荷量で、中等度の疲労にとどめ、Borg指数11〜13を上限として、週2〜3回実施する。負荷量の設定には、最大挙上重量（1RM）に対する割合で強度を決める％1RM法を用いる。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-312
    source: 日本循環器学会・日本心臓リハビリテーション学会ほか. 心血管疾患におけるリハビリテーションに関するガイドライン（2021年改訂版）. 2021年3月27日発行
    doi: null
    pmid: null
    pmcid: null
    url: https://www.j-circ.or.jp/cms/wp-content/uploads/2021/03/JCS2021_Makita.pdf
    source_license: （無断転載を禁ずる）© 日本循環器学会・日本心臓リハビリテーション学会
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：第4章（急性心筋梗塞）§1.3 のレジスタンストレーニングの処方。本カードの数値（上肢30〜40％、下肢50〜60％、Borg 11〜13）は急性心筋梗塞後の処方としての記載である。同ガイドライン第3章の総論では、レジスタンストレーニングの強度の一般原則は1RMの40〜60％とされ、導入時は顕著な疲労なしに10〜15回繰り返せる強度（自覚的運動強度11〜13）から始めることが示されており、対象と時期によって使い分ける。数値は日本循環器学会ホームページ掲載の公式 PDF で照合した。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 運動療法
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PA-001
  domain: PA
  subdomain: 電気刺激療法
  assertion:
    plain_statement_ja: 脳卒中後の理学療法で用いる電気刺激療法は、脳卒中治療ガイドライン2021で、日常生活動作障害への介入として、反復性経頭蓋磁気刺激・経頭蓋直流電気刺激と並んで「行うことは妥当」と位置づけられた（推奨度B、エビデンスレベル中）。また、下垂足を呈する脳卒中患者に対しては、歩行機能を改善するために機能的電気刺激を行うことは妥当とされた（推奨度B、エビデンスレベル高）。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-4431
    source: 日本脳卒中学会 脳卒中ガイドライン委員会 編. 脳卒中治療ガイドライン2021〔改訂2025〕（第3版）. 協和企画. 2025（ISBN 978-4-87794-241-0）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: "出典内の位置：脳卒中治療ガイドライン2021のリハビリテーションの推奨（日常生活動作障害と歩行障害の項）。版の確認結果：現行版は2021〔改訂2025〕（第3版、2025年、SRC-4431）で、改訂2025の後に追補が出た形跡は確認できなかった。ただし改訂2025では亜急性期以後のリハビリテーション診療の章が治療法別に再編され、反復性経頭蓋磁気刺激・経頭蓋直流電気刺激などの推奨度・レベルが更新されたことが公式解説（日大医誌 2026;85(1):11-18）で確認できる一方、電気刺激療法の推奨文そのものが改訂2025でどう記載されたかは、書籍本文が公開されておらず確認できなかった。本カードの推奨度とエビデンスレベルは2021年版の記載に基づくため、取り込みの前に改訂2025の本文での照合が要る（未解決事項にも記載）。"
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 物理療法
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PA-002
  domain: PA
  subdomain: 物理療法
  assertion:
    plain_statement_ja: 変形性膝関節症への物理療法は、診療ガイドライン2023で、物理療法の中には有用なものもあるが、高品質な研究は少なく、推奨される治療法は限定的であるとされた（エビデンスの強さC）。個別の治療法では、経皮的電気神経刺激（TENS）と超音波治療は実施することを弱く提案し（推奨の強さ2）、鍼治療と灸治療は実施しないことを弱く提案している（推奨の強さ2）。同じガイドラインで運動療法は実施することが強く推奨されており（推奨の強さ1）、物理療法は保存療法の中で補助的な位置づけにとどまる。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5920
    source: 日本整形外科学会 監修、日本整形外科学会診療ガイドライン委員会・変形性膝関節症診療ガイドライン策定委員会 編. 変形性膝関節症診療ガイドライン2023. 南江堂. 2023
    doi: null
    pmid: null
    pmcid: null
    url: https://minds.jcqhc.or.jp/common/summary/pdf/c00793.pdf
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：第4章 Clinical Question 4「変形性膝関節症に物理療法は有用か」の推奨文と、治療法別の推奨の強さ。運動療法の強い推奨は Clinical Question 2 による。数値と推奨の向きは Minds 掲載のガイドライン本文 PDF で確認した。鍼治療・灸治療は理学療法士の業務範囲外の手技であるが、ガイドラインが物理療法の CQ の中で併せて扱っているため、位置づけの対比として記載した。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 物理療法
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MS-001
  domain: MS
  subdomain: 術後リハビリテーション
  assertion:
    plain_statement_ja: 大腿骨近位部骨折の術後は、固定性が良好であれば早期荷重を行ってよい。非転位型の頚部骨折では早期荷重による合併症は少なく、転子部骨折でも早期荷重に関連した合併症はなく、歩行能力の回復に有用とされる。高齢者では荷重制限の指示を守ることが難しいため、部分荷重を要するような術後指示は避けるべきである。入院中は多職種連携によるリハビリテーションを行うことが提案され（推奨度2、エビデンスの強さB）、急性期施設を退院した後もリハビリテーションを継続することが提案される（推奨度2、エビデンスの強さB）。退院後のリハビリテーション期間は3〜6か月は必要との報告が多い。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5921
    source: 日本整形外科学会・日本骨折治療学会 監修、日本整形外科学会診療ガイドライン委員会・大腿骨頚部/転子部骨折診療ガイドライン策定委員会 編. 大腿骨頚部/転子部骨折診療ガイドライン2021（改訂第3版）. 南江堂. 2021（ISBN 978-4-524-22913-0）
    doi: null
    pmid: null
    pmcid: null
    url: https://minds.jcqhc.or.jp/common/summary/pdf/c00625.pdf
    source_license: 本書の無断複写を禁じます（© 日本整形外科学会、2021）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：第6章 解説4「荷重制限の必要性」、第7章 7.4・解説4「早期荷重」、第9章 Clinical Question 11（多職種連携によるリハビリテーション）と Clinical Question 12（退院後のリハビリテーション継続）。早期荷重そのものは CQ の推奨文ではなく解説の記載であり、早期荷重が術後成績を良くすると示した研究はないこと、早期荷重と生命予後・偽関節・骨壊死などの合併症との関連は明らかでないことも同ガイドラインに記されている。内容は Minds 掲載のガイドライン本文 PDF で確認した。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MS-002
  domain: MS
  subdomain: 運動療法
  assertion:
    plain_statement_ja: 変形性膝関節症への運動療法は、診療ガイドライン2023で、鎮痛、身体機能の改善、日常生活機能の改善の効果を認め、有用であるとされた（推奨の強さ1＝実施することを強く推奨、合意率82％、エビデンスの強さC）。検討された運動の種類は、筋力増強トレーニング、有酸素運動、陸上運動、水中運動、太極拳など多様で、運動の種類を区別せずに有用性が判断された。実施にあたっては画像評価を含む整形外科的評価を行ったうえで進め、運動療法を8〜12週間実施しても効果が得られない場合や、経過中に症状が増悪する場合は、運動療法の内容の見直しや中止を検討する。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5920
    source: 日本整形外科学会 監修、日本整形外科学会診療ガイドライン委員会・変形性膝関節症診療ガイドライン策定委員会 編. 変形性膝関節症診療ガイドライン2023. 南江堂. 2023
    doi: null
    pmid: null
    pmcid: null
    url: https://minds.jcqhc.or.jp/common/summary/pdf/c00793.pdf
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: "出典内の位置：第4章 Clinical Question 2「変形性膝関節症に運動療法は有用か」の推奨文と解説。既存カード OS-040（OARSI ガイドライン2019）は、コア治療を関節炎に関する教育と体系的な陸上での運動プログラムと述べており、運動療法を中心に置く方向性は本カードと一致し、食い違いはない。ガイドラインの解析には日本人のデータが含まれず、研究対象の重症度や年齢は一定していないため、Kellgren-Lawrence グレード4や90歳以上の超高齢者への適用には注意が要る旨が解説にある。効果的な運動の種類や長期効果は明らかでないことも同解説に記されている。内容は Minds 掲載のガイドライン本文 PDF で確認した。"
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MS-003
  domain: MS
  subdomain: 運動療法
  assertion:
    plain_statement_ja: 慢性腰痛への運動療法は、腰痛診療ガイドライン2019で有用であるとされ、行うことが強く推奨される（推奨度1、合意率90.9％、エビデンスの強さB）。運動療法により、疼痛の改善に加えて、機能障害や生活の質の改善が示されている。一方、急性腰痛と亜急性腰痛に対する運動療法については、エビデンスが不明であるとされた。現時点では、効果的な運動療法の種類を明確に示す知見はなく、長期的な効果も明らかになっていない。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-1789
    source: 日本整形外科学会・日本腰痛学会 監修、日本整形外科学会診療ガイドライン委員会・腰痛診療ガイドライン策定委員会 編. 腰痛診療ガイドライン2019 改訂第2版. 南江堂. 2019
    doi: null
    pmid: null
    pmcid: null
    url: https://minds.jcqhc.or.jp/common/summary/pdf/c00498.pdf
    source_license: 書籍（南江堂）、CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：Clinical Question 4「腰痛に運動療法は有用か」の推奨文と解説（慢性腰痛に対する運動療法）。版の確認結果：2019年改訂第2版が現行の版で、2026年12月6日時点の検索では新しい版や改訂は確認できなかった。腰痛の鑑別や危険信号（レッドフラッグ）の判断は医学カードの担当であり、本カードは運動療法の位置づけに限る。内容は Minds 掲載のガイドライン本文 PDF で確認した。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MS-004
  domain: MS
  subdomain: 二次骨折予防
  assertion:
    plain_statement_ja: 大腿骨頚部・転子部骨折を生じた患者は二次骨折のリスクが高いため、骨粗鬆症治療や転倒予防対策を講じることが推奨される（推奨度1、合意率100％、エビデンスの強さA）。二次骨折予防には、継続した骨粗鬆症治療のほかに、運動療法や栄養管理も必要である。対側の大腿骨近位部骨折の50％は初回骨折から1年以内に生じていたとされ、初回骨折後できるだけ早期に予防的介入を始めることが望ましい。予防の進め方としては、コーディネーターが主導し多職種で患者の特定、二次骨折リスク評価、骨粗鬆症治療、転倒予防、フォローアップを行う骨折リエゾンサービス（FLS）の枠組みが示されており、理学療法士は運動療法と転倒予防の面で関わる。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5921
    source: 日本整形外科学会・日本骨折治療学会 監修、日本整形外科学会診療ガイドライン委員会・大腿骨頚部/転子部骨折診療ガイドライン策定委員会 編. 大腿骨頚部/転子部骨折診療ガイドライン2021（改訂第3版）. 南江堂. 2021（ISBN 978-4-524-22913-0）
    doi: null
    pmid: null
    pmcid: null
    url: https://minds.jcqhc.or.jp/common/summary/pdf/c00625.pdf
    source_license: 本書の無断複写を禁じます（© 日本整形外科学会、2021）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：第10章 Clinical Question 13「大腿骨頚部/転子部骨折後の二次骨折予防は推奨されるか」の推奨文と解説、同章 解説1「骨折リエゾンサービス（FLS）」。骨粗鬆症の薬物療法そのものは医学カードの担当であり、本カードは予防の枠組みと理学療法士の関わり（運動療法・転倒予防）に限る。FLS による二次骨折の減少は欧米の報告に基づくもので、日本の医療保障制度と異なるため医療経済面の比較は一概にできない旨が同解説にある。内容は Minds 掲載のガイドライン本文 PDF で確認した。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NP-001
  domain: NP
  subdomain: 脳卒中急性期
  assertion:
    plain_statement_ja: 脳卒中急性期のリハビリテーションは、発症後24〜48時間以内に、病態に合わせたリハビリテーションの計画を立てることが勧められる（推奨度A）。十分なリスク管理のもとで、早期離床や装具を用いた歩行訓練などの積極的なリハビリテーションを早期から実施し、不動による合併症の予防と運動機能・生活能力の回復を図る。ただし、呼吸循環動態が不安定な場合や、進行性・再発性の脳卒中では安静臥床を優先する。また、発症後24時間以内の離床は、頻回・高用量に行うと転帰を悪化させるおそれがあるため、早期から行う場合でも量と負荷に注意し、段階的に進める。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-4431
    source: 日本脳卒中学会 脳卒中ガイドライン委員会 編. 脳卒中治療ガイドライン2021〔改訂2025〕（第3版）. 協和企画. 2025（ISBN 978-4-87794-241-0）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：リハビリテーションの章の急性期の CQ「脳卒中急性期のリハビリテーションはいつから開始することが推奨されるか」への回答（24〜48時間以内に病態に合わせたリハビリテーションの計画を立てることが勧められる、推奨度A、エビデンスレベル高）と、リスク管理のもとで早期離床や装具を用いた歩行訓練など積極的なリハビリテーションを早期から実施するとの推奨に基づく。超早期離床の量と負荷については ST-050（AVERT 試験、SRC-1607）を参照：発症24時間以内の頻回・高用量の超早期離床は通常ケアより3か月後の転帰良好のオッズを下げた（46%対50%、調整オッズ比0.73）ため、本カードでは「できるだけ早期から」と書く場合でも量と負荷への注意を必ず入れた。版の確認：登録済みの現行版は改訂2025（第3版、2025年）で、急性期の推奨の骨格は改訂2025でも維持されることを公開された改訂概要で確認したが、書籍本文の逐語照合は未実施。脳卒中の病型・急性期治療そのものは医学カードを参照。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NP-002
  domain: NP
  subdomain: 装具療法
  assertion:
    plain_statement_ja: 脳卒中片麻痺で、膝伸展筋力もしくは股関節周囲筋力が十分でない患者に対しては、歩行機能を訓練するために長下肢装具を使用することが妥当とされる（推奨度B、エビデンスレベル低）。長下肢装具は膝関節と足関節を固定して麻痺側下肢の支持性を補うため、麻痺が重度の場合でも早期から立位・歩行訓練に用いることができる。あわせて、歩行機能を改善するために、頻回な歩行訓練を行うことが勧められる（推奨度A）。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-4431
    source: 日本脳卒中学会 脳卒中ガイドライン委員会 編. 脳卒中治療ガイドライン2021〔改訂2025〕（第3版）. 協和企画. 2025（ISBN 978-4-87794-241-0）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：脳卒中治療ガイドライン2021 の装具療法の項（p.265）の推奨文「脳卒中片麻痺で膝伸展筋力もしくは股関節周囲筋力が十分でない患者に対して、歩行機能を訓練するために長下肢装具を使用することは妥当である（推奨度B、エビデンスレベル低）」と、歩行訓練の項の「歩行機能を改善するために、頻回な歩行訓練を行うことが勧められる（推奨度A）」に基づく。登録済みの改訂2025（SRC-4431）を出典とし、改訂2025の本文の逐語照合は未実施。分割案の候補文にあった「麻痺側下肢の筋活動とアライメントが改善する」という効果の記述は、ガイドラインの推奨文では確認できなかったため主張に入れていない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NP-003
  domain: NP
  subdomain: パーキンソン病
  assertion:
    plain_statement_ja: パーキンソン病の運動療法は、薬物療法または手術療法と併用することで、運動症状の改善に有用とされる。理学療法では、関節可動域訓練、筋力増強訓練、バランス訓練などを行い、歩行訓練では、床の横線などの視覚的手がかりやリズムなどの聴覚的手がかりを用いる外的キューイングや、トレッドミル歩行訓練が用いられる。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-1666
    source: 日本神経学会（監修）, 「パーキンソン病診療ガイドライン」作成委員会（編）. パーキンソン病診療ガイドライン2018. 医学書院; 2018
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 医学書院（パーキンソン病診療ガイドライン2018、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: 理学療法診療ガイドライン第1版（日本理学療法士協会）では、パーキンソン病に対する理学療法全般（複合的運動）とトレッドミル歩行は推奨グレードA、筋力増強運動、バランス運動、全身運動、ホームプログラム・在宅運動療法は推奨グレードBとされた（作業療法ガイドライン パーキンソン病（日本作業療法士協会）の引用で確認）。
  uncertainty: 出典内の位置：パーキンソン病診療ガイドライン2018のリハビリテーションに関する記載。運動療法が運動症状の改善に有用かという問いに対し、薬物療法または手術療法と運動療法の併用が運動症状の改善に有用であるとされた。外的キューイングとトレッドミル歩行訓練の位置づけは corroboration の資料でも裏づけられるが、本ガイドライン本文の逐語照合は未実施。版の確認：2026-12-06 の時点で新しい版は確認できず、2018年版が現行。病態・診断・薬物治療は医学カード（ND 等）を参照し、本カードは理学療法の介入に限る。OT の回では作業療法の介入に絞ったカードが別に置かれる。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CP-001
  domain: CP
  subdomain: 糖尿病
  assertion:
    plain_statement_ja: 糖尿病の運動療法は、開始前に網膜症・腎症・神経障害などの合併症の評価を含むメディカルチェックを行い、状態によっては禁止あるいは制限する。代謝コントロールが極端に悪い場合（空腹時血糖値250 mg/dL以上、または尿ケトン体中等度以上陽性）、増殖網膜症による新鮮な眼底出血がある場合、腎不全の状態にある場合、虚血性心疾患や心肺機能に障害のある場合、骨・関節疾患がある場合、急性感染症がある場合、糖尿病壊疽がある場合、高度の糖尿病自律神経障害がある場合は、運動療法を禁止あるいは制限した方がよい。ただし、これらに該当する場合でも、日常生活における体動が制限されることはまれで、安静臥床を必要とすることはない。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5940
    source: 日本糖尿病学会 編. 糖尿病診療ガイドライン2024. 南江堂. 2024
    doi: 10.15106/9784524204250
    pmid: null
    pmcid: null
    url: https://doi.org/10.15106/9784524204250
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：第4章 運動療法（Q4-2「運動療法を開始する前に医学的評価（メディカルチェック）は必要か」）。禁止あるいは制限した方がよい場合の一覧は、日本糖尿病学会の公式出版物に掲載された運動療法の章の一覧（代謝コントロールが極端に悪い場合から高度の糖尿病自律神経障害までの8項目と、日常生活の体動は制限されない旨の注記）で確認した。2024年版の書籍本文の逐語照合は未実施。血糖管理そのものは医学カードを参照し、本カードは運動療法のリスク管理に限る。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CP-002
  domain: CP
  subdomain: がん
  assertion:
    plain_statement_ja: がんのリハビリテーションは、がんの治療の時期と目的によって、予防的（がんと診断された後、治療が始まる前から行い、治療による障害や合併症を予防する）、回復的（治療で生じた機能障害や体力の低下の回復を図る）、維持的（再発・転移などで機能障害が進行しつつある時期に、運動能力の維持・改善と不動の予防を図る）、緩和的（症状緩和が中心となる時期に、本人の希望や要望を尊重しながら生活の質を保つ）の4つに分けられる。骨転移のある患者では、リハビリテーションの実施に先立って病的骨折や脊髄圧迫のリスクを評価し、その結果に応じて荷重や運動の範囲、動作の方法を設定する。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5941
    source: 日本リハビリテーション医学会診療ガイドライン委員会 がんのリハビリテーション診療ガイドライン委員会 編. がんのリハビリテーション診療ガイドライン 第3版. 診断と治療社. 2026（ISBN 978-4-7878-2725-8）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 版の確認：依頼文の指定は第2版（日本リハビリテーション医学会 がんのリハビリテーション診療ガイドライン改訂委員会 編、金原出版、2019）だったが、2026年8月に第3版（診断と治療社、ISBN 978-4-7878-2725-8）が刊行されているため、現行版として第3版を出典とした。第3版は構成ががん種別の章立て（全10章、第1章は総論、第10章は進行・終末期）に刷新されている。4分類の枠組みと、骨転移の病的骨折リスク評価（長管骨では Mirels の骨折リスクスコアなどの既存の評価法を用い、合計8点以上でリスクが高いと判定する）の内容は、第2版までの記載と国立がん研究センター「がんとリハビリテーション医療」等の公開資料で確認したもので、第3版の総論・各論の本文の逐語照合は未実施。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LF-001
  domain: LF
  subdomain: ADL評価
  assertion:
    plain_statement_ja: Barthel Index は、日常生活動作（ADL）の自立度を評価する尺度で、食事、入浴、整容、更衣、排便コントロール、排尿コントロール、トイレ動作、移乗（ベッドと椅子の間の移乗）、平地での移動、階段昇降の10項目からなる。各項目は、その動作に要する介助の程度に応じて0点から5点刻みで配点され（項目により最高点は5点、10点、15点と異なる）、合計は0点から100点の範囲をとる。合計点が高いほど介助を要しない動作が多く自立度が高いことを表し、0点は全項目に介助を要する状態に当たる。評価は、対象者が実際に行っている動作に基づいて行う。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5960
    source: 'Mahoney FI, Barthel DW. Functional evaluation: the Barthel Index. Maryland State Medical Journal. 1965;14:61-65'
    doi: null
    pmid: '14258950'
    pmcid: null
    url: https://pubmed.ncbi.nlm.nih.gov/14258950/
    source_license: Maryland State Medical Society が著作権を保持し、非商用目的では出典明記により自由使用可とされるが、CC BY ではない
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：原著論文（Md State Med J 1965;14:61-65、PMID 14258950）の項目表。項目名は概念の名前のみを記し、各項目の判定文（項目文）は転記していない。合計点の段階区分（例：0〜20点を全介助とする区分）は原著にはなく後年の文献による整理のため、本カードには書かなかった。著作権者は Maryland State Medical Society で、非商用利用は出典明記で自由とされるが CC BY ではないため RESTRICTED とした（検討メモ §5 の判断どおり）。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅲ 理学療法評価学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LF-002
  domain: LF
  subdomain: 住宅改修
  assertion:
    plain_statement_ja: 介護保険の住宅改修費は、要介護・要支援の認定を受けた者が現に居住する住宅について、厚生労働大臣が定める種類の小規模な改修工事を行った場合に支給される。対象となる工事の種類は、手すりの取付け、段差の解消、滑りの防止及び移動の円滑化等のための床又は通路面の材料の変更、引き戸等への扉の取替え、洋式便器等への便器の取替え、およびこれらに付帯して必要となる住宅改修である。支給限度基準額は、要介護状態区分にかかわらず生涯20万円で、その範囲内であれば複数回に分けての利用もできる（要介護状態区分が3段階以上重くなった場合と転居した場合は、再度20万円までの枠が設定される）。支給を受けるには、着工前に理由書等の必要書類を添えて市町村へ申請し、工事完成後に領収書等を提出する手続きが必要で、支給額は対象費用の9割（所得に応じて8割または7割）である。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5961
    source: 厚生省. 住宅改修の種類（平成11年3月31日 厚生省告示第95号）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5803（介護保険法。居宅介護住宅改修費は第45条、介護予防住宅改修費は第57条）および SRC-5962（厚生労働省の公表資料。支給限度基準額20万円と事前申請の手続き）による
  uncertainty: 出典内の位置：工事の種類は告示第95号の列挙（全6種類）。支給限度基準額（生涯20万円、要介護状態区分にかかわらず定額、3段階上昇時と転居時の再設定）と、着工前の申請・完成後の領収書等の提出による支給の流れ、支給割合（9割、所得に応じて8割・7割）は、厚生労働省の公表資料「介護保険における住宅改修」で確認した（2026-12-06 確認）。本カードは PT（LF）に本籍を置く1枚であり、OT の回からは参照される（依頼文 §3 の決定）。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅴ 地域理学療法学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AT-001
  domain: AT
  subdomain: 補装具制度
  assertion:
    plain_statement_ja: 補装具費の支給は、障害者総合支援法に基づき、身体の欠損または損なわれた機能を補完・代替する用具の購入・修理の費用を市町村が支給する制度である。対象となる補装具の種目は告示で定められており、義肢、装具、姿勢保持装置、車椅子、電動車椅子、視覚障害者安全つえ、義眼、眼鏡、補聴器、人工内耳（人工内耳用音声信号処理装置の修理に限る）、車載用姿勢保持装置、起立保持具、歩行器、排便補助具、歩行補助つえ、重度障害者用意思伝達装置の16種目である。購入・修理に要する費用の額の基準は、告示の別表に種目・名称ごとに定める上限価格を基礎として算定され、耐用年数も種目・名称ごとに別表に定められる。耐用年数は、通常の使用状態においてその補装具が修理不能となるまでの予想年数を示すもので一律には適用されず、耐用年数以内の破損・故障は原則として修理または調整で対応する。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5963
    source: 補装具の種目、購入又は修理に要する費用の額の算定等に関する基準（平成18年9月29日 厚生労働省告示第528号、令和8年8月31日 こども家庭庁・厚生労働省告示第9号による第18次改正までを反映した現行版）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/001744061.pdf
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：告示本文の第1項（種目の一覧。根拠は障害者総合支援法第5条第26項・第76条第2項）、第3項（費用の額の基準は別表の上限価格の100分の106に相当する額）、別表の各種目の「耐用年数」の項とその定義（通常の使用状態において修理不能となるまでの予想年数であり、一律に適用しないこと、耐用年数以内の破損・故障は原則として修理又は調整を行うこと）。2026-12-06 に厚生労働省掲載の現行版 PDF（第18次改正まで反映）で確認した。児童については児童福祉法に基づく同旨の基準があるが、本カードは障害者総合支援法の告示に基づく記述である。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅴ 地域理学療法学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AT-002
  domain: AT
  subdomain: 義足
  assertion:
    plain_statement_ja: 下肢の義足は、切断の部位により股義足、大腿義足、膝義足、下腿義足、サイム義足などに分けられ、構造には、義肢に働く外力を殻で負担しその殻の外形で手足の外観を整える殻構造と、外力を中心軸のパイプや支柱などの骨格部で負担し軟材料の成型品をかぶせて外観を整える骨格構造とがある。義足は、断端を収めるソケット、股継手・膝継手・足継手などの継手、足部、懸垂装置などの要素から構成され、補装具の基準では、製作は断端の観察、採寸と採型、チェックソケットによる適合のチェック、仮合わせ、適合検査の工程で進められる。殻構造の義足本体の耐用年数は、股義足が4年、大腿義足と膝義足は差込式・ライナー式が3年、吸着式が5年、下腿義足とサイム義足が2年と定められ、完成用部品では継手類が3年、足部が1年である。切断後の装着訓練の段階では、医療保険等により訓練用の仮義足が作製され、断端が成熟し日常生活や就労で継続して使う段階で、障害者総合支援法の補装具費による本義足が作製される。断端袋や、断端全体を覆うソフトインサートも、基準に定められた部品として扱われる。
    condition:
      region: 日本
      対象: 理学療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5963
    source: 補装具の種目、購入又は修理に要する費用の額の算定等に関する基準（平成18年9月29日 厚生労働省告示第528号、令和8年8月31日 こども家庭庁・厚生労働省告示第9号による第18次改正までを反映した現行版）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/001744061.pdf
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5964（補装具費支給判定基準マニュアル。訓練用義足・仮義足は医療保険で作製し、本義足は障害者総合支援法の補装具として作製する適用関係と、義足処方のタイミング）による
  uncertainty: 出典内の位置：告示の別表1「購入基準」(1) 義肢―殻構造義肢（義肢と殻構造の定義、名称と型式、基本工作法の工程、耐用年数の表）と (2) 義肢―骨格構造義肢（骨格構造の定義）。耐用年数は殻構造義肢本体の表の値で、骨格構造では完成用部品の耐用年数が別に定められる（継手類3年、足部1.5年など）。仮義足から本義足への進み方は告示そのものにはなく、SRC-5964 の「骨格構造義足判定における処方の理解」と医療保険との適用関係の Q&A による。切断の術式や合併症などの医学的事項は医学カードの担当であり、本カードは義足の構成と支給・製作の機能面に限った。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: DP-001
  domain: DP
  subdomain: 小児・発達
  assertion:
    plain_statement_ja: WHOの多施設成長基準研究では、健康な子どもの6つの粗大運動マイルストーン（支えなしで座る、補助つきで立つ、手と膝での這行、補助つきで歩く、ひとりで立つ、ひとりで歩く）について、到達時期を第1〜第99パーセンタイルの幅（到達ウィンドウ）として示した。ウィンドウは、支えなしで座るが3.8〜9.2か月、補助つきで立つが4.8〜11.4か月、手と膝での這行が5.2〜13.5か月、補助つきで歩くが5.9〜13.7か月、ひとりで立つが6.9〜16.9か月、ひとりで歩くが8.2〜17.6か月であり、到達時期にはこの幅の個人差がある。約9割の子どもが5つのマイルストーンを共通の順序で到達し、手と膝での這行を示さない子どもも4.3%いた。
    condition:
      region: 国際
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5975
    source: 'WHO Multicentre Growth Reference Study Group. WHO Motor Development Study: Windows of achievement for six gross motor development milestones. Acta Paediatr Suppl. 2006;450:86-95'
    doi: 10.1111/j.1651-2227.2006.tb02379.x
    pmid: '16817682'
    pmcid: null
    url: https://doi.org/10.1111/j.1651-2227.2006.tb02379.x
    source_license: Acta Paediatrica（Wiley、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録および Table II（推定パーセンタイル）。ウィンドウは第1〜第99パーセンタイルで区切られる。運動発達研究の対象はガーナ・インド・ノルウェー・オマーン・米国の4〜24か月の子ども816人。ライセンスは Crossref の登録情報と論文のページで確認し、CC の表示はなかった（2026-12-06 確認）。
  curriculum:
    kokushi: PT国試R6 専門基礎分野 Ⅰ 人体の構造と機能及び心身の発達
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: DP-002
  domain: DP
  subdomain: 老年・評価
  assertion:
    plain_statement_ja: 身体的フレイルの判定に用いる改訂J-CHS基準（2020年改訂）は、体重減少、筋力低下、疲労感、歩行速度の低下、身体活動の低下の5項目からなる。体重減少は6か月で2kg以上の意図しない減少、筋力低下は握力で男性28kg未満・女性18kg未満、歩行速度の低下は通常歩行速度1.0m/s未満を基準とし、疲労感と身体活動の低下は質問への回答で評価する。5項目のうち3項目以上に該当する場合をフレイル、1〜2項目に該当する場合をプレフレイル、該当しない場合をロバストとする。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5976
    source: Satake S, Arai H. The revised Japanese version of the Cardiovascular Health Study criteria (revised J-CHS criteria). Geriatr Gerontol Int. 2020;20(10):992-993
    doi: 10.1111/ggi.14005
    pmid: '33003255'
    pmcid: null
    url: https://doi.org/10.1111/ggi.14005
    source_license: Geriatrics & Gerontology International（Wiley、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：原著はレター形式の公表で抄録はない。各項目の評価基準は、国立長寿医療研究センターが公表する改訂J-CHS基準の表および厚生労働科学研究の報告書に転載された同表で照合した。握力と歩行速度の基準値は AWGS 2019 の値にそろえられている。項目の質問文そのものは写していない。ライセンスは Crossref と CiNii の権利情報で確認し、CC の表示はなかった（2026-12-06 確認）。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅲ 理学療法評価学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: DP-003
  domain: DP
  subdomain: 老年・評価
  assertion:
    plain_statement_ja: アジアのサルコペニアの診断基準は、AWGS（アジアサルコペニアワーキンググループ）の2025年コンセンサス更新で改訂され、診断は筋量の低下と筋力の低下が併存することによるものとされた。身体パフォーマンスは診断の構成要素から外れてアウトカムをみる指標に位置づけられ、重症サルコペニアの区分はなくなった。65歳以上では、握力は男性28kg未満・女性18kg未満、四肢骨格筋量の身長調整値は DXA で男性7.0 kg/m²未満・女性5.4 kg/m²未満、BIA で男性7.0 kg/m²未満・女性5.7 kg/m²未満が基準である。2025年版では50〜64歳の基準値も新たに設けられ、握力は男性34kg未満・女性20kg未満とされた。身体パフォーマンスの低下の目安として、65歳以上では歩行速度1.0m/s未満が用いられる。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5977
    source: Chen LK, Hsiao FY, Akishita M, et al. A focus shift from sarcopenia to muscle health in the Asian Working Group for Sarcopenia 2025 Consensus Update. Nat Aging. 2025;5(11):2164-2175
    doi: 10.1038/s43587-025-01004-y
    pmid: '41188603'
    pmcid: null
    url: https://doi.org/10.1038/s43587-025-01004-y
    source_license: Nature Aging（Springer Nature、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-5978（AWGS 2019、Chen LK et al., J Am Med Dir Assoc. 2020）が先行版。2019年版では、筋量の低下に筋力の低下または身体パフォーマンスの低下を組み合わせて診断し、重症サルコペニアの区分があった
  uncertainty: 版の確認：AWGS 2019 の改訂版として AWGS 2025（Nature Aging、2025年）が公表されていることを Crossref と Europe PMC で確認し、本カードは2025年版に基づいて作った。数値は2025年版のカットオフ値の表に基づく値で、複数の公表資料に転載された同表で一致を照合した（原著は購読制のため、本文の直接照合は購読環境のある登録側に委ねる）。50〜64歳の筋量の基準値（DXA・BIA 別）は本カードでは扱わず、握力のみを代表として挙げた。ライセンスは Crossref の登録情報で確認し、CC の表示はなかった（2026-12-06 確認）。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅲ 理学療法評価学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: DP-004
  domain: DP
  subdomain: 老年・評価
  assertion:
    plain_statement_ja: ロコモ度テストは、移動機能を調べる3つのテスト、すなわち下肢筋力を調べる立ち上がりテスト、歩幅を調べる2ステップテスト、身体状態・生活状況を調べるロコモ25からなり、日本整形外科学会が判定のための臨床判断値を定めている。判定は、3項目のうち1つでも該当する最も進んだ段階で決まる。ロコモ度1は移動機能の低下が始まっている段階、ロコモ度2は移動機能の低下が進行し自立した生活ができなくなるリスクが高くなっている段階、ロコモ度3は移動機能の低下が進行し社会参加に支障をきたしている段階である。2ステップテストの臨床判断値は、ロコモ度1が1.1以上1.3未満、ロコモ度2が0.9以上1.1未満、ロコモ度3が0.9未満で、ロコモ25は順に7点以上16点未満、16点以上24点未満、24点以上である。立ち上がりテストでは、ロコモ度1は片脚で40cmの台から立つことができないが両脚で20cmの台から立ち上がれること、ロコモ度2は両脚で20cmの台から立つことができないが30cmの台から立ち上がれること、ロコモ度3は両脚で30cmの台から立つことができないことが目安になる。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5979
    source: 日本整形外科学会. ロコモ度を判定する「臨床判断値」に「ロコモ度3」を追加（2020年9月10日公表）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.joa.or.jp/media/comment/pdf/20200911_clinical_judgment_value.pdf
    source_license: 日本整形外科学会の公表資料（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：同学会の公表資料の「ロコモティブシンドローム 臨床判断値と判定法について」。ロコモ度テストは2013年に発表され、臨床判断値（ロコモ度1・2）は2015年に制定、ロコモ度3は2020年に追加された。ロコモ25の質問文そのものは写していない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅲ 理学療法評価学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: DP-005
  domain: DP
  subdomain: 小児・発達
  assertion:
    plain_statement_ja: GMFCSの拡大・改訂版（GMFCS-E&R、2007年）では、各レベルの記述が5つの年齢帯（2歳未満、2〜4歳、4〜6歳、6〜12歳、12〜18歳）ごとに用意されている。分類は、自発的な運動、とくに座位・歩行・車椅子による移動に注目し、家庭・学校・地域といった普段の生活場面で実際に行っていること（遂行）に基づいて行われ、レベルの区別には手持ちの移動器具や車椅子などの支援技術の必要度も用いられる。12〜18歳の年齢帯は、拡大・改訂版で新たに加えられたものである。
    condition:
      region: 国際
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5980
    source: Palisano R, Rosenbaum P, Bartlett D, Livingston M. Gross Motor Function Classification System – Expanded and Revised (GMFCS-E&R). CanChild Centre for Childhood Disability Research, McMaster University. 2007
    doi: null
    pmid: null
    pmcid: null
    url: https://canchild.ca/en/resources/42-gross-motor-function-classification-system-expanded-revised-gmfcs-e-r
    source_license: CanChild（McMaster University、個人利用は無償だが商用利用には許諾が必要で、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: 既存カード AN-028（GMFCS の5レベル分類と分類者間信頼性。主出典は Palisano ら 1997、SRC-2009）が GMFCS そのものを扱っており、本カードは E&R 版の年齢帯の構造に限る
  uncertainty: 出典内の位置：CanChild の GMFCS-E&R 公表ページ（概要と FAQ。5つの年齢帯の一覧と、12〜18歳の年齢帯を含むことが明記されている）。各レベルの記述文そのものは写していない。AN-028 と主張が重ならないよう、信頼性係数やレベル分類そのものには触れていない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅲ 理学療法評価学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PM-001
  domain: PM
  subdomain: 法規・管理
  assertion:
    plain_statement_ja: 理学療法士及び作業療法士法では、理学療法は、身体に障害のある者に対し、主としてその基本的動作能力の回復を図るため、治療体操その他の運動を行わせ、電気刺激、マッサージ、温熱その他の物理的手段を加えることと定義されている。理学療法士は、厚生労働大臣の免許を受けて、理学療法士の名称を用いて、医師の指示の下に理学療法を行うことを業とする者であり、理学療法士になろうとする者は、理学療法士国家試験に合格し、厚生労働大臣の免許を受けなければならない。理学療法士でない者は、理学療法士という名称や、理学療法士にまぎらわしい名称を使用することはできない。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5900
    source: 理学療法士及び作業療法士法（昭和40年法律第137号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/340AC0000000137
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：理学療法の定義は第2条第1項、理学療法士の定義（厚生労働大臣の免許を受け、医師の指示の下に理学療法を行うことを業とする者）は同条第3項、免許の要件は第3条、名称の使用制限は第17条。2026-12-06 に e-Gov 法令検索の現行法で条文を確認した。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅱ 理学療法管理学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## §3 未解決事項

### パートA（BS・KN・AS）

- BS-002：理学療法ガイドライン第2版の書籍本文における理学療法過程の位置づけ（総論・用語解説での定義や図示）の逐語的な確認が未了である。書籍を所蔵する側で該当箇所を確認し、uncertainty の書き換えが要る。
- BS-003：推奨の強さとエビデンスの確実性の表記方法の詳細（グレードの付け方）は書籍本文で未照合である。
- AS-001：「関節可動域表示ならびに測定法」のライセンス表示は、学会誌の表示を実見できていないため「確認できず」とした。登録時に実見して確定すること。なお本検証では、本文は滋賀県の公表資料に転載された改訂版の写しで読み、書誌情報（日整会誌 2022;96:75-86 ほか2誌）は日本リハビリテーション医学会の改訂告知で確認した。
- AS-003：45点未満という目安の数値は、原著（Bergら、1992）の抄録では確認できていない。原著全文での確認が望ましい。
- KN-001：立脚相全体の割合（通常速度で62.87パーセント）は原著の結果表に基づく値で、本検証で直接確認できたのは抄録に記載された下位相の割合変化までである。全文での表の照合が望ましい。
- 全件共通：core_curriculum は、協会のモデル・コア・カリキュラムの番号と短い項目名を原典で確認できなかったため null とした。原典を確認できる場合は登録側で補うこと。

### パートB（ET・PA・MS）

1. **PA-001 の改訂2025本文の照合**：脳卒中治療ガイドライン2021〔改訂2025〕では、亜急性期以後のリハビリテーション診療の章が再編され、複数の治療法で推奨が更新された。電気刺激療法の推奨文の現行の文言・推奨度・レベルは書籍本文でしか確認できず、本カードは2021年版の記載に基づく。取り込みの前に、改訂2025の本文（協和企画、ISBN 978-4-87794-241-0）で電気刺激療法と機能的電気刺激の項を照合すること。
2. **ET 系カードの URL**：SRC-312 の既存カード（CX-017 など）は jacr.jp 掲載 PDF の URL を使う。本パートでは照合に日本循環器学会ホームページ掲載の公式 PDF（j-circ.or.jp）を使い、その URL を書いた。版・発行日（2021年改訂版、2021年3月27日発行）は同一である。取り込み時にどちらの URL にそろえるかはレポジトリ側の判断に委ねる。
3. **core_curriculum**：日本理学療法士協会のモデル・コア・カリキュラムについて、番号と短い項目名を原典で確認できなかったため、本パートの全カードで null にした。原典が確認できれば後から付ける。
4. **SRC-5920 の書誌**：変形性膝関節症診療ガイドライン2023 の ISBN は、Minds 掲載 PDF の奥付まで確認できなかったため書いていない（発行は南江堂、2023年5月）。取り込み時に奥付で確認できれば補う。

### パートC（NP・CP）

- core_curriculum は本パートの全カードで null とした。日本理学療法士協会のモデル・コア・カリキュラムについて、項目の番号と短い項目名を原典で確認できなかったためである（依頼文 §1-3 の決まりにより、確かめられない場合は null）。
- NP-001・NP-002 は、脳卒中治療ガイドライン2021〔改訂2025〕の書籍本文の逐語照合が未実施である。推奨文は学会誌の総説・論文が引用する形で確認した（急性期 CQ の回答は専門リハビリテーション誌の総説、装具療法の推奨文は日本義肢装具学会誌の論文と学位論文の引用）。登録側で本文照合のうえ、細部の表現を見直されたい。
- CP-001 は、糖尿病診療ガイドライン2024 の書籍本文の逐語照合が未実施である。禁止・制限の一覧は学会の公式出版物の運動療法の章で確認した。
- CP-002 は、依頼文の指定（第2版）から現行の第3版（2026）に出典を差し替えた。第3版の本文照合が済んだら、4分類の定義と骨転移のリスク評価の扱いが第3版でも維持されているかを確認し、必要なら主張を直すこと。第2版の書誌は uncertainty に残した。
- NP-003 のパーキンソン病診療ガイドラインは、2026-12-06 の時点で新しい版を確認できなかった。改訂版が出たら OT の回（ON）のカードとあわせて版をそろえること。

### パートD（LF・AT）

- core_curriculum は4件とも null とした。日本理学療法士協会のモデル・コア・カリキュラムの番号と短い項目名を原典で確認できなかったためで、確認できれば「PTコアカリ」の形式で追記すること。
- LF-001 の合計点の解釈について、段階区分（0〜20点を全介助とするなど）は原著（Mahoney & Barthel 1965）にはないため記載しなかった。段階区分のカードが要る場合は、Shah らの修正版など別出典の確認が別途必要である。
- SRC-5961（住宅改修の種類、厚生省告示第95号）は e-Gov 法令検索での告示本文の URL を確認できなかったため、url は null とした。
- SRC-5964（補装具費支給判定基準マニュアル）は厚生労働科学研究費補助金による研究報告書であり、source_class を GOV_JP としたが、区分の扱いは登録側で確認されたい。
- 補装具の基準（SRC-5963）は令和8年8月31日の第18次改正までを反映した現行版で確認したが、告示はほぼ毎年改正されるため、取り込み時点での再確認が望ましい。

### パートE（DP・PM）

- core_curriculum は本パートの全カードで null とした。日本理学療法士協会のモデル・コア・カリキュラムは職能団体の著作物で、番号と短い項目名だけなら書けるが、原典で番号・項目名を確認できなかったためである（依頼文 §1-3）。
- DP-003（AWGS 2025）の数値は、原著（Nature Aging、購読制）のカットオフ値の表を転載した複数の公表資料で一致を照合した。原著本文そのものの直接照合は、購読環境のある登録側で確認されたい。
- DP-001（WHO）の到達ウィンドウの数値は、論文の抄録と WHO が公開する論文 PDF（Table II）で照合した。ジャーナルは Acta Paediatrica の Supplement 450 で、Crossref の書誌では Acta Paediatrica 95巻 Supplement 450、86-95頁と登録されている。

## §4 作らなかった候補

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| NP 脊髄損傷の ISNCSCI・ASIA | 参照（TJ-026、NX-006。依頼文 §3） |
| CP COPD の呼吸リハビリテーション | 参照（RO-010、RX-020。依頼文 §3） |
| CP 心臓リハビリテーションの進め方 | 参照（CX-017、CX-018。中止基準・FITT・負荷設定は ET-001・ET-002・ET-004 で新規に作成） |
| PM 疾患別リハビリテーションの標準的算定日数 | 作らない（RB・RM の回に一本化。依頼文 §3） |
| PM リハビリテーション実施計画書 | 作らない（RB に一本化。RR1 の依頼文 §3） |
| LF 回復期リハビリテーション病棟での FIM | 作らない（FIM の本籍は OT の回（OE）。依頼文 §3） |
| AT 車いす座位での褥瘡予防 | 作らない（本籍は OT の回（OW）。依頼文 §3） |
| KN 凹凸の法則 | 一次資料・公式文書が確認できなかった（詳細はパートAの記録） |
| KN 支持基底面と重心線 | 一次資料・公式文書で命題そのものを確認できなかった（詳細はパートAの記録） |
| PA 物理療法の禁忌の総論 | 機器・エネルギー種別で範囲が異なり総論化できる公式文書がなかった（詳細はパートBの記録） |

### パートA（BS・KN・AS）の記録

| 候補 | 理由と探した範囲 |
|---|---|
| KN 凹凸の法則（凸面が動くとき転がりと滑りは反対方向、凹面が動くときは同じ方向） | 法則の出所は Kaltenborn の成書（Manual Mobilization of the Extremity Joints）と MacConaill と Basmajian の成書で、方向関係そのものを述べた一次論文・公式文書は見つからなかった。法則の妥当性については Schomacher の論考（Manual Therapy、2009）が力学的な説明と検証研究の不一致を挙げて疑問を呈しており、教科書的な目安の域を出ない。探した範囲：PubMed と Crossref の検索（convex-concave rule、arthrokinematics、Kaltenborn）、Schomacher 2009 の議論と引用文献。一次資料で主張を固定できないため作らなかった |
| KN 支持基底面と重心線（重心線が支持基底面内に収まれば静的立位は安定し、基底面が広いほど安定性は増す） | 姿勢制御の枠組みの原著として Horak と Nashner（1986、Journal of Neurophysiology）、Horak（1987、Physical Therapy）、Horak（2006、Age and Ageing）を当たったが、この静力学の命題そのものを原典の本文で確認できる形では得られなかった（Horak 2006 は抄録のみ公開で本文は有料、その他の裏づけは成書・総説が中心）。一次資料で確かめられなかったため作らなかった。題材自体は PT・OT 共通の専門基礎として §6 に申し送る |
| KN 歩行周期の割合を示す国内の公式文書 | 厚生労働省・学会の公表文書で歩行周期の構成と割合を定めたものは見つからなかった。原著論文（Liuら、2014）が一次資料として確保できたため KN-001 はそちらで作成した |

### パートB（ET・PA・MS）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| PA 物理療法の禁忌の総論（悪性腫瘍のある部位、妊婦の腹部・腰部、ペースメーカー植込み部位など） | 作らなかった。探した範囲：理学療法ガイドライン第2版（日本理学療法士協会監修・日本理学療法学会連合編、2021）の Minds 掲載ページと Web 版の章立てには、物理療法全般の禁忌を総論として述べる章は見当たらなかった。PMDA の医療機器添付文書（低周波治療器・干渉電流型低周波治療器の組合せ機器の例）には、植込み形電子装置（ペースメーカーなど）を装着した患者、妊婦の腹部・腰仙部・骨盤領域、血栓・血栓性静脈炎の領域、皮膚が損傷・病変のある領域、心臓病の病歴がある患者の胸部など、機器ごとの禁忌・禁止事項の記載はあるが、機器・エネルギー種別ごとに範囲が異なり、物理療法全般の総論として1枚にまとめる根拠にはできなかった。機器別の禁忌は、個別の機器の添付文書で確認する運用とし、総論カードは見送る。 |

### パートC（NP・CP）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| NP 脊髄損傷の神経学的分類（ISNCSCI・ASIA） | 参照（TJ-026、NX-006 で主張が言えるため新規に作らない。依頼文 §3。OT の回でも作らない） |
| CP COPD の呼吸リハビリテーション | 参照（RO-010、RX-020 で主張が言えるため新規に作らない。依頼文 §3） |
| CP 心臓リハビリテーションの進め方 | 参照（CX-017、CX-018 で主張が言えるため新規に作らない。依頼文 §3。運動負荷試験・運動療法の中止基準と FITT・負荷設定は ET の回で新規に作る） |

### パートD（LF・AT）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| LF 回復期リハビリテーション病棟での FIM（ADL評価） | FIM の構成は OT の回（OE）に本籍を置くため、PT では作らない（依頼文 §3 の決定） |
| AT 車いす座位での褥瘡予防 | 本籍は OT の回（OW）のため、PT では作らない（依頼文 §3 の決定）。看護の AD-001（褥瘡予防のケア）とも重ならないようにする |

### パートE（DP・PM）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| PM 疾患別リハビリテーションの標準的算定日数 | 作らない。RB・RM の回に一本化する（依頼文 §3、検討メモ §3） |
| PM リハビリテーション実施計画書 | 作らない。RB の回に一本化する（依頼文 §3） |

## §5 RB・RM への申し送り

### パートA（BS・KN・AS）

分割案（plan_pt.md）の RB/RM 候補メモに加え、本パートの作業で気づいた PT・OT 共通の題材を記録する。

- ICF の構成要素（心身機能・身体構造、活動、参加、環境因子・個人因子）と、障害を個人と環境の相互作用として捉える考え方 → RB（分割案の既存メモ。理学療法評価学の前提でもあり、BS・AS の各カードの背景になる）
- 障害モデルの変遷（ICIDH の機能障害・能力障害・社会的不利から ICF の生活機能モデルへ） → RB（同上）
- 地域包括ケアにおけるリハビリテーションの位置づけ → RB（同上）
- リハビリテーション医学の定義と対象 → RM（同上）
- 機能回復の過程の総論（自然回復と神経可塑性、回復の時期と頭打ちの考え方） → RM（同上）
- 廃用症候群の総論 → RM（同上）
- 障害別臨床医学の総論的整理 → RM（同上）
- 姿勢制御の基礎（支持基底面と重心線、安定性限界の考え方） → RM の候補。本パートでは一次資料の本文で命題を確認できず KN では作らなかった（§3）。Horak らの原著全文が確保できれば、PT・OT 共通の専門基礎として扱うのが適当である
- 評価から計画・介入・再評価へ進む過程の総論は、理学療法過程（BS-002）と作業療法の進め方に共通する枠組みであり、職種を問わない総論として置く場合は RB の候補になる（本パートでは PT 側の BS-002 として作成した）

### パートB（ET・PA・MS）

- **二次骨折予防と骨折リエゾンサービス（FLS）**：MS-004 で扱ったが、FLS は多職種連携の仕組みそのものであり、PT・OT・看護などに共通する。RB（リハビリテーション総論・理念）の候補として、FLS・OLS（骨粗鬆症リエゾンサービス）の枠組みを共通カード化できるか検討してほしい。
- **身体活動・運動の推奨量**：ET-003（身体活動・運動ガイド2023）は健康増進の基礎量として OT の生活指導とも共通する。RM（専門基礎の不足分）で共通参照にするか検討してほしい。
- **Borg指数による運動強度の把握**：分割案では AS（評価学）の候補でもあり、心リハに限らず PT・OT 共通の強度管理の基礎になる。ET-001・ET-004 では心リハの処方の一部として触れるにとどめたため、共通の評価基盤として RB・RM で扱うか検討してほしい。

### パートC（NP・CP）

- 脳卒中の病期に応じたリハビリテーションの提供の枠組み（急性期・回復期・生活期へ切れ目なく継続する）は、PT・OT 共通の総論の題材である。既存の NX-017 に同じ趣旨の主張があるため、RB で新規に起こす場合は NX-017 との重複に注意すること。本パートでは NP-001 を急性期の開始時期と負荷の注意に限った。
- がんのリハビリテーションの4分類（予防的・回復的・維持的・緩和的）は、PT・OT・言語聴覚士に共通する枠組みである。CP-002 は理学療法の立場で置いたが、総論として RB の候補にもなる。
- 廃用症候群の総論（不動による筋・骨・心肺・精神への影響の全体像）は、分割案の RB/RM 候補メモどおり RM の担当とする。本パートでは NP-001 で脳卒中急性期の合併症予防の文脈に限って触れた。

### パートD（LF・AT）

- ICF の構成要素（心身機能・身体構造、活動、参加、環境因子・個人因子）と、障害を個人と環境の相互作用として捉える考え方は、PT・OT 共通の総論として RB の候補（分割案の RB/RM 候補メモどおり）。LF-001（Barthel Index）・AT-001（補装具制度）はこの枠組みの上に位置づくが、本パートでは個別の評価・制度の事実に限った。
- ADL 評価尺度の総論的な整理（Barthel Index と FIM の位置づけや使い分けなど）は、PT・OT 共通の専門基礎として RM の候補になりうる。FIM そのものは OT の回（OE）に本籍があるため、総論を作る場合は OE のカードと役割を分けること。
- 地域包括ケアにおけるリハビリテーションの位置づけは RB の候補（分割案の候補メモどおり）。なお地域包括ケアシステムそのものは看護の HC-001 に本籍のカードがある。
- 住宅改修と補装具は PT・OT に共通する生活支援の題材だが、依頼文 §3 の決定により住宅改修は PT（LF）、FIM は OT（OE）、車いす座位の褥瘡予防は OT（OW）に本籍を置いた。RB・RM で総論を作る場合は、これらの個別カードへの参照で済ませ、制度の数値（支給限度基準額、耐用年数など）を総論側に重複して書かないこと。

### パートE（DP・PM）

- ICF の構成要素（心身機能・身体構造、活動、参加、環境因子・個人因子）と、障害を個人と環境の相互作用として捉える考え方 → RB（分割案の RB/RM 候補メモより）
- 障害モデルの変遷（ICIDH の機能障害・能力障害・社会的不利から、ICF の生活機能モデルへ） → RB（同上）
- 地域包括ケアにおけるリハビリテーションの位置づけ（医療から介護・生活支援への切れ目のない提供） → RB（同上。なお地域包括ケアシステムそのものは看護の HC-001 にカードがある）
- リハビリテーション医学の定義と対象（疾病・外傷の治療と並行して、機能と活動の回復を扱う医学であること） → RM（同上）
- 機能回復の過程の総論（自然回復と神経可塑性、回復が進む時期と頭打ちの考え方） → RM（同上）
- 廃用症候群の総論（不動による筋・骨・心肺・精神への影響の全体像。疾患別の運動処方は PT の CP 側で扱う） → RM（同上）
- 障害別臨床医学の総論的整理（PT・OT 共通問題に対応する、機能障害レベルの横断整理） → RM（同上）
- 疾患別リハビリテーションの標準的算定日数とリハビリテーション実施計画書は、依頼文 §3 のとおり RB に本籍を置く（本パートでは作らなかった）。診療報酬の数値・要件は、令和8年度改定後の現行の告示・通知で確かめること（依頼文 §4-4）。
- フレイル（改訂J-CHS）、サルコペニア（AWGS）、ロコモ度テストは PT・OT の双方で使う評価であり、本パートでは PT の DP に置いた。OT の回では参照で足りるか、職種の視点で書き直すかは OT1 の検討で判断されたい。

## §6 納品前検証の記録

### 機械チェック（組み立て後の最終ファイルで実施、2026-12-06）

- YAML ブロックは PyYAML でパースでき、カードは34件。番号は接頭辞ごとに 001 から連番で、欠番はない。
- 全34件で condition.region が「日本」に設定され、対象も入っている。publication_info は全件 status: draft、created: 2026-12-06。
- リポジトリのスキーマ（schema/fact.schema.json）で検証し、エラーは0件だった（LF-001 の PMID が数値になっていたため、文字列に直して解消した）。
- 出典表とカードの照合：カードが参照する SRC はすべて出典表にあり、出典表の全行がカードから使われている。
- curriculum の書式：kokushi は全件「PT国試R6 」で始まる。core_curriculum は全件 null。

### 作成時の検証メモ（パート別）

#### パートA（BS・KN・AS）

- 出典の重複確認：新規登録の前に `data/sources/sources.yaml` を出典名で検索した。心血管疾患におけるリハビリテーションに関するガイドライン（2021年改訂版）は SRC-312 として登録済みだったため再利用した（legal_basis B、RESTRICTED、ライセンス表示は登録済みの文言どおり）。理学療法士及び作業療法士法、理学療法ガイドライン第2版、関節可動域表示ならびに測定法、ATS 2002、Berg 1992、Podsiadlo 1991、Liu 2014 は登録がなかったため SRC-5900〜5906 を新規に割り当てた。
- BS-001：e-Gov 法令検索で理学療法士及び作業療法士法（昭和40年法律第137号）の現行条文を読み、第2条第1項と第3項の定義を確認した。
- BS-002・BS-003：理学療法ガイドライン第2版の書誌（医学書院、2021年10月発行、B5判648頁、ISBN 978-4-260-04697-8、日本理学療法士協会監修、日本理学療法学会連合理学療法標準化検討委員会ガイドライン部会編）と、作成経過（Minds の作成方法に準拠、CQは推奨文とステートメントの2形式、21領域・41疾患/外傷・CQ 195・推奨文129・ステートメント66）は医学書院の書籍紹介ページで確認した。理学療法過程そのものを同書の総論で定義した箇所は、公開範囲では特定できなかった（§4）。
- AS-001：「関節可動域表示ならびに測定法」（2022年4月改訂）の本文を転載資料で読み、基本肢位（ニュートラルゼロ開始肢位を修正した直立位）、0度表示、他動運動の原則、5度刻み、参考可動域の考え方、関節ごとの基本軸・移動軸・測定肢位の規定を確認した。掲載誌は日整会誌 2022;96:75-86、日本リハビリテーション医学会誌 2021;58:1188-1200、日本足の外科学会雑誌 2021;42:S372-S385。
- AS-002：ATS ステートメントの全文（Am J Respir Crit Care Med 2002;166(1):111-117）で、歩行路（30メートル、3メートルごとの目盛り、折り返し点のコーン）、開始前の10分間の安静、1分ごとの標準化した声かけ、絶対禁忌（過去1か月以内の不安定狭心症と心筋梗塞）、相対禁忌（安静時心拍数120超、収縮期血圧180超、拡張期血圧100超）、即時中止の6項目を確認した。ライセンスは Crossref の当該 DOI の情報で確認し、出版社の標準的な再利用条件であって CC 等のオープンライセンスではないため RESTRICTED とした。DOI と PMID（12091180）は PubMed と Crossref で照合した。
- AS-003：Berg らの原著（Can J Public Health 1992;83 Suppl 2:S7-11、PMID 1468055）は PubMed 抄録で確認し、尺度が複数回転倒の予測と関連したことを押さえた。14項目・各0点から4点・56点満点は尺度の評価票の様式で確認した。項目文は転記していない。Crossref に DOI の登録はなく、オープンライセンスの表示も確認できなかったため RESTRICTED とした。なお、尺度そのものをパブリックドメインと説明する教育資料も見られたが、原著論文の利用条件とは別の話として切り分け、出典表には論文側の扱いを記した。
- AS-004：Podsiadlo と Richardson の原著（J Am Geriatr Soc 1991;39(2):142-148、PMID 1991946）は PubMed 抄録で手順（肘掛け椅子から立ち上がり、3メートル歩いて方向転換し、戻って座る一連の動作を観察し時間を測る）を確認した。ライセンスは Crossref の情報で Wiley の標準的な利用条件と確認し、RESTRICTED とした。
- AS-005：心リハガイドライン（2021年改訂版）の PDF 本文で、表17（強度区分と Borg指数）、表18（運動負荷試験を実施できない場合の強度設定。Borg指数12から13、心不全例では11から13）、図9（11は「楽である」、13は「ややつらい」）、レジスタンストレーニングの項（Borg指数11から13を上限）を確認した。
- KN-001：Liu らの原著（Gait Posture 2014;39(2):756-760、DOI 10.1016/j.gaitpost.2013.10.009、PMID 24192276）は PubMed 抄録で確認した（健常成人95人、遅い・通常・速いの3速度で各相の割合を測定。立脚中期は遅い歩行35.30パーセントから速い歩行25.33パーセントへ低下）。ライセンスは Elsevier の標準的な利用条件で、RESTRICTED とした。
- kokushi の対応づけ：厚生労働省「令和6年版 理学療法士作業療法士国家試験出題基準」の原典 PDF（70頁）を通読し、各カードの大項目を確認した。BS-001 は専門基礎分野「保健医療福祉とリハビリテーションの理念」の大項目「保健医療福祉」（中項目「関連法規」の医事法規に理学療法士及び作業療法士法）。BS-002 は理学療法評価学の大項目「時期と手順」（中項目に評価計画の立案と説明、評価の実施、解釈、統合、問題点・利点の抽出、目標設定、治療計画立案）。BS-003 は基礎理学療法学の大項目「理学療法の基本」（中項目「根拠に基づいた理学療法」に診療ガイドライン、エビデンス、推奨グレード）。KN-001 は基礎理学療法学の大項目「理学療法学の基礎」（中項目「歩行」に歩行周期）。AS-001〜AS-004 は理学療法評価学の大項目「心身機能、身体構造」（関節可動域、呼吸・循環・代謝の全身持久力、バランス）。AS-005 は理学療法治療学の大項目「運動療法」。

#### パートB（ET・PA・MS）

- 出典の登録確認：`data/sources/sources.yaml` を出典名で検索し、心血管疾患におけるリハビリテーションに関するガイドライン（2021年改訂版）＝ SRC-312、脳卒中治療ガイドライン2021〔改訂2025〕＝ SRC-4431、腰痛診療ガイドライン2019 改訂第2版＝ SRC-1789 の再利用を確認した。変形性膝関節症診療ガイドライン2023、大腿骨頚部/転子部骨折診療ガイドライン2021（改訂第3版）、健康づくりのための身体活動・運動ガイド2023 は未登録だったため、本パートの割当範囲 SRC-5920〜5939 の先頭から SRC-5920、SRC-5921、SRC-5922 を新規に割り当てた（範囲内に既存の登録はないことを確認済み）。
- 数値の照合：ET-001・ET-002・ET-004 の数値（Karvonen 法の k、中止基準の血圧・SpO2・ST 変化の閾値、レジスタンストレーニングの ％1RM と Borg指数）は、日本循環器学会ホームページ掲載のガイドライン公式 PDF の本文（第3章・第4章）で確認した。ET-003 の推奨量はガイド本体 PDF と e-ヘルスネット推奨シート（成人版）で一致を確認した。PA-002・MS-002 の推奨度・合意率・CQ 番号、MS-001・MS-004 の CQ11・12・13 の推奨と早期荷重の解説、MS-003 の CQ4 の推奨度・合意率は、いずれも Minds 掲載の各ガイドライン本文 PDF で確認した。
- 版の確認：脳卒中治療ガイドラインは改訂2025（第3版）が現行で、その後の追補は確認できなかった（PA-001 の推奨文の照合は未了として (d) に残した）。腰痛診療ガイドラインは2019年改訂第2版が現行で、新しい版・改訂は確認できなかった（2026-12-06 検索）。
- OS-040 との整合：MS-002 は OS-040（OARSI 2019、コア治療＝教育と体系的な陸上運動プログラム）と方向性が一致することを確認し、uncertainty で参照した。
- 形式の点検：カードは NS1 と同じ形式（assertion は対象形式、provenance、uncertainty、curriculum、publication_info は created '2026-12-06'・status draft・他は null）。(b) の YAML はパースできること、全カードに region（日本）と対象（理学療法士）があること、出典表とカードの source_ref が一致することを機械的に確認した。

#### パートC（NP・CP）

- 出典の重複確認：割り当て前に data/sources/sources.yaml を出典名で検索した。脳卒中治療ガイドライン2021〔改訂2025〕は SRC-4431（RESTRICTED、legal_basis B）で登録済みのため再利用した。改訂2023 の登録（SRC-1561、SRC-1581 等）は「使わない出典」として記録されているものなので再利用していない。パーキンソン病診療ガイドライン2018 は SRC-1666（RESTRICTED、legal_basis B）で登録済みのため再利用し、書誌・ライセンス表記は既存カード（ND 等）の provenance にそろえた。糖尿病診療ガイドライン2024 と がんのリハビリテーション診療ガイドラインは未登録だったため、指定範囲（SRC-5940〜5959）で SRC-5940・SRC-5941 を新規に割り当てた。
- 版の確認：脳卒中治療ガイドラインは改訂2025（第3版、2025）が現行で、登録済みの SRC-4431 の書誌（ISBN 978-4-87794-241-0）で確認した。パーキンソン病診療ガイドラインは 2018 年版より新しい版は見つからなかった。がんのリハビリテーション診療ガイドラインは、第3版が 2026年8月に診断と治療社から刊行されたことを図書館書誌（ISBN 978-4-7878-2725-8）と出版社の公表で確認し、第2版（2019、金原出版）から差し替えた。
- 数値の照合：24〜48時間（NP-001）はガイドライン2021 の急性期 CQ への回答を総説で確認した。空腹時血糖値 250 mg/dL 以上・尿ケトン体中等度以上陽性（CP-001）は学会の運動療法の章の禁止・制限の一覧で確認した。AVERT の数値（46%対50%、調整オッズ比0.73）は ST-050 の実カードで確認した。
- NP-002 の書き直し：分割案の候補文（長下肢装具で麻痺側下肢の筋活動とアライメントが改善する）はガイドラインの推奨文と内容が異なるため、推奨文そのもの（膝伸展筋力もしくは股関節周囲筋力が十分でない患者に、歩行機能を訓練するために長下肢装具を使用することは妥当、推奨度B、ガイドライン2021 の p.265）に合わせて主張を作り直した。
- kokushi の照合：厚生労働省「理学療法士・作業療法士国家試験出題基準 令和6年版」（令和6年の国家試験から適用）の「出題基準と試験科目の対応表（理学療法士国家試験）」で、専門分野（理学療法）の見出し Ⅳ が「理学療法治療学」であることを確認し、依頼文の例示形式で全カードに付けた。
- ST-050（AVERT 試験）の実カードを読み、NP-001 の主張に量と負荷への注意を入れ、uncertainty で ST-050 と SRC-1607 を参照した。
- YAML の値に「 #」を含むものはない。フェンスなしのリスト形式で記載した。

#### パートD（LF・AT）

- LF-001：書誌（Mahoney FI, Barthel DW、Md State Med J、1965、14巻、61-65頁）と PMID 14258950 を PubMed の収載情報で確認した。10項目の構成、項目ごとの配点が0・5・10・15点で合計0〜100点であることは、原著の項目表を収載した資料（Maryland State Medical Society の許諾付き再掲）で確認した。ライセンスは、同 Society が著作権を保持し非商用は出典明記で自由使用可という条件で、CC BY ではないため RESTRICTED とした（検討メモ §5 と一致）。
- LF-002：工事の種類（6種類）は平成11年厚生省告示第95号の列挙を、令和8年3月版の自治体手引きに引用された告示文で確認した。支給限度基準額20万円（生涯・区分にかかわらず定額、3段階上昇時と転居時の再設定）、着工前の申請と完成後の領収書等の提出、支給割合（9割、所得に応じて8割・7割）は、厚生労働省の公表資料「介護保険における住宅改修」で確認した。介護保険法の根拠条文（第45条・第57条）は登録済み出典 SRC-5803 を裏づけに使った。
- AT-001・AT-002：告示の現行版 PDF（厚生労働省掲載、第18次改正＝令和8年8月31日 こども家庭庁・厚生労働省告示第9号まで反映）を本文で確認した。種目の16項目は告示本文第1項、費用の基準（上限価格の100分の106）は第3項、耐用年数の定義と取扱いは別表の注記による。義足の耐用年数（股義足4年、大腿・膝義足の差込式・ライナー式3年・吸着式5年、下腿・サイム義足2年、完成用部品の継手類3年・足部1年）は別表1 (1) 殻構造義肢の耐用年数の表で確認した。殻構造・骨格構造の定義と基本工作法の工程（断端の観察から適合検査まで）も同別表による。
- 仮義足から本義足への進み方は、補装具費支給判定基準マニュアル（平成28年3月、厚生労働科学研究費補助金による研究、補装具費支給事務取扱指針・取扱要領・告示基準を根拠に更生相談所の判定の考え方を整理したもの）の Q&A と「義足処方のタイミング」の記述で確認した。
- kokushi は、理学療法士国家試験出題基準（令和6年版、令和6年の国家試験から適用）の対応表で、専門分野の見出しが I 基礎理学療法学・II 理学療法管理学・III 理学療法評価学・IV 理学療法治療学・V 地域理学療法学・VI 臨床実習であることを原典で確認し、依頼文の例示形式で書いた。
- 出典の重複確認：割り当て前に data/sources/sources.yaml を出典名で検索した。介護保険法は SRC-5803 で登録済みのため再利用し、Barthel Index の原著、住宅改修の種類の告示、厚生労働省の住宅改修の公表資料、補装具の基準の告示、判定基準マニュアルはいずれも未登録だったため SRC-5960〜5964 を新規に割り当てた（指定範囲 5960〜5974 の内側）。
- YAML の値に「 #」を含むものはない。フェンスなしのリスト形式で記載した。

#### パートE（DP・PM）

- 出典の重複確認：割り当て前に data/sources/sources.yaml を出典名で検索した。理学療法士及び作業療法士法、AWGS（2019・2025）、改訂J-CHS、WHO 運動発達研究、ロコモ度テストはいずれも未登録で、SRC-5975〜5981 を新規に割り当てた（割り当て範囲 SRC-5975〜5999 の内側）。Palisano 1997 は SRC-2009 で登録済みのため再利用とした。
- DP-001：6つのマイルストーンの到達ウィンドウ（第1〜第99パーセンタイル）は、論文の抄録（PubMed PMID 16817682）と WHO 公開の論文 PDF で照合した。対象816人・5か国（ガーナ・インド・ノルウェー・オマーン・米国）・4.3%が這行を示さなかったことも抄録で一致した。ライセンスは Crossref（Wiley の利用条件のみ）で CC 表示なしを確認した。
- DP-002：改訂J-CHS基準の5項目と評価基準（体重減少 6か月で2kg以上の意図しない減少、握力 男性28kg未満・女性18kg未満、通常歩行速度1.0m/s未満など）は、国立長寿医療研究センターの公表資料と厚生労働科学研究報告書に転載された基準表で照合した。書誌（Geriatr Gerontol Int 2020;20(10):992-993、DOI 10.1111/ggi.14005、PMID 33003255）は PubMed と CiNii で確認し、CC 表示はない。
- DP-003：AWGS の2025年改訂の存在を Crossref・Europe PMC で確認した（Chen LK et al. Nat Aging. 2025;5(11):2164-2175、DOI 10.1038/s43587-025-01004-y、PMID 41188603、オープンアクセスではない）。2025年版の枠組み（診断は筋量低下と筋力低下の併存、身体パフォーマンスはアウトカム指標、重症区分の廃止、50〜64歳の基準値の新設）と65歳以上の数値（握力 男性28kg未満・女性18kg未満、DXA 男性7.0・女性5.4 kg/m²未満、BIA 男性7.0・女性5.7 kg/m²未満、歩行速度1.0m/s未満）は、同表を転載した複数の公表資料で一致した。AWGS 2019 の書誌は Crossref で確認した（J Am Med Dir Assoc. 2020;21(3):300-307.e2、DOI 10.1016/j.jamda.2019.12.012、CC 表示なし）。
- DP-004：ロコモ度テストの構成（立ち上がりテスト・2ステップテスト・ロコモ25）と臨床判断値（ロコモ度1〜3の各値と段階の意味）は、日本整形外科学会の2020年9月10日公表資料で照合した。ロコモ度3が2020年に追加されたことも同資料で確認した。
- DP-005：GMFCS-E&R の5つの年齢帯（2歳未満、2〜4歳、4〜6歳、6〜12歳、12〜18歳）と、12〜18歳の年齢帯が E&R で追加されたことは、CanChild の公表ページ（概要・FAQ）で確認した。既存カード AN-028 は1997年原著（SRC-2009）に基づき5レベル分類と信頼性を扱うもので、年齢帯の記述は含まれていないため、本カードは年齢帯の構造に限って新規とした。各レベルの記述文は写していない。
- PM-001：理学療法士及び作業療法士法の第2条第1項（理学療法の定義）、第2条第3項（理学療法士の定義）、第3条（免許）、第17条（名称の使用制限）を、2026-12-06 に e-Gov 法令検索の現行法で条文どおり確認した。
- kokushi の大項目は、厚生労働省の理学療法士国家試験出題基準（令和6年版）の PDF で確認した。専門基礎分野 Ⅰ「人体の構造と機能及び心身の発達」、専門分野 Ⅱ「理学療法管理学」、専門分野 Ⅲ「理学療法評価学」の表記とローマ数字は原典どおりである。
- YAML の値に「 #」を含むものはない。フェンスなしのリスト形式で記載した。


### 独立検証（作成者とは別の担当による原典照合、2026-12-06）

書誌は出典表の全29件を原典（公式ページ、e-Gov、PubMed、Crossref）で照合し、主要な数値（ET-001〜004 の処方・中止基準・身体活動量、AS-002・AS-003、DP-001 の WHO ウィンドウ、DP-002 の改訂J-CHS 基準値、LF-002、AT-002 の耐用年数）と主張の根拠づけを確認した。版の判断は、がんのリハビリテーション診療ガイドライン第3版（2026年8月、診断と治療社）の実在と構成刷新、AWGS 2025 の診断の組み立て（筋量低下と筋力低下の併存で診断し、身体パフォーマンスはアウトカム指標、50〜64歳への拡大）が抄録レベルで一致し、PA-001 の電気刺激の推奨は改訂2025の変更項目に含まれないことを公式解説で確認した。NP-001 は ST-050（AVERT）の数値を uncertainty に正確に引用し、MS-002 は OS-040 と整合していた。ライセンスは原著論文8件と AWGS 2025 に Crossref 上の CC 表示がなく RESTRICTED の判定が妥当で、理学療法士及び作業療法士法の条文対応と補装具告示の現行版（第18次改正まで）も一致した。検証で見つけて直した点は次の2件。

- SRC-5978（AWGS 2019）の PMID：null → 32033882（PubMed で実在を確認）。
- PM-001 の uncertainty：第17条は単項条文のため「第17条第1項」を「第17条」に直した（検証メモの同表記も同じく修正）。

任意の改善として、PA-001 の uncertainty に「改訂2025で rTMS・tDCS がエビデンスレベル『高』へ格上げされた」旨を添える案があったが、現行の開示（推奨度・レベルが更新された旨）で足りるため今回は見送った。未確認として残るのは、がんリハガイドライン第3版本文での4分類と骨転移リスク評価の存否、AWGS 2025 のカットオフ値の細部（原著は購読制）、心血管リハビリテーションガイドライン2021 の公式 PDF のテキスト抽出が文字化けしたため独立再現できなかった ET 系の数値（作成者は公式 PDF で照合済み）、ロコモの判定値、KN-001 の全文の表の数値で、いずれも各カードの uncertainty と §3 にその旨が残っている。
