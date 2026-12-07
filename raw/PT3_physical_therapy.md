# 理学療法 第3陣（PT3）— BS・KN・AS・ET・PA・MS・NP・CP・LF・AT・DP・PM（29件）

依頼：`docs/tasks/round_PT3_request.md`（三原弘、2026-12-07）。もとになる分割案：`proposals/new_professions/BATCH3_PROPOSAL_20261207.md` 第3部 2.（候補32件）。登録側の検討：`proposals/new_professions/review_batch3_20261207.md`。受け入れ仕様：`docs/tasks/specs/roundPT3.yaml`（目標16〜34件）。

- 作成は29件（BS 2、KN 1、AS 3、ET 4、PA 2、MS 2、NP 2、CP 2、LF 4、AT 2、DP 2、PM 3）。作らなかった候補は3件（AS-010、CP-006、DP-011）で、番号は欠番（§4）。
- 出典は新規30件（SRC-7500〜7599 の範囲内）と再利用25件。未使用の番号は SRC-7505〜7511、SRC-7513、SRC-7515〜7523、SRC-7527〜7535、SRC-7541〜7547、SRC-7552〜7563、SRC-7566〜7575、SRC-7581〜7591、SRC-7596〜7599 で、今後も使わない。
- 第59回理学療法士国家試験の問題および正答は、既存登録の SRC-6731 を使う（パートBで新規に振った番号は二重登録になるため SRC-6731 に統一し、その番号は未使用とした）。
- 専門基礎分野 II 5 臨床心理学と II 15 その他の障害は、依頼文の指示どおり PT では作らず RB・RM の回（RM-014〜016）で扱う。専門分野 VI（臨床実習）は対象外。
- 物理療法の機器の数値（温度・時間・強度など）は、依頼文の指示どおり書いていない。
- kokushi は記入した（出題基準・令和6年版の大項目への対応。分割案の被覆表の「対応する大項目」と一致させた）。core_curriculum は全件 null（協会の番号と短い項目名を原典で確認できなかったため。第1陣・第2陣と同じ扱い）。

## §1 出典表

### 既存出典（再利用）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-1696 | 日本神経免疫学会 監修. 多発性硬化症・視神経脊髄炎スペクトラム障害診療ガイドライン2023. 2023 | null | null | 書籍（CC 表示なし） | B | RESTRICTED | NP-009 |
| SRC-1789 | 日本整形外科学会・日本腰痛学会 監修、日本整形外科学会診療ガイドライン委員会・腰痛診療ガイドライン策定委員会 編. 腰痛診療ガイドライン2019 改訂第2版. 南江堂. 2019 | null | null | 書籍（南江堂）、CC 表示なし | B | RESTRICTED | PA-005、PA-006（裏づけ） |
| SRC-4431 | 日本脳卒中学会 脳卒中ガイドライン委員会 編. 脳卒中治療ガイドライン2021〔改訂2025〕（第3版）. 協和企画. 2025（ISBN 978-4-87794-241-0） | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | LF-005 |
| SRC-5413 | 理学療法士作業療法士学校養成施設指定規則（昭和41年文部省・厚生省令第3号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | PM-003（裏づけ） |
| SRC-5803 | 介護保険法（平成9年法律第123号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LF-008、LF-006（裏づけ） |
| SRC-5834 | 厚生労働省. 介護予防マニュアル第4版. 令和4年3月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | ET-010、AS-012（裏づけ）、DP-012（裏づけ）、LF-007（裏づけ） |
| SRC-5901 | 公益社団法人日本理学療法士協会（監修）、一般社団法人日本理学療法学会連合理学療法標準化検討委員会ガイドライン部会（編）. 理学療法ガイドライン 第2版. 医学書院. 2021年. ISBN 978-4-260-04697-8 | null | null | ライセンス表示を確認できず（書籍） | B | RESTRICTED | ET-008、MS-009、MS-010、NP-008、PA-006、DP-010（裏づけ）、ET-007（裏づけ）、ET-009（裏づけ）、PA-005（裏づけ） |
| SRC-5922 | 厚生労働省. 健康づくりのための身体活動・運動ガイド2023 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | ET-010（裏づけ） |
| SRC-5941 | 日本リハビリテーション医学会診療ガイドライン委員会 がんのリハビリテーション診療ガイドライン委員会 編. がんのリハビリテーション診療ガイドライン 第3版. 診断と治療社. 2026（ISBN 978-4-7878-2725-8） | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | CP-007、CP-008 |
| SRC-5961 | 厚生省. 住宅改修の種類（平成11年3月31日 厚生省告示第95号） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LF-007（裏づけ） |
| SRC-5962 | 厚生労働省. 福祉用具・住宅改修の概要（介護保険における住宅改修の概要を含む、介護保険福祉用具・住宅改修評価検討会資料） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AT-006（裏づけ）、LF-007（裏づけ） |
| SRC-5963 | 補装具の種目、購入又は修理に要する費用の額の算定等に関する基準（平成18年9月29日 厚生労働省告示第528号、令和8年8月31日 こども家庭庁・厚生労働省告示第9号による第18次改正までを反映した現行版） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | AT-005（裏づけ） |
| SRC-5964 | 補装具の適切な支給実現のための制度・仕組みの提案に関する研究班. 補装具費支給判定基準マニュアル ―支援者のための―. 平成28年3月（平成27年度厚生労働科学研究費補助金（障害者対策総合研究事業）、国立障害者リハビリテーションセンター研究所） | null | null | 厚生労働科学研究費補助金による研究報告書（ライセンス表示を確認できず） | B | GOV_JP | AT-005（裏づけ） |
| SRC-6062 | Novak I, McIntyre S, Morgan C, Campbell L, Dark L, Morton N, Stumbles E, Wilson SA, Goldsmith S. A systematic review of interventions for children with cerebral palsy: state of the evidence. Dev Med Child Neurol. 2013;55(10):885-910 | 10.1111/dmcn.12246 | 23962350 | 出版社（Wiley）の利用条件（Crossref のライセンス情報による。オープンライセンスではない） | B | RESTRICTED | NP-008（裏づけ） |
| SRC-6082 | 厚生労働省. 福祉用具・住宅改修（厚生労働省ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AT-006（裏づけ） |
| SRC-6100 | 厚生労働省. 国際生活機能分類－国際障害分類改訂版－（ICF 日本語版、厚生労働省ホームページ掲載、平成14年8月） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AS-011（裏づけ） |
| SRC-6685 | 指定居宅サービス等の事業の人員、設備及び運営に関する基準（平成11年厚生省令第37号、現行法） | null | null | 法令（省令。著作権法13条により権利の目的とならない） | C | GOV_JP | PM-005、LF-008（裏づけ） |
| SRC-6686 | 指定訪問看護の事業の人員及び運営に関する基準（平成12年厚生省令第80号、現行法） | null | null | 法令（省令。著作権法13条により権利の目的とならない） | C | GOV_JP | LF-008（裏づけ） |
| SRC-6700 | 公益社団法人日本理学療法士協会. 理学療法士業務指針. 2022年4月1日制定（附則に条文の一部修正および追記を令和8年4月4日より施行する旨の記載あり） | null | null | 協会の公表資料（CC表示なし） | B | RESTRICTED | AS-009（裏づけ）、ET-007（裏づけ） |
| SRC-6731 | 厚生労働省. 第59回理学療法士国家試験の問題および正答（令和6年実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AS-011（裏づけ）、AS-012（裏づけ）、KN-004（裏づけ） |
| SRC-6880 | 厚生労働省. 令和6年版 理学療法士作業療法士国家試験出題基準（令和6年の理学療法士・作業療法士国家試験から適用） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AS-009、BS-007、ET-007、PM-003 |
| SRC-6881 | 一般社団法人日本作業療法士協会 教育部. 作業療法教育ガイドライン（作業療法士養成教育モデル・コア・カリキュラムを含む）. 2019年10月 | null | null | 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | BS-007（裏づけ） |
| SRC-6885 | 厚生労働省. 理学療法士作業療法士養成施設ガイドライン（平成30年10月5日改正、令和2年4月1日適用） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AS-009（裏づけ）、BS-007（裏づけ）、PM-003（裏づけ）、PM-004（裏づけ） |
| SRC-6923 | 厚生労働省老健局長. 介護予防・日常生活支援総合事業のガイドラインについて（平成27年6月5日 老発0605第5号）別紙 介護予防・日常生活支援総合事業のガイドライン | null | null | 厚生労働省の公表文書（通知） | B | GOV_JP | DP-012 |
| SRC-6924 | 厚生労働省. 介護予防・日常生活支援総合事業の適切かつ有効な実施を図るための指針（令和6年3月29日 厚生労働省告示第168号） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | DP-012（裏づけ） |

### 新規出典（SRC-7500〜7599）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-7500 | Tilson JK. Validation of the modified Fresno Test: assessing physical therapists' evidence based practice knowledge and skills. BMC Med Educ. 2010;10:38 | 10.1186/1472-6920-10-38 | 20500871 | CC BY 2.0（© 2010 Tilson; licensee BioMed Central Ltd.、PMC 掲載ページの表示による） | F | OPEN | BS-006 |
| SRC-7501 | Dawes M, Summerskill W, Glasziou P, Cartabellotta A, Martin J, Hopayian K, Porzsolt F, Burls A, Osborne J; Second International Conference of Evidence-Based Health Care Teachers and Developers. Sicily statement on evidence-based practice. BMC Med Educ. 2005;5:1 | 10.1186/1472-6920-5-1 | 15634359 | CC BY 2.0（© 2005 Dawes et al; licensee BioMed Central Ltd.、PMC 掲載ページの表示による） | F | OPEN | BS-006（裏づけ） |
| SRC-7502 | Nair SP, Panhale VP, Nair N. Perceived barriers to evidence-based practice among Physiotherapy students. J Educ Health Promot. 2021;10:17 | 10.4103/jehp.jehp_410_20 | 33688526 | CC BY-NC-SA 4.0（© 2021 Journal of Education and Health Promotion、PMC 掲載ページの表示による） | B | RESTRICTED | BS-006（裏づけ） |
| SRC-7503 | Maier M, Ballester BR, Verschure PFMJ. Principles of Neurorehabilitation After Stroke Based on Motor Learning and Brain Plasticity Mechanisms. Front Syst Neurosci. 2019;13:74 | 10.3389/fnsys.2019.00074 | 31920570 | CC BY（© 2019 Maier, Ballester and Verschure、PMC 掲載ページの表示による） | F | OPEN | KN-004 |
| SRC-7504 | Dobkin BH. Strategies for stroke rehabilitation. Lancet Neurol. 2004;3(9):528-536 | 10.1016/S1474-4422(04)00851-8 | 15324721 | PMC 掲載の著者原稿（出版社の標準的な利用条件。CC 等のオープンライセンスではない） | B | RESTRICTED | KN-004（裏づけ） |
| SRC-7512 | Berzina G, Paanalahti M, Lundgren-Nilsson Å, Sunnerhagen KS. Exploration of some personal factors with the International Classification of Functioning, Disability and Health Core Set for Stroke. J Rehabil Med. 2013;45(7):609-615 | 10.2340/16501977-1171 | null | Journal of Rehabilitation Medicine（出版社、CC表示なし） | B | RESTRICTED | AS-011 |
| SRC-7514 | Montero-Odasso M, van der Velde N, Martin FC, Petrovic M, Tan MP, Ryg J, et al. World guidelines for falls prevention and management for older adults: a global initiative. Age Ageing. 2022;51(9):afac205 | 10.1093/ageing/afac205 | 36178003 | CC BY-NC（著者版リポジトリの表示による。要登録側で刊行版の表示を最終確認） | B | RESTRICTED | AS-012 |
| SRC-7524 | American College of Sports Medicine. American College of Sports Medicine position stand. Progression models in resistance training for healthy adults. Med Sci Sports Exerc. 2009;41(3):687-708 | 10.1249/MSS.0b013e3181915670 | 19204579 | © American College of Sports Medicine（CC表示なし） | B | RESTRICTED | ET-009 |
| SRC-7525 | O'Bryan SJ, Giuliano C, Woessner MN, Vogrin S, Smith C, Duque G, Levinger I. Progressive Resistance Training for Concomitant Increases in Muscle Strength and Bone Mineral Density in Older Adults: A Systematic Review and Meta-Analysis. Sports Med. 2022;52(8):1939-1960 | 10.1007/s40279-022-01675-2 | '35608815' | CC BY 4.0（© 2022 The Author(s)、PMC 掲載版の表示による） | F | OPEN | ET-009（裏づけ） |
| SRC-7526 | Prabhu RKR, Swaminathan N, Harvey LA. Passive movements for the treatment and prevention of contractures. Cochrane Database Syst Rev. 2013;(12):CD009331 | 10.1002/14651858.CD009331.pub2 | '24374605' | © The Cochrane Collaboration. Published by John Wiley & Sons, Ltd.（CC表示なし） | B | RESTRICTED | ET-008（裏づけ） |
| SRC-7536 | French SD, Cameron M, Walker BF, Reggars JW, Esterman AJ. Superficial heat or cold for low back pain. Cochrane Database Syst Rev. 2006;(1):CD004750 | 10.1002/14651858.CD004750.pub2 | 16437495 | Copyright © 2011 The Cochrane Collaboration. Published by John Wiley & Sons, Ltd.（PMC 掲載版の表示、CC 表示なし） | B | RESTRICTED | PA-005（裏づけ）、PA-006（裏づけ） |
| SRC-7537 | Hubbard TJ, Denegar CR. Does Cryotherapy Improve Outcomes With Soft Tissue Injury? J Athl Train. 2004;39(3):278-279 | null | 15496998 | © by the National Athletic Trainers' Association, Inc（PMC 掲載版の表示、CC 表示なし） | B | RESTRICTED | PA-006（裏づけ） |
| SRC-7538 | Kirker K, O'Connell M, Bradley L, Torres-Panchame RE, Masaracchio M. Manual therapy and exercise for adhesive capsulitis: a systematic review with meta-analysis. J Man Manip Ther. 2023;31(5):311-327 | 10.1080/10669817.2023.2180702 | 36861780 | © 2023 Informa UK Limited, trading as Taylor & Francis Group（PMC 掲載の著者原稿、CC 表示なし） | B | RESTRICTED | MS-009（裏づけ） |
| SRC-7539 | Lee JH, Jeon HG, Yoon YJ. Effects of Exercise Intervention (with and without Joint Mobilization) in Patients with Adhesive Capsulitis: A Systematic Review and Meta-Analysis. Healthcare. 2023;11(10):1504 | 10.3390/healthcare11101504 | 37239790 | CC BY 4.0（© 2023 by the authors、PMC 掲載ページの表示による） | F | OPEN | MS-009（裏づけ） |
| SRC-7540 | 日本整形外科学会・日本脊椎脊髄病学会 監修、日本整形外科学会診療ガイドライン委員会・腰部脊柱管狭窄症診療ガイドライン策定委員会 編. 腰部脊柱管狭窄症診療ガイドライン2021 改訂第2版. 南江堂. 2021（ISBN 978-4-524-23055-6） | null | null | 書籍（南江堂）、CC 表示なし | B | RESTRICTED | MS-010（裏づけ） |
| SRC-7548 | Novak I, Morgan C, Fahey M, Finch-Edmondson M, Galea C, Hines A, Langdon K, Mc Namara M, Paton MCB, Popat H, Shore B, Khamis A, Stanton E, Finemore OP, Tricks A, te Velde A, Dark L, Morton N, Badawi N. State of the Evidence Traffic Lights 2019: Systematic Review of Interventions for Preventing and Treating Children with Cerebral Palsy. Curr Neurol Neurosci Rep. 2020;20(2):3 | 10.1007/s11910-020-1022-z | '32086598' | © The Author(s) 2020（オープンアクセスとして PMC に掲載。CC 表示は本文で確認できなかったため RESTRICTED として扱う） | B | RESTRICTED | NP-008（裏づけ） |
| SRC-7549 | Heine M, van de Port I, Rietberg MB, van Wegen EEH, Kwakkel G. Exercise therapy for fatigue in multiple sclerosis. Cochrane Database Syst Rev. 2015;(9):CD009956 | 10.1002/14651858.CD009956.pub2 | '26358158' | Cochrane Database of Systematic Reviews（Wiley、CC 表示なし） | B | RESTRICTED | NP-009（裏づけ） |
| SRC-7550 | Latimer-Cheung AE, Martin Ginis KA, Hicks AL, Motl RW, Pilutti LA, Duggan M, Wheeler G, Persad R, Smith KM. Development of evidence-informed physical activity guidelines for adults with multiple sclerosis. Arch Phys Med Rehabil. 2013;94(9):1829-1836.e7 | 10.1016/j.apmr.2013.05.015 | '23770262' | Archives of Physical Medicine and Rehabilitation（Elsevier、CC 表示なし） | B | RESTRICTED | NP-009（裏づけ） |
| SRC-7551 | 兵庫県難病相談センター. 多発性硬化症の基礎知識と療養のポイント（神経難病の知識。監修：兵庫県立尼崎総合医療センター 脳神経内科、2025年1月） | null | null | 政府標準利用規約に準じる県の公表資料として扱う（兵庫県の公式サイト掲載） | B | GOV_JP | NP-009（裏づけ） |
| SRC-7564 | 厚生労働省老健局老人保健課長. リハビリテーションマネジメント加算等に関する基本的な考え方並びにリハビリテーション計画書等の事務処理手順及び様式例の提示について（平成27年3月27日 老老発0327第3号） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | LF-006、LF-007 |
| SRC-7565 | 榎本陽介. 脳卒中急性期のリハビリテーション ―脳卒中治療ガイドラインを中心に―. 専門リハビリテーション. 2022;21:15-20 | null | null | 学会誌（日本リハビリテーション病院・施設協会系、CC表示なし。J-STAGEで全文公開） | B | RESTRICTED | LF-005（裏づけ） |
| SRC-7576 | 東京都心身障害者福祉センター（東京都福祉局）. 補装具事業者用資料（補装具交付制度の概要。厚生労働省「補装具費支給事務取扱指針」の適合判定の定めを含む） | null | null | 東京都の公表資料（CC表示なし） | B | GOV_JP | AT-005 |
| SRC-7577 | 厚生労働省. 日常生活用具給付等事業の概要（障害者総合支援法第77条第1項第6号に基づく事業の概要と、厚生労働省告示第529号の用具の用途及び形状を含む厚生労働省ホームページの公表資料） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AT-006 |
| SRC-7578 | 河野由美（研究代表者）. 低出生体重児の成長・発達評価手法の確立のための研究. 令和3〜4年度厚生労働科学研究費補助金（成育疾患克服等次世代育成基盤研究事業）総合研究報告書. 厚生労働科学研究成果データベース（mhlw-grants.niph.go.jp） | null | null | 政府公表資料（厚生労働科学研究成果データベース） | B | GOV_JP | DP-010 |
| SRC-7579 | 河野由美（研究代表者）. 低出生体重児の中長期的な心身の健康リスクの解明とフォローアップ・支援体制の構築に向けた研究. 令和5〜7年度こども家庭科学研究費補助金（成育疾患克服等次世代育成基盤研究事業）総合研究報告書. 厚生労働科学研究成果データベース（mhlw-grants.niph.go.jp） | null | null | 政府公表資料（厚生労働科学研究成果データベース） | B | GOV_JP | DP-010（裏づけ） |
| SRC-7580 | 河野由美. 低出生体重児の成長・発達（令和7年度母子保健指導者養成研修資料）. こども家庭庁 母子保健指導者養成研修（boshikenshu.cfa.go.jp） | null | null | こども家庭庁の公表資料（CC表示なし） | B | GOV_JP | DP-010（裏づけ） |
| SRC-7592 | 公益社団法人日本理学療法士協会. 入会案内（2023年度版、協会ホームページ掲載の案内冊子PDF） | null | null | 協会の公表資料（CC表示なし） | B | RESTRICTED | PM-004 |
| SRC-7593 | 公益社団法人北海道理学療法士会. 北海道理学療法士会ニュース Northerner No.231（2022年6月、「新生涯学習制度について」を含む） | null | null | 士会の公表資料（CC表示なし） | B | RESTRICTED | PM-004（裏づけ） |
| SRC-7594 | 厚生労働省. 介護現場における感染対策の手引き 第3版（施設系・通所系・訪問系サービスなどを対象とする） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | PM-005（裏づけ） |
| SRC-7595 | リハビリテーション専門職団体協議会（日本理学療法士協会・日本作業療法士協会・日本言語聴覚士協会）. 社会保障審議会介護給付費分科会への提出資料（令和8年9月16日、訪問リハビリテーション管理者養成研修会・実務者研修会の養成状況を含む、厚生労働省ホームページ掲載） | null | null | 団体の提出資料（厚生労働省ホームページ掲載、CC表示なし） | B | RESTRICTED | PM-005（裏づけ） |

## §2 カード

```yaml
- id: BS-006
  domain: BS
  subdomain: 根拠に基づく理学療法の進め方
  assertion:
    plain_statement_ja: 根拠に基づく実践（EBP）は、最良の研究エビデンスと、臨床家の専門性と、患者の視点や置かれた状況とを統合して行う意思決定の進め方であり、理学療法でもその知識と技能が実践の土台とされる。その手順は、Sicily Statement on Evidence Based Practice が示した5ステップモデルで表される。第1ステップ（Ask）では、臨床上の不確かさを、焦点の定まった検索可能な臨床疑問へ定式化する。第2ステップ（Acquire）では、その疑問に答える研究エビデンスを検索し入手する。第3ステップ（Appraise）では、得られたエビデンスを妥当性と臨床的重要性の面から批判的に吟味する。第4ステップ（Apply）では、吟味したエビデンスを患者の視点や状況と臨床家の専門性と統合し、実践へ適用する。第5ステップ（Assess）では、自らの遂行を評価し振り返る。理学療法士の
      EBP の知識・技能を測る modified Fresno Test の検証研究（Tilson、2010）では、この5ステップが EBP の中核として教育課程と評価の基盤に置かれており、理学療法学生を対象とした調査研究でも、同じ5ステップのいずれかが遂行できないことが EBP の実施を妨げる要因になると整理されている。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7500
    source: 'Tilson JK. Validation of the modified Fresno Test: assessing physical therapists'' evidence based practice knowledge and skills. BMC Med Educ. 2010;10:38'
    doi: 10.1186/1472-6920-10-38
    pmid: '20500871'
    pmcid: PMC2896364
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2896364/
    source_license: CC BY 2.0（© 2010 Tilson; licensee BioMed Central Ltd.、PMC 掲載ページの表示による）
    legal_basis: F
    source_class: OPEN
    corroboration:
    - SRC-7501
    - SRC-7502
  uncertainty: 出典内の位置：主出典は PMC 全文で、Background に EBP の定義（最良の研究エビデンスと臨床家の専門性、患者の視点・状況の統合）と、Table 1「The 5-step EBP model」（Step 1 Ask＝不確かさを焦点の定まった検索可能な臨床疑問へ移すこと、Step 2 Acquire＝研究エビデンスの検索と入手、Step 3 Appraise＝妥当性と臨床的重要性の批判的吟味、Step
    4 Apply＝研究エビデンスと患者の視点・臨床家の専門性の統合と実践への適用、Step 5 Assess＝遂行の評価と振り返り）を本文で確認した。裏づけ1点目の Sicily Statement 本体（SRC-7501、Dawes ら 2005）は PMC 全文の合意声明で、EBP の意思決定が最良で最新かつ妥当で関連性のあるエビデンスに基づくべきこと、教育課程は5ステップモデルに立脚すべきことが
    Summary までに明記されていることを確認した。裏づけ2点目（SRC-7502、Nair ら 2021）は理学療法学生429人を対象とした調査で、Introduction に Sicily Statement に基づく5ステップの列挙（回答可能な疑問への変換、最良のエビデンスの検索と体系的な入手、妥当性・臨床的関連性・適用可能性の批判的吟味、吟味したエビデンスの実践への適用、遂行の評価）が本文で確認できた。分割案が見込んだ理学療法士業務指針（SRC-6700）による裏づけは、5ステップの手順そのものを同指針の本文で確認できなかったため点に数えず、代わりに
    Sicily Statement 本体を裏づけに組み替えた（(d)・(e) 参照）。疑問の定式化の具体的な型（PICO の要素への分解）は、確認した本文の範囲では明示がそろわなかったため本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 基礎理学療法学 理学療法の基本
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: BS-007
  domain: BS
  subdomain: 医学概論で扱う範囲の構成
  assertion:
    plain_statement_ja: 医学概論は、令和6年版の理学療法士作業療法士国家試験出題基準では、専門基礎分野「疾病と障害の成り立ち及び回復過程の促進」の大項目の1番目に置かれ、その中項目は、科学的思考の基盤、人間と生活、社会の理解の3つから構成される。小項目は、科学的思考の基盤では、医学の歴史、健康と疾病の概念と疾病分類、演繹と帰納・推論・科学的検証・臨床意思決定・ガイドラインであり、人間と生活では、コミュニケーションと人間関係、生命倫理と医の倫理であり、社会の理解では、地域社会・共生社会・多様性社会である。本カードはこの構成の一覧を示すにとどめ、各項目の内容そのものは扱わない。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6880
    source: 厚生労働省. 令和6年版 理学療法士作業療法士国家試験出題基準（令和6年の理学療法士・作業療法士国家試験から適用）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/10803000/000920163.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-6885（理学療法士作業療法士養成施設ガイドライン：養成教育の側でも、基礎分野に「科学的思考の基盤・人間と生活」が置かれ、科学的・論理的思考力を育て生命倫理と人の尊厳を理解できるようにすることが教育の目標とされ、専門基礎分野「疾病と障害の成り立ち及び回復過程の促進」では健康・疾病・障害の予防と回復過程に関する知識の習得が目標とされる）と SRC-6881（日本作業療法士協会「作業療法教育ガイドライン」2019：PT・OT
      共通の臨床医学の教育内容の最初に医学概論が置かれる）による
  uncertainty: 出典内の位置：出題基準・令和6年版の専門基礎分野 II「疾病と障害の成り立ち及び回復過程の促進」の大項目1「医学概論」の中項目・小項目の一覧（A 科学的思考の基盤：a 医学の歴史、b 健康と疾病の概念、疾病分類、c 演繹と帰納、推論、科学的検証、臨床意思決定、ガイドライン。B 人間と生活：a コミュニケーション、人間関係、b 生命倫理、医の倫理。C 社会の理解：a 地域社会、共生社会、多様性社会）を、厚生労働省公表の同基準
    PDF の本文で確認した。本カードの内容は項目の一覧そのものであるため、出題基準を1点に数えた。残りの確認は、養成施設ガイドライン（SRC-6885。厚生労働省公表のガイドライン別添の教育内容と教育の目標で、基礎分野と専門基礎分野の置かれ方を確認）と作業療法教育ガイドライン（SRC-6881。臨床医学の教育内容の構成で医学概論の位置づけを確認）の2点で、合わせて3点とした。当初見込みにあった医学概論の成書1点は、本文（版と頁）を読んで確かめることができなかったため点に数えていない（OU-004
    と同じ組み替え）。分割案の題材説明（臨床医学・社会医学・予防医学等へ分かれる医学の全体像）は出題基準の実際の項目構成とは一致しなかったため、主張は出題基準の項目一覧そのものに置き換えた（(d)・(e) 参照）。
  curriculum:
    kokushi: PT国試R6 専門基礎分野 疾病と障害の成り立ち及び回復過程の促進 医学概論
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: KN-004
  domain: KN
  subdomain: 運動学習の原理
  assertion:
    plain_statement_ja: 脳卒中後の神経リハビリテーションでは、運動学習の原理を練習の組み立てに使う。Maier ら（2019）の総説は、既存の文献から運動学習の原理を15項目に整理しており、その中には、練習の配し方に関する集中練習と分散練習、練習量（用量）、改善したい課題そのものを練習する課題特異的な練習、目標に向かう目標指向的な練習、練習内容を変える可変練習、課題の難易度を上げていくこと、結果についての明示的なフィードバックである結果の知識と、遂行についての暗示的なフィードバックである遂行の知識が含まれる。脳卒中リハビリテーションの総説（Dobkin、2004）でも、日常生活の実際の活動を取り入れた課題特異的な訓練が運動制御の改善につながること、課題指向的な機能訓練では分散した練習と断続的なフィードバックが運動学習の原理として用いられることが述べられている。すなわち、脳卒中後の練習では、課題そのものを十分な量で繰り返し、間隔の空け方と難易度の上げ方を調整し、結果と遂行の両面からフィードバックを返すことが、学習を進める組み立ての要素になる。本カードの主張は、脳卒中後の神経リハビリテーションの文脈で裏づけられる範囲に限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7503
    source: Maier M, Ballester BR, Verschure PFMJ. Principles of Neurorehabilitation After Stroke Based on Motor Learning and Brain Plasticity Mechanisms. Front Syst Neurosci. 2019;13:74
    doi: 10.3389/fnsys.2019.00074
    pmid: '31920570'
    pmcid: PMC6928101
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6928101/
    source_license: CC BY（© 2019 Maier, Ballester and Verschure、PMC 掲載ページの表示による）
    legal_basis: F
    source_class: OPEN
    corroboration:
    - SRC-7504
    - SRC-6731
  uncertainty: 出典内の位置：主出典は PMC 全文（CC BY）で、抄録と本文「Identification of Principles of Neurorehabilitation」に、運動学習の15原理（集中練習、分散練習、用量、課題特異的練習、目標指向的練習、可変練習、難易度の増加、多感覚刺激、リズムキューイング、明示的フィードバック／結果の知識、暗示的フィードバック／遂行の知識、効果器選択の調整、動作観察／身体化した練習、運動イメージ、社会的相互作用）が列挙されていることを確認した。本カードはこのうち分割案の範囲（配し方・課題特異性・難易度・2種のフィードバックを中心とする項目）に主張を限った。裏づけ1点目（SRC-7504、Dobkin
    2004）は PMC で本文を読める著者原稿で、課題特異的な訓練と集中的な練習による運動制御の改善、課題指向的機能訓練における分散練習と断続的フィードバックの使用が本文で確認できた。裏づけ2点目は第59回理学療法士国家試験（令和6年実施）の問題と正答（SRC-6731）で、午後第74問が運動学習に関する出題であり、厚生労働省公表の正答値表で正答が5であることを確認した。同回の採点除外等の対象（理学療法士の午前第42問・午後第22問）と、正答に複数の正答肢が認められた問題（午後第71問・第79問等）には午後第74問は含まれず、正答の訂正の対象にもなっていないことを厚生労働省の訂正・お詫びの公表資料で確認した。問題文・選択肢の文は写していない。分割案が見込んだ
    Kleim & Jones（2008）は、公式の経路では抄録までしか本文を確認できなかった（PMC 全文ではない）ため、点にも出典にも数えていない（(d)・(e) 参照）。なお主出典の総説が整理する原理は、健常者や動物の研究を含む文献に基づくものもあり、脳卒中患者への効果の大きさそのものは本カードでは主張しない。
  curriculum:
    kokushi: PT国試R6 基礎理学療法学 理学療法学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AS-009
  domain: AS
  subdomain: 理学療法評価学の目的と構成
  assertion:
    plain_statement_ja: 理学療法評価学は、理学療法の評価の全体像を扱う領域であり、理学療法士作業療法士国家試験出題基準・令和6年版では、専門分野「理学療法評価学」の大項目として、1 目的、2 時期と手順、3 心身機能、身体構造、4 基本動作、5 活動、参加、6 背景因子等、7 義肢、装具、支援機器、自助具等、8 疾患、障害、9 保健、予防の9つが置かれる。すなわち理学療法の評価は、心身機能・身体構造の検査・測定にとどまらず、基本動作と活動・参加の把握、背景因子等の把握、義肢・装具・支援機器等の適合の評価、疾患・障害に応じた評価、保健・予防のための評価までを含む構成であり、その目的と時期・手順が冒頭に置かれる。本カードはこの構成の一覧に限るもので、個別の検査・尺度の内容は既存の
      AS-001〜AS-005・AS-007 等の各カードを参照する。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6880
    source: 厚生労働省. 令和6年版 理学療法士作業療法士国家試験出題基準（令和6年の理学療法士・作業療法士国家試験から適用）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/10803000/000920163.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-6700（日本理学療法士協会の理学療法士業務指針。理学療法士が専門的に行う領域として健康増進・予防・治療・介入・リハビリテーション等が挙げられ、評価の対象が疾患・障害への治療にとどまらないことの裏づけ）および SRC-6885（理学療法士作業療法士養成施設ガイドライン。専門分野の教育内容として理学療法評価学が置かれ、理学療法における評価の枠組みの理解と心身機能・構造の評価に関する知識・技術の習得が教育の目標とされることの裏づけ）による
  uncertainty: 出典内の位置：出題基準の「出題基準と試験科目の対応表（理学療法士国家試験）」および専門分野 III 理学療法評価学の目次で、大項目1〜9の並びを本文で確認した。本カードの内容は出題基準の項目の一覧そのものであるため、出題基準を1点に数える一覧型の組み方（第2陣 OU-004 の実績方式）で、業務指針（SRC-6700）と養成施設ガイドライン（SRC-6885）を合わせて3点とした。個別の検査・尺度の手順や数値基準は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 理学療法評価学 目的
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AS-011
  domain: AS
  subdomain: 評価における背景因子の把握
  assertion:
    plain_statement_ja: 理学療法の評価では、心身機能や活動の状態だけでなく、その人の背景因子を合わせて把握する。ICF（国際生活機能分類）では背景因子は環境因子と個人因子からなり、環境因子は製品と用具、自然環境と人間がもたらした環境変化、支援と関係、態度、サービス・制度・政策に分類され、個人の生活機能に促進的にも阻害的にも働く。一方、個人因子は社会的・文化的な相違が大きいため
      ICF では分類項目としてはコード化されておらず、年齢、性別、居住地、生活歴、対処の仕方などを記述として把握する対象である。脳卒中の ICF コアセットを用いた研究（Berzina ら、2013）では、地域在住の脳卒中経験者243人で、年齢・性別・居住地・発症からの期間という個人因子が、本人が捉える生活機能と、環境因子が促進因子か阻害因子かの捉え方のほぼ全域と関連することが示された。したがって背景因子の把握は、聞き取りで個人因子を記述し、生活場面の観察と合わせて環境因子を促進・阻害の両面で確かめる進め方になる。ICF
      そのものの総論は RB-001 を参照する。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7512
    source: Berzina G, Paanalahti M, Lundgren-Nilsson Å, Sunnerhagen KS. Exploration of some personal factors with the International Classification of Functioning, Disability and Health Core Set for Stroke.
      J Rehabil Med. 2013;45(7):609-615
    doi: 10.2340/16501977-1171
    pmid: null
    pmcid: null
    url: https://doi.org/10.2340/16501977-1171
    source_license: Journal of Rehabilitation Medicine（出版社、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6100（厚生労働省掲載の ICF 日本語版。背景因子の構成、環境因子の第1レベルの分類（製品と用具、自然環境と人間がもたらした環境変化、支援と関係、態度、サービス・制度・政策）、個人因子は社会的・文化的に大きな相違があるために ICF では分類されていないこと）および SRC-6731（第59回理学療法士国家試験 午後第26問。ICF の環境因子にあたる項目を問う問題と正答）による
  uncertainty: 出典内の位置：主出典は本文（Journal of Rehabilitation Medicine の全文）で、対象（発症後6か月〜13年の地域在住の脳卒中経験者243人、平均年齢68歳）、4つの個人因子（年齢・性別・居住地・発症からの期間）と生活機能・環境因子との関連を回帰分析で検討した方法と結論を確認した。同研究が用いた脳卒中 ICF コアセット拡張版は166カテゴリー（心身機能59、身体構造11、活動と参加59、環境因子37）からなる。個人因子の例示（職業歴・性別・信仰する宗教が個人因子で、利用可能な保健サービスが環境因子であるという切り分け）は、第59回理学療法士国家試験
    午後第26問と厚生労働省公表の正答（正答は5）で確認した。同回の理学療法士試験で採点除外等の取扱いとなった問題（午前第42問・午後第22問等、および共通問題の該当問）には本問は含まれず、正答の訂正の対象でもないことを厚生労働省の公表資料で確認した。問題文は写していない。ICF の総論（構成要素と相互作用）は RB-001 が担い、本カードは評価場面での背景因子の把握に限る。
  curriculum:
    kokushi: PT国試R6 理学療法評価学 背景因子等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AS-012
  domain: AS
  subdomain: 保健・予防のための転倒リスクの評価
  assertion:
    plain_statement_ja: 保健・予防の場面での転倒リスクの評価は、一つの検査だけで決めず、段階を分けて組み立てる。まず受診や訪問などの機会を捉えて、過去の転倒の有無と転倒への不安、歩行の不安定さを聞き取り、転倒したことがあるか、転倒でけがをしたか、転倒後に自分で起き上がれたかといった転倒の重さの面も合わせて確かめる。次に、歩行とバランスを実際にみる評価を行い、歩行速度や Timed
      Up and Go などの歩行・バランスの検査をリスクの層別に使う。リスクが高いとみられる人には、多因子の評価（心血管系、薬剤、視覚、認知、環境など転倒に関わる要因を幅広く確かめる評価）へ進め、要因に応じた個別の介入につなげる。日本では、介護予防の入口では基本チェックリストの運動器の項目（階段を手すりや壁をつたわらずに昇れるか、何もつかまらずに椅子から立ち上がれるか、15分位続けて歩けるか、この1年間に転んだことがあるか、転倒に対する不安は大きいか）が、転倒を含む運動機能低下の拾い上げに使われる。個別の尺度の数値基準は、バランスの評価は
      AS-003（Berg Balance Scale）、Timed Up and Go は AS-004 を参照し、本カードでは扱わない。転倒予防の介入そのものは DP-009 を参照する。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7514
    source: 'Montero-Odasso M, van der Velde N, Martin FC, Petrovic M, Tan MP, Ryg J, et al. World guidelines for falls prevention and management for older adults: a global initiative. Age Ageing. 2022;51(9):afac205'
    doi: 10.1093/ageing/afac205
    pmid: '36178003'
    pmcid: null
    url: https://doi.org/10.1093/ageing/afac205
    source_license: CC BY-NC（著者版リポジトリの表示による。要登録側で刊行版の表示を最終確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-5834（厚生労働省 介護予防マニュアル第4版。基本チェックリストは25項目の質問票で、No.6〜10が運動機能を評価し、その中に過去1年間の転倒の有無と転倒に対する不安の項目が含まれること）および SRC-6731（第59回理学療法士国家試験 午後第29問。動的バランス能力の評価検査を問う問題と正答）による
  uncertainty: 出典内の位置：主出典は世界転倒ガイドライン（World Falls Guidelines、2022）の本文と付録の推奨一覧で、機会を捉えた症例発見からリスク層別、多因子評価、個別化した多領域介入へ進む流れ、歩行とバランスの評価を転倒リスク評価の一部として行う推奨、歩行速度を転倒リスクの予測に含める推奨（代替として Timed Up and Go も考慮できるが転倒予測の根拠は一貫しないとされる点を含む）を確認した。数値の切り分け（歩行速度や
    Timed Up and Go の秒数など）は本カードでは書かず、既存の AS-003・AS-004 に譲った。介護予防マニュアル第4版（SRC-5834）では、序章の基本チェックリスト（図表0-2）で運動器の5項目（No.6〜10）と、3項目以上該当で運動器の機能低下とする目安を確認した（項目文そのものは転記せず自作の文で記した）。第59回理学療法士国家試験 午後第29問（動的バランス能力の評価検査、正答は4）は、同回の採点除外等の取扱い（午前第42問・午後第22問等）には含まれず、正答の訂正の対象でもないことを厚生労働省の公表資料で確認した。問題文は写していない。本ガイドラインの対象は高齢者であり、若年者や疾患特有の転倒リスク評価にそのまま当てはめるものではない。
  curriculum:
    kokushi: PT国試R6 理学療法評価学 保健、予防
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ET-007
  domain: ET
  subdomain: 理学療法治療学の基礎
  assertion:
    plain_statement_ja: 理学療法治療学は、目的の設定、診療ガイドライン等に基づく治療プログラムの立案、疾患別・病期別・ライフステージ別のリスク管理を基礎に置き、治療手段として運動療法、物理療法、義肢・装具・支援機器・自助具等を用いる体系である。出題基準・令和6年版では、運動療法の下に全身調整運動、ポジショニング・良肢位の保持、関節可動域運動、筋力増強運動、ストレッチング、神経筋再教育、筋持久力、全身持久力、感覚・知覚再教育、協調運動、バランス練習、基本姿勢保持練習、基本動作練習、歩行練習、痛みに対する運動療法、運動学習、発達障害に対する運動療法、各種の治療手技が並び、物理療法の下に温熱・寒冷療法、電気刺激療法、電磁波療法、光線療法、超音波療法、水治療法、牽引療法、マッサージが並ぶ。これらの手段は、心身機能・身体構造、基本動作、活動・参加、背景因子等という対象の軸と、疾患・障害の場面、保健・予防の場面に応じて組み合わせて選ぶ。日本理学療法士協会の理学療法士業務指針でも、理学療法手段として運動療法、物理療法のほか、セルフケアや在宅管理のための機能訓練、職場・地域・余暇活動への統合あるいは再統合のための機能訓練、適切な機器や道具の制作の提案と適用が挙げられ、実践は検査・評価と臨床的判断、障害診断・予後・計画策定、治療プログラムの実施、結果の再評価、自己管理のための指導という流れで進めるものとされる。理学療法ガイドライン第2版は、この手段の体系について、疾患・領域別の全21章（41の疾患・領域）ごとに臨床疑問（CQ）の形で根拠を検討する構成をとっており、個別手段の内容と推奨は疾患別の各カードと各章に譲られる。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6880
    source: 厚生労働省. 令和6年版 理学療法士作業療法士国家試験出題基準（令和6年の理学療法士・作業療法士国家試験から適用）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/10803000/000920163.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-6700（理学療法士業務指針。理学療法手段の列挙と実践の流れ）および SRC-5901（理学療法ガイドライン第2版。疾患・領域別の章構成）による
  uncertainty: 本カードは治療手段の体系の一覧そのものを内容とするため、出題基準の項目の一覧を1点に数える組み方（BRIEF の条件）を用いた。出典内の位置：出題基準・令和6年版 専門分野 Ⅳ 理学療法治療学の大項目1「基礎」（中項目：目的、治療プログラムの立案、リスク管理）、大項目2「運動療法」と大項目3「物理療法」の小項目の列挙、大項目4〜10（義肢・装具・支援機器・自助具等、心身機能・身体構造、基本動作、活動・参加、背景因子等、疾患・障害、保健・予防）の構成を、同基準の公式
    PDF 本文で確認した。業務指針（SRC-6700）は第4章「理学療法の実践」1（理学療法手段の列挙と、検査・評価から自己管理のための指導までの実践の流れ）を協会公式 PDF 本文で確認した。ガイドライン第2版（SRC-5901）の全21章・41疾患・領域という構成は、Minds ガイドラインライブラリの CQ 一覧（第1章〜第21章）と医学書院の書籍ページの序文で確認したもので、各章の推奨文は本カードでは扱わない。個別手段の内容は既存の
    ET-001〜ET-006、PA-001〜PA-004、AT-001〜AT-004 等のカードを参照する。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ET-008
  domain: ET
  subdomain: 関節可動域訓練とストレッチング
  assertion:
    plain_statement_ja: 関節可動域訓練とストレッチングは、理学療法ガイドライン第2版では一律の手技としてではなく、疾患・病態ごとの章の臨床疑問（CQ）の中で、対象となる関節や制限の成り立ちに応じて検討される。脳卒中の章では、脳卒中患者に対する関節可動域運動が CQ として問われ、日本理学療法士協会が公開した同ガイドラインのパブリックコメント原稿では、関節可動域の改善や歩行能力の向上のために、足関節背屈の関節可動域運動を行うことが条件付きで推奨され（推奨の条件は足関節背屈の関節可動域運動であること）、エビデンスの強さは弱い（C）とされた。同原稿のメタアナリシスでは、主として足関節背屈を対象とした介入で関節可動域、快適歩行速度、バランス能力に有意な改善が認められた一方、ADL
      では有効性は示されなかった。同原稿では、関節可動域運動は徒手による筋の持続伸長で筋緊張亢進を抑え、関節可動域制限を予防する目的で従来行われてきたと説明され、害については強度や可動範囲を調整することで軽減できるとされる。一方、他動運動一般については、Cochrane レビュー（Prabhu ら、2013）で、拘縮の治療・予防に有効かどうかは明らかでなく、関節可動性・痙縮・疼痛への効果のエビデンスの確実性は非常に低いとされている。ストレッチングも同様に、上腕骨外側上顆炎に対する手関節伸筋群の伸張運動、アキレス腱障害に対するストレッチングと徒手療法の比較のように、病態ごとの
      CQ で個別に検討される手段であり、その進め方は対象関節と制限の背景を評価し、痛みの出現に注意しながら強度と可動範囲を調整して決める。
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
    corroboration: SRC-7526（Prabhu ら、Cochrane Database Syst Rev 2013。他動運動の拘縮への効果は明らかでなく、エビデンスの確実性は非常に低い）による
  uncertainty: 出典内の位置：第1章 脳卒中理学療法ガイドライン CQ2「脳卒中患者に対して関節可動域運動は有用か」。推奨文・推奨の条件・投票結果・メタアナリシスの結果（関節可動域 MD 1.72、快適歩行速度 MD 9.95、バランス能力 MD 4.02、ADL MD -3.95 で有意でない）は、日本理学療法士協会が公開した同 CQ のパブリックコメント原稿（CQ2-1 推奨文シート）の本文で確認した。書籍本文そのものの照合ではないため、刊行版との差異の有無は登録側で照合されたい（(d)
    参照）。ストレッチングに関する CQ の存在（第8章 上腕骨外側上顆炎 CQ1、第14章 アキレス腱障害 CQ2）と、関節可動域運動が各疾患章の CQ に現れる構成は、Minds ガイドラインライブラリの CQ 一覧で確認した範囲に限り、それらの CQ の推奨の向き・強さは書いていない。原稿中の個別試験の実施方法（保持時間・回数・頻度などの数値）は本カードでは扱わない。裏づけの Cochrane
    レビューは神経学的状態にある者を対象とした2件のランダム化研究（計122人）に基づく。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ET-009
  domain: ET
  subdomain: 筋力増強訓練の処方の原則
  assertion:
    plain_statement_ja: 筋力増強訓練の処方は、目標とする適応に向けて負荷を段階的に高める漸増負荷の考え方を土台に置く。米国スポーツ医学会（ACSM）のポジションスタンド（2009）は、特定のトレーニング目標へのさらなる適応を促すには漸増的な抵抗トレーニングのプロトコルが必要であるとし、求心性・遠心性・等尺性の筋活動と、単関節・多関節の両側性・片側性の運動を用いること、大きな筋群から小さな筋群へ、多関節運動から単関節運動へ、高強度から低強度へという順序で運動強度を保つ組み立てを示している。負荷の進め方については、決めた反復回数を1〜2回上回って実施できるようになった時点で、その負荷を2〜10％増やすことが示され、初心者では8〜12RM
      に相当する負荷、中級から上級では1〜12RM の幅を周期化して用い、最終的には高負荷を重視することが示される。漸増抵抗トレーニングの効果については、65歳以上の高齢者を対象にレッグプレスまたは膝伸展の1RM の変化を報告したランダム化比較試験14件の系統的レビューとメタアナリシス（O'Bryan ら、2022）で、下肢筋力の有意な向上が示されている。理学療法ガイドライン第2版でも、筋力強化・増強は、脳卒中（第1章
      CQ4）、変形性膝関節症の人工膝関節全置換術後・高位脛骨骨切り術後への漸増膝伸展筋力強化運動（第12章 CQ5・CQ7）、フレイルへの抵抗運動（第20章 CQ1）、地域在住健常高齢者への低強度筋力トレーニング（第21章 CQ1）のように、対象ごとに CQ として検討される。なお、ACSM の数値は健康な成人を対象とした処方の原則であり、患者への適用では疾患・病期に応じた負荷設定と過負荷への注意が前提になる。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7524
    source: American College of Sports Medicine. American College of Sports Medicine position stand. Progression models in resistance training for healthy adults. Med Sci Sports Exerc. 2009;41(3):687-708
    doi: 10.1249/MSS.0b013e3181915670
    pmid: '19204579'
    pmcid: null
    url: https://pubmed.ncbi.nlm.nih.gov/19204579/
    source_license: © American College of Sports Medicine（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7525（O'Bryan ら、Sports Med 2022。漸増抵抗トレーニングによる高齢者の下肢筋力向上のメタアナリシス）および SRC-5901（理学療法ガイドライン第2版。筋力強化が対象ごとの CQ として検討される構成）による
  uncertainty: 出典内の位置：ACSM ポジションスタンドの要約（Summary）で、漸増の必要性、筋活動と運動の選択、運動の順序、初心者8〜12RM・中級から上級1〜12RM の周期化、目標反復回数を1〜2回上回った時点での2〜10％の負荷増加、頻度の目安を本文（公式の全文 PDF と PubMed 抄録）で確認した。本カードに書いた数値はこの処方の原則の範囲に限り、個別の機器の設定値や疾患別の処方の数値は扱わない。同スタンドの対象は健康な成人であり、患者集団への直接の処方ではない点に注意が要る。効果の主張は裏づけの
    O'Bryan ら（2022、CC BY 4.0、PMC9325860）のメタアナリシス（筋力の標準化平均差の変化 1.1％、95％信頼区間 0.73〜1.47）に基づく範囲に限った。理学療法ガイドライン第2版の各 CQ の推奨文本文は確認できていないため、同ガイドラインについては CQ の構成までに主張を限り、推奨の向き・強さは書いていない。分割案の3点の見込みにあった国家試験の問題と正答は、本パートでは
    ACSM ポジションスタンド本文で原則を直接確認できたため使わなかった（(e) 参照）。既存の ET-004（急性心筋梗塞後のレジスタンストレーニング処方）とは対象と範囲が異なる。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ET-010
  domain: ET
  subdomain: 運動の継続に向けた自己管理支援
  assertion:
    plain_statement_ja: 運動の継続に向けた自己管理支援では、支援者が運動を処方して終わりにせず、本人が自分の生活の中で運動を続けられる状態をつくることが目的になる。介護予防マニュアル第4版の第2章「運動器の機能向上マニュアル」の運動プログラムは、比較的短期間の実施で運動機能の改善を図るとともに、利用者自身が改善の方法を習得し生活に定着させることに主眼を置き、週1回の開催だけでは十分な運動量とは言い難いため、自宅でも運動を行えるよう指導しモニタリングすることが求められるとする。自己管理の道具として、同マニュアルの別添資料2-5「目標設定、セルフ・モニタリング、自己強化（例）」では、運動カレンダーに、誰と運動したか、日々の達成度（よくできた、あまりできなかった、まったくできなかった）と1か月の目標達成度を本人が記入する様式が示されている。すなわち継続支援は、目標設定、セルフ・モニタリング、自己強化を組み合わせ、本人が目標を共有し、実施を記録して振り返り、達成を自分で認められるようにする進め方であり、支援者はその記録をもとに実施状況を確認しながら支える。身体活動・運動の量そのものの推奨は
      ET-003 を、介護予防の運動プログラムの構成は ET-006 を参照し、本カードは継続のための自己管理支援に限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5834
    source: 厚生労働省. 介護予防マニュアル第4版. 令和4年3月
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/stf/newpage_25277.html
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5922（厚生労働省. 健康づくりのための身体活動・運動ガイド2023。個人差を踏まえて強度や量を調整し、可能なものから始めるという進め方の原則）による
  uncertainty: 出典内の位置：第2章 運動器の機能向上マニュアル（プログラムの趣旨＝利用者自身が改善の方法を習得し生活に定着させること、自宅での運動の指導とモニタリングの求めは ET-006 の検証で同章 §2-2-4 の本文を確認済み）と、別添資料2-5「目標設定、セルフ・モニタリング、自己強化（例）」の運動カレンダー様式（誰と行ったか、日々の達成度の自己評価、1か月の目標達成度を記入する欄）を、厚生労働省ホームページ掲載の第4版の資料で確認した。目標設定・セルフモニタリング・自己強化の3つの技法の詳しい解説文（具体的な行動目標の立て方など）は旧版マニュアルの本文で確認したもので、第4版の本文そのものでは逐語照合できていないため、本カードの主張は第4版で確認した様式と趣旨の範囲に限った（(d)
    参照）。対象は介護予防事業の利用者（生活機能の低下が見られる高齢者）であり、すべての患者への一般論として書いていない。効果の数値的な主張は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 背景因子等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PA-005
  domain: PA
  subdomain: 温熱療法
  assertion:
    plain_statement_ja: 温熱療法（表在温熱）の位置づけは病態によって異なり、一律に定まるものではない。腰痛については、腰痛診療ガイドライン2019が、加熱ラップや加熱毛布による表在熱について、急性および亜急性の腰痛で短期間の疼痛と障害を軽減するエビデンスがある一方、慢性腰痛に対する効果のエビデンスはなく、温熱治療を推奨する高品質のエビデンスは存在しないとしている。同ガイドラインの
      Clinical Question 3（物理・装具療法）では温熱治療の形式上の推奨度は2（行うことを弱く推奨する、合意率80パーセント、エビデンスの強さC）と置かれたが、物理・装具療法全体についての推奨の強さの判定は「明確な推奨ができない」とされた。根拠となった Cochrane レビュー（French ら、2006、9試験1,117人）でも、加熱ラップは急性・亜急性腰痛の疼痛と障害を短期的に小さく軽減する中等度のエビデンスがあるにとどまり、運動療法を加えると疼痛の軽減と機能の改善がさらに得られたとされる。害としては皮膚の発赤が報告されている（治療群123例中6例、プラセボ群120例中1例）。理学療法ガイドライン第2版でも、温熱は物理療法の総論としてではなく、背部機能障害の章で腰椎椎間板ヘルニアと非特異的腰痛に対する物理療法（温熱・寒冷・電気・牽引）の一つとして臨床疑問（CQ）の中で検討される。すなわち表在温熱は、急性・亜急性腰痛の短期的な疼痛緩和を目的とする補助的な手段であり、慢性腰痛や他の病態へそのまま当てはめられるものではない。
    condition:
      region: 日本
      対象: 理学療法士の学生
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
    corroboration:
    - SRC-7536
    - SRC-5901
  uncertainty: 出典内の位置：腰痛診療ガイドライン2019 Clinical Question 3 の推奨表（温熱治療は推奨度2・合意率80パーセント・エビデンスの強さC）と解説 4）温熱治療（高品質のエビデンスがないこと、急性・亜急性腰痛での短期の疼痛・障害の軽減、慢性腰痛へのエビデンスがないこと、皮膚の発赤の件数、委員会の投票で委員10名全員が「行うことを弱く推奨する」であったこと）を、Minds
    掲載のガイドライン本文 PDF で確認した。物理・装具療法全体の推奨の強さが「明確な推奨ができない」とされた点は、既存カード PA-004（牽引療法）と同じ事情であり、本カードでも形式上の推奨度と併記した。Cochrane レビュー（SRC-7536）の数値（9試験1,117人、加熱ラップの疼痛軽減の加重平均差1.06）は PMC 掲載の全文で確認した。理学療法ガイドライン第2版（SRC-5901）については、第6章
    背部機能障害の腰椎椎間板ヘルニア CQ3 と非特異的腰痛 CQ3 が物理療法（温熱・寒冷・電気・牽引）を問う CQ であることを Minds の CQ 一覧で確認したにとどまり、同書の推奨文本文は照合できていないため、同書に基づく推奨の向き・強さは書いていない。温熱の温度・実施時間などの機器の数値は本カードでは扱わない。なお、腰部脊柱管狭窄症については温熱療法の有用性は示されていない（SRC-7540
    の Clinical Question 3）が、これは MS-010 の範囲であり本カードの主張には含めていない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PA-006
  domain: PA
  subdomain: 寒冷療法
  assertion:
    plain_statement_ja: 寒冷療法は、急性の軟部組織損傷への応急的な手段として広く用いられているが、その効果を裏づけるエビデンスは限られており、理学療法ガイドライン第2版でも物理療法の総論として一律の推奨が置かれるのではなく、病態ごとの臨床疑問（CQ）の中で扱われる。具体的には、背部機能障害の章では腰椎椎間板ヘルニアと非特異的腰痛への物理療法（温熱・寒冷・電気・牽引）の一つとして、関節リウマチではアイスマッサージを含む物理療法として、寛骨臼大腿骨症候群（FAI）では理学療法の構成要素の一つとして、それぞれ推奨できるかが問われている。腰痛については、腰痛診療ガイドライン2019が、日本の実臨床で用いられている事例が少なくエビデンスも限られることから、寒冷治療には推奨度を掲載しないと決めており、Cochrane
      レビュー（French ら、2006）でも、腰痛への寒冷の効果を評価するにはエビデンスが不十分で、温熱との差についても結論は一致していない。急性軟部組織損傷を対象としたランダム化比較試験の系統的レビュー（Bleakley ら、2004。Hubbard と Denegar による要約と批評）では、氷と運動の併用や術後の疼痛軽減には一定の支持がある一方、対象となった22試験の方法論の質は低く（PEDro
      スコア平均10点中3.4点）、最適な実施方法は示されておらず、肉離れや筋挫傷を対象とした研究はなかった。したがって寒冷療法は、急性期の疼痛軽減を目的とする補助的な手段として位置づけられ、有効性が確立した治療ではない。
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
    corroboration:
    - SRC-1789
    - SRC-7536
    - SRC-7537
  uncertainty: 出典内の位置：理学療法ガイドライン第2版の CQ の構成は Minds ガイドラインライブラリ掲載の同ガイドラインの CQ 一覧で確認した（第6章 背部機能障害の腰椎椎間板ヘルニア CQ3・非特異的腰痛 CQ3、第10章 手関節・手指機能障害の関節リウマチ CQ2、第11章 股関節機能障害の寛骨臼大腿骨症候群 CQ1・CQ2）。各 CQ の推奨文そのものは書籍本文で照合できなかったため、本カードでは各病態への推奨の強さや方向は書いていない。腰痛への寒冷については、腰痛診療ガイドライン2019（SRC-1789）Clinical
    Question 3 の解説冒頭（寒冷治療は推奨度を掲載しないと決定した旨）と、同解説が引用する Cochrane レビュー（SRC-7536、PMC 掲載の全文で、腰痛への寒冷のエビデンスが不十分で結論を出せないことを確認）に基づく。急性軟部組織損傷の系統的レビューの内容（22試験、PEDro スコア平均3.4点、肉離れ・筋挫傷の研究がないこと）は、原レビューの全文ではなく、その要約と批評である
    SRC-7537 の PMC 掲載の全文で確認した範囲に限る。寒冷の温度・実施時間などの機器の数値は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MS-009
  domain: MS
  subdomain: 肩関節周囲炎への理学療法
  assertion:
    plain_statement_ja: 理学療法ガイドライン第2版の第7章「肩関節機能障害理学療法ガイドライン」の肩関節周囲炎は、病期で分けた8つの臨床疑問（CQ）で構成される。炎症期については、理学療法と薬物療法の併用（CQ1）、理学療法士による介入とセルフエクササイズの併用（CQ2）、運動療法と物理療法の併用（CQ3）、理学療法士による運動療法と徒手療法の併用（CQ4）、運動療法とポジショニング（リラクゼーションを含む）の比較（CQ5）、痛みを生じさせない愛護的運動療法と痛みを許容する積極的運動療法の比較（CQ6）が問われ、拘縮期については、理学療法士による介入とセルフエクササイズの併用（CQ7）と、理学療法士による運動療法と徒手療法の併用（CQ8）が問われる。すなわち肩関節周囲炎の理学療法は、病期に応じて、理学療法士の介入にセルフエクササイズを組み合わせること、徒手療法を併用すること、炎症期には痛みを生じさせない運動と痛みを許容する運動のどちらを選ぶかが検討の軸になる。もっとも、徒手療法と運動の効果そのものについては、癒着性関節包炎（肩関節周囲炎）を対象とした系統的レビューとメタアナリシス（Kirker
      ら、2023、16研究）で、疼痛・障害・外旋可動域のいずれについても短期・長期とも有意な効果は示されず、エビデンスの質は非常に低いから低い範囲にとどまり、介入の用量についての推奨はできないとされた。別のメタアナリシス（Lee ら、2023、9研究）では、運動単独と関節モビライゼーションを併用した運動のどちらも関節可動域と主観的な症状に大きな効果を示し、可動域では併用が運動単独より大きな効果を示した一方、主観的な機能と疼痛の改善は運動単独で大きかったとされ、結果は研究間で一致していない。病期と症状に合わせて運動と徒手療法の組み合わせを調整する、という枠組み自体はガイドラインの
      CQ の置き方と一致するが、組み合わせの優劣を一律に決める根拠はまだ弱い。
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
    corroboration:
    - SRC-7538
    - SRC-7539
  uncertainty: 出典内の位置：理学療法ガイドライン第2版 第7章の肩関節周囲炎 CQ1〜CQ8 の構成は、Minds ガイドラインライブラリに掲載された同書の CQ 一覧で確認した。同書の推奨文・ステートメントの本文は公開範囲では確認できなかったため（第2陣 MS-006〜MS-008 と同じ事情）、本カードは同章の CQ の枠組み（病期の分け方と、併用の組み合わせの問いの立て方）までに主張を限り、各
    CQ への推奨の向きや強さは書いていない。効果に関する主張は、PMC で全文を確認した裏づけ2点（SRC-7538 と SRC-7539）に基づく。両レビューの対象は英語圏の文献でいう癒着性関節包炎（adhesive capsulitis、いわゆる凍結肩）であり、日本の肩関節周囲炎の診断範囲と完全には一致しない点に注意が要る。薬物療法そのもの（CQ1 で併用が問われる対象）は本カードでは扱わず、国内承認・保険適用の確認も行っていない。運動の負荷・回数などの具体的な処方は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MS-010
  domain: MS
  subdomain: 腰部脊柱管狭窄症への理学療法
  assertion:
    plain_statement_ja: 理学療法ガイドライン第2版の第6章「背部機能障害理学療法ガイドライン」では、腰部脊柱管狭窄症について「最適な理学療法として何を選択すべきか」という単一の臨床疑問（CQ）が置かれている。日本理学療法士協会が公開した同章のパブリックコメント原稿では、この CQ に対して、各種療法を組み合わせた複合的な理学療法を条件付きで推奨するとされ（エビデンスの強さは弱い、作成グループの投票では条件付き推奨が11名中10名）、その条件は、徒手療法・物理療法・運動療法などを漫然と複合的に行うのではなく、病態に応じた療法を組み合わせて実施することとされた。根拠となった研究では、複合的な理学療法により背部痛と下肢痛の中期（3か月）の有意な改善がメタアナリシスで確認され、歩行能力の改善も1編のランダム化比較試験で示された一方、日常生活活動（ADL）には対照との差がなく、採用された論文が少ないためエビデンス全体の強さは弱いと判断された。疾患側の診療ガイドラインである腰部脊柱管狭窄症診療ガイドライン2021でも、運動療法を行うことを提案する（推奨度2、合意率92パーセント、エビデンスの強さB）とされ、専門家の指導下に行う運動療法は、痛みの軽減や身体機能・ADL・QOL
      の改善にセルフトレーニングよりも有効である一方、最適な運動療法の種類は明らかになっていないとされる。すなわち腰部脊柱管狭窄症の理学療法は、単独の手技ではなく、専門家の指導のもとで病態に応じて運動療法を軸に複数の療法を組み合わせることが位置づけであり、個々の療法の優劣や最適な運動の種類は定まっていない。慢性腰痛への運動療法は既存カード MS-003 を参照し、本カードでは扱わない。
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
    url: https://www.jspt.or.jp/upload/jspt/obj/files/guideline/publiccomment/CQ11%E3%80%80%E8%83%8C%E9%83%A8%E9%9A%9C%E5%AE%B3.pdf
    source_license: ライセンス表示を確認できず（書籍）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7540
  uncertainty: 出典内の位置：理学療法ガイドライン第2版 第6章の腰部脊柱管狭窄症の CQ が単一であることは Minds の CQ 一覧で確認し、推奨文・推奨の条件・推奨の強さ（条件付き推奨）・エビデンスの強さ（弱い）・投票結果（条件付き推奨10名、双方に対する条件付き推奨1名）と解説（中期の疼痛改善、歩行能力の改善、ADL に差がないこと）は、日本理学療法士協会の公式サイトで公開された同章のパブリックコメント原稿（背部疾患理学療法ガイドライン－腰部脊柱管狭窄症、Clinical
    Question 11）の本文で確認した。パブリックコメント原稿は刊行版の書籍本文そのものではないため、刊行版との差異の有無は登録側で書籍本文により照合されたい（(d) 参照）。同原稿の PICO の介入リストには超音波治療・投薬・硬膜外ブロックも含まれるが、これらは比較・複合療法の構成要素として挙げられたものであり、本カードでは理学療法の範囲を超える投薬・ブロックには触れていない。腰部脊柱管狭窄症診療ガイドライン2021（SRC-7540）の
    Clinical Question 2（運動療法、p.32）の推奨文・推奨度・合意率・エビデンスの強さは Minds 掲載のガイドライン本文 PDF で確認した。なお同ガイドラインの Clinical Question 3 では、装具療法・物理療法については明確な推奨ができず（エビデンスの強さD）、温熱療法の有用性は示されていないとされており、複合的理学療法の中の物理療法の位置づけはこの範囲に限られる。運動の種類・負荷などの具体的な処方は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NP-008
  domain: NP
  subdomain: 脳性麻痺
  assertion:
    plain_statement_ja: 脳性麻痺の理学療法は、粗大運動機能の重症度に応じて介入を組み立てる。理学療法ガイドライン第2版の第4章「小児理学療法ガイドライン」は、脳性麻痺について、GMFCSレベルⅠ〜Ⅱの軽度な児を対象に筋力増強トレーニング、トレッドミルトレーニング、ゲームを使用したトレーニング、機能的電気刺激の4つの臨床疑問（CQ）を置き、GMFCSレベルⅢ〜Ⅳの中等度な児を対象に筋力増強トレーニングと免荷ありのトレッドミルトレーニングの2つのCQを置いて、重症度で分けて理学療法が推奨されるかを検討する構成になっている。介入の効果に関する系統的レビュー（Novakら、2020）では、脳性麻痺児への関連職種の介入のうち有効と判定されたものに、目標指向型トレーニング、課題特異的トレーニング、筋力トレーニング、トレッドミルトレーニング（部分免荷式を含む）、体力トレーニング、移動トレーニング、ホームプログラムなどが含まれ、子ども自身が活動する能動的な課題練習が有効な介入の中心にある。したがって脳性麻痺の理学療法では、まず粗大運動機能の水準を把握し、その水準で実施できる能動的な課題練習を軸に、筋力と歩行のトレーニングを組み合わせる。GMFCSの分類そのものは既存カード
      DP-005 を参照する。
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
    url: https://minds.jcqhc.or.jp/summary/c00687/
    source_license: ライセンス表示を確認できず（書籍）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7548（Novakら、2020。有効と判定された関連職種の介入の一覧を PMC 掲載の本文で確認）、SRC-6062（Novakら、2013。同系統の系統的レビューで、介入を根拠の強さで整理する枠組みの前身）による
  uncertainty: 出典内の位置：理学療法ガイドライン第2版 第4章「小児理学療法ガイドライン」の脳性麻痺の項（軽度な児へのCQ1〜CQ4、中等度な児へのCQ5〜CQ6）。CQの構成は Minds ガイドラインライブラリ掲載の同ガイドラインの CQ 一覧で確認した。各CQへの推奨文の本文は書籍本文で照合できなかったため、本カードでは推奨の向きや強さは書いていない。Novakら（2020、SRC-7548）の有効な介入の一覧は、PMC
    掲載本文の抄録と本文で確認したもので、個別の介入の効果量は本カードでは扱わない。GMFCSレベルⅤの児へのCQは同章には置かれておらず、本カードの枠組みはレベルⅠ〜Ⅳの範囲である。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NP-009
  domain: NP
  subdomain: 多発性硬化症
  assertion:
    plain_statement_ja: 多発性硬化症の理学療法は、疲労への効果と再発のリスクに配慮して運動療法を進める。運動療法の効果と安全性を検討したコクランレビュー（Heineら、2015、45試験・2,250人）では、運動療法は自己報告による疲労を軽減し（運動をしない対照との比較で標準化平均差マイナス0.53）、とくに持久性トレーニング、持久性と筋力を組み合わせた混合トレーニング、ヨガなどのその他のトレーニングで効果がみられた。再発の報告数は運動群25件、運動をしない対照群26件で、運動療法が再発のリスクを高めることは示されず、運動療法は害なく処方できると結論された。進め方の目安として、根拠に基づく身体活動ガイドライン（Latimer-Cheungら、2013）は、軽度から中等度の障害のある成人では、体力面の重要な利益を得るために、中等度の有酸素運動を1回30分・週2回と、主要な筋群の筋力トレーニングを週2回行うことを示している。あわせて、体温の上昇で神経症状が一過性に悪化するウートフ徴候があるため、運動や入浴で体温を上げすぎない配慮が要る。国内の多発性硬化症・視神経脊髄炎スペクトラム障害診療ガイドライン2023でも、痙縮への対処は診療におけるQ&Aの対象とされている。疾患の病態・診断・薬物治療は医学カード
      ND-050 等を参照し、本カードは理学療法の進め方に限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-1696
    source: 日本神経学会 監修、「多発性硬化症・視神経脊髄炎スペクトラム障害診療ガイドライン」作成委員会 編. 多発性硬化症・視神経脊髄炎スペクトラム障害診療ガイドライン2023. 医学書院. 2023
    doi: null
    pmid: null
    pmcid: null
    url: https://www.igaku-shoin.co.jp/book/detail/113718
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7549（Heineら、2015。疲労への効果と再発件数の比較を PubMed 掲載の抄録で確認）、SRC-7550（Latimer-Cheungら、2013。有酸素運動と筋力トレーニングの量の目安を抄録で確認）、SRC-7551（兵庫県難病相談センターの公表資料。ウートフ徴候と体温への配慮、適度な運動の位置づけ）による
  uncertainty: 版の確認：2023年版（医学書院、2023年9月発行、B5判324頁）が現行版で、2017年版からの改訂であること、2023年版の後に新しい版が出ていないことを出版社の書籍ページと国立国会図書館の書誌で確認した。出典マスター SRC-1696 の監修表記は「日本神経免疫学会」となっているが、出版社と国立国会図書館の書誌では「日本神経学会 監修」（作成には日本神経免疫学会等が協力）であり、本カードの
    source は書誌の表記に合わせた（(d) 参照）。同ガイドラインのリハビリテーションや疲労を扱うQ&Aの本文は公開範囲では読めなかったため、効果と進め方の主張は裏づけ3点に置き、ガイドラインについては痙縮への対処が第III章のQ&Aの対象であること（分担執筆者の業績一覧で同ガイドライン pp.244-246 の痙縮のQ&Aを確認）までに限った。コクランレビューの対象は主に再発寛解型で総合障害度（EDSS）が6.0未満の患者であり、重度の障害のある患者への当てはめには注意が要る。再発の定義と報告は試験ごとに不十分だったことも同レビューに記されている。本カードでは薬剤名には触れていない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CP-007
  domain: CP
  subdomain: 乳がん術後
  assertion:
    plain_statement_ja: 乳がん術後の理学療法では、患側の肩関節可動域訓練などの術後リハビリテーションを行うことが推奨される（がんのリハビリテーション診療ガイドライン第2版、第6章CQ01、グレード1A、強い推奨でエビデンスの確実性は強）。開始時期については、積極的な肩関節可動域訓練は術直後からではなく術後5〜8日目から開始することが推奨される（同CQ02、グレード1B、強い推奨でエビデンスの確実性は中）。これは、開始を遅らせた群ではドレーン排液量の増加や漿液腫の発生が少なく感染のリスクが下がる一方で、関節可動域の改善は少なくとも術後4〜6週までは遅れるという、益と害の比較に基づく判断であり、早期の可動域の回復よりも合併症の回避が重視された。現行の第3版（2026年）でも、第6章「乳がん・婦人科がん」に、乳がん手術を行った患者への術後リハビリテーション治療（肩関節可動域訓練など）を行うかを問うBQ01と、乳房再建術後の同様のCQ01が置かれている。がんのリハビリテーションの時期と目的の4分類は既存カード
      CP-002 を参照し、本カードは乳がん術後の理学療法の進め方に限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5941
    source: 日本リハビリテーション医学会診療ガイドライン委員会 がんのリハビリテーション診療ガイドライン委員会 編. がんのリハビリテーション診療ガイドライン 第3版. 診断と治療社. 2026（ISBN 978-4-7878-2725-8）
    doi: null
    pmid: null
    pmcid: null
    url: http://www.jsco-cpg.jp/rehabilitation/guideline/
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置と版の扱い：推奨文とグレードは第2版（2019年、金原出版）の本文で確認した（第6章「乳がん・婦人科がん」CQ01＝術後リハビリテーション治療を行うことを推奨する・グレード1A、CQ02＝積極的な肩関節可動域訓練を術後5〜8日目から開始することを推奨する・グレード1B、益と害のバランス評価の記述。日本癌治療学会のがん診療ガイドラインのサイトに掲載された同ガイドライン本文で確認）。現行版は第3版（診断と治療社、2026年8月、ISBN
    978-4-7878-2725-8。出典マスター SRC-5941 の登録と一致）で、第3版では第6章のCQ構成がBQ01（乳がん手術後のリハビリテーション治療）・BQ02（乳がん患者への運動療法）・CQ01（乳房再建術後）等に組み替えられたことを出版社の電子版の目次で確認したが、第3版の推奨文そのものの逐語照合はできていない。取り込みの前に、第3版の本文でBQ01の推奨を確認されたい（(d)
    参照）。術後5〜8日目という開始時期は第2版の推奨であり、第3版で変更されていないかの確認も同じく未了である。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CP-008
  domain: CP
  subdomain: 骨転移
  assertion:
    plain_statement_ja: 骨転移のある患者の理学療法は、運動療法の前に、病的骨折や脊髄圧迫による麻痺のリスクを評価することから始める。がんのリハビリテーション診療ガイドライン第2版は、骨転移を有する患者に対して、病的骨折や脊髄圧迫による麻痺などのリスクを予測するための評価を行うことを推奨し（第7章CQ03、グレード1C、強い推奨でエビデンスの確実性は弱）、骨転移によりADLやQOLが障害されている患者に対しては、リハビリテーション治療（運動療法）を行うことを提案している（同CQ07、グレード2C、弱い提案）。同じ章には、病的骨折や脊髄圧迫の危険性がある患者への装具の使用（CQ08）や、リハビリテーションの目標設定のための生命予後の予測評価法の使用（CQ10）もCQとして置かれている。現行の第3版（2026年）でも、第7章「骨軟部腫瘍」に、脊椎転移を有する患者への脊柱不安定性や脊髄圧迫による麻痺のリスク評価（BQ01）、長管骨・骨盤骨転移を有する患者への病的骨折のリスク評価（BQ02）、骨転移を有する患者へのリハビリテーション治療（運動療法・ADL訓練・患者指導）（CQ02）が置かれている。すなわち、骨転移があっても一律に安静とするのではなく、転移の部位ごとに骨折と脊髄圧迫のリスクを評価し、その結果に応じて運動療法と装具を使い分けるのが進め方である。リハビリテーション実施前に病的骨折や脊髄圧迫のリスクを評価する原則は既存カード
      CP-002 も参照する。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5941
    source: 日本リハビリテーション医学会診療ガイドライン委員会 がんのリハビリテーション診療ガイドライン委員会 編. がんのリハビリテーション診療ガイドライン 第3版. 診断と治療社. 2026（ISBN 978-4-7878-2725-8）
    doi: null
    pmid: null
    pmcid: null
    url: https://minds.jcqhc.or.jp/summary/c00515/
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置と版の扱い：第7章のCQ構成（CQ03＝リスクを予測するための評価、CQ07＝ADLやQOLが障害されている患者へのリハビリテーション治療（運動療法）、CQ08＝装具、CQ10＝生命予後の予測評価法）は、Minds ガイドラインライブラリ掲載の第2版（2019年）の目次で確認した。推奨グレード（CQ03が1C、CQ07が2C）は、同ガイドライン第2版の総合評価を整理した公表資料で確認したもので、第2版本文の逐語照合は
    CP-007 の乳がんのCQほどには進んでいない（(d) 参照）。現行の第3版（2026年）については、第7章のBQ・CQの構成を出版社の電子版の目次で確認したが、推奨文の逐語照合はできていない。長管骨の病的骨折リスクの評価法（Mirelsのスコア等）の個別の閾値は本カードでは扱わない。骨転移そのものの診断・治療（手術、放射線療法、薬物療法）は医学カードと骨転移診療ガイドラインを参照し、本カードは運動療法の進め方とリスク評価に限る。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LF-005
  domain: LF
  subdomain: ADL訓練の進め方
  assertion:
    plain_statement_ja: 脳卒中後のADL訓練は、機能障害そのものの練習だけで組み立てるのではなく、病態と個別の機能障害、ADLの障害、社会生活上の制限を評価し、その予後予測に基づいてプログラムを計画することが勧められる（脳卒中治療ガイドライン2021、推奨度A、エビデンスレベル中）。ADLを向上させるためには、姿勢保持能力や下肢運動機能の改善を目的とした訓練を行うことが勧められ（推奨度A、エビデンスレベル高）、これに加えて、麻痺側上肢を強制使用させる訓練、課題志向型訓練、鏡像を用いた訓練、ロボットを用いた訓練を行うことは妥当とされる（推奨度B、エビデンスレベル中）。運動障害に対しては課題に特化した訓練の量もしくは頻度を増やすことが勧められており（推奨度A、エビデンスレベル高）、急性期には、十分なリスク管理のもとで早期の座位・立位、装具を用いた早期歩行訓練、摂食・嚥下訓練、セルフケア訓練などを含んだ積極的なリハビリテーションを発症後できるだけ早期から行うことが勧められる（推奨度A、エビデンスレベル中）。在宅リハビリテーションを行うことも妥当とされ（推奨度B、エビデンスレベル中）、訓練の場を病棟から在宅の生活場面へ移してもADLへの働きかけは続く。なお、障害された機能が改善しなくても他の機能が代償することでADLが向上することがあり、機能の回復とADLの向上は必ずしも一致しない。ADLの評価そのものは既存カード
      LF-001（Barthel Index）を参照し、基本動作の介助そのものは既存カード LF-003 を参照する。本カードは活動レベルの訓練の進め方に限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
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
    corroboration: SRC-7565（榎本陽介. 脳卒中急性期のリハビリテーション ―脳卒中治療ガイドラインを中心に―. 専門リハビリテーション. 2022;21:15-20。同ガイドライン2021のリハビリテーション評価・予後予測・急性期の進め方・運動障害・日常生活動作障害の各推奨文と推奨度・エビデンスレベルを表5〜表9に転載し解説した総説で、本文を確認した）による
  uncertainty: 出典内の位置：推奨文と推奨度・エビデンスレベルは、裏づけの総説（SRC-7565）が脳卒中治療ガイドライン2021から許可を得て改変・転載した表6（予後予測に基づくプログラム計画、推奨度A・エビデンスレベル中）、表7（急性期の進め方、セルフケア訓練を含む積極的なリハビリテーションの早期実施、推奨度A・エビデンスレベル中）、表8（運動障害への課題特化型訓練の量・頻度の増加、推奨度A・エビデンスレベル高）、表9（日常生活動作障害。姿勢保持・下肢運動機能の訓練は推奨度A・エビデンスレベル高、強制使用・課題志向型・鏡像・ロボットの各訓練と在宅リハビリテーションは推奨度B・エビデンスレベル中）で本文を確認した。書籍本文（改訂2025、第3版）の逐語照合は本作業では行っていない。版の確認として、改訂2025ではADL障害の項は改訂項目に含まれず2021の推奨が維持されていることを、改訂2025の解説資料で確認した（歩行訓練など他の項は改訂2025で差し替えがあるため、本カードの主張はADL障害・予後予測・急性期の進め方・運動障害の範囲に限った）。課題志向型訓練の効果の数値や、個別の訓練の実施量・頻度の具体的な数値は本カードでは扱わない。薬剤には触れていない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LF-006
  domain: LF
  subdomain: IADLと外出への支援
  assertion:
    plain_statement_ja: 介護保険の訪問・通所リハビリテーションでは、IADLと外出は心身機能の訓練と切り離さず、活動と参加への働きかけとして計画に組み込む。厚生労働省のリハビリテーションマネジメントに関する通知では、リハビリテーション計画書のアセスメントでIADLを Frenchay Activity Index の項目で評価することとされ、その項目には食事の用意と片づけ、洗濯、掃除や整頓、買物、外出、屋外歩行、交通手段の利用、庭仕事、家や車の手入れ、仕事などが含まれる。生活行為向上リハビリテーションは、排泄・入浴などのADLと、調理・買い物・趣味活動などのIADLの内容の充実を図るもので、具体的な生活行為の自立を目標に心身機能・活動・参加へ段階的に働きかける6か月間を限度とする短期集中的な進め方で、目標達成後は自宅での自主的な取組や地域の活動の場などへの移行を目指す。進め方としては、してみたい生活行為について一連の行為のどの部分がうまくできていないかを分析し、基本的動作能力・応用的動作能力・社会適応能力のどれを高めれば自立につながるかを検討したうえで、通所で獲得した生活行為を居宅で実際に評価し、利用する店での買い物や公共交通機関の利用などの適応練習まで行う。活動と参加の観点からは、居宅からの一連のサービス行為として、買い物やバス等の公共交通機関への乗降などの行為に関する訪問リハビリテーションを提供することも重要とされる。ADLそのものの訓練は既存カード
      LF-005 を、ADLの評価は既存カード LF-001 を参照する。本カードはIADLと外出・参加への支援に限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7564
    source: 厚生労働省老健局老人保健課長. リハビリテーションマネジメント加算等に関する基本的な考え方並びにリハビリテーション計画書等の事務処理手順及び様式例の提示について（平成27年3月27日 老老発0327第3号）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/file/06-Seisakujouhou-12300000-Roukenkyoku/0000081003.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5803（介護保険法第8条第1項。訪問リハビリテーションと通所リハビリテーションはいずれも居宅サービスに位置づけられ、同条第5項と通所リハビリテーションの定義項で、いずれも心身の機能の維持回復を図り日常生活の自立を助けるために行われる理学療法、作業療法その他必要なリハビリテーションと定められている）による
  uncertainty: 出典内の位置：主出典の通知本文で、1⑵（活動と参加に焦点を当てたサービス提供。買い物やバス等の公共交通機関への乗降に関する訪問リハビリテーションの提供が重要であること）、3⑵③（計画書のアセスメントでIADLを Frenchay Activity Index で評価し、項目として食事の用意・片づけ、洗濯、掃除、買物、外出、屋外歩行、交通手段の利用、庭仕事、家や車の手入れ、仕事などを挙げること、環境因子として利用できる交通機関の有無を把握すること）、5（生活行為向上リハビリテーション。ADLとIADLの内容の充実を図ること、具体的な生活行為の自立を目標に段階的に実施する6か月間を限度とする短期集中型であること、通所で獲得した生活行為を居宅で評価すること、店での買い物や公共交通機関の利用などの社会適応の練習を行うこと）を確認した。Frenchay
    Activity Index の項目名は概念の名前のみを記し、評点の判定文は写していない。同通知は平成27年の介護報酬改定に伴う通知であり、加算の名称や算定要件はその後の改定で変わり得るため、本カードは加算の算定要件ではなく支援の進め方の枠組みに限った。IADLの個別の評価尺度の総論は作業療法側の既存カードが担う範囲であり、本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 活動、参加
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LF-007
  domain: LF
  subdomain: 家族への介助指導と環境調整
  assertion:
    plain_statement_ja: 家族への介助指導と環境調整は、理学療法士が本人へ訓練を行うだけでは完結せず、訪問・通所リハビリテーションの計画の中に位置づけて行う治療の一部である。厚生労働省のリハビリテーションマネジメントに関する通知では、理学療法士・作業療法士・言語聴覚士は利用者の居宅を訪問し、その家族に対して、本人の基本的動作能力・応用的動作能力・社会適応能力とその改善の可能性、生活環境に応じた日常生活上の留意点、介護の工夫について助言指導を行うこととされる。あわせて医師は、リハビリテーション会議で利用者又はその家族に対し、健康状態、日常生活能力の評価と改善の可能性、計画の目標と提供内容、リハビリテーションに必要な環境の整備、療養上守るべき点、将来的な生活の状態について説明し同意を得ることとされ、介護支援専門員への情報提供では、家屋等の環境調整の可能性と、家具や調理器具等の生活用具の工夫も内容に含めることが望ましいとされる。計画書のアセスメントでは環境因子として家族・介護者、福祉用具等、住環境、自宅周辺の環境、地域の社会資源と交通機関の有無を把握し、モニタリングではADLとIADLの改善状況を評価して計画を見直し、変更があれば利用者と家族へ説明して同意を得る。介助方法そのものは既存カード
      LF-003（移乗・移動の介助）を、住宅環境の評価の視点は既存カード LF-004 を、住宅改修の制度は既存カード LF-002 を参照する。本カードは、治療としての家族指導と環境調整の進め方に限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7564
    source: 厚生労働省老健局老人保健課長. リハビリテーションマネジメント加算等に関する基本的な考え方並びにリハビリテーション計画書等の事務処理手順及び様式例の提示について（平成27年3月27日 老老発0327第3号）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/file/06-Seisakujouhou-12300000-Roukenkyoku/0000081003.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5962（厚生労働省. 福祉用具・住宅改修の概要。環境調整の制度的な裏づけ）、SRC-5961（厚生省. 住宅改修の種類（平成11年厚生省告示第95号）。調整の対象となる工事の範囲）、SRC-5834（厚生労働省. 介護予防マニュアル第4版。介護予防の場面での家族を含めた支援の枠組み）による
  uncertainty: 出典内の位置：主出典の通知本文で、2⑶②（医師が家族へ健康状態・日常生活能力の評価と改善の可能性・計画の目標と内容・リハビリテーションに必要な環境の整備・療養上守るべき点・将来の生活の状態を説明し同意を得ること）、2⑶③イ・ロ（介護支援専門員への情報提供に家屋等の環境調整の可能性と家具・調理器具等の生活用具の工夫を含めること、理学療法士等が居宅を訪問して家族へ動作能力と改善の可能性・生活環境に応じた留意点・介護の工夫を助言指導すること、通所の利用がない月でも居宅訪問で家族へ介護の工夫の指導と留意点の助言ができること）、3⑵③（環境因子として家族・介護者、福祉用具等、住環境、自宅周辺の環境、社会資源と交通機関を把握すること）、2⑴⑦・2⑶④（モニタリングでADLとIADLの改善状況を評価して計画を見直し、変更を利用者と家族へ説明すること）を確認した。同通知は平成27年の通知であり、加算の名称・算定要件はその後の介護報酬改定で変わり得るため、本カードは算定要件ではなく指導と調整の進め方に限った。家族の介護負担の測定尺度や、介助の個別の手技の手順は本カードでは扱わない。薬剤には触れていない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 背景因子等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LF-008
  domain: LF
  subdomain: 訪問リハビリテーションの提供の枠組み
  assertion:
    plain_statement_ja: 介護保険の訪問リハビリテーションは、居宅サービスの一つとして介護保険法に定められた枠組みで提供される。同法第8条第5項では、訪問リハビリテーションは、居宅要介護者（主治の医師が、その治療の必要の程度が厚生労働省令で定める基準に適合していると認めた者に限る）について、その居宅において、心身の機能の維持回復を図り日常生活の自立を助けるために行われる理学療法、作業療法その他必要なリハビリテーションと定義される。要支援者については介護予防訪問リハビリテーションが同法第8条の2第4項に別に定められ、介護予防を目的として厚生労働省令で定める期間にわたり行われる。提供の基準を定める省令では、指定訪問リハビリテーション事業所ごとに理学療法士、作業療法士又は言語聴覚士を置くこと、事業所は病院、診療所、介護老人保健施設又は介護医療院であることとされ、提供は医師の指示と訪問リハビリテーション計画に基づき、利用者の心身の状態と生活環境を踏まえて行い、目標達成の度合いや効果を評価して計画の修正と改善を図ることとされる。なお、訪問看護ステーションから理学療法士等が訪問する場合は、制度上は訪問リハビリテーションではなく訪問看護として提供される点で枠組みが異なる。地域包括ケアや総合事業の総論は既存カード
      RB-006・RB-012 を参照する。本カードは理学療法士が地域で働く提供の枠組みに限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5803
    source: 介護保険法（平成9年法律第123号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-6685（指定居宅サービス等の事業の人員、設備及び運営に関する基準（平成11年厚生省令第37号、現行法）。指定訪問リハビリテーションの人員・設備・運営の基準）および SRC-6686（指定訪問看護の事業の人員及び運営に関する基準（平成12年厚生省令第80号、現行法）。訪問看護ステーションからの理学療法士等の訪問が訪問看護の枠組みで提供されることの対比）による
  uncertainty: 出典内の位置：定義は介護保険法第8条第1項（居宅サービスの列挙に訪問リハビリテーションが含まれること）、第8条第5項（訪問リハビリテーションの定義。対象は主治医が省令基準への適合を認めた居宅要介護者、目的は心身機能の維持回復と日常生活の自立）、第8条の2第4項（介護予防訪問リハビリテーションの定義）を、厚生労働省掲載の法令本文で確認した。省令側の基準（事業所ごとに理学療法士・作業療法士・言語聴覚士を置くこと、事業所が病院・診療所・介護老人保健施設・介護医療院であること、医師の指示と訪問リハビリテーション計画に基づく提供と評価・計画修正）は、省令の解釈通知（平成11年老企第25号、訪問リハビリテーションに関する基準の節で人員は基準第76条、設備は第77条、計画は第81条とされること）と、現行の指定手引き（令和6年版の自治体手引きで、事業所の要件に介護老人保健施設・介護医療院が含まれること、理学療法士・作業療法士・言語聴覚士が1人以上必要であること）で確認した。解釈通知は平成11年時点のものであるため、介護老人保健施設・介護医療院の追加と言語聴覚士の追加は現行の手引き側で照合した。訪問回数・時間などの介護報酬の算定要件と、医療保険の訪問リハビリテーション（診療報酬）との使い分けは本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅴ 地域理学療法学 基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AT-005
  domain: AT
  subdomain: 義肢・装具の適合評価
  assertion:
    plain_statement_ja: 義肢・装具の適合評価（チェックアウト）は、作られた補装具が本人の身体と装着の目的に合っているかを、引き渡しの前に確かめる手続きである。補装具の基準の告示では、義肢の製作は断端の観察、採寸と採型、チェックソケットによる適合のチェック、仮合わせ、適合検査の工程で進めるとされ、適合の確認は製作の途中と完成時の両方に組み込まれている。そのうえで補装具費の支給では、厚生労働省の補装具費支給事務取扱指針に基づく適合判定が行われ、義肢、装具、姿勢保持装置、車椅子（レディメイドを除く）および電動車椅子については、軸位と断端・ソケットの適合状況、固定・免荷・矯正など装着の目的への適合状況、安定した姿勢の保持状況を検査し、使用材料、工作法、操作法の確実性も確かめ、外観、重量、耐久力も考慮して判定する。適合判定は、本人、医師、理学療法士、作業療法士、義肢装具士などの専門職と補装具事業者の立会いのもとで行い、適合しない点や処方どおりに作られていない点があれば、事業者に改善を指示し、改善された後に引き渡す。理学療法士はこの中で、装着した状態での姿勢と歩行・動作を観察し、目的とする動作が安全に行えるかという面から適合を判定する側に立つ。個別の装具の選択そのものは
      AT-002（義足）・AT-004（短下肢装具）が、選定から適合確認までの職種共通の枠組みは RM-007 が担い、本カードは理学療法の評価としての適合判定の進め方に限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7576
    source: 東京都心身障害者福祉センター（東京都福祉局）. 補装具事業者用資料（補装具交付制度の概要。厚生労働省「補装具費支給事務取扱指針」の適合判定の定めを含む）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.fukushi.metro.tokyo.lg.jp/documents/d/fukushi/2025-02-25-154559-211
    source_license: 東京都の公表資料（CC表示なし）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5963（補装具の種目、購入又は修理に要する費用の額の算定等に関する基準。義肢の基本工作法に断端の観察、採寸・採型、チェックソケットによる適合のチェック、仮合わせ、適合検査の工程が定められる。AT-002 で確認済み）および SRC-5964（補装具費支給判定基準マニュアル。判定と処方の考え方）による
  uncertainty: 出典内の位置：主出典の「（7）適合判定について」（補装具費支給事務取扱指針に基づく適合判定の実施方法、立会いの職種、義肢・装具・姿勢保持装置・車椅子・電動車椅子の検査項目＝軸位、断端とソケットの適合、固定・免荷・矯正等の装着目的への適合、安定した姿勢の保持、使用材料・工作法・操作法の確実性、外観・重量・耐久力の考慮、不適合時の事業者への改善指示と改善後の引渡し）。同資料は東京都の事業者用資料であり、適合判定の定めそのものは厚生労働省の取扱指針の引用として本文に明示されている。告示の製作工程は
    SRC-5963 の別表の基本工作法（AT-002 の uncertainty で確認済みの内容）による。国家試験の問題と正答は、本カードの3点には数えていない（適合判定を直接問う問題の特定と採点除外・正答訂正の確認まで至らなかったため。(e) 参照）。歩行観察の具体的な観察項目（歩容の異常の分類など）は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅲ 理学療法評価学 義肢、装具、支援機器、自助具等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AT-006
  domain: AT
  subdomain: 支援機器・自助具の評価と選定
  assertion:
    plain_statement_ja: 支援機器・自助具の評価と選定は、制度ごとに用具の範囲が定められていることを土台に、本人の心身機能と生活環境の両面から必要性を評価して進める。障害者総合支援法では、市町村の地域生活支援事業の一つである日常生活用具給付等事業で、日常生活を円滑にする用具が給付または貸与され、用具は介護・訓練支援用具、自立生活支援用具、在宅療養等支援用具、情報・意思疎通支援用具、排泄管理支援用具、居宅生活動作補助用具の6つに用途が分けられ、いずれも障害者等が容易に使用でき実用性のあるものと告示で要件が定められている。介護保険では、福祉用具は貸与と特定福祉用具販売（購入）に分かれ、厚生労働省の公表資料は、本人の身体状況と生活環境を踏まえて選定し、利用開始後も適合と効果を確認する枠組みを示している。したがって選定の進め方は、どの制度のどの用途に当たるかを確認し、心身機能の評価と実際の生活場面での使いやすさの評価を合わせて用具を絞り、導入後にも適合を確かめ直す、という順序になる。補装具費の支給制度そのものは
      AT-001 が、選定と適合評価の職種共通の枠組みは RM-007 が担い、本カードは日常生活用具と介護保険の福祉用具を対象とする評価・選定の進め方に限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7577
    source: 厚生労働省. 日常生活用具給付等事業の概要（厚生労働省ホームページ）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/hukushi_kaigo/shougaishahukushi/yogu/seikatsu.html
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5962（厚生労働省. 福祉用具・住宅改修の概要。介護保険の福祉用具貸与・購入の枠組み）および SRC-6082（厚生労働省ホームページ「福祉用具・住宅改修」。福祉用具の選定と利用の公表資料。RM-007 でも裏づけに使用）による
  uncertainty: 出典内の位置：主出典の「日常生活用具給付等事業の概要」（市町村の地域生活支援事業の必須事業であること、対象は日常生活用具を必要とする障害者・障害児・難病患者等、実施主体は市町村、根拠は障害者総合支援法第77条第1項第6号）と、別紙の厚生労働省告示第529号（用具の要件と、介護・訓練支援用具、自立生活支援用具、在宅療養等支援用具、情報・意思疎通支援用具、排泄管理支援用具、居宅生活動作補助用具（住宅改修費）の用途区分。各用途とも「容易に使用できるものであって、実用性のあるもの」との要件を含む）。介護保険の福祉用具の貸与・購入の別と、身体状況・生活環境を踏まえた選定と利用後の確認の枠組みは
    SRC-5962・SRC-6082（いずれも RM-007・LF-004 で登録側が使用済みの公表資料）による。個別の品目名の一覧と、試用の具体的な手順（貸与前の試用期間など）は、確認した公表資料の本文では特定できなかったため本カードでは扱わない（(d) 参照）。市町村により給付の品目・上限額が異なる点は主出典の手続き説明にもあるが、本カードは評価・選定の進め方に限った。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅲ 理学療法評価学 義肢、装具、支援機器、自助具等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: DP-010
  domain: DP
  subdomain: 低出生体重児の発達支援
  assertion:
    plain_statement_ja: 低出生体重児の発達支援は、NICU等を退院した後も成長と発達を継続して見守るフォローアップの枠組みの中で行われる。令和3〜4年度の厚生労働科学研究（低出生体重児の成長・発達評価手法の確立のための研究）では、出生体重500gごとの5群に分けた出生後から5歳までの身体発育曲線が作成され、発達水準のスクリーニングには日本語版ASQ-3、子どもの発達に関する質問票、SDQ（子どもの強さと困難さアンケート）が、新版K式発達検査との比較で検証された。質問紙の選択では、3歳未満は修正年齢、3歳以上は暦年齢を用いる。極低出生体重児のフォローアップでは、評価の節目となるキー年齢が、修正1歳6か月（〜修正24か月）、暦3歳（〜3歳6か月）、暦5〜6歳（就学前）、暦8〜9歳（小学校3年生）とされ、時期によって評価できる内容が異なり、2歳頃は神経学的障害や神経発達症を評価できる最小の年齢、4〜5歳では知能や言語発達をより的確に評価でき、7〜9歳では微細な神経学的異常や行動の問題、学業成績が評価可能になるとされる。出生体重1500g以上の児では医療機関でのフォローアップが短期間で終わることが多いため、自治体の健診やかかりつけ医での評価と、必要に応じた専門家への紹介や早期の支援への接続が枠組みの要点になる。令和5〜7年度の後継研究では、学童期以降の実態調査と全国の医療機関のフォローアップ体制の調査が行われ、学童期以降のフォローアップ体制の確立、就学前後での教育機関との連携、出生体重1500gを超える児のフォローアップが課題として示され、自治体や一次医療機関の専門職が使う支援の手引きが作成された。理学療法ガイドライン第2版の小児の章にも低出生体重児が対象疾患として置かれているが、本カードの主張は上記の公的研究報告書で確認できるフォローアップと発達評価の枠組みに限り、理学療法の個別の介入の効果は述べない。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7578
    source: 河野由美（研究代表者）. 低出生体重児の成長・発達評価手法の確立のための研究. 令和3〜4年度厚生労働科学研究費補助金総合研究報告書
    doi: null
    pmid: null
    pmcid: null
    url: https://mhlw-grants.niph.go.jp/system/files/report_pdf/202107023A-sokatsu.pdf
    source_license: 政府公表資料（厚生労働科学研究成果データベース）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7579（令和5〜7年度こども家庭科学研究費補助金「低出生体重児の中長期的な心身の健康リスクの解明とフォローアップ・支援体制の構築に向けた研究」総合研究報告書。学童期以降の実態調査、フォローアップ体制の調査、支援の手引きの作成）、SRC-7580（こども家庭庁の母子保健指導者養成研修資料。極低出生体重児のキー年齢と時期ごとに評価できる内容を、両研究班の報告書に基づき示す）、SRC-5901（理学療法ガイドライン第2版。小児の章の対象に低出生体重児が含まれる）による
  uncertainty: 出典内の位置：主出典の令和3年度総括研究報告書の本文で、研究目的（出生後から5歳までの出生体重群別の身体発育曲線の作成と質問紙による発達スクリーニングの妥当性の検証）、対象の5群分け（500g未満、500〜1000g未満、1000〜1500g未満、1500〜2000g未満、2000〜2500g未満）、質問紙（日本語版ASQ-3、子どもの発達に関する質問票、SDQ）と新版K式発達検査による検証、3歳未満は修正年齢・3歳以上は暦年齢で質問紙を選ぶ方法、出生体重1500g以上の群で3歳以降の受診率が41％・23％と低く健診や一次医療機関での評価が重要であることを確認した。令和4年度の総括・分担研究報告書の存在と、発育曲線（退院後から6歳まで、出生体重500gごとの5群、男女別）が作成・公表されたことは、こども家庭庁の令和4年度終了課題の成果一覧で確認した。キー年齢（修正1歳6か月、暦3歳、暦5〜6歳、暦8〜9歳）と時期ごとに評価できる内容は、SRC-7580
    の研修資料の本文（両研究班の報告書を出典として明示）で確認したもので、報告書そのもののキー年齢の表の逐語照合は未了（(d) 参照）。令和5〜7年度班の内容は SRC-7579 の研究要旨で確認した（系統的レビュー、8〜24歳の4群1046名の実態調査、フォローアップ体制の調査、支援の手引きの作成、出生体重1500gを超える児のフォローアップの課題）。国家試験の問題と正答は本カードの3点に数えていない。理学療法の個別介入は報告書本文で確認できなかったため主張に含めていない（分割案の条件どおり、主張はフォローアップの枠組みそのものに絞った）。
  curriculum:
    kokushi: PT国試R6 専門基礎分野 Ⅱ 疾病と障害の成り立ち及び回復過程の促進 小児の障害と臨床医学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: DP-012
  domain: DP
  subdomain: 地域での介護予防と理学療法
  assertion:
    plain_statement_ja: 地域での介護予防における理学療法士の関わりは、介護予防・日常生活支援総合事業（総合事業）の一般介護予防事業の一つである地域リハビリテーション活動支援事業を軸に位置づけられる。この事業でいうリハビリテーション専門職は、心身機能だけでなく活動と参加の要素にもバランスよく働きかけることができる理学療法士、作業療法士、言語聴覚士であり、その関わりは高齢者本人へのリハビリテーションの提供そのものではなく、住民運営の通いの場など住民主体の介護予防活動への技術的支援、介護職員等への技術的支援、地域ケア会議やサービス担当者会議におけるケアマネジメントへの支援という、本人を取り巻く環境への働きかけを中心とする。関与する場面は、通所、訪問、地域ケア会議、サービス担当者会議、住民運営の通いの場など地域の介護予防の取組に幅広く及び、市町村の判断で地域包括支援センターと連携して行う。介護予防の進め方そのものは、心身機能、活動、参加のそれぞれにバランスよく働きかけ、本人へのアプローチと環境へのアプローチを組み合わせることが理念とされる。介護予防マニュアル第4版が示す運動器の機能向上などの個別プログラムの構成は
      ET-006 が、総合事業の事業枠組みの総論は RB-012 が担い、本カードは地域の場での理学療法士の関わり方に限る。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6923
    source: 厚生労働省老健局長. 介護予防・日常生活支援総合事業のガイドラインについて（平成27年6月5日 老発0605第5号）別紙 介護予防・日常生活支援総合事業のガイドライン
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5834（介護予防マニュアル第4版。介護予防の考え方と運動器の機能向上等のプログラム。ET-006・DP-009 で使用済み）および SRC-6924（介護予防・日常生活支援総合事業の適切かつ有効な実施を図るための指針、令和6年告示第168号）による
  uncertainty: 出典内の位置：地域リハビリテーション活動支援事業におけるリハビリテーション専門職の定義（心身機能・活動・参加にバランスよく働きかけることができる理学療法士・作業療法士・言語聴覚士）、関与の範囲（通所、訪問、地域ケア会議、サービス担当者会議、住民運営の通いの場等に幅広く関与することが望ましいこと）、事業の性質（本人へのリハビリテーションの提供ではなく、住民主体の介護予防活動への技術的支援、介護職員等への技術的支援、ケアマネジメント支援を中心とすること）は、厚生労働省が総合事業ガイドラインについて示したQ＆A（ガイドライン案の段階のQ＆Aを三重県が公表した資料）の本文で、ガイドラインの該当箇所（一般介護予防事業の項）への対応づけとともに確認した。ガイドライン本文（SRC-6923）そのものの逐語照合は未了のため、登録側で本文の該当頁を確認されたい（(d)
    参照）。Q＆Aはガイドライン案に基づく版であり、現行ガイドラインとの細部の差異は未確認である。運動プログラムの内容そのものは ET-006（介護予防マニュアル第4版）の範囲とし、本カードでは繰り返していない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅴ 地域理学療法学 基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PM-003
  domain: PM
  subdomain: 理学療法管理学の構成
  assertion:
    plain_statement_ja: 理学療法管理学は、理学療法の実践の管理面を扱う領域で、令和6年版の理学療法士作業療法士国家試験出題基準では、専門分野（理学療法）の大項目の一つとして置かれ、その中項目は、職業倫理、職場管理、教育、法規・関連制度の4つから構成される。本カードはこの構成の一覧を示すにとどめ、各中項目の内容そのものは扱わない。法令に根拠のある医療安全や記録の決まりは、本カードには含めず、PT・OT共通の基盤として別の回（RB-009）で扱う。
    condition:
      region: 日本
      対象: 理学療法士の学生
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
    corroboration: SRC-6885（理学療法士作業療法士養成施設ガイドライン：専門分野の教育内容として理学療法管理学が2単位で置かれ、医療保険制度・介護保険制度を理解し、職場管理・理学療法教育に必要な能力を培うとともに、職業倫理を高める態度を養うことが教育の目標とされる）と SRC-5413（理学療法士作業療法士学校養成施設指定規則：別表で理学療法管理学を2単位とし、備考に職場管理、理学療法教育及び職業倫理を含むとされる）による
  uncertainty: 出典内の位置：出題基準の専門分野（理学療法）「Ⅱ 理学療法管理学」の大項目・中項目の一覧（1 職業倫理、2 職場管理、3 教育、4 法規・関連制度）。作業療法側の同型カード OU-004 で、出題基準の対応表と管理学の中項目一覧の置き場を確認した方式を、理学療法側に適用した。本カードの内容は項目の一覧そのものであるため、出題基準を1点に数えた。残りの確認は、養成施設ガイドライン（令和4年改正分を含む本文で、理学療法管理学の単位数と教育の目標を確認）と学校養成施設指定規則（現行法の別表で、理学療法管理学2単位と備考の職場管理・理学療法教育・職業倫理を確認）の2点で、合わせて3点とした。分割案で見込みに挙がっていた日本理学療法士協会の理学療法教育ガイドラインは、公開範囲で確認できたものが2009年から2010年の案段階の文書であり、現行の正式なガイドラインとして本文を確認できなかったため、点に数えていない（(d)
    参照）。職場管理の中項目の下位にある医療安全・記録に関する小項目は、依頼文の条件により本カードの主張には含めていない（RB-009 に分離）。出題基準は令和6年の国家試験から適用される版である。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅱ 理学療法管理学 職場管理／教育
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PM-004
  domain: PM
  subdomain: 新人教育と生涯学習の枠組み
  assertion:
    plain_statement_ja: 日本理学療法士協会の生涯学習制度は、2022年度から運用されている現行の枠組みで、入会した理学療法士がまず前期研修を、次に後期研修を履修して登録理学療法士となり、その登録を5年ごとに更新し続けることを生涯学習の土台とする制度である。前期研修は理学療法士としての基礎を学ぶ研修で、最短履修期間は2年間、座学は初期研修、理学療法の基礎、理学療法の専門性の計22コマ（33時間）と、登録理学療法士の指導の下で行う実地研修32コマ（48時間）からなる。後期研修は一人前の理学療法士として後輩の指導ができる水準を目指す研修で、最短履修期間は3年間、座学は臨床推論、臨床疫学、領域別研修、関連領域、最近の知見などを含む51コマ（76.5時間）と、3年間（36か月）の実地経験からなる。前期と後期を合わせた最短5年間の研修を経て登録理学療法士として認められ、登録理学療法士は多様な障害像に対応できるジェネラリストと位置づけられる。その先の段階として、より高い専門性を持つスペシャリストを目指す認定理学療法士・専門理学療法士の制度があり、いずれも5年ごとの更新制である。旧制度の新人教育プログラムは、この新制度への移行で前期研修・後期研修の枠組みに置き換わり、前期研修の初期研修は従来の新人教育プログラムの必須初期研修会に相当するものとされる。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7592
    source: 公益社団法人日本理学療法士協会. 入会案内（2023年度版）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.japanpt.or.jp/activity/asset/pdf/guidance2023fy_single_compressed.pdf
    source_license: 協会の公表資料（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7593（北海道理学療法士会ニュース No.231 の教育局長による解説：新制度の開始時期（2022年4月運用開始）、前期研修（座学22コマ33時間、実地研修32コマ48時間、最短2年）と後期研修（座学51コマ76.5時間、実地経験3年、最短3年）の構成、登録理学療法士の5年ごとの更新（更新ポイント50ポイントと更新時研修）、前期研修の初期研修が従来の新人教育プログラム必須初期研修会に相当すること、旧制度の新人教育プログラム（15単位、最短1年で修了）の置き換えであることが、協会の公式資料と独立に同じ内容で確認できる）および
      SRC-6885（理学療法士作業療法士養成施設ガイドライン：卒前教育の専門分野「理学療法管理学」の教育目標に理学療法教育に必要な能力を培うことが含まれ、卒前教育と卒後の教育・学習の枠組みが接続する土台になる）による
  uncertainty: 出典内の位置：主出典は協会の入会案内（2023年度版）の生涯学習制度の説明部分（学習の流れの図と「生涯学習制度とは」の本文）で、前期研修（座学22コマ（33時間）、実地研修32コマ（48時間）、最短2年間）、後期研修（座学51コマ（76.5時間）、実地経験3年（36か月）、最短3年間）、登録理学療法士の5年ごとの更新制、認定理学療法士・専門理学療法士（いずれも5年ごとの更新制）への接続、登録理学療法士がジェネラリストであることを確認した。後期研修の座学の内訳（臨床推論、臨床疫学（演習）、領域別研修（座学）、関連領域、領域別研修（事例・育成）、最近の知見）は同案内の図による。制度の3点確認は、協会文書1点（主出典。あわせて協会の会報誌2024年10月号の特集でも、2022年度からの新制度であること、前期研修から後期研修を経て登録理学療法士となること、5年ごとの更新を土台とすること、前期は初期研修・理学療法の基礎・理学療法の専門性・実地研修、後期は臨床推論・臨床疫学など6区分であることを本文で確認したが、同じ協会の文書であるため主出典と合わせて1点とした）、都道府県士会の解説文書1点（SRC-7593。本文でコマ数・時間数・更新の仕組みが協会資料と一致することを確認）、養成施設ガイドライン1点（SRC-6885。卒前側の教育の位置づけに限る）の3点とした。分割案の見込みにあった国家試験の問題と正答は、生涯学習制度の構成を直接問う問題と正答を厚生労働省の公表原典で特定できなかったため使っていない。協会の会員向けページのうちログインが必要な部分の本文は確認していないため、制度の細目（更新ポイントの内訳など）は士会の解説で確認できた範囲に限った。認定・専門理学療法士の取得要件の細部は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅱ 理学療法管理学 教育
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PM-005
  domain: PM
  subdomain: 在宅・訪問場面の安全管理
  assertion:
    plain_statement_ja: 在宅・訪問場面の安全管理は、医療機関内とは異なり、利用者の居宅という生活の場でサービスを提供する前提で、事業所単位の仕組みとして定められている。介護保険の指定訪問リハビリテーションでは、指定基準の省令により、事業者は、利用者へのサービスの提供により事故が発生した場合は、速やかに市町村、当該利用者の家族、当該利用者に係る居宅介護支援事業所等に連絡を行うとともに、必要な措置を講じなければならず、事故の状況と事故に際して採った処置について記録を整備し、その完結の日から2年間保存しなければならない。賠償すべき事故が発生した場合は、速やかに損害賠償を行わなければならない。感染症については、事業所は感染症の発生とまん延を防ぐため、対策を検討する委員会をおおむね6か月に1回以上開催して結果を従業者に周知し、指針を整備し、従業者への研修と訓練を定期的に行うこととされ、訪問の現場では、厚生労働省の感染対策の手引きが、サービス提供の前後での手洗い、マスクの着用などの感染機会を減らす工夫、発熱のある利用者への対応では保健所と相談し居宅介護支援事業所等と連携してサービスの必要性を改めて検討すること、可能な限り担当職員を分けるなどの対応を示している。あわせて、利用者の人権の擁護と虐待の防止のための体制の整備と従業者への研修も事業者に求められる。訪問に従事する者のリスク管理能力そのものは、日本理学療法士協会を含むリハビリテーション専門職団体協議会が主催する訪問リハビリテーション管理者養成研修会（STEP1からSTEP3までの段階的な研修）で養成の対象とされており、不測の事態にも的確に対応できるリスク管理能力を学ぶ研修と位置づけられている。医療機関内の医療安全の法令基盤は
      RB-009 を参照する。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6685
    source: 指定居宅サービス等の事業の人員、設備及び運営に関する基準（平成11年厚生省令第37号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（省令。著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-7594（厚生労働省「介護現場における感染対策の手引き」第3版：訪問系サービスの留意点として、発熱者への対応（保健所と相談し、居宅介護支援事業所等と連携してサービスの必要性を再度検討し、感染防止策を徹底して提供を継続する）、提供前後の手洗い・マスク着用・エプロンや必要時の手袋の着用、可能な限り担当職員を分ける・最後に訪問する等の対応、職員・利用者の健康管理の徹底が本文で示される）および
      SRC-7595（リハビリテーション専門職団体協議会の介護給付費分科会への提出資料：訪問リハビリテーション管理者養成研修会が、STEP1からSTEP3まで順に受講することで、訪問リハビリテーションに従事する者の質の向上と、不測の事態にも的確に対応できるリスク管理能力を養成する研修であることが示される）による
  uncertainty: 出典内の位置：主出典の省令では、指定訪問リハビリテーションに準用・適用される運営に関する基準のうち、事故発生時の対応（市町村・家族・居宅介護支援事業所等への連絡と必要な措置、賠償すべき事故への速やかな損害賠償）、事故の状況と採った処置の記録の整備と完結の日から2年間の保存、衛生管理等（感染症の予防とまん延防止のための委員会の開催・指針の整備・研修と訓練）、虐待の防止のための体制整備と研修を確認した。条文の内容は、熊本市の「（介護予防）訪問リハビリテーション事業の手引き」（令和8年4月。基準省令の条項で記載された自治体の公表資料）の指定基準編と、事業所の運営規程の公開例で同内容であることを照合して確認した。省令の
    e-Gov 上の個別URLは既存カード HC-005 でも確認できていないため url は null とした（HC-005 と同じ扱い）。感染対策の手引き（SRC-7594）は訪問系サービス一般を対象とするもので、訪問リハビリテーションに固有の手引きではない。分割案の題材にあった単独訪問の安全確保の具体的な手順（複数名訪問の使い分けなど）は、今回確認できた一次資料・公式文書の本文では確立した決まりとして確認できなかったため、本カードの主張には含めていない（(c)・(d)
    参照）。訪問看護など他サービスの基準や、医療保険による訪問リハビリテーションの扱いは本カードの範囲外である。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅴ 地域理学療法学 安全管理
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## §3 未解決事項


### パートA

- BS-007 の裏づけ SRC-6881（作業療法教育ガイドライン）については、同ガイドラインの臨床医学の章立てで「医学概論」が最初の単位として置かれる構成を確認した範囲であり、医学概論の到達目標の本文の逐語照合は未了である。登録側で本文照合のうえ、3点目として足りるかの最終判断をお願いしたい（足りないと判断されれば BS-007 は2点となり保留が妥当）。
- BS-007 の裏づけ SRC-6885（養成施設ガイドライン）については、教育内容と教育の目標の文言を厚生労働省公表のガイドライン別添で確認した。登録済みの平成30年改正版では単位数の改定があるが、本カードは単位数には触れていない。
- BS-007 の題材説明の置き換え：分割案の「臨床医学・社会医学・予防医学等へ分かれる医学の全体像」という説明は、出題基準・令和6年版の医学概論の実際の項目構成（科学的思考の基盤／人間と生活／社会の理解）とは一致しなかった。カードの主張は出題基準の項目一覧そのものに置き換えてある。分割案側の題材説明の訂正が要るかは登録側の判断に委ねる。
- BS-006：疑問の定式化の型（PICO）は、確認した本文の範囲で明示がそろわず本カードでは扱わなかった。PICO を本文で明示する理学療法領域の PMC 全文が確保できれば、追記または別カード化の余地がある。
- KN-004：Kleim & Jones（2008）の本文（版・頁を書ける形）が確保できれば、同論文を裏づけに追加できる。現行カードは Maier ら（2019）＋Dobkin（2004）＋第59回国試の3点で組んである。
- core_curriculum は3件とも null（協会のモデル・コア・カリキュラムの番号と短い項目名を原典で確認できなかったため。第1陣・第2陣と同じ扱い）。
- 薬剤名のあるカードはないため、国内承認・保険適用の注記は該当しない。物理療法の機器の数値も扱っていない。


### パートB

- SRC-7512（Berzina ら、2013）の PMID は、本作業でも独立検証でも原典で確定できなかったため null とした。登録時に PubMed で直接確認されたい。推測による PMID は記入していない。SRC-7514（World Falls Guidelines、2022）の PMID は独立検証で 36178003 と確定し、出典表と AS-012 の出典欄に記入した。
- SRC-7514 のライセンス表示は、独立検証で公表版自体が CC BY-NC 4.0 であることを確認し、著者版リポジトリの表示と一致した（RESTRICTED の扱いは変わらない）。
- 第59回理学療法士国家試験は既存登録の SRC-6731 を使い、AS-011（午後第26問）と AS-012（午後第29問）で共用した（作成時に振った新規番号 SRC-7513 は未使用とした）。採点除外等と正答訂正の確認結果は各カードの uncertainty に記した。
- AS-009 の3点目は養成施設ガイドライン（SRC-6885）の教育目標による。平成30年改正版の本文で「理学療法評価学」の教育目標の文言を登録時に原典で最終確認されたい（本作業では厚生労働省掲載のガイドラインの教育内容表で、理学療法評価学が専門分野に置かれ評価の枠組みの理解が目標とされる構成を確認した）。
- core_curriculum は3件とも null（協会の番号と短い項目名を原典で確かめられなかったため。第1陣・第2陣と同じ扱い）。


### パートC

- ET-008：脳卒中 CQ2 の推奨文は協会公開のパブリックコメント原稿で確認したもので、理学療法ガイドライン第2版の書籍本文との逐語照合は未実施。取り込み前に書籍本文で推奨文・条件・エビデンスの強さ（C）の差異の有無を照合されたい（PT2 の ET-005 頸部 CQ1 と同じ事情）。
- ET-009：理学療法ガイドライン第2版の筋力強化に関する各 CQ（第1章 CQ4、第12章 CQ5・CQ7、第20章 CQ1、第21章 CQ1）の推奨文本文は未確認のため、本カードでは CQ の構成までに主張を限った。推奨の向き・強さを使う場合は書籍本文の照合が前提になる。
- ET-010：目標設定・セルフモニタリング・自己強化の解説文の第4版本文での逐語照合は未実施（第4版では別添資料2-5 の様式と第2章の趣旨で確認）。解説の細部（達成可能な目標の水準など）を主張に足す場合は第4版第2章本文の照合が要る。
- SRC-7525（O'Bryan ら 2022）のライセンスは CC BY 4.0（OPEN、legal_basis F）とした。PMC 掲載版の表示（© 2022 The Author(s)）に基づくが、登録側で Springer 刊行版の表示と突き合わせて最終確認されたい。


### パートD

- MS-010：理学療法ガイドライン第2版の腰部脊柱管狭窄症 CQ の推奨文は、協会公開のパブリックコメント原稿で確認したもので、刊行版の書籍本文との逐語照合は未実施。取り込み前に書籍本文で、推奨文・推奨の条件・エビデンスの強さに差異がないか照合されたい（第2陣 ET-005 の頸部 CQ と同じ扱い）。
- PA-005・PA-006・MS-009：理学療法ガイドライン第2版の各 CQ の推奨文本文は公開範囲で確認できなかったため、カードは CQ の枠組みと、本文を確認できた他のガイドライン・系統的レビューに基づく範囲に主張を限ってある。書籍本文の照合ができれば、各 CQ の推奨の向き・強さを追記できる。
- SRC-7540（腰部脊柱管狭窄症診療ガイドライン2021 改訂第2版）は sources.yaml に登録がなかったため新規登録とした。書誌（南江堂、2021年5月、ISBN 978-4-524-23055-6）は出版社の書籍ページと CiNii Books の登録で確認した。


### パートE

- SRC-1696 の監修表記：出典マスターは「日本神経免疫学会 監修」だが、医学書院の書籍ページと国立国会図書館の書誌では「日本神経学会 監修、『多発性硬化症・視神経脊髄炎スペクトラム障害診療ガイドライン』作成委員会 編、医学書院、2023年9月」である（序文によれば作成には日本神経免疫学会・日本神経治療学会・厚生労働科学研究班が協力）。NP-009 の source は書誌どおりに書いた。マスター側の表記の修正が要るかは登録側の判断に委ねる。
- CP-007・CP-008 は、分割案の指定（第2版）ではなく現行の第3版（2026年、SRC-5941）を出典としたが、推奨文は第2版の本文（CP-007 は日本癌治療学会サイト掲載の本文、CP-008 は Minds 掲載の第2版のCQ構成と公表された総合評価）で確認した範囲に限る。第3版の本文（診断と治療社、電子版 ISBN 978-4-7878-8299-8）で BQ・CQ の推奨文と、術後5〜8日目という開始時期が第3版でも維持されているかを、取り込み前に照合されたい。この扱いは第1陣 CP-002（第3版を出典とし内容は第2版までの記載と公開資料で確認）の前例と同じである。
- NP-008 は、理学療法ガイドライン第2版の脳性麻痺のCQ構成（Minds の CQ 一覧）と Novak らの系統的レビュー2点で組み立てた。同ガイドラインの各CQの推奨文本文は公開範囲で確認できておらず、推奨の向き・強さは書いていない。書籍本文で照合できた場合は、推奨の向き・強さを追記できる。
- NP-009 は、多発性硬化症・視神経脊髄炎スペクトラム障害診療ガイドライン2023のリハビリテーション・疲労のQ&A本文が公開範囲で読めなかったため、効果の主張をコクランレビュー等の裏づけに置いた。同ガイドライン本文で照合できた場合は、国内ガイドラインとしての進め方（運動の強度の目安等）を追記できる。
- 新規出典の番号ブロック SRC-7548〜7563 のうち、使ったのは SRC-7548〜7551 のみ。SRC-7552〜7563 は未使用で、今後も使わない。
- 国家試験の問題と正答は本パートでは使わなかった（いずれのカードも、ガイドラインと本文を読める論文・公表資料で組み立てられたため）。国試を裏づけに足す場合は、厚生労働省公表の原典で採点除外・正答訂正の確認が別途要る。


### パートF

- LF-005：主出典 SRC-4431（脳卒中治療ガイドライン2021〔改訂2025〕、第3版）の書籍本文の逐語照合は未実施。推奨文・推奨度・エビデンスレベルは、同ガイドライン2021の推奨を許可を得て転載した総説 SRC-7565 の表で確認し、ADL障害の項が改訂2025の改訂項目に含まれないことは改訂解説資料で確かめた。取り込み前に書籍本文での照合をされたい（PT2 の NP-007・AT-004 と同じ留保）。
- LF-006・LF-007：主出典 SRC-7564 は平成27年3月27日の通知で、その後の介護報酬改定でリハビリテーションマネジメント加算の名称・要件は変更されている可能性がある。両カードとも主張を算定要件ではなく支援・指導の進め方の枠組みに限ったが、現行の通知への付け替えが可能かは登録側で確認されたい。
- LF-008：省令 SRC-6685 の条文そのものの逐語確認は行っておらず、人員・設備・運営の内容は解釈通知（平成11年老企第25号）と現行の自治体指定手引きで照合した。条番号（第76条・第77条・第81条）は解釈通知に基づくもので、現行省令での条番号のずれがないか登録側で確認されたい。
- 全件：core_curriculum は、理学療法士のモデル・コア・カリキュラムの番号と項目名を原典で確認できなかったため null とした（PT1・PT2 と同じ扱い）。


### パートG

- AT-005：適合判定の定めは厚生労働省「補装具費支給事務取扱指針」そのものではなく、同指針を引用する東京都の公表資料（SRC-7576）で確認した。登録側で指針の原典（厚生労働省通知）を確認できれば、主出典の差し替えまたは併記を検討されたい。
- AT-006：試用を経て選定する手順（試用の期間や記録の様式）は、確認した厚生労働省の公表資料の本文では特定できなかった。福祉用具貸与のサービス計画・モニタリングを定める運営基準（省令）まで確認できれば、「試用・導入後の確認」の記述を厚くできる。
- DP-010：キー年齢の表は、両研究班の報告書に基づく研修資料（SRC-7580）で確認し、令和3〜4年度総合研究報告書そのもののキー年齢の記載箇所の逐語照合は未了。報告書の分担研究報告書側にフォローアップのプロトコール（キー年齢）の章がある場合は、出典内の位置を差し替えられたい。また SRC-7578 のURLは令和3年度総括研究報告書のPDFであり、総合研究報告書の登録名との対応は登録側で確認されたい。
- DP-012：SRC-6923（総合事業ガイドライン）本文の地域リハビリテーション活動支援事業の該当頁の逐語照合は未了（確認は厚生労働省Q＆A経由）。Q＆Aはガイドライン案の段階のものであるため、現行版ガイドライン本文での確認を登録側に依頼する。
- 全件：国家試験の問題と正答は本パートでは1点に使っていない。AT-005・AT-006・DP-010に対応する問題の特定と採点除外・正答訂正の確認ができれば、裏づけとして追加できる。


### パートH

- PM-003：日本理学療法士協会の「理学療法教育ガイドライン」は、公開範囲で確認できたものが2009年から2010年の案段階の文書（協会ホームページ掲載の「1版」目次と最終案）にとどまり、現行の正式版の本文を確認できなかった。本カードは、出題基準（SRC-6880）＋養成施設ガイドライン（SRC-6885）＋学校養成施設指定規則（SRC-5413）の3点で組み立てた。登録側で協会ガイドラインの正式版（版と本文）が確保できる場合は、裏づけへの追加を検討されたい。
- PM-004：国家試験の問題と正答は、生涯学習制度の構成を直接問う問題を厚生労働省の公表原典で特定できなかったため使っていない。特定できた場合は、回・午前午後・問題番号と採点除外・正答訂正の確認の上で裏づけへの追加を検討されたい。また、協会の生涯学習に関する会員向けページのログイン部分は未確認で、更新ポイントの内訳などの細目は士会の解説（SRC-7593）で確認できた範囲に限っている。
- PM-005：主出典の省令（SRC-6685）の条文内容は、自治体の公表する事業の手引き（基準省令の条項で記載）と事業所の運営規程の公開例で照合した。e-Gov 法令検索での条番号の最終照合は登録側で行われたい（既存カード HC-005 でも省令第37号の URL は未確認のまま url は null）。単独訪問の安全確保の具体策は、厚生労働省の指針・通知の本文が原典で確認できた時点で、別カードまたは本カードの改訂として扱うのが妥当である。
- 新規出典 SRC-7592〜7595 を使用した。SRC-7596〜7599 は未使用で、今後も使わない。


## §4 作らなかった候補


### パートA

なし（担当候補3件はいずれも作成した）。ただし、次の2点は候補内の構成要素として作らなかった・組み替えたものである。

| 候補内の要素 | 理由（確かめた資料と足りない点） |
|---|---|
| BS-006 の裏づけとしての理学療法士業務指針（SRC-6700）の使用 | 分割案は業務指針を「科学的根拠に基づく実践の責務の面」で1点に数える見込みだったが、同指針の本文で5ステップの手順そのものを確認できなかったため点に数えなかった。代わりに Sicily Statement 本体（SRC-7501）を裏づけに組み替えて3点を組んだ。 |
| KN-004 の裏づけとしての Kleim & Jones（2008）の使用 | 分割案は「PMC 全文1点」としていたが、PubMed（PMID 18230848）では抄録までの公開で PMC 全文はなく、公式の経路では本文を読めなかった。抄録のみの論文は根拠にしない決まりにより点にも出典にも数えず、第2点を Dobkin（2004）の PMC 著者原稿（SRC-7504）に組み替えた。Kleim & Jones の5つの主要原理（特異性・反復・強度・時間・重要性）は主出典 Maier らの序文でも紹介されているが、その紹介をもって Kleim & Jones 自体を点に数えてはいない。 |


### パートB

| 候補ID | 題材 | 確かめた資料 | 足りない点 |
|---|---|---|---|
| AS-010 | 基本動作の評価（寝返り・起き上がり・立ち上がり・移乗の観察で、自立度と介助量、できない理由を分けて把握する） | 鈴木俊明「トップダウン評価に基づいた評価とアプローチ」関西理学療法学 25:1-3, 2025（J-STAGE で本文を確認）。同論文は基本動作として寝返り・起き上がり・立ち上がり・歩行・着座を挙げ、動作観察では実用性（安全性、安定性、スピード・遂行時間、耐久性、社会に容認される方法）の低下をみて、動作全体の観察から機能障害を仮説し理学療法検査で確定する進め方を本文で述べることは確認できた | 分割案と担当指示の条件である「4動作（寝返り・起き上がり・立ち上がり・移乗）と把握の分け方」が本文で確認できなかった。同総説には移乗が基本動作として扱われておらず、分け方も自立度・介助量による分け方ではなく実用性の側面によるものである。あわせて、編者の異なる理学療法評価学の成書1点は本文を読んで版・頁を確かめられず、国試も基本動作の観察の分け方そのものを問う問題と正答を厚生労働省の原典で特定できなかった。条件を満たさないため作らない（欠番） |


### パートC

なし。担当4件（ET-007〜ET-010）はいずれも3点（またはガイドライン・公的資料の本文で確認できる範囲に限る PT2 と同じ組み方）を組めたため全件作成した。欠番はない。


### パートD

なし（担当4件すべてを作成した）。


### パートE

| 候補ID | 題材 | 確かめた資料 | 足りない点 |
|---|---|---|---|
| CP-006 | 周術期の理学療法（術前の呼吸訓練・プレハビリテーションと、術後の早期離床・呼吸合併症の予防） | ERAS Society と欧州胸部外科学会（ESTS）の肺切除周術期ガイドライン（Batchelor TJP, et al. Guidelines for enhanced recovery after lung surgery. Eur J Cardiothorac Surg. 2019;55:91-115、DOI 10.1093/ejcts/ezy301）は本文（推奨一覧を含む）を確認でき、ハイリスク患者へのプレハビリテーション、術後24時間以内の離床を含む45項目の推奨があることは確かめた。教科書『標準理学療法学 専門分野 内部障害理学療法学 第2版』（高橋哲也・神津玲・野村卓生 編、医学書院、2020年）は、出版社の電子版ページの目次で第III編（呼吸器障害の理学療法）第14章「胸腹部外科周術期」に A 胸腹部手術とその周術期管理の概要と特徴、B 術前理学療法における評価と治療の実際、C 術後理学療法における評価と治療の実際 があることまで確認した | 教科書の本文は有料の電子版の範囲で、本文と頁を確認できなかった。目次とシラバスは点に数えない決まりであり、依頼の条件（教科書の本文・版・頁が確認できない場合は作らない）に従い作らなかった。あわせて、ERAS/ESTS ガイドラインは肺切除に限られ、腹部の外科周術期まで主張を広げる裏づけは教科書以外に確保できなかった。3点（学会ガイドライン＋教科書本文＋国試）は教科書本文の欠落で組めない。番号は欠番とする |


### パートF

なし。担当4件（LF-005〜LF-008）はすべて、本文で確認できる資料で主張を置けたため作成した。欠番はない。


### パートG

| 候補ID | 題材 | 確かめた資料 | 足りない点 |
|---|---|---|---|
| DP-011 | 軽度認知障害（MCI）への運動療法 | 理学療法ガイドライン第2版（SRC-5901）の Minds ガイドラインライブラリ掲載ページ（第19章 軽度認知障害理学療法ガイドライン、日本予防理学療法学会、CQ1「軽度認知障害（MCI）者に対して，身体活動は推奨されるか」のCQ文のみ確認できた）。日本理学療法士協会のパブリックコメント原稿の公開範囲では、MCIの章の原稿は特定できなかった。二次的な解説ページ（ガイドラインの推奨を「条件付き推奨・エビデンスC」と紹介するもの）は複数見つかったが、BRIEFの決まりによりウェブ解説は点に数えない | 推奨文の本文（または公式の公開原稿）で推奨の向き・強さと条件を確認できず、CQの枠組みだけでは、PT2の枠組み限定カード（PA-003等）が置いていた裏づけの臨床資料に当たる2点目も、MCIの身体活動について本文で確認できる資料が確保できなかった。3点を組めないため作らない。書籍本文で第19章を確認できれば、枠組み＋推奨の範囲で起票できる |


### パートH

なし（担当3件はいずれも作成した）。ただし、候補の題材のうち次の部分は、確認できた資料の範囲では主張に含めなかった。

| 候補 | 含めなかった部分 | 確かめた資料と足りない点 |
|---|---|---|
| PM-005 | 単独訪問の安全確保の具体的な手順（危険を感じた場合の退出、複数名訪問への切り替えなど） | 厚生労働省の公表資料では、在宅の医療・介護従事者の安全確保に関する通知の存在（北九州市の通知一覧で件名を確認）までは確かめられたが、その本文（具体的な手順）を公開範囲で読むことができなかった。労働施策総合推進法の改正と厚生労働省の指針（令和8年告示）に基づくカスタマーハラスメント対策は、事業主の措置として報道・解説では確認できるが、指針の本文そのものを原典で照合できていないため、点にも主張にも使っていない。具体策を扱う場合は、指針本文か通知本文の原典確認が要る |


## §5 納品前検証の記録（作成時）


### パートA

- 版と本文の確認：BS-006 の主出典 Tilson（2010）は PMC 全文を読み、Table 1 の5ステップ表と EBP の定義を本文で確認した。DOI 10.1186/1472-6920-10-38・PMID 20500871・PMCID PMC2896364 は PMC 掲載ページの表示で照合した。Sicily Statement 本体（Dawes ら 2005）は PMC 全文（PMCID PMC544887、PMID 15634359、DOI 10.1186/1472-6920-5-1）で、5ステップモデルに教育課程を立脚させる旨を Summary で確認した。Nair ら（2021）は PMC 全文（PMCID PMC7933677、PMID 33688526、DOI 10.4103/jehp.jehp_410_20 は PMC 掲載ページの誌名・巻号表示で照合）で、Introduction の5ステップの列挙を確認した。
- ライセンスの確認：Tilson と Dawes は PMC ページに CC BY 2.0 の表示があるため OPEN（legal_basis F）とした。Nair らは CC BY-NC-SA 4.0 の表示のため RESTRICTED（B）とした。Maier らは CC BY の表示のため OPEN（F）とした。Dobkin は PMC 掲載の著者原稿でオープンライセンスの表示がないため RESTRICTED（B）とした（PT2 の SRC-6711 と同じ扱い）。
- BS-007 の項目照合：出題基準・令和6年版（厚生労働省公表 PDF）の専門基礎分野 II の大項目1「医学概論」の中項目・小項目を本文の表で読み取り、カードの一覧と1件ずつ照合した。中項目は3つ（科学的思考の基盤、人間と生活、社会の理解）で、小項目の数と内容も原典どおりである。分割案の題材説明との不一致は (d) に記録した。
- KN-004 の数値照合：Maier らの「15原理」は、抄録と本文の列挙を数えて15項目と一致することを確認した（集中練習、分散練習、用量、課題特異的練習、目標指向的練習、可変練習、難易度の増加、多感覚刺激、リズムキューイング、明示的フィードバック／結果の知識、暗示的フィードバック／遂行の知識、効果器選択の調整、動作観察、運動イメージ、社会的相互作用）。効果の大きさの数値は主張に含めていない。
- 国試の確認：第59回理学療法士国家試験の正答は厚生労働省公表の正答値表（公式 PDF）で午後第74問が5であることを本作業で再確認した（PT2 §4・§5 の確認とも一致）。採点除外等の対象と正答訂正の対象は、厚生労働省の「正答・合格発表の訂正とお詫び」の公表資料で確認し、午後第74問が含まれないことを確かめた。問題文・選択肢は成果物のどこにも写していない。国試は裏づけと3点の1点までに限り、主出典にはしていない。
- 出典の重複確認：`data/sources/sources.yaml` 全体と PT1・PT2 の出典表を、DOI・PMID・PMCID・題名で照合した。新規5件（Tilson、Dawes、Nair、Maier、Dobkin）はいずれも既存登録がなかった。再利用4件（SRC-6880、SRC-6885、SRC-6881、SRC-6731）は既存登録の番号を使い、新番号は付けていない。新規番号は担当ブロック SRC-7500〜7511 の若い順に SRC-7500〜7504 を使い、SRC-7505〜7511 は未使用である。
- 既存カードとの重複確認：BS・KN の既存カード（BS-001〜004、KN-001・KN-003）は `data/facts/BS.yaml`・`KN.yaml` に実在することを確認し、本3件はいずれも既存カードの題材（理学療法の範囲、歩行等）とは重ならないことを確かめた。参照で済ませるべき既存の医学カードの題材は本3件には含まれない。


### パートB

- 版の確認：出題基準は令和6年版（SRC-6880、令和6年の試験から適用）で大項目の並びを対応表と目次で確認した。業務指針は SRC-6700（2022年制定）の既存登録を再利用し、第2陣 BS-004 で本文確認済みの範囲（専門的に行う領域に予防・健康増進を含むこと）に主張を限った。介護予防マニュアルは第4版（SRC-5834、令和4年3月）の序章・基本チェックリストで確認した。
- 3点の組み立て：AS-009 は一覧型（出題基準1点＋業務指針1点＋養成施設ガイドライン1点。内容が出題基準の項目の一覧そのものに限る）。AS-011 は脳卒中 ICF コアセットの原著論文1点（本文確認）＋ICF 日本語版（SRC-6100）1点＋国試1点。AS-012 は世界転倒ガイドライン1点（本文・付録の推奨を確認）＋介護予防マニュアル第4版1点＋国試1点。国試はいずれも裏づけ・1点までに限
...[truncated 1206 chars]


### パートC

- 版の確認：理学療法ガイドラインは現行の第2版（2021、医学書院、ISBN 978-4-260-04697-8、SRC-5901 の登録どおり）。介護予防マニュアルは第4版（令和4年3月、SRC-5834）。出題基準は令和6年版（SRC-6880）。ACSM ポジションスタンドは2009年版（2002年版の改訂版であることを本文で確認）。
- 3点の組み立て：
  - ET-007（一覧型）：出題基準の項目一覧1点（内容が治療手段の体系の一覧そのものに当たる範囲に限る）＋業務指針（SRC-6700、手段の列挙と実践の流れを公式 PDF 本文で確認）1点＋ガイドライン第2版の章構成（Minds CQ 一覧と医学書院の序文で確認）1点。
  - ET-008：ガイドライン第2版の脳卒中 CQ2 のパブリックコメント原稿（協会公式サイト掲載）で推奨文・条件・メタアナリシス結果を本文確認し、主張をその範囲に限定。裏づけに Cochrane レビュー（SRC-7526、PMC 全文で結論と GRADE を確認）を置き、他動運動一般の効果が確立していないことも併記して、推奨を足関節背屈という条件の範囲に閉じた。
  - ET-009：ガイドラインの CQ 構成（Minds 一覧）＋ACSM ポジションスタンド本文（漸増負荷の原則。公式全文 PDF と PubMed 抄録で照合）＋臨床研究の系統的レビュー（SRC-7525、効果の主張の根拠）の3点。分割案の見込みにあった国試は、原則を ACSM 本文で直接確認できたため使わず、その分、数値は ACSM の原則の範囲に限った。機器・疾患別の処方数値は書いていない。
  - ET-010：介護予防マニュアル第4版（公的資料）を主出典とし、第2章の趣旨（ET-006 の検証範囲）と別添資料2-5 の様式を第4版の公式資料で確認。裏づけに身体活動・運動ガイド2023（SRC-5922）の「可能なものから始める」原則を置いた。ET-003（推奨量）・ET-006（プログラム構成）と役割を分けた。
- 数値の照合：ET-008 のメタアナリシス値（関節可動域 MD 1.72、快適歩行速度 MD 9.95、バランス MD 4.02、ADL MD -3.95）はパブリックコメント原稿の本文の値。ET-009 の 2〜10％、8〜12RM、1〜12RM は ACSM 要約の値で、PubMed 抄録と全文 PDF の両方で一致を確認した。O'Bryan らの筋力の効果量は PubMed 抄録で確認した。
- 書誌の照合：新規出典3件はいずれも PubMed／PMC の原典ページで題名・著者・誌名・年・巻号頁・DOI・PMID・PMCID を照合した（SRC-7524：PMID 19204579、SRC-7525：PMID 35608815・PMCID PMC9325860、SRC-7526：PMID 24374605・PMCID PMC11001291）。sources.yaml 全体と PT1・PT2 の出典表を DOI・PMID で検索し、3件とも既存登録がないことを確認した。SRC-7527〜7535 は未使用（今後も使わない前提で欠番として記録する）。
- 既存カードとの重なり：ET-009 は ET-004（心筋梗塞後の処方）と対象が異なることを確認。ET-010 は ET-003・ET-006 との役割分担を主張文中に明記した。core_curriculum は4件とも原典で確認できなかったため null（PT1・PT2 と同じ扱い）。薬剤名は4件とも扱っていない。


### パートD

- 版の確認：理学療法ガイドラインは第2版（2021、SRC-5901）が現行で、第3版の刊行は確認できなかった（第2陣の確認を踏襲）。腰痛診療ガイドライン2019 改訂第2版（SRC-1789）、腰部脊柱管狭窄症診療ガイドライン2021 改訂第2版（SRC-7540）はいずれも Minds 掲載の本文 PDF で現行版の本文を確認した。
- 3点の組み立て：PA-005 は腰痛診療ガイドライン2019（主出典、本文確認）＋Cochrane レビュー全文（PMC）＋理学療法ガイドライン第2版の CQ 構成（Minds）。PA-006 は理学療法ガイドライン第2版の CQ 構成（主出典）＋腰痛診療ガイドライン2019 本文＋Cochrane レビュー全文＋急性軟部組織損傷の系統的レビューの要約・批評の全文（PMC）。MS-009 は理学療法ガイドライン第2版の CQ 構成（主出典）＋系統的レビュー2点の全文（PMC）。MS-010 は理学療法ガイドライン第2版（主出典。CQ 構成は Minds、推奨文は協会公開のパブリックコメント原稿の本文）＋腰部脊柱管狭窄症診療ガイドライン2021 本文。いずれも効果の主張は、本文を確認したガイドラインか系統的レビューに基づく範囲に限った。
- 数値の照合：PA-005 の推奨度2・合意率80パーセント・エビデンスの強さC と皮膚の発赤の件数（治療群123例中6例・プラセボ群120例中1例）、Cochrane レビューの9試験1,117人と加重平均差1.06 は、いずれも原典の本文（Minds 掲載 PDF と PMC 全文）で照合した。MS-010 の投票結果（11名中10名）と腰部脊柱管狭窄症診療ガイドライン2021 の推奨度2・合意率92パーセント・エビデンスの強さB も原典本文で照合した。物理療法の機器の数値（温度・時間・強度・荷重など）は全カードで書いていないことを確認した。
- 出典の重複確認：sources.yaml 全体と PT1・PT2 の出典表を DOI・PMID・書名で照合した。French ら（2006）、Hubbard と Denegar（2004）、Kirker ら（2023）、Lee ら（2023）、腰部脊柱管狭窄症診療ガイドライン2021 はいずれも登録がなかったため、担当ブロック SRC-7536〜7547 の若い順に SRC-7536〜7540 を割り当てた（7541〜7547 は未使用）。理学療法ガイドライン第2版は SRC-5901、腰痛診療ガイドライン2019は SRC-1789 を再利用した。
- 既存カードの参照：MS-003（慢性腰痛への運動療法）は data/facts/MS.yaml で実在を確認し、MS-010 の主張の中で参照した。PA-003（超音波療法）・PA-004（牽引療法）とは物理療法の個別療法ごとに範囲を分け、重複する主張は置いていない。


### パートE

- 版の確認：多発性硬化症・視神経脊髄炎スペクトラム障害診療ガイドラインは、医学書院の書籍ページ（2023年9月発行、B5判324頁）と国立国会図書館の書誌で2023年版を確認し、2017年版の改訂であることと、それ以降の新版が出ていないことを、同ガイドライン2023の概要を述べた英語論文（2024年）の記述でも確かめた。がんのリハビリテーション診療ガイドラインは、分割案の第2版（2019年、金原出版）ではなく、2026年8月に診断と治療社から刊行された第3版（ISBN 978-4-7878-2725-8、電子版 ISBN 978-4-7878-8299-8）が現行版であることを、出版社の電子版ページと図書館書誌で確認し、出典マスター SRC-5941 の登録（第3版、同じ ISBN）と一致させた。第3版の章立て（第6章 乳がん・婦人科がん、第7章 骨軟部腫瘍）と BQ・CQ の文は出版社の電子版の目次で確認した。
- 3点の組み立て：NP-008 は理学療法ガイドライン第2版のCQ構成（Minds の CQ 一覧で本文にあたるガイドラインの公開部分を確認）＋ Novak 2020（PMC で本文確認）＋ Novak 2013（既存登録 SRC-6062）の3点。NP-009 は診療ガイドライン2023（書誌と痙縮Q&Aの所在を確認）＋ Heine 2015 コクランレビュー（PubMed 抄録で数値を確認）＋ Latimer-Cheung 2013（抄録で量の目安を確認）＋兵庫県難病相談センターの公表資料（ウートフ徴候）の4点相当で、効果の主張は臨床研究の系統的レビューに置いた。CP-007 は第2版の本文（日本癌治療学会のサイト掲載）で推奨文・グレード・益と害の評価を確認し、第3版のCQ構成で現行版との対応を確かめた。CP-008 は第2版のCQ構成（Minds）と総合評価のグレード、第3版のBQ・CQ構成で組み立てたが、第2版本文の逐語照合の度合いは CP-007 より弱いことを uncertainty と (d) に明記した。CP-006 は教科書本文が確認できず3点が組めないため作らなかった（(c)）。
- 数値の照合：Heine 2015 の疲労への効果（標準化平均差マイナス0.53、95パーセント信頼区間マイナス0.73〜マイナス0.33）と再発件数（運動群25件・対照群26件）、対象（45試験・2,250人、主に再発寛解型で EDSS 6.0未満）は PubMed の抄録と Cochrane の公表ページの双方で確かめた。Latimer-Cheung 2013 の目安（中等度の有酸素運動30分・週2回、主要筋群の筋力トレーニング週2回、軽度から中等度の障害のある成人）は複数の公表資料で一致を確認した。乳がん術後の開始時期（術後5〜8日目）とグレード（CQ01が1A、CQ02が1B）は第2版本文の記載どおりであり、初版の5〜7日目と混同していないことを本文の改訂経緯の記述で確かめた。
- 出典の重複確認：sources.yaml 全体を Novak、Heine、Latimer-Cheung、Batchelor、DOI（10.1007/s11910-020-1022-z、10.1002/14651858.CD009956.pub2、10.1016/j.apmr.2013.05.015、10.1093/ejcts/ezy301）で検索し、新規登録は Novak 2020・Heine 2015・Latimer-Cheung 2013 の3論文と兵庫県の公表資料のみで、既存登録との重複はない。Novak 2013 は既存の SRC-6062 を再利用した。理学療法ガイドライン第2版（SRC-5901）、多発性硬化症ガイドライン2023（SRC-1696）、がんのリハビリテーション診療ガイドライン第3版（SRC-5941）はいずれも既存登録を再利用した。
- 参照先カードの実在確認：DP-005（GMFCS）と CP-002（がんのリハビリテーションの4分類）は data/facts/ の DP.yaml・CP.yaml で、ND-050（多発性硬化症の医学カード）は ND.yaml で実在を確認した。
- 薬剤：本パートのカードには薬剤名を書いていないため、国内承認・保険適用の注記は付けていない。
- 形式の点検：PMID は文字列として引用符で囲んだ。YAML のプレーンな値に「 #」（空白＋シャープ）を含む箇所がないこと、kokushi が分割案の「対応する大項目」（NP-008・NP-009・CP-007・CP-008 とも専門分野 IV 9 疾患、障害。CP-007・CP-008 は専門基礎分野 II 13 がん関連障害と臨床医学にも対応するが、CP 区分の既存カード CP-002 の置き方に合わせて専門分野 IV を主対応とした）と矛盾しないことを確かめた。core_curriculum は原典で確認できないため全件 null とした。


### パートF

- 版の確認：SRC-4431 は sources.yaml の登録どおり改訂2025（第3版、協和企画、2025、ISBN 978-4-87794-241-0）で、PT2 の出典表と一致することを照合した。改訂2025の改訂項目にADL障害が含まれないことは改訂解説で確認し、主張をADL障害・予後予測・急性期の進め方・運動障害の範囲に限った（歩行訓練のように改訂で差し替えられた項は使っていない）。
- 3点の組み立て：LF-005 は学会ガイドライン（SRC-4431）を主出典とし、本文で推奨文を確認できる総説（SRC-7565、新規）を裏づけに置いた。LF-006・LF-007 は厚生労働省の通知本文（SRC-7564、新規。PDF全文を読み、買い物・公共交通機関の乗降、IADLの評価項目、生活行為向上リハビリテーションの進め方、家族への助言指導、環境調整の情報提供の各箇所を本文で確認）を主出典とし、法令・告示・公表資料の既存出典を裏づけに置いた。LF-008 は介護保険法の条文本文（SRC-5803）を主出典とし、省令2件（SRC-6685・SRC-6686）を裏づけに置いた。いずれも目次・解説記事だけを根拠にした主張はない。
- 出典の重複確認：sources.yaml 全体を検索し、リハビリテーションマネジメント通知と榎本総説は未登録であることを確認して新規番号 SRC-7564・SRC-7565 を若い順に使った。SRC-4431・SRC-5803・SRC-5834・SRC-5961・SRC-5962・SRC-6685・SRC-6686 は既存登録を再利用し、新番号は付けていない。
- 役割分担の確認：LF-005 は LF-001（ADL評価）・LF-003（基本動作の介助）と分け活動レベルの訓練に限った。LF-006 は LF-005 と分けIADL・外出・参加に限った。LF-007 は LF-003（介助そのもの）・LF-004（住宅環境の評価）と分け、治療としての家族指導と環境調整の進め方に限った。LF-008 は RB-006・RB-012（地域の総論）と分け、訪問リハビリテーションの提供の枠組みに限った。参照先の LF-001〜LF-004、RB-006、RB-012 は data/facts/ の LF.yaml・RB.yaml で実在を確認した。
- 数値の照合：LF-005 の推奨度とエビデンスレベルは総説の表6〜表9の転載値と主張文を突き合わせた。LF-006 の6か月間という期間は通知本文の生活行為向上リハビリテーションの限度期間の記載と照合した。機器のパラメータと薬剤名は全件で扱っていない。
- kokushi は分割案の対応する大項目（LF-005・LF-006 は専門分野 IV 7 活動、参加、LF-007 は専門分野 IV 8 背景因子等、LF-008 は専門分野 V 1 基礎）と一致させた。


### パートG

- 版の確認：SRC-5963（補装具の基準の告示）は AT-001・AT-002 で現行版（令和8年8月31日の第18次改正まで反映）として登録済みのものを再利用した。SRC-5901（理学療法ガイドライン第2版）は医学書院の書籍詳細ページで、対象疾患・領域に軽度認知障害と低出生体重児が含まれることと第2版の構成を確認した。SRC-6923・SRC-6924・SRC-5834 は sources.yaml の登録内容（ガイドラインは老発0605第5号の別紙、指針は令和6年告示第168号、マニュアルは令和4年3月第4版）と照合した。
- 3点の組み立て：AT-005は、告示の製作工程（SRC-5963）＋取扱指針に基づく適合判定の公表資料（SRC-7576）＋判定基準マニュアル（SRC-5964）の3資料で構成し、主張は適合判定の検査項目と進め方に限った。AT-006は、日常生活用具の告示を含む厚生労働省の概要資料（SRC-7577）＋介護保険の福祉用具の公表資料2点（SRC-5962・SRC-6082）で構成した。DP-010は、令和3〜4年度班の報告書（SRC-7578）＋令和5〜7年度班の総合研究報告書（SRC-7579）＋研修資料（SRC-7580）の3点に、ガイドラインの章の存在（SRC-5901）を裏づけとして加えた。DP-012は、総合事業ガイドライン（SRC-6923）を主出典に、介護予防マニュアル第4版（SRC-5834）と総合事業の指針（SRC-6924）を裏づけとした（公的資料で構成する分割案の見立てどおり）。DP-011は本文確認ができず3点が組めなかったため欠番とした。
- 数値の照合：DP-010の出生体重の5群分け、3歳以降の受診率（1500g未満で94％以上、1500〜2000gで41％、2000〜2500gで23％）、キー年齢（修正1歳6か月、暦3歳、暦5〜6歳、暦8〜9歳）、令和5〜7年度班の実態調査の対象（8〜24歳の4群1046名）は、各出典の本文・要旨の数値と照合した。AT-005・AT-006・DP-012には数値の主張は置いていない。
- 確認方法の限界：本パートの作業中にページ本文の直接取得（browser.open）が利用上限（429）で使えなくなったため、一部の資料は検索結果に表示された本文の範囲で確認した。逐語照合が未了の箇所は各カードの uncertainty と (d) に明記した。
- 役割分担の確認：AT-005は RM-007（共通枠組み）・AT-002／AT-004（個別装具）と、AT-006は AT-001（補装具費の支給制度）と、DP-012は RB-012（事業枠組みの総論）・ET-006（運動プログラムの構成）と、それぞれ範囲が重ならないよう主張を絞り、カード本文でも参照先を明記した。参照先ID（AT-001、AT-002、AT-004、RM-007、ET-006、RB-012）は data/facts/ で実在を確認した（RB-012は被覆表と RM 系の登録で確認）。


### パートH

- 出典の重複確認：`data/sources/sources.yaml` 全体を、指定規則（SRC-5413 として登録済み）、指定居宅サービス基準省令（SRC-6685 として登録済み）、出題基準（SRC-6880）、養成施設ガイドライン（SRC-6885）で検索し、いずれも既存登録を再利用した。新規4件（協会の入会案内、北海道理学療法士会ニュース、介護現場における感染対策の手引き、リハビリテーション専門職団体協議会の分科会提出資料）は、題名と発行主体でマスター全体を検索し、既存登録がないことを確認して SRC-7592〜7595 を若い順に割り当てた。
- PM-003 の3点：出題基準（項目の一覧そのものが内容であるため1点。作業療法側の同型カード OU-004 の組み方を理学療法側に適用）＋養成施設ガイドライン（令和4年改正分を含む本文で「理学療法管理学 2単位、教育の目標は医療保険制度・介護保険制度を理解し、職場管理・理学療法教育に必要な能力を培い、職業倫理を高める態度を養う」を確認）＋学校養成施設指定規則（現行法の別表で「理学療法管理学 2単位、備考は職場管理、理学療法教育及び職業倫理を含む」を確認）。協会の教育ガイドラインは案段階の文書しか確認できず、点に数えていない。
- PM-004 の3点と数値照合：協会の入会案内（2023年度版）と協会の会報誌2024年10月号の特集、北海道理学療法士会ニュース No.231 の3資料で、前期研修（座学22コマ・33時間、実地研修32コマ・48時間、最短2年）、後期研修（座学51コマ・76.5時間、実地経験3年、最短3年）、前期と後期を合わせた最短5年、登録理学療法士の5年ごとの更新、認定・専門理学療法士への接続が一致することを照合した。協会の2資料は同一団体の文書のため合わせて1点とし、士会の解説を独立の1点、養成施設ガイドラインを卒前接続の1点とした。2022年度（2022年4月）からの新制度であることと、旧新人教育プログラムの置き換えであることは、士会の解説と協会の会報誌の両方で確認した。
- PM-005 の3点：指定基準の省令（SRC-6685。事故発生時の対応、記録の整備と2年保存、衛生管理等、虐待防止を、省令の条項で記載された自治体の手引きと事業所の運営規程の公開例で照合）＋厚生労働省の感染対策の手引き第3版（SRC-7594。本文の訪問系サービスの留意点を確認）＋リハビリテーション専門職団体協議会の提出資料（SRC-7595。厚生労働省の分科会資料として公開された本文で、管理者養成研修会の目的とリスク管理能力の養成を確認）。医療機関内の医療安全（RB-009）とは、介護保険の訪問リハビリテーション事業所の運営基準と訪問の現場の対応に限ることで範囲を分けた。
- 版の確認：出題基準は令和6年版（令和6年の国家試験から適用）、養成施設ガイドラインは平成30年改正・令和4年改正分を含む現行のもの、指定規則と指定基準省令は現行法、生涯学習制度は2022年度開始の現行制度（旧制度の新人教育プログラムではない）であることを、それぞれの本文・解説で確認した。
- 薬剤名のあるカードはないため、国内承認・保険適用の注記は不要である。物理療法の機器の数値も扱っていない。core_curriculum は、協会の番号と短い項目名を原典で確認できなかったため全件 null とした（第1陣・第2陣と同じ扱い）。

### 組み立て時の機械チェック（最終ファイルで実施）

- カード29件を1つの YAML ブロックにまとめ、パースとスキーマ（schema/fact.schema.json）照合でエラー0件。ID の重複なし。受け入れ仕様の id_start（区分ごとの開始番号）以上であること、総数が目標範囲（16〜34件）内であることを確認した。
- condition.region は全件「日本」、condition.対象 は全件「理学療法士の学生」。kokushi は全件記入し「PT国試R6 …」の形、core_curriculum は全件 null。
- 出典表55行（再利用25件・新規30件）の「使うカード」は、カード側の source_ref と corroboration 内の SRC 番号から再計算した値と全件一致した。カードが参照する SRC はすべて出典表にあり、出典表の全行がカードから使われている。
- 国家試験を主出典にしたカードはない（第59回は裏づけのみ）。
- 新規出典の DOI は回内に重複がなく、出典マスター（sources.yaml）の既存登録とも DOI で重複しない。第59回国試は既存登録 SRC-6731 に統一した（本文の「冒頭」参照）。
- 未使用の SRC 番号は冒頭に明記したとおりで、実使用の補集合と一致する。

## 6. 納品前検証の記録（独立検証）

作成と分離して、最終ファイル自体を検証した（2026-12-07）。詳細は検証担当の記録による。

- 重大な食い違いはなかった。作成29件・欠番3件（AS-010、CP-006、DP-011）は §4 と一致し、出典表55行（新規30＋再利用25）とカードの使用は corroboration 内の参照を含む再計算で完全一致、未使用 SRC 範囲の記述も実数どおりだった。スキーマエラー0件、region は全件「日本」、対象は全件「理学療法士の学生」だった。
- 第59回国試を既存登録 SRC-6731 に統一した扱いは正しく、新規番号 SRC-7513 は未使用で二重登録はなかった。国試を主出典にしたカードもなかった。がんリハビリテーション診療ガイドラインは第3版（2026年8月）が現行で、その使用は正しい（CP-007・CP-008 の推奨文の逐語照合が第2版テキストで行われ第3版本文の照合は未了である点は、両カードの uncertainty と §3 に明示済み）。
- 理学療法ガイドライン第2版の扱い（ET-008・MS-010 のパブリックコメント原稿由来の明示、他カードの「CQ の枠組みのみ」への限定、BS-007 の裏づけ SRC-6881 の逐語照合未了の開示）は記録どおりで妥当だった。物理療法の機器の数値は書かれていない。
- 修正として次を反映した：SRC-7514（World Falls Guidelines）の PMID 36178003 を原典で確定し、出典表と AS-012 の出典欄に記入した。あわせてライセンスの懸念（著者版と公表版の食い違いの可能性）は、公表版自体が CC BY-NC 4.0 で表示が一致することを確認して解消した。§3 のパートBに残っていた統一前の旧番号 SRC-7513 の記述を、SRC-6731 に統一済みの実態に書き換えた。
- SRC-1696 の監修表記の指摘は事実だった：書誌（NDL）は「日本神経学会 監修」で、マスターの「日本神経免疫学会 監修」と食い違う。NP-009 の出典表記は書誌どおりで本成果物に誤りはなく、マスターの訂正は登録側の判断事項として残す。
- 未解決として残すもの：SRC-7512（Berzina 2013）の PMID（原典に記載がなく確定できなかった。登録時に PubMed で直接確認されたい）。

