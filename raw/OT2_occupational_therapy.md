# 作業療法 第2陣（OT2）— OP・OE・OB・ON・OM・OD・OL・OI・OW・OU（24件）

依頼：`docs/tasks/round_OT2_request.md`（三原弘、2026-12-06）。もとになる分割案：`proposals/new_professions/BATCH2_PROPOSAL_20261206.md` 第3部 作業療法（候補31件）。登録側の検討：`proposals/new_professions/review_batch2_20261206.md`。受け入れ仕様：`docs/tasks/specs/roundOT2.yaml`（目標21〜33件）。

- 作成は24件（OP 2、OE 3、OB 2、ON 3、OM 2、OD 4、OL 2、OI 3、OW 1、OU 2）。候補31件のうち7件は、3点確認（CLAUDE.md §4、2026-12-06 三原の決定）が組めなかったため作らず、欠番とした（OE-006、OB-003、ON-007、OM-005、OL-004、OW-004、OW-005。理由は §4）。OM-007 は分割案のとおり欠番。
- 出典は新規44件（SRC-6800〜6899 の範囲内）と再利用11件。未使用の番号は SRC-6816〜6819、SRC-6825〜6839、SRC-6849〜6859、SRC-6865、SRC-6869〜6879、SRC-6886〜6899 で、今後も使わない。なお OD-008 の主出典（Blank et al. 2019）は既存登録 SRC-3835 があったためそちらを使い、新規番号は振らなかった（SRC-6865 は未使用）。
- OU-004 は依頼文の条件どおり、出題基準の構成の一覧に限った。法令に根拠のある医療安全・記録の部分は RB-009 に置くため含めていない。OM-005・OM-006 のうち、本文を読める公的資料・ガイドライン・論文が確保できた OM-006 のみ作り、OM-005 は作らなかった。
- kokushi は「OT国試R6 …」の形で記入した。core_curriculum は全件 null（協会の教育ガイドライン・モデル・コア・カリキュラムの番号・項目名を原典で確認できなかったため。第1陣からの継続課題として §3 に記録）。

## §1 出典表

### 既存出典（再利用）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-3835 | Blank R, Barnett AL, Cairney J, Green D, Kirby A, Polatajko H, Rosenblum S, Smits-Engelsman B, Sugden D, Wilson P, Vinçon S. International clinical practice recommendations on the definition, diagnosis, assessment, intervention, and psychosocial aspects of developmental coordination disorder. Dev Med Child Neurol. 2019;61(3):242-285 | 10.1111/dmcn.14132 | 30671947 | CC BY-NC-ND（© 2019 The Authors、Wiley / Mac Keith Press） | B | RESTRICTED | OD-008 |
| SRC-4431 | 日本脳卒中学会 脳卒中ガイドライン委員会 編. 脳卒中治療ガイドライン2021〔改訂2025〕（第3版）. 協和企画. 2025（ISBN 978-4-87794-241-0） | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | OB-005（裏づけ）、ON-008（裏づけ） |
| SRC-5818 | 日本褥瘡学会（編）. 褥瘡予防・管理ガイドライン 第5版. 照林社. 2022年. ISBN 978-4-7965-2553-4 | null | null | ライセンス表示を確認できず | B | RESTRICTED | OW-005（作らなかった候補の検討で使用。本文は有料書籍で読めず点に数えていない） |
| SRC-5851 | 精神障害にも対応した地域包括ケアシステムの構築に係る検討会. 「精神障害にも対応した地域包括ケアシステムの構築に係る検討会」報告書 ―誰もが安心して自分らしく暮らすことができる地域共生社会の実現を目指して―. 令和3年3月18日 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OM-008 |
| SRC-6005 | Law M, Baptiste S, McColl M, Opzoomer A, Polatajko H, Pollock N. The Canadian Occupational Performance Measure: an outcome measure for occupational therapy. Can J Occup Ther. 1990;57(2):82-87 | 10.1177/000841749005700207 | 10104738 | SAGE Publishing（Canadian Journal of Occupational Therapy）。Crossref のライセンス情報はテキスト・データマイニング用のみで、CC等のオープンライセンスではない | B | RESTRICTED | OP-005（関連参照のみ。裏づけの点には数えない） |
| SRC-6023 | Cicerone KD, Goldin Y, Ganci K, et al. Evidence-based cognitive rehabilitation: systematic review of the literature from 2009 through 2014. Arch Phys Med Rehabil. 2019;100(8):1515-1533 | 10.1016/j.apmr.2019.02.011 | 30926291 | 出版社（Elsevier）の標準的な利用条件（Crossref のライセンス情報はテキスト・データマイニング用のみ） | B | RESTRICTED | ON-005、ON-006、ON-008（裏づけ） |
| SRC-6043 | 日本神経学会（監修）, 「認知症疾患診療ガイドライン」作成委員会（編）. 認知症疾患診療ガイドライン2026. 医学書院; 2026 | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | OL-005、OL-006 |
| SRC-6064 | Lawton MP, Brody EM. Assessment of older people: self-maintaining and instrumental activities of daily living. Gerontologist. 1969;9(3):179-186 | 10.1093/geront/9.3_Part_1.179 | 5349366 | ライセンス表示を確認できず（Crossref にライセンス登録なし） | B | RESTRICTED | OI-006（裏づけ） |
| SRC-6066 | 栗山真弓、清水賢二、田後裕之. リハビリテーション部における自動車運転再開支援の取り組み ～追跡調査を踏まえて～. 岡本医学雑誌. 2024;2:2024-002 | 10.57543/omj.2024-002 | null | ライセンス表示を確認できず（J-STAGE 掲載誌） | B | RESTRICTED | OI-005（裏づけ） |
| SRC-6080 | 厚生労働省. 地域支援事業の実施について（平成18年6月9日 老発第0609001号 厚生労働省老健局長通知）別紙 地域支援事業実施要綱（厚生労働省ホームページ掲載の現行版） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OU-005 |
| SRC-6083 | McKee P, Rivard A. Orthoses as enablers of occupation: client-centred splinting for better outcomes. Can J Occup Ther. 2004;71(5):306-314 | 10.1177/000841740407100510 | 15633881 | SAGE Publishing（Canadian Journal of Occupational Therapy）。Crossref のライセンス情報はテキスト・データマイニング用のみで、CC等のオープンライセンスではない | B | RESTRICTED | OW-004（作らなかった候補の検討で参照。総論であり疾患別の裏づけには使っていない） |

### 新規出典（SRC-6800〜6899）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-6800 | Townsend EA, Polatajko HJ. Enabling Occupation II: Advancing an Occupational Therapy Vision for Health, Well-being, & Justice through Occupation. Ottawa: CAOT Publications ACE; 2007 (ISBN 978-1-895437-76-8). CMOP-E の提示は Polatajko HJ, Townsend EA, Craik J による章（pp. 22-36） | null | null | 書籍（カナダ作業療法士協会の出版物、CC表示なし） | B | RESTRICTED | OP-005 |
| SRC-6801 | Wong SR, Fisher G. Comparing and using occupation-focused models. Occup Ther Health Care. 2015;29(3):297-315 | 10.3109/07380577.2015.1010130 | 25993054 | 出版社（Taylor & Francis）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | OP-005（裏づけ） |
| SRC-6802 | Robinson LS, Brown T, O'Brien L. Embracing an occupational perspective: Occupation-based interventions in hand therapy practice. Aust Occup Ther J. 2016;63(4):293-296 | 10.1111/1440-1630.12268 | 27118506 | Wiley（Australian Occupational Therapy Journal、© Occupational Therapy Australia。CC等のオープンライセンスではない） | B | RESTRICTED | OP-005（裏づけ） |
| SRC-6803 | Fisher AG. Occupational Therapy Intervention Process Model: A Model for Planning and Implementing Top-down, Client-centered, and Occupation-based Interventions. Fort Collins, CO: Three Star Press; 2009 | null | null | 書籍（Three Star Press、CC表示なし） | B | RESTRICTED | OP-006 |
| SRC-6804 | Coakley K, Bryze K. The distinct value of occupational therapy in supported employment of adults with intellectual disabilities. Open J Occup Ther. 2018;6(2):Article 9 | 10.15453/2168-6408.1424 | null | オープンアクセス誌（ScholarWorks@WMU で無料公開。CC 表示は確認できなかった） | B | RESTRICTED | OP-006（裏づけ） |
| SRC-6805 | Larsen SM, Brandt Å, Hounsgaard L, Kristensen HK. Occupational therapists' perspectives on an evidence-based, client-centered assistive technology intervention. Br J Occup Ther. 2023;86(5):376-384 | 10.1177/03080226221148409 | 40336518 | SAGE Publishing（British Journal of Occupational Therapy）。PMC に著者版が収載され無料公開されているが、CC 表示は確認できなかった | B | RESTRICTED | OP-006（裏づけ） |
| SRC-6806 | Wilson B, Cockburn J, Halligan P. Development of a behavioral test of visuospatial neglect. Arch Phys Med Rehabil. 1987;68(2):98-102 | null | 3813864 | 出版社（Elsevier、Archives of Physical Medicine and Rehabilitation）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | OE-004 |
| SRC-6807 | Halligan PW, Cockburn J, Wilson BA. The behavioural assessment of visual neglect. Neuropsychol Rehabil. 1991;1(1):5-32 | 10.1080/09602019108401377 | null | 出版社（Taylor & Francis、Neuropsychological Rehabilitation）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | OE-004（裏づけ） |
| SRC-6808 | Grattan ES, Woodbury ML. Do neglect assessments detect neglect differently? Am J Occup Ther. 2017;71(3):7103190050p1-7103190050p9 | 10.5014/ajot.2017.025015 | 28422631 | American Occupational Therapy Association（American Journal of Occupational Therapy）。PMC に著者版が収載（PMCID: PMC5397095） | B | RESTRICTED | OE-004（裏づけ） |
| SRC-6809 | Fisher AG, Jones KB. Assessment of Motor and Process Skills. Vol. 1: Development, Standardization, and Administration Manual. 7th ed. Fort Collins, CO: Three Star Press; 2010 | null | null | 書籍（Three Star Press、CC表示なし） | B | RESTRICTED | OE-005 |
| SRC-6810 | Fisher AG. The assessment of IADL motor skills: an application of many-faceted Rasch analysis. Am J Occup Ther. 1993;47(4):319-329 | 10.5014/ajot.47.4.319 | 8322873 | American Occupational Therapy Association（American Journal of Occupational Therapy、CC表示なし） | B | RESTRICTED | OE-005（裏づけ） |
| SRC-6811 | Doble SE, Fisk JD, Rockwood K. Assessing the ADL functioning of persons with Alzheimer's disease: comparison of family informants' ratings and performance-based assessment findings. Int Psychogeriatrics. 1999;11(4):399-409 | 10.1017/S1041610299006018 | 10631585 | Cambridge University Press（International Psychogeriatrics、© International Psychogeriatric Association。CC等のオープンライセンスではない） | B | RESTRICTED | OE-005（裏づけ） |
| SRC-6812 | 吉川ひろみ. 在宅障害者の日常生活活動の認識と質の評価法の開発（科学研究費助成事業 課題番号10770181、1998〜1999年度）. KAKEN: 科学研究費助成事業データベース（国立情報学研究所） | null | null | KAKEN データベース（公的データベース。研究成果報告書の公開ページ） | B | GOV_JP | OE-005（裏づけ） |
| SRC-6813 | Coster WJ, Deeney T, Haltiwanger J, Haley SM. School Function Assessment: User's Manual. San Antonio, TX: The Psychological Corporation; 1998 | null | null | 検査マニュアル（The Psychological Corporation、現 Pearson。CC表示なし） | B | RESTRICTED | OE-007 |
| SRC-6814 | Davies PL, Soon PL, Young M, Clausen-Yamaki A. Validity and reliability of the school function assessment in elementary school students with disabilities. Phys Occup Ther Pediatr. 2004;24(3):23-43 | 10.1300/J006v24n03_03 | 15257967 | 出版社（Taylor & Francis、Physical & Occupational Therapy in Pediatrics）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | OE-007（裏づけ） |
| SRC-6815 | Daunhauer LA, Fidler DJ, Will E. School function in students with Down syndrome. Am J Occup Ther. 2014;68(2):167-176 | 10.5014/ajot.2014.009274 | 24581403 | American Occupational Therapy Association（American Journal of Occupational Therapy）。PMC に収載（PMCID: PMC4012569） | B | RESTRICTED | OE-007（裏づけ） |
| SRC-6820 | French B, Thomas LH, Coupe J, McMahon NE, Connell L, Harrison J, Sutton CJ, Tishkovskaya S, Watkins CL. Repetitive task training for improving functional ability after stroke. Cochrane Database Syst Rev. 2016;11(11):CD006073 | 10.1002/14651858.CD006073.pub3 | 27841442 | Cochrane Database of Systematic Reviews（Wiley）。PMC 収載のフリー記事だが、CC等のオープンライセンスの表示は確認できなかった | B | RESTRICTED | OB-005 |
| SRC-6821 | Gavin JP, Rossiter L, Fenerty V, Leese J, Adams J, Hammond A, Davidson E, Backman CL. The impact of occupational therapy on the self-management of rheumatoid arthritis: a mixed methods systematic review. ACR Open Rheumatol. 2024;6(4):214-249 | 10.1002/acr2.11650 | 38332322 | CC BY-NC 4.0（ACR Open Rheumatology、Wiley、American College of Rheumatology） | B | RESTRICTED | OB-004 |
| SRC-6822 | Michel JA, Mateer CA. Attention rehabilitation following stroke and traumatic brain injury. A review. Eura Medicophys. 2006;42(1):59-67 | null | 16565688 | Eura Medicophysica（現 European Journal of Physical and Rehabilitation Medicine）。CC等のオープンライセンスの表示なし | B | RESTRICTED | ON-005（裏づけ） |
| SRC-6823 | Simmons-Mackie N, Raymer A, Cherney LR. Communication partner training in aphasia: an updated systematic review. Arch Phys Med Rehabil. 2016;97(12):2202-2221.e8 | 10.1016/j.apmr.2016.03.023 | 27117383 | 出版社（Elsevier）の標準的な利用条件（オープンライセンスではない） | B | RESTRICTED | ON-008 |
| SRC-6824 | Sohlberg MM, Mateer CA. Effectiveness of an attention-training program. J Clin Exp Neuropsychol. 1987;9(2):117-130 | 10.1080/01688638708405352 | 3558744 | Journal of Clinical and Experimental Neuropsychology（Taylor & Francis）。CC等のオープンライセンスの表示なし | B | RESTRICTED | ON-005（裏づけ） |
| SRC-6840 | Almerie MQ, Okba Al Marhi M, Jawoosh M, Alsabbagh M, Matar HE, Maayan N, Bergman H. Social skills programmes for schizophrenia. Cochrane Database Syst Rev. 2015;(6):CD009006 | 10.1002/14651858.CD009006.pub2 | 26059249 | 出版社（John Wiley & Sons）の標準的な利用条件（オープンライセンスではない） | B | RESTRICTED | OM-006 |
| SRC-6841 | 長崎県長崎こども・女性・障害者支援センター 長崎県高次脳機能障害支援センター. 高次脳機能障害者支援の手引き 通所事業所編 ―通所事業所で活用できるリハビリテーションプログラム―. 平成23年3月 | null | null | 長崎県の公表資料（長崎県ホームページ掲載の PDF） | B | GOV_JP | OM-006（裏づけ） |
| SRC-6842 | Kurtz MM, Mueser KT. A meta-analysis of controlled research on social skills training for schizophrenia. J Consult Clin Psychol. 2008;76(3):491-504 | 10.1037/0022-006X.76.3.491 | 18540742 | 出版社（American Psychological Association）の標準的な利用条件（オープンライセンスではない） | B | RESTRICTED | OM-006（裏づけ） |
| SRC-6843 | O'Philbin L, Woods B, Farrell EM, Spector AE, Orrell M. Reminiscence therapy for dementia: an abridged Cochrane systematic review of the evidence from randomized controlled trials. Expert Rev Neurother. 2018;18(9):715-727 | 10.1080/14737175.2018.1509709 | 30092689 | 出版社（Taylor & Francis）の標準的な利用条件（オープンライセンスではない） | B | RESTRICTED | OL-005（裏づけ） |
| SRC-6844 | van der Steen JT, Smaling HJ, van der Wouden JC, Bruinsma MS, Scholten RJPM, Vink AC. Music-based therapeutic interventions for people with dementia. Cochrane Database Syst Rev. 2018;7(7):CD003477 | 10.1002/14651858.CD003477.pub4 | 30033623 | 出版社（John Wiley & Sons）の標準的な利用条件（オープンライセンスではない）。PMC に著者原稿が公開されている | B | RESTRICTED | OL-005（裏づけ） |
| SRC-6845 | World Health Organization. Risk reduction of cognitive decline and dementia: WHO guidelines. World Health Organization; 2019 | null | null | CC BY-NC-SA 3.0 IGO（© World Health Organization 2019） | B | RESTRICTED | OL-006（裏づけ） |
| SRC-6846 | Ngandu T, Lehtisalo J, Solomon A, et al. A 2 year multidomain intervention of diet, exercise, cognitive training, and vascular risk monitoring versus control to prevent cognitive decline in at-risk elderly people (FINGER): a randomised controlled trial. Lancet. 2015;385(9984):2255-2263 | 10.1016/S0140-6736(15)60461-5 | 25771249 | 出版社（Elsevier）の標準的な利用条件（オープンライセンスではない） | B | RESTRICTED | OL-006（裏づけ） |
| SRC-6847 | 厚生労働省 社会・援護局障害保健福祉部障害福祉課地域生活・発達障害者支援室. 居住支援に関連する障害保健福祉施策についての説明（生活困窮者自立支援制度・生活保護制度・住宅セーフティネット制度等の見直し及び令和7年度概算要求状況に関する説明会資料、令和6年9月6日） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OM-008（裏づけ） |
| SRC-6848 | 厚生労働省. 障害福祉サービス等及び障害児通所支援等の円滑な実施を確保するための基本的な指針（平成18年厚生労働省告示第395号、最終改正 令和2年厚生労働省告示第213号） | null | null | 法令（告示。著作権法13条により権利の目的とならない） | C | GOV_JP | OM-008（裏づけ） |
| SRC-6860 | Dunn W. Supporting children to participate successfully in everyday life by using sensory processing knowledge. Infants & Young Children. 2007;20(2):84-101 | 10.1097/01.IYC.0000264477.05076.5d | null | Wolters Kluwer Health / Lippincott Williams & Wilkins（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OD-005 |
| SRC-6861 | Shahbazi M, Mirzakhani N. Assessment of sensory processing characteristics in children between 0 and 14 years of age: a systematic review. Iran J Child Neurol. 2021;15(1):29-46 | 10.22037/ijcn.v15i1.21274 | 33558812 | CC BY 3.0 | B | OPEN | OD-005（裏づけ） |
| SRC-6862 | 医療的ケア児及びその家族に対する支援に関する法律（令和3年法律第81号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | OD-006 |
| SRC-6863 | こどものシーティング ―現状と課題―（最終報告書）. 日本車椅子シーティング協会（テクノエイド協会の調査研究事業の報告書として公表） | null | null | 団体の公表報告書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OD-006（裏づけ） |
| SRC-6864 | 一般社団法人日本発達障害ネットワーク JDDnet事業委員会（作成）、日本ペアレント・トレーニング研究会（協力）. ペアレント・トレーニング実践ガイドブック（令和元年度障害者総合福祉推進事業）. 2020年3月31日発行 | null | null | 厚生労働省・国立障害者リハビリテーションセンターのウェブサイトで公表（オープンライセンスの表示を確認できず） | B | GOV_JP | OD-007 |
| SRC-6866 | 一般社団法人日本作業療法士協会 運転と作業療法委員会. 押さえておきたい！運転再開支援の基礎 ―これから運転再開支援に取り組む作業療法士のためのミニレクチャー（高次脳機能障害者を中心に） | null | null | 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OI-005 |
| SRC-6867 | 田平隆行. 地域在住認知症高齢者の手段的日常生活活動に対するリハビリテーション. 精神神経学雑誌. 2022;124(10):717-724 | null | null | 日本精神神経学会（精神神経学雑誌、CC等のオープンライセンスの表示なし） | B | RESTRICTED | OI-006 |
| SRC-6868 | 厚生労働省. 診療報酬の算定方法（平成20年3月5日 厚生労働省告示第59号、現行版）医科診療報酬点数表 B007 退院前訪問指導料 | null | null | 法令（告示。著作権法13条により権利の目的とならない） | C | GOV_JP | OI-007 |
| SRC-6880 | 厚生労働省. 令和6年版 理学療法士作業療法士国家試験出題基準（令和6年の理学療法士・作業療法士国家試験から適用） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OU-004 |
| SRC-6881 | 一般社団法人日本作業療法士協会 教育部. 作業療法教育ガイドライン（作業療法士養成教育モデル・コア・カリキュラムを含む）. 2019年10月 | null | null | 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OU-004（裏づけ） |
| SRC-6882 | 厚生労働省. 障害者の日常生活及び社会生活を総合的に支援するための法律第七十七条第一項第六号の規定に基づき厚生労働大臣が定める日常生活上の便宜を図るための用具（平成18年9月29日 厚生労働省告示第529号） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | OW-006 |
| SRC-6883 | 厚生労働省. 日常生活用具給付等事業の概要（厚生労働省ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OW-006（裏づけ） |
| SRC-6884 | 一般社団法人日本作業療法士協会 地域社会振興部 地域事業支援課 地域包括ケア推進班. 保健事業と介護予防の一体的実施事業 作業療法士参画マニュアル. 2025年3月 | null | null | 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OU-005（裏づけ） |
| SRC-6885 | 厚生労働省. 理学療法士作業療法士養成施設ガイドライン（平成30年10月5日改正、令和2年4月1日適用） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OU-004（裏づけ） |

## §2 カード

```yaml
- id: OP-005
  domain: OP
  subdomain: 理論・モデル
  assertion:
    plain_statement_ja: カナダ作業遂行・参加モデル（CMOP-E）は、カナダの作業療法で用いられるモデルで、作業遂行と作業への参加（エンゲージメント）を、人、環境、作業の3つの要素が互いに影響し合う動的な相互作用の結果として捉える。人（パーソン）は認知的、情緒的、身体的の3つの遂行要素からなり、その中心に精神性（スピリチュアリティ）が置かれる。作業はセルフケア、生産活動、レジャーに分けられ、環境は文化的、制度的、物理的、社会的の要素を含む。2007年に、それまでのカナダ作業遂行モデル（CMOP）に、作業を実際に行うことだけでなく作業へ関わること（参加）の視点が加わり、CMOP-Eとなった。このモデルに対応する評価として、カナダ作業遂行測定（COPM）がある。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6800
    source: 'Townsend EA, Polatajko HJ. Enabling Occupation II: Advancing an Occupational Therapy Vision for Health, Well-being, & Justice through Occupation. Ottawa: CAOT Publications ACE; 2007'
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（カナダ作業療法士協会の出版物、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6801（Wong & Fisher 2015、モデルの本文による比較検討）、SRC-6802（Robinson et al. 2016、本文で CMOP-E の構成を記述）
  uncertainty: 出典内の位置：同書の CMOP-E の章（Polatajko・Townsend・Craik、pp. 22-36。人は認知的・情緒的・身体的要素と中心の精神性、作業はセルフケア・生産活動・レジャー、環境は文化的・制度的・物理的・社会的要素、2007年に参加の視点が加わり CMOP-E となった経緯）。モデルの構成の確認は、本文を読める独立した論文2点（SRC-6801 の本文、SRC-6802 の本文）でも同じ内容であることを確かめた。同書には2013年の第2版がある。COPM の原著は SRC-6005（第1陣 OE-001 の主出典）で、本カードでは関連参照にとどめ、裏づけの点には数えていない。モデルの図は写していない。
  curriculum:
    kokushi: OT国試R6 専門分野 I 基礎作業療法学 3 作業療法学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OP-006
  domain: OP
  subdomain: 理論・モデル
  assertion:
    plain_statement_ja: 作業療法介入プロセスモデル（OTIPM）は、Fisher が提唱した作業療法の過程のモデルで、クライエント中心、トップダウン、作業に基づく実践を行うための推論の枠組みである。過程は、評価と目標設定、介入、再評価の3つの局面からなる。評価と目標設定では、治療的な関係を築き、本人の語る強みと作業遂行上の問題を把握したうえで、実際の課題遂行を観察して遂行分析を行い、うまくいっていない遂行を特定し、その原因を解釈して、本人中心の目標を立てる。介入では、代償的、教育・指導、獲得的、回復的の4つのアプローチから選び、作業に基づく介入を計画して行う。再評価では、作業遂行の質と満足度がどう変わったかを確かめ、問題が残れば評価の局面に戻る。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6803
    source: 'Fisher AG. Occupational Therapy Intervention Process Model: A Model for Planning and Implementing Top-down, Client-centered, and Occupation-based Interventions. Fort Collins, CO: Three Star Press; 2009'
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（Three Star Press、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6804（Coakley & Bryze 2018、本文で3局面と4つの介入アプローチを記述）、SRC-6805（Larsen et al. 2023、本文で3局面と遂行分析を記述）
  uncertainty: 出典内の位置：同書のモデルの提示部分（3局面の構成、評価での課題遂行の観察と遂行分析、介入の4アプローチ、再評価）。3局面と介入アプローチの内容確認は、本文を読める独立した論文2点（SRC-6804、SRC-6805）でも同じ内容であることを確かめた。モデルの原型は Fisher の1998年の講演にさかのぼるとされ、成書としての提示は2009年版による。Fisher と Jones による改訂版の成書（2019年、Marterella との共著）があるが、本カードの出典は2009年版とした。モデルの図式は写していない。
  curriculum:
    kokushi: OT国試R6 専門分野 I 基礎作業療法学 3 作業療法学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-004
  domain: OE
  subdomain: 半側空間無視の評価
  assertion:
    plain_statement_ja: 行動性無視検査（BIT）は、半側空間無視を評価する検査バッテリーで、Wilson らが1987年に開発した。机上で行う従来型の下位検査と、日常生活場面を模した行動検査の2つの部分からなる。従来型は、抹消、線分二等分、模写などの紙と鉛筆を使う課題6つで、行動検査は、読みや仕分け、道順の確認など日常の活動を模した課題9つである。従来型の課題だけでは捉えにくい、日常生活での無視の影響を行動検査で補って評価する点に特徴があり、開発当初はリバーミード行動性無視検査と呼ばれた。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6806
    source: Wilson B, Cockburn J, Halligan P. Development of a behavioral test of visuospatial neglect. Arch Phys Med Rehabil. 1987;68(2):98-102
    doi: null
    pmid: '3813864'
    pmcid: null
    url: null
    source_license: 出版社（Elsevier、Archives of Physical Medicine and Rehabilitation）の標準的な利用条件（CC等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6807（Halligan et al. 1991、従来型6検査と行動課題9つの標準化研究）、SRC-6808（Grattan & Woodbury 2017、本文で両下位検査の構成を記述）
  uncertainty: 出典内の位置：同論文の抄録と方法（日常生活活動を題材にした9項目と、従来型の無視検査6つとの組み合わせ）。従来型6つ・行動検査9つの構成は、SRC-6807 の抄録と SRC-6808 の本文でも一致したため、個数は3点一致として書いた。得点の満点やカットオフ値は、3点でそろえた確認ができていないため書いていない。検査の項目文・課題の内容・刺激図形は写さず、下位検査の種類の呼び名だけを自作の文で記した。日本語版の有無と国内での実施状況は今回確認できていない。
  curriculum:
    kokushi: OT国試R6 専門分野 III 作業療法評価学 3 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-005
  domain: OE
  subdomain: 作業遂行の評価
  assertion:
    plain_statement_ja: AMPS（運動・プロセス技能評価）は、対象者が日常生活の課題を実際に遂行する様子を観察し、遂行の質を評価する観察型の評価法で、Fisher が開発した。評価では、本人が普段行っている課題の中から標準化された課題を選び（通常は2つ以上）、遂行中に観察できる運動技能とプロセス技能の質を、労力、効率、安全性、自立の観点から評定する。運動技能は16項目、プロセス技能は20項目からなる。評定結果は多面ラッシュ分析によって、課題の難しさと評価者の厳しさを調整した能力値に変換されるため、異なる課題を選んでも能力を比較できる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6809
    source: 'Fisher AG, Jones KB. Assessment of Motor and Process Skills. Vol. 1: Development, Standardization, and Administration Manual. 7th ed. Fort Collins, CO: Three Star Press; 2010'
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（Three Star Press、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6810（Fisher 1993、AMPS 運動尺度の開発論文）、SRC-6811（Doble et al. 1999、本文で AMPS の枠組みを記述）、SRC-6812（吉川ひろみ、科研費研究成果。国内導入の経緯）
  uncertainty: 出典内の位置：同マニュアル第1巻の序章（観察による遂行の質の評価、課題の選択、トップダウンの位置づけ。同巻の序章本文は開発元の公開資料で確認した）。運動技能16項目・プロセス技能20項目と、2課題以上の観察、労力・効率・安全・自立の観点、多面ラッシュ分析による調整は、SRC-6811 の本文でも同じ内容であることを確かめた。AMPS の実施には、認定評価者になるための講習会の受講と、評定の較正（キャリブレーション）が前提になる。国内では、科研費の研究成果（SRC-6812）に、実施には主催団体の5日間の講習会での認定が必要で、国内初の講習会が2000年に広島で開かれた記録がある。技能項目の文や評定基準の文は写していない。
  curriculum:
    kokushi: OT国試R6 専門分野 III 作業療法評価学 5 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-007
  domain: OE
  subdomain: 学校機能の評価
  assertion:
    plain_statement_ja: 学校機能評価（SFA）は、小学校段階の児童を対象に、学校生活への参加と機能的な課題の遂行を評価する基準準拠型の評価で、Coster らが1998年に開発した。学業そのものではなく、学業や学校生活を支える非学業的な機能活動を対象とし、教師など児童をよく知る学校関係者が評定する。構成は3つの部分からなる。第1部では、教室、運動場や休み時間、登下校の移動、トイレ、場面の移行、食事など、学校の主要な6つの場面への参加の程度をみる。第2部では、身体的な課題と認知・行動的な課題について、現在提供されている支援の量を、大人による援助と、用具や環境の工夫などの適応に分けてみる。第3部では、移動や姿勢の保持と変換、教材の使用、食事、衛生、衣服の管理、機能的なコミュニケーションなど、具体的な活動の遂行をみる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6813
    source: 'Coster WJ, Deeney T, Haltiwanger J, Haley SM. School Function Assessment: User''s Manual. San Antonio, TX: The Psychological Corporation; 1998'
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 検査マニュアル（The Psychological Corporation、現 Pearson。CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6814（Davies et al. 2004、抄録で3つの主セクションを確認）、SRC-6815（Daunhauer et al. 2014、本文で3部の構成と対象学年を記述）
  uncertainty: 出典内の位置：同マニュアルの構成（参加、課題支援、活動遂行の3部、対象は幼稚園から第6学年まで）。3部の構成と参加の6場面は、SRC-6814 の抄録と SRC-6815 の本文でも同じ内容であることを確かめた。第3部の尺度の数については資料により数え方が異なる（18尺度とする資料と21尺度とする資料がある）ため、カードには書いていない。評定の段階数などの数値も3点でそろっていないため書いていない。検査の項目文・評定文は写さず、構成の呼び名だけを自作の文で記した。日本語版の有無は今回確認できていない。
  curriculum:
    kokushi: OT国試R6 専門分野 III 作業療法評価学 5 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OB-004
  domain: OB
  subdomain: 関節リウマチの関節保護
  assertion:
    plain_statement_ja: 関節リウマチのある人への作業療法では、関節に負担をかける使い方を避けて関節を守る方法（関節保護）を、実際の生活動作の中で本人に練習してもらいながら指導する。関節保護の指導は、変形を促す方向の力を避けることや、補助具の使い方の練習と組み合わせて行われる。関節リウマチの自己管理に対する作業療法を対象とした混合研究法の系統的レビュー（対象論文39編）では、患者教育と行動変容のプログラム、特に関節保護教育の集団セッションについて、疼痛と機能の改善を支持する良好な根拠があるとされた。ただし、その改善は長期（24か月を超える期間）にはつながらなかった。スプリントと補助具については、得られた根拠は限られていた。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6821
    source: 'Gavin JP, Rossiter L, Fenerty V, Leese J, Adams J, Hammond A, Davidson E, Backman CL. The impact of occupational therapy on the self-management of rheumatoid arthritis: a mixed methods systematic review. ACR Open Rheumatol. 2024;6(4):214-249'
    doi: 10.1002/acr2.11650
    pmid: '38332322'
    pmcid: PMC11016568
    url: null
    source_license: CC BY-NC 4.0（ACR Open Rheumatology、Wiley、American College of Rheumatology）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：抄録の Results・Conclusion と本文（収載研究の介入内容の表で、関節保護の原則と変形を促す力を避けることの提示、関節保護と補助具の練習を組み合わせたセッション構成が記載された研究を含む）。書誌・DOI・PMID・PMCID は PubMed と PMC の本文で照合した（2026-12-07）。分割案の主出典候補だった関節リウマチ診療ガイドラインは、最新版が2024改訂（日本リウマチ学会 編、診断と治療社、2024年、ISBN 978-4-7878-2633-6）であることを出版社・書誌情報で確認したが、本文（書籍）が公開されておらず関節保護の記載を本文で確かめられなかったため、本カードの出典には使っていない（(c) 参照）。関節保護の個別の原則（どの関節をどう使うかの一覧）は本文の表を写さず、枠組みと根拠の強さだけを記した。関節リウマチの病態・薬物治療は医学カードを参照。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OB-005
  domain: OB
  subdomain: 脳卒中後の課題指向型訓練
  assertion:
    plain_statement_ja: 脳卒中後の上肢に対する課題指向型訓練（反復課題訓練）は、日常生活で実際に使う課題そのものを課題特異的な運動活動として、1回の訓練の中で反復して能動的に練習する方法である。脳卒中後の機能能力に対する反復課題訓練のコクランレビュー（33試験、参加者1,853人）では、反復課題訓練により腕の機能と手の機能が改善するという質の低い根拠が示された。効果は訓練の種類、訓練量、発症からの時期によって変わらなかった。作業療法では、本人の生活で必要な課題を選んで反復練習し、日常生活の場面でも麻痺側上肢を使うことにつなげる進め方が、この訓練の枠組みになる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6820
    source: French B, Thomas LH, Coupe J, McMahon NE, Connell L, Harrison J, Sutton CJ, Tishkovskaya S, Watkins CL. Repetitive task training for improving functional ability after stroke. Cochrane Database Syst Rev. 2016;11(11):CD006073
    doi: 10.1002/14651858.CD006073.pub3
    pmid: '27841442'
    pmcid: PMC6464929
    url: null
    source_license: Cochrane Database of Systematic Reviews（Wiley）。PMC 収載のフリー記事だが、CC等のオープンライセンスの表示は確認できなかった
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-4431（日本脳卒中学会 脳卒中ガイドライン委員会 編『脳卒中治療ガイドライン2021〔改訂2025〕』）：OB-001 が同じ出典で、上肢の課題指向型の訓練を含む脳卒中後の作業療法の枠組みを扱っている
  uncertainty: 出典内の位置：抄録の Background（反復課題訓練の定義）、Main results（33試験・1,853人、腕の機能の標準化平均差0.25［95%信頼区間0.01〜0.49、11研究・749人］、手の機能の標準化平均差0.25［95%信頼区間0.00〜0.51、8研究・619人］、いずれも質の低い根拠。訓練の種類・量・時期による効果の修飾なし）。書誌・DOI・PMID・PMCID は PubMed で照合した（2026-12-07）。多くの試験でバイアスのリスクが不明確とされ、根拠の質は低い〜中等度にとどまる。拘束を伴う特定の方法である CIMT は OB-002 が扱い、本カードは課題指向型訓練一般に限る。脳卒中治療ガイドライン2021〔改訂2025〕の本文は公開されておらず、本カードの主張はコクランレビューの本文（抄録）で確かめた範囲に限る。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ON-005
  domain: 'ON'
  subdomain: 注意障害への対応
  assertion:
    plain_statement_ja: 外傷性脳損傷や脳卒中後の注意障害に対しては、注意そのものに直接働きかける訓練（直接的注意訓練）と、課題の遂行を高めて日常生活への般化を促すメタ認知方略訓練とを組み合わせて行うことが、亜急性期以降の回復段階における実践標準（Practice Standard）とされている。注意過程訓練（APT）は、注意の要素ごとに段階づけられた多段階の訓練プログラムとして作られたものである。あわせて、環境の調整や外的な支援・補助の導入も、特に自宅環境へ戻る段階ではリハビリテーションプログラムの重要な要素とされる。
    condition:
      region: 日本
      対象: 作業療法士の学生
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
    corroboration: SRC-6822（Michel JA, Mateer CA. Attention rehabilitation following stroke and traumatic brain injury. A review. Eura Medicophys. 2006;42(1):59-67）：注意過程訓練は亜急性期以降では実践標準として受け入れられていること、環境の調整・方略の導入・外的な支援や補助がプログラムの重要な要素であること。SRC-6824（Sohlberg MM, Mateer CA. Effectiveness of an attention-training program. J Clin Exp Neuropsychol. 1987;9(2):117-130）：APT は階層的で多段階の訓練プログラムとして設計されたこと
  uncertainty: 出典内の位置：主出典の注意障害の治療に関する推奨（直接的注意訓練とメタ認知方略訓練の併用が実践標準）と抄録の Conclusions（注意障害への介入が実践標準に含まれること）。推奨文の内容は、主出典の本文を再掲したカナダ脳卒中ベストプラクティス推奨のエビデンス表でも照合した（2026-12-07）。裏づけ SRC-6822・SRC-6824 の書誌・PMID は PubMed で照合した。APT の新しい状況や機能的能力への般化は裏づけレビューでも不明確とされており、本カードでは効果の大きさは主張していない。Cicerone らの系統的レビューの続編（2015年以降の文献を対象とする更新版）は 2026-12-07 の確認では公表を確認できず、現行の最新版は本出典（2019年、2009〜2014年の文献が対象）のままである（(e) 参照）。高次脳機能障害そのものの病態・診断は医学カードを参照。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ON-006
  domain: 'ON'
  subdomain: 記憶障害への代償手段
  assertion:
    plain_statement_ja: 外傷性脳損傷や脳卒中後の軽度の記憶障害に対しては、記憶方略訓練が実践標準（Practice Standard）とされ、その中には、視覚イメージや連合の技法のような内在化した方略と、ノート（メモリーノート）や電子的な技術のような外的な記憶の代償手段の使用が含まれる。重度の記憶障害に対しては、外的な代償手段を機能的な活動へ直接結びつけて使うことが実践指針（Practice Guideline）として推奨される。重度の記憶障害のある外傷性脳損傷の人では、誤りの少ない学習（エラーレス学習）の技法が、特定の技能や知識の学習には有効でありうるが、新しい課題への転移や記憶の問題全体の軽減は限られるとされ、実施選択肢（Practice Option）の位置づけである。
    condition:
      region: 日本
      対象: 作業療法士の学生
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
  uncertainty: 出典内の位置：主出典の Table 4（記憶障害の治療に関する推奨）。軽度記憶障害への記憶方略訓練（将来の予定の記憶と日常課題の想起の2件）が実践標準、重度記憶障害への外的な代償手段の機能的活動への直接の適用が実践指針、重度記憶障害（外傷性脳損傷）への誤りの少ない学習が実施選択肢とされている。本文の当該表は、本文を再掲した二次資料（カナダ脳卒中ベストプラクティス推奨のエビデンス表、ASHA のエビデンスマップ）でも同じ内容で照合した（2026-12-07）。メモリーノートの記録様式や訓練手順の細部は本カードに写していない。Cicerone らの続編（2015年以降の更新版）は公表を確認できず、本出典が現行の最新版である。高次脳機能障害そのものの病態・診断は医学カードを参照。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ON-008
  domain: 'ON'
  subdomain: 失語症のコミュニケーション支援
  assertion:
    plain_statement_ja: 失語症のある人とのコミュニケーションでは、本人だけでなく、家族やスタッフなどの会話の相手（コミュニケーションパートナー）を支援の対象に含める。パートナーが失語症のある人のコミュニケーションを助ける技能を身につけるための訓練（コミュニケーションパートナー訓練）については、更新された系統的レビュー（対象25編）で、対象となった全ての研究がパートナー訓練による肯定的な変化を報告し、それ以前のレビューと合わせた56研究でも肯定的な結果が報告されている。このレビューは、慢性期の失語症のある人のコミュニケーションを助けるパートナーの技能を高めるために、パートナー訓練を行うべきであるとする従来の推奨を変える必要はないと結論している。一方、急性期の失語症への推奨を広げるには、さらに質の高い研究が必要とされている。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6823
    source: 'Simmons-Mackie N, Raymer A, Cherney LR. Communication partner training in aphasia: an updated systematic review. Arch Phys Med Rehabil. 2016;97(12):2202-2221.e8'
    doi: 10.1016/j.apmr.2016.03.023
    pmid: '27117383'
    pmcid: null
    url: null
    source_license: 出版社（Elsevier）の標準的な利用条件（オープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6023（Cicerone KD et al. 2019）：左半球損傷後の言語障害への介入が実践標準に含まれること。SRC-4431（脳卒中治療ガイドライン2021〔改訂2025〕）：OB-001 が同じ出典で脳卒中後のリハビリテーションの枠組みを扱っている
  uncertainty: 出典内の位置：抄録の Study selection（全文精査25編）と Conclusions（全25編が肯定的な変化を報告し、2つの系統的レビューを通じた56研究でも肯定的、慢性期の失語症に対するパートナー訓練の推奨は変更なし、急性期については質の高い研究がさらに必要）。書誌・DOI・PMID は PubMed で照合した（2026-12-07）。会話の環境調整の個別の手法（話しかけ方の一覧など）は抄録で確かめられる範囲を超えるため本カードには含めず、パートナー訓練の枠組みと根拠に限った。分割案の主出典候補だった脳卒中治療ガイドライン2021〔改訂2025〕は本文が公開されておらず、失語症のコミュニケーション支援の記載を本文で確かめられなかったため裏づけにとどめた。失語症そのものの病態・分類は医学カードを参照。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OM-006
  domain: OM
  subdomain: 社会生活技能訓練（SST）
  assertion:
    plain_statement_ja: 社会生活技能訓練（SST）は、社会生活に必要な対人技能を、行動療法の手法で段階的に学ぶ心理社会的介入である。進め方は、本人の希望に沿って練習課題（目標とする場面）を決め、場面を設定してスタッフが手本を示し（モデリング）、本人がロールプレイで練習し、良かった点への正のフィードバックと、さらによくする点の検討を受けて、必要に応じて手本を見直してもう一度ロールプレイを行い、最後に練習したことを実際の生活場面で実行する宿題を設定し、次回にその報告を受けてほめる、という流れを繰り返す。宿題とその振り返りが、訓練場面で学んだ技能を生活場面へ般化させる仕組みになっている。効果については、無作為化比較試験のメタ解析で、技能の習得や遂行に基づく技能、地域生活機能への中程度の効果が示されている一方、Cochrane レビューでは通常ケアとの比較で社会機能等に有利な結果が得られたものの根拠の質は非常に低く、話し合いの集団との比較では差がなかったとされており、裏づけは限定的である。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6840
    source: Almerie MQ, Okba Al Marhi M, Jawoosh M, Alsabbagh M, Matar HE, Maayan N, Bergman H. Social skills programmes for schizophrenia. Cochrane Database Syst Rev. 2015;(6):CD009006
    doi: 10.1002/14651858.CD009006.pub2
    pmid: '26059249'
    pmcid: null
    url: null
    source_license: 出版社（John Wiley & Sons）の標準的な利用条件（オープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6841（長崎県の支援の手引き。本文で、ウォーミングアップ、宿題の報告と正のフィードバック、練習課題と場面の設定、予行演習のロールプレイ、良かった点をほめること、よくする点の検討とモデリング、再ロールプレイ、宿題の設定、振り返りという基本的な進め方を確認した）、SRC-6842（Kurtz & Mueser 2008 のメタ解析。22研究・1,521人を対象に、内容習得への大きな効果、遂行に基づく技能と地域生活機能への中程度の効果を確認した）
  uncertainty: 3点の構成：Cochrane レビュー（SRC-6840。モデリング、ロールプレイ、社会的な強化を中心とする臨床場面の介入と、宿題の設定による実生活への適用が重視される旨の背景記述と、効果の評価）、公的機関の実践手引き（SRC-6841。手順の本文確認）、メタ解析（SRC-6842。効果の裏づけ）の3点。SRC-6841 は高次脳機能障害の通所事業所向けの手引きであり、統合失調症そのものを対象とした資料ではないため、手順の骨格の裏づけに限って用い、対象疾患の位置づけは SRC-6840 と SRC-6842 に拠った。統合失調症治療ガイドライン等の学会文書は、本文を読める形で確保できなかったため点に数えていない。統合失調症の病態・薬物治療は医学カードを参照し、認知リメディエーションは OM-003 を参照する。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OM-008
  domain: OM
  subdomain: 精神障害のある人の地域移行支援
  assertion:
    plain_statement_ja: 精神障害のある人の地域移行支援は、「精神障害にも対応した地域包括ケアシステム」の考え方に基づく。すなわち、本人の意向を尊重しながら、医療、障害福祉・介護、住まい、社会参加（就労など）、地域の助け合い、教育といった地域の基盤を包括的に確保し、精神障害のある人が地域の一員として安心して自分らしい暮らしができる地域づくりを目指すものである。精神病床の長期入院患者の地域生活への移行は、精神科病院や地域の援助事業者の努力だけでは限界があるため、自治体を中心に地域の保健・医療・福祉が一体的に取り組むこととされ、障害福祉計画では長期入院患者数や退院後の地域生活日数に関する目標が置かれる。実際の移行は、障害者総合支援法の地域移行支援（入院中からの住居の確保に向けた相談、外出への同行、障害福祉サービスの体験的な利用や宿泊の支援、関係機関との連絡調整）を入口とし、退院後は自立生活援助（定期・随時の訪問と対応）や地域定着支援（常時の連絡体制と緊急時の対応）へつないで地域生活の継続を支える流れで進められ、市町村、保健所、精神保健福祉センター、医療機関、障害福祉サービス事業所などが連携する。作業療法は、この流れの中で、退院前からの日常生活・社会生活に関する技能の評価と練習、退院後の生活の場における活動と参加の支援を担う。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5851
    source: 精神障害にも対応した地域包括ケアシステムの構築に係る検討会. 「精神障害にも対応した地域包括ケアシステムの構築に係る検討会」報告書 ―誰もが安心して自分らしく暮らすことができる地域共生社会の実現を目指して―. 令和3年3月18日
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-6848（障害福祉サービス等の基本的な指針。精神病床における長期入院患者の地域生活への移行には自治体を中心とした地域精神保健医療福祉の一体的な取組が必要であること、精神障害にも対応した地域包括ケアシステムの構築に関する目標値の枠組みを確認した）、SRC-6847（厚生労働省の説明資料。地域移行支援、自立生活援助、地域定着支援を組み合わせて地域生活への移行と継続を支援すること、各サービスの内容と、市町村・保健所・精神保健福祉センター等の連携を確認した）
  uncertainty: 3点の構成：検討会報告書（SRC-5851、既存登録）、基本的な指針（告示、SRC-6848）、厚生労働省の施策説明資料（SRC-6847）の、互いに異なる政府公表文書3点。本文書群は制度と支援の流れを示すもので、作業療法士固有の役割の明細は制度文書の範囲を超えるため、主張の最後の作業療法の位置づけは、退院前後の生活技能の評価・練習と活動・参加の支援という一般的な範囲にとどめた。数値目標の具体的な値は、計画期間に依存するため本カードには書いていない。就労支援の制度面は OI-004 と OM-002 を、精神科訪問看護の枠組みは看護の MH-005（第2陣）を参照する。
  curriculum:
    kokushi: OT国試R6 専門分野 V 地域作業療法学 1 基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OL-005
  domain: OL
  subdomain: 回想法・音楽療法の位置づけ
  assertion:
    plain_statement_ja: 回想法と音楽療法は、認知症の人への非薬物療法として位置づけられる個別の心理社会的介入である。回想法は、写真や音楽などの具体的な手がかりを用いて、過去の出来事や経験を他者と語り合う介入であり、認知症疾患診療ガイドライン2026では、過去の人生の歴史に焦点を当て、聞き手が受容的・共感的・支持的に傾聴を通じて心を支えることを目的とし、認知機能の改善やうつの改善の効果が報告されているとされる。音楽療法は、音楽を聴く、歌う、楽器を演奏する、リズムに合わせて体を動かすなどの方法を組み合わせて行われ、同ガイドラインでは、歌唱や演奏を伴う能動的な音楽療法について、認知機能の改善や不安・うつの軽減、生活の質の改善が報告されているとされる。ただし効果の裏づけの範囲は限られる。回想法の Cochrane レビューの要約では、効果は小さく実施の形態や場面によって異なり、認知への効果は介入直後の小さなものにとどまり、集団で行う場合はコミュニケーション、個別で行う場合は気分との関連が示された。音楽を用いた介入の Cochrane レビュー（22研究）では、施設で暮らす人に5回以上の介入を行うと抑うつ症状の軽減と全体的な行動の問題の改善がおそらく得られる一方、認知や興奮・攻撃への効果は乏しく、根拠の質は低いものから中程度のものにとどまった。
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
    corroboration: SRC-6843（O'Philbin ら 2018。回想法の Cochrane レビュー（22研究・1,972人）の要約論文で、効果が小さく形態・場面で異なることを確認した）、SRC-6844（van der Steen ら 2018。音楽を用いた介入の Cochrane レビュー（22研究）で、抑うつ症状と全体的な行動の問題への効果と、認知・興奮への効果の乏しさ、根拠の質の範囲を確認した）
  uncertainty: 3点の構成：認知症疾患診療ガイドライン2026（SRC-6043、既存登録）、回想法の系統的レビュー（SRC-6843）、音楽療法の系統的レビュー（SRC-6844）の3点。ガイドライン2026の非薬物療法の概説（回想法・音楽療法の定義と報告されている効果）は、同ガイドラインを引用した公開の解説資料で該当頁（p.67-68 付近）の記載を確認したが、書籍本文の逐語照合は未了である（OL-001 と同じ事情で、未解決事項にも記載）。効果の主張は、ガイドラインの「報告されている」という記載の範囲と、2件の Cochrane レビューの結論の範囲に限った。BPSD への非薬物療法優先の総論は OL-001 を参照する。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OL-006
  domain: OL
  subdomain: 軽度認知障害への予防的な関わり
  assertion:
    plain_statement_ja: 軽度認知障害（MCI）のある人への予防的な関わりは、認知症の発症リスクを修飾することを狙いとし、生活習慣病の予防・管理と健康的な生活習慣の維持を土台に、身体活動、認知機能の訓練、食事などの生活面への介入を組み合わせて行う位置づけである。認知症疾患診療ガイドライン2026では、MCI もしくはその前段階の人について、運動療法、認知機能訓練、音楽療法、多因子介入などに一定の認知機能の改善効果が報告されており、活用が推奨されるとされる。WHO の認知機能低下と認知症のリスク低減ガイドライン（2019）では、身体活動は認知機能が正常な成人には強く推奨されるのに対し、MCI の成人では根拠の質が低く条件付きの推奨にとどまり、認知訓練と地中海式に近い食事は MCI の人にも提示してよいとされる。複数の生活要因へ同時に働きかける多因子介入については、認知症のリスクを持つ高齢者1,260人を対象とした2年間の無作為化比較試験（FINGER）で、食事、運動、認知訓練、血管リスクの管理を組み合わせた介入により認知機能の維持・改善が示唆されている。作業療法の関わりは、これらの介入を本人の日常生活の活動と参加の中に組み込み、活動の維持を支える点にある。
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
    corroboration: SRC-6845（WHO ガイドライン 2019。身体活動について、正常認知の成人への強い推奨と MCI の成人への条件付き推奨（根拠の質は低い）、認知訓練と地中海式に近い食事の位置づけを、推奨一覧の本文で確認した）、SRC-6846（Ngandu ら 2015、FINGER 試験。多因子介入による認知機能の維持・改善の示唆を確認した）
  uncertainty: 3点の構成：認知症疾患診療ガイドライン2026（SRC-6043、既存登録）、WHO ガイドライン（SRC-6845）、多因子介入の無作為化比較試験（SRC-6846）の3点。ガイドライン2026の MCI に関する記載は、同ガイドラインを引用した公開の解説資料で該当頁（p.139-156 付近）の記載を確認したが、書籍本文の逐語照合は未了である（未解決事項にも記載）。FINGER の対象は認知症リスクを持つ高齢者一般であり、MCI と診断された人に限った試験ではないため、多因子介入の裏づけの位置づけにとどめた。具体的な運動量などの数値は、資料間で条件が異なるため3点で一致を確認できず、本カードには書いていない。認知症そのものの診断・治療は医学カードを、介護予防の枠組みは OL-003 を参照する。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-005
  domain: OD
  subdomain: 子どもの感覚面の評価
  assertion:
    plain_statement_ja: 子どもの感覚処理の特徴は、Dunn の感覚処理モデルで整理できる。このモデルでは、感覚刺激に気づいて反応するまでの神経学的な閾値（高い・低い）と、刺激への対処の仕方である自己調整の方略（受動的・能動的）の組み合わせから、低登録、感覚探求、感覚過敏、感覚回避の4つの基本的なパターンが示される。Sensory Profile は、このモデルに基づき、日常生活の中で子どもが感覚刺激にどう反応するかを保護者等の回答で捉える質問紙式の評価であり、得られたパターンを、家庭や学校などの生活場面での子どもの行動の理解や、日常の流れ（ルーティン）や環境の調整を考える手がかりへ読み替えることが、評価の使い方である。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6860
    source: Dunn W. Supporting children to participate successfully in everyday life by using sensory processing knowledge. Infants & Young Children. 2007;20(2):84-101
    doi: 10.1097/01.IYC.0000264477.05076.5d
    pmid: null
    pmcid: null
    url: null
    source_license: Wolters Kluwer Health / Lippincott Williams & Wilkins（CC等のオープンライセンスの表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6861（Shahbazi & Mirzakhani 2021 の系統的レビュー。本文で Dunn のモデル（神経学的閾値と自己調整の交わりから登録・探求・過敏・回避の4パターンが生じること）と、Sensory Profile 2 が保護者・教師回答式の質問紙であることを確認した）
  uncertainty: 出典内の位置：主出典の「Dunn's Model of Sensory Processing」の節（1,000人を超える子どものデータに基づくモデルの提示、4パターンの定義）と、感覚処理の知識を自然な文脈と日常の流れの中で使うことを論じた後半部分。分割案の主出典候補だった成書 Dunn W. Sensory Profile（1999）の本文は読めなかったため、成書は主出典にも点数にも数えず、モデルの原著者自身による総説論文（本文を確認）を主出典に置き換えた。日本版（SP感覚プロファイル、日本文化科学社、2015年、日本版監修 辻井正次）の存在と構成は出版社の公表ページで確認したが、ウェブ解説は点に数えないため裏づけには使っていない。検査の項目文・項目数・採点の数値は書いていない。モデルの初出は Dunn（1997）。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法評価学 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-006
  domain: OD
  subdomain: 医療的ケア児・重症心身障害児への作業療法
  assertion:
    plain_statement_ja: 医療的ケア児とは、日常生活及び社会生活を営むために恒常的に医療的ケア（人工呼吸器による呼吸管理、喀痰吸引その他の医療行為）を受けることが不可欠な児童をいう。医療的ケア児及びその家族に対する支援は、医療、保健、福祉、教育、労働等の関係機関が緊密に連携して切れ目なく行われ、保護者の意思を最大限に尊重することなどが、医療的ケア児支援法の基本理念に定められ、都道府県には相談支援や関係機関との連絡調整を行う医療的ケア児支援センターが置かれる。作業療法を含むリハビリテーションの関わりでは、座位保持が困難な子どもが多いことから、食事や日常生活の場面で姿勢を保つための座位保持装置や車椅子の座位保持機能の活用が支援の要素となり、子どもの活動と家族の生活を支える。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6862
    source: 医療的ケア児及びその家族に対する支援に関する法律（令和3年法律第81号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/503AC0000000081
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-6863（こどものシーティング ―現状と課題― 最終報告書。医療的ケア児の多くが座位保持困難な児童であり座位保持装置が不可欠であること、セラピスト（主に理学療法士・作業療法士）が製作や訪問リハビリテーションに関わることを本文で確認した）
  uncertainty: 出典内の位置：法令は e-Gov 法令検索の現行条文で確認した（第1条 目的、第2条 定義、第3条 基本理念、第14条 医療的ケア児支援センター）。法令そのものは作業療法の手技を定めるものではないため、姿勢と活動の支援の部分は裏づけ資料（SRC-6863）の本文の範囲に限って書いた。制度の枠組みそのもの（看護側の1枚）は CD-005 が扱い、本カードは作業療法の関わりに限る。個別の姿勢保持の手技や訓練の効果は本カードでは主張しない。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-007
  domain: OD
  subdomain: 発達障害のある子どもの保護者支援
  assertion:
    plain_statement_ja: ペアレント・トレーニングは、発達障害のある子どもの保護者を対象とする家族支援の一つで、保護者が子どもの行動の捉え方と関わり方を学ぶプログラムである。厚生労働省の障害者総合福祉推進事業で作成された実践ガイドブックでは、子どものよい行動に注目してほめること、伝わりやすい伝え方を工夫することなど、行動への対応の原則を、講義とグループワークで学び、各家庭で課題として実践して次回に実施結果を参加者同士で共有する進め方が示されている。プログラムは地域の支援機関で実施され、作業療法士を含む支援者は、家庭での関わりの工夫を保護者と共有する立場で関わる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6864
    source: 一般社団法人日本発達障害ネットワーク JDDnet事業委員会（作成）、日本ペアレント・トレーニング研究会（協力）. ペアレント・トレーニング実践ガイドブック（令和元年度障害者総合福祉推進事業）. 2020年3月31日発行
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/12200000/000653549.pdf
    source_license: 厚生労働省・国立障害者リハビリテーションセンターのウェブサイトで公表（オープンライセンスの表示を確認できず）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：第3章「発達障害支援におけるペアレント・トレーニング」（ペアレント・トレーニングとは、基本プラットフォーム、グループワーク）と、各地の実践例（各回のテーマと進め方：行動を見てみよう、ほめ方を考えてみよう、伝え方を考えてみよう等）。ガイドブック本文（PDF）で確認した（2026-12-07）。本カードはプログラムの考え方と進め方の記述にとどめ、保護者支援の効果そのものは主張しない（効果を書く場合は臨床研究か公的な評価を別途出典にする必要がある）。個別プログラム（精研・まめの木、奈良式、肥前式、鳥取大学式等）の名称と特徴はガイドブックの表に挙げられているが、本カードでは列挙しない。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 背景因子等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-008
  domain: OD
  subdomain: 発達性協調運動障害（DCD）への支援
  assertion:
    plain_statement_ja: 発達性協調運動障害（DCD）のある子どもへの介入について、欧州小児障害学会（EACD）が主導した国際的な臨床実践推奨（2019）では、介入を行う場合は、活動指向型・参加指向型のアプローチを用いることが推奨されている。これらは、セルフケア、遊び、余暇・スポーツ、学習課題などの日常生活活動そのものを介入の対象とし、練習の成果が家庭や学校など子どもが実際に活動する環境での日常生活機能や参加へ般化することを目指すもので、家族や教師などの関わりと環境面の支援を含めて行うこととされる。推奨は全部で35件あり、定義・診断・評価・介入・心理社会的な側面を扱う。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-3835
    source: Blank R, Barnett AL, Cairney J, et al. International clinical practice recommendations on the definition, diagnosis, assessment, intervention, and psychosocial aspects of developmental coordination disorder. Dev Med Child Neurol. 2019;61(3):242-285
    doi: 10.1111/dmcn.14132
    pmid: '30671947'
    pmcid: PMC6850610
    url: null
    source_license: CC BY-NC-ND（© 2019 The Authors、Wiley / Mac Keith Press）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：推奨本文の介入の節（R22：活動指向型・参加指向型アプローチの推奨とその説明。ADL・遊び・余暇・学習課題を対象とすること、環境の文脈への般化、家族・教師・環境支援の関与）と、抄録（推奨は35件、文献レビューに基づくものと専門家合意に基づくものからなること）。本文（オープンアクセスの刊行版 PDF）で確認した（2026-12-07）。推奨文書には有効期限（次回改訂まで、最長で2022年12月31日）とあり、改訂版の有無は確認できなかったため、その旨をここに残す。CO-OP そのものの方法は OD-002 が扱い、本カードは DCD の疾患別の支援に限る。診断基準そのものは医学カードを参照する。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OI-005
  domain: OI
  subdomain: 自動車運転の再開の判断に関わる評価
  assertion:
    plain_statement_ja: 自動車運転の再開の判断に関わる評価では、まず道路交通法における「一定の病気等」による免許の取消し・停止の条件に該当しないことが前提となり、そのうえで運転適性基準に達しているかが問われる。医療機関では、医師を中心に、作業療法士等の医療技術職が身体機能（運動および感覚機能）と認知機能・神経心理学的検査による評価を行い、可能であればドライビングシミュレーターなどの機器や実車による評価も組み合わせる。これらの評価結果をもとに、安全な運転が可能な状態かどうかについて医師が総合的に判断する。運転許可の法的な判断権限は公安委員会にあり、医療機関の役割は、公安委員会への提出に必要な診断書の作成に関わることや、運転に関する適切な指導を行うことである。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6866
    source: 一般社団法人日本作業療法士協会 運転と作業療法委員会. 押さえておきたい！運転再開支援の基礎 ―これから運転再開支援に取り組む作業療法士のためのミニレクチャー（高次脳機能障害者を中心に）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.jaot.or.jp/files/page/draive/draive-untensaikaisiennokiso.pdf
    source_license: 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6066（栗山ら 2024。医療機関で作業療法士が神経心理学的検査とドライビングシミュレーターによる評価を組み合わせて実施し、結果を総合して医師に報告する実践報告）
  uncertainty: 出典内の位置：協会資料の「インテーク」と「『一定の病気等』の交通法規」の節（運転許可の法的権限は公安委員会にあること、医療機関の役割、身体機能・認知機能・神経心理学的検査等とシミュレーター・実車評価の位置づけ、医師による総合判断）。本文（PDF）で確認した（2026-12-07）。評価の合否に関する数値基準は、原典で確かめられたものがないため書いていない。制度面の総論（臨時適性検査と公安委員会の判断の仕組み）は RM-008 に置くこととされており、本カードは作業療法の評価とそのつなぎに限る。OI-003 は支援の役割と範囲の1枚で、本カードは判断に関わる評価の1枚である。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OI-006
  domain: OI
  subdomain: 服薬管理・金銭管理の自立支援
  assertion:
    plain_statement_ja: 服薬管理と金銭管理は、手段的日常生活活動（IADL）の中でも認知機能と結びつきが強い項目で、認知機能の低下に伴い、他の IADL より早い段階から自立が難しくなりやすい。地域在住の認知症高齢者へのリハビリテーションでは、まず各 IADL について準備から終了までの遂行の様子を詳しく観察し、障害されている部分は課題を単純化・細分化するなどの支援を試み、残存している部分は習慣的に続けられるよう過介助を避けて自律性を促すことが基本となる。あわせて、引き出しにラベルを貼るといった環境調整や、日課の構造化など介護者への働きかけを組み合わせる介入が、訪問作業療法の実践として報告されている。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6867
    source: 田平隆行. 地域在住認知症高齢者の手段的日常生活活動に対するリハビリテーション. 精神神経学雑誌. 2022;124(10):717-724
    doi: null
    pmid: null
    pmcid: null
    url: https://journal.jspn.or.jp/Disp?style=ofull&vol=124&year=2022&mag=0&number=10&start=717
    source_license: 日本精神神経学会（精神神経学雑誌、CC等のオープンライセンスの表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6064（Lawton & Brody 1969。服薬管理と金銭管理が IADL 尺度の8領域に含まれることの原著。OI-001 が本籍）
  uncertainty: 出典内の位置：総説本文の「地域在住高齢者および認知症者のIADL」の節（服薬管理・金銭管理が認知的要因と強く関連し、軽度認知障害の段階から障害されやすいこと）と、「IADLへの戦略的リハビリテーション」の節（遂行の観察、単純化・細分化、過介助を避ける教示、環境調整と介護者へのアプローチを含む訪問作業療法の報告）。本文（学会誌の公開全文）で確認した（2026-12-07）。環境調整等の介入で介護者負担が軽減した等の効果の記述は原著研究（Dooley ら、Gitlin ら）の紹介に基づくもので、本カードでは効果の主張としては書かず、実践の報告の範囲にとどめた。具体的な代償手段の製品名や数値基準は書いていない。IADL の評価尺度そのものは OI-001・OI-002 が扱う。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OI-007
  domain: OI
  subdomain: 退院前の家庭訪問と環境評価
  assertion:
    plain_statement_ja: 退院前訪問指導は、診療報酬の医科点数表に退院前訪問指導料（B007、580点）として位置づけられている。入院期間が1月を超えると見込まれる患者の円滑な退院のため、患家を訪問し、患者またはその家族等に対して退院後の在宅での療養上の指導を行った場合に、入院中1回に限り算定する。ただし、入院後早期（入院後14日以内）に訪問指導を行い、かつ在宅療養に向けた最終調整を目的として再度訪問指導を行う場合に限り、2回分を算定できる。訪問では、患者の病状、患家の家屋構造、介護力等を考慮しながら指導を行い、指導に要した交通費は患家の負担とする。作業療法士は、この訪問で退院後の住環境や生活動線を評価し、療養上の指導を行う職種の一つとして関わる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6868
    source: 厚生労働省. 診療報酬の算定方法（平成20年3月5日 厚生労働省告示第59号、現行版）医科診療報酬点数表 B007 退院前訪問指導料
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（告示。著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：医科診療報酬点数表 B007 の区分と注（580点、入院中1回、入院後早期の訪問と最終調整の再度の訪問の場合に2回、交通費は患家負担）。数値（580点・1回・2回）は告示の本文で確認した（2026-12-07）。「入院後14日以内」「病状、患家の家屋構造、介護力等を考慮する」旨は、実施上の留意事項通知（医科診療報酬点数表に関する通知）の B007 の取扱いに基づく（通知は legal_basis B・GOV_JP。告示と通知で1枚にまとめた）。訪問で確認する生活動線・危険箇所の個別のチェック項目は、告示・通知には列挙がないため本カードには書いていない。PT 側の住宅環境評価の視点は LF-004 が扱い、本カードは退院時訪問指導の枠組みに限る。
  curriculum:
    kokushi: OT国試R6 専門分野 地域作業療法学 評価と支援
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OW-006
  domain: OW
  subdomain: 日常生活用具の給付と自助具
  assertion:
    plain_statement_ja: 障害者総合支援法に基づく日常生活用具給付等事業は、市町村が行う地域生活支援事業の必須事業の一つで、日常生活用具を必要とする障害者、障害児、難病患者等（難病患者等は政令に定める疾病に限る）を対象に、市町村長への申請と市町村の給付等の決定を経て用具が給付又は貸与される。給付の対象となる用具は、厚生労働大臣の告示（告示第529号）により、安全かつ容易に使用でき実用性が認められること、日常生活上の困難を改善し自立を支援し社会参加を促進すると認められること、製作・改良・開発に障害に関する専門的な知識や技術を要し日常生活品として一般に普及していないこと、という3つの要件をすべて満たし、かつ介護・訓練支援用具、自立生活支援用具、在宅療養等支援用具、情報・意思疎通支援用具、排泄管理支援用具、居宅生活動作補助用具の6つの用途のいずれかに該当するものと定められている。自助具は、このうち入浴、食事、移動等の自立生活を支援する自立生活支援用具に位置づけられるもので、選定では、本人が安全かつ容易に使えるか、日常生活上の困難の改善と自立の支援につながるかという告示の要件に照らして適合を確かめることが考え方の土台になる。具体的な種目は市町村が定めるため、給付の可否や対象は市町村ごとに異なる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6882
    source: 厚生労働省. 障害者の日常生活及び社会生活を総合的に支援するための法律第七十七条第一項第六号の規定に基づき厚生労働大臣が定める日常生活上の便宜を図るための用具（平成18年9月29日 厚生労働省告示第529号）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/hukushi_kaigo/shougaishahukushi/yogu/seikatsu.html
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-6883（厚生労働省ホームページ「日常生活用具給付等事業の概要」：事業の位置づけ（市町村の地域生活支援事業の必須事業）、対象者、実施主体（市町村）、申請方法、根拠（障害者総合支援法第77条第1項第6号））
  uncertainty: 出典内の位置：告示第529号の一「用具の要件」（イ・ロ・ハの3要件）と二「用具の用途及び形状」（イ〜ヘの6用途）。告示の本文は厚生労働省ホームページ「日常生活用具給付等事業の概要」の別紙として掲載された全文で確認した（2026-12-07）。告示は平成18年のもので、法令名は現行の「障害者の日常生活及び社会生活を総合的に支援するための法律」に読み替えられる。告示は用具の要件と用途の類型を定めるもので、個別の製品名や市町村ごとの種目・基準額は定めていない。自助具の適合の考え方は、告示の要件（安全かつ容易な使用、困難の改善と自立の支援）を選定の物差しとして自作の文で記したもので、特定の自助具の作製手順や適合判定の手順は本カードでは扱わない。介護保険の福祉用具貸与（13種目）は OW-003 を参照。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法治療学 義肢、装具、支援機器、自助具等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OU-004
  domain: OU
  subdomain: 作業療法管理学の構成
  assertion:
    plain_statement_ja: 作業療法管理学は、作業療法の実践の管理面を扱う領域で、令和6年版の理学療法士作業療法士国家試験出題基準では、専門分野（作業療法）の大項目の一つとして置かれ、その中項目は、職業倫理、職場管理、教育、法規・関連制度の4つから構成される。本カードはこの構成の一覧を示すにとどめ、各中項目の内容そのものは扱わない。法令に根拠のある医療安全や記録の決まりは、本カードには含めず、PT・OT共通の基盤として別の回（RB-009）で扱う。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6880
    source: 厚生労働省. 令和6年版 理学療法士作業療法士国家試験出題基準
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/10803000/000920163.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-6881（日本作業療法士協会「作業療法教育ガイドライン」2019：指定規則の改正で作業療法管理学が新設され、職場管理や職業倫理に関する教育が位置づけられた経緯）と SRC-6885（理学療法士作業療法士養成施設ガイドライン：専門分野の教育内容として作業療法管理学が置かれ、医療保険制度・介護保険制度の理解、職場管理・作業療法教育に必要な能力、職業倫理を高める態度が教育の目標とされる）による
  uncertainty: 出典内の位置：出題基準の「出題基準と試験科目の対応表（作業療法士国家試験）」と専門分野（作業療法）「Ⅱ 作業療法管理学」の大項目・中項目の一覧（1 職業倫理、2 職場管理、3 教育、4 法規・関連制度）。本カードの内容は項目の一覧そのものであるため、CLAUDE.md §4 の数え方により出題基準を1点に数えた。残りの確認は、協会の教育ガイドライン（2019、本文で管理学の新設と職場管理・職業倫理の位置づけを確認）と養成施設ガイドライン（政府文書、本文で作業療法管理学の教育目標を確認）の2点で、合わせて3点とした。当初見込みにあった成書1点は、本文（版と頁）を読んで確かめることができなかったため点に数えていない。職場管理の中項目の下位にある医療安全・記録に関する小項目は、依頼文の条件により本カードの主張には含めていない（RB-009 に分離）。出題基準は令和6年の国家試験から適用される版であることを同文書の概要で確認した。
  curriculum:
    kokushi: OT国試R6 専門分野 作業療法管理学 職場管理／法規・関連制度
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OU-005
  domain: OU
  subdomain: 地域リハビリテーション活動支援事業における作業療法士の役割
  assertion:
    plain_statement_ja: 地域リハビリテーション活動支援事業で作業療法士が担う役割は、リハビリテーションに関する専門的知見を有する者として、地域包括支援センターと連携しながら、高齢者の有する能力を評価し、その改善の可能性を助言することである。具体的な関わりの場は、通所系サービス、訪問系サービス、地域ケア会議、サービス担当者会議、住民運営の通いの場などの介護予防の取組で、住民への介護予防に関する技術的助言、介護職員等への技術的助言、地域ケア会議やサービス担当者会議におけるケアマネジメント支援が求められる。作業療法士はこの枠組みの中で、心身機能だけでなく活動と参加の面から高齢者の生活行為を捉えて助言する点に職種としての特徴がある。事業の枠組みそのものの総論は本カードでは扱わない。
    condition:
      region: 日本
      対象: 作業療法士の学生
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
    corroboration: SRC-6884（日本作業療法士協会「保健事業と介護予防の一体的実施事業 作業療法士参画マニュアル」2025年3月：作業療法士に求められることとして、通いの場への関与と個別的支援、目標設定・評価指標の選定や事業評価への助言が示される）による通いの場への専門職の関わり方の裏づけ
  uncertainty: 出典内の位置：地域支援事業実施要綱の別記1（介護予防・日常生活支援総合事業）の一般介護予防事業「地域リハビリテーション活動支援事業」の事業内容（リハビリテーションに関する専門的知見を有する者が、高齢者の有する能力を評価し改善の可能性を助言するなど、センターと連携しながら介護予防の取組を総合的に支援すること）と、支援内容の3項目（住民への技術的助言、介護職員等への技術的助言、ケアマネジメント支援）。OU-001 は同事業の事業内容と実施担当者の想定職種を扱ったカードであり、本カードは「能力の評価と改善の可能性の助言」という専門職の働きと、作業療法士の視点（活動・参加から生活行為を捉える助言）に絞ったもので、取り込みの際は OU-001 との重複の最終判定が要る。裏づけの SRC-6884 は介護予防の一体的実施事業の文書であり、活動支援事業そのものの文書ではないため、通いの場への関わり方の一般形の裏づけにとどまる。実施担当者は職種を限定するものではなく、作業療法士の関わり方は市町村の実施方法により異なる。
  curriculum:
    kokushi: OT国試R6 専門分野 地域作業療法学 基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## §3 未解決事項

### パートA（OP・OE）

- core_curriculum は全件 null。日本作業療法士協会のモデル・コア・カリキュラム／教育ガイドラインの番号と短い項目名を原典（本文）で確認できたら埋める（第1陣からの継続課題）。
- OP-005 の主出典（SRC-6800）は2007年初版とした。同書には2013年の第2版があり、登録側で現行版の扱い（第2版への差し替えか併記か）の判断が要る。モデルの構成自体は第2版を引用する SRC-6802（2016）とも一致している。
- OP-006 の成書は2019年に Fisher・Marterella による改訂版（Powerful Practice）が出ている。出典を現行版へ差し替えるかは登録側の判断に委ねる（3局面の構成は改訂版でも維持されているとされるが、本文の直接確認はしていない）。
- OE-004 の日本語版 BIT の有無・国内実施状況、OE-007 の SFA 日本語版の有無は未確認。国内資料が本文で確認できれば uncertainty に追記できる。
- OE-005 の AMPS マニュアルは第7版（2010）を出典とした。序章の本文確認は開発元（Center for Innovative OT Solutions 系）の公開 PDF によった。登録時に版と発行年の実物確認が望ましい。
- SRC-6804（OJOT）と SRC-6805（BJOT）の CC ライセンス表示は確認できなかったため、無料公開でも RESTRICTED とした。登録側で表示が確認できれば OPEN への変更を検討できる。

### パートB（OB・ON）

- kokushi の対応づけは分割案（BATCH2_PROPOSAL_20261206.md 第3部）の「IV 作業療法治療学 7 疾患、障害」をそのまま用いた。作業療法士国家試験出題基準（令和6年版）の原典での個別照合は未実施で、取り込み前に照合が要る。
- OB-004：関節リウマチ診療ガイドライン2024改訂（日本リウマチ学会 編、診断と治療社、2024年、ISBN 978-4-7878-2633-6。2020年版からの改訂で現行の最新版）の本文は書籍で公開されておらず、関節保護・作業療法に関する記載を本文で確かめられなかった。レポジトリ側で本文を確認できれば、同ガイドラインを主出典または裏づけに付け替えるかは判断が要る。現行カードの主出典は本文を確認できた系統的レビュー（SRC-6821）である。
- OB-005・ON-008：脳卒中治療ガイドライン2021〔改訂2025〕（SRC-4431）は OB-001 のときと同様、本文が公開されておらず推奨文の逐語照合ができていない。本パートでは主出典を本文確認可能なレビューに置き、同ガイドラインは裏づけにとどめた。
- ON-005・ON-006 の主出典 Cicerone 2019 の本文（推奨表）は、出版社ページが有料のため、本文を再掲した公的な二次資料（カナダ脳卒中ベストプラクティス推奨のエビデンス表、ASHA のエビデンスマップ）で照合した。取り込み前に原典本文での直接照合が望ましい。
- core_curriculum は OT1 と同様、全件 null とした（原典で番号・項目名を確認できなかったため）。

### パートC（OM・OL）

- 認知症疾患診療ガイドライン2026（SRC-6043）の書籍本文の逐語照合が未了である。OL-005・OL-006 のガイドライン由来の記載は、同ガイドラインを引用する公開の解説資料（該当頁の引用）で確認した範囲であり、取り込みの前に書籍本文で推奨文・概説文を照合する必要がある。OL-001 でも同じ未解決事項が残っている。
- OM-006 で手順の裏づけに用いた長崎県の手引き（SRC-6841）は高次脳機能障害の通所事業所向けであり、統合失調症を対象とする SST の学会文書（統合失調症治療ガイドライン等）は本文を読める形で確保できなかった。学会文書の本文が確保できれば、裏づけの差し替え・追加を検討する。
- OM-008 の作業療法士固有の役割は、制度文書3点では明細まで裏づけられないため一般的な範囲にとどめた。協会文書（作業療法ガイドライン等）で精神科の地域移行における作業療法の役割の本文が確認できれば、具体化できる。
- core_curriculum は、協会のモデル・コア・カリキュラム／教育ガイドラインの番号と項目名を原典で確認できなかったため全件 null とした（第1陣と同じ）。

### パートD（OD・OI）

- OD-005：主出典候補だった成書 Dunn W. Sensory Profile（1999）の本文は読めなかったため、成書は出典にも点数にも数えず、原著者の総説論文（SRC-6860、本文確認済み）と独立した系統的レビュー（SRC-6861、本文確認済み）で組み立てた。成書の版・頁による確認ができれば、主出典を成書に戻す余地がある。日本版 SP感覚プロファイル（2015）の構成は出版社ページで確認したが、ウェブ解説は点に数えない扱いのため裏づけに使っていない。
- OD-008：Blank et al. 2019 の推奨文書は本文に有効期限（最長で2022年12月31日、約5年ごとの改訂予定）の記載があり、改訂版の有無を確認できなかった。取り込み前に改訂版の確認が要る。
- OI-007：算定の細部（入院後14日以内、家屋構造・介護力等の考慮）は実施上の留意事項通知に基づくが、通知そのものは出典表に独立の SRC として登録していない（告示 SRC-6868 と対で扱い、uncertainty に明記した）。登録側で通知を別出典とする場合は SRC の追加が要る。
- 全件：core_curriculum は原典を確認できなかったため null（第1陣と同じ）。

### パートE（OW・OU）

- OU-004 の3点目：当初の見込み（出題基準1点＋協会の教育ガイドライン1点＋成書1点）のうち成書は、本文を読んで版と頁を確かめられなかったため点に数えていない。代わりに政府の養成施設ガイドライン（SRC-6885）を3点目とした。成書で置き換えるかどうかは取り込み側の判断に委ねる。
- OU-005 と OU-001 の重複：同じ実施要綱（SRC-6080）を主出典とし、OU-001 が事業内容と想定職種を、OU-005 が「能力の評価と改善の可能性の助言」と作業療法士の視点を扱う切り分けにした。同一出典・同一事業の2枚目として許容するかは取り込み側の最終判定が要る。
- OW-006 の告示第529号：厚生労働省ホームページ掲載の別紙全文で確認したが、e-Gov 法令検索での告示そのものの現行性の逐次照合はしていない（告示は法令データベースの収載対象外のことがあるため、ホームページ掲載版を現行版として扱った）。
- core_curriculum は3件とも null（協会のモデル・コア・カリキュラムの番号と短い項目名を、カード単位で原典から確かめられなかったため。OT1 と同じ扱い）。

### 組み立て時に判明した事項

- SRC-3835（Blank et al. 2019、OD-008 の主出典）：出典マスター（sources.yaml）の登録では PMID が null だが、PubMed で PMID 30671947 を確認したためカードには記入した。マスター側への補完は登録側の判断に委ねる。同出典のライセンスは刊行版で CC BY-NC-ND を確認し、source_class はマスター登録どおり RESTRICTED とした。

## §4 作らなかった候補

- OM-007：分割案のとおり欠番（候補として立てていない）。

### パートA（OP・OE）

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| OE-006 作業遂行の課題分析 | 確かめた資料：作業療法評価の成書（課題分析・活動分析を扱う英語圏の教科書類）は書誌の存在のみで本文を読めず、点に数えられない。ウェブで本文を読めたのは大学の講義資料と解説サイトのみで、CLAUDE.md §4 により点に数えない（講義資料・ウェブ解説は除外）。国家試験の問題と正答で課題分析を問う問題の特定（回・午前午後・問題番号と、採点除外・訂正の有無の確認）もできなかった。したがって独立した3点が組めず、作らなかった。不足点：本文を読める成書2点（版と頁を書けるもの）と、問題番号まで特定できる国家試験の裏づけ1点。 |

### パートB（OB・ON）

- OB-003 脊髄損傷の損傷レベルと到達可能な ADL の見通し：作らなかった。理由は3点確認が組めなかったことによる。本候補は教科書・成書にしかない事実（損傷レベルごとの到達目標の目安）であり、CLAUDE.md の決まり（2026-12-06 三原の決定）では、互いに独立した3点以上の資料の本文で同じ内容を確かめる必要がある。確かめた資料：参照先カード TJ-026（ISNCSCI・AIS による分類、SRC-1943）と NX-006（ISNCSCI の感覚診察）は `cleanroom-facts/data/facts/TJ.yaml`・`NX.yaml` に実在することを確認したが、いずれも分類そのもののカードで、損傷レベルごとの ADL 到達目標は扱っていない。脊髄損傷リハビリテーションの成書は本文を入手・閲読できず（書籍で公開本文なし）、国家試験の問題と正答についても、該当する回・問題の特定と採点除外・正答訂正の確認まで至らなかった。したがって成書2点＋国家試験1点の見込みは現時点では1点も本文で数えられず、数値（レベルごとの到達目標）も書けない。成書2冊の本文と国家試験の該当問題（回・午前午後・問題番号、正答の訂正の有無）がそろえば起票できる。
- ON-007 半側空間無視のある人への環境調整と家族指導：作らなかった。理由は、生活場面の配置の工夫と家族指導という主張を本文で確かめられる出典が組めなかったことによる。確かめた資料：主出典候補の脳卒中治療ガイドライン2021〔改訂2025〕（SRC-4431）は本文が公開されておらず、環境調整・家族指導の記載を確かめられない。Cicerone 2019（SRC-6023）で本文確認できるのは右半球損傷後の無視に対する視覚走査訓練が実践標準であることまでで、これは ON-003 の範囲であり、生活場面の配置や家族への説明・関わり方の指導は含まれない。無視のリハビリテーションに関するレビュー類も、視覚走査・プリズム順応等の訓練法が中心で、環境調整と家族指導を主題として本文で確かめられる資料は見つからなかった。ガイドライン本文か、環境調整・家族指導を扱う成書・公式文書の本文が確認できれば起票できる。

### パートC（OM・OL）

| 候補 | 確かめた資料と足りない点 |
|---|---|
| OM-005 精神科の集団作業療法の枠組み | 確かめた資料は次のとおり。(1) 作業療法士国家試験 第57回午後問題42（集団作業療法。閉鎖集団では調理活動が実施しやすい、という内容）は、厚生労働省公表の正答での照合と採点除外・正答訂正の確認が公式記録では未了で、解説サイト等の二次情報でしか内容を確認できなかったため、この時点では点に数えなかった。(2) 日本作業療法士協会『作業療法ガイドライン2024年度版』は本文全文を読めたが、集団については「集団を使っての作業の提供が介入結果に作用することがある」という介入計画上の注意と、部門自己評価表の集団活動の項目があるのみで、開放集団・閉鎖集団の区別や、対象・病期に応じた集団の組み立ての考え方は書かれていなかった。(3) 精神科作業療法の実践報告論文（病棟別の役割の調査等）は本文を読めたが、集団の組み立ての枠組みそのものは述べていなかった。成書（作業療法学全書等の協会監修教科書、精神科作業療法の成書）は本文を読める形で確保できなかった。したがって、枠組みを裏づける点は実質0〜1点にとどまり、依頼文の条件（本文を読める資料が確保できたものだけ作る）を満たさないため作らなかった。番号は欠番とする。集団力動の扱いはもともと対象外。 |
| OL-004 終末期（緩和ケア）における作業療法 | 確かめた資料は次のとおり。(1) 日本作業療法士協会の事例報告登録システムに基づく研究（がん終末期における作業療法実践の特徴、作業療法の実践に関する学術誌、2026、DOI 10.32151/psot.8.3_48）は抄録で、意味のある作業への従事支援、生活環境の調整、家族への支援という実践の構造を確認できた（1点）。(2) 終末期がん患者への作業療法の症例報告（作業療法 44巻1号、2025）は抄録で、意味ある作業の可能化を確認できたが、単一症例の報告である（弱い1点）。(3) 協会『作業療法ガイドライン2024年度版』は本文全文を読めたが、緩和ケアについては研修講座名の記載があるのみで、終末期の作業療法の関わりを述べた本文はなかった。(4) 成書『終末期がん患者に対する緩和的作業療法』（池知良昭ほか編、協同医書出版社、2023、ISBN 978-4-7639-2152-9）の存在と書誌は出版社の案内で確認できたが、本文を読めなかったため点に数えられない。協会の作業療法マニュアルの緩和ケア関連巻も本文を確認できなかった。以上により、独立した3点（とりわけ主出典となる協会文書の本文）を組めないため作らなかった。番号は欠番とする。 |

### パートD（OD・OI）

なし（7候補すべて作成した）。ただし OD-005 は、分割案の主出典候補（成書）の本文が読めなかったため、主出典を原著者の論文に置き換えて作成した点で、分割案の見立て（成書1点＋原著・適用研究1点＋国内資料1点）とは構成が異なる。この点は (c) と (e) にも明記した。

### パートE（OW・OU）

- OW-004 スプリントの疾患別の処方：確かめた資料は次のとおり。日本作業療法士協会「作業療法マニュアル」のスプリント関連巻は、巻号の特定と本文の入手ができず（有料出版物で本文を読めないため点に数えられない）。関節リウマチについては Egan らの Cochrane レビュー「Splints/orthoses in the treatment of rheumatoid arthritis」（CD004018、PMID 12535502、PMCID PMC8762649）の本文で、作業用手関節スプリントと安静時手・手関節スプリントの種類と評価を確認できたが、これは関節リウマチ1疾患分にとどまる。脳卒中については Lannin らの無作為化比較試験（Stroke. 2007;38:111-116、PMID 17122432）で手関節スプリントの拘縮予防効果が示されなかったことが抄録で確認できるだけで、処方の形状の違いを述べた本文資料ではない。McKee & Rivard 2004（SRC-6083）は目的と適合の総論で OW-001 が使用済みであり、疾患別の裏づけにはならない。足りない点は、手の外科疾患（術後の固定・保護のスプリント等）を本文で読める資料と、3疾患を通じた目的・形状の違いが独立した資料で一致することの確認で、教科書型の3点が組めなかったため作らなかった。番号 OW-004 は欠番とする。
- OW-005 車椅子のシーティング評価：確かめた資料は次のとおり。主出典候補の褥瘡予防・管理ガイドライン第5版（SRC-5818）は有料書籍で、OT1 の時点でも CQ の構成を出版社の公開情報で確認したにとどまり、推奨文の本文の逐語確認はできていないため、シーティング評価の手順の根拠として点に数えられない。本文を読めた資料は、クッションの種類により座面の接触圧（最高圧・平均圧）が変わることを健常者で示した予備的研究（J Phys Ther Sci. 2016;28:227-230、PMID 26957763、PMCID PMC4756009 と、同誌 2017;29:390-393、PMID 28356617、PMCID PMC5360996）で、いずれも健常者を対象とした圧分布の測定研究であり、座位姿勢の評価や支持部の選定の手順を定める資料ではない。圧力マッピングに基づく特注クッション作製の予備的研究（JMIR Rehabil Assist Technol. 2025、PMID 40407737）も作製法の検証にとどまる。足りない点は、座位姿勢の評価項目と圧分布評価に基づくクッション・支持部の選定の進め方を本文で読めるガイドライン・成書（本文を読めるもの）がなく、評価手順についての3点が組めなかったため作らなかった。番号 OW-005 は欠番とする。

## §5 納品前検証の記録（作成時）

### 機械チェック（組み立て後の最終ファイルで実施、2026-12-07）

- YAML パース：§2 の ```yaml ブロック（フェンス行の直後に改行あり）から24件を読み込み、エラーなし。
- スキーマ照合（schema/fact.schema.json、Draft 2020-12）：エラー0件。
- 出典表とカードの相互照合：出典表55行（再利用11・新規44）。全カードの主出典（source_ref）と corroboration 内の SRC トークン（文字列内も含む）はすべて出典表にあり、逆に出典表の「使うカード」欄は全カードの利用と一致した。カードで使っていない3件（SRC-5818・SRC-6005・SRC-6083）は、作らなかった候補の検討で参照した出典で、その旨を「使うカード」欄に明記してある。
- カードと出典表の書誌の一致：主出典について DOI・PMID・legal_basis・source_class がカードの provenance と出典表で一致することを確認した（不一致0件）。
- condition：全件 region=「日本」、対象に「作業療法士」を含む。kokushi は全件「OT国試R6 」で始まる。PMID・DOI は文字列。
- 番号：カード ID は受け入れ仕様（roundOT2.yaml）の開始番号以上で重複なし。新規 SRC は SRC-6800〜6899 の範囲内。未使用は SRC-6816〜6819、SRC-6825〜6839、SRC-6849〜6859、SRC-6865、SRC-6869〜6879、SRC-6886〜6899（冒頭にも明記）。
- 組み立て時の修正：(1) OD-008 の主出典 Blank et al. 2019 は既存登録 SRC-3835 があったため、新規に振った番号を取りやめて SRC-3835 を使った（重複確認は DOI で実施）。(2) SRC-6821（Gavin et al. 2024、CC BY-NC 4.0）と SRC-3835（CC BY-NC-ND）の source_class を、レポジトリの定義（OPEN は CC BY・CC0 のみ）に従い RESTRICTED に直した（出典表とカードの両方）。

### 作成時の検証メモ（パート別）

### パートA（OP・OE）

- 書誌の照合方法と結果：
  - 論文は PubMed・出版社ページ・Crossref（DOI）で照合した。PMID を確認できたもの：SRC-6806（3813864、PubMed）、SRC-6810（8322873、PubMed）、SRC-6808（28422631、PMC）、SRC-6814（15257967、PubMed）、SRC-6815（24581403、PMC）。PMCID は SRC-6808（PMC5397095）と SRC-6815（PMC4012569）を PMC で確認した。
  - PMID は確認できたものだけを書いた。作成時に確認できなかった論文のうち SRC-6801・6802・6805・6811 は、独立検証で PubMed により PMID を確認し出典表に記入した（6801：25993054、6802：27118506、6805：40336518、6811：10631585）。SRC-6804・6807 の null は独立検証でも正しいことを確認した。
  - 書籍は大学図書館目録・出版社ページで照合した。SRC-6800 は ISBN 978-1-895437-76-8 と CMOP-E 章の頁（22-36）を複数の図書館目録・大学の講義要項で確認した。SRC-6813（SFA マニュアル）は著者4名・1998年・The Psychological Corporation を出版社（Pearson）の製品情報と論文の引用で確認した。
  - SRC-6811 の頁は出版社（Cambridge）の掲載情報により 399-409 とした（399-410 とする二次資料があったため、出版社の表示を優先した）。DOI は出版社の引用形式出力（10.1017/S1041610299006018）で確認した。
- ライセンスの照合：学会・団体文書と書籍は実際の表示（CC 表示なし）を確認して RESTRICTED、legal_basis は原則 B とした。SRC-6812（KAKEN）は公的データベースの公開ページで GOV_JP とした。SRC-6804・SRC-6805 は無料公開だが CC 表示を確認できず RESTRICTED とした（§3）。
- 重複確認：新規出典16件すべての DOI・PMID を `data/sources/sources.yaml`（出典マスター全体）と第1陣の納品分（OT1_occupational_therapy.md）で検索し、重複はなかった。COPM 原著は既存の SRC-6005 を再利用した（新規登録していない）。SRC-6800〜6819 の範囲で 6816〜6819 は未使用。
- 3点確認の内訳（本文で確認した資料のみ）：
  - OP-005：主出典の成書（SRC-6800）＋ Wong & Fisher 2015 本文（SRC-6801）＋ Robinson et al. 2016 本文（SRC-6802）。人の3要素と中心の精神性、作業の3区分、環境の4要素、2007年の参加の追加が3点で一致。
  - OP-006：主出典の成書（SRC-6803）＋ Coakley & Bryze 2018 本文（SRC-6804）＋ Larsen et al. 2023 本文（SRC-6805）。3局面は3点で一致。介入の4アプローチは SRC-6803 と SRC-6804 で一致。
  - OE-004：原著論文（SRC-6806、抄録で9項目の行動検査と従来型6検査の組み合わせを確認）＋ Halligan et al. 1991（SRC-6807、抄録で従来型6・行動9を確認）＋ Grattan & Woodbury 2017 本文（SRC-6808）。数値（カットオフ等）は3点でそろえた確認ができていないため書いていない。
  - OE-005：マニュアル第7版（SRC-6809、序章本文を開発元の公開資料で確認）＋ Fisher 1993（SRC-6810）＋ Doble et al. 1999 本文（SRC-6811）。運動16・プロセス20、2課題以上、質の4観点、ラッシュ分析による調整は SRC-6809 と SRC-6811 で一致。認定研修の前提は SRC-6812（科研費成果）と日本 AMPS 研究会の案内で確認し、uncertainty に置いた。
  - OE-007：マニュアル（SRC-6813）＋ Davies et al. 2004 抄録（SRC-6814、3つの主セクションを明記）＋ Daunhauer et al. 2014 本文（SRC-6815、3部と6場面と対象学年を記述）。第3部の尺度数は資料間で一致しないため書いていない。
- 形式の点検：カードは §2 の見本（第1陣 OT1 の形式）どおりに組み立て、§2 の YAML 部分はパースできることを確認した。検査（BIT・SFA・AMPS）の項目文・評定文・課題内容は写していない。効果の主張は含めていない。

### パートB（OB・ON）

- 3点確認の数え方：`cleanroom-facts/CLAUDE.md` 292行目を原文で読み、その決まりに従った。教科書型の OB-003 は3点を本文で組めず不作とし、ガイドライン・論文型の各カードは主出典の本文（抄録・全文・推奨表）で主張が確かめられる範囲に限定した。国家試験の問題と正答は今回の5件では使用していない（使う場合は裏づけと3点の1点まで、主出典にしない、という条件は OB-003 の不作理由にも明記した）。
- Cicerone の続編・最新版の確認：PubMed と出版社情報で確認した範囲では、系統的レビュー系列の最新は2019年版（2009〜2014年の文献、SRC-6023）で、2015年以降の文献を対象とする更新版の公表は確認できなかった（2022年の同誌掲載は2019年レビューへのレターへの返答であり、更新版ではない）。よって新規登録はせず、ON-005・ON-006 は SRC-6023 を主出典とした。
- 出典の重複確認：`cleanroom-facts/data/sources/sources.yaml` と OT1 納品分を DOI・PMID で検索し、新規4件（SRC-6820〜6824 のうち SRC-6821〜6824 と SRC-6820）はいずれも既存登録と重複しないことを確認した。SRC-6820〜6839 の範囲に既存登録はない。
- 参照先カード：TJ-026・NX-006 は `cleanroom-facts/data/facts/TJ.yaml`・`NX.yaml` に実在を確認した（いずれも脊髄損傷の分類・診察のカードで、OB-003 の到達目標は扱っていない）。
- 書誌照合：SRC-6820 は PubMed（PMID 27841442、PMCID PMC6464929）、SRC-6821 は PubMed・PMC 本文（PMID 38332322、PMCID PMC11016568、CC BY-NC 4.0 の表示を本文で確認）、SRC-6822 は PubMed（PMID 16565688）、SRC-6823 は PubMed（PMID 27117383）、SRC-6824 は PubMed（PMID 3558744）と原著情報で照合した。関節リウマチ診療ガイドライン2024改訂の書誌（版・発行年・ISBN 978-4-7878-2633-6）は出版社（診断と治療社）の書誌情報で確認した。学会文書と書籍は RESTRICTED とした。
- 数値の扱い：数値を書いたのは OB-005 のコクランレビューの効果量（主出典の本文で確認したもの）のみ。OB-003 のレベル別到達目標のような教科書型の数値は、3点で一致を確認できなかったため一切書いていない。
- 形式：カードは OT1 §2 の見本どおりの項目構成とし、PMID・DOI は文字列、created は '2026-12-07'、status は draft とした。文はすべて自作し、出典の文・表・図は写していない。

### パートC（OM・OL）

- 3点確認の数え方：`cleanroom-facts/CLAUDE.md` §4 の292行目付近（2026-12-06 三原の決定）を原文で読み、それに従った。本文を読めない資料（成書2件ほか）は点に数えず、(d) にその旨を書いた。目次・章立て・ウェブ解説は点に数えていない。
- 出典の重複確認：`data/sources/sources.yaml` 全体を DOI・題名で検索し、SRC-5851（検討会報告書）と SRC-6043（認知症疾患診療ガイドライン2026）は既存登録を再利用した。新規9件（SRC-6840〜6848）の DOI・PMID は既存登録にないことを確認した。第1陣（OT1）の納品分とも DOI・PMID で照合し、重複はない。
- 書誌の原典確認：SRC-6840 は Cochrane の論文ページと検索で得た PMID（26059249）を、SRC-6842・SRC-6843・SRC-6844・SRC-6846 は PubMed の書誌（誌名・巻号・頁・DOI・PMID）を照合した。SRC-6841 は長崎県ホームページ掲載 PDF の本文（平成23年3月、発行主体の記載）で、SRC-6845 は WHO 公式 PDF の推奨一覧で、SRC-6847 は厚生労働省ホームページ掲載 PDF（令和6年9月6日の説明会資料である旨の記載）で、SRC-6848 は告示の本文（最終改正の告示番号を含む）で、それぞれ確認した。
- 数値の扱い：3点で一致した数値だけを書く決まりに従い、研究の対象者数・研究数は、その研究自身の出典に基づく記述として各カードの uncertainty／裏づけ側に置き、主張文では効果の方向と程度の言い方にとどめた。運動量などの処方量の数値は資料間で条件が異なるため書いていない。
- 効果の主張：すべて臨床研究（系統的レビュー・メタ解析・無作為化比較試験）か公的ガイドラインの記載の範囲に限り、根拠の質の限界（Cochrane の「非常に低い」、WHO の MCI への条件付き推奨など）を主張文の中に含めた。国家試験の問題と正答は今回の作成分では使用していない（OM-005 で検討したが公式記録での照合が未了のため点に数えず、カード自体を作らなかった）。
- 形式の照合：カードの項目構成・並びは OT1 の §2 の見本に合わせた。`created` は '2026-12-07'、status は draft、verifier・verified_at は null。PMID・DOI は文字列として書いた。kokushi は OM-006・OL-005・OL-006 が「OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害」、OM-008 が「OT国試R6 専門分野 V 地域作業療法学 1 基礎」で、分割案の被覆表と一致する。YAML のプレーンな値に「 #」を含む表記がないことを確認した。

### パートD（OD・OI）

- 3点確認の数え方（CLAUDE.md 292行目、2026-12-06 三原の決定）を原文で読んでから着手した。本文を読めない資料は数えない、目次・ウェブ解説・辞典は点に数えない、同じ団体の教科書は合わせて1点、数値は3点で一致したときだけ、効果の主張は臨床研究か公的な評価を出典にする、という条件を適用した。
- 教科書型は OD-005 のみで、上記のとおり成書本文が読めなかったため成書を根拠にせず、本文を確認した論文2点（原著者の総説＋独立した系統的レビュー）で主張を組み立てた。他の6件は主出典が法令・告示（OD-006、OI-007）、公的事業のガイドブック（OD-007）、国際推奨文書（OD-008）、職能団体の公表資料（OI-005）、総説論文（OI-006）であり、いずれも本文で主張を確かめた。
- 出典の重複確認：sources.yaml と OT1 納品分を、DOI（10.1111/dmcn.14132、10.22037/ijcn.v15i1.21274）・PMID（30671947、33558812）・法令名・文書名で検索し、いずれも既存登録がないことを確認した。新規は SRC-6860〜6868（6868 は告示）をパートD専用範囲（SRC-6860〜6879）内で割り当て、SRC-6869〜6879 は未使用。再利用は SRC-6064・SRC-6066（いずれも OT1 登録）。
- 書誌の原典確認：Blank et al. 2019 は PubMed（PMID 30671947、PMCID PMC6850610、DOI）と刊行版 PDF（CC BY-NC-ND の表示）で確認。Shahbazi & Mirzakhani 2021 は PMC 全文（PMID 33558812、PMCID PMC7856437、CC BY 3.0）で確認。医療的ケア児支援法は e-Gov の現行条文で確認。退院前訪問指導料は厚生労働省の点数表（告示）本文で点数と回数を確認。ペアレント・トレーニング実践ガイドブックは厚生労働省掲載の PDF 本文、運転再開支援の基礎は協会の PDF 本文、田平 2022 は学会誌の公開全文で、それぞれ本文を読んで主張を確かめた。
- 効果の主張：いずれのカードにも介入効果の主張は入れていない（OD-007 は進め方の記述、OI-006 は実践報告の紹介の範囲に限定）。
- 数値：書いた数値は OI-007 の 580点・入院中1回（例外2回）・14日（告示・通知の本文で確認）と OD-008 の推奨35件（推奨文書の抄録・本文で確認）のみ。その他の数値基準（運転評価の合否基準、検査の項目数など）は原典で確かめられなかったため書いていない。
- 検査の項目文・問題文は写していない（Sensory Profile の項目文、国家試験の問題文はいずれも不使用。国家試験の問題と正答は今回使っていない）。
- 文はすべて自作し、法令・告示の文言も要約して記した。

### パートE（OW・OU）

- 3点確認の原文確認：`~/workspace/cleanroom-facts/CLAUDE.md` §4 の292行目付近（教科書・成書にしかない事実の3点確認、2026-12-06 三原の決定）を原文で読み、本パートの組み立てに適用した。本文を読めない資料（作業療法マニュアルのスプリント関連巻、褥瘡ガイドライン第5版の推奨文、OU-004 の成書）は点に数えていない。
- 出典の重複確認：`data/sources/sources.yaml` と OT1 納品分を、告示第529号、出題基準（令和6年版）、作業療法教育ガイドライン、Egan 2001（DOI 10.1002/14651858.CD004018、PMID 12535502）、Lannin 2007（PMID 17122432）で検索し、いずれも既存登録がないことを確認した。既存登録の再利用は SRC-5818、SRC-6080、SRC-6083 の3件で、新規は SRC-6880〜6885 を割り当てた（パートE専用範囲 SRC-6880〜6899 の内側）。
- 書誌の原典確認：告示第529号は厚生労働省ホームページ掲載の別紙全文（用具の要件3つと用途6区分）で本文を確認した。出題基準は厚生労働省公表 PDF の本文で、専門分野（作業療法）「Ⅱ 作業療法管理学」の中項目が職業倫理・職場管理・教育・法規・関連制度の4つであることと、令和6年の国家試験から適用されることを確認した。教育ガイドライン（2019）は協会公表 PDF の本文で、指定規則改正に伴う作業療法管理学の新設と職場管理・職業倫理の位置づけを確認した。実施要綱（SRC-6080）は OT1 で現行版を確認済みのものを使い、「高齢者の有する能力を評価し改善の可能性を助言する」という事業内容の文言は市町村の実施方針文書に引用された要綱の文面でも一致を確認した。
- 数値の扱い：本パートのカードには、3点で一致確認を要する数値（割合・件数等）は入れていない。OW-006 の「要件3つ」「用途6区分」は告示本文の項目数を数えたものである。
- 効果の主張：本パートでは治療効果の主張は作っていない（OW-004 で検討した脳卒中スプリントの試験結果は、処方の根拠にならないため (d) の検討記録にとどめた）。
- 国家試験の問題と正答：本パートでは使用していない。
- カード形式：OT1 §2 の見本どおり（assertion は対象の形、provenance と publication_info の欄構成、PMID・DOI は文字列または null、created は '2026-12-07'、status は draft）。kokushi は候補表のカリキュラム対応に対応づけた（OW-006＝専門分野 IV 作業療法治療学 6、OU-004＝専門分野 II 作業療法管理学 2／4、OU-005＝専門分野 V 地域作業療法学 1）。

## 6. 納品前検証の記録（独立検証）

作成と分離して、最終ファイル自体を検証した（2026-12-07）。詳細は検証担当の記録による。

- 件数と番号は一致した：作成24件、欠番7件（OE-006、OB-003、ON-007、OM-005、OL-004、OW-004、OW-005）と OM-007 の欠番は §4 と分割案に一致し、未使用 SRC 範囲の記述も実数と過不足なし。出典表55行とカードの相互照合、スキーマ照合エラー0件。数値を含む主張は原典と突き合わせて全て一致した（OB-005 の33試験・1,853人・SMD 0.25、OM-006 の22研究・1,521人、OL-005 の22研究・1,972人、OL-006 の FINGER 1,260人、OI-007 の B007 580点は令和8年度点数表でも現行）。
- 反映した修正：出典表で PMID が null だった論文4件（SRC-6801・6802・6805・6811）は PubMed に PMID が実在したため記入した（25993054、27118506、40336518、10631585）。§5 の作成時記録も実態に合わせて直した。SRC-6845（WHO ガイドライン2019）のライセンス表示は原典に CC BY-NC-SA 3.0 IGO の明記があったため表示文を訂正した（RESTRICTED の結論は変わらない）。SRC-6860 には DOI（10.1097/01.IYC.0000264477.05076.5d）が実在したため、出典表と OD-005 の出典欄に補った。
- OD-008 の主出典 SRC-3835 への PMID 30671947 の補完は正しいことを確認した（マスター登録は null のまま）。SRC-6821・SRC-3835 の RESTRICTED 判定も定義どおり。OU-004 は出題基準の構成の一覧に限られ医療安全・記録を含んでいないことを原典で確認した。OM-005 を作らず OM-006 のみ作った判断の記録も正確だった。関節リウマチ診療ガイドライン2024改訂は現行の最新版で、OB-004 で出典に使わなかった判断は妥当だった。
- 登録側の判断事項として残すもの：OD-005（Dunn の感覚処理モデル）は主出典＋裏づけの2点構成である。作成者は構成の違いを §3・§4 に開示済みで、主張内容に裏づけのない部分はないが、「3点を組めるものだけ作る」という条件との関係で、取り込むか3点目まで保留にするかは登録側の判断に委ねる。kokushi の粒度がパート間で不統一な点も、統一するかは登録側の判断とする。

