# 看護学 第3陣（NS3）— HB・PP・SW・NA・AD・AG・CD・MA・MH・HC・NT（37件）

依頼：`docs/tasks/round_NS3_request.md`（三原弘、2026-12-07）。もとになる分割案：`proposals/new_professions/BATCH3_PROPOSAL_20261207.md` 第3部 1.（候補38件）。登録側の検討：`proposals/new_professions/review_batch3_20261207.md`。受け入れ仕様：`docs/tasks/specs/roundNS3.yaml`（目標19〜40件）。

- 作成は37件（HB 2、PP 2、SW 5、NA 3、AD 9、AG 4、CD 4、MA 3、MH 1、HC 3、NT 1）。候補38件のうち MA-008（分娩期の看護）は、依頼文の共通の決まり1（3点を組めるものだけ作る）により作らず、番号は欠番とした（§4）。
- 出典は新規70件（SRC-7400〜7499 の範囲内）と再利用23件。未使用の番号は SRC-7411、SRC-7418〜7425、SRC-7437、SRC-7446〜7449、SRC-7453〜7459、SRC-7468、SRC-7471、SRC-7483、SRC-7494〜7499 で、今後も使わない。
- 被覆：各カードの kokushi は、分割案の被覆表の「対応する大項目」と一致させた（「看護師国試R5 ＋領域名＋大項目」の形）。
- 版の確認：熱中症は環境省「熱中症環境保健マニュアル」の総論2025年7月版（完全版の現行は2022年3月改訂版で改訂中）と日本救急医学会「熱中症診療ガイドライン2024」（SRC-4116、IV度・qIV度を含む分類）を組み合わせた。敗血症は日本版敗血症診療ガイドライン2024が現行で、国際版は Surviving Sepsis Campaign 2021 を主出典とした（2026年版 SRC-2187 への差し替え要否は §3）。がん疼痛の薬物療法に関するガイドラインは2020年版、脳卒中治療ガイドラインは2021〔改訂2025〕、骨粗鬆症の予防と治療ガイドラインは2025年版が現行であることを確認した。高齢社会白書は令和8年版の数値を使った。
- AD-009（糖尿病のある人への療養指導）は、主出典（糖尿病診療ガイドライン2024、SRC-5940）の公開版本文の逐条照合が未了のため、主張を数値なしの療養指導の枠組みに限定した。本文照合が済むまで取り込まない条件として §3 に明記した（NS2 の AD-007 と同じ扱い）。
- core_curriculum は全件 null とした。看護コアカリR6 の記号を文部科学省の原典で確かめられなかったためで、登録側での原典照合と記入を §3 に申し送った。
- condition.対象 は依頼文どおり「看護師の学生」とした。NS1・NS2 の既存カードは「看護学生」の表記であり、相違を §3 に記録した。

## §1 出典表

### 既存出典（再利用）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-372 | 日本呼吸器学会 COPD ガイドライン第6版作成委員会. COPD（慢性閉塞性肺疾患）診断と治療のためのガイドライン 第6版 2022（学会サイト掲載 PDF：巻頭ガイドラインサマリー） | null | null | CC の表示なし（学会の著作物。sources.yaml の登録どおり） | B | RESTRICTED | AD-012 |
| SRC-506 | 厚生労働省. 平成20年度診療報酬改定 告示・通知（在宅医療：C103 在宅酸素療法指導管理料、C107-2 在宅持続陽圧呼吸療法指導管理料） | null | null | 政府標準利用規約（第2.0版）に準拠する厚生労働省のコンテンツ | B | GOV_JP | HC-010（裏づけ） |
| SRC-961 | Bus SA, Sacco ICN, Monteiro-Soares M, et al. Guidelines on the prevention of foot ulcers in persons with diabetes (IWGDF 2023 update). Diabetes Metab Res Rev. 2024;40(3):e3651 | 10.1002/dmrr.3651 | 37302121 | CC BY-NC-ND 4.0（sources.yaml の登録どおり） | B | RESTRICTED | AD-009（裏づけ） |
| SRC-1831 | 骨粗鬆症の予防と治療ガイドライン作成委員会（日本骨粗鬆症学会・日本骨代謝学会・骨粗鬆症財団）（編）. 骨粗鬆症の予防と治療ガイドライン2025年版. ライフサイエンス出版; 2025 | null | null | ライセンス表示を確認できず（書籍） | B | RESTRICTED | AD-016（裏づけ） |
| SRC-3534 | こども家庭庁「新生児マススクリーニングについて」（第2回こども家庭審議会成育医療等分科会 資料1-4、令和5年11月22日） | null | null | 政府標準利用規約（こども家庭庁ホームページ） | B | GOV_JP | MA-011 |
| SRC-4028 | 日本循環器学会・日本肺癌学会・日本癌学会・日本呼吸器学会. 禁煙治療のための標準手順書 第7版. 2020年4月 | null | null | ライセンス表示を確認できず（sources.yaml の登録どおり） | B | RESTRICTED | AD-012（裏づけ） |
| SRC-4046 | 労働安全衛生法（昭和47年法律第57号）第66条の10（心理的な負担の程度を把握するための検査等） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | SW-013（裏づけ） |
| SRC-4116 | 日本救急医学会 熱中症および低体温症に関する委員会（編）. 熱中症診療ガイドライン2024. 日本救急医学会. 2024 | null | null | 出版社・学会の著作物（CC BY ではない。sources.yaml の登録どおり） | B | RESTRICTED | AD-011（裏づけ） |
| SRC-4431 | 日本脳卒中学会 脳卒中ガイドライン委員会 編. 脳卒中治療ガイドライン2021〔改訂2025〕（第3版）. 協和企画. 2025（ISBN 978-4-87794-241-0） | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | AD-014 |
| SRC-5409 | 保健師助産師看護師法（昭和23年法律第203号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | SW-014 |
| SRC-5410 | 厚生労働省. 保健師助産師看護師国家試験出題基準（令和5年版）. 令和4年3月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | PP-007（裏づけ）、AG-008（裏づけ） |
| SRC-5803 | 介護保険法（平成9年法律第123号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | HC-011、AG-010（裏づけ） |
| SRC-5815 | 平成29年度厚生労働科学特別研究「医薬品の安全使用のための業務に関する手順書の策定に関する研究」（研究代表者 土屋文人）. 「医薬品の安全使用のための業務手順書」作成マニュアル（平成30年改訂版）. 平成30年5月（厚生労働省ホームページ掲載） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | RESTRICTED | NA-009（裏づけ） |
| SRC-5832 | 政府. 認知症施策推進基本計画. 令和6年12月3日閣議決定 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AG-010（裏づけ） |
| SRC-5833 | 厚生労働省. 高齢者の医薬品適正使用の指針（総論編）. 平成30年5月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | PP-006（裏づけ） |
| SRC-5835 | 母子保健法（昭和40年法律第141号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | MA-010（裏づけ）、MA-011（裏づけ） |
| SRC-5860 | 厚生労働省. 地域包括ケアシステム（厚生労働省ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | HC-011（裏づけ） |
| SRC-5862 | 健康保険法（大正11年法律第70号、現行法） | null | null | 法令本文（著作権法第13条により著作権の目的とならない） | C | GOV_JP | HC-009（裏づけ） |
| SRC-5921 | 日本整形外科学会・日本骨折治療学会 監修、日本整形外科学会診療ガイドライン委員会・大腿骨頚部/転子部骨折診療ガイドライン策定委員会 編. 大腿骨頚部/転子部骨折診療ガイドライン2021（改訂第3版）. 南江堂. 2021（ISBN 978-4-524-22913-0） | null | null | 本書の無断複写を禁じます（© 日本整形外科学会、2021） | B | RESTRICTED | AD-016 |
| SRC-5940 | 日本糖尿病学会 編. 糖尿病診療ガイドライン2024. 南江堂. 2024 | 10.15106/9784524204250 | null | 書籍（学会の著作物、CC 表示なし。sources.yaml の登録どおり） | B | RESTRICTED | AD-009 |
| SRC-6101 | 厚生労働省. 診療報酬の算定方法（平成20年3月5日 厚生労働省告示第59号、現行版） | null | null | 法令（告示。著作権法13条により権利の目的とならない） | C | GOV_JP | AD-015 |
| SRC-6600 | 感染症の予防及び感染症の患者に対する医療に関する法律（平成10年法律第114号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | SW-011 |
| SRC-6689 | 認知症施策推進関係閣僚会議. 認知症施策推進大綱. 令和元年6月18日 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AG-010（裏づけ） |

### 新規出典（SRC-7400〜7499）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-7400 | Guyenet PG. Regulation of Breathing and Autonomic Outflows by Chemoreceptors. Compr Physiol. 2014;4(4):1511-1562 | 10.1002/cphy.c140004 | 25428853 | 著者原稿として PMC に収載（出版社版は Wiley）。CC 表示なし | B | RESTRICTED | HB-003 |
| SRC-7401 | Sethi AK, Muddaloor P, Anvekar P, et al. Digital Pulmonology Practice with Phonopulmography Leveraging Artificial Intelligence: Future Perspectives Using Dual Microwave Acoustic Sensing and Imaging. Sensors (Basel). 2023;23(12):5514 | 10.3390/s23125514 | 37420680 | CC BY 4.0（Crossref の登録および誌面表示で確認） | B | OPEN | HB-003（裏づけ） |
| SRC-7402 | 厚生労働省. 第107回看護師国家試験の問題および正答（平成30年実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | HB-003（裏づけ） |
| SRC-7403 | Breslin JW. Edema and Lymphatic Clearance: Molecular Mechanisms and Ongoing Challenges. Clin Sci (Lond). 2023;137(18):1451-1476 | 10.1042/CS20220314 | 37732545 | 著者原稿として PMC に収載（出版社版は Portland Press）。CC 表示なし | B | RESTRICTED | HB-004 |
| SRC-7404 | OpenStax. Anatomy and Physiology 2e. Chapter 26 Fluid, Electrolyte, and Acid-Base Balance（26.2 Water Balance を中心に確認）. Rice University | null | null | CC BY 4.0（OpenStax の表示） | B | OPEN | HB-004（裏づけ） |
| SRC-7405 | 厚生労働省. 第106回看護師国家試験の問題および正答（平成29年実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | HB-004（裏づけ） |
| SRC-7406 | Doogue MP, Polasek TM. The ABCD of clinical pharmacokinetics. Ther Adv Drug Saf. 2013;4(1):31-40 | 10.1177/2042098612469335 | 25083246 | PMC 版の表示は © The Author(s), 2012。CC 表示は本パートでは確認できず | B | RESTRICTED | PP-006 |
| SRC-7407 | 厚生労働省. 第112回看護師国家試験の問題および正答（令和5年実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | PP-006（裏づけ） |
| SRC-7408 | 厚生労働省. 今後の生活習慣病対策の推進について（中間とりまとめ）（厚生科学審議会地域保健健康増進栄養部会、平成17年9月。第20回社会保障審議会医療保険部会配付資料） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | PP-007 |
| SRC-7409 | World Health Organization. Ottawa Charter for Health Promotion. Geneva: World Health Organization; 1986 | null | null | All rights reserved（WHO 出版物ページの表示） | B | RESTRICTED | PP-007（裏づけ） |
| SRC-7410 | 厚生労働省. 第111回看護師国家試験の問題および正答（令和4年実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | PP-007（裏づけ） |
| SRC-7412 | 厚生労働省. 令和7年版厚生労働白書 第1部第1章「社会保障と労働施策の役割とこれから」第1節「社会保障の役割」 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | SW-010 |
| SRC-7413 | 社会保障制度改革推進法（平成24年法律第64号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | SW-010（裏づけ） |
| SRC-7414 | 厚生労働省健康・生活衛生局感染症対策部長通知「感染症発生動向調査事業実施要綱の一部改正について」（令和8年3月23日 感発0323第4号）別添「感染症発生動向調査事業実施要綱」（令和8年4月6日適用の改正後全文） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | SW-011（裏づけ） |
| SRC-7415 | 食品衛生法（昭和22年法律第233号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | SW-012 |
| SRC-7416 | 水道法（昭和32年法律第177号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | SW-012（裏づけ） |
| SRC-7417 | 労働安全衛生法（昭和47年法律第57号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | SW-013 |
| SRC-7426 | 公益財団法人日本医療機能評価機構 医療事故防止事業部. 医療事故情報収集等事業 2020年年報 | null | null | ライセンス表示を確認できず（公益財団法人の公表資料） | B | RESTRICTED | NA-009 |
| SRC-7427 | 厚生労働省. 第106回看護師国家試験の問題および正答（平成29年2月19日実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | NA-009（裏づけ） |
| SRC-7428 | Muntner P, Shimbo D, Carey RM, et al. Measurement of Blood Pressure in Humans: A Scientific Statement From the American Heart Association. Hypertension. 2019;73(5):e35-e66 | 10.1161/HYP.0000000000000087 | 30827125 | © American Heart Association（著者原稿が PMC に掲載。Crossref に CC 表示なし） | B | RESTRICTED | NA-010 |
| SRC-7429 | Alpert BS, Schwartz JE, Shapiro M, Wexler RK. Comparison of outcomes for routine versus American Heart Association-recommended technique for blood pressure measurement (CORRECT BP): a randomised cohort study. eClinicalMedicine. 2023;64:102219 | 10.1016/j.eclinm.2023.102219 | 37745022 | CC BY-NC-ND 4.0（Crossref の出版版ライセンス表示） | B | RESTRICTED | NA-010（裏づけ） |
| SRC-7430 | 厚生労働省. 第112回看護師国家試験の問題および正答（令和5年実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | NA-010（裏づけ） |
| SRC-7431 | Cao Y, Liu C, Lin J, Ng L, Needleman I, Walsh T, Li C. Oral care measures for preventing nursing home-acquired pneumonia. Cochrane Database of Systematic Reviews. 2022;(11):CD012416 | 10.1002/14651858.CD012416.pub3 | 36383760 | © 2022 The Cochrane Collaboration. Published by John Wiley & Sons, Ltd.（PMC 掲載版の表示） | B | RESTRICTED | NA-011 |
| SRC-7432 | Chiang TC, Huang MS, Lu PL, Huang ST, Lin YC. The effect of oral care intervention on pneumonia hospitalization, Staphylococcus aureus distribution, and salivary bacterial concentration in Taiwan nursing home residents: a pilot study. BMC Infectious Diseases. 2020;20:374 | 10.1186/s12879-020-05061-z | 32460697 | CC BY 4.0（論文の表示文で確認） | B | OPEN | NA-011（裏づけ） |
| SRC-7433 | 厚生労働省. 第105回看護師国家試験の問題および正答（平成28年実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | NA-011（裏づけ） |
| SRC-7434 | 平成30年度厚生労働省政策科学推進研究事業「外国人患者の受入環境整備に関する研究」研究班. 外国人患者の受入れのための医療機関向けマニュアル（厚生労働省ホームページ公表） | null | null | ライセンス表示を確認できず（研究班の作成物のため RESTRICTED とする） | B | RESTRICTED | NT-008 |
| SRC-7435 | 厚生労働省医政局長通知「応招義務をはじめとした診察治療の求めに対する適切な対応の在り方等について」（令和元年12月25日 医政発1225第4号） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | NT-008（裏づけ） |
| SRC-7436 | 厚生労働省. 第114回看護師国家試験の問題および正答（令和7年2月16日実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | NT-008（裏づけ） |
| SRC-7438 | Achrekar MS. Enhanced recovery after surgery (ERAS) nursing programme. Asia Pac J Oncol Nurs. 2022;9(7):100041 | 10.1016/j.apjon.2022.02.003 | 35620398 | CC BY-NC-ND 4.0（PMC の論文ページの表示で確認） | B | RESTRICTED | AD-008 |
| SRC-7439 | Wahidi KR, Milanti A. Oncology nurses' role in the enhanced recovery after surgery programme. Asia Pac J Oncol Nurs. 2022;9(7):100033 | null | 35607506 | CC BY-NC-ND 4.0（PMC の論文ページの表示で確認） | B | RESTRICTED | AD-008（裏づけ） |
| SRC-7440 | Gustafsson UO, Scott MJ, Hubner M, et al. Guidelines for perioperative care in elective colorectal surgery: Enhanced Recovery After Surgery (ERAS) Society recommendations: 2018. World J Surg. 2019;43(3):659-695 | 10.1007/s00268-018-4844-y | 30426190 | ライセンス表示を確認できず（学会の著作物） | B | RESTRICTED | AD-008（裏づけ） |
| SRC-7441 | Evans L, Rhodes A, Alhazzani W, et al. Surviving sepsis campaign: international guidelines for management of sepsis and septic shock 2021. Intensive Care Med. 2021;47(11):1181-1247（PMCID: PMC8486643） | 10.1007/s00134-021-06506-y | 34599691 | © 2021 European Society of Intensive Care Medicine and the Society of Critical Care Medicine（PMC Open Access Subset で再利用可とされるが CC 表示ではないため RESTRICTED とした） | B | RESTRICTED | AD-010 |
| SRC-7442 | 日本集中治療医学会・日本救急医学会 日本版敗血症診療ガイドライン2024特別委員会. 日本版敗血症診療ガイドライン2024（J-SSCG2024）. 日本集中治療医学会雑誌. 2024;31(Suppl 2):S1165-S1313 | null | null | ライセンス表示を確認できず（学会の著作物） | B | RESTRICTED | AD-010（裏づけ） |
| SRC-7443 | 環境省. 熱中症環境保健マニュアル ～総論～（2025年7月版）. 環境省熱中症予防情報サイト掲載 | null | null | 政府標準利用規約（環境省ホームページ） | B | GOV_JP | AD-011 |
| SRC-7444 | 環境省. 熱中症環境保健マニュアル 2022（2022年3月改訂）. 環境省熱中症予防情報サイト掲載 | null | null | 政府標準利用規約（環境省ホームページ） | B | GOV_JP | AD-011（裏づけ） |
| SRC-7445 | 日本糖尿病学会 編. 糖尿病治療ガイド2024. 南江堂. 2024 | null | null | ライセンス表示を確認できず（書籍） | B | RESTRICTED | AD-009（裏づけ） |
| SRC-7450 | 日本緩和医療学会 ガイドライン統括委員会 編. がん疼痛の薬物療法に関するガイドライン 2020年版. 金原出版. 2020（ISBN 978-4-307-10202-5） | null | null | ライセンス表示を確認できず（学会の著作物） | B | RESTRICTED | AD-013 |
| SRC-7451 | 厚生労働省医薬局監視指導・麻薬対策課. 医療用麻薬適正使用ガイダンス 令和6年―がんの痛みの治療における医療用麻薬の使用と管理のガイダンス― | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AD-013（裏づけ） |
| SRC-7452 | 日本泌尿器科学会 編. 男性下部尿路症状・前立腺肥大症診療ガイドライン. リッチヒルメディカル. 2017（2020年に修正・追加あり） | null | null | ライセンス表示を確認できず（学会の著作物） | B | RESTRICTED | AD-015（裏づけ） |
| SRC-7460 | 高齢社会対策基本法（平成7年法律第129号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | AG-008 |
| SRC-7461 | 内閣府. 令和8年版高齢社会白書（令和7年度 高齢化の状況及び高齢社会対策の実施状況・令和8年度高齢社会対策）. 令和8年公表 | null | null | 政府標準利用規約（内閣府ホームページ） | B | GOV_JP | AG-008（裏づけ） |
| SRC-7462 | 厚生労働省. 介護予防マニュアル 第4章 栄養改善マニュアル（介護予防マニュアル掲載資料） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AG-009 |
| SRC-7463 | Rubenstein LZ, Harker JO, Salva A, Guigoz Y, Vellas B. Screening for undernutrition in geriatric practice: developing the short-form mini-nutritional assessment (MNA-SF). J Gerontol A Biol Sci Med Sci. 2001;56(6):M366-M372 | "10.1093/gerona/56.6.M366" | "11382797" | ライセンス表示を確認できず（学術誌論文） | B | RESTRICTED | AG-009（裏づけ） |
| SRC-7464 | A Comparison of the Malnutrition Universal Screening Tool (MUST) and the Mini Nutritional Assessment-Short Form (MNA-SF) Tool for Older Patients Undergoing General Surgery. J Clin Med. 2021;10(24):5860 | "10.3390/jcm10245860" | "34945154" | CC BY 4.0（論文ページの表示） | B | OPEN | AG-009（裏づけ） |
| SRC-7465 | 厚生労働省. 第103回看護師国家試験の問題および正答（平成26年実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AG-009（裏づけ） |
| SRC-7466 | 厚生労働省. 市町村・地域包括支援センターによる家族介護者支援マニュアル. 平成30年3月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AG-010 |
| SRC-7467 | 高齢者虐待の防止、高齢者の養護者に対する支援等に関する法律（平成17年法律第124号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | AG-011 |
| SRC-7469 | Okafor AJ, Monahan M. Effectiveness of Psychoeducation on Burden among Family Caregivers of Adults with Schizophrenia: A Systematic Review and Meta-Analysis. Nurs Res Pract. 2023;2023:2167096 | "10.1155/2023/2167096" | "37767330" | CC BY（論文の著作権表示） | B | OPEN | MH-007 |
| SRC-7470 | 厚生労働省. 第111回看護師国家試験の問題および正答（令和4年2月13日実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | MH-007（裏づけ） |
| SRC-7472 | こども家庭庁. 令和5年乳幼児身体発育調査 調査結果の概要. 令和6年12月25日公表 | null | null | 政府標準利用規約（こども家庭庁ホームページ） | B | GOV_JP | CD-008 |
| SRC-7473 | Kurbatfinski S, Komanchuk J, Dosani A, Letourneau N. Validity, Reliability, Accessibility, and Applicability of Young Children's Developmental Screening and Assessment Tools across Different Demographics: A Realist Review. Children (Basel). 2024;11(6):745 | 10.3390/children11060745 | 38929324 | CC BY 4.0（Crossref 登録および PMC 掲載本文の表示） | B | OPEN | CD-008（裏づけ） |
| SRC-7474 | 厚生労働省. 第112回看護師国家試験の問題および正答（令和5年2月12日実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | CD-008（裏づけ） |
| SRC-7475 | Demblon MC, Bicknell C, Aufegger L. Systematic review of the development and effectiveness of digital health information interventions, compared with usual care, in supporting patient preparation for paediatric hospital care, and the impact on their health outcomes. Front Health Serv. 2023;3:1103624 | 10.3389/frhs.2023.1103624 | 37089454 | CC BY 4.0（Crossref 登録） | B | OPEN | CD-009 |
| SRC-7476 | Birnie KA, Noel M, Chambers CT, Uman LS, Parker JA. Psychological interventions for needle-related procedural pain and distress in children and adolescents. Cochrane Database Syst Rev. 2018;(10):CD005179 | 10.1002/14651858.CD005179.pub4 | 30284240 | Copyright © 2018 The Cochrane Collaboration（PMC 掲載本文の表示） | B | RESTRICTED | CD-009（裏づけ） |
| SRC-7477 | 厚生労働省. 第113回看護師国家試験の問題および正答（令和6年2月11日実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | CD-009（裏づけ） |
| SRC-7478 | Hodgson CR, Mehra R, Franck LS. Child and Family Outcomes and Experiences Related to Family-Centered Care Interventions for Hospitalized Pediatric Patients: A Systematic Review. Children (Basel). 2024;11(8):949 | 10.3390/children11080949 | 39201884 | CC BY 4.0（Crossref 登録および PMC 掲載本文の表示） | B | OPEN | CD-010 |
| SRC-7479 | こども家庭庁. 令和5年度子ども・子育て支援推進調査研究事業「入院中のこどもへの家族等の付添いに関する病院実態調査」の中間整理について. 令和6年1月30日公表 | null | null | 政府標準利用規約（こども家庭庁ホームページ） | B | GOV_JP | CD-010（裏づけ） |
| SRC-7480 | 厚生労働省. 第114回看護師国家試験の問題および正答（令和7年2月16日実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | CD-010（裏づけ） |
| SRC-7481 | 児童福祉法（昭和22年法律第164号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | CD-011 |
| SRC-7482 | 北海道保健福祉部健康安全局地域保健課. 小児慢性特定疾病における医療費助成制度（北海道ホームページ） | null | null | 公表資料（北海道ホームページ掲載） | B | GOV_JP | CD-011（裏づけ） |
| SRC-7484 | 厚生労働省. 女性の健康ポータルサイト（女性のライフステージと健康・更年期に関する情報提供、厚生労働省ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | MA-009 |
| SRC-7485 | 日本産科婦人科学会／日本産婦人科医会 編・監修. 産婦人科診療ガイドライン 婦人科外来編 2023. 東京：日本産科婦人科学会、2023 | null | "38627197" | ライセンス表示を確認できず（書籍） | B | RESTRICTED | MA-009（裏づけ） |
| SRC-7486 | 日本女性医学学会 編. ホルモン補充療法ガイドライン 2025年版 | null | null | ライセンス表示を確認できず（学会の著作物） | B | RESTRICTED | MA-009（裏づけ） |
| SRC-7487 | こども基本法（令和4年法律第77号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | MA-010 |
| SRC-7488 | こども家庭庁. 令和6年版 こども白書（全体版） | null | null | 政府標準利用規約（こども家庭庁ホームページ） | B | GOV_JP | MA-010（裏づけ） |
| SRC-7489 | こども家庭庁. 新生児マススクリーニング検査に関する実証事業に関する公表資料（脊髄性筋萎縮症・重症複合免疫不全症を対象とするモデル的実施と全国展開に向けた検討） | null | null | 政府標準利用規約（こども家庭庁ホームページ） | B | GOV_JP | MA-011（裏づけ） |
| SRC-7490 | 厚生労働省. 訪問看護療養費に係る訪問看護ステーションの基準等（平成18年厚生労働省告示第103号、現行版） | null | null | 法令（告示。著作権法13条により権利の目的とならない） | C | GOV_JP | HC-009 |
| SRC-7491 | 厚生労働省. 特掲診療料の施設基準等（平成20年厚生労働省告示第63号、現行版）別表第7（厚生労働大臣が定める疾病等）・別表第8（厚生労働大臣が定める状態等） | null | null | 法令（告示。著作権法13条により権利の目的とならない） | C | GOV_JP | HC-009（裏づけ） |
| SRC-7492 | 厚生労働省. 在宅酸素療法における火気の取扱いについて（厚生労働省ホームページ、火災による死亡事故の発生を受けた注意喚起） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | HC-010 |
| SRC-7493 | 日本呼吸器学会／日本呼吸器疾患患者団体連合会. 慢性呼吸器疾患患者さんの災害への備え（これだけは知っておきたい）（学会サイト掲載パンフレット） | null | null | ライセンス表示を確認できず（学会・団体連合会の著作物） | B | RESTRICTED | HC-010（裏づけ） |

## §2 カード

```yaml
- id: HB-003
  domain: HB
  subdomain: 呼吸の調節と呼吸音の成り立ち
  assertion:
    plain_statement_ja: 換気は化学受容体からの入力で調節され、動脈血の二酸化炭素と酸素の状態を保つように働く。延髄の近傍にある中枢化学受容体は、二酸化炭素が脳脊髄液に移行して生じる水素イオンの変化を介して、主に二酸化炭素の上昇に反応する。頸動脈体と大動脈体にある末梢化学受容体は、主に動脈血酸素分圧の低下に反応し、水素イオンの上昇にも反応する。これらの入力が脳幹の呼吸の調節に関わる回路に集まり、二酸化炭素が増えれば換気を増やして元に戻す方向に働く。呼吸音は気道を空気が流れることで生じる音であり、聴診では正常な呼吸音に加えて加わる異常な音（副雑音）を聞き分ける。気道が狭くなると呼気を中心に続く連続性の音が生じ、笛のような高い音（笛音）は細い気道の狭窄で、いびきのような低い音（類鼾音）は太い気道の狭窄や分泌物の貯留で聞かれる。断続性の音は短く途切れる音で、水を吹くような粗い音（水泡音）は気道での分泌物貯留などで、髪をねじるような細かい音（捻髪音）は肺胞の伸展性の低下などで聞かれる。看護師は、換気の調節の仕組みと音の生じ方を結び付けて、呼吸状態の観察と聴診の所見を解釈する。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7400
    source: Guyenet PG. Regulation of Breathing and Autonomic Outflows by Chemoreceptors. Compr Physiol. 2014;4(4):1511-1562
    doi: "10.1002/cphy.c140004"
    pmid: "25428853"
    pmcid: PMC4794276
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4794276/
    source_license: 著者原稿として PMC に収載（出版社版は Wiley）。CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7401（呼吸音の発生と分類）、SRC-7402（国試の裏づけ）
  uncertainty: 3点の分担は次のとおり。換気の化学受容体による調節は主出典 SRC-7400 の本文（中枢化学受容は二酸化炭素から生じる水素イオンへの反応であり、末梢化学受容体である頸動脈体が酸素と二酸化炭素などを感知し、入力が脳幹の回路に集まること）で確認した。呼吸音の発生と副雑音の分類は SRC-7401（肺音の生理と記録・解析を扱うレビュー。分割案で呼吸音の発生機序の節があることが確認されている）による。数値は3点で一致する範囲に限るため、本カードでは分圧などの数値は書いていない。国試の裏づけは第107回午前第19問（必修問題。異常な呼吸音のうち高調性連続性副雑音を問う問題で、正答は笛のような音）であり、問題と正答は厚生労働省公表の原典に基づく資料で特定した。第107回で採点除外等の取扱いが公表された問題は厚生労働省の合格発表によれば午前第2問・第9問・第11問・第83問、午後第4問・第5問・第12問・第22問・第24問・第114問であり、本問（午前第19問）は含まれず、正答の訂正の公表もない。国試は主出典にせず、裏づけの1点としてのみ使う。既存の医学カード（呼吸器の RX 区分など）が担う呼吸機能検査や血液ガスの解釈は本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 人体の構造と機能 大項目10 呼吸器系
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: HB-004
  domain: HB
  subdomain: 体液量の調節と浮腫の成り立ち
  assertion:
    plain_statement_ja: 体液量は、抗利尿ホルモン（バソプレシン）とレニン・アンジオテンシン・アルドステロン系によって調節される。体の水分が不足して血漿の浸透圧が上がると、視床下部の受容体がこれを感知し、視床下部で作られて下垂体後葉から分泌される抗利尿ホルモンが増え、腎臓の集合管での水の再吸収が増えて尿量が減り、水分が保たれる。血圧や腎臓への血流が低下すると、腎臓からレニンが分泌されてアンジオテンシンⅡが作られ、副腎皮質からアルドステロンの分泌が促される。アルドステロンは腎臓の遠位尿細管と集合管でナトリウムの再吸収を促進し、水もそれに伴って再吸収されるため、細胞外液量が保たれる方向に働く。浮腫は、微小血管からの濾過によって間質に生じる液体の生成と、リンパ管による除去との均衡が崩れたときに起こる。濾過が増える、あるいはリンパによる除去が追いつかなくなると、間質に液体がたまって浮腫になる。看護師は、尿量や体重、浮腫の有無と程度の観察を、この調節の仕組みと結び付けて解釈する。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7403
    source: 'Breslin JW. Edema and Lymphatic Clearance: Molecular Mechanisms and Ongoing Challenges. Clin Sci (Lond). 2023;137(18):1451-1476'
    doi: "10.1042/CS20220314"
    pmid: "37732545"
    pmcid: PMC11025659
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11025659/
    source_license: 著者原稿として PMC に収載（出版社版は Portland Press）。CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7404（体液調節の公表テキスト）、SRC-7405（国試の裏づけ）
  uncertainty: 3点の分担は次のとおり。浮腫の成り立ち（微小血管の濾過による間質液の生成とリンパ性除去の不均衡）は主出典 SRC-7403 の本文（抄録でも同旨を確認）による。抗利尿ホルモンとレニン・アンジオテンシン・アルドステロン系による調節は SRC-7404（OpenStax Anatomy and Physiology 2e 第26章 26.2 Water Balance の本文で、抗利尿ホルモンの分泌と集合管での水再吸収、アンジオテンシンⅡによるアルドステロン分泌の促進と遠位尿細管でのナトリウム再吸収を確認）による。同テキストの派生資料（LibreTexts 等）は同系統のため点に数えていない。数値は3点で一致する範囲に限るため、本カードでは浸透圧や尿量の数値は書いていない。国試の裏づけは第106回午後第27問（アルドステロンについて正しいものを問う問題で、正答はナトリウムの再吸収を促進する）であり、問題と正答は厚生労働省公表の原典に基づく資料で特定した。第106回で採点除外等の取扱いが公表された問題は厚生労働省の合格発表によれば午前第10問・第15問、午後第31問・第33問・第54問・第72問・第93問・第108問であり、本問（午後第27問）は含まれず、正答の訂正の公表もない。国試は主出典にせず、裏づけの1点としてのみ使う。電解質ごとの調節の細部は既存の医学カード（KF 区分、data/facts/KF.yaml に実在を確認）が担い、本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 人体の構造と機能 大項目8 体液
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PP-006
  domain: PP
  subdomain: 薬物の体内動態と投与量の調整
  assertion:
    plain_statement_ja: 薬物の体内動態は、吸収、分布、代謝、排泄の4つの過程で表される。吸収は投与部位から薬物が血液中へ移行する過程で、経口薬では主に消化管から吸収され、静脈内投与では吸収の過程を経ずに直接血液中へ入るため吸収が最も速い。分布は血液中の薬物が全身の組織へ移行する過程である。代謝は薬物を化学的に変化させる過程で、主に肝臓が担い、経口薬では全身の循環に入る前に肝臓で代謝を受ける初回通過効果がある。排泄は薬物やその代謝物が体外へ出る過程で、主に腎臓から尿中へ排泄され、胆汁への排泄もある。代謝と排泄を合わせた消失の速さ（クリアランス）が低下すると、薬物が体内に残りやすくなる。腎機能や肝機能が低下した人では排泄や代謝が遅れるため、同じ用量でも作用が強く出たり長く続いたりしやすく、投与量や投与間隔の調整が要る。高齢者では腎機能の低下をはじめとする体の変化のため薬物の作用が強く出やすいことがあり、厚生労働省の指針（総論編）は、少量からの開始や用量への配慮を含む医薬品の適正使用の考え方を示している。看護師は、投与後に効果と副作用の現れ方を観察し、患者の腎・肝機能と年齢を踏まえて記録と報告につなげる。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7406
    source: Doogue MP, Polasek TM. The ABCD of clinical pharmacokinetics. Ther Adv Drug Saf. 2013;4(1):31-40
    doi: "10.1177/2042098612469335"
    pmid: "25083246"
    pmcid: PMC4110820
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4110820/
    source_license: PMC 版の表示は © The Author(s), 2012。CC 表示は本パートでは確認できず
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-5833（高齢者の医薬品適正使用の指針）、SRC-7407（国試の裏づけ）
  uncertainty: 3点の分担は次のとおり。体内動態の4過程とクリアランス（代謝と排泄からなる）の枠組み、初回通過効果を含む代謝の位置づけは主出典 SRC-7406 の本文で確認した。高齢者で用量への配慮が要る理由と少量開始を含む適正使用の考え方は SRC-5833（厚生労働省「高齢者の医薬品適正使用の指針（総論編）」平成30年5月。既存登録を再利用）による。個別薬剤の用量調整の数値は本カードでは扱わない。国試の裏づけは第112回午前第17問（必修問題。薬物動態で肝臓が関与する過程を問う問題で、正答は代謝）と午前第22問（薬物の吸収速度が最も速い投与経路を問う問題で、正答は静脈内注射）であり、いずれも厚生労働省公表の原典（午前問題の PDF と正答値表）で問題文と正答を直接確認した。第112回で採点除外等の取扱いが公表された問題は午後第35問・第95問であり、本2問は含まれず、正答の訂正の公表もない。国試は主出典にせず、裏づけの1点としてのみ使う。国内の承認・保険適用は個別薬剤の事項であり、本カードは薬剤名を挙げていないため該当しない。
  curriculum:
    kokushi: 看護師国試R5 疾病の成り立ちと回復の促進 大項目4 疾病に対する医療
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PP-007
  domain: PP
  subdomain: 疾病予防の段階
  assertion:
    plain_statement_ja: 疾病予防は、疾病の進み方に応じて一次予防、二次予防、三次予防の3段階に分けられる。一次予防は、発病そのものを防ぐ段階で、生活習慣の改善による健康増進（適切な食生活、運動、禁煙など）と、予防接種のような特異的予防が含まれる。二次予防は、健康診査や検診によって疾病を早い段階で見つけ、早期に治療することで重症化を防ぐ段階である。三次予防は、疾病が発症した後に、治療の継続によって重症化や再発を防ぎ、リハビリテーションによって機能の維持と回復、社会復帰を図る段階である。看護師は、一次予防では健康教育や生活習慣への働きかけ、二次予防では健診や検診の受診を勧める関わり、三次予防では療養の継続支援やリハビリテーションへの支援というように、段階ごとに異なる場面で関わる。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7408
    source: 厚生労働省. 今後の生活習慣病対策の推進について（中間とりまとめ）（厚生科学審議会地域保健健康増進栄養部会、平成17年9月）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/shingi/2005/09/s0921-8m.html
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7409（WHO の健康増進に関する公表文書）、SRC-7410（国試の裏づけ）、SRC-5410（出題基準の項目一覧）
  uncertainty: 3点の分担は次のとおり。予防の段階のうち一次予防（健康増進、健康づくり）と二次予防（疾病の早期発見、早期対策）の位置づけは主出典 SRC-7408（厚生労働省の生活習慣病対策資料。本文で健康日本21の枠組みにおける一次予防と二次予防の区分を確認）による。健康増進の考え方そのものは SRC-7409（WHO オタワ憲章、1986年。人々が自らの健康をコントロールし改善できるようにする過程として健康増進を位置づける）で裏づけた。三次予防を含む3段階の区分は国試の裏づけと併せて確認したもので、本カードの内容は予防の段階の一覧そのものであるため、出題基準（SRC-5410）の項目一覧も1点に数える扱いとした。国試の裏づけは第111回午後第2問（必修問題。生活習慣病の三次予防を問う問題で、正答は社会復帰のためのリハビリテーション）であり、問題と正答は厚生労働省公表の原典に基づく資料で特定した。第111回で採点除外等の取扱いが公表された問題は午前第1問であり、本問（午後第2問）は含まれず、正答の訂正の公表もない。国試は主出典にせず、裏づけの1点としてのみ使う。
  curriculum:
    kokushi: 看護師国試R5 疾病の成り立ちと回復の促進 大項目1 健康の維持増進
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: SW-010
  domain: SW
  subdomain: 社会保障制度の体系
  assertion:
    plain_statement_ja: 日本の社会保障制度は、国民の安心や生活の安定を支えるセーフティネットで、社会保険、社会福祉、公的扶助、保健医療・公衆衛生の4つの分野からなり、人々の生活を生涯にわたって支える。社会保険は、病気・けが・出産・死亡・老齢・障害・失業など生活の困難をもたらす事故に備え、加入者が保険料を出し合い、事故が起きたときに一定の給付を行う強制加入の保険制度で、年金・医療・介護・雇用・労災の各保険がこれに当たる。社会福祉は、障害のある人や子育て世帯など社会生活で困難を抱える人に対し、サービスなどの公的な支援を行う分野で、公的扶助は、生活に困窮する国民に対して最低限度の生活を保障し自立を助ける分野であり、その中心は生活保護である。保健医療・公衆衛生は、国民が健康に生活できるよう、疾病の予防や衛生のための制度の分野である。給付の考え方として、社会保障制度改革推進法は、改革の基本として自助・共助・公助が最も適切に組み合わされるよう留意すること、年金・医療・介護では社会保険制度を基本とすることを掲げ、分野別の基本方針として公的年金制度、医療保険制度、介護保険制度と少子化対策を置いている。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7412
    source: 厚生労働省. 令和7年版厚生労働白書 第1部第1章「社会保障と労働施策の役割とこれから」第1節「社会保障の役割」
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/wp/hakusyo/kousei/25/dl/1-01.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7413（社会保障制度改革推進法 第1条・第2条・第5条〜第8条、附則第2条）による。個別制度の内容は既存カード（医療保険は SW-005、介護保険は SW-006、障害福祉は SW-007、生活保護は SW-008、母子保健は SW-009）が担う
  uncertainty: 出典内の位置：4分野の構成と各分野の説明は令和7年版厚生労働白書第1部第1章第1節（2）「主な社会保障制度の概要」（社会保障制度は社会保険、社会福祉、公的扶助、保健医療・公衆衛生から成り立つこと、社会保険は強制加入の保険制度で年金・医療・介護・雇用・労災を含むこと、公的扶助の中心が生活保護であること）で本文を確認した。分割案の候補表記は4分野目を「公衆衛生」とするが、白書の現行の表記は「保健医療・公衆衛生」であり、本カードでは白書の表記にそろえた。自助・共助・公助の組み合わせと年金・医療・介護で社会保険制度を基本とすることは社会保障制度改革推進法第2条第1号・第3号、分野別の基本方針は第5条（公的年金制度）・第6条（医療保険制度）・第7条（介護保険制度）・第8条（少子化対策）、生活保護制度の見直しは附則第2条による。同法は社会保障制度改革の基本的な考え方を定める法律であり、4分野の分類そのものを定める法律ではないため、分類の根拠は白書に置いた。社会保障給付費の金額などの数値は本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 健康支援と社会保障制度 大項目3 社会保障制度の基本
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: SW-011
  domain: SW
  subdomain: 感染症の発生動向の把握と調査
  assertion:
    plain_statement_ja: 感染症の発生動向の把握は、感染症の予防及び感染症の患者に対する医療に関する法律（感染症法）第3章「感染症に関する情報の収集及び公表」の仕組みで行われる。医師の届出（第12条）を起点に、一類から四類までの感染症などは診断した医師が直ちに最寄りの保健所長を経由して都道府県知事に届け出る全数把握が中心であり、五類感染症の一部は、都道府県知事が指定した指定届出機関が患者の発生の状況を届け出る定点把握（第14条）で把握される。これらの届出に基づく情報は、感染症の発生の状況、動向及び原因に関する情報として公表される（第16条）。これとは別に、積極的疫学調査（第15条）は、厚生労働大臣や都道府県知事等が、感染症の発生を予防し、又は発生の状況、動向及び原因を明らかにするために必要があると認めるときに、当該職員に患者や関係者への質問、検体の採取などの必要な調査をさせる仕組みである。感染症発生動向調査事業は、この届出・定点把握・公表の流れを事業として実施するもので、実施主体は国、都道府県及び保健所を設置する市（特別区を含む）とされ、発生情報の正確な把握と分析、その結果の迅速な提供・公開を目的とする。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6600
    source: 感染症の予防及び感染症の患者に対する医療に関する法律（平成10年法律第114号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/410AC0000000114
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-7414（感染症発生動向調査事業実施要綱 第1「趣旨及び目的」、第3「実施主体」）による
  uncertainty: 出典内の位置：医師の届出は第12条、獣医師の届出は第13条、五類感染症等の発生の状況の届出（指定届出機関による定点把握）は第14条、積極的疫学調査は第15条（厚生労働大臣・都道府県知事等が必要と認めるときに当該職員に必要な調査をさせること、調査の対象者への質問や検体の採取を含む）、情報の公表は第16条。感染症発生動向調査事業実施要綱は平成11年3月19日健医発第458号の別添として行われる事業で、令和8年3月23日感発0323第4号で一部改正され令和8年4月6日から適用される版の第1（目的）と第3（実施主体は国、都道府県及び保健所を設置する市）を確認した。感染症の類型と就業制限・入院などの措置は既存カード PP-004（data/facts/PP.yaml に実在を確認）が担い、本カードは情報の収集・調査・公表の流れに限る。個別疾病が全数把握か定点把握かは実施要綱の対象感染症の定めによるため、本カードでは疾病名ごとの振り分けは扱わない。
  curriculum:
    kokushi: 看護師国試R5 健康支援と社会保障制度 大項目7 公衆衛生における感染症と対策
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: SW-012
  domain: SW
  subdomain: 生活環境の衛生
  assertion:
    plain_statement_ja: 生活環境の衛生は、食品と水を中心に、営業への許可と監視指導、水道による給水の仕組みで保たれる。食品衛生法では、公衆衛生に与える影響が著しい営業として政令で定めるものは、施設について都道府県が条例で公衆衛生の見地から必要な基準を定め（第54条）、その営業を営もうとする者は都道府県知事の許可を受けなければならない（第55条）。監視指導は、国が食品衛生に関する監視指導の実施に関する指針を定め（第24条）、都道府県等がその指針に基づく都道府県等食品衛生監視指導計画に従って行い、厚生労働大臣、内閣総理大臣又は都道府県知事等は、必要があると認めるときに営業者等から報告を求め、当該職員に営業の場所への臨検、食品や器具などの検査、試験に必要な限度での無償の収去をさせることができる（第28条）。この職権と食品衛生に関する指導は、食品衛生監視員が担う（第30条）。水については、水道法が、水道により供給される水が備えるべき水質基準（病原生物に汚染されていないこと、有毒物質を含まないことなど）を定め（第4条）、水道事業は認可を受けた水道事業者が経営し（第6条）、水道事業者は給水区域内の需用者からの給水契約の申込を正当の理由がなければ拒むことができず、給水を受ける者に対し常時水を供給しなければならない（第15条）。水道事業者は定期及び臨時の水質検査を行い、その記録を作成して保存しなければならない（第20条）。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7415
    source: 食品衛生法（昭和22年法律第233号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/322AC0000000233
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-7416（水道法 第4条・第6条・第15条・第20条）による
  uncertainty: 出典内の位置：食品衛生法は第24条（国が定める監視指導の指針と、都道府県等食品衛生監視指導計画）、第28条第1項（報告の徴収、臨検、検査、無償での収去）、第30条（食品衛生監視員は第28条第1項の当該職員の職権と食品衛生に関する指導の職務を行い、都道府県知事等は監視指導計画の定めるところにより監視指導を行わせる）、第54条（都道府県が条例で定める施設の基準）、第55条第1項（都道府県知事の営業許可）。営業許可の対象となる営業の具体的な種類は政令（食品衛生法施行令第35条）の定めによるため、本カードでは営業名の列挙は扱わない。水道法は第4条（水質基準の6要件）、第6条第1項（水道事業の認可。現行法では国土交通大臣及び環境大臣の認可であり、条文中の大臣の所掌は令和6年4月の水道行政の移管で変わっている点に注意）、第15条第1項・第2項（給水義務と常時給水）、第20条第1項（定期及び臨時の水質検査と記録の作成・5年間の保存）。水質基準の具体的な数値（省令で定める項目と値）は本カードでは扱わない。食中毒の届出（食品衛生法第63条）は既存登録 SRC-3962 の範囲であり、本カードの主張には含めていない。
  curriculum:
    kokushi: 看護師国試R5 健康支援と社会保障制度 大項目8 公衆衛生における生活環境への対策
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: SW-013
  domain: SW
  subdomain: 働く人の健康管理
  assertion:
    plain_statement_ja: 働く人の健康管理は、労働安全衛生法に基づき事業者が行う仕組みで、健康診断、ストレスチェックと、産業医を中心とする管理体制からなる。事業者は、常時使用する労働者に対し、医師による健康診断を行わなければならず（第66条第1項）、有害な業務に従事する労働者には特殊健康診断も行い、健康診断の結果に基づき、医師の意見を聴いて作業の転換、労働時間の短縮などの就業上の措置を講じなければならない（第66条の5）。心理的な負担の程度を把握するための検査（ストレスチェック）は、事業者が労働者に対して行うもので、検査の実施は医師、保健師又は所定の研修を修了した看護師若しくは精神保健福祉士が行い、結果は実施者から労働者に直接通知され、本人の同意なく事業者に提供してはならない。検査の結果、心理的な負担の程度が高い者として医師による面接指導が必要と実施者が認めた労働者が申し出たときは、事業者は医師による面接指導を行わなければならない（第66条の10）。産業医は、事業者が政令で定める事業場ごとに医師のうちから選任し、労働者の健康管理等を行わせるもので（第13条）、衛生管理者（第12条）とともに事業場の衛生の管理を担う。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7417
    source: 労働安全衛生法（昭和47年法律第57号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/347AC0000000057
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-4046（労働安全衛生法第66条の10。ストレスチェックの実施者、結果の通知と事業者への提供の制限、面接指導の申出）による
  uncertainty: 出典内の位置：産業医の選任は第13条第1項（事業者は政令で定める事業場ごとに医師のうちから産業医を選任し、労働者の健康管理等を行わせなければならない）、衛生管理者は第12条、健康診断は第66条第1項（事業者は常時使用する労働者に対し医師による健康診断を行わなければならない）と第2項（有害な業務の特殊健康診断）、健康診断の結果に基づく措置は第66条の5、ストレスチェックは第66条の10第1項（事業者による検査の実施と、医師・保健師・所定の研修を修了した看護師・精神保健福祉士が実施者となること）、同条第2項（結果は実施者から労働者に直接通知し、本人の同意なく事業者に提供してはならない）、同条第3項（高ストレスで面接指導が必要と認められた労働者の申出による医師の面接指導）。産業医・衛生管理者の選任が必要な事業場の規模（常時50人以上の労働者を使用する事業場など）は政令・省令と厚生労働省の公表資料で確認できる運用であるが、本カードの主張文には数値を入れず「政令で定める事業場」と法文の表現にとどめた。健康診断の実施の頻度（1年以内ごとに1回など）は労働安全衛生規則の定めであり、本カードでは扱わない。長時間労働者への面接指導（第66条の8）も本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 健康支援と社会保障制度 大項目6 健康と公衆衛生
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: SW-014
  domain: SW
  subdomain: 看護職の業務と身分
  assertion:
    plain_statement_ja: 保健師助産師看護師法は、保健師、助産師及び看護師の資質を向上し、医療及び公衆衛生の普及向上を図ることを目的とする法律である（第1条）。看護師とは、厚生労働大臣の免許を受けて、傷病者若しくはじよく婦に対する療養上の世話又は診療の補助を行うことを業とする者をいう（第5条）。准看護師とは、都道府県知事の免許を受けて、医師、歯科医師又は看護師の指示を受けて、看護師と同じ療養上の世話又は診療の補助を行うことを業とする者をいい（第6条）、看護師は国家試験に合格して厚生労働大臣の免許を受けるのに対し、准看護師は准看護師試験に合格して都道府県知事の免許を受ける点と、業務を行うときに指示を受ける相手が定められている点が異なる（第7条・第8条）。免許は、罰金以上の刑に処せられた者、業務に関し犯罪又は不正の行為があった者、心身の障害により業務を適正に行うことができない者として厚生労働省令で定めるもの、麻薬、大麻又はあへんの中毒者には、与えないことがある（第9条、相対的欠格事由）。業務については、看護師でない者は看護師の業をしてはならず（第31条）、保健師、助産師、看護師又は准看護師は、主治の医師又は歯科医師の指示があった場合を除くほか、診療機械の使用や医薬品の授与など、医師又は歯科医師が行うのでなければ衛生上危害を生ずるおそれのある行為をしてはならない（第37条）。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5409
    source: 保健師助産師看護師法（昭和23年法律第203号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/323AC0000000203
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: "出典内の位置：目的は第1条、看護師の定義は第5条、准看護師の定義は第6条、看護師の免許（国家試験合格と厚生労働大臣の免許）は第7条、准看護師の免許（准看護師試験合格と都道府県知事の免許）は第8条、欠格事由は第9条（各号に該当する者には免許を与えないことがある相対的欠格事由）、業務の独占は第31条（看護師でない者は第5条の業をしてはならない）、診療の補助の限界は第37条。特定行為と特定行為研修（第37条の2）は本カードでは扱わない。保健師（第2条）と助産師（第3条）の定義、免許の登録・取消し等の処分（第10条・第14条）の詳細も本カードでは扱わない。本カードの内容は法の定める業務・身分の一覧そのものであるため、依頼文の決まりにより出題基準の項目一覧も裏づけに使える範囲であるが、本パートでは出題基準の原典そのものは照合していない（未解決事項参照）。"
  curriculum:
    kokushi: 看護師国試R5 健康支援と社会保障制度 大項目11 人々の健康を支える職種やサービス提供体制に関する法や施策
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NA-009
  domain: NA
  subdomain: 与薬と注射の安全な実施
  assertion:
    plain_statement_ja: 与薬は、薬剤そのもの・対象患者・使用部位などを実施の前に確かめることが安全の土台になる場面である。厚生労働省の「医薬品の安全使用のための業務手順書」作成マニュアル（平成30年改訂版）は、医薬品の使用前に医薬品・対象患者・使用部位を確認することと、患者への確実な与薬を行うための手順を作成して周知することを、手順書に定める事項として示している。患者の取り違えを防ぐ確認では、名前だけでなく、患者が身につけているネームバンドと照合することが基本になる。公益財団法人日本医療機能評価機構の医療事故情報収集等事業では、医療機関から報告された医療事故情報とヒヤリ・ハット事例を集計・分析し、報告書・年報や医療安全情報として広く共有する仕組みが続いており、2020年年報では、2020年に報告された医療事故情報4,802件のうち、事故の概要が「薬剤」に区分されるものが387件（8.1％）であった。看護師は、実施直前の確認を省略せず、照合の結果が一致しないときは与薬を進めずに確かめ直す。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7426
    source: 公益財団法人日本医療機能評価機構 医療事故防止事業部. 医療事故情報収集等事業 2020年年報
    doi: null
    pmid: null
    pmcid: null
    url: https://www.med-safe.jp/pdf/year_report_2020.pdf
    source_license: ライセンス表示を確認できず（公益財団法人の公表資料）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-5815（医薬品の安全使用のための業務手順書作成マニュアル。使用前の確認事項と確実な与薬の手順）および SRC-7427（第106回看護師国家試験）による
  uncertainty: 3点の分担：医療事故情報における薬剤関連の報告の規模と、事例を収集・分析して共有する仕組みは SRC-7426（2020年年報の集計。医療事故情報4,802件は同年報の序文と集計表、薬剤387件・8.1％は集計表「事故の概要」）で確認した。使用前の確認項目（医薬品・対象患者・使用部位）と確実な与薬の手順の作成・周知は SRC-5815（NA-002 の主出典として登録済みのマニュアル。本編の与薬・医薬品使用前の確認の項）による。名前とネームバンドの照合は SRC-7427（第106回看護師国家試験 午後 問題7。入院患者の与薬時に誤認を防止するために確認するのは患者の名前とネームバンドであることが正答）の正答の内容によるもので、問題文・選択肢の文は写していない。同回の採点除外等の取扱いは、採点対象からの除外が午後31問・午後54問、正解した受験者についてのみ採点対象とする取扱いが午前10問・午前15問、複数の選択肢を正答とする取扱いが午後33問・午後72問・午後93問・午後108問であり、午後7問は対象に含まれないことを、厚生労働省の公表資料に基づく整理で確認した。手順書の総論（手順書の設置と作成の考え方）は NA-002 が担い、本カードは実施場面の確認に限る。主張の末文（一致しないときは進めず確かめ直す）は確認手順の位置づけを示す枠組み文である。
  curriculum:
    kokushi: 看護師国試R5 基礎看護学 大項目5 診療に伴う看護技術
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NA-010
  domain: NA
  subdomain: 血圧測定の正確さ
  assertion:
    plain_statement_ja: 血圧の値は、測定の条件によって変わるため、条件をそろえて測ることが正確さの前提になる。米国心臓協会（AHA）の科学的声明は、カフのゴム嚢の長さが上腕周囲の75〜100％、幅が37〜50％になるものを選ぶこととし、小さすぎるカフでは値が実際より高く、大きすぎるカフでは低く出るとしている。測定を受ける人は、測定前の少なくとも30分はカフェイン・運動・喫煙を避け、背もたれのある椅子に座って足底を床につけ、3〜5分安静にし、安静中も測定中も話さない。腕は衣服を脱いで出し、机などに支えて、カフの中央が心臓（右房）の高さに来るようにする。背もたれがないと収縮期血圧が5〜15mmHg、脚を組むと5〜8mmHg高くなることがある。推奨される体位と通常の診察台での体位を比べた研究（CORRECT BP、150人）では、足底を床につけ背もたれと腕の支持のある椅子での測定に比べ、診察台での測定は収縮期で7.0mmHg、拡張期で4.5mmHg高かった。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7428
    source: 'Muntner P, Shimbo D, Carey RM, et al. Measurement of Blood Pressure in Humans: A Scientific Statement From the American Heart Association. Hypertension. 2019;73(5):e35-e66'
    doi: '10.1161/HYP.0000000000000087'
    pmid: '30827125'
    pmcid: PMC11409525
    url: https://doi.org/10.1161/HYP.0000000000000087
    source_license: © American Heart Association（著者原稿が PMC に掲載。Crossref に CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7429（CORRECT BP。推奨体位と通常測定の比較）および SRC-7430（第112回看護師国家試験）による
  uncertainty: 3点の分担：推奨される測定手順と条件による値の動き（カフの選択、測定前の条件、体位）は SRC-7428 の本文（カフ選択の要点の表、体位と血圧の表、座位測定の手順の表）で確認した。推奨体位と通常の体位での値の差は SRC-7429（eClinicalMedicine 2023 年。診察台での測定が椅子での測定より収縮期7.0mmHg・拡張期4.5mmHg高く、いずれも統計学的に有意。対象150人）による。カフの装着部位と心臓を同じ高さにすることは SRC-7430（第112回看護師国家試験 午後 問題17。上腕動脈で行う聴診法による血圧測定で、カフの装着部位と心臓が同じ高さになるようにすることが正答）の正答の内容によるもので、問題文・選択肢の文は写していない。同回の採点除外等の取扱いをした問題は午後35問・午後95問であり、午後17問は対象に含まれないことを、厚生労働省の合格発表に基づく整理で確認した。数値は3点のうち主出典と研究で一致する範囲だけを書き、国試の数値（成人のカフ幅の目安など）は主張に含めていない。高血圧の診断基準と治療は医学カード（HT 区分）が担い、本カードは測定の正確さに限る。
  curriculum:
    kokushi: 看護師国試R5 基礎看護学 大項目3 看護における基本技術
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NA-011
  domain: NA
  subdomain: 口腔ケアと誤嚥の予防
  assertion:
    plain_statement_ja: 施設で暮らす高齢者の肺炎には、口腔内の細菌を含む唾液や分泌物が気道に入ることが関わるため、口腔内を清潔に保つケアが予防の関わりの一つになる。口腔ケアの効果をまとめた系統的レビュー（Cochrane、2022年更新）では、介護施設等の入所者を対象とする無作為化比較試験6件（6,244人）で、専門的な口腔ケアと通常の口腔ケアが比べられた。肺炎の発生そのものに差があるかは、証拠が十分でなく結論づけられなかった。一方、肺炎に関連する死亡については、24か月の追跡で専門的な口腔ケアの方が低い可能性を示す結果（リスク比0.43、95％信頼区間0.25〜0.76）が、確実性の低い証拠として2件（454人）の統合から得られている。口腔ケアは、口から食べているかどうかに関係なく行うものであり、食べていない人では唾液による口腔内の自浄作用が働きにくく細菌が増えやすいため、食事をしていない場面でも観察とケアを続ける。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7431
    source: Cao Y, Liu C, Lin J, Ng L, Needleman I, Walsh T, Li C. Oral care measures for preventing nursing home-acquired pneumonia. Cochrane Database of Systematic Reviews. 2022;(11):CD012416
    doi: '10.1002/14651858.CD012416.pub3'
    pmid: '36383760'
    pmcid: PMC9668328
    url: https://doi.org/10.1002/14651858.CD012416.pub3
    source_license: © 2022 The Cochrane Collaboration. Published by John Wiley & Sons, Ltd.（PMC 掲載版の表示）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7432（介護施設入所者への専門的口腔ケア介入の研究）および SRC-7433（第105回看護師国家試験）による
  uncertainty: 3点の分担：効果の主張は SRC-7431（Cochrane レビューの2022年更新版。2018年版の更新で、採用は無作為化比較試験6件・6,244人、全件バイアスリスクが高いと判定されている）の結果による。肺炎の発生率については差を示す証拠が不十分であり、本カードは「肺炎を予防できる」とは書かず、肺炎関連死亡についての確実性の低い結果だけを、その確実性とともに書いた。専門的な口腔ケアの内容（歯と歯肉のブラッシング、義歯の清掃、洗口、歯科受診の組み合わせ）も同レビューによる。口腔ケアで口腔内の汚れや細菌が減ることは SRC-7432（台湾の介護施設入所者を対象に、週1回の専門的口腔ケアの前後と対照を比べた準実験研究。歯垢・歯肉・舌苔の指標と口腔内細菌量の改善）で裏づけた。口腔ケアを経口摂取の有無に関係なく実施することは SRC-7433（第105回看護師国家試験 午前 問題19。口腔ケアは経口摂取の有無に関係なく実施することが正答）の正答の内容によるもので、問題文・選択肢の文は写していない。同回の採点除外等の取扱いは、採点対象からの除外が午前20問・午後41問・午後95問、複数の選択肢を正答とする取扱いが午前66問であり、午前19問は対象に含まれないことを、厚生労働省の公表資料に基づく整理で確認した。人工呼吸器関連肺炎の予防（人工呼吸中の患者の口腔ケア）は本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 基礎看護学 大項目4 日常生活援助技術
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-008
  domain: AD
  subdomain: ERAS における周術期看護
  assertion:
    plain_statement_ja: ERAS（術後回復強化プログラム）は、手術前から退院後までを通じ、根拠に基づく周術期ケアを多職種で束ねて行い、手術侵襲への反応を抑えて回復を早める取り組みである。看護師はその中心的な担い手で、術前には手術と術後の経過、痛みの管理、深呼吸や創部のケアについて情報提供と教育・カウンセリングを行い、期待される経過を患者と共有して不安の軽減を図ること、栄養状態や禁煙などの術前の状態を評価することが役割になる。術後の看護では、意識の状態や離床の可否など回復の状態を評価し、記録しながら、痛みと術後悪心・嘔吐への対応を土台に、早期離床と早期の経口摂取再開を促し、手術部位感染の兆候を観察する。退院に向けては、機能の回復状態を評価し、創部のケア、食事、運動、服薬、受診の目安を患者ごとに伝えて、退院後の自己管理につなげる。術前の絶食は、予定手術では清澄水は2時間前まで、軽い食事は6時間前までが目安とされる（胃排出の遅れがある場合や緊急手術ではこの限りでない）。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7438
    source: Achrekar MS. Enhanced recovery after surgery (ERAS) nursing programme. Asia Pac J Oncol Nurs. 2022;9(7):100041
    doi: 10.1016/j.apjon.2022.02.003
    pmid: "35620398"
    pmcid: PMC9126774
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9126774/
    source_license: CC BY-NC-ND 4.0（PMC の論文ページの表示）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7439（がん手術の ERAS における看護師の役割。術前評価と教育、術後の痛みの管理・早期離床・早期経口摂取・悪心嘔吐への対応を本文で確認）および SRC-7440（ERAS Society の大腸手術の周術期ケア推奨。プログラム全体の枠組みの裏づけ）による
  uncertainty: 出典内の位置：主出典は PMC 全文で確認した。看護師が教育・周術期ケア・術後評価の担い手として中心に置かれることは本文の冒頭部、術前の情報提供・教育・カウンセリングと栄養評価は Pre-admission phase の節、術後の回復状態の評価・記録、早期離床と早期摂取の促進、痛みと悪心嘔吐への対応、手術部位感染の観察は Post-operative phase の節、退院の準備状態の評価と退院後の自己管理への橋渡しは Discharge phase の節による。絶食の目安（清澄水2時間前、軽い食事6時間前）は Pre-operative phase の節の記載で、裏づけ SRC-7439 の本文（従来の前夜からの絶食との対比）とも一致する。ERAS の効果そのもの（合併症や在院期間の短縮）は本カードの主張に含めず、看護の役割と術後評価の枠組みに限った。個別の手術術式ごとのプロトコルの違いは扱わない。
  curriculum:
    kokushi: 看護師国試R5 成人看護学 大項目5 周術期にある患者と家族の看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-009
  domain: AD
  subdomain: 糖尿病のある人への療養指導
  assertion:
    plain_statement_ja: 糖尿病のある人への療養指導は、食事療法・運動療法・服薬を患者の生活に合わせて無理なく続けられるよう、自己管理を支えることが中心になる。糖尿病診療ガイドライン2024（日本糖尿病学会）は、食事療法、運動療法、血糖降下薬による治療を章立てし、糖尿病性足病変については集学的フットケアを臨床課題（CQ）として扱い、低血糖への対応を急性代謝失調の章に置いている。看護師は、食事と運動と服薬の実行状況と困りごとを一緒に振り返って継続を支えること、足については傷や胼胝、変形、乾燥の有無を自分で観察する習慣と、合わない靴を避けることなどを指導すること、低血糖については、冷汗、動悸、手の震え、強い空腹感などの症状が現れること、進むと意識が低下すること、症状を感じたら速やかに糖分を摂って医療者へ連絡することを、あらかじめ伝えておくことが役割になる。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5940
    source: 日本糖尿病学会 編. 糖尿病診療ガイドライン2024. 南江堂. 2024
    doi: 10.15106/9784524204250
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7445（糖尿病治療ガイド2024。糖尿病自己管理支援、食事療法、運動療法、薬物療法、低血糖とシックデイ、フットケアの症例を含む構成を目次で確認）および SRC-961（IWGDF 2023 update。糖尿病のある人の足潰瘍の予防に関する国際ガイドライン）による
  uncertainty: 出典内の位置と確認の範囲：主出典の章立て（3章 食事療法、4章 運動療法、5章 血糖降下薬による治療、11章 糖尿病性足病変の CQ11-2 集学的フットケア、20章の Q20-4 低血糖への対応）は、出版社の公開する目次で確認した。同学会は同ガイドラインを全編無償で一般公開していると日本医学会の分科会活動報告に明記されているが、本パートでは公開版の本文そのものの逐条照合は完了していないため、主張は療養指導の枠組みと看護師の役割に限り、血糖の目標値、低血糖と判断する血糖値、運動量の目安などの数値は書いていない（§(d)）。低血糖の症状の並びは糖尿病治療ガイド2024の第8章「低血糖およびシックデイ」の構成（症状、誘因、対応、再発予防）に沿う一般的な記述である。個別の薬剤名は本カードでは扱わないため、薬剤ごとの国内の承認・保険適用の個別確認は行っていない。血糖管理そのもの（病態・診断・薬物治療）は医学カード（DM 区分、data/facts/DM.yaml に DM-001 以下の実在を確認）が担う。
  curriculum:
    kokushi: 看護師国試R5 成人看護学 大項目13 栄養代謝機能障害のある患者の看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-010
  domain: AD
  subdomain: 敗血症の早期発見と観察
  assertion:
    plain_statement_ja: 敗血症は、感染症に対する生体反応が調節不能な状態となり、重篤な臓器障害が引き起こされる状態であり、発症後の早い時間の発見と対応が転帰を左右する。感染が疑われる患者の観察では、意識の変化、呼吸の変化、血圧の低下に早く気づくことが要点になる。qSOFA は、意識（グラスゴー・コーマ・スケール15未満）、呼吸数（1分間に22回以上）、収縮期血圧（100 mmHg以下）の3項目からなり、2項目以上が当てはまれば敗血症の可能性を考える目安になるが、感度が十分でないため、Surviving Sepsis Campaign の国際ガイドライン2021は、qSOFA を SIRS、NEWS、MEWS と比べて単独のスクリーニング手段として使わないよう勧め、複数の見方を組み合わせたスクリーニングの仕組みを持つことを勧めている。看護師は、バイタルサインと意識の変化を継続して観察し、変化に気づいたら速やかに医師へ報告して、血液培養や乳酸の測定、抗菌薬の投与開始などの初期対応へ遅れなくつなぐ役割を担う。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7441
    source: 'Evans L, Rhodes A, Alhazzani W, et al. Surviving sepsis campaign: international guidelines for management of sepsis and septic shock 2021. Intensive Care Med. 2021;47(11):1181-1247'
    doi: 10.1007/s00134-021-06506-y
    pmid: "34599691"
    pmcid: PMC8486643
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8486643/
    source_license: © 2021 European Society of Intensive Care Medicine and the Society of Critical Care Medicine（PMC の表示）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7442（日本版敗血症診療ガイドライン2024。一般病棟・救急外来での早期発見の臨床課題 CQ1-3 と初期治療ケアバンドルを本文の公表部分で確認）による
  uncertainty: 出典内の位置：主出典は PMC 全文（PMCID：PMC8486643）で確認した。スクリーニングの推奨1（スクリーニングを含む質改善の仕組みを持つこと）と推奨2（qSOFA を単独のスクリーニング手段として使わないこと）、qSOFA の3項目と各項目の目安は Screening and early treatment の節による。敗血症の定義の文は日本版敗血症診療ガイドライン2024（SRC-7442）の CQ1-1 の示す Sepsis-3 に基づく定義に沿い、同ガイドラインでは感染症もしくはその疑いに加えて SOFA スコアの合計2点以上の急上昇で診断する枠組みが示される。初期対応の並び（血液培養2セット、抗菌薬、初期輸液など）は同ガイドラインの初期治療ケアバンドルの構成によるもので、個別の抗菌薬の薬剤名は扱わないため、薬剤ごとの国内の承認・保険適用の個別確認は行っていない。敗血症の診断と治療方針そのものは医学カード（IG 区分など）が担い、本カードは観察と早期発見、初期対応へのつなぎに限る。なお sources.yaml には Surviving Sepsis Campaign の 2026 年版ガイドラインが SRC-2187 として登録済みであるが、本パートでは 2021 年版の PMC 全文で照合したため主出典は 2021 年版とし、2026 年版への差し替えは登録側の判断に委ねる（§(d)）。
  curriculum:
    kokushi: 看護師国試R5 成人看護学 大項目3 急性期にある患者と家族の看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-011
  domain: AD
  subdomain: 熱中症の応急対応と重症化の見分け
  assertion:
    plain_statement_ja: 熱中症が疑われる人への応急対応は、涼しい場所へ移して衣服をゆるめ、意識がある場合は水分と塩分を補給しながら、首、腋の下、足の付け根など太い血管の通る部位を冷やして体温を下げることが基本になる。観察では、意識の状態と体温が重症化の見分けの要点になる。日本救急医学会の熱中症診療ガイドライン2024は、従来の重症度分類に最重症の IV 度を加え、深部体温が40.0℃以上で意識障害が重い（グラスゴー・コーマ・スケール8以下）状態を IV 度とし、表面体温が40.0℃以上（または皮膚に明らかな熱感がある）で意識障害がある場合は深部体温を測らなくても IV 度の疑いとして扱う qIV 度の考え方を示した。qIV 度や IV 度が疑われる場合は、身体を積極的に冷やす処置（Active Cooling）を含めた集学的治療を早急に行える施設への搬送につなげる。応答が鈍い、けいれんがある、水分が自分で摂れないなどの場合は、現場での様子見にとどめず救急搬送の目安とする。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7443
    source: 環境省. 熱中症環境保健マニュアル ～総論～（2025年7月版）. 環境省熱中症予防情報サイト掲載
    doi: null
    pmid: null
    pmcid: null
    url: https://www.wbgt.env.go.jp/heatillness_manual_ov.php
    source_license: 政府標準利用規約（環境省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7444（熱中症環境保健マニュアル 2022。応急対応の章立ては主出典と同じ環境省の資料であり、版の経緯の確認に用いた）および SRC-4116（熱中症診療ガイドライン2024。IV 度・qIV 度の定義と Active Cooling の位置づけ）による
  uncertainty: 出典内の位置と版の確認：環境省マニュアルの現行の完全版は「熱中症環境保健マニュアル 2022」（2022年3月改訂、第9版）で、現在改訂作業中であり、改訂した総論部分のみが「熱中症環境保健マニュアル ～総論～（2025年7月版）」として先行公開されている（環境省熱中症予防情報サイトで確認）。2025年7月版の総論には「熱中症になったときの応急処置」の章が含まれる。本カードの応急対応の枠組みはこの総論と 2022 年版の「熱中症になったときには」の章立てに沿うが、個別の手順の逐条照合は登録側で PDF 本文と突き合わせること（§(d)）。IV 度（深部体温40.0℃以上かつグラスゴー・コーマ・スケール8以下）と qIV 度（表面体温40.0℃以上または皮膚の明らかな熱感、かつ意識障害）の定義、Active Cooling を含めた集学的治療を早急に行うことは、熱中症診療ガイドライン2024の作成経緯を述べた総説（保健医療科学 2025;74(2):112-118、国立保健医療科学院の機関誌）で本文確認した。旧分類（2015年版の I〜III 度）だけでは最重症群が III 度に埋もれるため 2024 年版で IV 度が新設された、という経緯も同総説による。薬剤名は本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 成人看護学 大項目4 救急看護、クリティカルケア
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-012
  domain: AD
  subdomain: COPD のある人への療養指導
  assertion:
    plain_statement_ja: COPD のある人への療養指導は、吸入薬を正しく使えているかの確認、増悪のサインへの気づきと早めの対応、禁煙の支援を柱とする。日本呼吸器学会のガイドライン第6版（2022）は、安定期の非薬物療法として禁煙、感染予防、呼吸リハビリテーション、セルフマネジメント教育、栄養管理などを挙げ、第6版で薬物療法に「吸入指導」の項目を新たに加えて、吸入デバイスの特性に応じた指導の重要性を示した。看護師は、患者が実際に吸入する様子を見て手技の誤りに気づき、デバイスに合った吸い方を繰り返し確認することが役割になる。増悪については、息切れの悪化、咳や痰の増加などの変化がサインになるため、変化に気づいたら早めに受診することや、あらかじめ決めた行動計画（アクションプラン）に沿って対応することを指導する。禁煙は COPD の進行を遅らせるため、喫煙を続ける人には禁煙の意思を確認しながら支援を続ける。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-372
    source: 日本呼吸器学会 COPD ガイドライン第6版作成委員会. COPD（慢性閉塞性肺疾患）診断と治療のためのガイドライン 第6版 2022（学会サイト掲載 PDF：巻頭ガイドラインサマリー）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: CC の表示なし（学会の著作物）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-4028（禁煙治療のための標準手順書 第7版。禁煙支援の進め方の裏づけ）による
  uncertainty: 出典内の位置：主出典の巻頭ガイドラインサマリーの本文で確認した。非薬物療法の並び（禁煙、感染予防、呼吸リハビリテーション、セルフマネジメント教育、栄養管理、酸素療法、換気補助療法）と、増悪の予防とアクションプランによる早期治療で重症化を防ぐこと、禁煙が疾患の進行を遅らせることはサマリーの「COPD の代表的特徴」の項による。吸入指導の項目が第6版で新たに加えられたこと（吸入デバイスの特性、吸入指導の重要性、2020年に吸入薬指導加算の算定が可能になったこと）は「第6版 改訂のポイント」の項による。サマリーの範囲を超える本文（吸入デバイスごとの具体的な手技の手順）は本カードでは扱わない。吸入薬の薬効群（長時間作用性抗コリン薬、長時間作用性β2刺激薬、吸入ステロイド薬）はガイドラインサマリーに現れるが、個別製剤の国内の承認・保険適用は本カードでは確認していない。呼吸リハビリテーションそのものは既存カード RO-010 と RX-020（いずれも data/facts/ で実在を確認）が担い、病態・薬物治療は医学カード（RO 区分）が担うため、本カードは療養指導に限る。
  curriculum:
    kokushi: 看護師国試R5 成人看護学 大項目10 呼吸機能障害のある患者の看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-013
  domain: AD
  subdomain: がん疼痛のある患者の観察と緩和
  assertion:
    plain_statement_ja: がん疼痛のある患者の観察は、痛みそのものの評価を繰り返し行い、薬物療法の効果と有害作用、生活への影響と合わせてみることが基本である。痛みの評価では、部位、性状（どのような痛みか）、強さ、経過とパターン（持続する痛みか、急に強くなる突出痛があるか）、強くなる要因と和らぐ要因、睡眠や食事、日常生活動作への影響を患者本人から聴き取る。強さは、痛みがない状態を0、考えられる中で最悪の痛みを10とする数値評価スケール（NRS）など、患者が答えられる尺度で記録し、鎮痛薬の投与前後で同じ尺度で比べる。オピオイド鎮痛薬が使われている患者では、便秘、悪心、眠気を継続して観察する。便秘はオピオイドの開始と同時に下剤の定期使用で予防するのが原則であり、排便の有無は日単位で確かめる。レスキュー薬（臨時の速放製剤）を使った後は、効果が最大になる頃に鎮痛の効果と眠気・悪心の有無を確認し、使用した回数と効果を記録して、定時薬の調整を医師と検討する材料にする。痛みが和らがない、突出痛が増える、有害作用で生活が妨げられる場合は、その内容を具体的に医師へ報告する。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7450
    source: 日本緩和医療学会 ガイドライン統括委員会 編. がん疼痛の薬物療法に関するガイドライン 2020年版. 金原出版. 2020（ISBN 978-4-307-10202-5）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: ライセンス表示を確認できず（学会の著作物）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7451（厚生労働省 医療用麻薬適正使用ガイダンス 令和6年。レスキュー薬投与後の効果と副作用の確認の時期、便秘は日単位で評価すること、オピオイドによる便秘への下剤の定期使用）による
  uncertainty: 版の確認：日本緩和医療学会のがん疼痛の薬物療法に関するガイドラインは2020年版（2020年7月20日発行、金原出版、ISBN 978-4-307-10202-5）が現行であり、学会のガイドライン一覧でも同版が掲載されていることを出版社ページと学会の公表情報で確認した。出典内の位置：痛みの強さの評価尺度（NRSは0を痛みなし、10を考えられる中で最悪の痛みとする11段階）は同ガイドライン2020年版の痛みの評価の節による。オピオイドによる便秘に対して開始と同時または開始後に下剤を定期投与する推奨は同ガイドラインの有害作用に関する臨床疑問による。レスキュー薬は投与後30分から1時間で効果が最大になるため内服1時間後に鎮痛効果と副作用（眠気、悪心）を確認すること、便秘の有無は日単位で評価することは、厚生労働省「医療用麻薬適正使用ガイダンス 令和6年」（SRC-7451）の本文で確認した。薬剤名の扱い：本カードでは個別の薬剤名は挙げず、オピオイド鎮痛薬という薬効群の範囲で述べた。がん疼痛に用いるオピオイド鎮痛薬は国内で承認された製剤が適応（がん疼痛）を持ち保険適用されているが、製剤ごとの適応・用法は添付文書で確認すること（本カードの主張は個別製剤の承認内容には踏み込まない）。非薬物療法（放射線療法、神経ブロック等）と、痛みの機序・分類の詳細は本カードでは扱わない。終末期の意思決定支援（ACP）は HC-003（data/facts/HC.yaml に実在を確認）が担い、本カードは痛みの評価と観察に限る。
  curriculum:
    kokushi: 看護師国試R5 成人看護学 大項目9 終末期にある患者および緩和ケアを必要とする患者と家族への看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-014
  domain: AD
  subdomain: 脳卒中の急性期の観察
  assertion:
    plain_statement_ja: 脳卒中の急性期の観察では、意識と神経症状を同じ方法で繰り返し評価し、発症前や治療前の状態と比べて変化を早期に捉えることが中心になる。観察する項目は、意識の水準、瞳孔と対光反射、顔面と四肢の動き（麻痺の有無と程度）、感覚、言葉の理解と発話・構音、視線と視野の異常であり、あわせて血圧、脈拍、呼吸、体温などのバイタルサインを経時的に記録する。急性期の治療の適応は発症からの時間で決まるため、症状が始まった時刻、最後に普段どおりであったことを確認できた時刻（最終健常確認時刻）、異常を発見した時刻を分けて記録し、医師へ伝える。新しい麻痺の出現や悪化、意識の低下、激しい頭痛や嘔吐は、頭蓋内の出血や病変の拡大などを疑う変化として、原因の判断を待たずに直ちに医師へ報告する。報告では、変化した項目、変化に気づいた時刻、それまでの経過を具体的に伝える。嚥下の評価が済むまでは経口摂取の開始を急がず、誤嚥の予防に配慮する。
    condition:
      region: 日本
      対象: 看護師の学生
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
  uncertainty: 版の確認：脳卒中治療ガイドラインは「2021〔改訂2025〕」（第3版、2025年、協和企画、ISBN 978-4-87794-241-0）が現行であり、出典マスター SRC-4431 の書誌と一致することを sources.yaml で確認した。改訂2025は改訂2023に2022年1月から2023年12月発表の文献を追加したものであることは、同学会誌系の解説論文（日大医誌 2026;85(1):11-18）で確認した。本カードの主張は急性期の観察項目と報告の枠組みに限り、ガイドライン書籍本文の該当章の直接照合は本パートでは行っていないため、登録側で本文照合のうえ取り込むこと（§(d) 参照）。脳卒中の病型、診断、血栓溶解療法や血栓回収療法などの治療そのものは医学カード（ST 区分、data/facts/ST.yaml に ST-001〜の実在を確認）が担う。神経学的評価尺度の個別の採点方法（項目文・配点）は本カードでは写していない。観察の間隔は患者の状態と医師の指示によるため、本カードでは数値を書いていない。
  curriculum:
    kokushi: 看護師国試R5 成人看護学 大項目17 脳・神経機能障害のある患者の看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-015
  domain: AD
  subdomain: 排尿自立に向けた支援
  assertion:
    plain_statement_ja: 排尿自立に向けた支援は、尿道カテーテルを留置している患者などを対象に、多職種の排尿ケアチームが包括的な排尿ケアを行う枠組みで進める。排尿ケアチームは、下部尿路機能障害の診療経験のある医師、下部尿路機能障害の看護の経験を持ち所定の研修を修了した専任の看護師、リハビリテーションの経験のある理学療法士または作業療法士で構成される。支援の進め方は、対象患者の抽出（スクリーニング）、排尿日誌と残尿測定による下部尿路機能の評価、評価に基づく包括的排尿ケアの計画の作成と実施、効果の再評価である。残尿は超音波による測定などで排尿後に確かめ、残尿の程度に応じて排尿誘導のタイミングや間欠導尿の導入を検討する。間欠導尿が必要な患者には、清潔操作とカテーテルの扱い、導尿の間隔と記録の付け方を、退院後も自分で続けられるよう指導する。入院中に始めた支援は、外来の排尿自立指導へつないで継続できる枠組みがある。看護師はチームの中心として、排尿日誌と残尿の記録を続け、カテーテルの抜去に向けた評価と、患者が自立した排尿を獲得する過程の支援を担う。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6101
    source: 厚生労働省. 診療報酬の算定方法（平成20年3月5日 厚生労働省告示第59号、現行版）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（告示。著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-7452（日本泌尿器科学会 編 男性下部尿路症状・前立腺肥大症診療ガイドラインの2020年修正・追加。排尿自立支援加算と外来排尿自立指導料の位置づけ、残尿測定検査の方法）による
  uncertainty: 出典内の位置：排尿自立支援加算（区分 A251）と外来排尿自立指導料（区分 B005-9）は診療報酬の算定方法（SRC-6101）の告示に定められ、2020年4月に新設された。排尿ケアチームの構成（診療経験のある医師、看護経験3年以上で所定の研修を修了した専任の常勤看護師、専任の常勤理学療法士または作業療法士）と、チームがスクリーニングと下部尿路機能評価（排尿日誌、残尿測定）のためのマニュアルを作成し院内研修を行うことは、基本診療料の施設基準等の告示に基づく厚生労働省の改定資料（令和2年度診療報酬改定）の本文で確認した。残尿測定は超音波またはカテーテルを用いて行うことは SRC-7452 の2020年修正・追加の公表 PDF（CQ19）で確認した。点数（200点）や算定回数の限度（週1回、通算12回まで）は改定で変わり得るため、本カードの主張には含めていない。残尿量の具体的な数値基準（何mL以上で間欠導尿を導入するか）は患者の状態と医師の判断によるため書いていない。下部尿路症状の診断と薬物療法は医学カードと泌尿器科の診療ガイドラインを参照すること。本カードに個別の薬剤名は含まれない。
  curriculum:
    kokushi: 看護師国試R5 成人看護学 大項目20 排尿機能障害のある患者の看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-016
  domain: AD
  subdomain: 大腿骨近位部骨折の術後の看護と再骨折の予防
  assertion:
    plain_statement_ja: 大腿骨近位部骨折の術後の看護では、早期離床の支援と、再骨折（二次骨折）の予防を並行して進める。術後は、手術の固定性が良好であれば早期の荷重と離床が可能であり、看護師は痛みの程度を観察しながら、ベッド上での運動から歩行練習へ進む過程を理学療法士らと連携して支え、離床が進まない理由（痛み、血圧の変動、貧血、せん妄など）を評価して医師へつなぐ。大腿骨頚部・転子部骨折を生じた患者は二次骨折のリスクが高く、対側の大腿骨近位部骨折の半数は初回骨折から1年以内に生じていたとされるため、予防の介入は初回骨折後できるだけ早期に始める。予防の柱は、骨粗鬆症治療の継続、運動療法、栄養管理、転倒予防であり、多職種で患者の特定、二次骨折リスクの評価、治療、転倒予防、フォローアップを行う骨折リエゾンサービス（FLS）の枠組みが示されている。看護師は、退院後の生活を見据え、骨粗鬆症治療薬を続けることの意味と服薬の続け方、住環境の転倒要因の見直しと歩行・運動の継続を患者と家族へ指導し、外来や地域の支援へつなぐ。
    condition:
      region: 日本
      対象: 看護師の学生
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
    corroboration: SRC-1831（骨粗鬆症の予防と治療ガイドライン2025年版。骨粗鬆症治療の継続の裏づけ）による。術後リハビリテーションの詳細は既存カード MS-001、二次骨折予防の枠組みは MS-004（いずれも SRC-5921 を主出典とし、data/facts/MS.yaml に実在を確認）による
  uncertainty: 版の確認：大腿骨頚部/転子部骨折診療ガイドラインは2021年改訂第3版が現行であり、新しい版は確認できなかった。骨粗鬆症の予防と治療ガイドラインは2025年版が現行であり、出典マスター SRC-1831 の書誌（2025年版、ライフサイエンス出版）と一致することを sources.yaml で確認した。出典内の位置：早期荷重の可否は同ガイドライン第6章・第7章の解説、二次骨折予防は第10章 Clinical Question 13（推奨度1、合意率100％、エビデンスの強さA。対側の大腿骨近位部骨折の50％は初回骨折から1年以内）と同章の骨折リエゾンサービス（FLS）の解説による。これらの内容は既存カード MS-001・MS-004 が Minds 掲載のガイドライン本文 PDF で確認済みの記載であり、本カードはその看護への置き換え（観察、離床支援、退院指導）に限った。薬剤名の扱い：本カードでは個別の骨粗鬆症治療薬の名称は挙げていない。骨粗鬆症の薬物治療の開始基準と薬剤の選択は医学カード BD-001〜（data/facts/BD.yaml に実在を確認）が担う。国内の承認・保険適用については、骨粗鬆症治療薬はいずれも国内承認薬の中からガイドラインに基づき選択されるものであり、個別製剤の適応は添付文書で確認すること。骨折の診断と手術方法は医学カードを参照する。術後の合併症（深部静脈血栓症、感染など）の観察の細目は本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 成人看護学 大項目19 運動機能障害のある患者の看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AG-008
  domain: AG
  subdomain: 高齢者と高齢社会の捉え方
  assertion:
    plain_statement_ja: 高齢者は制度や統計で一律に定義される語ではなく、文脈や制度ごとに対象が異なるが、高齢者虐待防止法など多くの制度では65歳以上の者を指し、高齢化率は総人口に占める65歳以上人口の割合で示される。令和8年版高齢社会白書では、令和7年10月1日現在の総人口は1億2,322万人、65歳以上人口は3,622万人で高齢化率は29.4パーセントであり、75歳以上人口（2,127万人、17.3パーセント）が65歳から74歳までの人口（1,495万人、12.1パーセント）を上回っている。将来推計では、65歳以上人口は令和25年に3,953万人でピークを迎えた後に減少に転じる一方で高齢化率は上昇を続け、令和52（2070）年には38.7パーセントに達し、国民の2.6人に1人が65歳以上になると推計されている。高齢社会対策基本法は、高齢社会対策の基本理念として、生涯にわたる就業その他の多様な社会的活動への参加機会が確保される公正で活力ある社会、生涯にわたって社会を構成する重要な一員として尊重され地域社会が自立と連帯の精神に立脚して形成される社会、生涯にわたって健やかで充実した生活を営むことができる豊かな社会の構築を掲げ、政府に高齢社会対策の大綱の策定と、毎年の国会への年次報告（高齢社会白書）を求めている。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7460
    source: 高齢社会対策基本法（平成7年法律第129号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-7461、SRC-5410
  uncertainty: 出典内の位置：基本法の目的は第1条、基本理念の3つの社会は第2条、施策の大綱は第6条、年次報告は第8条で、e-Gov 法令検索の現行条文で確認した。数値は令和8年版高齢社会白書（SRC-7461）第1章第1節による（令和7年10月1日現在、総務省人口推計に基づく確定値。将来推計は国立社会保障・人口問題研究所の令和5年推計、出生中位・死亡中位仮定）。高齢者に一律の定義がないことと制度ごとの対象の違いは同白書のコラム「高齢者とは」の記載による。本カードの内容は定義と現状の一覧そのものになる範囲であるため、出題基準（SRC-5410）の老年看護学大項目1の項目一覧も裏づけに数えた。65歳以上という年齢は高齢者の医療の確保に関する法律の後期高齢者（75歳以上）など制度ごとに異なる区分がある点に注意する。
  curriculum:
    kokushi: 看護師国試R5 老年看護学 大項目1 高齢者の理解の基本となる概念
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AG-009
  domain: AG
  subdomain: 高齢者の低栄養の評価と予防
  assertion:
    plain_statement_ja: 高齢者の低栄養は、体重と食事量の変化を継続して観察することから捉える。厚生労働省の介護予防マニュアル（栄養改善）は、事前アセスメントで体重の変化量と減少・増加が続いているか、1日の食事回数と主菜・副菜・乳製品などの摂取、水分摂取量、買い物や食事の準備の不自由さ、食欲や食事への意欲を把握するとし、基本チェックリストの栄養関連2項目に該当する者を低栄養状態にある二次予防の対象として位置づけている。簡易栄養状態評価（MNA-SF）は、過去3か月の食事量の減少、体重減少、移動能力、急性疾患や精神的ストレス、神経精神的問題、BMI（またはふくらはぎ周囲長）の6項目を合計14点で評価するスクリーニングで、改訂版の判定では12から14点が栄養状態良好、8から11点が低栄養のおそれ、0から7点が低栄養とされる。看護師は、体重測定と食事量の観察を続け、スクリーニングでおそれ以上に当たれば、管理栄養士を含む多職種や介護予防・食支援のサービスへつなぐ。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7462
    source: 厚生労働省. 介護予防マニュアル 第4章 栄養改善マニュアル（介護予防マニュアル掲載資料）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/topics/2009/05/dl/tp0501-1_05.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7463、SRC-7464、SRC-7465
  uncertainty: "3点の分担：公的資料は SRC-7462（介護予防マニュアル第4章。対象者の選定は基本チェックリストの栄養関連項目、事前アセスメントの把握項目は体重・食事の内容・食事の準備・食事の状況の節）。MNA-SF の6項目と14点満点、11点以下を正常としない感度の高さは開発論文 SRC-7463（Rubenstein ら 2001。MNA-SF と完全版 MNA の相関 r=0.945、11点以上を正常としたとき感度97.9パーセント）による。12から14点・8から11点・0から7点という改訂版の3区分は SRC-7464（J Clin Med 2021、CC BY。MNA-SF と MUST の比較研究で改訂版の区分を採用）で確認した。国試の裏づけ：看護師国家試験第103回午後第54問は高齢者の蛋白質・エネルギー低栄養状態（PEM）を問う問題であり、低栄養の評価という本カードの主題と対応する。問題文・選択肢は写していない。採点除外の確認状況は (d) 未解決事項に記した。フレイルそのものは AG-001、総合機能評価は AG-005 が担い、本カードは栄養の評価と食支援へのつなぎに限る。具体的な栄養補給量や疾患別の食事療法は扱わない。"
  curriculum:
    kokushi: 看護師国試R5 老年看護学 大項目3 高齢者の健康
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AG-010
  domain: AG
  subdomain: 介護する家族への支援
  assertion:
    plain_statement_ja: 高齢者を介護する家族への支援は、介護される本人のケアと並んで、家族自身を支援の対象として捉えることから始まる。厚生労働省の家族介護者支援マニュアルは、市町村と地域包括支援センターによる支援の手引きとして、家族介護者の介護負担や心身の状態、生活への影響を把握し、相談・助言、介護者の集いなどの場、介護サービスの利用調整へつなぐ進め方を示している。介護負担の軽減には、短期入所生活介護や短期入所療養介護などの短期入所（レスパイトとして使われる）、通所介護や訪問系サービスの組み合わせが介護保険の枠組みにあり、看護師は家族の疲労や睡眠、体調の変化にも目を向け、担当の介護支援専門員や地域包括支援センターへ早めにつなぐ。認知症の人を介護する家族については、認知症施策推進大綱と認知症施策推進基本計画も、介護者の負担軽減と相談・支援の充実を施策に掲げている。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7466
    source: 厚生労働省. 市町村・地域包括支援センターによる家族介護者支援マニュアル. 平成30年3月
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5832、SRC-6689、SRC-5803
  uncertainty: 出典内の位置と分担：家族介護者支援マニュアル（SRC-7466、平成30年3月、厚生労働省）は市町村・地域包括支援センターによる家族介護者支援の手引きであり、その後の介護保険最新情報でも同マニュアルに基づく家族介護者支援の実施が市町村・地域包括支援センターへ示されていることを確認した。短期入所生活介護・短期入所療養介護・通所介護などのサービス区分そのものは介護保険法（SRC-5803）第8条による。認知症の介護者支援の施策上の位置づけは認知症施策推進大綱（SRC-6689、令和元年6月18日）と、その後継の枠組みである認知症施策推進基本計画（SRC-5832、令和6年12月3日閣議決定）による。介護負担の測定尺度（Zarit 介護負担尺度など）の点数や解釈は本カードでは扱わない。個別の家族の介護休業などの労働制度は扱わない。
  curriculum:
    kokushi: 看護師国試R5 老年看護学 大項目8 治療・介護を必要とする高齢者の家族の看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AG-011
  domain: AG
  subdomain: 高齢者虐待の防止と早期発見
  assertion:
    plain_statement_ja: 高齢者虐待の防止、高齢者の養護者に対する支援等に関する法律で、高齢者は65歳以上の者、養護者は高齢者を現に養護する者（養介護施設従事者等を除く）と定義される。養護者による高齢者虐待は、身体に外傷が生じ又は生じるおそれのある暴行、衰弱させるような著しい減食や長時間の放置などの養護を著しく怠る行為、著しい暴言や拒絶的な対応など著しい心理的外傷を与える言動、わいせつな行為、財産を不当に処分するなど不当に財産上の利益を得る行為に当たるものと定められ、一般に身体的虐待、介護・世話の放棄・放任、心理的虐待、性的虐待、経済的虐待の5類型で整理される。養護者による虐待を受けたと思われる高齢者を発見した者は、その生命や身体に重大な危険が生じている場合は速やかに市町村へ通報しなければならず、それ以外の場合も速やかに通報するよう努める。通報を受けた市町村は安全の確認と事実の確認を行い、必要に応じて老人福祉法の措置や立入調査を行い、あわせて養護者の負担軽減のための相談、指導、助言などの養護者支援を行う枠組みになっている。病院や保健所など高齢者の福祉に業務上関係のある団体と、医師、保健師などの職務上関係のある者は、虐待を発見しやすい立場にあることを自覚し早期発見に努めるものとされる。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7467
    source: 高齢者虐待の防止、高齢者の養護者に対する支援等に関する法律（平成17年法律第124号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：目的は第1条、定義（高齢者65歳以上、養護者、養護者による高齢者虐待の行為類型）は第2条第1項・第2項・第4項、早期発見の努力は第5条、市町村による相談・指導・助言は第6条、通報は第7条（生命・身体への重大な危険がある場合は通報義務、それ以外は努力義務）、通報を受けた場合の市町村の措置は第9条、立入調査は第11条、養護者の支援（負担軽減のための相談・指導・助言その他必要な措置、緊急時の短期養護を含む）は第14条で、e-Gov 法令検索の現行条文の構成と厚生労働省資料に収載された条文で確認した。5類型の呼び名（身体的虐待など）は条文の文言そのものではなく、行政資料で共通する整理である。養介護施設従事者等による虐待（第2条第5項・第6項と、その通報を定める規定）は本カードでは扱わず、養護者による虐待に限った。児童虐待（児童虐待の防止等に関する法律）は CD-006 が担い、対象と根拠法が異なる。
  curriculum:
    kokushi: 看護師国試R5 老年看護学 大項目4 老年看護の基本
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CD-008
  domain: CD
  subdomain: 子どもの成長・発達の評価
  assertion:
    plain_statement_ja: 子どもの身体発育の評価には、こども家庭庁の令和5年乳幼児身体発育調査に基づく身体発育値と発育曲線を用いる。この調査では、体重・身長・頭囲の値が男女別に、3、10、25、50、75、90、97パーセンタイルの形で示され、月齢ごとのパーセンタイル値をつないだものが発育曲線である。パーセンタイルは、計測値を小さいほうから数えて何％目に当たるかを示す表示で、50パーセンタイルが中央値である。出生時の体重の中央値は男子3.06kg、女子2.95kg、身長の中央値は男子49.4cm、女子48.8cmであった。発達の節目の目安として、同調査では、できると回答した割合が90％以上になる時期が、首のすわりは生後4〜5か月未満、ねがえりは生後6〜7か月未満、ひとりすわりは生後9〜10か月未満、はいはいは生後10〜11か月未満、つかまり立ちは生後11〜12か月未満、ひとり歩きは生後1年4〜5か月未満であり、一語以上の言葉を話す割合が90％以上になるのは生後1年6〜7か月未満であった。発達は身体（粗大運動・微細運動）、認知、社会・情緒、言語の領域に分けて見られ、標準化された発達スクリーニング・評価の道具を用いることで、遅れを早期に見つけて支援につなげることができる。看護師は、1回だけの計測値ではなく発育曲線上の位置と伸びの向きを追い、節目の獲得時期と併せて、遅れが疑われる場合に健康診査等の評価の場につなげる。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7472
    source: こども家庭庁. 令和5年乳幼児身体発育調査 調査結果の概要. 令和6年12月25日公表
    doi: null
    pmid: null
    pmcid: null
    url: https://www.cfa.go.jp/assets/contents/node/basic_page/field_ref_resources/b32105e4-fa26-42eb-97d0-2e5cbaef703a/25a6391e/20241225_policies_boshihoken_r5-nyuuyoujityousa_10.pdf
    source_license: 政府標準利用規約（こども家庭庁ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7473、SRC-7474
  uncertainty: 出典内の位置と裏づけの分担：身体発育値（パーセンタイル値）と発育曲線は結果の概要の表1〜表3と図1〜図8、パーセンタイルの定義は同調査の公表ページの「用語の解説」、運動機能の通過率（90％以上になる月齢）は表9と言語機能は表10による。数値は公的資料の本文で確認できる範囲に限った。発達の領域分け（身体・認知・社会情緒・言語）と、妥当で信頼できるスクリーニング・評価の道具が遅れの同定と早期の支援につながることは SRC-7473（Children 2024 の realist review、33の道具を評価）の本文で確認した。運動発達の順序の裏づけとして看護師国家試験を用いた：第112回看護師国家試験（令和5年2月12日実施）午前第7問は、運動機能の発達で3歳以降に獲得するものを問う必修問題で、正答は「けんけん（片足跳び）をする」であった（厚生労働省公表の問題・正答値表で確認）。同回の採点除外等の取扱いは午後第35問・第95問のみで、午前第7問は対象外であり、正答の訂正も公表されていない（正誤表は午後第26問の選択肢の表記に関するもののみ）。国試は主出典にせず裏づけの1点にとどめた。発育曲線から外れた場合の紹介基準のような判断の目安は、本カードの3点では本文で組めなかったため書いていない。
  curriculum:
    kokushi: 看護師国試R5 小児看護学 大項目2 子どもの成長・発達
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CD-009
  domain: CD
  subdomain: 検査・処置を受ける子どもへの準備支援
  assertion:
    plain_statement_ja: 検査や処置を受ける子どもへの準備支援（プレパレーション）は、処置の前に、子どもがこれから何が起こるかの見通しを持てるよう、年齢や発達段階に合わせた方法で伝える支援である。子どもの病院受診の準備に使うデジタルな情報介入を対象とした系統的レビュー（17研究、その多くが無作為化比較試験）では、行動科学の枠組みに基づいて子どもや保護者と共同で作られ、双方向性を持ち、自宅で事前に使う介入が、手術前の不安の軽減と関連していた。一方で、針を使う処置についての Cochrane レビュー（59試験、5550人）では、処置の最中に子どもの注意を処置以外のものに向けるディストラクションが、痛みと苦痛を減らすことを支持する結果が得られたのに対し、処置の内容を伝えるだけの準備・情報提供は単独では効果が確認されなかった（いずれもエビデンスの質は低い〜非常に低い）。このため看護師は、事前の説明と準備を、処置中の注意の向け先の工夫や対処の練習などと組み合わせて行い、説明だけで終えないようにする。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7475
    source: Demblon MC, Bicknell C, Aufegger L. Systematic review of the development and effectiveness of digital health information interventions, compared with usual care, in supporting patient preparation for paediatric hospital care, and the impact on their health outcomes. Front Health Serv. 2023;3:1103624
    doi: "10.3389/frhs.2023.1103624"
    pmid: "37089454"
    pmcid: PMC10117991
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10117991/
    source_license: CC BY 4.0（Crossref 登録）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7476、SRC-7477
  uncertainty: 出典内の位置と裏づけの分担：主出典（SRC-7475）は14歳以下の子どもと保護者の病院処置への準備に使うデジタル介入の系統的レビューで、収載17研究（無作為化比較試験16件と前後評価1件）の結果と結論（行動科学に基づき共同制作された介入が術前不安の軽減と関連）を PMC 全文で確認した。ディストラクションの効果と、準備・情報提供単独では効果が確認されなかったことは SRC-7476（Cochrane レビュー、針処置が対象で、対象年齢は2〜19歳）の抄録と平易な要約で確認した。エビデンスの質が低い〜非常に低いことは同レビューの著者結論のとおりであり、効果の大きさの数値は本カードでは書いていない。ディストラクションの定義の裏づけとして看護師国家試験を用いた：第113回看護師国家試験（令和6年2月11日実施）午前第56問は、子どもに医療処置を行う際のディストラクションを問う問題で、正答は「子どもの注意を処置ではなく他のものに向ける」であった（厚生労働省公表の問題・正答値表で確認）。同回の採点除外等の取扱いは午前第5問・第23問・第25問、午後第2問・第11問・第21問で、午前第56問は対象外であり、正答の訂正も公表されていない。国試は主出典にせず裏づけの1点にとどめた。チャイルド・ライフ専門職そのものの制度や業務は日本では位置づけが異なるため、本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 小児看護学 大項目5 検査や処置を受ける子どもと家族への看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CD-010
  domain: CD
  subdomain: 入院が子どもと家族に与える影響と支援
  assertion:
    plain_statement_ja: 子どもの入院は、子ども本人だけでなく家族全体に影響する。生後6〜8か月ころの乳児では、親などの特定の人が傍から離れたときに泣いたり後追いをしたりする分離不安がみられるようになり、入院による愛着対象との分離は子どもの不安のもとになる。入院中の子どもへの家族中心ケアの介入（家族中心ラウンド、保護者への情報提供や教育、ケアへの保護者の参加、保護者同士の支え合いなど）を対象とした系統的レビュー（16研究）では、多くの研究で、通常のケアと比べて保護者の心身の状態、知識、ケアへの参加が改善し、ストレスと不安が減ったとされた。付き添う家族への支援も必要であり、こども家庭庁の実態調査の中間整理では、医療機関への聞き取りから、付き添う家族の食事や睡眠の環境が課題であること、感染管理の観点から病児のきょうだいの面会を認めていない医療機関が多いこと、付き添う家族の休息の時間を確保したり困りごとを専門職の相談につないだりする工夫が報告された。看護師は、家族が子どものケアに参加できるように支えるとともに、付き添う家族の休息や食事、きょうだいとの面会の機会にも配慮する。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7478
    source: 'Hodgson CR, Mehra R, Franck LS. Child and Family Outcomes and Experiences Related to Family-Centered Care Interventions for Hospitalized Pediatric Patients: A Systematic Review. Children (Basel). 2024;11(8):949'
    doi: "10.3390/children11080949"
    pmid: "39201884"
    pmcid: PMC11353055
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11353055/
    source_license: CC BY 4.0（Crossref 登録および PMC 掲載本文の表示）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7479、SRC-7480
  uncertainty: 出典内の位置と裏づけの分担：家族中心ケアの介入の内容と保護者の転帰の改善は SRC-7478（2017年から2024年までの研究を対象とした系統的レビュー、16研究。研究の質は低い〜中等度が多く、子どもの転帰を比べた研究は少ないことは同レビューの結論のとおり）の PMC 全文で確認した。付き添う家族の食事・睡眠環境の課題、きょうだいの面会制限、家族への支援の工夫は SRC-7479（こども家庭庁の令和5年度調査研究事業の中間整理、令和6年1月30日公表。小児医療機関12機関への聞き取りのまとめ）によるもので、全国調査の確定値ではない。分離不安の裏づけとして看護師国家試験を用いた：第114回看護師国家試験（令和7年2月16日実施）午前第63問は、生後6〜8か月ころの乳児で特定の人が離れたときに泣いたり後追いをしたりする現象を問う問題で、正答は「分離不安」であった（厚生労働省公表の問題・正答値表で確認）。同回は採点除外等の取扱いをした問題はなく、正答の訂正も公表されていない。国試は主出典にせず裏づけの1点にとどめた。分離への反応の段階（抗議・絶望など）の理論は、本カードの3点では本文で組めなかったため書いていない。
  curriculum:
    kokushi: 看護師国試R5 小児看護学 大項目4 病気や診療・入院が子どもと家族に与える影響と看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CD-011
  domain: CD
  subdomain: 慢性疾患のある子どもと家族への医療費・生活の支援
  assertion:
    plain_statement_ja: 小児慢性特定疾病医療費助成は、児童福祉法に基づく制度である。同法で小児慢性特定疾病とは、児童または児童以外の満20歳に満たない者がかかっていることにより、長期にわたり療養を必要とし、生命に危険が及ぶおそれがあり、療養のために多額の費用を要するものとして、厚生労働大臣が社会保障審議会の意見を聴いて定める疾病をいう。対象疾病は令和7年4月1日時点で801疾病（16の疾患群）である。医療費の支給を受けるには、保護者または成年患者が、都道府県知事の定める医師（指定医）の診断書を添えて都道府県に申請し、疾病にかかっており、その状態が疾病ごとに定める程度であると認められることで、都道府県から医療費支給認定を受ける必要がある。認定を受けた者が有効期間内に指定小児慢性特定疾病医療機関で認定に係る医療を受けたとき、都道府県が医療費を支給し、その額は家計の負担能力などに応じて定まる自己負担分を除いたものとなる。生活面の支援として、都道府県は小児慢性特定疾病児童等自立支援事業を行い、子どもと家族からの相談への対応、情報の提供と助言、関係機関との連絡調整などを行う。看護師は、長期療養が続く子どもと家族に対し、医療費助成の申請先が都道府県であることと、相談の窓口が自立支援事業につながることを案内できるようにしておく。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7481
    source: 児童福祉法（昭和22年法律第164号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/322AC0000000164
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-7482
  uncertainty: 出典内の位置：小児慢性特定疾病と小児慢性特定疾病児童等の定義は第6条の2、医療費の支給は第19条の2（有効期間内に指定小児慢性特定疾病医療機関で受けた医療が対象で、支給額は家計の負担能力等に応じて定める額を控除した構造）、申請と医療費支給認定は第19条の3（指定医の診断書を添えて都道府県へ申請）、医療受給者証は第19条の5ほかに現れる、小児慢性特定疾病児童等自立支援事業は第19条の22。条文は e-Gov 法令検索の現行条文で確認した。対象疾病の数（令和7年4月1日から801疾病、16疾患群）と申請書類の実務（医療意見書など）は SRC-7482（北海道の制度案内ページ）で確認したが、疾病数と疾患群は厚生労働大臣の定め（告示）によるもので、時点により変わり得る。自己負担上限額の具体的な金額区分は本カードでは扱わない。医療的ケア児への支援（CD-005、医療的ケア児及びその家族に対する支援に関する法律）とは別の制度であり、混同しないこと。実施主体の細部（指定都市・中核市・児童相談所設置市が窓口になる場合があること）は自治体の案内で確認する範囲にとどめ、主張には都道府県を申請先とする法令の建て付けを書いた。
  curriculum:
    kokushi: 看護師国試R5 小児看護学 大項目8 慢性的な疾患・障害がある子どもと家族への看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MA-009
  domain: MA
  subdomain: 更年期の女性への健康支援
  assertion:
    plain_statement_ja: 更年期は閉経前後の時期であり、この時期に現れる症状（更年期症状）には、顔のほてり・のぼせ・発汗などの血管運動神経症状のほか、易疲労感、めまい、動悸、頭痛、肩こり、腰痛、関節痛、不眠、イライラ、不安感、抑うつ気分など多様なものがある。症状が日常生活に支障をきたす状態が更年期障害であり、明確な診断基準はなく、症状と経過を総合的に評価して判断されるため、看護師は症状の種類・程度・生活への影響を丁寧に把握し、器質的疾患による症状の可能性も含めて受診につなぐ支援を行う。支援では、症状の記録や生活習慣（睡眠、運動、食事）の整え方を一緒に確認し、症状が強い場合や日常生活に支障がある場合は婦人科等への受診を勧める。更年期障害の診断とホルモン補充療法を含む治療の判断は医師が行うものであり、本カードでは扱わない。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7484
    source: 厚生労働省. 女性の健康ポータルサイト（女性のライフステージと健康・更年期に関する情報提供、厚生労働省ホームページ）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7485、SRC-7486
  uncertainty: 3点の分担：更年期症状の把握と受診につなぐ支援の枠組みは SRC-7484（厚生労働省の公表資料）、更年期の定義（閉経前5年間と閉経後5年間を合わせた10年間）・症状の分類（血管運動神経症状、身体症状、精神症状）・明確な診断基準がなく症状と経過を総合的に評価することは SRC-7485（産婦人科診療ガイドライン婦人科外来編2023の CQ407・CQ408。令和7年度厚生労働科学研究費補助金分担研究報告書が同ガイドラインの記載として整理した内容で照合）、ホルモン補充療法が更年期障害の治療の選択肢として位置づけられることは SRC-7486（ホルモン補充療法ガイドライン2025年版）で確認したが、治療の適応・方法は本カードでは扱わない。SRC-7485 の PMID は同ガイドラインの英語版サマリー論文（J Obstet Gynaecol Res、PMID 38627197）のもので、書籍そのものの識別子ではない。更年期の生理と更年期障害の病態は医学カード RP-047 等（data/facts/RP.yaml に実在を確認）が担う。看護コアカリR6 の記号は原典で確かめられなかったため core_curriculum は null とした。
  curriculum:
    kokushi: 看護師国試R5 母性看護学 大項目3 女性のライフサイクル各期における看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MA-010
  domain: MA
  subdomain: 母子を取り巻く社会の変化と支援の枠組み
  assertion:
    plain_statement_ja: 日本では出生数の減少が続く少子化が進行しており、こども・子育て支援は国の基本的な政策課題となっている。こども基本法は、こども施策の基本理念として、すべてのこどもが個人として尊重され基本的人権が保障されること、年齢や発達の程度に応じた意見表明の機会が確保されること、こどもの養育は家庭を基本としつつ国・地方公共団体・社会全体が連携して支援することなどを定め、こども施策を総合的に推進する枠組みを示している。周産期医療体制はこの枠組みの中で、妊娠・出産から新生児期までを通じた医療と保健・福祉の支援が切れ目なく提供される体制として位置づけられ、母子保健の実施主体である市町村の保健指導・訪問指導等と連携して母子を支える。看護師は、担当する母子だけでなく、少子化の現状とこども・子育て支援の理念と体制を背景として理解しておく必要がある。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7487
    source: こども基本法（令和4年法律第77号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/504AC0000000077
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-7488、SRC-5835
  uncertainty: 出典内の位置：こども基本法第1条（目的）、第3条（基本理念：こどもの権利の尊重、意見表明の機会の確保、家庭を基本とする養育と社会全体の支援等）、第9条（こども大綱）・第10条（こども家庭庁とこども政策推進会議の枠組み）を e-Gov 法令検索の現行条文で確認した。少子化の現状（出生数の減少傾向）は SRC-7488（令和6年版こども白書）の記載による定性的な記述にとどめ、具体的な出生数・合計特殊出生率の数値は版ごとに変わるため本カードでは書いていない。市町村による保健指導・訪問指導は SRC-5835（母子保健法第10条・第11条・第17条）による。周産期医療体制の具体的な整備指針（周産期母子医療センターの指定等）は医療計画に基づく都道府県の計画事項であり、本カードでは位置づけの総論にとどめた。看護コアカリR6 の記号は原典で確かめられなかったため core_curriculum は null とした。
  curriculum:
    kokushi: 看護師国試R5 母性看護学 大項目1 母性看護の対象を取り巻く環境や社会の変遷
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MA-011
  domain: MA
  subdomain: 新生児マススクリーニングと早期新生児期の観察
  assertion:
    plain_statement_ja: 新生児マススクリーニングは、生まれて間もない新生児を対象に、治療可能な先天性の疾患を症状が出る前に見つけるための検査であり、日本では20疾患を対象として実施されてきた。近年は、早期治療で発症の抑制や改善が期待できる脊髄性筋萎縮症と、重い感染症にかかりやすい重症複合免疫不全症を対象に加える実証事業が国の主導で進められ、対象疾患の拡充に向けた検討が行われている。検査は早期新生児期に採血して行われ、結果に応じて再採血や精密検査へつなぐ流れになるため、看護師は採血の時期と流れを家族に分かりやすく説明し、結果への不安に寄り添い、精密検査が必要となった家族が受診を続けられるよう支援する。対象疾患それぞれの病態と治療は医学カードが担い、本カードでは扱わない。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-3534
    source: こども家庭庁「新生児マススクリーニングについて」（第2回こども家庭審議会成育医療等分科会 資料1-4、令和5年11月22日）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（こども家庭庁ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7489、SRC-5835
  uncertainty: 3点の分担：検査の仕組みと20疾患を対象とする現行の実施状況は SRC-3534（こども家庭庁の審議会資料）、脊髄性筋萎縮症・重症複合免疫不全症を追加する実証事業と全国展開に向けた検討は SRC-7489（こども家庭庁の公表資料。実施主体の自治体の公表資料でも同じ事業内容を確認）、新生児の訪問指導など早期新生児期の母子への支援の法的枠組みは SRC-5835（母子保健法第11条）による。実証事業の対象疾患と実施地域は事業の進行により変わり得るため、主張は事業の存在と目的にとどめた。採血の具体的な日齢（生後4〜6日頃）は実施主体の案内で共通する運用であるが、国の原典の本文で一元的には確かめられなかったため主張に含めていない（§4）。疾患各論は医学カード（NB 区分等）を参照すること。看護コアカリR6 の記号は原典で確かめられなかったため core_curriculum は null とした。
  curriculum:
    kokushi: 看護師国試R5 母性看護学 大項目7 早期新生児期の看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MH-007
  domain: MH
  subdomain: 精神疾患のある人の家族への支援
  assertion:
    plain_statement_ja: 精神疾患のある人の家族への支援の中心の一つが家族心理教育であり、専門職が家族に対して、疾患と症状の知識、症状への対応の仕方、再発の兆しと対処、利用できる制度や相談先を伝え、家族同士が体験を語り合う場も組み合わせて、家族の対処力を高める進め方をとる。家族だけで運営する自助グループとは異なり、参加を退院の条件とするものでもない。統合失調症のある人の家族介護者を対象とした心理教育の系統的レビューとメタ解析（ランダム化比較試験5件、家族介護者320人）では、対面の集団心理教育が家族介護者の負担を、介入1週後、6か月後、12か月後の各時点で軽減したことが示されている。地域では、保健所や精神保健福祉センター、大阪市の家族教室のように区の保健福祉センターが統合失調症の家族へ知識と情報を提供する家族教室が相談と学びの場になり、看護師は入院中から家族の負担感と困りごとに目を向け、家族心理教育や家族教室、家族会などの相談先へつなぐ。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7469
    source: "Okafor AJ, Monahan M. Effectiveness of Psychoeducation on Burden among Family Caregivers of Adults with Schizophrenia: A Systematic Review and Meta-Analysis. Nurs Res Pract. 2023;2023:2167096"
    doi: "10.1155/2023/2167096"
    pmid: "37767330"
    pmcid: PMC10522442
    url: null
    source_license: CC BY（論文の著作権表示）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7470、大阪市家族教室実施要領（未登録。裏づけとして本文で確認し、出典登録は (d) に記した）
  uncertainty: "効果の主張の根拠は SRC-7469（Okafor と Monahan、2023年。統合失調症の家族介護者への心理教育の系統的レビューとメタ解析。含まれたランダム化比較試験は5件・家族介護者320人で、いずれもバイアスリスクが低いとはいえないとレビュー自身が記している。負担の軽減は対面集団形式で、1週後・6か月後・12か月後の平均差として報告された値に基づく）。国試の裏づけ：看護師国家試験第111回午前第119問（令和4年2月13日実施、状況設定問題118から120の一部）は、統合失調症で入院した人の夫へ家族心理教育を勧める声かけを問う問題で、正答は症状と対応について学ぶことができる旨を伝えるものである。厚生労働省の合格発表で、第111回の採点除外等の対象は午前第1問・第6問・第34問と午後第7問であり、第119問は含まれず、正答の訂正もないことを確認した。問題文・選択肢は写していない。家族教室の実施例は大阪市家族教室実施要領（各区保健福祉センターが実施主体、統合失調症者の家族が対象）で確認した地方自治体の公表資料によるもので、全国一律の制度ではない。リカバリーとストレングスは MH-003 が担い、本カードは家族支援に限る。"
  curriculum:
    kokushi: 看護師国試R5 精神看護学 大項目4 精神疾患・障害がある者とその家族への看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: HC-009
  domain: HC
  subdomain: 訪問看護の対象となる人と状態
  assertion:
    plain_statement_ja: 医療保険の訪問看護（訪問看護療養費）の対象は、疾病・負傷により居宅で療養を要する者で、訪問看護ステーションの基準等を定める告示は、厚生労働大臣が定める疾病等の者と、厚生労働大臣が定める状態等の者を、特に訪問看護を必要とする対象として位置づけている。疾病等の一覧（いわゆる別表第7）には、末期の悪性腫瘍、多発性硬化症、重症筋無力症、筋萎縮性側索硬化症、脊髄小脳変性症、パーキンソン病関連疾患、多系統萎縮症、脊髄性筋萎縮症、頸髄損傷、人工呼吸器を使用している状態などが含まれる。状態等の一覧（いわゆる別表第8）には、在宅酸素療法・在宅人工呼吸などの指導管理を受けている状態、気管カニューレや留置カテーテルを使用している状態、人工肛門・人工膀胱を設置している状態、真皮を越える褥瘡の状態などが含まれる。要介護・要支援認定を受けた者への訪問看護は原則として介護保険が優先するが、別表第7の疾病等の者などは医療保険の対象となる点で、給付の優先関係（HC-002）と併せて理解する必要がある。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7490
    source: 厚生労働省. 訪問看護療養費に係る訪問看護ステーションの基準等（平成18年厚生労働省告示第103号、現行版）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（告示。著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-7491、SRC-5862
  uncertainty: 出典内の位置：基準告示（SRC-7490）が対象として引く疾病等・状態等の具体的な一覧は SRC-7491（特掲診療料の施設基準等、平成20年厚生労働省告示第63号）の別表第7・別表第8による。別表第7のパーキンソン病はホーエン・ヤールの重症度分類ステージ3以上で生活機能障害度2度または3度のものに限る等の個別の限定は、本カードでは代表例の列挙にとどめ扱っていない。別表第8に当たるだけでは要介護認定者の訪問看護が医療保険になるわけではない（医療保険になる例外は基準告示が定める場合に限る）点は、留意事項通知の運用で共通する扱いである。給付の優先関係の総論は HC-002、提供体制は HC-005（いずれも data/facts/HC.yaml に実在を確認）が担い、本カードは対象の範囲に限る。健康保険法（SRC-5862）は療養の給付としての訪問看護の位置づけの裏づけ。告示の別表は診療報酬改定で変わり得るため、実務では現行版で確認すること。看護コアカリR6 の記号は原典で確かめられなかったため core_curriculum は null とした。
  curriculum:
    kokushi: 看護師国試R5 在宅看護論／地域・在宅看護論 大項目1 地域・在宅看護の対象
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: HC-010
  domain: HC
  subdomain: 在宅療養を支える医療機器・ケアの指導
  assertion:
    plain_statement_ja: 在宅酸素療法を受ける人への指導では、機器の扱いと日常生活の安全が中心になる。酸素は燃焼を強く助けるため、厚生労働省は、酸素濃縮装置・液化酸素・酸素ボンベを使用しているときは機器の周囲2m以内に火気を置かないこと、とくに酸素吸入中はたばこを絶対に吸わないことを求めており、喫煙やストーブなどが原因とみられる火災による死亡事故が繰り返し起きている。酸素濃縮装置は停電で停止するため、停電時には速やかに酸素ボンベへ切り替え、酸素の供給業者へ連絡し、できるだけ安静にして過ごす備えを、平時から本人・家族と確認しておく。看護師は、処方された流量と使用時間を守ること、火気との距離、停電・災害時の切り替え手順を、訪問のたびに実際の生活環境の中で一緒に確かめながら指導する。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7492
    source: 厚生労働省. 在宅酸素療法における火気の取扱いについて（厚生労働省ホームページ、火災による死亡事故の発生を受けた注意喚起）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7493、SRC-506
  uncertainty: 3点の分担：火気の取扱い（機器の周囲2m以内に火気を置かない、吸入中はたばこを絶対に吸わない、火災死亡事故の発生）は SRC-7492（厚生労働省の注意喚起）、停電時に酸素ボンベへ切り替えること・供給業者への連絡・安静は SRC-7493（日本呼吸器学会と患者団体連合会のパンフレット）、在宅酸素療法が在宅療養指導管理の枠組みで提供される制度上の位置づけは SRC-506（在宅酸素療法指導管理料）による。在宅酸素療法の適応となる疾患と処方流量の決め方は医学カード（RO・RX 区分等）が担い、本カードは機器の扱いと日常生活の指導に限る。在宅人工呼吸・中心静脈栄養など他の在宅医療機器の指導は本カードでは扱わない。看護コアカリR6 の記号は原典で確かめられなかったため core_curriculum は null とした。
  curriculum:
    kokushi: 看護師国試R5 在宅看護論／地域・在宅看護論 大項目7 在宅療養生活を支える看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: HC-011
  domain: HC
  subdomain: 地域の多職種連携の進め方
  assertion:
    plain_statement_ja: 地域の多職種連携には、目的の異なる2つの会議の場がある。地域ケア会議は、市町村や地域包括支援センターが主催し、医療・介護等の多職種が協働して個別事例の検討を通じた地域課題の発見と解決、地域づくりや政策形成につなげる場であり、介護保険法は市町村が地域ケア会議を置くよう努めなければならないと定めている。サービス担当者会議は、居宅介護支援の介護支援専門員が主催し、居宅サービス計画の作成・変更に当たり、利用者と家族、実際にサービスを担当する事業者等が集まって計画の内容を検討する場である。訪問看護師は、サービス担当者会議では在宅療養者の状態と医療的ケアの見通しを共有し、地域ケア会議では個別事例から見える地域の課題を発信する役割を持つ。地域包括ケアシステムの総論は HC-001、地域包括支援センターそのものは HC-007 が担い、本カードは2つの会議の役割と看護職の関わりに限る。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5803
    source: 介護保険法（平成9年法律第123号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/409AC0000000123
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5860
  uncertainty: 出典内の位置：介護保険法第115条の48（市町村は、被保険者の保健医療の向上と福祉の増進を包括的に支援するため、地域ケア会議を置くよう努めなければならないこと、会議は医療・介護等の関係者で構成されること）を e-Gov 法令検索の現行条文で確認した。地域支援事業の枠組みは同法第115条の45。地域ケア会議の機能（個別課題の解決、地域課題の発見、地域づくり、政策形成）の整理は SRC-5860（厚生労働省の地域包括ケアシステムの公表資料）と地域支援事業の公表資料で共通する説明による。サービス担当者会議の主催者と目的は、居宅介護支援の基準（指定居宅介護支援等の事業の人員及び運営に関する基準）に基づく運用であり、介護保険法そのものの条文ではない点に注意が要る（同基準の SRC 登録は本パートでは行っていない。§4）。HC-001・HC-007 は data/facts/HC.yaml に実在を確認した。看護コアカリR6 の記号は原典で確かめられなかったため core_curriculum は null とした。
  curriculum:
    kokushi: 看護師国試R5 在宅看護論／地域・在宅看護論 大項目8 地域ケアシステムにおける多職種連携
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NT-008
  domain: NT
  subdomain: 外国人患者への看護と医療通訳の活用
  assertion:
    plain_statement_ja: 日本語での意思疎通が十分でない外国人患者への看護では、言葉の壁を医療安全の問題として捉え、通訳の体制を使って説明と同意を進めることが基本になる。厚生労働省の研究班が作成した「外国人患者の受入れのための医療機関向けマニュアル」は、通訳体制の整備を医療安全対策の一環として検討が不可欠な課題とし、家族や友人による通訳には、医学的な内容が不正確になること、伝えたい内容が変更・抑制されること、患者の秘密が守られないことなどの問題があるとしている。通訳の方法には、医療通訳者による対面の通訳のほか、電話や映像による遠隔通訳があり、場面の専門性と緊急度に応じて使い分ける。病状や治療の説明のように、本人の理解と意思決定に関わる場面では、家族に説明役を担わせず、医療通訳に同席してもらう。あわせて、宗教や食習慣など文化的な背景や希望を確認し、配慮する。国籍や宗教、言語の違いだけを理由に診療をしないことは正当化されず、外国人患者についても診療しないことの正当化事由は日本人患者の場合と同様に判断することが原則である。
    condition:
      region: 日本
      対象: 看護師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7434
    source: 平成30年度厚生労働省政策科学推進研究事業「外国人患者の受入環境整備に関する研究」研究班. 外国人患者の受入れのための医療機関向けマニュアル（厚生労働省ホームページ公表）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000173230_00003.html
    source_license: ライセンス表示を確認できず（研究班の作成物のため RESTRICTED とする）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7435（応招義務に関する厚生労働省医政局長通知）および SRC-7436（第114回看護師国家試験）による
  uncertainty: 3点の分担：通訳体制の整備の位置づけ、家族・友人通訳の問題点、通訳手法の種類は SRC-7434（マニュアルの章立ては第1章「外国人患者に関連する制度」、第2章「外国人患者の円滑な受入れ」（通訳体制の整備、宗教・習慣上の対応を含む）、第3章「場面別対応」。通訳体制を医療安全対策の一環とする記述と家族・友人・職員による通訳の問題点の表は、厚生労働省の委託事業の資料が同マニュアルを引用する形で公表している本文で確認した）による。診療をしないことの正当化事由の原則は SRC-7435（令和元年12月25日 医政発1225第4号。外国人患者への対応の項で、文化や言語の違いのみをもって診療しないことは正当化されないとする整理）で確認した。説明の場面で医療通訳に同席してもらうことは SRC-7436（第114回看護師国家試験 午前 問題118。日本語をほとんど理解できない患者への病状説明について、医療通訳の方に同席してもらうよう助言することが正答）の正答の内容によるもので、問題文・選択肢の文は写していない。同回は採点除外等の取扱いをした問題がなかった（厚生労働省の合格発表に基づく公表）ことを確認した。個別の言語・宗教ごとの対応の細目は本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 看護の統合と実践 大項目3 国際化と看護
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## §3 未解決事項

### パートA（HB・PP）

- core_curriculum は4件とも null とした。看護コアカリR6 の記号を文部科学省の令和6年度改訂版の原典で確かめる作業を本パートでは行えなかったためであり、登録側で原典照合のうえ記入すること。
- SRC-7401（Sethi ら 2023）の呼吸音の発生機序の節は、分割案（BATCH3_PROPOSAL_20261207.md）で本文確認済みとされていることを前提に裏づけに使った。本パートでは書誌と誌面の構成の確認にとどまるため、取り込み時に該当節の本文照合を行うこと。
- SRC-7406（Doogue & Polasek 2013）のライセンスは、PMC 版の表示（© The Author(s), 2012）と Crossref の登録（TDM ライセンスのみ）では CC 表示を確認できなかったため RESTRICTED とした。登録側で誌面の表示文を再確認すること。
- PP-007 の主出典 SRC-7408 は平成17年の審議会資料であり、一次予防・二次予防の区分の確認に限って使った。健康日本21の現行の計画（第三次）における予防の段階の扱いは本パートでは照合していない。
- 国試の採点除外の確認は、厚生労働省の合格発表の公表内容（各回の採点除外等の取扱いをした問題の一覧）に基づく。第107回・第106回・第111回については合格発表のページで対象問題の一覧を確認し、第112回については厚生労働省の原典（問題 PDF と正答値表）で問題文と正答を直接確認したうえで、採点除外の対象が午後第35問・第95問であることを公表内容の整理資料でも照合した。

### パートB（SW）

- core_curriculum：看護コアカリR6 の記号（NS2 では SW のカードに「看護コアカリR6 SO」が使われている）を、本パートでは原典（看護学教育モデル・コア・カリキュラムの現行版の本文）で確かめられなかったため、全件 null とした。登録側で原典照合のうえ記入されたい。
- condition.対象 の表記：本パートでは依頼どおり「看護師の学生」としたが、NS1・NS2 の取り込み済み SW カードでは「看護学生」が使われている。表記の統一は登録側の判断に委ねる。
- SW-010 の4分野目の表記：分割案の候補は「公衆衛生」とするが、令和7年版厚生労働白書の現行表記は「保健医療・公衆衛生」であり、カードは白書の表記にそろえた。分割案との表記の差として登録側に申し送る。
- SW-011 の実施要綱の版：令和8年3月23日感発0323第4号（令和8年4月6日適用）の改正後全文で確認した。それ以降の改正の有無は本パートでは確認していない。
- SW-012 の水道法の所掌：水道行政は令和6年4月に厚生労働省から国土交通省・環境省へ移管されており、水道法第6条の認可権者などの現行条文の大臣表記は e-Gov の現行法で最終確認されたい（本カードの主張文では大臣名を書いていない）。
- SW-014 の出題基準による裏づけ：内容が法の定める業務・身分の一覧そのものになる範囲では出題基準の項目一覧も裏づけに使えると依頼にあるが、本パートでは出題基準（看護師国家試験出題基準・令和5年版）の当該項目の原典照合は行っていない。主出典の法令本文のみで主張を組んだため、裏づけとしての追加は登録側の判断に委ねる。
- 食品衛生法の既存登録 SRC-3962（第63条限定）と新規 SRC-7415（法令全文）の関係：登録側で、条文限定の既存登録と全文登録を併存させるか、全文へ寄せるかの整理が必要。

### パートC（NA・NT）

- core_curriculum は4件とも null とした。看護学教育モデル・コア・カリキュラム（令和6年度改訂版）の原典で各カードに対応する記号を本パートでは照合していないためで、登録側で原典照合のうえ記入されたい。
- NA-009 の医療事故情報の数値は2020年年報で照合した。2023年年報（医療事故情報6,070件）・2024年年報も公表済みだが、薬剤区分の件数・割合は本パートでは照合していない。取り込み時に最新年報での差し替えを検討されたい。
- 国家試験の問題・正答の特定（回・午前午後・問題番号と正答の内容）は、厚生労働省の公表資料に基づく過去問データベースの整理で照合し、採点除外等の有無も厚生労働省の発表（合格発表・採点除外等の取扱いをした問題の公表）に基づく整理で確認した。厚生労働省公表の PDF 原典そのものとの逐語照合は本パートでは行っていないため、取り込み時に原典で再照合されたい。
- NT-008 の主出典マニュアルは、本文のうち通訳に関する部分を、厚生労働省の委託事業の公表資料による引用の形で確認した。マニュアル全文の直接照合は取り込み時に行われたい。
- NA-010 の AHA 科学的声明は2019年のものである。2025年に AHA/ACC の高血圧ガイドラインが改訂されているが、測定手順の声明そのものは2019年版が現行の参照先であり、本カードは声明の範囲に限った。

### パートD1（AD-008〜AD-012）

1. AD-009（糖尿病診療ガイドライン2024、SRC-5940）：同学会が同ガイドラインを全編無償で一般公開していることは日本医学会の分科会活動報告で確認したが、本パートでは公開版の本文そのものの逐条照合は完了していない。主張は章立てと糖尿病治療ガイド2024の構成で確認できる療養指導の枠組みに限り、数値は入れていない。取り込み前に、公開版本文で食事・運動・服薬の継続支援、フットケア、低血糖の症状と対応の各節を照合すること。
2. AD-011（環境省マニュアル）：応急対応の個別手順（冷却の部位と方法、水分・塩分の補給の条件）は、2025年7月版総論の PDF 本文との逐条照合が未了である。取り込み時に本文と突き合わせること。なお各論は改訂作業中であり、改訂版が出た場合は版の差し替えが要る。
3. AD-010：sources.yaml に Surviving Sepsis Campaign の 2026 年版（SRC-2187、Crit Care Med. 2026;54(4):725-812）が登録済みである。本パートは PMC 全文で照合できる 2021 年版を主出典としたが、最新版への差し替えの要否は登録側で判断されたい。差し替える場合、qSOFA を単独で使わない推奨とスクリーニングの推奨が 2026 年版でも維持されているかの確認が要る。
4. AD-008（裏づけ SRC-7439）：Wahidi らの論文の DOI は本パートで確認できなかったため null とした。登録側で Crossref・PubMed で確定されたい（PMID は 35607506 で確認済み）。
5. 全件：core_curriculum は、看護コアカリR6 の記号（GE・PR・CS・QS など）を原典で確かめられなかったため null とした。登録側で原典照合のうえ記入されたい。kokushi は依頼文・分割案の対応（大項目）をそのまま写したもので、出題基準原典での逐語照合は登録側に委ねる。
6. 全件：看護師国家試験の問題と正答は、本パートでは corroboration に使っていない。3点の組立ては、主出典（ガイドライン・論文）と独立した裏づけ資料の本文確認で行った（§(e)）。

### パートD2（AD-013〜AD-016）

1. AD-014：主出典（脳卒中治療ガイドライン2021〔改訂2025〕）の書籍本文のうち、急性期の観察・神経学的評価に関わる章の直接照合は本パートでは行っていない。主張は観察項目と報告の枠組みに限った。登録側で本文照合のうえ取り込むこと。
2. AD-013：主出典（がん疼痛の薬物療法に関するガイドライン2020年版）の書籍本文そのものの直接照合は未了であり、痛みの評価尺度と便秘への下剤の推奨は、同学会のガイドラインを引用する公表資料と厚生労働省ガイダンス（SRC-7451）の本文で確認した範囲に限った。取り込み時に本文照合を済ませること。
3. AD-015：排尿自立支援加算の施設基準の現行の細部（令和6年度・令和8年度改定後の研修要件等）は、令和2年度改定資料の本文で確認した構成が維持されている前提で書いた。登録側で現行の施設基準告示と留意事項通知（SRC-6102、令和8年3月5日 保医発0305第6号 別添1）で再照合されたい。
4. 共通：core_curriculum は、看護コアカリR6 の記号（CS 等）を原典で確かめられなかったため全件 null とした。登録側で原典照合のうえ記入されたい。kokushi の大項目対応は分割案の被覆表の対応をそのまま写したもので、出題基準・令和5年版の原典での逐語照合は登録側の確認事項である。
5. 新規出典 SRC-7450・SRC-7452 は学会の書籍で、ライセンス表示を原典で確認できていないため RESTRICTED とした。表示の確認は登録時の課題とする。

### パートE（AG・MH）

- AG-009 の国試裏づけ（第103回午後第54問）：厚生労働省の第103回合格発表ページに採点除外等の取扱いをした問題の一覧（参考資料）が存在することは確認したが、本パートではその PDF の中身をテキストで読み取り、第54問が対象外であることまで確定できなかった。そのため国試は AG-009 の3点の必須要素には数えず、3点は SRC-7462（公的資料）、SRC-7463（開発論文）、SRC-7464（比較研究、CC BY）の本文確認で組んだ。国試を裏づけに残す場合は、登録側で第103回の採点除外一覧 PDF と正答表で第54問を照合すること。
- MH-007 の裏づけに使った大阪市家族教室実施要領は、地方自治体の公表資料（CLAUDE.md の決定により GOV_JP）として本文を確認したが、本パートの新規出典の割当範囲（SRC-7460〜7471）では番号を割り当てなかった。取り込み時に登録する場合は SRC-7471 を使う想定で、現時点では未登録である旨をカードの corroboration と uncertainty に明記した。
- 全5件の core_curriculum は、看護コアカリR6 の記号を原典で確かめる作業を本パートで行えなかったため、決まりに従い null とした。登録側で原典照合のうえ記入されたい。
- AG-008 の数値は令和8年版高齢社会白書（令和8年公表）に基づく。取り込み時点で令和9年版が出ている場合は、数値と版を新しい白書で差し替えること。
- AG-010 の家族介護者支援マニュアルは平成30年3月版で確認した。改訂版の有無は本パートでは確認できていない。

### パートF（CD）

- core_curriculum は全件 null とした。看護コアカリR6 の記号（CD 領域に対応する記号）を原典（モデル・コア・カリキュラムの本文）で確かめられなかったためで、登録側で原典照合のうえ記入されたい。NS2 の CD-005〜007 では分割案の記号がそのまま書かれ原典照合は登録側に委ねられた経緯があり、本パートも同じ扱いになる。
- CD-010 の SRC-7479 は中間整理（令和6年1月30日公表）である。同事業の最終の実態調査結果（令和6年4月公表、病院アンケートの集計値）は本パートでは原典 PDF の本文照合まで行えなかったため出典に使っていない。数値を伴う記述が必要になれば、最終結果の原典で組み直すこと。
- CD-011 の対象疾病数801は令和7年4月1日時点の値で、告示の改正で変わり得る。取り込み時点で最新の告示と突き合わせされたい。
- 国試出典（SRC-7474・SRC-7477・SRC-7480）は回ごとに1件ずつ登録した。既存の出典マスターに看護師国家試験の問題・正答の登録はなく（あるのは出題基準 SRC-5410 のみ）、重複はないことを確認した。

### パートG（MA・HC）

- MA-008：看護師国家試験の分娩期に関する問題について、厚生労働省公表の原典（問題・正答表・採点除外等の公表）での回・午前午後・問題番号の特定が未了。完了すれば助産ガイドライン2024＋産科編2026（SRC-3161）と合わせて3点で作成できる。
- 全6件：看護コアカリR6 の記号は原典（モデル・コア・カリキュラム本文）で確かめられなかったため core_curriculum はすべて null とした。登録側または次パートでの原典照合が必要。
- MA-011：採血の日齢（生後4〜6日頃）は実施主体の案内で共通する運用だが、国の原典の一元的な本文確認ができなかったため主張に入れていない。
- HC-011：サービス担当者会議の根拠である指定居宅介護支援等の事業の人員及び運営に関する基準（省令）の SRC 登録を本パートでは行っていない。必要なら次パートで登録し corroboration に追加する。
- MA-009：SRC-7485 の PMID「38627197」は書籍そのものではなく英語版サマリー論文の識別子である。登録側で書籍の ISBN 等による照合を要する。

## §4 作らなかった候補

候補38件のうち作らなかったのは MA-008 の1件で、他の37件は全件作成した。

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| MA-008 分娩期の看護 | 確かめた資料は2点まで：日本助産学会「エビデンスに基づく助産ガイドライン―妊娠期・分娩期・産褥期 2024」原版 PDF（学会サイトで無償公開、2024年版が現行で次回改訂は2028年予定とガイドライン本文に記載。ダイジェスト版は同一資料のため別点に数えない）と、産婦人科診療ガイドライン産科編2026（既存 SRC-3161）。3点目として分割案が挙げた看護師国家試験の問題と正答は、厚生労働省公表の原典で回・午前午後・問題番号の特定と採点除外・正答訂正の確認まで本パートでは完了できず（民間の過去問サイトでは原典確認にならない）、点に数えなかった。2点では作らない決まりのため欠番とする。国試の原典確認が済めば次陣で作成可能。 |

## §5 納品前検証の記録（作成時）

### パートA（HB・PP）

- 正のファイルの実物確認：依頼文 `round_NS3_request.md`、リポジトリ規則 `cleanroom-facts/CLAUDE.md` §4（3点確認の数え方。本文で確かめること、目次・シラバス・辞典は数えないこと、同じ系統の資料は合わせて1点、国試の問題と正答は主出典にせず裏づけと3点の1点まで、数値は3点で一致したときだけ）、書式の見本 `NS2_nursing.md`（カードの項目構成、出典表の列、provenance の形、uncertainty に出典内の位置と裏づけの分担を書く書き方）、スキーマ `schema/fact.schema.json` を読み、それに倣った。
- 書誌の原典確認：論文4件（SRC-7400、SRC-7401、SRC-7403、SRC-7406）は NCBI の ID 変換と PubMed の書誌で題名・著者・誌名・年・DOI・PMID・PMCID を照合した。Guyenet 2014 は PMC4794276・PMID 25428853・DOI 10.1002/cphy.c140004、Sethi ら 2023 は PMC10302019・PMID 37420680・DOI 10.3390/s23125514、Breslin 2023 は PMC11025659・PMID 37732545・DOI 10.1042/CS20220314、Doogue & Polasek 2013 は PMC4110820・PMID 25083246・DOI 10.1177/2042098612469335 で、いずれも PMC の本文を開いて内容の範囲を確認した（Doogue & Polasek は ADME とクリアランスの定義を本文で確認。Breslin は浮腫の定義を抄録と本文で確認。Guyenet は化学受容体の総説であることを抄録と本文で確認）。
- ライセンスの確認：Sethi ら 2023 は Crossref の登録で CC BY 4.0 を確認し OPEN とした。OpenStax Anatomy and Physiology 2e は CC BY 4.0 の表示により OPEN とした。Guyenet 2014 と Breslin 2023 は著者原稿としての PMC 収載で CC 表示がないため RESTRICTED とした。Doogue & Polasek 2013 は上記 (d) のとおり RESTRICTED とした。政府資料は GOV_JP（法令・告示ではないため legal_basis は B）、WHO オタワ憲章は RESTRICTED とした。
- 出典の重複照合：`data/sources/sources.yaml` 全体を DOI・PMID・PMCID で検索し、論文4件はいずれも既存登録がないことを確認した。厚生労働省「高齢者の医薬品適正使用の指針（総論編）」は既存 SRC-5833、出題基準（令和5年版）は既存 SRC-5410 があり再利用した。国試の出典は既存登録がなかったため、回ごとに1件ずつ新規登録した（第107回 SRC-7402、第106回 SRC-7405、第112回 SRC-7407、第111回 SRC-7410）。新規番号は指定範囲 SRC-7400〜7411 の中で実際に使う分だけ若い順に SRC-7400〜7410 を割り当て、SRC-7411 は未使用とした。NS1・NS2 の出典表とも DOI・PMID で重複がないことを確認した。
- 本文で確認した事項：OpenStax Anatomy and Physiology 2e 26.2 Water Balance の本文で、抗利尿ホルモンの分泌と水再吸収、アンジオテンシンⅡによるアルドステロン分泌の促進と遠位尿細管でのナトリウム再吸収を確認した。厚生労働省の生活習慣病対策資料（SRC-7408）の本文で、健康日本21の代表目標項目における一次予防（健康増進、健康づくり）と二次予防（疾病の早期発見、早期対策）の区分を確認した。
- 国試の確認：第112回は厚生労働省の原典ページから午前問題の PDF と正答値表を開き、午前第17問（薬物動態で肝臓が関与するのは代謝、正答値表 A017 は 3）と午前第22問（吸収速度が最も速いのは静脈内注射、A022 は 3）を直接確認した。他の3回は、厚生労働省公表の原典に基づく問題・正答の資料で回・午前午後・問題番号と正答を特定し、採点除外等の対象でないことを各回の合格発表の公表内容で確認した（詳細は各カードの uncertainty）。
- 既存カードの確認：data/facts/ に HB のファイルはなく（HB-001・HB-002 は第2陣で欠番）、PP.yaml に PP-001・PP-002・PP-004・PP-005 が実在し、本パートの番号と重ならないことを確認した。参照先として挙げた KF 区分は data/facts/KF.yaml の実在を確認した。
- 形式の点検：カードは NS2 と同じ項目順（id、domain、subdomain、assertion、provenance、uncertainty、curriculum、publication_info）で組み立てた。condition.region は全件「日本」、対象は全件「看護師の学生」とした。PMID・DOI は文字列とし、null のものは null と書いた。YAML のプレーンな値に「 #」（空白＋#）を含む表記はない。数値は、3点で確認できた範囲に限るため、分圧・浸透圧・用量などの具体的な数値は主張に含めていない。文はすべて自作し、出典の文・表は写していない。

### パートB（SW）

- 条文の特定方法：各法令は e-Gov 法令検索の現行法を起点に、条文番号を本文で特定した。感染症法は e-Gov の現行版ページ（令和8年10月1日施行の版として表示されるページ）で法令の同一性を確認し、第12条〜第16条の役割分担は厚生労働省・自治体の公表資料と実施要綱の本文で裏づけた。保健師助産師看護師法は e-Gov の条文本文で第1条・第2条・第3条・第5条・第6条・第7条・第9条・第14条・第37条・第37条の2の文言を確認した。食品衛生法は第55条（営業許可）・第51条・第54条の条文を公表された法令抄録で、水道法は第4条・第6条・第15条・第19条・第20条を法令データベースの本文で、労働安全衛生法は第66条・第66条の10を厚生労働省の公表資料（SRC-4046 の既存登録を含む）で、それぞれ条文番号を照合した。
- 現行版の確認結果：社会保障制度改革推進法は平成24年法律第64号として現行法であることを厚生労働省掲載の法令本文で確認した。令和7年版厚生労働白書（2025年刊行）第1部第1章第1節で、4分野の構成が現行の政府の説明として使われていることを本文で確認した。感染症発生動向調査事業実施要綱は、令和8年3月23日感発0323第4号による一部改正（令和8年4月6日適用）が直近の改正として厚生労働省の届出案内ページに掲げられていることを確認した。
- 出典の重複照合：sources.yaml 全体と NS1・NS2 の出典表を、法令名・DOI・PMID で照合した。感染症法は SRC-6600（NS2 で全文として登録済み）、保健師助産師看護師法は SRC-5409、労働安全衛生法第66条の10は SRC-4046 を再利用した。食品衛生法の既存登録 SRC-3962 は第63条限定、水道法・社会保障制度改革推進法・労働安全衛生法全文・令和7年版厚生労働白書・感染症発生動向調査事業実施要綱は既存登録がなかったため、SRC-7412〜SRC-7417 を若い順に新規割り当てした（SRC-7418〜SRC-7425 は未使用）。
- 既存カードの実在確認：PP-004 は data/facts/PP.yaml に実在を確認し、SW-011 の範囲分け（類型・措置は PP-004、情報収集・調査・公表は SW-011）を uncertainty に明記した。SW-010 の個別制度は SW-005〜SW-009（data/facts/SW.yaml に実在）への参照として corroboration に書いた。
- 3点の数え方（CLAUDE.md 4節）：本パートの5件はいずれも教科書を根拠とせず、法令の本文（legal_basis C、GOV_JP）と政府の公表資料・通知の本文（legal_basis B、GOV_JP）で主張を組んだ。法令が主出典のカードは NS2 の SW-005〜SW-009 と同じ構成（法令全文を主出典とし、関係法令・政府資料を corroboration に置く）であり、目次・ウェブ解説・辞典は点に数えていない。
- 形式の点検：PMID・DOI はいずれも該当がなく null とした（文字列で書くべき識別子は存在しない）。YAML のプレーンな値に空白＋シャープ記号を含む表記は SW-014 の uncertainty のみ引用符で囲み、その他の値には含めていない。カードの項目構成（id・domain・subdomain・assertion・provenance・uncertainty・curriculum・publication_info）は NS2 の見本にそろえた。

### パートC（NA・NT）

- 出典の重複照合：`data/sources/sources.yaml` 全体と NS1・NS2 の出典表を、DOI・PMID・題名で照合した。AHA 声明（DOI 10.1161/HYP.0000000000000087、PMID 30827125）、CORRECT BP（DOI 10.1016/j.eclinm.2023.102219、PMID 37745022）、Cochrane レビュー（DOI 10.1002/14651858.CD012416.pub3、PMID 36383760）、Chiang ら（DOI 10.1186/s12879-020-05061-z、PMID 32460697）、日本医療機能評価機構の年報、外国人患者の受入れのための医療機関向けマニュアル、応招義務に関する医政発1225第4号通知、看護師国家試験の問題および正答（第105回・第106回・第112回・第114回）はいずれも既存登録になく、新規 SRC-7426〜7436 を若い順に割り当てた。SRC-5815 は NA-002 の主出典として登録済みのものを NA-009 の裏づけに再利用した。割り当て範囲の SRC-7437 は未使用。
- 識別子とライセンスの確認：論文4件は Crossref と Europe PMC／PubMed で書誌・DOI・PMID・PMCID を照合した。ライセンスは実際の表示文で確認した（CORRECT BP は Crossref の出版版ライセンス表示が CC BY-NC-ND 4.0 のため RESTRICTED、Chiang らは論文の表示文が CC BY 4.0 のため OPEN、Cochrane レビューは PMC 掲載版の © 表示のため RESTRICTED、AHA 声明は Crossref に CC 表示がなく著者原稿の PMC 掲載のため RESTRICTED）。PMID・DOI は文字列として書いた。
- 本文で確かめた内容：AHA 声明は PMC 掲載の本文（カフ選択の表、体位と血圧の表、座位測定の手順の表）で、CORRECT BP は Europe PMC の全文で要約と結果（7.0／4.5mmHg、150人）を、Cochrane レビューは全文の要約と著者の結論で、Chiang らは全文（抄録と結果）で確認した。医療事故情報収集等事業2020年年報は公表 PDF の本文（医療事故情報4,802件、事故の概要「薬剤」387件・8.1％）で確認した。応招義務通知は通知本文（外国人患者への対応の項）で確認した。
- 効果の主張：NA-011 の効果の主張は系統的レビュー（SRC-7431）を根拠とし、肺炎の発生については証拠不十分であること、肺炎関連死亡の結果は確実性が低いことを主張文と uncertainty の両方に書いた。他の3件に効果の主張はない。
- 既存カードとの範囲分け：NA-009 は手順書の総論を担う NA-002（data/facts/NA.yaml に実在を確認）と分け、実施場面の確認に限った。NA-010・NA-011・NT-008 と重なる既存カードは data/facts/ にないことを確認した。
- 形式の点検：カードは NS2 と同じ項目構成（assertion／condition.region「日本」／対象「看護師の学生」／provenance の書誌欄と source_license・legal_basis・source_class／publication_info は status: draft、verifier・verified_at は null）とした。法令・告示はなく、通知は legal_basis B・GOV_JP、政府の公表資料（国家試験）は B・GOV_JP、学会・研究班・公益財団法人の文書は RESTRICTED とした。YAML のプレーンな値に「 #」を含む表記は使っていない。

### パートD1（AD-008〜AD-012）

- 3点の組立て（CLAUDE.md §4 の数え方。本文で確かめたものだけを数え、目次・ウェブ解説は数えない）：
  - AD-008：主出典 SRC-7438 の PMC 全文（術前教育、術後の早期離床・経口摂取再開、術後評価の各節）を本文で確認し、裏づけ SRC-7439 の PMC 全文（がん手術の ERAS における看護師の役割）でも同じ枠組みを確認した。SRC-7440 は ERAS Society の推奨として枠組みの裏づけに置いた（本文そのものの照合は SRC-7439 の参考文献と対比表の範囲）。絶食の目安の数値（清澄水2時間前、軽い食事6時間前）は SRC-7438 と SRC-7439 の両方の本文で一致したため書いた。
  - AD-009：主出典 SRC-5940 は書籍ガイドラインで、本パートで確認できたのは出版社の公開目次における章立て（食事・運動・薬物、足病変の CQ、低血糖の Q）までである。裏づけは SRC-7445（糖尿病治療ガイド2024、目次で自己管理支援と低血糖・フットケアの構成を確認。ただし主出典と同じ日本糖尿病学会の編集であり、§4 の数え方では主出典と合わせて1点と数える）と、独立した国際ガイドライン SRC-961（IWGDF 2023、足病変の予防）である。厳密な3点には届いていないため、主張は数値を含まない療養指導の枠組みに限定し、本文照合を未解決事項（§(d) 1.）として残した。登録側は本文照合が済むまで取り込まないこと。
  - AD-010：主出典 SRC-7441 の PMC 全文（スクリーニングの推奨1・2、qSOFA の3項目と目安）を確認し、裏づけ SRC-7442 の公表部分（日本集中治療医学会のサイト掲載 PDF）で定義、早期発見の臨床課題、初期治療ケアバンドルの構成を確認した。診断・治療には踏み込まず、観察と初期対応へのつなぎに限った。
  - AD-011：主出典 SRC-7443 は環境省の公式サイトで版と章立てを確認した。重症化の見分け（IV 度・qIV 度の定義と Active Cooling）は裏づけ SRC-4116 の内容を述べた総説（保健医療科学 2025）の本文で確認した。SRC-7444 は主出典と同じ環境省の資料のため独立した点には数えず、版の経緯の確認用とした。
  - AD-012：主出典 SRC-372 の巻頭サマリー本文（非薬物療法の並び、増悪とアクションプラン、禁煙、吸入指導の新設）を確認し、禁煙支援の裏づけに SRC-4028 を置いた。
- 版の確認結果：
  - 熱中症：環境省「熱中症環境保健マニュアル」の完全版の現行版は 2022 年3月改訂（第9版）で、現在改訂中。総論のみ 2025年7月版が先行公開され、各論は改訂作業中である。日本救急医学会「熱中症診療ガイドライン」は 2024 年版が現行で、2015 年版の I〜III 度に IV 度（と qIV 度）を加えた4分類に変わった。環境省マニュアルの改訂はこの 2024 年版ガイドラインの分類変更を受けたもので、両者の関係は環境省の改訂資料でも明記されている。
  - 敗血症：国際ガイドラインは 2021 年版を PMC 全文で照合した（sources.yaml には 2026 年版が SRC-2187 として登録済み。§(d) 3.）。日本版は 2024 年版（J-SSCG2024）が現行で、2020 年版からの改訂である。
  - 糖尿病：糖尿病診療ガイドラインは 2024 年版が現行（SRC-5940、既存登録と DOI で一致を確認）。
  - COPD：ガイドラインは第6版 2022 が現行（SRC-372、既存登録と一致を確認）。
  - ERAS：主出典・裏づけはいずれも Asia Pac J Oncol Nurs 2022 年の ERAS 特集の論文で、PMC 全文とライセンス表示（CC BY-NC-ND 4.0）を論文ページで確認した。
- 出典の重複照合：sources.yaml 全体と NS1・NS2 の出典表を DOI・PMID で照合した。再利用は SRC-5940（DOI 10.15106/9784524204250）、SRC-961（DOI 10.1002/dmrr.3651、PMID 37302121）、SRC-372、SRC-4028、SRC-4116。新規8件（SRC-7438〜7445）の DOI・PMID は既存登録と重複しない。SRC-7446〜7449 は未使用。
- 既存カードの実在確認：DM 区分（data/facts/DM.yaml に DM-001 以下）、RO-010 と RX-020（data/facts/RO.yaml、RX.yaml）は実在を確認した。AD 区分の既存カードは AD-001〜AD-003、AD-006、AD-007 で、AD-008 以降との番号の重複はない。
- 薬剤名の扱い：AD-010 と AD-009 は個別の薬剤名を扱わないため、国内の承認・保険適用の個別確認は行っていない旨を各カードの uncertainty に書いた。AD-012 は吸入薬の薬効群名のみで、個別製剤の承認・保険適用は未確認である旨を uncertainty に書いた。
- 形式：PMID・DOI は文字列として書いた。YAML のプレーンな値に「 #」を含む表記はない（「J-SSCG2024」等の表記は引用符なしでも安全な範囲に留めた）。フェンスは付けていない。

### パートD2（AD-013〜AD-016）

- 依頼文と規則の確認：`round_NS3_request.md`、リポジトリ `CLAUDE.md` §4（3点確認の数え方：本文で確認する、目次・シラバス・辞典は数えない、同じ団体監修の教科書は合わせて1点、国試の問題と正答は主出典にせず1点まで）、書式の見本 `NS2_nursing.md`（出典表の列、カードの項目構成、condition.region は「日本」、uncertainty に出典内の位置と版の確認を書く書き方）、スキーマ `fact.schema.json`（PMID・DOI は文字列または null、status は draft、verifier は null）を読み、それに倣った。本パートの4件はいずれもガイドライン・法令・公的資料を主出典とする候補で、分割案でも3点の見込み欄は「―」（公表部分・公的資料の本文で構成）とされており、教科書3点確認を要する候補ではなかった。
- 出典の重複照合：`data/sources/sources.yaml` 全体を題名キーワード（「がん疼痛」「脳卒中治療ガイドライン」「大腿骨頚部/転子部」「骨粗鬆症の予防と治療」「診療報酬の算定方法」「排尿自立」「下部尿路」）と DOI・PMID で検索した。脳卒中治療ガイドライン2021〔改訂2025〕＝SRC-4431、大腿骨頚部/転子部骨折診療ガイドライン2021（改訂第3版）＝SRC-5921、骨粗鬆症の予防と治療ガイドライン2025年版＝SRC-1831、診療報酬の算定方法（告示第59号）＝SRC-6101 が登録済みのため再利用した。がん疼痛ガイドライン2020年版、医療用麻薬適正使用ガイダンス令和6年、男性下部尿路症状・前立腺肥大症診療ガイドラインには法令・ガイドラインそのものの既存登録がなかったため、新規 SRC-7450〜7452 を若い順に割り当てた（7453〜7459 は未使用）。
- 版の確認結果：(1) がん疼痛の薬物療法に関するガイドラインは2020年版が現行（出版社ページで発行日2020年7月20日・ISBN 978-4-307-10202-5 を確認し、より新しい版の存在は確認できなかった）。(2) 脳卒中治療ガイドラインは2021〔改訂2025〕（第3版）が現行で、改訂2023への追加改訂であることを解説論文で確認した。(3) 大腿骨頚部/転子部骨折診療ガイドラインは2021年改訂第3版が現行。(4) 骨粗鬆症の予防と治療ガイドラインは2025年版が現行（依頼文の見込みどおり）で、SRC-1831 の書誌と一致した。(5) 医療用麻薬適正使用ガイダンスは令和6年版が現行の公表版である。
- 本文で確認した事項：医療用麻薬適正使用ガイダンス令和6年の本文（レスキュー薬投与後30分から1時間で効果が最大になること、内服1時間後に鎮痛効果と眠気・悪心を確認すること、便秘は日単位で評価すること）を公表 PDF で確認した。排尿ケアチームの構成とマニュアル作成・院内研修の要件は、厚生労働省の令和2年度診療報酬改定資料に引用された施設基準の本文で確認した。男性下部尿路症状・前立腺肥大症診療ガイドラインの2020年修正・追加の公表 PDF（CQ19）で、排尿自立支援加算・外来排尿自立指導料の新設（2020年4月）と残尿測定検査の方法を確認した。AD-016 の早期荷重と二次骨折予防（対側骨折の50％は1年以内、FLS の枠組み）は、同じ主出典で作られた既存カード MS-001・MS-004 が Minds 掲載本文で確認済みの記載に基づく。
- 既存カードの実在確認：`data/facts/` で HC-003（ACP、AD-013 と範囲を分けた）、ST 区分のカード（AD-014 の診断・治療の参照先）、MS-001・MS-004（AD-016 の主出典を共有）、BD 区分のカード（AD-016 の骨粗鬆症薬物治療の参照先）の実在を確認した。
- 薬剤名の注記：AD-013 と AD-016 は薬効群の範囲で述べ個別製剤名を挙げていないため、各カードの uncertainty に国内の承認・保険適用の確認状況（適応を持つ国内承認薬が使われること、個別製剤は添付文書で確認すること）を書いた。AD-014・AD-015 には薬剤名は含まれない。
- 形式の点検：condition.region は全件「日本」、condition.対象 は全件「看護師の学生」（担当指示の指定どおり）。kokushi は全件「看護師国試R5 成人看護学 大項目…」の形で分割案の対応と一致させた。PMID・DOI・PMCID は確認できたものがないため全件 null（文字列で書くべき識別子を推測で埋めていない）。YAML のプレーンな値に「 #」（空白＋#）を含む表記はない。主張文はすべて自作し、ガイドラインの推奨文・表は写していない。数値は出典で確認できたものだけを書いた（NRS の0〜10、レスキュー薬の効果確認の時期、対側大腿骨近位部骨折の50％・1年以内）。
- 件数照合：作成4件（AD-013〜AD-016、欠番なし）、出典表は再利用4件＋新規3件で、全カードの主出典・corroboration の SRC が出典表にあり、「使うカード」はカード側の参照と一致する。

### パートE（AG・MH）

- 法令の現行条文確認：高齢社会対策基本法は e-Gov 法令検索で平成7年法律第129号として、第1条（目的）、第2条（基本理念の3つの社会）、第6条（施策の大綱）、第8条（年次報告）を確認した。高齢者虐待防止法は平成17年法律第124号として、第2条（高齢者65歳以上、養護者、虐待の行為類型）、第5条（早期発見）、第6条（相談・指導・助言）、第7条（通報。重大な危険がある場合は義務、それ以外は努力義務）、第9条（通報を受けた場合の措置）、第11条（立入調査）、第14条（養護者の支援）の構成を、e-Gov の現行条文の解説と厚生労働省資料収載の条文で照合した。いずれも法令名・法律番号は sources.yaml 全体と照合し、既存登録がないことを確認して新規登録した（認知症基本法 SRC-5831 とは別の法律である）。
- 版の確認：高齢社会白書は令和7年版（高齢化率29.3パーセント、令和6年10月1日現在）より新しい令和8年版（高齢化率29.4パーセント、令和7年10月1日現在、総人口1億2,322万人、65歳以上3,622万人、75歳以上2,127万人、令和52年の高齢化率38.7パーセント）が公表済みであることを内閣府の全文で確認し、AG-008 は令和8年版の数値で組んだ。
- 出典の重複照合：sources.yaml 全体と NS1・NS2 の出典表を、法令名（高齢社会対策基本法、高齢者虐待防止法、認知症基本法）、DOI、PMID で照合した。認知症基本法（SRC-5831）、認知症施策推進基本計画（SRC-5832）、認知症施策推進大綱（SRC-6689）、介護保険法（SRC-5803）、出題基準令和5年版（SRC-5410）は既存番号を再利用した。Rubenstein 2001（PMID 11382797）、J Clin Med 2021（PMID 34945154）、Okafor 2023（PMID 37767330）はいずれも sources.yaml に既存登録がなかった。
- 国試の確認：MH-007 の第111回午前第119問は、厚生労働省公表の第111回看護師国家試験の問題と正答で特定し、合格発表の採点除外等の対象（午前第1問・第6問・第34問、午後第7問）に含まれないことを確認した。出典は回ごとに1件（SRC-7470）として登録した。AG-009 の第103回は (d) のとおり未確定部分を残した。
- 既存カードの実在確認：data/facts/AG.yaml に AG-001（フレイル）、AG-005（CGA）の実在を、CD-006（児童虐待、CD.yaml）、MH-003（リカバリーとストレングス、MH.yaml）の実在を確認し、範囲の切り分けを各カードの uncertainty に書いた。
- 書式の点検：カードは NS2_nursing.md と同じ項目構成（id、domain、subdomain、assertion、provenance、uncertainty、curriculum、publication_info）とし、condition.region は日本、condition.対象 は看護師の学生、PMID・DOI は文字列、status は draft、verifier は null とした。YAML のプレーンな値に空白＋シャープを含む表記は使っていない。

### パートF（CD）

- 出典の重複照合：data/sources/sources.yaml 全体（3146件）と NS1・NS2 の出典表を、著者名・題名・DOI・PMID・法令名で検索した。児童福祉法、乳幼児身体発育調査（令和5年）、付き添い実態調査、第112回・第113回・第114回看護師国家試験の問題および正答、Demblon 2023、Birnie 2018、Hodgson 2024、Kurbatfinski 2024 のいずれも既存登録はなく、新規 SRC-7472〜7482 を若い順に割り当てた。SRC-7483 は未使用。
- 識別子の照合：4論文の DOI・PMID・PMCID は NCBI ID Converter と E-utilities、ライセンスは Crossref の登録で確認した（Demblon・Hodgson・Kurbatfinski は CC BY 4.0 で OPEN、Birnie は PMC 本文の表示が Copyright © 2018 The Cochrane Collaboration のため RESTRICTED）。PMID・DOI は文字列で書いた。
- 本文確認の範囲：CD-008 はこども家庭庁「調査結果の概要」PDF の本文（表1〜表3の身体発育値、表9・表10の通過率）と公表ページの用語解説、Kurbatfinski 2024 の PMC 全文。CD-009 は Demblon 2023 の PMC 全文（収載研究数と結論）と Birnie 2018 の PMC 全文（抄録・平易な要約）。CD-010 は Hodgson 2024 の PMC 全文と、こども家庭庁の中間整理 PDF（12医療機関への聞き取りのまとめ）。CD-011 は e-Gov の児童福祉法の現行条文（第6条の2、第19条の2、第19条の3、第19条の22）と北海道の制度案内ページ。
- 国試の確認：3回分とも厚生労働省公表の問題 PDF と正答値表の原典で問題番号と正答を照合した（第112回午前第7問は正答4、第113回午前第56問は正答4、第114回午前第63問は正答1）。採点除外等は各回の合格発表で確認し、第112回は午後第35問・第95問、第113回は午前第5問・第23問・第25問と午後第2問・第11問・第21問、第114回は対象なしで、いずれも本パートで使った問題は含まれない。正答の訂正の公表もなかった（第112回の正誤表は午後第26問の選択肢の表記のみ）。問題文・選択肢の文は写さず、正答の内容だけを自作の文で使った。国試はいずれも主出典にせず裏づけの1点にとどめた。
- 既存カードとの関係：data/facts/CD.yaml の CD-001〜CD-007（CD-004 は欠番）を通読し、本パートの4件はいずれも未収載の題材であることを確認した。CD-011 は CD-005（医療的ケア児支援法）とは制度を分け、その旨を uncertainty に書いた。
- 件数照合：担当候補4件に対し作成4件、作らなかった候補0件、欠番なし。出典表11行とカードの provenance・corroboration の参照先は一致する。

### パートG（MA・HC）

- ガイドラインの版の確認：助産ガイドラインは2024年版が現行（日本助産学会サイトで原版 PDF を公開、ガイドライン本文に2028年改訂予定の記載。ただし MA-008 は欠番のため出典登録はしていない）。産婦人科診療ガイドライン産科編は2026年版が最新で既存 SRC-3161 として登録済みであることを sources.yaml で確認した（NS2 の MA-005 で再利用済み）。婦人科編は「婦人科外来編 2023」が現行版であり、更年期の CQ（CQ407〜412）の存在と内容の要旨を令和7年度厚生労働科学研究費補助金分担研究報告書（厚生労働科学研究成果データベース掲載）の整理で照合した。ホルモン補充療法ガイドラインは日本女性医学学会の2025年版が最新であることを同報告書のガイドライン一覧で確認した。
- 出典の重複照合：sources.yaml 全体と NS2 の出典表を、法令名・資料名・PMID で照合した。再利用は SRC-3534（新生児マススクリーニング審議会資料）、SRC-5835（母子保健法）、SRC-5803（介護保険法）、SRC-5860（地域包括ケアシステム）、SRC-5862（健康保険法）、SRC-506（在宅酸素療法指導管理料）の6件。こども基本法は sources.yaml に既存登録がなかったため新規 SRC-7487 とした。新規出典は SRC-7484〜7493 の10件を若い順に割り当て、未使用番号はない（この範囲外は使っていない）。
- 既存カードの実在確認：HC-001、HC-002、HC-005、HC-007 は data/facts/HC.yaml に、RP-047 は data/facts/RP.yaml に実在を確認した。MA-008〜011、HC-009〜011 が既存カードと重複しないことも MA.yaml・HC.yaml の ID 一覧で確認した。
- 国試の扱い：本パートでは国家試験の問題と正答を3点の1点として使ったカードはない（原典での特定・採点除外確認が完了しなかったため、MA-008 を欠番とした）。国試を主出典にしたカードもない。
- 法令の条文特定：こども基本法（第1条・第3条）、介護保険法（第115条の45・第115条の48）、母子保健法（第10条・第11条・第17条）は e-Gov 法令検索の現行条文で確認した。告示（SRC-7490・SRC-7491）は legal_basis C、政府の公表資料は GOV_JP・legal_basis B、学会のガイドライン・パンフレットは RESTRICTED とした。
- 形式：condition.region は「日本」、condition.対象 は「看護師の学生」で統一した。PMID は文字列で書いた。YAML のプレーンな値に「 #」を含む表記はない。

### 組み立て時の機械チェック（最終ファイルで実施）

- 全カードを1つの ```yaml ブロックにまとめ、パース成功を確認した。スキーマ（schema/fact.schema.json）照合エラーは0件、ID の重複はない。作成37件は受け入れ仕様の目標（19〜40件）の範囲内である。
- 出典表93行（新規70件・再利用23件）とカード側の参照（主出典と corroboration 内の SRC 番号）を相互に照合し、出典表にあって使われていない行、カード側にあって出典表にない番号はいずれもなかった。「使うカード」欄はカード側の実使用から再計算した値と全行一致した。
- 新規出典の番号（SRC-7400〜7499）が sources.yaml に既存登録と重ならないこと、再利用23件がすべて sources.yaml に登録済みであることを確認した。未使用の番号範囲は冒頭の記述と実使用の補集合が一致した。
- condition.region は全件「日本」、condition.対象 は全件「看護師の学生」、kokushi は全件「看護師国試R5 ＋領域名＋大項目」の形で分割案の被覆表の「対応する大項目」と一致し、core_curriculum は全件 null、created は全件 2026-12-07、status は全件 draft であることを確認した。PMID・DOI は文字列または null である。
- 区分をまたいで重複した出典行（SRC-5410、SRC-5803）は書誌内容が同一であることを確認し、1行に統一した。

## 6. 納品前検証の記録（独立検証）

作成と分離して、最終ファイル自体を検証した（2026-12-07）。詳細は検証担当の記録による。

- 重大な食い違いはなかった。カード37件・スキーマエラー0件、欠番1件（MA-008）は §4 と一致し、3点が組めないため作らなかった理由の記録も方針どおりだった。出典表93行（新規70＋再利用23）に重複はなく、カード参照と双方向に整合し、未使用 SRC の冒頭記載は実使用の補集合と完全一致した。region は全件「日本」、対象は全件「看護師の学生」で統一され、kokushi は分割案の被覆表の大項目と一致した。
- 版と書誌は原典で照合し、熱中症（環境省マニュアル2025年7月版＋熱中症診療ガイドライン2024）、脳卒中改訂2025、骨粗鬆症2025年版、がん疼痛2020年版、高齢社会白書 令和8年版の数値はいずれも公表値と一致した。敗血症（AD-010）は SSC 2021 主出典＋日本版2024 裏づけで、SSC 2026 への差し替え要否を §3 で登録側の判断として開示している扱いは妥当だった。
- 国試の spot check（HB-003 第107回午前19問、PP-006 第112回午前17・22問、NA-011 第105回午前19問）は、問題の特定・正答・採点除外の対象外のいずれも厚労省の公表情報と一致した。国試が主出典のカードは0件で、AG-009 が国試を必須の点に数えず別資料3点で組んだ扱いも妥当だった。AD-009（本文照合が済むまで取り込まない条件）と AD-013・AD-014（確認できる範囲への限定）の扱い、NA-011 が Cochrane の結論に忠実で「肺炎を予防できる」と断定していないことも確認した。
- 軽微な修正として、SRC-7440（ERAS 2018）の PMID 30426190 を原典で確認し出典表に記入した。
- 登録時の注記として残すもの：SRC-7486 の正式書名は「ホルモン補充療法ガイドライン 2025年度版」（登録時に原典表記へ寄せる）、SRC-7441（SSC 2021）のライセンス表示の誌面での再確認、再利用行 SRC-5815 のライセンス欄と source_class の不整合（マスター登録由来、登録側へ申し送り）、SRC-7406 の PMID 25083246 と SRC-7428 の PMID 30827125 は本検証の検索範囲では原典ページに到達できず未確認のまま（書誌自体に矛盾はない。登録時の PubMed 照合を申し送る）。

