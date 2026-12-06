# 作業療法 第1陣（OT1）— OP・OE・OB・ON・OM・OD・OL・OI・OW・OU（34件）

依頼：`docs/tasks/round_OT1_request.md`（三原弘、2026-12-06）。もとになる分割案：`proposals/new_professions/BATCH1_PROPOSAL_20261206.md` 第3部 作業療法。レポジトリ側の検討：`proposals/new_professions/review_batch1_20261206.md`。受け入れ仕様：`docs/tasks/specs/roundOT1.yaml`（目標25〜40件）。

- 作成は34件（OP 4、OE 3、OB 2、ON 4、OM 4、OD 4、OL 3、OI 4、OW 3、OU 3）。
- 出典は新規31件（SRC-6000〜6099 の範囲内）と再利用8件（うち SRC-5900・SRC-4431・SRC-1666 は PT1 で登録したもの、SRC-5818・SRC-5834・SRC-5860・SRC-5803 は NS1 までで登録済みのもの、SRC-1653 は既存登録）。未使用の番号は SRC-6008〜6019、SRC-6025〜6039、SRC-6046〜6059、SRC-6068〜6079、SRC-6084〜6099 で、今後も使わない。
- PT1 との本籍の取り決め：FIM は OT（OE-002）に本籍を置き、車椅子座位の褥瘡予防も OT（OW-002）に本籍を置いた。介護保険の住宅改修は PT の LF-002 が本籍で、OT では作っていない。
- kokushi は全34件に記入した（出題基準・令和6年版の原典で確認）。core_curriculum は全件 null（協会の教育ガイドライン・モデル・コア・カリキュラムの番号・項目名を原典で確認できなかったため。§3 参照）。

## §1 出典表

### 既存出典（再利用）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-1653 | 日本神経学会（監修）, 「認知症疾患診療ガイドライン」作成委員会（編）. 認知症疾患診療ガイドライン2017. 医学書院; 2017 | null | null | 医学書院（CC表示なし） | B | RESTRICTED | OL-001（裏づけ） |
| SRC-1666 | 日本神経学会（監修）, 「パーキンソン病診療ガイドライン」作成委員会（編）. パーキンソン病診療ガイドライン2018. 医学書院; 2018 | null | null | 医学書院（パーキンソン病診療ガイドライン2018、CC表示なし） | B | RESTRICTED | ON-004 |
| SRC-4431 | 日本脳卒中学会 脳卒中ガイドライン委員会 編. 脳卒中治療ガイドライン2021〔改訂2025〕（第3版）. 協和企画. 2025（ISBN 978-4-87794-241-0） | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | OB-001 |
| SRC-5803 | 介護保険法（平成9年法律第123号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | OW-003（裏づけ）、OU-002 |
| SRC-5818 | 日本褥瘡学会（編）. 褥瘡予防・管理ガイドライン 第5版. 照林社. 2022年. ISBN 978-4-7965-2553-4 | null | null | ライセンス表示を確認できず | B | RESTRICTED | OW-002 |
| SRC-5834 | 厚生労働省. 介護予防マニュアル第4版. 令和4年3月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OL-003 |
| SRC-5860 | 厚生労働省. 地域包括ケアシステム（厚生労働省ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OU-001（裏づけ） |
| SRC-5900 | 理学療法士及び作業療法士法（昭和40年法律第137号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | OU-003 |


### 新規出典（SRC-6000〜6099）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-6000 | 一般社団法人日本作業療法士協会. 作業療法の定義（2018年5月26日 定時社員総会承認） | null | null | 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OP-001 |
| SRC-6001 | Taylor RR, Bowyer P, Fisher G (eds). Kielhofner's Model of Human Occupation: Theory and Application. 6th ed. Wolters Kluwer; 2023 (ISBN 9781975175184) | null | null | 書籍（Wolters Kluwer、CC表示なし） | B | RESTRICTED | OP-002 |
| SRC-6002 | Law M, Cooper B, Strong S, Stewart D, Rigby P, Letts L. The Person-Environment-Occupation Model: A transactive approach to occupational performance. Can J Occup Ther. 1996;63(1):9-23 | 10.1177/000841749606300103 | null | SAGE Publishing（Canadian Journal of Occupational Therapy）。Crossref のライセンス情報はテキスト・データマイニング用のみで、CC等のオープンライセンスではない | B | RESTRICTED | OP-003 |
| SRC-6003 | 西井正樹. 生活行為向上マネジメント（Management Tool for Daily Life Performance）. 保健医療学雑誌. 2016;7(1):17-21 | 10.15563/jalliedhealthsci.7.17 | null | 日本保健医療学会（保健医療学雑誌）。Crossref にライセンス情報の登録がなく、CC等のオープンライセンスの表示を確認できなかった | B | RESTRICTED | OP-004 |
| SRC-6004 | 日本作業療法士協会 編. 生活行為向上マネジメント 改訂第4版（作業療法マニュアル75）. 日本作業療法士協会; 2022 | null | null | 日本作業療法士協会の出版物（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OP-004（裏づけ） |
| SRC-6005 | Law M, Baptiste S, McColl M, Opzoomer A, Polatajko H, Pollock N. The Canadian Occupational Performance Measure: an outcome measure for occupational therapy. Can J Occup Ther. 1990;57(2):82-87 | 10.1177/000841749005700207 | 10104738 | SAGE Publishing（Canadian Journal of Occupational Therapy）。Crossref のライセンス情報はテキスト・データマイニング用のみで、CC等のオープンライセンスではない | B | RESTRICTED | OE-001 |
| SRC-6006 | Keith RA, Granger CV, Hamilton BB, Sherwin FS. The functional independence measure: a new tool for rehabilitation. Adv Clin Rehabil. 1987;1:6-18 | null | 3503663 | Advances in Clinical Rehabilitation（Springer Publishing）。CC等のオープンライセンスの表示なし | B | RESTRICTED | OE-002 |
| SRC-6007 | World Health Organization. International Classification of Functioning, Disability and Health: ICF. World Health Organization; 2001 (ISBN 92-4-154542-9) | null | null | © World Health Organization 2001（CC等のオープンライセンスではない） | B | RESTRICTED | OE-003 |
| SRC-6020 | Wolf SL, Winstein CJ, Miller JP, et al. Effect of constraint-induced movement therapy on upper extremity function 3 to 9 months after stroke: the EXCITE randomized clinical trial. JAMA. 2006;296(17):2095-2104 | 10.1001/jama.296.17.2095 | 17077374 | 出版社（American Medical Association）の標準的な利用条件（Crossref にライセンス登録なし。オープンライセンスではない） | B | RESTRICTED | OB-002 |
| SRC-6021 | Azouvi P, Olivier S, de Montety G, et al. Behavioral assessment of unilateral neglect: study of the psychometric properties of the Catherine Bergego Scale. Arch Phys Med Rehabil. 2003;84(1):51-57 | 10.1053/apmr.2003.50062 | 12589620 | 出版社（Elsevier）の標準的な利用条件（Crossref のライセンス情報はテキスト・データマイニング用のみ） | B | RESTRICTED | ON-001 |
| SRC-6022 | Rossetti Y, Rode G, Pisella L, et al. Prism adaptation to a rightward optical deviation rehabilitates left hemispatial neglect. Nature. 1998;395(6698):166-169 | 10.1038/25988 | 9744273 | 出版社（Springer Nature）の標準的な利用条件（Crossref のライセンス情報はテキスト・データマイニング用のみ） | B | RESTRICTED | ON-002 |
| SRC-6023 | Cicerone KD, Goldin Y, Ganci K, et al. Evidence-based cognitive rehabilitation: systematic review of the literature from 2009 through 2014. Arch Phys Med Rehabil. 2019;100(8):1515-1533 | 10.1016/j.apmr.2019.02.011 | 30926291 | 出版社（Elsevier）の標準的な利用条件（Crossref のライセンス情報はテキスト・データマイニング用のみ） | B | RESTRICTED | ON-003 |
| SRC-6024 | 一般社団法人日本作業療法士協会 学術部 編. 作業療法ガイドライン パーキンソン病. 一般社団法人日本作業療法士協会. 2022 | null | null | 日本作業療法士協会（協会の著作物、CC 表示なし） | B | RESTRICTED | ON-004（裏づけ） |
| SRC-6040 | 厚生労働省保険局医療課長. 特掲診療料の施設基準等及びその届出に関する手続きの取扱いについて（令和8年3月5日 保医発0305第8号。施設基準は特掲診療料の施設基準等（平成20年厚生労働省告示第63号）に基づく） | null | null | 厚生労働省の公表文書（通知） | C | GOV_JP | OM-001 |
| SRC-6041 | Substance Abuse and Mental Health Services Administration (SAMHSA). Individual Placement and Support (IPS) – An Evidence-Based Supported Employment Model Toolkit. Publication No. PEP25-01-002. 2025 | null | null | パブリックドメイン（SAMHSA：本文書に掲載される全ての資料はパブリックドメインであり、許諾なく複製できると明記されている） | B | GOV_US | OM-002 |
| SRC-6042 | Wykes T, Huddy V, Cellard C, McGurk SR, Czobor P. A meta-analysis of cognitive remediation for schizophrenia: methodology and effect sizes. Am J Psychiatry. 2011;168(5):472-485 | 10.1176/appi.ajp.2010.10060855 | 21406461 | American Journal of Psychiatry（American Psychiatric Association Publishing、CC表示なし） | B | RESTRICTED | OM-003 |
| SRC-6043 | 日本神経学会（監修）, 「認知症疾患診療ガイドライン」作成委員会（編）. 認知症疾患診療ガイドライン2026. 医学書院; 2026 | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | OL-001 |
| SRC-6044 | Gitlin LN, Winter L, Dennis MP, Hodgson N, Hauck WW. A biobehavioral home-based intervention and the well-being of patients with dementia and their caregivers: the COPE randomized trial. JAMA. 2010;304(9):983-991 | 10.1001/jama.2010.1253 | 20810376 | JAMA（American Medical Association、CC表示なし） | B | RESTRICTED | OL-002 |
| SRC-6045 | Substance Abuse and Mental Health Services Administration (SAMHSA). SAMHSA's Working Definition of Recovery: 10 Guiding Principles of Recovery. Publication No. PEP12-RECDEF. 2012 | null | null | パブリックドメイン（SAMHSA の公表物は原則としてパブリックドメインとされる） | B | GOV_US | OM-004 |
| SRC-6060 | Schaaf RC, Benevides T, Mailloux Z, Faller P, Hunt J, van Hooydonk E, Freeman R, Leiby B, Sendecki J, Kelly D. An intervention for sensory difficulties in children with autism: a randomized trial. J Autism Dev Disord. 2014;44(7):1493-1506 | 10.1007/s10803-013-1983-8 | 24214165 | CC BY 2.0 | B | OPEN | OD-001 |
| SRC-6061 | Polatajko HJ, Mandich AD, et al. Cognitive Orientation to Daily Occupational Performance (CO-OP). Physical & Occupational Therapy in Pediatrics. 2001;20(2):69-123（連作3編：Part I pp.69-81、Part II pp.83-106、Part III pp.107-123） | 10.1300/j006v20n02_07 | null | ライセンス表示を確認できず（Crossref にオープンライセンスの登録なし） | B | RESTRICTED | OD-002 |
| SRC-6062 | Novak I, McIntyre S, Morgan C, Campbell L, Dark L, Morton N, Stumbles E, Wilson SA, Goldsmith S. A systematic review of interventions for children with cerebral palsy: state of the evidence. Dev Med Child Neurol. 2013;55(10):885-910 | 10.1111/dmcn.12246 | 23962350 | 出版社（Wiley）の利用条件（Crossref のライセンス情報による。オープンライセンスではない） | B | RESTRICTED | OD-003 |
| SRC-6063 | 文部科学省. 障害のある子供の教育支援の手引～子供たち一人一人の教育的ニーズを踏まえた学びの充実に向けて～. 令和3年6月（令和3年6月30日付け3文科初第608号、文部科学省初等中等教育局長通知） | null | null | 政府標準利用規約（文部科学省ホームページ） | B | GOV_JP | OD-004 |
| SRC-6064 | Lawton MP, Brody EM. Assessment of older people: self-maintaining and instrumental activities of daily living. Gerontologist. 1969;9(3):179-186 | 10.1093/geront/9.3_Part_1.179 | 5349366 | ライセンス表示を確認できず（Crossref にライセンス登録なし） | B | RESTRICTED | OI-001 |
| SRC-6065 | 古谷野亘、柴田博、中里克治、芳賀博、須山靖男. 地域老人における活動能力の測定―老研式活動能力指標の開発. 日本公衆衛生雑誌. 1987;34(3):109-114 | null | null | ライセンス表示を確認できず | B | RESTRICTED | OI-002 |
| SRC-6066 | 栗山真弓、清水賢二、田後裕之. リハビリテーション部における自動車運転再開支援の取り組み ～追跡調査を踏まえて～. 岡本医学雑誌. 2024;2:2024-002 | 10.57543/omj.2024-002 | null | ライセンス表示を確認できず（J-STAGE 掲載誌） | B | RESTRICTED | OI-003 |
| SRC-6067 | 厚生労働省. 障害者総合支援法における就労系障害福祉サービス（就労移行支援事業の事業概要） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OI-004 |
| SRC-6080 | 厚生労働省. 地域支援事業の実施について（平成18年6月9日 老発第0609001号 厚生労働省老健局長通知）別紙 地域支援事業実施要綱（厚生労働省ホームページ掲載の現行版） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OU-001 |
| SRC-6081 | 厚生労働省. 厚生労働大臣が定める福祉用具貸与及び介護予防福祉用具貸与に係る福祉用具の種目（平成11年3月31日 厚生省告示第93号、現行版） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | OW-003 |
| SRC-6082 | 厚生労働省. 福祉用具・住宅改修（厚生労働省ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OW-003（裏づけ） |
| SRC-6083 | McKee P, Rivard A. Orthoses as enablers of occupation: client-centred splinting for better outcomes. Can J Occup Ther. 2004;71(5):306-314 | 10.1177/000841740407100510 | 15633881 | SAGE Publishing（Canadian Journal of Occupational Therapy）。Crossref のライセンス情報はテキスト・データマイニング用のみで、CC等のオープンライセンスではない | B | RESTRICTED | OW-001 |

## §2 カード

```yaml
- id: OP-001
  domain: OP
  subdomain: 作業療法の定義
  assertion:
    plain_statement_ja: 日本作業療法士協会は、作業療法を、人々の健康と幸福の促進を目的として、医療・保健・福祉・教育・職業の各領域で行われる、作業に焦点を当てた治療・指導・援助と定義している。ここでいう作業は、対象となる人々にとって目的や価値を持つ生活行為を指し、日常生活活動、家事、仕事、趣味、遊び、対人交流、休養などが含まれる。対象は、身体・精神・発達・高齢期の障害や環境への不適応により、日々の作業に困難が生じている、または生じることが予測される人や集団である。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6000
    source: 一般社団法人日本作業療法士協会. 作業療法の定義（2018年5月26日 定時社員総会承認）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：日本作業療法士協会「作業療法の定義」（2018年改定）の定義文と註釈。定義文そのものは写さず、内容を自作の文で記した。2026-12-06 の確認では、協会の現在の公表資料（協会案内2024等）も2018年の定義をそのまま用いており、新しい改訂は確認できなかった。理学療法士及び作業療法士法による法定の定義は OU の回で扱う。
  curriculum:
    kokushi: OT国試R6 専門分野 基礎作業療法学 作業療法の基本
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OP-002
  domain: OP
  subdomain: 理論・モデル
  assertion:
    plain_statement_ja: 人間作業モデル（MOHO）は、人の作業遂行を、意志、習慣化、遂行能力の3つの要素と環境との相互作用の中で説明する、作業療法の代表的な理論モデルである。意志は作業への動機づけや価値づけと選択に、習慣化は役割や日常の習慣の組織化に、遂行能力は作業を行うために必要な心身の能力に関わり、これらが環境の影響を受けながら作業への参加や適応を形作るとされる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6001
    source: 'Taylor RR, Bowyer P, Fisher G (eds). Kielhofner''s Model of Human Occupation: Theory and Application. 6th ed. Wolters Kluwer; 2023'
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（Wolters Kluwer、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：同書のモデル総論（意志・習慣化・遂行能力の3要素と環境の位置づけ）。現行版は第6版（2023、Taylor・Bowyer・Fisher 編、ISBN 9781975175184）で、本カードの出典は第6版とした。ただし3要素と環境の位置づけの内容確認は第5版（2017）に基づくもので、第6版の本文での逐語確認は未実施のため、取り込みの前に確認が要る。分割案が挙げた第4版（2008）は現行版ではない。モデルの初出は Kielhofner & Burke（1980）である。
  curriculum:
    kokushi: OT国試R6 専門分野 基礎作業療法学 作業療法学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OP-003
  domain: OP
  subdomain: 理論・モデル
  assertion:
    plain_statement_ja: 人―環境―作業（PEO）モデルは、作業遂行を人、環境、作業の3つの要素が互いに影響し合う相互作用の結果として捉える枠組みである。3要素の適合（フィット）が高まるほど作業遂行は向上し、適合が低下すると作業遂行は妨げられると説明される。実践では、人、環境、作業のいずれか、または複数に働きかけて適合を高めることが介入の考え方になる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6002
    source: 'Law M, Cooper B, Strong S, Stewart D, Rigby P, Letts L. The Person-Environment-Occupation Model: A transactive approach to occupational performance. Can J Occup Ther. 1996;63(1):9-23'
    doi: '10.1177/000841749606300103'
    pmid: null
    pmcid: null
    url: null
    source_license: SAGE Publishing（Canadian Journal of Occupational Therapy）。Crossref のライセンス情報はテキスト・データマイニング用のみで、CC等のオープンライセンスではない
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：同論文のモデル提示部分（人・環境・作業の相互作用と適合の概念）。書誌と DOI は Crossref で照合した（2026-12-06）。同論文は PubMed 未収載のため PMID は null とした（1999年の同モデルの適用論文は別文献であり、出典にはしていない）。
  curriculum:
    kokushi: OT国試R6 専門分野 基礎作業療法学 作業療法学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OP-004
  domain: OP
  subdomain: 生活行為向上マネジメント
  assertion:
    plain_statement_ja: 生活行為向上マネジメント（MTDLP）は、対象者が大切にし、意味のある生活行為に焦点を当て、聞き取り、アセスメント、プランの立案、実行、モニタリングの過程を専用のシートを用いて進めるマネジメントツールであり、日本作業療法士協会が厚生労働省の老人保健健康増進等事業をもとに開発した。聞き取りでは本人の困りごとや改善したい生活行為を確認し、その実行度と満足度を本人が自己評価する。アセスメントでは、目標とする生活行為を妨げる要因と本人の現状能力（強み）を、ICFの構成要素に沿って分析する。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6003
    source: 西井正樹. 生活行為向上マネジメント（Management Tool for Daily Life Performance）. 保健医療学雑誌. 2016;7(1):17-21
    doi: '10.15563/jalliedhealthsci.7.17'
    pmid: null
    pmcid: null
    url: null
    source_license: 日本保健医療学会（保健医療学雑誌）。Crossref にライセンス情報の登録がなく、CC等のオープンライセンスの表示を確認できなかった
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6004（日本作業療法士協会 編. 生活行為向上マネジメント 改訂第4版（作業療法マニュアル75）. 2022）が現行のマニュアル
  uncertainty: 出典内の位置：同論文の「生活行為向上マネジメントとは」「生活行為向上マネジメントの進め方」の節（開発の経緯、シートの構成、聞き取りでの実行度・満足度の自己評価、ICFに沿ったアセスメント）。協会の手引き（2015、第1版）以外に、MTDLPの枠組みそのものを述べた原著としてこの論文を用いた。シートは6種類あるが、個別のシート名や記入項目は写していない。
  curriculum:
    kokushi: OT国試R6 専門分野 基礎作業療法学 作業療法学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-001
  domain: OE
  subdomain: 作業遂行の評価
  assertion:
    plain_statement_ja: COPM（カナダ作業遂行測定）は、半構造化面接により、対象者自身が重要と考える作業遂行上の問題を特定し、その遂行度と満足度をそれぞれ10点満点で自己評価する、クライエント中心の評価法である。問題はセルフケア、生産活動、レジャーの領域にわたって聞き取り、介入後の再評価で同じ問題について再び評価することで、対象者自身の捉えた変化を測る。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6005
    source: 'Law M, Baptiste S, McColl M, Opzoomer A, Polatajko H, Pollock N. The Canadian Occupational Performance Measure: an outcome measure for occupational therapy. Can J Occup Ther. 1990;57(2):82-87'
    doi: '10.1177/000841749005700207'
    pmid: '10104738'
    pmcid: null
    url: null
    source_license: SAGE Publishing（Canadian Journal of Occupational Therapy）。Crossref のライセンス情報はテキスト・データマイニング用のみで、CC等のオープンライセンスではない
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：同論文の測定法の提示部分（面接の進め方、遂行度と満足度の10段階の自己評価、再評価による変化の測定）。書誌・DOI・PMID は Crossref と PubMed で照合した（2026-12-06）。面接の質問文や記録用紙の項目文は写していない。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法評価学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-002
  domain: OE
  subdomain: ADL評価
  assertion:
    plain_statement_ja: FIM（機能的自立度評価法）は、日常生活活動における介助量を測る評価法で、運動項目13項目と認知項目5項目の計18項目から構成される。各項目は介助の程度に応じて7段階で評価され、合計点は18点から126点の範囲をとり、点が低いほど介助量が多いことを示す。FIMの本籍は作業療法（OE）に置き、理学療法からはこのカードを参照する。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6006
    source: 'Keith RA, Granger CV, Hamilton BB, Sherwin FS. The functional independence measure: a new tool for rehabilitation. Adv Clin Rehabil. 1987;1:6-18'
    doi: null
    pmid: '3503663'
    pmcid: null
    url: null
    source_license: Advances in Clinical Rehabilitation（Springer Publishing）。CC等のオープンライセンスの表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：同論文の評価法の提示部分（18項目の構成と7段階の評価）。書誌・PMID は PubMed で照合した（2026-12-06）。各項目の判定文（項目文）は写さず、項目数と段階の構造だけを記した。7段階の各段階の名称は概念の名前にとどめた。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法評価学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-003
  domain: OE
  subdomain: 評価の枠組み
  assertion:
    plain_statement_ja: 作業療法の評価では、ICF（国際生活機能分類）の枠組みを用いて対象者の生活機能を整理できる。心身機能・身体構造の問題だけでなく、活動の制限や参加の制約、その背景にある環境因子と個人因子を含めて捉えることで、生活行為の困難がどこから生じているかを分析し、目標設定と介入の焦点を決める手がかりになる。ICFそのものの総論は RB の回に本籍を置き、本カードは作業療法の評価での使い方に限る。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6007
    source: 'World Health Organization. International Classification of Functioning, Disability and Health: ICF. World Health Organization; 2001'
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: © World Health Organization 2001（CC等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：ICF（2001）の枠組みの構成（心身機能・身体構造、活動、参加と、背景因子としての環境因子・個人因子）。総論に流れないよう、作業療法の評価での使い方に絞って記した。日本語版は「国際生活機能分類―国際障害分類改訂版―」として2002年に刊行されている（障害者福祉研究会 編、中央法規出版。厚生労働省社会・援護局障害保健福祉部 編の版もある）。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法評価学 背景因子等
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OB-001
  domain: OB
  subdomain: 脳卒中
  assertion:
    plain_statement_ja: 脳卒中後の作業療法は、病期に応じたリハビリテーションの枠組みの中で、日常生活動作（ADL）の訓練と上肢機能への働きかけを中心に介入する。脳卒中治療ガイドラインでは、ADL障害に対して、姿勢保持能力や下肢運動機能の改善を目的とした訓練、さまざまな上肢訓練、在宅リハビリテーションなどが推奨され、上肢機能障害に対しては、ロボットを用いた訓練や運動イメージを用いた訓練などが新たに推奨された。作業療法では、急性期から生活期まで、食事・整容・更衣・排泄・入浴などのADL訓練、上肢の課題指向型の訓練、退院後の生活行為の維持・拡大に向けた支援を、病期に応じて切れ目なく行う。
    condition:
      region: 日本
      対象: 作業療法士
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
  uncertainty: 出典内の位置：脳卒中治療ガイドラインのリハビリテーションの推奨（日常生活動作障害と上肢機能障害の項）。病期に応じたリハビリテーションの枠組み自体（急性期・回復期・生活期へ切れ目なく継続する提供体制）は既存カード NX-017 が同じ出典で扱っており、本カードは作業療法の介入内容に限る。版の確認結果：現行版は2021〔改訂2025〕（第3版、2025年8月30日発行、SRC-4431）で、改訂2025の後に追補が出た形跡は確認できなかった。ただし改訂2025ではリハビリテーションの章が再編されており、推奨文そのものが改訂2025でどう記載されたかは書籍本文が公開されておらず確認できなかった。本カードの推奨の骨格は2021年版の記載と公式解説に基づくため、取り込みの前に改訂2025の本文での照合が要る。脳卒中の病型・急性期治療そのものは医学カードを参照。
  curriculum:
    kokushi: OT国試R6 専門分野 Ⅳ 作業療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OB-002
  domain: OB
  subdomain: 拘束誘導性運動療法
  assertion:
    plain_statement_ja: 拘束誘導性運動療法（CIMT）は、非麻痺側の手にミットなどの拘束を加えて使用を制限しながら、麻痺側上肢の反復的な課題練習とシェイピング（段階的な課題設定とフィードバック）を行う治療法である。発症後3〜9か月で、手関節・手指の自動運動が残っている初発脳卒中患者222人を対象とした多施設共同の無作為化比較試験（EXCITE試験）では、2週間のCIMTプログラムにより、麻痺側上肢の運動機能（Wolf Motor Function Test）と、日常生活における麻痺側上肢の使用量・使用の質（Motor Activity Log）が通常ケアより大きく改善し、その効果は少なくとも1年間持続した。
    condition:
      region: 日本
      対象: 作業療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6020
    source: 'Wolf SL, Winstein CJ, Miller JP, et al. Effect of constraint-induced movement therapy on upper extremity function 3 to 9 months after stroke: the EXCITE randomized clinical trial. JAMA. 2006;296(17):2095-2104'
    doi: 10.1001/jama.296.17.2095
    pmid: '17077374'
    pmcid: null
    url: null
    source_license: 出版社（American Medical Association）の標準的な利用条件（Crossref にライセンス登録なし。オープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: "出典内の位置：抄録の CONTEXT、DESIGN AND SETTING、INTERVENTIONS、RESULTS、CONCLUSION。数値：Wolf Motor Function Test の遂行時間は CIMT 群で平均19.3秒から9.3秒へ（52%短縮）、対照群で24.0秒から17.7秒へ（26%短縮）で、群間差34%（95%信頼区間12〜51%）。Motor Activity Log の使用量は0〜5点で1.21から2.13へ（対照群1.15から1.65）、使用の質は1.26から2.23へ（対照群1.18から1.66）。対象は初発脳卒中で、主に脳梗塞。適格基準の細部（手関節・手指の自動伸展の程度）は抄録に明記がなく、本文の記載による確認が要る。拘束の方法は、覚醒時間の大部分で健側手にミットを装着する原法に基づく。"
  curriculum:
    kokushi: OT国試R6 専門分野 Ⅳ 作業療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ON-001
  domain: 'ON'
  subdomain: 半側空間無視の評価
  assertion:
    plain_statement_ja: Catherine Bergego Scale（CBS）は、半側空間無視を日常生活の行動から評価する尺度で、整容・更衣・食事・移動など10項目の日常生活場面における無視行動を観察して評価し、あわせて病態失認の程度も評価できる。右半球脳卒中患者83人を対象とした検証研究では、CBSによる行動評価は従来の机上の紙筆検査よりも無視の検出感度が高く、10項目が単一の構成概念を測る信頼性・妥当性のある尺度であることが示された。
    condition:
      region: 日本
      対象: 作業療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6021
    source: 'Azouvi P, Olivier S, de Montety G, et al. Behavioral assessment of unilateral neglect: study of the psychometric properties of the Catherine Bergego Scale. Arch Phys Med Rehabil. 2003;84(1):51-57'
    doi: 10.1053/apmr.2003.50062
    pmid: '12589620'
    pmcid: null
    url: null
    source_license: 出版社（Elsevier）の標準的な利用条件（Crossref のライセンス情報はテキスト・データマイニング用のみ）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録の OBJECTIVE、PARTICIPANTS、MAIN OUTCOME MEASURES、RESULTS、CONCLUSION。感度の比較対象は3種類の従来検査で、行動評価はそれらと有意に相関しつつ、より感度が高いとされた。因子分析では単一因子が分散の65.8%を説明し、Rasch分析でも10項目が単一の能力連続体を定義することが示された。各項目の評定文（項目文）は本カードに転記していない。半側空間無視そのものの病態・診断は医学カードを参照。
  curriculum:
    kokushi: OT国試R6 専門分野 Ⅳ 作業療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ON-002
  domain: 'ON'
  subdomain: 半側空間無視の治療
  assertion:
    plain_statement_ja: プリズム順応は、視野を右方へ偏倚させるプリズム眼鏡を装着して到達運動を繰り返すことで、左半側空間無視の症状の改善を図るボトムアップ型の介入である。右半球脳卒中後の左半側空間無視の患者を対象とした原著研究では、プリズムへの順応の後に、身体正中位の指示や古典的な神経心理学的検査の成績が改善し、その効果はプリズムを外した後も少なくとも2時間持続した。
    condition:
      region: 日本
      対象: 作業療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6022
    source: Rossetti Y, Rode G, Pisella L, et al. Prism adaptation to a rightward optical deviation rehabilitates left hemispatial neglect. Nature. 1998;395(6698):166-169
    doi: 10.1038/25988
    pmid: '9744273'
    pmcid: null
    url: null
    source_license: 出版社（Springer Nature）の標準的な利用条件（Crossref のライセンス情報はテキスト・データマイニング用のみ）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録全体。対象者数や対照条件の細部は抄録に記載がなく、本文による確認が要る小規模な原著研究である。示された効果はプリズム除去後少なくとも2時間の持続までで、長期的な効果や日常生活動作への効果はこの原著では示されていない。半側空間無視そのものの病態・診断は医学カードを参照。
  curriculum:
    kokushi: OT国試R6 専門分野 Ⅳ 作業療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ON-003
  domain: 'ON'
  subdomain: 認知リハビリテーション
  assertion:
    plain_statement_ja: 認知リハビリテーションについては、外傷性脳損傷と脳卒中を対象とした系統的レビュー（2009年から2014年に公表された文献121編を精査）に基づき、29件の推奨（実践標準9件、実践指針9件、実施選択肢11件）が示されている。実践標準（Practice Standard）とされた介入には、右半球損傷後の無視に対する視覚走査訓練、軽度の記憶障害に対する代償戦略の訓練、遂行機能障害に対するメタ認知方略訓練、外傷性脳損傷・脳卒中後の注意障害への介入などが含まれる。
    condition:
      region: 日本
      対象: 作業療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6023
    source: 'Cicerone KD, Goldin Y, Ganci K, et al. Evidence-based cognitive rehabilitation: systematic review of the literature from 2009 through 2014. Arch Phys Med Rehabil. 2019;100(8):1515-1533'
    doi: 10.1016/j.apmr.2019.02.011
    pmid: '30926291'
    pmcid: null
    url: null
    source_license: 出版社（Elsevier）の標準的な利用条件（Crossref のライセンス情報はテキスト・データマイニング用のみ）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録の OBJECTIVES、DATA SYNTHESIS、CONCLUSIONS。精査対象121編の内訳は、クラスI 41編、クラスIa 3編、クラスII 14編、クラスIII 63編で、推奨は Cognitive Rehabilitation Task Force の合意により、エビデンスの強さに応じて実践標準・実践指針・実施選択肢に分けて示された。実践標準には上記のほか、左半球損傷後の言語障害、外傷性脳損傷後の社会的コミュニケーション障害、包括的・全体的な神経心理学的リハビリテーションが含まれる。本レビューの対象は外傷性脳損傷と脳卒中に限られ、小児は対象外である。高次脳機能障害そのものの病態・診断は医学カードを参照。
  curriculum:
    kokushi: OT国試R6 専門分野 Ⅳ 作業療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ON-004
  domain: 'ON'
  subdomain: パーキンソン病
  assertion:
    plain_statement_ja: パーキンソン病の作業療法では、病期に応じて、書字・更衣・食事などの生活行為への支援を行う。パーキンソン病診療ガイドライン2018では、作業療法は主に上肢の機能訓練などのADLの訓練を行うものと位置づけられている。支援の工夫として、すくみなどの症状に対する外的キューイングの活用や、転倒予防のための環境調整も作業療法の役割に含まれる。病態・診断・薬物治療は医学カードを参照する。
    condition:
      region: 日本
      対象: 作業療法士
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
    corroboration: SRC-6024（一般社団法人日本作業療法士協会 学術部 編『作業療法ガイドライン パーキンソン病』2022）：作業療法は、パーキンソン病患者の運動機能、ADL、作業能力、健康関連QOLの改善に有効であり、行うよう強く勧められる（推奨グレードA）。パーキンソン病診療ガイドライン2018における作業療法の位置づけ（主に上肢の機能訓練などのADLの訓練を行う）も同ガイドラインが引用している。
  uncertainty: 出典内の位置：パーキンソン病診療ガイドライン2018のリハビリテーションに関する記載。作業療法の位置づけの文言は、裏づけ資料（SRC-6024）の引用で確認したもので、本ガイドライン本文の逐語照合は未実施。版の確認：2026-12-06 の時点で新しい版は確認できず、Minds でも最新版として2018年版が掲載されており、2018年版が現行（PT の NP-003 の確認と同じ）。理学療法の介入は PT の NP-003 を参照し、本カードは作業療法の介入に限る。
  curriculum:
    kokushi: OT国試R6 専門分野 Ⅳ 作業療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OM-001
  domain: OM
  subdomain: 精神科作業療法の施設基準
  assertion:
    plain_statement_ja: 精神科作業療法は、診療報酬の特掲診療料として位置づけられ、算定には施設基準の届出が必要である。施設基準では、専従の作業療法士を最低1人配置すること、患者数は作業療法士1人に対して1日50人を標準とすること、専用の施設の広さは作業療法士1人に対して内法による測定で50平方メートルを基準とすること、対象患者の状態と当該療法の目的に応じた専用の器械・器具を備えることが定められている。実施に用いる代表的な活動として、創作活動、日常生活活動、通信・コミュニケーション・表現活動、各種余暇・身体活動、職業関連活動が挙げられている。施設基準の前提として、精神科病院又は精神病棟を有する一般病院において、入院基本料等を算定する入院医療を行っていることが求められる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6040
    source: 厚生労働省保険局医療課長. 特掲診療料の施設基準等及びその届出に関する手続きの取扱いについて（令和8年3月5日 保医発0305第8号）
    doi: null
    pmid: null
    pmcid: null
    url: https://kouseikyoku.mhlw.go.jp/kyushu/000476242.pdf
    source_license: 厚生労働省の公表文書（通知）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：別添1 第48の2「精神科作業療法」の1（精神科作業療法に関する施設基準）。数値（作業療法士1人に対して患者1日50人を標準、専用施設50平方メートル（内法）を基準）は、令和8年度診療報酬改定後の現行通知（令和8年3月5日保医発0305第8号、令和8年6月1日適用）の本文で確認した（2026-12-06）。施設基準そのものは特掲診療料の施設基準等（平成20年厚生労働省告示第63号）に定められ、本通知はその取扱いを示すものである。医科点数表における算定要件（対象患者、実施時間等）は本カードでは扱っていない。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法管理学 法規・関連制度
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OM-002
  domain: OM
  subdomain: 就労支援（IPS）
  assertion:
    plain_statement_ja: IPS（Individual Placement and Support）は、精神保健領域における根拠に基づく就労支援モデルであり、米国SAMHSAがツールキットとして公表している。IPSは8つの原則で定義される。働きたいという本人の選択に基づいて対象を決め希望する人を除外しないこと、一般就労（競争的雇用）を目標とすること、就労支援サービスを精神保健サービスと統合すること、本人の希望に注意を払うこと、給付に関する個別の計画づくりを行うこと、本人が働きたいと表明したら速やかに求職を始めること、雇用主との関係を築くこと、個別的で長期的な就労支援を行うことである。ツールキットは2009年の就労支援（Supported Employment）ツールキットの大幅な改訂版で、研修ガイドや忠実度（フィデリティ）尺度など20の文書から構成される。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6041
    source: Substance Abuse and Mental Health Services Administration (SAMHSA). Individual Placement and Support (IPS) – An Evidence-Based Supported Employment Model Toolkit. Publication No. PEP25-01-002. 2025
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: パブリックドメイン（SAMHSA：本文書に掲載される全ての資料はパブリックドメインであり、許諾なく複製できると明記されている）
    legal_basis: B
    source_class: GOV_US
    corroboration: null
  uncertainty: 出典内の位置：ツールキット（Publication No. PEP25-01-002、2025年公表）の序文（2009年版からの改訂であること、20文書の構成）と、利用者・家族向け文書における8原則の要約で確認した。本文書には「All material appearing in this publication is in the public domain」と明記され、第三者の著作物を許諾なく含む旨の表示は確認できなかった。IPSは米国の制度を前提としたモデルであり、日本の障害福祉サービス（就労移行支援等）との対応関係は本カードでは扱っていない。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OM-003
  domain: OM
  subdomain: 認知リメディエーション
  assertion:
    plain_statement_ja: 統合失調症に対する認知リメディエーション（認知機能改善療法）について、40研究・2,104人を対象としたメタ解析では、全般的な認知機能と機能的アウトカムに持続的な効果が示された。症状への効果は小さく、追跡評価の時点では消失していた。認知リメディエーションを他の精神科リハビリテーションと併用した場合に、機能面の効果が有意に大きかった。対象となった研究は、参加者の70%以上が統合失調症と診断され、標準治療を受けていたものである。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6042
    source: 'Wykes T, Huddy V, Cellard C, McGurk SR, Czobor P. A meta-analysis of cognitive remediation for schizophrenia: methodology and effect sizes. Am J Psychiatry. 2011;168(5):472-485'
    doi: 10.1176/appi.ajp.2010.10060855
    pmid: '21406461'
    pmcid: null
    url: null
    source_license: American Journal of Psychiatry（American Psychiatric Association Publishing、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録（メタ解析。文献検索は2009年6月まで）。効果量の具体的な数値は抄録の記載範囲を超えるため主張には含めていない。ライセンスは Crossref の登録情報（CC等のオープンライセンスの登録なし）と論文のページで確認した（2026-12-06）。統合失調症の病態・薬物治療は医学カードを参照し、本カードは作業療法の介入としての認知リメディエーションの位置づけに限る。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OM-004
  domain: OM
  subdomain: リカバリー
  assertion:
    plain_statement_ja: 米国SAMHSAは、精神障害および物質使用障害からのリカバリーを、個人が健康とウェルネスを改善し、自ら方向づけた生活を送り、潜在能力を最大限に発揮しようと努める変化の過程と定義している。リカバリーを支える次元として、健康、住まい、目的、コミュニティの4つが挙げられ、指針となる原則として、希望、本人が主導すること、多様な経路があること、包括的であること、ピアサポート、関係性、文化、トラウマへの対応、強みと責任、尊重の10項目が示されている。リカバリー志向の実践では、症状の消失そのものではなく、本人が希望を持ち、意味のある活動や役割を通じて地域生活を取り戻していく過程を支援の中心に置く。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6045
    source: "Substance Abuse and Mental Health Services Administration (SAMHSA). SAMHSA's Working Definition of Recovery: 10 Guiding Principles of Recovery. Publication No. PEP12-RECDEF. 2012"
    doi: null
    pmid: null
    pmcid: null
    url: https://store.samhsa.gov/sites/default/files/d7/priv/pep12-recdef.pdf
    source_license: パブリックドメイン（SAMHSA の公表物は原則としてパブリックドメインとされる）
    legal_basis: B
    source_class: GOV_US
    corroboration: null
  uncertainty: "出典内の位置：SAMHSA「SAMHSA's Working Definition of Recovery: 10 Guiding Principles of Recovery」（Publication No. PEP12-RECDEF、2012年）の定義、4つの次元、10の指針原則の記載で確認した（2026-12-06）。定義文は翻訳ではなく趣旨を自分の言葉で要約した。日本の精神障害者施策（地域移行支援等）の枠組みとの関係は本カードでは扱っていない。"
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OL-001
  domain: OL
  subdomain: BPSDへの非薬物療法
  assertion:
    plain_statement_ja: 認知症の行動・心理症状（BPSD）への対応では、まず背景にある要因（身体の状態、生活環境、介護者との関わりなど）を評価し、薬物療法に先立って非薬物療法を優先する。本人の残存能力や興味を活かした活動の提供や生活環境の調整は、作業療法が担う非薬物療法の中心であり、薬物療法は非薬物療法で効果が不十分な場合などに検討される。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6043
    source: 日本神経学会（監修）, 「認知症疾患診療ガイドライン」作成委員会（編）. 認知症疾患診療ガイドライン2026. 医学書院; 2026
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-1653（認知症疾患診療ガイドライン2017）でも、BPSDへの対応として非薬物療法を優先する方向性が示されている
  uncertainty: 版の確認結果：依頼文の指定は2017年版だったが、2026年5月に『認知症疾患診療ガイドライン2026』（日本神経学会監修、医学書院、B5判440頁）が刊行されているため、現行版として2026年版を主出典とした。BPSDを背景要因から評価し非薬物療法・生活支援を重視する方向性は、2017年版の記載と2026年版に関する公開資料で確認したが、2026年版の書籍本文における推奨文の逐語的な確認は未了である（未解決事項にも記載）。認知症の診断・薬物治療そのものは医学カードを参照し、本カードは作業療法の非薬物的介入に限る。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OL-002
  domain: OL
  subdomain: 在宅認知症者への介入（COPE）
  assertion:
    plain_statement_ja: COPE（Care of Persons with Dementia in their Environments）は、在宅で暮らす認知症の人と家族介護者を対象とする非薬物介入であり、環境からの要求水準を本人の能力に合わせ直すことを狙う。無作為化比較試験（237組を割付、米国で実施）では、専門職が4か月間に最大12回の自宅訪問・電話連絡で本人の能力と困難を評価し、家族に住まいの安全対策、課題の単純化、ストレス軽減の方法を指導した。4か月時点で、介入群は対照群と比べて本人の機能的依存が少なく、手段的日常生活活動における依存の軽減と活動への関わり（エンゲージメント）の改善が示され、介護者のウェルビーイングも改善した。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6044
    source: 'Gitlin LN, Winter L, Dennis MP, Hodgson N, Hauck WW. A biobehavioral home-based intervention and the well-being of patients with dementia and their caregivers: the COPE randomized trial. JAMA. 2010;304(9):983-991'
    doi: 10.1001/jama.2010.1253
    pmid: '20810376'
    pmcid: null
    url: null
    source_license: JAMA（American Medical Association、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録（2群無作為化比較試験。2006年3月〜2008年6月にペンシルベニア州で登録、主要評価は4か月時点）。介入の実施者は抄録では health professionals とされ、作業療法士を含む実施体制の詳細は論文本文での確認が要る（未解決事項にも記載）。ライセンスは Crossref の登録情報（CC等のオープンライセンスの登録なし）で確認した（2026-12-06）。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 背景因子等
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OL-003
  domain: OL
  subdomain: 介護予防と短期集中予防サービス
  assertion:
    plain_statement_ja: 介護予防マニュアル第4版は、介護予防を、要介護状態の発生をできる限り防ぎ、要介護状態にあってもその悪化をできる限り防ぎ、さらには軽減を目指すことと定義し、単に心身機能の改善だけを目指すのではなく、心身機能の改善や環境調整などを通じて日常生活の活動性を高め、家庭や社会への参加を促し、生活の質（QOL）の向上を目指すものとしている。第4版は短期集中予防サービス（サービスC）を中心に据えた構成であり、通所型サービスCでは、本人の「したい・できるようになりたい」という生活行為の課題に沿って、最低週1回の支援を3〜6か月程度の短期間に集中して行い、運動器の機能向上プログラムやADL・IADLの動作練習プログラム等を組み合わせ、終了後は地域の通いの場などの社会参加の場につなげる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5834
    source: 厚生労働省. 介護予防マニュアル第4版. 令和4年3月
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/12300000/001238550.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：序章「介護予防マニュアルについて」（介護予防の定義と介護予防が目指すもの、第4版が短期集中予防サービス（サービスC）を中心に据えたこと、通所型サービスCの実施イメージとして最低週1回の支援・3〜6か月程度の短期集中とプログラム例）。介護予防の定義の趣旨は看護の AG-004 と同じ出典に基づくが、本カードは短期集中予防サービスの実施の枠組みに焦点を置いたものである。各領域別プログラムの具体的な実施方法は本カードでは扱っていない。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 保健、予防
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-001
  domain: OD
  subdomain: 感覚統合療法
  assertion:
    plain_statement_ja: 感覚統合療法の原則に基づくマニュアル化された作業療法について、4〜8歳の自閉スペクトラム症の子どもを対象とした無作為化比較試験で効果が検討されている。介入群（17名）は週3回・10週間、計30セッションの作業療法を受け、通常ケアの対照群（15名）に比べて、個別に設定した目標の達成度（Goal Attainment Scaling）が有意に高く、セルフケアと社会化の場面で保護者が手を貸す量（介助量）も少なかった。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6060
    source: 'Schaaf RC, Benevides T, Mailloux Z, et al. An intervention for sensory difficulties in children with autism: a randomized trial. J Autism Dev Disord. 2014;44(7):1493-1506'
    doi: '10.1007/s10803-013-1983-8'
    pmid: '24214165'
    pmcid: PMC4057638
    url: null
    source_license: CC BY 2.0
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: 出典内の位置：抄録（方法と結果）。対象は感覚の問題をもつ4〜8歳の自閉スペクトラム症の子どもで、診断は標準的な評価で確認されている。効果量は抄録の値（目標達成度 d=1.2、セルフケアの介助量 d=0.9、社会化 d=0.7）。ライセンスは Crossref の登録情報で CC BY 2.0 を確認した（2026-12-06）。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-002
  domain: OD
  subdomain: 認知指向型アプローチ（CO-OP）
  assertion:
    plain_statement_ja: CO-OP（Cognitive Orientation to daily Occupational Performance）は、発達性協調運動障害などの子どもが自分で選んだ作業課題を対象とする、課題指向型の認知アプローチである。課題に共通する問題解決の枠組み（Goal-Plan-Do-Check：目標を立てる、計画する、実行する、点検する）と、課題ごとに子ども自身が見つける方略（課題固有の方略）を組み合わせ、治療者は答えを教えるのではなく、発見を導く関わり（guided discovery）で子どもの方略の獲得を支援する。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6061
    source: Polatajko HJ, Mandich AD, et al. Cognitive Orientation to Daily Occupational Performance (CO-OP). Physical & Occupational Therapy in Pediatrics. 2001;20(2):69-123（連作3編）
    doi: '10.1300/j006v20n02_07'
    pmid: null
    pmcid: null
    url: null
    source_license: ライセンス表示を確認できず（Crossref にオープンライセンスの登録なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：連作3編のうち、枠組みと進め方は Part III（プロトコルの概略、pp.107-123、Polatajko HJ, Mandich AD, Missiuna C, et al.）に基づく。Part I（pp.69-81、Missiuna C, Mandich AD, Polatajko HJ, Malloy-Miller T）は理論的基盤、Part II（pp.83-106、Polatajko HJ, Mandich AD, Miller LT, Macnab JJ）は根拠の整理を扱う。出典表の DOI は Part III のものを記した。書誌は Crossref で3編とも確認した（2026-12-06）。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-003
  domain: OD
  subdomain: 脳性麻痺の介入エビデンス
  assertion:
    plain_statement_ja: 脳性麻痺児への介入の裏づけは、系統的レビューを集めた系統的レビュー（対象は64の介入、131のアウトカム）で整理されている。効果の裏づけの強さは信号の色で示され、実施が支持される介入（グリーンライト）は全体の16%で、両手使用訓練、拘束誘導性運動療法（CIMT）、文脈焦点型アプローチ、目標指向型訓練、ボツリヌス療法後の作業療法、家庭プログラムなどが含まれる。効果がないとされた介入（レッドライト）は全体の6%で、代替手段があるため中止すべきとされる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6062
    source: 'Novak I, McIntyre S, Morgan C, et al. A systematic review of interventions for children with cerebral palsy: state of the evidence. Dev Med Child Neurol. 2013;55(10):885-910'
    doi: '10.1111/dmcn.12246'
    pmid: '23962350'
    pmcid: null
    url: null
    source_license: 出版社（Wiley）の利用条件（Crossref のライセンス情報による。オープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録（方法、結果、解釈）。数値は抄録の値（166編のレビュー論文から64介入・131アウトカムを整理し、グリーンライト16%、レッドライト6%）。グリーンライトとされた介入は抄録に列挙された15介入のうち、作業療法に関わるものを挙げた。疾患の病態そのものは医学カードを参照する。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-004
  domain: OD
  subdomain: 学校における支援
  assertion:
    plain_statement_ja: 学校における作業療法士は、外部専門家として教員への助言等を行う立場で関わる。文部科学省の手引では、障害のある子供の就学先の決定や教育支援の検討にあたって、本人・保護者の意見に加え、教育学、医学、心理学等の専門的見地からの意見を踏まえて総合的に判断することとされる。また、学校には医師や理学療法士、作業療法士、言語聴覚士などの外部専門家を配置し、専門的見地から教員に助言等を行う仕組みが進められている。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6063
    source: 文部科学省. 障害のある子供の教育支援の手引～子供たち一人一人の教育的ニーズを踏まえた学びの充実に向けて～. 令和3年6月
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mext.go.jp/a_menu/shotou/tokubetu/1321539.htm
    source_license: 政府標準利用規約（文部科学省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：手引の通知文（令和3年6月30日付け3文科初第608号）における就学先決定の考え方と、外部専門家配置に関する文部科学省の公表資料。分割案の候補文にあった具体的な助言内容（学習環境や活動内容の調整、道具の工夫）は、手引の本文での逐語的な確認ができなかったため、本カードは制度上の位置づけの範囲で記述した。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 背景因子等
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OI-001
  domain: OI
  subdomain: IADL評価
  assertion:
    plain_statement_ja: Lawton の IADL 尺度は、地域で生活する高齢者の手段的日常生活活動を評価する尺度で、電話の使用、買い物、食事の準備、家事、洗濯、移動、服薬管理、金銭管理の8つの領域からなる。これらは食事や更衣などの基本的な日常生活活動よりも複雑で、地域での独立した生活を営むために必要とされる活動を捉えるために設けられた。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6064
    source: 'Lawton MP, Brody EM. Assessment of older people: self-maintaining and instrumental activities of daily living. Gerontologist. 1969;9(3):179-186'
    doi: '10.1093/geront/9.3_Part_1.179'
    pmid: '5349366'
    pmcid: null
    url: null
    source_license: ライセンス表示を確認できず（Crossref にライセンス登録なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：原著論文で提示された尺度の構成。領域は概念の名前のみを記し、各領域の判定文は写していない。書誌（誌名、巻号、ページ、DOI、PMID）は Crossref と PubMed で確認した（2026-12-06）。採点の細部（合計点の扱い等）は原著本文の確認ができなかったため、本カードでは扱わない。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法評価学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OI-002
  domain: OI
  subdomain: 生活機能評価
  assertion:
    plain_statement_ja: 老研式活動能力指標は、地域で生活する高齢者について、食事や入浴などの基本的な日常生活活動よりも高い水準の活動能力を、日本の生活実態に即して測るために開発された尺度である。手段的自立（5項目）、知的能動性（4項目）、社会的役割（4項目）の3つの下位尺度、全13項目からなり、各項目を「できる」に1点、「できない」に0点を与えて合計する（13点満点）。下位尺度ごとの得点も算出できる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6065
    source: 古谷野亘、柴田博、中里克治、芳賀博、須山靖男. 地域老人における活動能力の測定―老研式活動能力指標の開発. 日本公衆衛生雑誌. 1987;34(3):109-114
    doi: null
    pmid: null
    pmcid: null
    url: https://cir.nii.ac.jp/crid/1050303033781379200
    source_license: ライセンス表示を確認できず
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：原著論文の本文（尺度の構成、下位尺度と項目数、採点方法）。項目の質問文は写していない。標準化の調査は1985年に東京都小金井市に居住する65歳以上の全数を対象に行われ、尺度全体の信頼性係数（α）は0.913だった。書誌は国立国会図書館サーチと CiNii Research で確認した（2026-12-06）。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法評価学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OI-003
  domain: OI
  subdomain: 自動車運転再開支援
  assertion:
    plain_statement_ja: 脳卒中などによる高次脳機能障害が疑われる人の自動車運転再開支援は、作業療法の実践領域の一つである。医療機関では、作業療法士が神経心理学的検査（知能・記憶、注意、視空間認知、遂行機能など）とドライビングシミュレーターによる評価を組み合わせて実施し、結果を総合して医師に報告する。評価から予測される運転の特性やリスクに基づく助言やリハビリテーション指導も行い、運転再開後の状況の聴取とフォローまでが支援に含まれる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6066
    source: 栗山真弓、清水賢二、田後裕之. リハビリテーション部における自動車運転再開支援の取り組み ～追跡調査を踏まえて～. 岡本医学雑誌. 2024;2:2024-002
    doi: '10.57543/omj.2024-002'
    pmid: null
    pmcid: null
    url: https://www.jstage.jst.go.jp/article/omj/2/0/2_2024-002/_html/-char/en
    source_license: ライセンス表示を確認できず（J-STAGE 掲載誌）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録と本文（単一施設の実践報告と追跡調査）。評価項目の内訳と医師への報告、再開後のフォローの記述に基づく。この報告は評価の合否の数値基準を示すものではなく、本カードも支援の役割と範囲に限る（数値基準は書かない）。神経心理学的検査の適応と判断には、日本高次脳機能学会のフローチャートが同報告で参照されている。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OI-004
  domain: OI
  subdomain: 就労支援
  assertion:
    plain_statement_ja: 就労移行支援は、障害者総合支援法に基づく障害福祉サービスの一つで、通常の事業所に雇用されることが可能と見込まれる障害のある人を対象とする。事業所では、生産活動や職場体験等の活動の機会の提供をはじめとする、就労に必要な知識と能力の向上のための訓練、求職活動に関する支援、その人の適性に応じた職場の開拓、就職後における職場への定着のために必要な相談などの支援を行う。標準利用期間は2年で、必要性が認められた場合に限り、最大で1年間更新できる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6067
    source: 厚生労働省. 障害者総合支援法における就労系障害福祉サービス（就労移行支援事業の事業概要）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/11704000/000851952.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：資料の「就労移行支援事業」の事業概要と対象者の欄（対象には、企業等への就労を希望する者、特別支援学校を卒業して就職活動を行う者などが挙げられる）。就労継続支援A型・B型、就労定着支援は別のサービスであり、本カードは就労移行支援の仕組みに限る。
  curriculum:
    kokushi: OT国試R6 専門分野 地域作業療法学 関連法規、制度
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OW-001
  domain: OW
  subdomain: スプリント
  assertion:
    plain_statement_ja: 上肢のスプリント（装具）は、対象者の手や上肢に合わせて個別に作製・調整される装具で、痛みの軽減、関節や腱の安定化、損傷した組織の保護と治癒の促進、変形の予防・矯正、失われた機能の代償や作業遂行の補助・向上といった目的に応じて使い分けられる。スプリントによる介入は装具を作ること自体が目的ではなく、本人の作業（生活行為）の遂行を可能にすることが目的であり、快適さ、外観、使い勝手のよさといった本人の受け入れやすさに配慮し、作製後も適合と使用状況を確認して必要に応じて修正する（フォローアップ）ことが重要とされる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6083
    source: "McKee P, Rivard A. Orthoses as enablers of occupation: client-centred splinting for better outcomes. Can J Occup Ther. 2004;71(5):306-314"
    doi: 10.1177/000841740407100510
    pmid: '15633881'
    pmcid: null
    url: null
    source_license: SAGE Publishing（Canadian Journal of Occupational Therapy）。Crossref のライセンス情報はテキスト・データマイニング用のみで、CC等のオープンライセンスではない
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：同論文の抄録（装具介入は作業遂行を可能にする手段であり、クライエント中心であること、快適さ・外観・利便性・「少ないほうがよい」こと・フォローアップが必須の考慮事項とされる）と、著者らによる装具の定義（痛みの軽減、関節・腱の安定化、再損傷の予防を含む組織の保護と治癒の促進、変形の予防・矯正、作業遂行の補助・向上を目的とする）。依頼文 §1-2 に基づき、日本作業療法士協会の作業療法マニュアル以外の一次資料としてこの原著論文を用いた。疾患別の個別の処方（どの疾患にどのスプリントか）は本カードでは扱わない（分割案でも第2陣の扱い）。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 義肢、装具、支援機器、自助具等
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OW-002
  domain: OW
  subdomain: 車椅子座位の褥瘡予防
  assertion:
    plain_statement_ja: 車椅子に座って過ごす人の褥瘡予防では、臥位での体圧分散（体圧分散マットレスの使用と体位変換）とは別に、座位での体圧分散が課題になる。日本褥瘡学会の褥瘡予防・管理ガイドライン第5版（2022）では、リハビリテーションの領域に、車椅子利用者に対する褥瘡の発生予防に車椅子用クッションが有用かを問う臨床課題（CQ6）と、褥瘡の治癒促進に車椅子用クッションが有用かを問う臨床課題（CQ7）が設定され、それぞれに推奨が示されている。車椅子用クッションは、座位の体圧分散用具として、発生予防と治癒促進の両面から位置づけられる。
    condition:
      region: 日本
      対象: 作業療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5818
    source: 日本褥瘡学会（編）. 褥瘡予防・管理ガイドライン 第5版. 照林社. 2022年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: ライセンス表示を確認できず
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：Part2 クリニカルクエスチョン（CQ）と推奨のリハビリテーション領域（CQ6・CQ7）。本書は有料書籍（ISBN 978-4-7965-2553-4）のため、CQ の文言と目次構成は出版社の公開情報で確認し、推奨文そのものの逐語照合は行っていない（看護の AD-001 と同じ扱い）。AD-001 は臥位の体位変換と体圧分散マットレスを扱う看護のカードであり、本カードは依頼文 §3 の本籍の決定により、車椅子・クッション・座位の除圧に限って OW に置く。座位の除圧動作の間隔などの具体的な数値は、本カードでは扱わない。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 義肢、装具、支援機器、自助具等
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OW-003
  domain: OW
  subdomain: 福祉用具貸与
  assertion:
    plain_statement_ja: 介護保険の福祉用具貸与で給付の対象となる福祉用具の種目は、厚生労働大臣が定める告示により13種目が定められている（車いす、車いす付属品、特殊寝台、特殊寝台付属品、床ずれ防止用具、体位変換器、手すり、スロープ、歩行器、歩行補助つえ、認知症老人徘徊感知機器、移動用リフト（つり具の部分を除く）、自動排泄処理装置）。種目ごとに対象となる範囲が限定されており、たとえば手すりとスロープは取付けに際し工事を伴わないものに限られる。用具の選定は、利用者の身体の状況や生活環境、医師や専門職の意見を踏まえて行われる。令和6年4月からは、固定用スロープ、歩行器（歩行車を除く）、単点杖（松葉づえを除く）、多点杖について、貸与と特定福祉用具販売（購入）のいずれかを利用者が選べる選択制が導入されている。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6081
    source: 厚生労働省. 厚生労働大臣が定める福祉用具貸与及び介護予防福祉用具貸与に係る福祉用具の種目（平成11年3月31日 厚生省告示第93号）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=82999420&dataType=0&pageNo=1
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5803（介護保険法。福祉用具貸与の定義は第8条第12項、介護予防福祉用具貸与は第8条の2第10項）および SRC-6082（厚生労働省ホームページ「福祉用具・住宅改修」。給付対象種目の一覧と、令和6年4月からの貸与と販売の選択制）による
  uncertainty: 出典内の位置：告示第93号の種目の一覧（全13種目）と各種目の範囲の限定。13種目は2026-12-06 に厚生労働省ホームページ掲載の現行本文で数えた。選択制の対象（固定用スロープ、歩行器（歩行車を除く）、単点杖（松葉づえを除く）、多点杖）と選定の進め方は、厚生労働省ホームページ「福祉用具・住宅改修」の記載で確認した。要支援・要介護1では手すり、スロープ、歩行器、歩行補助つえ以外の種目が原則として給付の対象外になる扱いは、同ページに記されているが本カードの主張には含めていない。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 義肢、装具、支援機器、自助具等
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OU-001
  domain: OU
  subdomain: 地域包括ケアと作業療法士
  assertion:
    plain_statement_ja: 地域包括ケアシステムの推進に関わる介護予防・日常生活支援総合事業のうち、一般介護予防事業の一つである地域リハビリテーション活動支援事業では、リハビリテーションに関する専門的知見を有する者が、地域包括支援センターと連携しながら、通所、訪問、地域ケア会議、サービス担当者会議、住民運営の通いの場などの介護予防の取組を総合的に支援することとされている。支援の内容には、住民への介護予防に関する技術的助言、介護職員等への技術的助言、地域ケア会議やサービス担当者会議におけるケアマネジメント支援が挙げられる。実施担当者としては、心身機能、活動、参加のそれぞれの要素にバランスよくアプローチできる能力を有する者とされ、その例として理学療法士、作業療法士、言語聴覚士が想定されている（職種を限定するものではない）。
    condition:
      region: 日本
      対象: 作業療法士
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6080
    source: 厚生労働省. 地域支援事業の実施について（平成18年6月9日 老発第0609001号 厚生労働省老健局長通知）別紙 地域支援事業実施要綱
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=00tb6317&dataType=1
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: 地域包括ケアシステムそのものの定義と枠組みは、看護の HC-001（SRC-5860、厚生労働省ホームページ「地域包括ケアシステム」）を参照する。本カードは、依頼文 §3 の扱いに従い、作業療法士を含むリハビリテーション専門職の関わり方の部分だけを新規に記した
  uncertainty: 出典内の位置：地域支援事業実施要綱の別記1（介護予防・日常生活支援総合事業）の一般介護予防事業「地域リハビリテーション活動支援事業」の事業内容と実施担当者の項。2026-12-06 に厚生労働省ホームページ掲載の現行版で確認した。同事業は市町村が実施する事業であり、作業療法士の関わり方は市町村の実施方法により異なる。
  curriculum:
    kokushi: OT国試R6 専門分野 地域作業療法学 基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OU-002
  domain: OU
  subdomain: 訪問・通所リハビリテーション
  assertion:
    plain_statement_ja: 介護保険の訪問リハビリテーションは、主治の医師がその治療の必要の程度について基準に適合していると認めた居宅の要介護者について、その人の居宅において、心身の機能の維持回復を図り、日常生活の自立を助けるために行われる理学療法、作業療法その他必要なリハビリテーションである。これに対し通所リハビリテーションは、同じく医師が認めた要介護者が、介護老人保健施設、介護医療院、病院、診療所その他の施設に通い、その施設において同様のリハビリテーションを受けるサービスであり、両者は、居宅で受けるか施設に通って受けるかが異なる。要支援者については、介護予防を目的とする介護予防訪問リハビリテーションと介護予防通所リハビリテーションがこれらに対応する。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5803
    source: 介護保険法（平成9年法律第123号）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/409AC0000000123
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：介護保険法 第8条第5項（訪問リハビリテーションの定義）、第8条第8項（通所リハビリテーションの定義）、第8条の2第4項（介護予防訪問リハビリテーション）、第8条の2第6項（介護予防通所リハビリテーション）。2026-12-06 に e-Gov 法令検索の現行法で条文を確認した。事業者の指定や人員・設備・運営の基準は省令（指定居宅サービス等の事業の人員、設備及び運営に関する基準）に定められるもので、本カードでは扱わない。
  curriculum:
    kokushi: OT国試R6 専門分野 地域作業療法学 基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OU-003
  domain: OU
  subdomain: 法的定義
  assertion:
    plain_statement_ja: 作業療法は、理学療法士及び作業療法士法（昭和40年法律第137号）第2条第2項で、身体又は精神に障害のある者に対し、主としてその応用的動作能力又は社会的適応能力の回復を図るため、手芸、工作その他の作業を行なわせることと定義される。作業療法士は同条第4項で、厚生労働大臣の免許を受けて、作業療法士の名称を用いて、医師の指示の下に作業療法を行なうことを業とする者と定められる。
    condition:
      region: 日本
      対象: 作業療法士の学生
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
  uncertainty: 出典内の位置：理学療法士及び作業療法士法 第2条第2項（作業療法の定義）、第2条第4項（作業療法士の定義）。e-Gov 法令検索の現行法で条文を確認した（2026-12-06）。PT1 の BS-001（理学療法の定義）と PM-001（業務の枠組み）が職種ごとに分かれているのに合わせ、本カードも作業療法の定義を独立の1枚とした（依頼文 §3）。日本作業療法士協会による作業療法の定義（2018）は OP-001 で扱う。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法管理学 法規・関連制度
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## §3 未解決事項

### パートA（OP・OE）

- core_curriculum は全件 null とした。日本作業療法士協会の教育ガイドライン・モデル・コア・カリキュラムの番号と短い項目名を、項目一覧を転記せずに原典で確認する手段がなかったため（依頼文 §1-3 の条件による）。
- ICF の日本語版（厚生労働省が公表に関わった「国際生活機能分類―国際障害分類改訂版―」）を GOV_JP として使えるかは、検討メモ §5 で登録側の確認事項とされている。本パートでは WHO 原文（2001）を出典とし、source_class は RESTRICTED とした。
- MTDLP のシート構成は西井（2016）の記述に基づく。現行のマニュアル（改訂第4版、2022）との細部の差異は照合していない。
- 作業療法の定義（2018）について、協会の公表資料の範囲では新しい改訂を確認できなかったが、協会内部の改訂手続きの有無までは確認していない。

### パートB（OB・ON）

- OB-001：脳卒中治療ガイドライン2021〔改訂2025〕の書籍本文は公開されておらず、ADL障害・上肢機能障害への推奨文の逐語照合は未実施。取り込みの前に、改訂2025の本文で推奨の記載を確認すること（PT の PA-001 と同じ残件）。
- OB-002：EXCITE 試験の適格基準の細部（手関節・手指の自動伸展の角度など）は抄録に明記がなく、本文による確認が要る。
- ON-002：Rossetti 1998 は小規模な原著研究で、対象者数と対照条件は抄録に記載がない。長期効果や ADL への効果を書く場合は、別途の系統的レビュー等での裏づけが要る。
- 全件：core_curriculum は、日本作業療法士協会の教育ガイドライン・モデル・コア・カリキュラムの番号と短い項目名を原典で確認できなかったため、全件 null とした。

### パートC（OM・OL）

- OL-001：主出典を依頼文指定の2017年版から現行の2026年版に差し替えた。2026年版の書籍本文における BPSD の推奨文の逐語確認は未了であり、取り込み前に原本での確認が要る。
- OL-002：COPE の実施体制における作業療法士の関与の具体は、抄録では health professionals とのみ記載されており、論文本文での確認が要る。
- OM-002：SAMHSA ライブラリ（store.samhsa.gov）の製品ページの個別 URL を特定できなかったため、url は null とした（Publication No. PEP25-01-002 で検索可能）。
- OM-001：施設基準は現行通知の本文で確認したが、医科点数表（告示）側の算定要件（対象・実施時間等）は本パートでは照合していない。
- core_curriculum は全7件 null とした。日本作業療法士協会の教育ガイドライン・モデル・コア・カリキュラムの番号と短い項目名を原典で確認できなかったためである。
- kokushi は、出題基準と試験科目の対応表（令和6年版）で見出し（作業療法治療学・作業療法管理学）と大項目名を確認して記入した。中項目以下との対応は確認していない。

### パートD（OD・OI）

- core_curriculum は全8件 null：日本作業療法士協会の教育ガイドライン・モデル・コア・カリキュラムについて、番号と短い項目名だけを原典で確認することができなかったため（依頼文 §1-3 の指示どおり）。
- OD-004：分割案の候補文にある具体的な助言内容（子供の身体・感覚の特徴の把握、学習環境や活動内容の調整、道具の工夫）は、文部科学省の手引の本文での逐語的な確認ができなかった。カードは制度上の位置づけ（外部専門家として教員に助言等を行う）の範囲で書き、uncertainty にその旨を明記した。手引の本文（第3編の障害種別の解説等）で確認できれば、助言内容を足す余地がある。
- OI-001：Lawton の IADL 尺度の採点の細部（合計点の扱い、性別による評価領域の扱い）は、原著論文の本文（抄録が PubMed にない）に当たることができなかったため、カードには書かなかった。
- OD-002：CO-OP の連作3編は PubMed の収録を確認できなかったため、pmid は null とした（書誌は Crossref で確認済み）。

### パートE（OW・OU）

- OW-002：褥瘡予防・管理ガイドライン第5版の CQ6・CQ7 の推奨文と推奨の強さは、有料書籍の本文を所蔵する側での照合が残る（CQ の文言と構成は出版社の公開情報で確認済み。AD-001 と同じ扱い）。
- OU-001：地域支援事業実施要綱は通知の別紙であり、厚生労働省ホームページ掲載の現行版で内容を確認したが、改正履歴の全量照合はしていない。
- core_curriculum は本パートの全件で null：日本作業療法士協会の教育ガイドライン・モデル・コア・カリキュラムについて、番号と短い項目名だけを原典で確認することができなかったため（依頼文 §1-3）。

## §4 作らなかった候補

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| OB 脊髄損傷の ISNCSCI・ASIA | 参照（TJ-026、NX-006。依頼文 §3） |
| OW 介護保険の住宅改修 | 参照（PT の LF-002 に本籍。依頼文 §3） |
| OU 作業療法管理学 | 一次資料・公式文書が確認できなかった（詳細はパートEの記録）。法令に根拠のある医療安全・記録の部分は RB・RM へ申し送った |

### パートA（OP・OE）の記録

| 分割案の候補 | 理由 |
|---|---|
| OE ICFの総論（構成要素と相互作用、障害の捉え方の変遷を含む1枚） | 総論の本籍は RB の回にあるため OE では作らなかった。OE では評価の枠組みとしての使い方に絞った OE-003 のみを作成した |
| OP 作業療法の定義（理学療法士及び作業療法士法による法定の定義） | 依頼文 §3 のとおり OU の回で扱うため、OP では協会の定義（OP-001）のみを作成した |
| OP 人間作業モデル（第4版、2008 を出典とする形） | 第4版は現行版ではないため作らず、現行の第6版（2023）を出典として OP-002 を作成した |

### パートB（OB・ON）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| OB 脊髄損傷の神経学的分類（ISNCSCI・ASIA機能障害尺度） | 参照（TJ-026、NX-006）。依頼文 §3 の決定により、PT・OT では起票せず既存カードを参照する。分割案の主出典候補だった Kirshblum SC, et al. 2011 は新規登録していない |

### パートC（OM・OL）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| （パートC内では該当なし） | 探索対象だった OM リカバリー志向の実践は、SAMHSA の公式文書「SAMHSA's Working Definition of Recovery: 10 Guiding Principles of Recovery」（PEP12-RECDEF、2012）を特定できたため、OM-004 として作成した。 |

### パートD（OD・OI）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| （OD・OI の担当候補はすべて作成した） | ― |
| OI 自動車運転の可否判定に使う数値基準 | 第1陣では書かない（分割案の「第1陣から外したもの」の決定）。OI-003 は支援の役割と範囲に限った |

### パートE（OW・OU）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| OW 介護保険の住宅改修 | 本籍は PT の LF（LF-002、PT1 で作成済み）。依頼文 §3 の決定により OT では作らず、LF-002 を参照する |
| OU 作業療法管理学（部門の運営、記録、医療安全、業務の評価）→ OU-004 として作らなかった | 探した範囲：日本作業療法士協会「作業療法教育ガイドライン」（2019）と「作業療法ガイドライン2018年版」はいずれも協会文書であり、これら以外に、作業療法部門の管理の内容そのものを述べた一次資料・公式文書は確認できなかった。厚生労働省の作業療法士国家試験出題基準（令和6年版）は作業療法管理学の領域と大項目（職業倫理、職場管理、教育、法規・関連制度）を定めるが、項目の一覧にとどまり、管理の内容を述べた文書ではない。部門管理に関する原著論文は、管理者が抱える問題の傾向を調べた記述的な調査研究などで、管理学の内容を定める資料ではなかった。医療安全や記録の保存など法令・省令に根拠のある部分は PT・OT に共通するため、(f) の申し送りに回した |

## §5 RB・RM への申し送り

### パートA（OP・OE）

- ICF の総論（構成要素と相互作用の総論、ICIDH から ICF への障害の捉え方の変遷）は RB の本籍である。RB で総論の1枚を作る際は、OE-003（作業療法の評価での使い方）と重ならないよう、総論に絞っていただきたい。
- MTDLP のアセスメントは ICF の構成要素に沿って行われる。RB の ICF 総論と OP-004 は相互に参照する関係になる。
- FIM（OE-002）と Barthel Index（PT1 の LF-001）は、PT・OT 共通で使う ADL 評価である。共通区分で ADL 評価の総論を置く場合は、この2枚との重なりに注意されたい。

### パートB（OB・ON）

- ADL 評価の総論（FIM・Barthel Index など評価尺度の位置づけと使い分け）は PT・OT 共通の評価基盤である。FIM は OE、Barthel Index は PT の LF-001 に本籍があるため、それらで言い切れない総論的な部分があれば RB・RM で扱う候補になる。
- 高次脳機能障害への対応の総論（無視・注意・記憶・遂行機能を横断する評価と介入の枠組み）は、PT・OT のほか言語聴覚療法にも関わる共通題材である。本パートでは作業療法の評価・介入に絞って ON-001〜ON-003 を起票したため、職種横断の総論は RB・RM の候補として申し送る。
- 脳卒中・パーキンソン病を含むリハビリテーションの提供体制（回復期リハビリテーション病棟の対象疾患・算定要件などの制度面）は職種共通の題材である。NX-017 でも制度の詳細は扱っていないため、RB の候補として申し送る。

### パートC（OM・OL）

- リカバリーの理念と地域移行支援の枠組みは、PT・OT・看護に共通する実践の基盤であり、RB（リハビリテーション総論・理念）の題材になりうる。OM-004 は SAMHSA の定義に基づく OT 側の1枚として置いたが、日本の地域移行支援・地域包括ケアとの接続は共通区分で扱うのがよい。
- 就労支援は、IPS のような根拠に基づくモデルと、日本の障害福祉サービス（就労移行支援・就労継続支援）・精神科デイケア等が交わる制度横断の題材であり、職種共通の制度整理は RB に申し送る（OM-002 はモデルの定義に限った）。
- 介護予防・介護予防・日常生活支援総合事業の枠組みは PT・OT・看護の共通基盤である。主出典（介護予防マニュアル第4版、SRC-5834）は NS1・OT1 で使用済みであり、共通区分で総論を置く場合はこの出典を再利用できる。
- 認知症の人への地域支援（認知症基本法・認知症施策推進基本計画に基づく共生の枠組み）は職種横断の題材であり、看護 AG の回で扱われた部分と重ならない範囲で RB の候補になりうる。

### パートD（OD・OI）

- 生活機能の評価の体系（ADL、IADL、老研式活動能力指標などの高次生活機能の尺度の位置づけ）は PT と共通の土台であり、ICF の枠組みとの対応づけは RB の総論で扱うとよい（本パートでは各尺度の構成だけを書いた）。
- 自動車運転再開の支援は、PT の移動支援や、道路交通法に基づく臨時適性検査・公安委員会の判断といった制度面とも関わる。制度の総論は RB・医学側のカードとの役割分担の確認が要る（OI-003 は作業療法の支援の範囲に限った）。
- 就労移行支援をはじめとする障害福祉サービスの体系は、地域包括ケアや看護の HC のカードとも重なる領域であり、リハビリテーション職の関わりという観点の総論は RB に置く余地がある。

### パートE（OW・OU）

- 医療安全（医療法に基づく医療安全管理の体制、医療事故調査制度）と、診療録等の記録の作成・保存は、作業療法管理学の題材のうち法令・省令に根拠のある部分だが、PT・OT を含む医療職共通の基盤である。職種別の管理学のカードを作る前に、共通区分（RB・RM）で扱うのがよいと考え、OU-004 を作らなかった理由とあわせて申し送る。
- 地域リハビリテーション活動支援事業の実施担当者は理学療法士・作業療法士・言語聴覚士に共通する枠組みであり、地域包括ケアにおけるリハビリテーション専門職の役割の総論は RB に置く候補になる（OU-001 は作業療法士の関わり方に絞って作った）。
- 福祉用具の選定と適合評価（車椅子のシーティングを含む）は、PT の義肢装具・支援機器の領域とも重なる。評価の共通の枠組みが要る場合は RM の候補になる。
- 訪問リハビリテーションと通所リハビリテーションの定義（介護保険法 第8条）は PT とも共通だが、PT1 ではこの題材のカードは作られていない。共通区分に寄せる場合は OU-002 と重複しないよう調整が要る。

## §6 納品前検証の記録

### 機械チェック（組み立て後の最終ファイルで実施、2026-12-06）

- YAML ブロックは PyYAML でパースでき、カードは34件。番号は接頭辞ごとに 001 から連番で、欠番はない。
- 全34件で condition.region が「日本」に設定され、対象も入っている。publication_info は全件 status: draft、created: 2026-12-06。
- リポジトリのスキーマ（schema/fact.schema.json）で検証し、エラーは0件だった。
- 出典表とカードの照合：カードが参照する SRC はすべて出典表にあり、出典表の全行がカードから使われている（組み立て時に、裏づけで参照されていた認知症疾患診療ガイドライン2017（SRC-1653）の行を出典表へ補った）。
- curriculum の書式：kokushi は全件「OT国試R6 」で始まる。core_curriculum は全件 null。

### 作成時の検証メモ（パート別）

#### パートA（OP・OE）

- 書誌の照合（2026-12-06）：PEO 論文と COPM 論文は Crossref API でタイトル・著者・巻号・ページ・DOI を照合した。いずれも Crossref のライセンス情報はテキスト・データマイニング用のみで、オープンライセンスではなかった。FIM 論文と COPM 論文は PubMed API でタイトル・誌名・年・ページ・PMID を照合した（FIM: PMID 3503663、Adv Clin Rehabil 1987;1:6-18。COPM: PMID 10104738、Can J Occup Ther 1990;57(2):82-87）。PEO 論文（1996）は PubMed 未収載で、検索で得られた PMID は1999年の適用論文など別文献のものだったため、PMID は null とした。
- MOHO の版：作成時は出版社（Wolters Kluwer）のカタログと大学図書館の目録で第5版（2017）を現行版と判断したが、納品前の独立検証で第6版（2023、Taylor・Bowyer・Fisher 編、ISBN 9781975175184）の存在が判明したため、出典を第6版に差し替えた。3要素（意志・習慣化・遂行能力）と環境の位置づけの内容確認は第5版に基づく（OP-002 の uncertainty に明記）。
- MTDLP の原著探索：協会の手引き以外の一次資料として、西井正樹「生活行為向上マネジメント」（保健医療学雑誌 2016;7(1):17-21、DOI 10.15563/jalliedhealthsci.7.17、Crossref で照合）を確認し、MTDLPの定義、開発の経緯（厚生労働省老人保健健康増進等事業）、シートの構成、進め方（聞き取りでの実行度・満足度の自己評価、ICFに沿ったアセスメント）が本文で確認できたため OP-004 を作成した。協会の現行マニュアルは改訂第4版（2022、作業療法マニュアル75、国立国会図書館の書誌で確認）を裏づけとして登録した。
- 作業療法の定義（2018）：協会の公表資料（協会案内2024、協会サイトの定義のページ）で、2018年改定の定義が現在も用いられていることを確認した。定義文は写さず、自作の文で内容を記した。
- kokushi：厚生労働省「令和6年版 理学療法士作業療法士国家試験出題基準」の原典（厚生労働省公表 PDF）で、専門分野（作業療法）の大項目（基礎作業療法学、作業療法管理学、作業療法評価学、作業療法治療学、地域作業療法学）と中項目（作業療法の基本、作業療法学の基礎、活動・参加、背景因子等）を確認して記した。小項目レベルの照合はしていない。
- 数値の確認：FIM の18項目（運動13・認知5）、7段階、合計18〜126点は分割案の記載と原著の構成が一致することを確認した。COPM の遂行度・満足度の10点評価は原著の提示による。
- 形式：全カードで condition.region は「日本」、対象は「作業療法士の学生」とした。「 #」を含むプレーンな値は使っていない。YAML はリスト項目の形でパースできることを確認した。

#### パートB（OB・ON）

- 書誌の照合（2026-12-06）：新規の原著論文4件は、PubMed でタイトル・著者・誌名・巻号・ページ・DOI・PMID を照合した（Wolf 2006：PMID 17077374、Azouvi 2003：PMID 12589620、Rossetti 1998：PMID 9744273、Cicerone 2019：PMID 30926291）。数値と結論は各論文の抄録（PubMed 収載）で確認した。
- ライセンスの確認：4件とも Crossref の license 情報を確認し、CC 等のオープンライセンスはなく、テキスト・データマイニング用ライセンスのみ（Elsevier、Springer Nature）、またはライセンス登録なし（AMA）であったため、いずれも RESTRICTED とした。日本作業療法士協会のガイドライン（SRC-6024）は協会文書のため RESTRICTED の見立て（依頼文 §4-3）。
- 既存出典の検索：割り当て前に data/sources/sources.yaml と PT1 の出典表を検索し、原著論文4件と作業療法ガイドライン（パーキンソン病）は未登録であることを確認した。脳卒中治療ガイドライン（SRC-4431）とパーキンソン病診療ガイドライン2018（SRC-1666）は登録済みの番号を再利用した。
- 版の確認：脳卒中治療ガイドラインは〔改訂2025〕（第3版、2025年8月30日発行）が現行で、登録済みの SRC-4431 と一致する。パーキンソン病診療ガイドラインは、2026-12-06 時点で新しい版を確認できず、Minds でも最新版として2018年版が掲載されている。
- kokushi の確認：厚生労働省「令和6年版 理学療法士作業療法士国家試験出題基準」の原典で、専門分野（作業療法）の大項目「Ⅳ 作業療法治療学」を確認し、全件に「OT国試R6 専門分野 Ⅳ 作業療法治療学」と記した。
- 参照の確認：既存カード NX-017 の実物を読み、病期の枠組み（急性期・回復期・生活期への切れ目のない継続）は NX-017 が扱っていることを確認したうえで、OB-001 は作業療法の介入内容に限った。ISNCSCI の参照先として TJ-026 と NX-006 の実在も確認した。

#### パートC（OM・OL）

- OM-001：令和8年度診療報酬改定後の現行通知「特掲診療料の施設基準等及びその届出に関する手続きの取扱いについて」（令和8年3月5日保医発0305第8号、令和8年6月1日適用）の別添1 第48の2 の本文を、厚生局掲載の通知 PDF で直接確認した。専従の作業療法士は最低1人、患者数は作業療法士1人に対して1日50人を標準、専用施設は作業療法士1人に対して50平方メートル（内法による測定）を基準、とする数値は現行版でも維持されていた。
- OM-002：SAMHSA ツールキットの書誌（Publication No. PEP25-01-002、2025年公表、2009年の Supported Employment ツールキットの改訂版、20文書構成）と、本文書がパブリックドメインである旨の明記を、ツールキット本文の奥付・序文で確認した。8原則は利用者・家族向け文書の要約で確認した。
- OM-003：Wykes 2011 は PubMed（PMID 21406461）と Crossref で書誌（Am J Psychiatry 2011;168(5):472-485、DOI 10.1176/appi.ajp.2010.10060855）を照合した。Crossref のライセンス情報に CC 等の登録はなかった。効果の記述は抄録の範囲に限った（40研究・2,104人、認知と機能への持続的効果、他の精神科リハビリテーションとの併用で機能面の効果が大きい）。
- OM-004：SAMHSA のリカバリー定義文書（PEP12-RECDEF、2012）の定義文・4次元・10原則を本文で確認した。SAMHSA の公表物はパブリックドメインとされる。
- OL-001：認知症疾患診療ガイドラインは、2017年版以来の改訂版『認知症疾患診療ガイドライン2026』が2026年5月に医学書院から刊行されたことを、出版社の新刊情報と国立国会図書館の書誌で確認し、現行版を主出典とした。2017年版は SRC-1653 として登録済みであり裏づけに回した。
- OL-002：Gitlin 2010 は PubMed（PMID 20810376）と Crossref で書誌（JAMA 2010;304(9):983-991、DOI 10.1001/jama.2010.1253）を照合した。Crossref のライセンス情報に CC 等の登録はなかった。効果と実施内容は抄録の範囲に限った。
- OL-003：介護予防マニュアル第4版（SRC-5834、NS1 で登録済みを再利用）の序章を厚生労働省掲載の PDF で確認し、介護予防の定義、活動性・参加・QOL を目指す考え方、第4版がサービスCを中心に据えること、通所型サービスCの週1回以上・3〜6か月程度という実施イメージを照合した。
- kokushi：令和6年版 理学療法士作業療法士国家試験出題基準の「出題基準と試験科目の対応表（作業療法士国家試験）」で、専門分野の見出しと大項目名（作業療法治療学の「基礎」「疾患、障害」「活動、参加」「背景因子等」「保健、予防」、作業療法管理学の「法規・関連制度」）を確認した。
- (b) の YAML はフェンスなしで記載し、パースできること、全カードに region（日本）と対象（作業療法士の学生）があることを確認した。

#### パートD（OD・OI）

- 書誌・識別子：Schaaf 2014、Novak 2013、Lawton 1969 は Crossref と PubMed で誌名・巻号・ページ・DOI・PMID を照合した。CO-OP の連作3編は Crossref で著者・ページを確認した（Part I pp.69-81、Part II pp.83-106、Part III pp.107-123）。古谷野ほか 1987 は国立国会図書館サーチと CiNii Research で誌名・巻号・ページ（日本公衆衛生雑誌 34(3):109-114）を確認し、機関リポジトリで公開された原著全文で尺度の構成（3下位尺度・13項目・採点方法・信頼性係数）を照合した。栗山ほか 2024 は J-STAGE の論文ページのメタデータ（誌名・巻・DOI・発行者）で確認した。
- ライセンス：Schaaf 2014 は Crossref の license 情報が CC BY 2.0 であったため OPEN とした（依頼文 §4-3 と検討メモ §5 の「確かめる」が済んだ）。Novak 2013 は Crossref の license が Wiley の VoR 利用条件で CC ではないため RESTRICTED。Lawton 1969、CO-OP 2001、古谷野 1987、栗山 2024 は Crossref・掲載誌にオープンライセンスの表示がなく RESTRICTED とした。文部科学省・厚生労働省の資料は GOV_JP。
- 数値：Schaaf 2014 の対象年齢（4〜8歳）、人数（介入群17名・対照群15名）、30セッションは PubMed 抄録で確認。Novak 2013 の64介入・131アウトカム、グリーンライト16%・レッドライト6%は PubMed 抄録で確認。老研式活動能力指標の項目数と下位尺度の内訳（5・4・4）、採点（各1点・合計13点）は原著全文で確認。就労移行支援の標準利用期間2年と最大1年の更新は厚生労働省資料で確認。
- 効果の主張の書き方（依頼文 §4-4）：OD-001 は無作為化比較試験であることと対象を、OD-003 は系統的レビューであることと対象範囲を、主張文の中に書いた。
- カリキュラム：kokushi は、厚生労働省の令和6年版理学療法士作業療法士国家試験出題基準の原典（作業療法の専門分野の大項目・中項目）で確認して記入した。
- 既存出典との重複確認：data/sources/sources.yaml と PT1 の出典表を出典名で検索し、本パートの7件はいずれも未登録だったため SRC-6060〜6067 を新規に割り当てた。

#### パートE（OW・OU）

- 数値・項目数の照合：福祉用具貸与の対象種目は、告示第93号の現行本文（厚生労働省ホームページ、2026-12-06 確認）の一覧を数えて13種目であることを確認した。選択制の対象（固定用スロープ、歩行器（歩行車を除く）、単点杖（松葉づえを除く）、多点杖）は厚生労働省ホームページ「福祉用具・住宅改修」の令和6年度介護報酬改定の記載と一致する。
- 条文の照合：理学療法士及び作業療法士法 第2条第2項・第4項と、介護保険法 第8条第5項・第8項・第12項、第8条の2第4項・第6項・第10項は、いずれも e-Gov 法令検索の現行法で条文そのものを確認した（2026-12-06）。
- 識別子の照合：McKee & Rivard 2004 の DOI（10.1177/000841740407100510）は Crossref の登録情報で、PMID（15633881）は PubMed の検索で確認した。Crossref のライセンス情報はテキスト・データマイニング用のみで、オープンライセンスの登録はなかった。
- 出典の重複確認：割り当て前に data/sources/sources.yaml と PT1・NS1 の出典表を出典名で検索した。理学療法士及び作業療法士法（SRC-5900）、介護保険法（SRC-5803）、褥瘡予防・管理ガイドライン第5版（SRC-5818）、地域包括ケアシステム（SRC-5860）は登録済みのため再利用し、地域支援事業実施要綱、福祉用具貸与の種目の告示、厚生労働省「福祉用具・住宅改修」、McKee & Rivard 2004 は登録がなかったため SRC-6080〜6083 を新規に割り当てた。新規範囲 SRC-6080〜6099 のうち、6084〜6099 は未使用。
- カリキュラム欄：kokushi の分野名と大項目名は、厚生労働省「令和6年版理学療法士作業療法士国家試験出題基準」の出題基準と試験科目の対応表（作業療法士国家試験）で確認した（専門分野：作業療法治療学の大項目に「義肢、装具、支援機器、自助具等」、地域作業療法学の大項目に「基礎」、作業療法管理学の大項目に「法規・関連制度」がある）。項目の一覧は写していない。


### 独立検証（作成者とは別の担当による原典照合、2026-12-06）

書誌は出典表の全39件を原典（公式ページ、e-Gov、PubMed、Crossref）で照合し、PMID 12件と主要な DOI が一致した。版の判断では、認知症疾患診療ガイドライン2026（医学書院、2026年5月刊行）の実在を確認し、推奨文の逐語確認が未了である旨の開示が適切であることを確かめた。SAMHSA の IPS ツールキット（PEP25-01-002、2025）は public domain の表示を逐語確認でき第三者素材の混入表示もなかったため GOV_US の判定が妥当で、リカバリーの定義文書（PEP12-RECDEF、2012）も定義・4次元・10原則が一致した。精神科作業療法の施設基準は令和8年度改定後の現行通知（保医発0305第8号、令和8年6月1日適用）と一致し、福祉用具貸与の13種目と選択制、介護保険法と理学療法士及び作業療法士法の条文対応も e-Gov で一致した。Schaaf 2014 の CC BY 2.0（OPEN）の判定は Crossref と論文ページの表示で裏づけられ、その他の原著論文の RESTRICTED 判定も妥当だった。効果の主張は EXCITE、Cicerone、Wykes、Novak、COPE のいずれも研究デザインと対象の記載が抄録レベルで一致し、OE-003 は ICF 総論でなく評価の枠組みとしての使い方に、OW-002 は AD-001 と重ならない座位の除圧に、それぞれ絞れていた。検証で見つけて直した点は次の1件。

- OP-002（MOHO）の版：作成時は第5版（2017）を現行版としていたが、第6版（2023、Taylor・Bowyer・Fisher 編、ISBN 9781975175184）が刊行されていたため、出典（SRC-6001）を第6版に差し替えた。3要素と環境の位置づけの内容確認は第5版に基づく旨を OP-002 の uncertainty に明記した。

未確認として残るのは、MTDLP の進め方と Nishii 2016 全文との逐語照合、ON-004 の裏づけ（協会のパーキンソン病ガイドライン）の推奨グレードの逐語確認、OB-001 の脳卒中治療ガイドライン改訂2025の推奨文の逐語確認（PT1 の PA-001 と同じ残件）、老研式活動能力指標の下位尺度の細部、kokushi 欄と出題基準原典との項目単位の突合で、いずれも各カードの uncertainty と §3 にその旨が残っている。
