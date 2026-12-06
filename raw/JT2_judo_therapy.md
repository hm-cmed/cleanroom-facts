# 柔道整復 第2陣（JT2）

分割案 `proposals/new_professions/BATCH2_PROPOSAL2_20261206.md` 第1部と依頼文 `docs/tasks/round_JT2_request.md` に基づく、柔道整復の事実カード第2陣です。対象の接頭辞は JU・JM・JD・JF・JL・JS・JB・JH・JG・JK です。

- 作成したカードは 28 件です（JU 1、JM 1、JD 2、JF 9、JL 5、JS 2、JB 1、JH 1、JG 4、JK 2）。分割案の候補30件のうち、JB-005（冠名包帯法と三角巾）と JH-005（患者支援と自己管理指導）は、本文を読める資料で3点を組めなかったため作らず、欠番にしました（「4. 作らなかった候補」参照）。受け入れ仕様（roundJT2.yaml）の目標件数 12〜32 件の範囲内です。
- 出典は新規 74 件、国家試験 8 件（JT1 の追加分で提案した SRC-6209〜6216 を、今回初めてカードで使用）、既存の再利用 5 件です。新規の出典番号は SRC-7000〜7099 の範囲で、7013、7015〜7019、7037〜7039、7083〜7099 は未使用です。
- 第2陣の決まり（依頼文・CLAUDE.md §4）どおり、3点を組めるものだけを作りました。点に数えたのは、本文を実際に読めた資料（論文・ガイドライン・公的文書の全文、公式ページの本文）と、国家試験の問題と正答（裏づけと3点の1点まで、主出典にしない）だけです。教科書（柔道整復学・理論編／実技編、標準整形外科学、骨折・脱臼、頭部外傷治療・管理のガイドライン、腰痛診療ガイドライン2019 など書籍）は本文を読めないため、点に数えていません。そのため、部位別の骨折・脱臼でも、柔道整復の整復・固定の「型」は、読める資料（国試の正答を含む）で確認できた範囲だけを書き、確認できなかった型や数値は主張に入れず、各カードの uncertainty と「4. 作らなかった候補」に記録しました。数値は3点で一致したときだけ書いています。効果の主張は、臨床研究を出典にできる場合だけ書きました（JH-004）。
- 国家試験の回の出典は、JT1 の追加分で提案した SRC-6208〜6216 の番号を使い、同じ回を二重に登録していません（本回で使ったのは第24・25・27・28・29・31・32・33回で、SRC-6208（第16回）は本回では使っていません）。使う回ごとに、採点除外・正答の訂正の有無を厚生労働省の合格発表ページで確かめ、回・午前午後・問題番号を各カードの uncertainty に書きました。問題文は写していません。
- 組み立ての過程で、パート間で重なった出典番号を付け替えました：パートDの新規出典 SRC-7060〜7077 を SRC-7065〜7082 へずらしました（パートCが SRC-7060〜7064 を使ったため）。内容の対応は変わりません。

## 1. 出典表

### 再利用（既存の登録）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-5456 | 柔道整復師法（昭和45年法律第19号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | JK-006、JU-004 |
| SRC-5902 | 日本整形外科学会・日本リハビリテーション医学会・日本足の外科学会. 関節可動域表示ならびに測定法（2022年4月改訂）. 日本整形外科学会雑誌. 2022;96:75-86 | null | null | ライセンス表示を確認できず | B | RESTRICTED | JD-006 |
| SRC-6200 | 柔道整復研修試験財団 編. 柔道整復師国家試験出題基準 2022年版. 医歯薬出版. 2020年. ISBN 978-4-263-24089-2 | null | null | 書籍（CC 表示なし） | B | RESTRICTED | JD-006 |
| SRC-1789 | 日本整形外科学会・日本腰痛学会 監修、日本整形外科学会診療ガイドライン委員会・腰痛診療ガイドライン策定委員会 編. 腰痛診療ガイドライン2019 改訂第2版. 南江堂. 2019 | null | null | ライセンス表示を確認できず（書籍） | B | RESTRICTED | JG-004（uncertainty で参照） |
| SRC-1921 | 日本脳神経外科学会・日本脳神経外傷学会（監）. 頭部外傷治療・管理のガイドライン 第4版. 医学書院; 2019 | null | null | 学会ガイドライン書籍（CC表示なし） | B | RESTRICTED | JG-003（uncertainty で参照） |

### 国家試験（JT1追加分で提案した番号を今回初めてカードで使用）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-6209 | 厚生労働省. 第24回柔道整復師国家試験 問題および正答番号（2016年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JG-002 |
| SRC-6210 | 厚生労働省. 第25回柔道整復師国家試験 問題および正答番号（2017年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JG-002 |
| SRC-6211 | 厚生労働省. 第27回柔道整復師国家試験 問題および正答番号（2019年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JG-002 |
| SRC-6212 | 厚生労働省. 第28回柔道整復師国家試験 問題および正答番号（2020年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JG-001 |
| SRC-6213 | 厚生労働省. 第29回柔道整復師国家試験 問題および正答番号（2021年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JG-002 |
| SRC-6214 | 厚生労働省. 第31回柔道整復師国家試験 問題および正答番号（2023年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JF-012、JL-004 |
| SRC-6215 | 厚生労働省. 第32回柔道整復師国家試験 問題および正答番号（2024年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JG-001 |
| SRC-6216 | 厚生労働省. 第33回柔道整復師国家試験 問題および正答番号（2025年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JG-002 |

### 新規

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-7000 | 国立がん研究センター希少がんセンター. 骨肉腫（こつにくしゅ）（国立がん研究センター公式ホームページ、2026年11月10日更新） | null | null | 国立がん研究センター公式ホームページのコンテンツ利用ルール（独自の利用条件。政府標準利用規約ではない） | B | RESTRICTED | JG-001 |
| SRC-7001 | Tan JZY, Schlicht SM, Powell GJ, Thomas D, Slavin JL, Smith PJ, Choong PFM. Multidisciplinary approach to diagnosis and management of osteosarcoma - a review of the St Vincent's Hospital experience. Int Semin Surg Oncol. 2006;3:38 | 10.1186/1477-7800-3-38 | 17081310 | CC BY 2.0 | B | OPEN | JG-001 |
| SRC-7002 | Le Saux N; Canadian Paediatric Society, Infectious Diseases and Immunization Committee. Diagnosis and management of acute osteoarticular infections in children. Paediatr Child Health. 2018;23(5):336-343 | 10.1093/pch/pxy049 | 30653632 | Oxford University Press Standard Journals Publication Model（CC表示なし） | B | RESTRICTED | JG-002 |
| SRC-7003 | Long B, Koyfman A, Gottlieb M. Evaluation and Management of Septic Arthritis and its Mimics in the Emergency Department. West J Emerg Med. 2019;20(2):331-341 | 10.5811/westjem.2018.10.40974 | 30881554 | CC BY 4.0 | B | OPEN | JG-002 |
| SRC-7004 | National Institute for Health and Care Excellence. Head injury: assessment and early management. NICE guideline NG232. 2023 | null | null | NICEの公式ガイドライン（ウェブサイトで本文を公開） | B | RESTRICTED | JG-003 |
| SRC-7005 | Traeger A, Buchbinder R, Harris I, Maher C. Diagnosis and management of low-back pain in primary care. CMAJ. 2017;189(45):E1386-E1395 | 10.1503/cmaj.170527 | 29133540 | © 2017 Joule Inc. or its licensors（CC表示なし） | B | RESTRICTED | JG-004 |
| SRC-7006 | 厚生労働省. あん摩業、マッサージ業、指圧業、はり業、きゅう業若しくは柔道整復業又はこれらの施術所に関して広告し得る事項等及び広告適正化のための指導等に関する指針（あはき・柔整広告ガイドライン）（令和7年2月18日、厚生労働省医政局長通知） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JK-006 |
| SRC-7007 | 関東信越厚生局. 保険医療機関等、訪問看護ステーション及び柔道整復師等において不正請求等が行われた場合の取扱いについて（関東信越厚生局ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JK-007 |
| SRC-7008 | 近畿厚生局. 柔道整復施術療養費に関する指導、監査について（集団指導資料、近畿厚生局ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JK-007 |
| SRC-7009 | Australian and New Zealand Concussion Guidelines. Concussion Assessment: Recognise and Assess（ANZ Concussion Guidelines、公式サイト） | null | null | ライセンス表示を確認できず | B | UNKNOWN | JG-003 |
| SRC-7010 | 日本老年医学会. 高齢者災害時医療ガイドライン2011（試作版）の頭部外傷の節 | null | null | ライセンス表示を確認できず（学会の公表資料） | B | RESTRICTED | JG-003 |
| SRC-7011 | Standardized Definition of Red Flags in Musculoskeletal Care: A Comprehensive Review of Clinical Practice Guidelines. Medicina. 2025;61(6):1002 | 10.3390/medicina61061002 | 40572690 | CC BY 4.0（© 2025 by the authors） | F | OPEN | JG-004 |
| SRC-7012 | Casser M, et al. Acute Lumbar Back Pain: Investigation, Differential Diagnosis, and Treatment. Dtsch Arztebl Int. 2016;113(13):223-234 | 10.3238/arztebl.2016.0223 | 27120496 | Dtsch Arztebl Int（PMCで本文を公開。CC表示は未確認） | B | RESTRICTED | JG-004 |
| SRC-7014 | 関東信越厚生局. 柔道整復施術療養費の受領委任の取扱いの中止相当について（令和7年7月1日公表、関東信越厚生局ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JK-007 |
| SRC-7020 | Franssen AJPM, Daemen JHT, Luyten JA, et al. Treatment of traumatic rib fractures: an overview of current evidence and future perspectives. J Thorac Dis. 2024;16(8):5399-5408 | 10.21037/jtd-23-1832 | 39268098 | CC BY-NC-ND 4.0 | B | RESTRICTED | JF-006 |
| SRC-7021 | Dilday J, Haut ER. Rib fractures – Patient education series: understanding trauma and emergency surgery conditions. Trauma Surg Acute Care Open. 2024;9(1):e001622 | 10.1136/tsaco-2024-001622 | 39296596 | CC BY-NC 4.0 | B | RESTRICTED | JF-006 |
| SRC-7022 | DeGenova DT, Spencer P, Kelly B, et al. Rib Fractures: Review of Presentation, Diagnosis, Treatment, and Outcomes. J Am Osteopath Acad Orthop. 2023;7(2) | 10.70709/vt1ttt9nt6 | null | © AOAO（著作権表示あり、CC表示なし） | B | RESTRICTED | JF-006 |
| SRC-7023 | Widnall JC, Dheerendra SK, Malal JJJ, Waseem M. Proximal Humeral Fractures: A Review of Current Concepts. Open Orthop J. 2013;7:361-365 | 10.2174/1874325001307010361 | 24082976 | CC BY-NC 3.0 | B | RESTRICTED | JF-007 |
| SRC-7024 | Younis Z, Hamid MA, Amin J, et al. Proximal Humerus Fractures: A Review of Anatomy, Classification, Management Strategies, and Complications. Cureus. 2024;16(11):e73075 | 10.7759/cureus.73075 | 39640099 | CC BY 4.0 | B | OPEN | JF-007 |
| SRC-7025 | Baker HP, Gutbrod J, Cahill M, Shi L. Optimal Treatment of Proximal Humeral Fractures in the Elderly: Risks and Management Challenges. Orthop Res Rev. 2023;15:129-137 | 10.2147/ORR.S340536 | 37396822 | CC BY-NC 3.0（Dove Medical Press） | B | RESTRICTED | JF-007 |
| SRC-7026 | Gallusser N, Barimani B, Vauclair F. Humeral shaft fractures. EFORT Open Rev. 2021;6(1):24-34 | 10.1302/2058-5241.6.200033 | 33532084 | CC BY-NC 4.0 | B | RESTRICTED | JF-008 |
| SRC-7027 | Persad IJ, Kommu S. U cast or functional bracing following fractures of the shaft of humerus. Emerg Med J. 2007;24(5):361 | 10.1136/emj.2007.048504 | 17452711 | © Emergency Medicine Journal（CC表示なし） | B | RESTRICTED | JF-008 |
| SRC-7028 | Beazley JC, Baraza N, Jordan R, Modi CS. Distal Humeral Fractures-Current Concepts. Open Orthop J. 2017;11:1353-1363 | 10.2174/1874325001711011353 | 29290875 | CC BY 4.0 | B | OPEN | JF-008 |
| SRC-7029 | Holte AJ, Dean RE, Chang G. Distal humerus fractures: review of literature, tips, and tricks. JSES Rev Rep Tech. 2024;4(3):639-646 | 10.1016/j.xrrt.2023.11.004 | 39157236 | CC BY-NC-ND 4.0 | B | RESTRICTED | JF-008 |
| SRC-7030 | Patel DS, Statuta SM, Ahmed N. Common Fractures of the Radius and Ulna. Am Fam Physician. 2021;103(6):345-354 | null | 33719378 | © American Academy of Family Physicians（CC表示なし） | B | RESTRICTED | JF-009 |
| SRC-7031 | Alajmi T. Galeazzi Fracture Dislocations: An Illustrated Review. Cureus. 2020;12(7):e9367 | 10.7759/cureus.9367 | 32850236 | CC BY 4.0 | B | OPEN | JF-009 |
| SRC-7032 | Papaioannou I, Repantis T, Baikousis A, Korovessis P. Adult Monteggia Lesion with Ipsilateral Distal Radius Fracture: A Case Report and Review of the Literature. J Orthop Case Rep. 2018;8(3):77-80 | 10.13107/jocr.2250-0685.1120 | 30584524 | CC BY-NC-SA 3.0 | B | RESTRICTED | JF-009 |
| SRC-7033 | Tysver T, Jawa A. In Brief: Fractures in Brief: Scaphoid Fractures. Clin Orthop Relat Res. 2010;468(9):2553-2555 | 10.1007/s11999-010-1261-4 | 20162385 | © The Association of Bone and Joint Surgeons（CC表示なし） | B | RESTRICTED | JF-010 |
| SRC-7034 | Hussain MH, Ghaffar A, Choudry Q, Iqbal Z, Khan MN. Management of Fifth Metacarpal Neck Fracture (Boxer's Fracture): A Literature Review. Cureus. 2020;12(7):e9442 | 10.7759/cureus.9442 | 32864266 | CC BY 4.0 | B | OPEN | JF-010 |
| SRC-7035 | Chen F, Kalainov DM. Phalanx fractures and dislocations in athletes. Curr Rev Musculoskelet Med. 2017;10(1):10-16 | 10.1007/s12178-017-9378-7 | 28185123 | © Springer Science+Business Media（CC表示なし） | B | RESTRICTED | JF-010 |
| SRC-7036 | Cheung K, Hatchell A, Thoma A. Approach to traumatic hand injuries for primary care physicians. Can Fam Physician. 2013;59(6):614-618 | null | 23766041 | © The College of Family Physicians of Canada（CC表示なし） | B | RESTRICTED | JF-010 |
| SRC-7040 | Maffulli N, Aicale R. Proximal Femoral Fractures in the Elderly: A Few Things to Know, and Some to Forget. Medicina (Kaunas). 2022;58(10):1314 | 10.3390/medicina58101314 | 36295475 | CC BY 4.0 | B | OPEN | JF-011 |
| SRC-7041 | Uransilp N, Muengtaweepongsa S, Chanalithichai N, et al. Fat Embolism Syndrome: A Case Report and Review Literature. Case Rep Med. 2018;2018:1479850 | 10.1155/2018/1479850 | 29853905 | Creative Commons Attribution License（CC BY） | B | OPEN | JF-011 |
| SRC-7042 | Shaikh N, Parchani A, Bhat V, et al. Fat embolism syndrome: Clinical and imaging considerations: Case report and review of literature. Indian J Crit Care Med. 2008;12(1):32-36 | 10.4103/0972-5229.40948 | 19826589 | Creative Commons Attribution License（CC BY） | B | OPEN | JF-011 |
| SRC-7043 | Aleisawi H, Alsager G, Pasha A. Is It Compartment Syndrome? Two Case Reports and Literature Review. Cureus. 2021;13(10):e19083 | 10.7759/cureus.19083 | 34824949 | CC BY 4.0 | B | OPEN | JF-012 |
| SRC-7044 | Taylor RM, Sullivan MP, Mehta S. Acute compartment syndrome: obtaining diagnosis, providing treatment, and minimizing medicolegal risk. Curr Rev Musculoskelet Med. 2012;5(3):206-213 | 10.1007/s12178-012-9126-y | 22644598 | PMC 収載は著者原稿（CC 表示なし） | B | RESTRICTED | JF-012 |
| SRC-7045 | Chng E, Satkunanantham M, Kang YC, Sechachalam S. Compartment Syndrome following Intramedullary Nail Fixation in Closed Tibial Shaft Fractures. Malays Orthop J. 2023;17(2):28-34 | 10.5704/MOJ.2307.005 | 37583522 | Creative Commons Attribution License（CC BY） | B | OPEN | JF-012 |
| SRC-7046 | Lampridis V, Gougoulias N, Sakellariou A. Stability in ankle fractures: Diagnosis and treatment. EFORT Open Rev. 2018;3(5):294-303 | 10.1302/2058-5241.3.170057 | 29951269 | CC BY-NC 4.0 | B | RESTRICTED | JF-013 |
| SRC-7047 | Khare R, Kumar N, Arora NC. Pott's Fracture. Med J Armed Forces India. 1999;55(4):335-338 | 10.1016/S0377-1237(17)30366-0 | 28790604 | ライセンス表示を確認できず（雑誌論文） | B | RESTRICTED | JF-013 |
| SRC-7048 | Madeley NJ, Srinivasan CM, Crandall JR. Retrospective Analysis of Malleolar Fractures in an Impact Environment. Annu Proc Assoc Adv Automot Med. 2004;48:235-248 | null | 15319128 | © AAAM 2004（CC 表示なし） | B | RESTRICTED | JF-013 |
| SRC-7049 | Dunoski B. Imaging the Pediatric Athlete: Acute and Stress Skeletal Injuries. Mo Med. 2018;115(4):362-367 | null | 30228766 | ライセンス表示を確認できず（雑誌論文、PMC 収載） | B | RESTRICTED | JF-014 |
| SRC-7050 | Naik P. Remodelling in Children's Fractures and Limits of Acceptability. Indian J Orthop. 2021;55(3):549-559 | 10.1007/s43465-020-00320-2 | 33995859 | © Indian Orthopaedics Association 2021（CC 表示なし） | B | RESTRICTED | JF-014 |
| SRC-7051 | Nellans KW, Chung KC. Pediatric Hand Fractures. Hand Clin. 2013;29(4):569-578 | 10.1016/j.hcl.2013.08.009 | 24209954 | PMC 収載は著者原稿（CC 表示なし） | B | RESTRICTED | JF-014 |
| SRC-7052 | Redjil N, Dabire MN, Weber P. Open elbow dislocation associated with distal ischemia in children about one case and review of the literature. Pan Afr Med J. 2015;21:128 | 10.11604/pamj.2015.21.128.6553 | 26327965 | Creative Commons Attribution License（CC BY） | B | OPEN | JL-004 |
| SRC-7053 | Skelley NW, McCormick JJ, Smith MV. In-game Management of Common Joint Dislocations. Sports Health. 2014;6(3):246-255 | 10.1177/1941738113499721 | 24790695 | © The Author(s)（CC 表示を確認できず） | B | RESTRICTED | JL-004、JL-006、JL-007 |
| SRC-7054 | Okoje VN, Aladelusi TO, Abimbola TA. Managing Temporomandibular Joint Dislocation in Ibadan: A Review of 11 Cases. Ann Ibadan Postgrad Med. 2017;15(2):96-102 | null | 29556163 | CC BY-NC 3.0 | B | RESTRICTED | JL-005 |
| SRC-7055 | Oliphant R, Key B, Dawson C. Bilateral temporomandibular joint dislocation following pulmonary function testing: a case report and review of closed reduction techniques. BMJ Case Rep. 2009;2009:bcr10.2008.1130 | 10.1136/bcr.10.2008.1130 | 21686453 | © BMJ Publishing Group 2009（CC 表示なし） | B | RESTRICTED | JL-005 |
| SRC-7056 | Prechel U, Ottl P, Ahlers OM, Neff A. The Treatment of Temporomandibular Joint Dislocation. Dtsch Arztebl Int. 2018;115(5):59-64 | 10.3238/arztebl.2018.0059 | 29439762 | ライセンス表示を確認できず（雑誌論文、PMC 収載） | B | RESTRICTED | JL-005 |
| SRC-7057 | Elfar J, Mann T. Fracture-dislocations of the Proximal Interphalangeal Joint. J Am Acad Orthop Surg. 2013;21(2):88-98 | 10.5435/JAAOS-21-02-88 | 23378372 | PMC 収載は著者原稿（CC 表示なし） | B | RESTRICTED | JL-006 |
| SRC-7058 | Shenouda S, Means O, Fahrenkopf M, et al. Irreducible Proximal Interphalangeal Joint Dislocation. Eplasty. 2024;24:QA1 | null | 38501144 | © HMP Global（CC 表示なし） | B | RESTRICTED | JL-006 |
| SRC-7059 | Abelleyra Lastoria DA, Kenny B, Dardak S, et al. Is the patella apprehension test a valid diagnostic test for patellar instability? A systematic review. J Orthop. 2023;42:54-62 | 10.1016/j.jor.2023.07.005 | 37483643 | CC BY 4.0 | B | OPEN | JL-007 |
| SRC-7060 | Vermeulen D, van der Valk MR, Kaas L. Plaster, splint, brace, tape or functional mobilization after first-time patellar dislocation: what's the evidence? EFORT Open Rev. 2019;4(3):110-114 | 10.1302/2058-5241.4.180016 | 30993012 | CC BY-NC 4.0 | B | RESTRICTED | JL-007 |
| SRC-7061 | Godfrey AD, Hindi F, Ettles C, et al. Acute Thrombotic Occlusion of the Popliteal Artery following Knee Dislocation: A Case Report of Management, Local Unit Practice, and a Review of the Literature. Case Rep Surg. 2017;2017:5346457 | 10.1155/2017/5346457 | 28246569 | Creative Commons Attribution License（CC BY） | B | OPEN | JL-008 |
| SRC-7062 | Feliciano DV. Blunt injury to the popliteal artery. Trauma Surg Acute Care Open. 2018;3(1):e000215 | 10.1136/tsaco-2018-000215 | 30246153 | CC BY-NC 4.0 | B | RESTRICTED | JL-008 |
| SRC-7063 | Hundersmarck D, Hietbrink F, Leenen LPH, et al. Blunt popliteal artery injury following tibiofemoral trauma: vessel-first and bone-first strategy. Eur J Trauma Emerg Surg. 2022;48(2):1045-1053 | 10.1007/s00068-021-01632-0 | 33743028 | CC BY 4.0 | B | OPEN | JL-008 |
| SRC-7064 | Reichert ILH, Ganeshamoorthy S, Aggarwal S, Arya A, Sinha J. Dislocations of the elbow—An instructional review. J Clin Orthop Trauma. 2021;21:101484 | 10.1016/j.jcot.2021.101484 | 34367909 | ライセンス表示を確認できず（雑誌論文、PMC 収載） | B | RESTRICTED | JL-004 |
| SRC-7065 | Jain DK, Amaravati R, Sharma G. Evaluation of the clinical signs of anterior cruciate ligament and meniscal injuries. Indian J Orthop. 2009;43(4):375-378 | 10.4103/0019-5413.55466 | 19838388 | Creative Commons Attribution License（PMCの掲載ページの表示） | B | OPEN | JS-004 |
| SRC-7066 | Shekarchi B, Panahi A, Raeissadat SA, Maleki N, Nayebabbas S, Farhadi P. Comparison of Thessaly Test with Joint Line Tenderness and McMurray Test in the Diagnosis of Meniscal Tears. Malays Orthop J. 2020;14(2):94-100 | 10.5704/MOJ.2007.018 | 32983383 | © Malaysian Orthopaedic Association（CC表示なし） | B | RESTRICTED | JS-004 |
| SRC-7067 | Blyth M, Anthony I, Francq B, Brooksbank K, Downie P, Powell A, Jones B, MacLean A, McConnachie A, Norrie J. Diagnostic accuracy of the Thessaly test, standardised clinical history and other clinical examination tests (Apley's, McMurray's and joint line tenderness) for meniscal tears in comparison with magnetic resonance imaging diagnosis. Health Technol Assess. 2015;19(62):1-62 | 10.3310/hta19620 | 26243431 | ライセンス表示を確認できず（NIHR Health Technology Assessment programme の報告書） | B | RESTRICTED | JS-004 |
| SRC-7068 | Bussières AE, Stewart G, Al-Zoubi F, Decina P, Descarreaux M, Hayden J, Hendrickson B, Hincapié C, Pagé I, Passmore S, Srbely J, Stupar M, Weisberg J, Ornelas J. The Treatment of Neck Pain-Associated Disorders and Whiplash-Associated Disorders: A Clinical Practice Guideline. J Manipulative Physiol Ther. 2016;39(8):523-564.e27 | 10.1016/j.jmpt.2016.08.007 | 27836071 | © National University of Health Sciences（CC表示なし） | B | RESTRICTED | JS-005 |
| SRC-7069 | Côté P, Wong JJ, Sutton D, Shearer HM, Mior S, Randhawa K, et al. Management of neck pain and associated disorders: A clinical practice guideline from the Ontario Protocol for Traffic Injury Management (OPTIMa) Collaboration. Eur Spine J. 2016;25(7):2000-2022 | 10.1007/s00586-016-4467-7 | 26984876 | © Springer-Verlag Berlin Heidelberg（CC表示なし） | B | RESTRICTED | JS-005 |
| SRC-7070 | IMMEX. Neck pain and whiplash (work-related) — clinical guideline（IMMEX practice guidelines のウェブページ） | null | null | ライセンス表示を確認できず（ガイドラインの公式ページ） | B | RESTRICTED | JS-005 |
| SRC-7071 | Boyd AS, Benjamin HJ, Asplund C. Splints and Casts: Indications and Methods. Am Fam Physician. 2009;80(5):491-499 | null | 19725490 | © American Academy of Family Physicians（CC表示なし） | B | RESTRICTED | JB-004、JD-005 |
| SRC-7072 | University of Hawai'i. Case-Based Pediatrics 教材の副子（splinting）の章（ウェブ教材） | null | null | ライセンス表示なし（大学のウェブ教材） | B | RESTRICTED | JB-004 |
| SRC-7073 | 富士市. FIRST AID HANDBOOK いざというときの 〜簡易版 応急手当と搬送方法〜（日本赤十字社編「赤十字救急法講習教本」を出典とする市公表のハンドブック） | null | null | 地方自治体の公表資料（富士市ホームページ） | B | GOV_JP | JB-004、JD-005 |
| SRC-7074 | Ardern CL, Glasgow P, Schneiders A, Witvrouw E, Clarsen B, Cools A, Gojanovic B, Griffin S, Khan KM, Moksnes H, Mutch SA, Phillips N, Reurink G, Sadler R, Silbernagel KG, Thorborg K, Wangensteen A, Wilk KE, Bizzini M. 2016 Consensus statement on return to sport from the First World Congress in Sports Physical Therapy, Bern. Br J Sports Med. 2016;50(14):853-864 | 10.1136/bjsports-2016-096278 | 27226389 | British Journal of Sports Medicine（CC表示を確認できず） | B | RESTRICTED | JH-004 |
| SRC-7075 | Hübscher M, Zech A, Pfeifer K, Hänsel F, Vogt L, Banzer W. Neuromuscular training for sports injury prevention: a systematic review. Med Sci Sports Exerc. 2010;42(3):413-421 | 10.1249/MSS.0b013e3181b88d37 | 19952811 | © American College of Sports Medicine（CC表示なし） | B | RESTRICTED | JH-004 |
| SRC-7076 | Zech A, Hübscher M, Vogt L, Banzer W, Hänsel F, Pfeifer K. Balance training for neuromuscular control and performance enhancement: a systematic review. J Athl Train. 2010;45(4):392-403 | 10.4085/1062-6050-45.4.392 | 20617915 | Journal of Athletic Training（PMC掲載、CC表示を確認できず） | B | RESTRICTED | JH-004 |
| SRC-7077 | Pirker W, Katzenschlager R. Gait disorders in adults and the elderly: A clinical guide. Wien Klin Wochenschr. 2017;129(3-4):81-95 | 10.1007/s00508-016-1096-4 | 27770207 | CC BY 4.0（© The Author(s) 2016、Springer のオープンアクセス） | B | OPEN | JM-003 |
| SRC-7078 | Salzman B. Gait and balance disorders in older adults. Am Fam Physician. 2010;82(1):61-68 | null | 20590073 | © American Academy of Family Physicians（CC表示なし） | B | RESTRICTED | JM-003 |
| SRC-7079 | The Pediatric Hip Physical Exam. Curr Rev Musculoskelet Med. 2025;18(4):103-114 | 10.1007/s12178-025-09945-y | 39862342 | ライセンス表示を確認できず（PMC掲載） | B | RESTRICTED | JM-003 |
| SRC-7080 | 厚生労働省. 第91回労働政策審議会労働条件分科会労災保険部会 議事録（日本柔道整復師会の説明を含む、厚生労働省ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JU-004 |
| SRC-7081 | 公益社団法人栃木県柔道整復師会. 会報 Vol.344（令和3年5月1日発行、栃木県柔道整復師会創立100周年の記事に柔道整復の歴史の記述を含む） | null | null | 職能団体の公表資料（CC表示なし） | B | RESTRICTED | JU-004 |
| SRC-7082 | 日本赤十字社. 応急手当（同社ホームページに掲載された止血法・骨折の手当・包帯の解説。2013年11月時点の掲載内容で確認） | null | null | 日本赤十字社の公表資料（CC表示なし） | B | RESTRICTED | JD-005 |

## 2. カード

```yaml
- id: JU-004
  domain: JU
  subdomain: 歴史
  assertion:
    plain_statement_ja: 柔道整復は、日本の武術である柔術のうち、負傷した者を手当てする技である活法に由来するとされ、人を傷つける殺法と対をなすものと説明される。大正9年（1920年）に内務省令の改正によって「柔道整復術」の名称で公認され、業務が復活した。戦後はあん摩・はり・きゅうなどと一つの法律の下に置かれていたが、昭和45年（1970年）に単行法として柔道整復師法（昭和45年法律第19号）が制定され、免許による資格の制度が置かれた。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7080
    source: 厚生労働省. 第91回労働政策審議会労働条件分科会労災保険部会 議事録（日本柔道整復師会の説明を含む）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/stf/newpage_15760.html
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7081（栃木県柔道整復師会の会報。大正9年の柔道整復術公認と、昭和45年3月31日に柔道整復師法が国会で可決成立した経緯）、SRC-5456（柔道整復師法。昭和45年法律第19号として制定された現行法そのもの）
  uncertainty: 3点で一致を確認（検証メモ参照）。活法・殺法の説明と大正9年の公認、昭和45年の単行法制定は、厚生労働省の審議会議事録に収められた日本柔道整復師会の説明（SRC-7080）と、県柔道整復師会の会報の歴史の記事（SRC-7081）の2点で一致し、法律の制定そのものは現行法の法令番号（SRC-5456）で確かめた。日本柔道整復師会本体の公式サイトの沿革ページは本文を直接読めなかったため点に数えていない（未解決事項参照）。
  curriculum:
    kokushi: 柔道整復師国試2022 必修1 柔道整復師のプロフェッショナリズム／柔道整復理論 総論1 業務
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JM-003
  domain: JM
  subdomain: 異常歩行
  assertion:
    plain_statement_ja: 異常歩行は、歩き方の特徴から型を見分ける。疼痛性跛行は痛みを避ける歩き方で、痛い側の立脚期が短くなる。トレンデレンブルグ歩行は股関節の外転機構が弱いときにみられ、片脚で立つと反対側の骨盤が下がり、体幹が支持側へ傾いて代償する。両側の外転機構が弱いと、体が左右に揺れるよちよち歩行（動揺歩行）になる。鶏歩は足の下垂のために足先を引きずらないよう膝と股を高く上げる歩き方で、失調性歩行は支持基底面が広くふらつく歩き方、パーキンソン歩行は前傾姿勢で小刻みにすり足で歩く歩き方である。歩行の観察では、立脚期と遊脚期の左右差、骨盤と体幹の動き、歩幅と歩行速度を合わせて確かめる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7077
    source: 'Pirker W, Katzenschlager R. Gait disorders in adults and the elderly: A clinical guide. Wien Klin Wochenschr. 2017;129(3-4):81-95'
    doi: 10.1007/s00508-016-1096-4
    pmid: '27770207'
    pmcid: PMC5318488
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5318488/
    source_license: CC BY 4.0（© The Author(s) 2016）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7078（Salzman 2010。高齢者の歩行パターンの表で疼痛性跛行などの型と特徴を示す）、SRC-7079（小児の股関節診察の総説。疼痛性跛行は患側の立脚期が短くなり、トレンデレンブルグ歩行では遊脚側の骨盤が下がり、両側ではよちよち歩行になる）、KN-001（歩行周期そのものは既存カードを参照）
  uncertainty: 3点で一致を確認（検証メモ参照）。歩行周期そのものは KN-001 を参照し、本カードは異常の型の見分けに限る。各型の原因疾患の列挙は資料間で範囲が異なるため、主張には特徴と代表的な成り立ちだけを書いた。
  curriculum:
    kokushi: 柔道整復師国試2022 運動学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-005
  domain: JD
  subdomain: 救急法
  assertion:
    plain_statement_ja: 外傷の現場での応急手当は、出血の止血、骨折・脱臼・捻挫の固定と安静を基本に進める。出血は、清潔なガーゼや布を傷口に当てて直接強く圧迫する直接圧迫止血が基本で、患部を心臓より高い位置に保つ。骨折が疑われる場合は骨折として扱い、骨折部と近くの関節を動かさず、骨折部の上下の関節を含む長さの副子で、変形を無理に戻さずそのままの状態で固定する。捻挫・脱臼では、患部を動かさず安静にし、冷やし、軽く圧迫し、心臓より高く保つ。固定した後は末梢の循環の状態を観察し、多量の出血や意識の異常がある場合は直ちに救急へつなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7073
    source: 富士市. FIRST AID HANDBOOK いざというときの 〜簡易版 応急手当と搬送方法〜（出典：日本赤十字社編「赤十字救急法講習教本」）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.city.fuji.shizuoka.jp/documents/33/rn2ola000001k6uu_1.pdf
    source_license: 地方自治体の公表資料（富士市ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7082（日本赤十字社の応急手当の解説。直接圧迫止血が最も基本的で確実な方法であること、骨折は疑わしければ骨折として手当てし患部を固定すること、固定後は保温し末梢を観察できるようにすること）、SRC-7071（Boyd ら 2009。固定の前後に皮膚と神経血管の状態を評価すること）、NT-001（一次救命処置は既存カードを参照）、EV-016（生命を脅かす外出血のコントロールは既存カードを参照）
  uncertainty: 3点で一致を確認（検証メモ参照）。SRC-5864（JRC蘇生ガイドライン2025）は書籍で本文を読めないため点に数えず、本カードでは使っていない。ショックへの対応は、本文を読めた資料では「保温と観察」の範囲までしか一致を確認できなかったため、主張には体位や輸液などの具体策を含めていない（未解決事項参照）。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論11 初期の施術
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-006
  domain: JD
  subdomain: 関節可動域の測定と記録
  assertion:
    plain_statement_ja: 関節可動域の測定値は、基本肢位を0度として表示する。測定は原則として他動運動による測定値を表記し、自動運動による測定値を用いる場合はその旨を明記し、測定値を括弧で囲んで表示するか「自動」などと書き添える。角度計は十分な長さの柄がついているものを用い、通常は5度刻みで測定し、基本軸と移動軸の交点に角度計の中心を合わせる。異なる肢位で測定した場合はその肢位を具体的に書き、症例によって異なる測定法を用いた場合や可動域に影響する特記すべき事項がある場合も、測定値とともに併記する。柔道整復の診察では、この決まりに従って測定し、測定値と併記すべき事項を記録に残す。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5902
    source: 日本整形外科学会・日本リハビリテーション医学会・日本足の外科学会. 関節可動域表示ならびに測定法（2022年4月改訂）. 日本整形外科学会雑誌. 2022;96:75-86
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: ライセンス表示を確認できず
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6200（出題基準2022年版 柔道整復理論（総論）2 運動器損傷の診察。計測が診察の項目に含まれる）
  uncertainty: 出典内の位置：関節可動域表示ならびに測定法（2022年4月改訂）の I（原則）：2 基本肢位、4 関節可動域の測定方法（原則として他動運動による測定値を表記すること、角度計と5度刻みの測定、基本軸・移動軸）、5 測定値の表示（基本肢位を0度とすること、自動運動の測定値の併記方法、異なる肢位や特記事項の併記）。本文は公表された全文で確認した（2026-12-07）。主出典が公的な測定法の文書であるため3点確認は要しない。記録の進め方については、出題基準2022年版で計測が運動器損傷の診察の項目に含まれることで補った。各関節の参考可動域の数値は本カードには書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論（総論）2 運動器損傷の診察
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-006
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 肋骨骨折の診察では、骨折部の限局した圧痛、深呼吸や咳で強まる疼痛、皮下出血や軋轢音の有無を確かめ、あわせて呼吸の状態と血中酸素飽和度を観察する。複数の肋骨が折れて胸壁の一部が呼吸と逆の動きをする（奇異性運動）場合はフレイルチェストを疑う。単純X線では見逃されることがあるため、画像ではCTが最も骨折を捉えやすいとされる。肋骨骨折は整復や胸郭の締め付けによる固定の対象ではなく、保存療法の中心は呼吸を妨げないように痛みを抑えることであり、胸壁が不安定な場合の手術的な固定は医師が判断する。柔道整復では、所見と呼吸状態の確認を行い、呼吸の異常や多発骨折が疑われる場合は医師の診察につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7020
    source: 'Franssen AJPM, et al. Treatment of traumatic rib fractures: an overview of current evidence and future perspectives. J Thorac Dis. 2024'
    doi: 10.21037/jtd-23-1832
    pmid: '39268098'
    pmcid: PMC11388240
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11388240/
    source_license: CC BY-NC-ND 4.0
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7021
    - SRC-7022
  uncertainty: 3点で一致を確認：SRC-7020（J Thorac Dis 2024、本文）で、単純X線で約半数が見逃されること、CTが最も実用的で感度が高いこと、フレイルチェストや胸壁不安定では手術的固定が適応になり得ること、保存療法の中心が鎮痛であることを確認した。SRC-7021（Trauma Surg Acute Care Open 2024、本文）で、運動・咳・深呼吸で痛みが強まること、呼吸への影響と酸素飽和度の確認、画像（X線・CT）による診断を確認した。SRC-7022（J Am Osteopath Acad Orthop 2023、本文）で、限局した圧痛・皮下出血・軋轢音、フレイルチェストの奇異性運動、CTが検出の標準であることを確認した。柔道整復の教科書にある胸郭の固定帯（バストバンド等）による固定の型は、本文を読めた資料では裏づけられなかったため主張に入れていない。SRC-7022 は PubMed 収載を確認できなかったため PMID は null とした。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-007
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 上腕骨近位部骨折（外科頸を含む）の診察では、受傷のいきさつ（転倒して手や肘をついたかを含む）と肩の疼痛・腫脹・皮下出血を確かめ、皮膚の状態と肩関節脱臼の合併の有無を観察する。神経・血管の確認では、外科頸の近くを通る腋窩神経（三角筋の収縮と肩の外側の感覚）を中心に、腕神経叢の症状と末梢の脈拍を確かめて記録する。画像は肩の複数の方向のX線が基本で、骨折の形が複雑な場合はCTが助けになる。転位の小さい骨折では、三角巾やスリングで短期間固定する保存療法が基本となり、開放骨折、血管損傷、脱臼を伴う骨折などは医師による手術の判断につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7023
    source: 'Widnall JC, et al. Proximal Humeral Fractures: A Review of Current Concepts. Open Orthop J. 2013'
    doi: 10.2174/1874325001307010361
    pmid: '24082976'
    pmcid: PMC3785034
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3785034/
    source_license: CC BY-NC 3.0
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7024
    - SRC-7025
  uncertainty: 3点で一致を確認：SRC-7023（Open Orthop J 2013、本文）で、受傷機転の聴取、皮膚の状態、脱臼合併の臨床所見、神経血管状態（腋窩神経・腕神経叢）の記録、転位の小さい骨折へのスリング様の短期間固定による保存療法、開放骨折・血管損傷・脱臼合併が手術適応の判断材料になることを確認した。SRC-7024（Cureus 2024、本文）で、評価は神経・血管の確認（特に腋窩神経）が要ること、画像は複数の標準方向が基本で複雑な場合に追加の画像を用いること、安定した骨折は保存療法の対象になることを確認した。SRC-7025（Orthop Res Rev 2023、本文）で、三角筋の働きに注目した腋窩神経の確認、末梢脈拍の触知、X線の複数方向（正面・Y・腋窩方向）とCTの位置づけ、転位の小さい高齢者ではスリング固定による非手術療法が基本になることを確認した。外転型・内転型といった型ごとの整復・固定の肢位は、本文を読めた資料で確認できなかったため主張に入れていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-008
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 上腕骨骨幹部骨折の診察では、疼痛・腫脹・変形と皮膚の損傷の有無を確かめ、橈骨神経の働き（手関節と手指の伸展）と橈骨・尺骨動脈の拍動を確認して記録する。橈骨神経の確認は、整復や固定などの操作の前後でも繰り返す。画像は上腕骨の正面・側面のX線が基本である。固定は、はじめにU字型の副子や肘上までのギプスで固定し、その後に機能的装具へ移る保存的な進め方が用いられる。遠位部骨折では、肘の正面・側面のX線に加えて、関節内の粉砕が疑われる場合はCTで骨折の形を確かめ、尺骨神経の症状の有無を記録する。遠位部骨折の非手術的な固定は転位のない・小さいものに限られ、多くは医師による手術の判断につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7026
    source: Gallusser N, Barimani B, Vauclair F. Humeral shaft fractures. EFORT Open Rev. 2021
    doi: 10.1302/2058-5241.6.200033
    pmid: '33532084'
    pmcid: PMC7845564
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7845564/
    source_license: CC BY-NC 4.0
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7027
    - SRC-7028
    - SRC-7029
  uncertainty: 骨幹部は2点、遠位部は2点で一致を確認し、神経確認を操作の前後で行う点は骨幹部の資料で確かめた。SRC-7026（EFORT Open Rev 2021、本文）で、疼痛・腫脹・変形、皮膚の確認、橈骨神経機能の記録と操作前後の再確認、橈骨・尺骨動脈の拍動、正面・側面X線、初期のU字副子・肘上ギプスから機能的装具へ進む保存療法の流れを確認した。SRC-7027（Emerg Med J 2007、本文）で、U字副子と機能的装具のどちらも骨幹部骨折の固定に用いられることを確認した。遠位部は SRC-7028（Open Orthop J 2017、本文）で、X線とCT（3次元再構成）による評価、非手術療法は転位のないもの等に限られ一時的な副子固定にとどまることを確認し、SRC-7029（JSES Rev Rep Tech 2024、本文）で、肘の正面・側面X線、関節内粉砕へのCT、非手術療法は安定して転位の小さいものに限られること、尺骨神経への配慮が治療上の論点になることを確認した。三角筋付着部より近位・遠位で固定肢位を変えるといった教科書の型は、本文を読めた資料で確認できなかったため主張に入れていない。橈骨神経障害の病態そのものは医学カード（末梢神経損傷の既存カード）を参照する範囲とし、本カードでは確認の進め方に限った。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-009
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 前腕骨骨幹部骨折の診察では、受傷のいきさつと、疼痛・腫脹・変形、前腕の回内・回外の制限を確かめ、皮膚の損傷、神経・血管の状態、前腕の区画の張りを観察する。橈骨と尺骨は輪の関係にあるため、一方の骨折を見つけても、肘関節と手関節を含めてもう一方の骨折や脱臼がないかを確かめる。尺骨の近位の骨折に橈骨頭の脱臼を伴うものがMonteggia骨折脱臼、橈骨の遠位寄りの骨幹部骨折に遠位橈尺関節の脱臼を伴うものがGaleazzi骨折脱臼である。応急の固定にはシュガートング副子が用いられ、両骨の骨幹部骨折は成人では手術による整復・固定の判断につなげることが多い。尺骨骨幹部の単独骨折では、転位や角度が小さいものは副子や装具による保存的な固定で扱われることがある。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7030
    source: Patel DS, Statuta SM, Ahmed N. Common Fractures of the Radius and Ulna. Am Fam Physician. 2021
    doi: null
    pmid: '33719378'
    pmcid: null
    url: http://aafp.org/afp/2021/0315/p345.pdf
    source_license: © American Academy of Family Physicians（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7031
    - SRC-7032
  uncertainty: 3点で一致を確認：SRC-7030（Am Fam Physician 2021、本文）で、受傷機転（手をついた転倒、尺骨骨幹部への直達外力）、神経血管障害や皮膚損傷の確認、X線2方向による評価、両骨骨幹部の骨折は整復後にシュガートング副子で固定し手術につなげること、尺骨骨幹部の単独骨折は転位・角度の程度で固定か手術かを分けることを確認した。SRC-7031（Cureus 2020、本文）で、Galeazzi骨折脱臼の定義（橈骨遠位寄りの骨幹部骨折と遠位橈尺関節脱臼）、診察での変形・腫脹・圧痛と神経血管の確認、X線は手関節・前腕・肘を含めることを確認した。SRC-7032（J Orthop Case Rep 2018、本文と文献レビュー）で、Monteggia骨折脱臼の定義（尺骨近位の骨折と橈骨頭脱臼）、見落としを避けるため手関節と肘を含む前腕全体のX線が要ることを確認した。転位や角度の具体的な数値の基準は SRC-7030 にしか出ないため、3点で一致した数値として主張に入れていない。前腕の回旋を保つ整復の型は、本文を読めた資料で確認できなかったため主張に入れていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-010
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 手の骨折の診察では、受傷のいきさつを聞き、健側と比べて変形・回旋のずれ・腫脹を観察し、腱の働きと神経・血管の状態（毛細血管の再充満や感覚を含む）を確かめる。手根骨では舟状骨骨折が代表的で、手をついて転倒したあとの解剖学的嗅ぎタバコ窩の圧痛や母指への軸圧で痛む場合は、X線で骨折が写らなくても母指を含む副子（母指スパイカ）で固定して経過を確かめる。中手骨頸部の骨折（第5中手骨に多いボクサー骨折）では、拳による皮膚の損傷と回旋のずれを確認し、転位のないものは尺側の溝型副子や隣の指と一緒に固定するバディテーピングで固定する。指骨の骨折では、爪の向きと指を曲げたときの指尖の向きで回旋のずれを確かめ、転位のない関節外骨折は副子やバディテーピングで固定し、整復のあとはX線で位置を確かめる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7033
    source: 'Tysver T, Jawa A. In Brief: Fractures in Brief: Scaphoid Fractures. Clin Orthop Relat Res. 2010'
    doi: 10.1007/s11999-010-1261-4
    pmid: '20162385'
    pmcid: PMC2919863
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2919863/
    source_license: © The Association of Bone and Joint Surgeons（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7034
    - SRC-7035
    - SRC-7036
  uncertainty: 部位ごとに2点以上、全体で4点の一致を確認：舟状骨は SRC-7033（Clin Orthop Relat Res 2010、本文）で、手をついた転倒で評価すること、嗅ぎタバコ窩の圧痛と母指への軸圧痛が手がかりになること、X線で写らず臨床的に疑わしい場合は短腕の母指スパイカ副子・ギプスで固定して再検査すること、転位のない骨折は固定の対象になることを確認し、SRC-7036（Can Fam Physician 2013、本文）でも、嗅ぎタバコ窩の圧痛・母指の軸圧、母指スパイカ副子による固定と後日のX線での再確認が一致した。中手骨は SRC-7034（Cureus 2020、本文）で、ボクサー骨折の受傷の形、皮膚損傷・神経血管・回旋の確認、X線3方向、転位のないものへの尺側溝型副子とバディテーピングを確認した。指骨は SRC-7035（Curr Rev Musculoskelet Med 2017、本文）で、軟部組織・神経血管・腱機能の確認、爪の向きと指尖の向きによる回旋の評価、転位のない関節外骨折への副子・バディテーピングを確認し、SRC-7036 でも手の診察の進め方（健側との比較、回旋変形、整復と固定、整復後のX線確認）が一致した。固定肢位の角度の数値は SRC-7034 にしか出ないため主張に入れていない。中手骨頸部骨折で手関節を伸展位に固定するといった教科書・国家試験の型は、今回の論文の範囲では「MP関節屈曲位・IP関節伸展位」の考え方までしか確認できなかったため、その範囲に限った。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-011
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 大腿骨骨折の診察では、近位部骨折と骨幹部骨折を分けてみる。近位部骨折は高齢者の転倒で生じることが多く、股関節部の疼痛と荷重できないことが代表的で、患肢が短縮して外旋位をとることがある。骨幹部骨折を含む長管骨の骨折では、受傷後の経過の中で、呼吸の異常、意識や精神状態の変化、点状出血といった脂肪塞栓症候群を疑う所見が現れることがあるため、患部だけでなく呼吸と意識の状態も繰り返し確かめ、これらを疑う所見があれば直ちに医師の診察につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7040
    source: 'Maffulli N, Aicale R. Proximal Femoral Fractures in the Elderly: A Few Things to Know, and Some to Forget. Medicina (Kaunas). 2022;58(10):1314'
    doi: 10.3390/medicina58101314
    pmid: '36295475'
    pmcid: PMC9612001
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9612001/
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration:
    - SRC-7041
    - SRC-7042
  uncertainty: 3点で一致を確認：近位部骨折の所見（股関節痛、荷重不能、患肢の短縮と外旋）は SRC-7040 の Diagnosis の節で本文確認した。脂肪塞栓症候群の3徴（呼吸障害、神経症状、点状出血の皮膚所見）と、長管骨骨折後に現れることは SRC-7041 と SRC-7042 の本文で一致を確認した。発症時期の数値（受傷後何時間か）は資料間で表記に幅があるため書いていない。大腿骨近位部骨折の術後リハビリテーションは MS-001、骨粗鬆症は BD-001〜006 を参照する。柔道整復の固定の型は、本文を読める資料で裏づけられなかったため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-012
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 下腿骨（脛骨・腓骨）骨折の診察では、骨折部の所見に加えて、急性コンパートメント症候群を疑う所見を繰り返し確かめる。損傷に釣り合わない強い疼痛、区画内の筋を他動的に伸ばしたときの疼痛、張った腫脹が手がかりであり、痛みがないことだけでは否定できない。脈拍の消失は遅れて現れる所見とされる。これらを疑えば、固定を締め直すなどの応急の対応にとどめず、直ちに医師の診察につなげる。固定では腓骨頭の周囲など神経が圧迫されやすい部位に注意し、固定の後も同じ確認を繰り返す。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7043
    source: Aleisawi H, Alsager G, Pasha A. Is It Compartment Syndrome? Two Case Reports and Literature Review. Cureus. 2021;13(10):e19083
    doi: 10.7759/cureus.19083
    pmid: '34824949'
    pmcid: PMC8610431
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8610431/
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration:
    - SRC-7044
    - SRC-7045
    - SRC-6214
  uncertainty: 3点で一致を確認：急性コンパートメント症候群の手がかり（釣り合わない疼痛、他動伸張時の疼痛、張った区画、脈拍消失は遅い所見、痛みの欠如では否定できないこと）は SRC-7043、SRC-7044、SRC-7045 の本文で一致を確認した。区画内圧の数値の閾値は資料間で扱いが異なるため書いていない。固定に関する裏づけ（1点）：国家試験第31回 午前 問35（下腿骨骨幹部骨折の固定を問う問題）で、金属副子固定では腓骨頭周囲に綿花を当てることが正しい側の選択肢とされていることを確認した。厚生労働省の第31回合格発表ページでは、採点除外等の取扱いは午前第123問・午後第57問・第69問であり、午前問35は対象外であることを確認した（2026-12-07）。問題文は写していない。固定の範囲や肢位の詳細は国試の1点だけでは3点に届かないため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-013
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 足関節（果部）骨折の診察では、受傷の経過（足の位置と加わった力の向き）、皮膚と軟部組織の状態、神経・血管の状態を確かめ、骨折に関わる果の数と靱帯結合の損傷の有無から関節の安定性を評価する。分類では、受傷時の足の位置と力の向きで分ける Lauge-Hansen 分類と、腓骨骨折の高さと靱帯結合との関係で分ける Danis-Weber 分類が用いられる。内側の構造（三角靱帯）の損傷の有無は安定性の判断で重要であり、不安定な骨折や複雑な骨折では画像による詳しい評価につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7046
    source: 'Lampridis V, Gougoulias N, Sakellariou A. Stability in ankle fractures: Diagnosis and treatment. EFORT Open Rev. 2018;3(5):294-303'
    doi: 10.1302/2058-5241.3.170057
    pmid: '29951269'
    pmcid: PMC5994620
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5994620/
    source_license: CC BY-NC 4.0
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7047
    - SRC-7048
  uncertainty: 3点で一致を確認：Lauge-Hansen 分類（足の位置を先に、力の向きを後に表す）と Danis-Weber 分類（腓骨骨折の高さ）の枠組みは SRC-7046、SRC-7047、SRC-7048 の本文で一致を確認した。診察で受傷機序、皮膚・軟部組織、神経血管の状態を確かめる点は SRC-7047 の Clinical Examination の節、安定性で内側構造（三角靱帯）の完全性が重要である点と複雑な骨折では CT による評価が要る点は SRC-7046 の本文で確認した。分類の各型の細目は資料間で段階の数え方に差があるため書いていない。足関節捻挫の診察は JS-002 を参照する。柔道整復の整復・固定の型は、本文を読める資料で裏づけられなかったため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-014
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 小児の骨折は成人と異なる特徴をもつ。小児の骨はしなやかで、骨の片側の皮質だけが折れて反対側が曲がる青枝（若木）骨折や、皮質が圧縮されて膨らむ隆起（座屈）骨折のような不完全骨折が生じる。長管骨の端には成長軟骨板（骨端線・成長板）があり、靱帯より弱いため、捻挫と思われる外傷でも成長板の損傷であることがある。成長板の損傷は Salter-Harris 分類で分けられ、成長板と骨幹端を通る型が最も多い。成長板を横切る損傷では成長障害のおそれがあるため、経過の観察と医師の診察につなげる判断が重要になる。小児では骨膜が厚く、骨折後の変形が成長とともに矯正されるリモデリングの力が大きいが、回旋の変形は矯正されにくい。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7049
    source: 'Dunoski B. Imaging the Pediatric Athlete: Acute and Stress Skeletal Injuries. Mo Med. 2018;115(4):362-367'
    doi: null
    pmid: '30228766'
    pmcid: PMC6140258
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6140258/
    source_license: ライセンス表示を確認できず（雑誌論文、PMC 収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7050
    - SRC-7051
  uncertainty: 3点で一致を確認：不完全骨折（青枝骨折、隆起骨折、塑性変形）の生じ方は SRC-7049 の本文で確認した。Salter-Harris 分類の型の分け方と、成長板と骨幹端を通るII型が最も多いことは SRC-7049 の本文で確認した。成長板が周囲の成熟した骨より弱いこと、厚い骨膜とリモデリングの力は SRC-7051 の本文で、リモデリングは年齢が低いほど大きく、回旋変形の矯正は臨床的にほとんど期待できないことは SRC-7050 の本文で確認した。変形の許容範囲の数値（角度など）は部位と年齢で異なり、3点で一致した値として書ける範囲を超えるため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-004
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 肘関節脱臼は後方脱臼が最も多く、手をついて転倒したときに生じることが多い。診察では肘の変形と腫脹に加えて、整復の前と後に、上腕動脈の血行（橈骨動脈の拍動、手指の色と温度）と、正中神経・尺骨神経・橈骨神経の感覚と運動を確かめる。拍動の消失や虚血の所見、神経の所見がある場合は直ちに医師の診察につなげる。整復の後は関節の安定性と骨折の合併を画像で確かめ、固定して経過をみる。柔道整復の施術では、整復後の固定肢位は肘関節90度屈曲位が国家試験の正答とされている。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7064
    source: Reichert ILH, Ganeshamoorthy S, Aggarwal S, Arya A, Sinha J. Dislocations of the elbow—An instructional review. J Clin Orthop Trauma. 2021;21:101484
    doi: 10.1016/j.jcot.2021.101484
    pmid: '34367909'
    pmcid: PMC8321949
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8321949/
    source_license: ライセンス表示を確認できず（雑誌論文、PMC 収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7052
    - SRC-7053
    - SRC-6214
  uncertainty: 3点で一致を確認：後方脱臼が最も多いことと手をついた転倒で生じることは SRC-7064 と SRC-7053 の本文で確認した。整復前後の神経・血管の確認の重要性は SRC-7064、SRC-7052（開放脱臼で上腕動脈と正中神経の所見を扱う症例と総説）、SRC-7053 の本文で確認した。固定肢位の裏づけ（国試1点）：国家試験第31回 午前 問20（肘関節後方脱臼に対する肘関節の固定肢位を問う問題）の正答は90度屈曲位である。厚生労働省の第31回合格発表ページでは、採点除外等の取扱いは午前第123問・午後第57問・第69問であり、午前問20は対象外であることを確認した（2026-12-07）。問題文は写していない。整復の手技の細目は、本文を読める資料間で手順の一致を十分に確かめられなかったため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・脱臼
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-005
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 顎関節脱臼の多くは前方脱臼で、あくびや歯科処置などで大きく口を開けたときに生じることがある。口を閉じられず下顎が開いたまま固定される所見から臨床的に判断する。急性の脱臼は徒手で整復し、最も広く用いられるのはヒポクラテス法で、術者の母指を下顎の臼歯の側方に当て、他の指で下顎の下縁を支え、まず下方へ、次に後方へ圧を加えて整復する方法である。長く経過した脱臼では徒手整復が効かず手術が必要になることがあり、整復できない場合や繰り返す場合は医師・歯科医師の診察につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7056
    source: Prechel U, Ottl P, Ahlers OM, Neff A. The Treatment of Temporomandibular Joint Dislocation. Dtsch Arztebl Int. 2018;115(5):59-64
    doi: 10.3238/arztebl.2018.0059
    pmid: '29439762'
    pmcid: PMC5817180
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5817180/
    source_license: ライセンス表示を確認できず（雑誌論文、PMC 収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7054
    - SRC-7055
  uncertainty: 3点で一致を確認：診断は下顎が開位で固定される所見から臨床的に行うこと、急性脱臼は直ちに徒手整復すること、ヒポクラテス法が最も一般的な方法で母指の位置と下方・後方への圧の順序は SRC-7056 の本文で確認した。前方脱臼が扱われた症例の型であることとヒポクラテス法の有効性は SRC-7054 の本文で、両側前方脱臼の症例と整復法の総説は SRC-7055 の本文で確認した。整復後の固定（バルトン絆創膏など）の詳細は資料間で一致を十分に確かめられなかったため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・脱臼
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-006
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 指関節の脱臼では、近位指節間（PIP）関節の背側脱臼が最も多い。診察では変形と腫脹の観察に加えて、整復の前後に神経・血管の状態と、屈筋腱・伸筋腱の働きを確かめ、画像で骨折の合併と整復後の関節面の適合を確認する。整復の後は側副靱帯の安定性を確かめる。徒手整復ができない脱臼は、掌側板や腱などの軟部組織が関節内に入り込んでいることが原因のことが多く、無理に繰り返さず、観血的整復を含めて医師の診察につなげる。整復が安定していれば、隣の指とともに固定するバディテーピングや副子で保護しながら早期の運動につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7057
    source: Elfar J, Mann T. Fracture-dislocations of the Proximal Interphalangeal Joint. J Am Acad Orthop Surg. 2013;21(2):88-98
    doi: 10.5435/JAAOS-21-02-88
    pmid: '23378372'
    pmcid: PMC5823287
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5823287/
    source_license: PMC 収載は著者原稿（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7058
    - SRC-7053
  uncertainty: 3点で一致を確認：PIP関節が手で最も傷つきやすい関節で背側の脱臼・骨折脱臼が多いことは SRC-7057 の本文で確認した。整復できない原因が掌側板や屈筋腱などの軟部組織の入り込みであること、観血的整復の後に安定性を確かめ、安定していればバディテーピングで早期の運動を行うことは SRC-7058 の本文で確認した。指関節脱臼の評価と整復、整復後の管理の枠組みは SRC-7053 の本文でも確認した。固定期間の数値は資料間で一致した値を確認できなかったため書いていない。中手指節（MCP）関節の複雑脱臼の細目は SRC-7057・7058 が主に PIP 関節を扱うため、本カードは PIP 関節を中心に書き、MCP 関節の細目は書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・脱臼
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-007
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 膝蓋骨脱臼は膝蓋骨が外側へ外れるものが多く、ひねりや直接の打撃で生じる。受診時には自然に整復されていることも多い。診察では関節血腫の有無、膝蓋骨内側や内側広筋付着部の圧痛、膝蓋骨を外側へ動かしたときの不安感（脱臼しそうな感覚）を確かめる。外れたままの脱臼の整復は、膝を伸展させながら膝蓋骨へ内側方向の力を加えて行う。整復の後は画像で骨軟骨骨折の合併を確かめる。内側膝蓋大腿靱帯は膝蓋骨の外側への移動を抑える主な組織で、外側脱臼で損傷される。繰り返す脱臼や骨軟骨損傷が疑われる場合は医師の診察につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7053
    source: Skelley NW, McCormick JJ, Smith MV. In-game Management of Common Joint Dislocations. Sports Health. 2014;6(3):246-255
    doi: 10.1177/1941738113499721
    pmid: '24790695'
    pmcid: PMC4000468
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4000468/
    source_license: © The Author(s)（CC 表示を確認できず）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7059
    - SRC-7060
  uncertainty: 3点で一致を確認：外側脱臼が多いこと、自然整復されることがあること、関節血腫、外側へ動かしたときの不安感と内側の圧痛が手がかりになること、整復は膝伸展と内側方向の力で行うことは SRC-7053 の本文で確認した。内側膝蓋大腿靱帯が外側移動の主な制動組織で外側脱臼で断裂することは SRC-7060 の本文で確認した。不安感をみる検査（patellar apprehension test）の診断特性そのものは SRC-7059 の系統的レビューの本文で確認したが、感度・特異度の数値は研究間で幅があるため書いていない。再脱臼率の数値も資料間で幅があるため書いていない。固定の期間と方法は資料間で見解が分かれるため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・脱臼
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-008
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 膝関節脱臼は高エネルギー外傷で生じることが多い重い損傷で、受診時には自然に整復されていて変形が目立たないことがある。膝窩動脈の損傷を伴うことがあり、見逃すと下肢の喪失につながるため、整復の前と後に、足背動脈と後脛骨動脈の拍動、足の色と温度、毛細血管の再充満を確かめ、足関節上腕血圧比（ABI）による評価もあわせて行う。活動性の出血、広がる血腫、拍動の消失や虚血の徴候といった血管損傷の重い徴候（hard signs）がある場合や、整復後も拍動が戻らない場合は、画像の結果を待たず直ちに血管の治療ができる医師の診察につなげる。総腓骨神経の損傷も伴うことがあるため、足関節の背屈と足趾の動き、感覚も確かめる。柔道整復の施術の対象ではなく、疑った時点で紹介する損傷である。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7061
    source: 'Godfrey AD, Hindi F, Ettles C, et al. Acute Thrombotic Occlusion of the Popliteal Artery following Knee Dislocation: A Case Report of Management, Local Unit Practice, and a Review of the Literature. Case Rep Surg. 2017;2017:5346457'
    doi: 10.1155/2017/5346457
    pmid: '28246569'
    pmcid: PMC5299179
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5299179/
    source_license: Creative Commons Attribution License（CC BY）
    legal_basis: B
    source_class: OPEN
    corroboration:
    - SRC-7062
    - SRC-7063
  uncertainty: 3点で一致を確認：膝関節脱臼に膝窩動脈損傷が伴い、早期の認識と治療が下肢の温存に直結することは SRC-7061、SRC-7062、SRC-7063 の本文で一致を確認した。自然整復されて受診することがある点は SRC-7061 の症例（両側膝の脱臼が自然整復されていたと推定された症例）で確認した。整復後も拍動がない状態で血管の評価と治療へ進む進め方は SRC-7062 の本文で確認した。血管損傷の hard signs の一般的な枠組みは既存カード TJ-045（四肢血管損傷）を参照する。ABI の数値の閾値は、本パートで本文確認した3点の資料では一致した形で確かめられなかったため書いていない。血管損傷の頻度の数値も資料間で幅があるため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・脱臼
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-004
  domain: JS
  subdomain: 軟部組織損傷各論（膝の診察）
  assertion:
    plain_statement_ja: 膝の靱帯・半月板損傷の診察では、受傷のいきさつと症状を聞き、腫脹や関節裂隙の圧痛を確かめたうえで、徒手検査を組み合わせて行う。前十字靱帯の緩みは Lachman テスト、前方引き出しテスト、pivot shift テストで確かめ、半月板損傷は関節裂隙圧痛、McMurray テスト、Thessaly テスト、Apley テストなどで確かめる。個々の徒手検査の診断精度にはばらつきがあり、単独の検査だけで損傷を確定できないため、複数の所見を合わせて判断し、必要に応じて画像検査や医師の診察につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7065
    source: Jain DK, Amaravati R, Sharma G. Evaluation of the clinical signs of anterior cruciate ligament and meniscal injuries. Indian J Orthop. 2009;43(4):375-378
    doi: 10.4103/0019-5413.55466
    pmid: '19838388'
    pmcid: PMC2762557
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2762557/
    source_license: Creative Commons Attribution License（PMCの掲載ページの表示）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7066（Shekarchi ら 2020。McMurray テスト・関節裂隙圧痛・Thessaly テストの比較）、SRC-7067（Blyth ら 2015。半月板の徒手検査はいずれも単独では精度が低く MRI の代替にならない）、TJ-064（Lachman テストの妥当性は既存カードを参照）、OS-044（半月板の治療は既存カードを参照）
  uncertainty: 3点で一致を確認（検証メモ参照）。本文を読めたのはいずれも論文の全文（PMC）で、教科書は点に数えていない。各検査の感度・特異度は研究間でばらつきが大きく、3点で一致した数値はないため数値は書いていない。候補の題材のうち「固定の型」は、本文を読める資料では確かめられなかったため本カードの主張に含めていない（未解決事項参照）。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 各論・軟部組織損傷
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-005
  domain: JS
  subdomain: 軟部組織損傷各論（頸椎捻挫）
  assertion:
    plain_statement_ja: 頸椎捻挫（外傷性頸部症候群、むち打ち関連障害）の診察では、まず骨折・脱臼、脊髄・神経根の障害、血管損傷といった重大な病態がないかを確かめる。重大な病態が除外できたら、頸部の症状のみのもの（グレードI）、可動域の低下や圧痛などの筋骨格系の所見を伴うもの（グレードII）、神経学的所見を伴うもの（グレードIII）に分けて捉え、骨折・脱臼を伴うもの（グレードIV）は救急の対応につなげる。施術は、経過はおおむね良好であることを説明して安心させ、活動と運動を保つことを基本とし、手技療法や運動などを組み合わせた多面的なケアを進める。頸椎カラーは勧められない。受診のたびに状態を確かめ直し、悪化や回復の遅れがないかを確認する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7069
    source: 'Côté P, Wong JJ, Sutton D, Shearer HM, Mior S, Randhawa K, et al. Management of neck pain and associated disorders: A clinical practice guideline from the Ontario Protocol for Traffic Injury Management (OPTIMa) Collaboration. Eur Spine J. 2016;25(7):2000-2022'
    doi: 10.1007/s00586-016-4467-7
    pmid: '26984876'
    pmcid: null
    url: null
    source_license: © Springer-Verlag Berlin Heidelberg（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7068（Bussières ら 2016 の診療ガイドライン。手技療法・自己管理の助言・運動を組み合わせた多面的な進め方）、SRC-7070（IMMEX の頸部痛・むち打ちの臨床ガイドライン。グレードI〜IVの分け方、警告所見、画像の要否の判断）
  uncertainty: 3点で一致を確認（検証メモ参照）。グレードの分け方は Quebec Task Force の分類に基づくもので、SRC-7070 の本文でI〜IVの定義を、SRC-7069・SRC-7068 でI〜IIIの扱いと重大な病態の除外を先に行う進め方を確かめた。頸椎カラーを勧めない点は SRC-7069 の推奨（グレードI〜II・IIIともカラーを提供しない）による。脊髄損傷の病態・診断そのものは医学カードを参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 各論・軟部組織損傷
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JB-004
  domain: JB
  subdomain: 固定材料
  assertion:
    plain_statement_ja: 固定材料は、全周を包まない副子（シーネ）と、全周を包むギプス（キャスト）に大別される。副子は腫脹の変化に対応でき、急性期の骨折や捻挫の初期の固定に向く。ギプスは固定性が高い一方、急性期には締め付けによる合併症（コンパートメント症候群、圧迫による皮膚の障害など）の危険が高まる。材料は石膏（プラスター）とグラスファイバーが主で、石膏は患部の形に沿わせる成形性に優れるが重く、グラスファイバーは軽く速く固まるが成形性では石膏に劣る。あらかじめ形の作られた既製の副子もある。副子は骨折部の上下の関節を含む長さのものを用い、固定の前後には末梢の神経と循環の状態を確かめる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7071
    source: 'Boyd AS, Benjamin HJ, Asplund C. Splints and Casts: Indications and Methods. Am Fam Physician. 2009;80(5):491-499'
    doi: null
    pmid: '19725490'
    pmcid: null
    url: null
    source_license: © American Academy of Family Physicians（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7072（University of Hawai'i の Case-Based Pediatrics 教材。副子の材料はプラスターとグラスファイバーが主で、石膏は成形性に優れ重く、グラスファイバーは軽く速く固まる）、SRC-7073（富士市の応急手当ハンドブック。副子は骨折部の上下の関節を含む十分な長さ・強さ・幅のものを用いる）
  uncertainty: 3点で一致を確認（検証メモ参照）。材料の硬化時間などの数値は資料ごとに表記が異なり、3点で一致した値を確認できなかったため書いていない。固定の原則そのものは JB-001（保留中）が担う題材で、本カードは材料ごとの適応に限る。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論11 初期の施術（固定法）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JH-004
  domain: JH
  subdomain: 外傷予防と競技復帰
  assertion:
    plain_statement_ja: 競技者の外傷予防では、バランス訓練などを含む固有受容感覚・神経筋トレーニングの多要素プログラムが、下肢の外傷、急性の膝の外傷、足関節捻挫の発生リスクを下げることが系統的レビューで示されている。外傷後の競技復帰は一度の判定で決めるものではなく、競技への参加への復帰、競技そのものへの復帰、受傷前のパフォーマンスへの復帰という連続した過程として捉える。復帰の判断では、組織の回復の程度と機能、競技が患部に求める負荷、競技者の心理的な準備の状態を評価し、競技者と関係者で共有して決める。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7074
    source: Ardern CL, Glasgow P, Schneiders A, Witvrouw E, et al. 2016 Consensus statement on return to sport from the First World Congress in Sports Physical Therapy, Bern. Br J Sports Med. 2016;50(14):853-864
    doi: 10.1136/bjsports-2016-096278
    pmid: '27226389'
    pmcid: null
    url: null
    source_license: British Journal of Sports Medicine（CC表示を確認できず）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7075（Hübscher ら 2010 の系統的レビュー。多要素の神経筋トレーニングが下肢外傷・急性膝外傷・足関節捻挫のリスクを下げた）、SRC-7076（Zech ら 2010 の系統的レビュー。バランス訓練が姿勢の制御と機能的バランスを改善した）、TJ-007・TJ-008（脳振盪そのものと脳振盪の競技復帰は既存カードを参照）
  uncertainty: 効果の主張（外傷予防）は臨床研究である SRC-7075 の系統的レビューに基づく。リスク比などの数値は SRC-7075 の1資料だけの値で、3点で一致した数値ではないため書いていない。競技復帰の連続体の3要素と判断の枠組みは SRC-7074 の合意声明の本文で確かめた。SRC-7075 と SRC-7076 は著者が一部重なるため、独立性の点では予防の効果は SRC-7075 を主たる根拠とし、SRC-7076 はバランス訓練の位置づけの裏づけに限る。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論12 後療法
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JG-001
  domain: JG
  subdomain: 骨腫瘍の警告所見と紹介判断
  assertion:
    plain_statement_ja: 外傷として経過をみている局所の疼痛や腫脹が数週間から数か月にわたって持続し、運動時の痛みから安静時にも痛む状態へ進む場合は、骨肉腫などの骨腫瘍を鑑別に入れて医師の診察につなげる。骨肉腫は成長期に多く、長管骨の骨幹端（大腿骨遠位、脛骨近位、上腕骨近位の順に多い）に好発し、転倒などの軽微な外力による骨折（病的骨折）をきっかけに見つかることもある。単純エックス線ではスピクラ状の骨形成がみられることがある。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7000
    source: 国立がん研究センター希少がんセンター. 骨肉腫（こつにくしゅ）（国立がん研究センター公式ホームページ、2026年11月10日更新）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.ncc.go.jp/jp/ncch//rcc/about/0152/index.html
    source_license: 国立がん研究センター公式ホームページのコンテンツ利用ルール（独自の利用条件。政府標準利用規約ではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7001（Tan ら 2006。初発症状は疼痛と腫脹が中心で、病的骨折での受診もある）、SRC-6215（第32回午後問58。スピクラ状骨形成が正答。長管骨骨幹部への好発は誤りの選択肢）、SRC-6212（第28回午前問118。成長期と骨肉腫の組合せが正答）
  uncertainty: 3点で一致を確認：国立がん研究センター希少がんセンター「骨肉腫」の本文（症状の節：数週間から数か月持続する局所の疼痛や腫脹、運動時痛から安静時痛への進行、好発部位、軽微な外力による病的骨折）、Tan ら（Int Semin Surg Oncol 2006、PMC全文）の初発症状の記載、国家試験の問題と正答（第32回午後問58、第28回午前問118）の3点で、持続する疼痛・腫脹と病的骨折、骨幹端への好発の一致を確かめた。国試の採点除外等の確認：第32回は厚生労働省の合格発表ページに採点除外等の取扱いの掲載がなく、第28回は午前第109問のみが取扱いの対象で問118は対象外（JT1追加分 (e) で確認済みの内容を本書でも用いた）。骨腫瘍の各論は BO-001・BO-003・BO-006・BO-010・BO-011 を参照する。発生頻度などの数値は3点で一致させていないため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 一般臨床医学／整形外科学（総論）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JG-002
  domain: JG
  subdomain: 化膿性疾患の警告所見と紹介判断
  assertion:
    plain_statement_ja: 外傷とみている部位に、発熱を伴う局所の疼痛、腫脹、発赤・熱感がみられる場合は、急性化膿性骨髄炎を鑑別に入れて医師の診察につなげる。急性化膿性骨髄炎は長管骨の骨幹端部に多く、小児では血行感染が多い。関節に発赤・熱感・腫脹と強い疼痛があり、可動域が制限され、動かすことや触れることで痛む場合は化膿性関節炎を疑い、緊急の疾患として直ちに医師の診察につなげる。化膿性関節炎の治療の第一選択は保存療法ではない。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7002
    source: Le Saux N; Canadian Paediatric Society, Infectious Diseases and Immunization Committee. Diagnosis and management of acute osteoarticular infections in children. Paediatr Child Health. 2018;23(5):336-343
    doi: 10.1093/pch/pxy049
    pmid: '30653632'
    pmcid: PMC6054183
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6054183/
    source_license: Oxford University Press Standard Journals Publication Model（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7003（Long ら 2019。化膿性関節炎は発赤・熱感・腫脹、触診と運動での疼痛を呈し、発熱を伴うことが多い）、SRC-6216（第33回午後問59。長管骨の骨幹端部に多いことが正答）、SRC-6209（第24回午前問16。好発部位は長管骨骨幹端部）、SRC-6210（第25回午後問58。化膿性骨髄炎で誤っているのは初発時から骨膜反応を認めること）、SRC-6211（第27回午後問59。化膿性関節炎の第一選択が保存療法であることは誤り）、SRC-6213（第29回午後問63。小児では血行感染が多いことが正答）
  uncertainty: 3点で一致を確認：Le Saux（Paediatr Child Health 2018、PMC全文。急性骨髄炎は長管骨の骨幹端に多く、局所の腫脹・発赤と発熱を伴い、化膿性関節炎では関節の腫脹と運動での疼痛がみられる）、Long ら（West J Emerg Med 2019、PMC全文）の化膿性関節炎の所見、国家試験の問題と正答（第33回午後問59、第24回午前問16、第25回午後問58、第27回午後問59、第29回午後問63）の3点で一致を確かめた。JAID/JSC感染症治療ガイドラインは本文を読めなかったため主出典にしていない（(e) 参照）。国試の採点除外等の確認（2026-12-07、厚生労働省の各回合格発表ページ）：第24回は採点除外等の取扱いの掲載がなく（合格発表の訂正は受験無効者の処理誤りに関するもので、問題の採点とは関係しない）、第25回は採点除外等の取扱いをした問題は午前第4問（複数の選択肢を正解として採点）のみで午後問58は対象外、第27回は採点除外等の取扱いの掲載がなかった。第33回は午前第39問のみ、第29回は午前第49問・午後第66問のみが取扱いの対象で、今回使った問題はいずれも対象外（第33回・第29回はJT1追加分 (e) で確認済み）。化膿性疾患の各論は NI-023・NI-024・NI-025 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 一般臨床医学／整形外科学（総論）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JG-003
  domain: JG
  subdomain: 頭部外傷の応急対応と紹介判断
  assertion:
    plain_statement_ja: 頭部外傷では、意識の状態（呼びかけへの反応と GCS または JCS による評価）、瞳孔の大きさと左右差・対光反応、四肢の動きを観察する。意識がないか十分に覚醒していない、局所の神経症状がある、受傷後のけいれんがある、頭蓋骨骨折が疑われる、高エネルギー外傷である場合は、直ちに救急へつなげる。意識レベルの低下が進む、瞳孔不同が現れる、頭痛が強くなる、嘔吐を繰り返すといった変化も、緊急に医師の診察につなげる所見である。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7004
    source: 'National Institute for Health and Care Excellence. Head injury: assessment and early management. NICE guideline NG232. 2023'
    doi: null
    pmid: null
    pmcid: null
    url: https://www.nice.org.uk/guidance/NG232/chapter/recommendations
    source_license: NICEの公式ガイドライン（ウェブサイトで本文を公開）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7009（ANZ Concussion Guidelines。けいれん、意識消失、意識レベルの低下、混乱、複視、運動失調、四肢の脱力やしびれ、嘔吐、頭蓋骨骨折の疑いを病院での評価が必要な所見とする）、SRC-7010（高齢者災害時医療ガイドライン2011試作版の頭部外傷の節。意識は GCS または JCS で評価し、瞳孔所見と運動麻痺を観察し、脳ヘルニアの徴候として瞳孔不同に注意する）
  uncertainty: 3点で一致を確認：NICE ガイドライン NG232 の本文（病院前評価と救急搬送の対象：意識障害、局所神経症状、頭蓋骨骨折の疑い、けいれん、高エネルギー外傷。神経学的観察の項目に GCS、瞳孔の大きさと反応、四肢の動きを含む）、ANZ Concussion Guidelines の本文（病院での評価が必要な所見の列挙）、高齢者災害時医療ガイドライン2011（試作版）の頭部外傷の節の本文（意識・瞳孔・運動の観察）の3点で一致を確かめた。頭部外傷治療・管理のガイドライン第4版（SRC-1921）は書籍で本文を読めないため点に数えず、参照にとどめた。重症頭部外傷の二次性脳損傷の要因は TJ-001、ガイドラインの要点は TJ-004、脳振盪は TJ-007・TJ-008 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 一般臨床医学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JG-004
  domain: JG
  subdomain: 脊椎疾患の警告所見と紹介判断
  assertion:
    plain_statement_ja: 腰痛の診察では、重篤な脊椎疾患を示唆する警告所見（レッドフラッグ）の有無を確かめる。新たな膀胱・直腸の障害、鞍部の感覚の異常、下肢の筋力低下の進行は馬尾症候群を疑う所見であり、直ちに医師の診察につなげる。発熱を伴う腰痛では脊椎の感染を、がんの既往や原因不明の体重減少を伴う場合は腫瘍を、大きな外傷のあとの腰痛では骨折を、それぞれ鑑別に入れる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7005
    source: Traeger A, Buchbinder R, Harris I, Maher C. Diagnosis and management of low-back pain in primary care. CMAJ. 2017;189(45):E1386-E1395
    doi: 10.1503/cmaj.170527
    pmid: '29133540'
    pmcid: PMC5687927
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5687927/
    source_license: © 2017 Joule Inc. or its licensors（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7012（Casser ら 2016。警告所見の表で、腫瘍・感染・骨折と、神経根症・馬尾症候群の疑うべき所見を分けて示す）、SRC-7011（Medicina 2025 のガイドライン総説。馬尾症候群の所見として鞍部の感覚障害、膀胱・直腸の障害、下肢の神経症状を挙げる）
  uncertainty: 3点で一致を確認：Traeger ら（CMAJ 2017、PMC全文）の特異的な腰痛の警告所見の枠組み（馬尾症候群では新たな膀胱・直腸の障害、鞍部のしびれ、下肢の筋力低下。感染では発熱、腫瘍では骨へ転移するがんの既往、骨折では骨粗鬆症・ステロイド使用・外傷・高齢）、Casser ら（Dtsch Arztebl Int 2016、PMC全文）の警告所見の表、Medicina 2025 の臨床診療ガイドライン総説（PMC全文）の3点で一致を確かめた。腰痛診療ガイドライン2019 改訂第2版（SRC-1789）は書籍で本文（レッドフラッグの記載）を読めなかったため点に数えず、参照にとどめた。腰痛のレッドフラッグの枠組みは SP-011 も参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 一般臨床医学／整形外科学（総論）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JK-006
  domain: JK
  subdomain: 広告の規制
  assertion:
    plain_statement_ja: 柔道整復の業務と施術所に関する広告は、柔道整復師法第24条に掲げる事項（柔道整復師である旨と氏名・住所、施術所の名称・電話番号・所在の場所、施術日・施術時間、その他厚生労働大臣が指定する事項）に限られ、それ以外の事項は広告できない。また、広告であっても技能、施術方法、経歴に関する事項は広告できない。厚生労働省のあはき・柔整広告ガイドラインは、利用者を施術所へ誘引する意図があり、施術者や施術所が特定でき、一般人が認知できる状態にあるものを広告として扱い、広告可能な事項の具体的な表現と禁止される広告（虚偽・誇大・比較優良など）の例を示す。医療機関の広告を扱う医療広告ガイドラインは医業・病院・診療所に関するもので、柔道整復の広告の線引きは柔道整復師法とあはき・柔整広告ガイドラインによる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7006
    source: 厚生労働省. あん摩業、マッサージ業、指圧業、はり業、きゅう業若しくは柔道整復業又はこれらの施術所に関して広告し得る事項等及び広告適正化のための指導等に関する指針（あはき・柔整広告ガイドライン）（令和7年2月18日、厚生労働省医政局長通知）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/10800000/001412682.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5456（柔道整復師法第24条。広告できる事項の列挙と、技能・施術方法・経歴に関する事項の除外）
  uncertainty: 出典内の位置：あはき・柔整広告ガイドラインの I（広告規制の趣旨。禁止される広告と広告可能な事項の基本的な考え方）、II（広告規制の対象範囲。広告の定義の3要件）、III（広告可能な事項）、IV（禁止される広告等）。正式名称・発出日・発出主体は原典で確認した（(e) 参照）。ガイドラインは医療広告ガイドライン（平成30年5月8日付け医政発0508第1号厚生労働省医政局長通知別紙3）を参考に作成されたことが本文に明記されている。広告できる事項の法文そのものは JK-003 が担う。
  curriculum:
    kokushi: 柔道整復師国試2022 必修4 柔道整復師法・施行令・施行規則
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JK-007
  domain: JK
  subdomain: 療養費の指導・監査
  assertion:
    plain_statement_ja: 受領委任を取り扱う柔道整復師に対しては、地方厚生（支）局と都道府県が、受領委任の取扱規程などの理解を促す集団指導と、規程への違反や保険者・患者などからの情報提供をきっかけとする個別指導を行い、療養費の請求内容に不正または著しい不当の疑いがある場合は監査を行う。監査の結果、請求内容に不正または著しい不当が認められた場合は受領委任の取扱いが中止され、その措置内容は公表される。中止の前に受領委任の取扱いを辞退したり施術所を廃止したりした場合も、中止相当として同様に公表の対象になる。取扱いの中止を受けた柔道整復師は、原則として5年間、新たに受領委任の取扱いができない。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7007
    source: 関東信越厚生局. 保険医療機関等、訪問看護ステーション及び柔道整復師等において不正請求等が行われた場合の取扱いについて（関東信越厚生局ホームページ）
    doi: null
    pmid: null
    pmcid: null
    url: http://kouseikyoku.mhlw.go.jp/kantoshinetsu/gyomu/gyomu/hoken_kikan/fuseiseikyu.html
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7008（近畿厚生局の集団指導資料。地方厚生（支）局と都道府県が指導監査要綱に基づき集団指導・個別指導・監査を行う枠組み）、SRC-7014（関東信越厚生局の公表文書（令和7年7月1日）。監査の結果として受領委任の取扱いを中止相当とし、以後原則5年間は新たに受領委任の取扱いができないとする公表事例）
  uncertainty: 出典内の位置：関東信越厚生局の公表ページの「柔道整復師、はり師、きゅう師及びあん摩・マッサージ・指圧師の施術に係る療養費が不正に請求された場合の取扱いについて」（請求内容に不正又は著しい不当が認められた場合は受領委任の取扱いを中止し措置内容を公表すること、中止前に辞退・廃止した場合は中止相当として公表すること）。指導と監査の進め方は近畿厚生局の集団指導資料（柔道整復施術療養費に関する指導、監査について）で確認した。療養費の支給対象は JK-004、施術管理者の要件は JK-005 が担う。
  curriculum:
    kokushi: 柔道整復師国試2022 必修3 社会保障と医療経済
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## 3. 未解決事項

### 全体

1. 教科書（柔道整復学・理論編／実技編、標準整形外科学、骨折・脱臼）の本文は、本回では一切点に数えていない。柔道整復の整復・固定の型を教科書本文で照合できれば、JF-011・JF-013 の固定、JL-004 の整復手技、JB-005 の冠名包帯法などを書き足せる可能性があるが、本文照合は書籍を持つ人による確認が必要である。
2. 書籍のガイドライン2件（頭部外傷治療・管理のガイドライン第4版 SRC-1921、腰痛診療ガイドライン2019 改訂第2版 SRC-1789）は本文照合が未了で、JG-003・JG-004 では点に数えず参照にとどめた。

### パートA

1. SRC-7009（ANZ Concussion Guidelines）のライセンス表示は本文で確認できなかったため、source_class を UNKNOWN とした。登録側で表示を確認できれば RESTRICTED 等へ確定できる。SRC-7011（Medicina 2025 の総説）は、独立検証で原典に CC BY 4.0 の明記を確認し、出典表のライセンス表示と source_class（OPEN）を改めた。
2. SRC-7012（Casser ら 2016）の CC 表示は PMC の本文で確認できなかったため RESTRICTED とした。
3. あはき・柔整広告ガイドラインの通知番号（医政発0218第1号）は、ガイドライン本文そのもの（令和7年2月18日、厚生労働省）と厚生労働省の概要資料で発出を確認したが、通知番号そのものは二次的な解説資料での確認にとどまる。登録時に厚生労働省の通知本文で確定されたい。
4. 厚生労働省の各回合格発表ページの本文は、取得環境の制限で検索結果に表示された本文の範囲で確認した（第24回・第25回・第27回）。第25回午後問58の正答内容の精査は、対策資料の転載（正答2）と厚生労働省の正答公表の枠組みの突き合わせによる。登録側で正答番号 PDF の実物照合ができれば確度が上がる。
5. JG-003 で参照した SRC-1921、JG-004 で参照した SRC-1789 は、いずれも書籍のため本文照合は未了のままである（点には数えていない）。

### パートB

1. 国家試験の問題と正答は今回の5件では使っていません。第33回については厚生労働省の合格発表ページで採点除外等の取扱いが午前第39問のみであることは確認しましたが、今回の題材に当たる問題の本文と正答の対応を、厚生労働省・指定試験機関の公表資料（問題本文）で個別に照合できなかったためです（民間の対策資料の転載は正答番号と一致しない例があり、点に数えませんでした）。国試を1点に加える場合は、問題本文の公表資料で回・午前午後・問題番号を照合してから corroboration に SRC-6216（第33回）等を足す必要があります。
2. 教科書の型の裏づけは未了です。肋骨骨折の固定法（バストバンド・絆創膏固定など）、上腕骨外科頸骨折の外転型・内転型の固定肢位、上腕骨骨幹部骨折の部位別の固定肢位、前腕骨骨折の回旋位、中手骨頸部骨折の固定肢位は、柔道整復学・理論編／実技編、標準整形外科学、骨折・脱臼の本文を読めていないため点に数えていません。本文の頁照合ができる回で補う候補として残します。
3. SRC-7022（JAOAO の肋骨骨折総説）は PubMed 収載を確認できず、PMID は null です。登録側で収載の有無を再確認してください。
4. SRC-7030（Am Fam Physician 2021）と SRC-7036（Can Fam Physician 2013）は DOI を確認できなかったため null です。
5. JF-008 は1枚に骨幹部と遠位部をまとめました。分割案の候補名が両者を含むためですが、登録側で分離が必要なら骨幹部（SRC-7026・7027）と遠位部（SRC-7028・7029）で分けられます。

### パートC

- 教科書（柔道整復学・理論編／実技編、標準整形外科学、骨折・脱臼）の本文は本パートでは一切点に数えていない。柔道整復の整復・固定の型を教科書本文で照合できれば、JF-011・JF-013 の固定、JL-004 の整復手技などを書き足せる可能性があるが、本文照合は書籍を持つ人による確認が必要である。
- 番号の範囲の超過：新規出典は25件必要だったため、指定の SRC-7040〜7059（20件）では収まらず、続きの SRC-7060〜7064 も使用した。パートDと重なった分は、組み立て時にパートD側を SRC-7065〜7082 へ付け替えて解消した。
- 国家試験の裏づけは第31回（SRC-6214）の2問にとどめた。他の回で各論の固定・整復を問う問題があれば、回ごとの出典登録（SRC-6208〜6216 の既定分と SRC-7040〜7059 の範囲）と採点除外の確認のうえで補強できる。本パートで新規に振った番号は SRC-7040〜7064 で、国試の回には使っていない。
- SRC-7049（Mo Med 2018）、SRC-7053（Sports Health 2014）、SRC-7056（Dtsch Arztebl Int 2018）、SRC-7064（J Clin Orthop Trauma 2021）は PMC 本文でライセンス表示を確認できなかったため RESTRICTED とし、数値と方向性だけを自作文で使う扱いにした。登録側でライセンス表示を再確認されたい。
- SRC-7048（Madeley 2004）と SRC-7049（Dunoski 2018）、SRC-7054（Okoje 2017）、SRC-7058（Shenouda 2024）は DOI が PubMed・PMC の書誌に表示されなかったため doi: null とした。
- JL-006 は PIP 関節中心の構成になった。分割案の題名は「指関節（指節間・中手指節関節）」であり、MCP 関節の細目を扱うには別の論文の本文確認が要る。

### パートD

- JS-004 の「固定の型」（膝の靱帯・半月板損傷に対する柔道整復の固定の肢位や材料の使い分け）は、本文を読める資料で確かめられず、本カードは診察の範囲に限った。教科書本文の照合ができる機会があれば、固定の部分を分けて補う余地がある。
- JD-005 のショックへの対応（体位、保温以外の具体策）は、本文を読めた資料（SRC-7073・SRC-7082）では一致の確認が「保温と観察」までにとどまった。JRC蘇生ガイドライン2025（SRC-5864）の本文が読めるようになれば補える。
- JU-004 で、日本柔道整復師会本体の公式サイトの沿革ページは検索で存在がうかがえたが本文を直接読めなかったため、点に数えていない。登録側で本文を確認できれば、SRC-7081（県会の会報）との置き換えまたは追加の裏づけにできる。
- SRC-7082（日本赤十字社の応急手当の解説）は、2013年11月時点の同社ホームページ掲載内容を写した資料で本文を確認した。現行の同社ページの本文との差異は未確認で、登録時に現行ページで再確認することが望ましい。
- 国家試験の問題と正答は本パートでは1点も使っていない。次回以降、膝・頸部・固定材料などの出題がある回を特定し、厚生労働省の合格発表ページで採点除外・正答の訂正を確認できれば、各カードの裏づけを厚くできる。

## 4. 作らなかった候補

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| JB-005 冠名包帯法と三角巾の使い方 | 冠名包帯法（亀甲帯・人字帯・麦穂帯など）の巻き方は、包帯固定学（SRC-6242）など教科書の本文でしか確認できず、本文を読める論文・公的資料は見つからなかった。三角巾については、富士市の応急手当ハンドブック（SRC-7073）と日本赤十字社の応急手当の解説（SRC-7082）で、腕を吊る方法や副子の固定に使う方法を本文で確かめられたが、これは三角巾だけの2点で、冠名包帯法を含むカード全体の3点には届かない。題材を三角巾だけに狭めることも分割案の範囲（冠名包帯法と三角巾）から外れるため、作らなかった。番号は欠番。 |
| JH-005 患者支援と自己管理指導 | 柔道整復の施術の経過に沿った自己管理指導の進め方は、柔道整復学の教科書の患者支援の章にしかまとまった記述がなく、本文を読める資料で確かめられなかった。確かめた範囲では、頸部痛のガイドライン（SRC-7068・SRC-7069）が自己管理の助言を多面的ケアの一要素として挙げるにとどまり、競技復帰の合意声明（SRC-7074）も自己管理指導の進め方そのものは扱っていない。支援の枠組みの総論は RB-007、リカバリーの考え方は OM-004 が既に担っており、柔道整復に固有の指導の進め方について3点を組めないため、作らなかった。番号は欠番。 |

この2件が欠番です。その他の候補は全件作成しました。ただし、次の範囲は3点に届かず、各カードの主張に入れていません。

### パートAで入れなかった内容

| （本パートの対象7件については、作らなかった候補はない） | JG-001・JG-002・JG-003・JG-004・JK-006・JK-007・JD-006 の7件はいずれも、本文を読める資料で3点を組むか（JG 4件）、政府公表文書・公的な測定法の文書を主出典として3点確認を要しない形で（JK 2件・JD-006）、作成できた。JG-001 の夜間痛そのものは、国立がん研究センターの本文では安静時痛への進行として確認し、その形で書いた。JG-003・JG-004 で書籍のガイドライン（SRC-1921・SRC-1789）の本文にしかない細部は、本文を読めなかったため主張に含めていない |

### パートBで入れなかった内容

なし。対象の5件（JF-006〜JF-010）はいずれも、本文を読めた論文3点以上で組めたため全件作成しました。ただし、各カードとも主張は論文で一致した範囲に限っており、候補名にある「整復・固定」のうち教科書の型に当たる部分（肋骨の胸郭固定帯、上腕骨外科頸の型別の固定肢位、上腕骨骨幹部の部位別の固定肢位、中手骨頸部の固定肢位の角度など）は、読める資料で裏づけられなかったため主張から外しました。外した内容と理由は各カードの uncertainty と (d) に記録しました。

### パートCで入れなかった内容

本パートの対象9件は、いずれも本文を読める論文3点（JF-012 と JL-004 はこれに国家試験の正答1点を加えた）で3点を組めたため、全件を作成した。作らなかった候補はない。

ただし、次の内容は3点に届かなかったため、各カードの主張に入れていない（欠番ではなく、各カードの uncertainty にも記録した）。

| 候補 | 入れなかった内容 | 確かめた資料と足りない点 |
|---|---|---|
| JF-011 | 柔道整復の固定の型、脂肪塞栓症候群の発症時期の数値 | 論文3点（SRC-7040〜7042）では固定の型を確認できず、発症時期は資料間で表記に幅があった |
| JF-012 | 下腿骨骨幹部骨折の固定の範囲・肢位の詳細 | 国家試験第31回 午前 問35（SRC-6214）の1点のみで、論文では固定の型を確認できなかった |
| JF-013 | 柔道整復の整復・固定の型、分類の各型の細目 | 論文3点（SRC-7046〜7048）では整復・固定の型を確認できず、各型の段階の数え方は資料間で差があった |
| JF-014 | 変形の許容範囲の数値（角度・短縮の限度） | 論文3点（SRC-7049〜7051）で部位・年齢ごとの値は示されるが、柔道整復の診察で使える形の一致した値は確かめられなかった |
| JL-004 | 整復の手技の細目 | 論文（SRC-7052、7053、7064）間で手順の細目の一致を十分に確かめられなかった |
| JL-005 | 整復後の固定の詳細 | 論文3点（SRC-7054〜7056）で固定の詳細の一致を十分に確かめられなかった |
| JL-006 | MCP 関節脱臼の細目、固定期間の数値 | 主に当たった論文（SRC-7057、7058）は PIP 関節が中心で、MCP の細目と固定期間の一致した値は確かめられなかった |
| JL-007 | 固定の期間と方法、再脱臼率・検査の診断特性の数値 | 論文3点（SRC-7053、7059、7060）で固定は見解が分かれ、数値は研究間で幅があった |
| JL-008 | ABI の閾値の数値、血管損傷の頻度の数値 | 論文3点（SRC-7061〜7063）で一致した形の数値は確かめられなかった |

## 5. 納品前検証の記録（作成時）

### 機械チェック（組み立て時に実施、2026-12-07）

- カード28件の YAML パースと fact.schema.json での照合：エラー0件。カード ID の重複なし。JT1 のカードとも重複なし。
- 全カードで condition.region が「日本」、condition.対象 が「柔道整復師の学生」であること、curriculum.core_curriculum が null、kokushi が「柔道整復師国試2022 …」で始まることを確認した。
- 出典表（87件）とカードの相互照合：カードの provenance.source_ref と corroboration に現れる SRC はすべて出典表にあり、出典表の SRC はすべてカードで使われている（SRC-1789・SRC-1921 は uncertainty での参照として使うカードを明記）。DOI・PMID での重複登録は出典表内にない。新規番号（SRC-7000〜7082）は sources.yaml の既存登録と重ならない。
- 未使用の新規番号：7013、7015〜7019、7037〜7039、7083〜7099。欠番のカード番号：JB-005、JH-005。
- パート間で重なった出典番号（パートCとパートDの SRC-7060〜7064）は、パートD側を SRC-7065〜7082 へ付け替えて解消し、付け替え後に再度照合した。

### 依頼文の「この回で確かめる点」の処理結果

- JG-001 の国立がん研究センター希少がんセンターのページ：公式の「コンテンツ利用について」を原典で確認した。政府標準利用規約ではなくセンター独自の利用ルール（出典の記載、誤認防止、加工の明示が条件。写真・図表は適用外）のため、SRC-7000 の source_class は GOV_JP ではなく RESTRICTED とした。
- JG-002 の JAID/JSC 感染症治療ガイドライン：書籍で、Web版は学会員限定のため本文を読めなかった。主出典にせず、本文を読めた論文2点と国試の正答で3点を組んだ。
- 第24回・第25回・第27回の採点除外：第24回は掲載なし（訂正は受験無効者の処理誤りで採点とは無関係）、第25回は午前第4問のみ（複数の選択肢を正解として採点）で午後問58は対象外、第27回は掲載なし、を厚生労働省の合格発表ページで確認した（パートAの検証メモに詳述）。
- JK-006 の広告ガイドライン：正式名称「あん摩業、マッサージ業、指圧業、はり業、きゅう業若しくは柔道整復業又はこれらの施術所に関して広告し得る事項等及び広告適正化のための指導等に関する指針」、令和7年2月18日、厚生労働省医政局長通知として原典で確認した。

### パート別の検証メモ

#### パートA（JG・JK・JD-006）

- 採点除外等の確認結果（厚生労働省の各回合格発表ページ、2026-12-07）：第24回は、合格発表ページとその訂正ページに問題の採点除外等の取扱いの掲載はなかった（訂正は卒業延期による受験無効者を合否判定した処理誤りの訂正で、問題の採点に関するものではない）。午前問16は通常の正答として扱う。第25回は、採点除外等の取扱いをした問題は午前第4問のみ（複数の選択肢を正解として採点）と合格基準に明記されており、午後問58は対象外。第27回は、合格発表ページに採点除外等の取扱いの掲載がなく、午後問59は通常の正答として扱う。第25回午後問58の正答内容の精査結果：化膿性骨髄炎について誤っているものを問う問題で、正答は「初発時から骨膜反応を認める」（選択肢2）であり、残りの選択肢（骨付近の化膿創からの波及が感染経路にあること、化膿巣の周囲に骨柩が形成されること、成人では基礎疾患として糖尿病があること）は正しい記述として扱われていることを確認した。問題文・選択肢の文は写していない。
- NCC 利用条件の確認結果：国立がん研究センター公式ホームページの「コンテンツ利用について」（2026年4月1日更新）を原典で読んだ。コンテンツは特記がない限り同センターに帰属し、政府標準利用規約ではなく同センター独自の利用ルールの下で、出典の記載、事実に基づき誤認させないこと、編集・加工した旨の記載などを条件に、複製・公衆送信・翻案等と商用利用が認められる。写真・イラスト・図表などは適用外である。したがって SRC-7000 は GOV_JP ではなく RESTRICTED とし、事実だけを自作の文で使う扱いとした。
- JAID/JSC 本文の可否：JAID/JSC感染症治療ガイド（2014年版・2019年版・2023年版）はいずれも書籍（冊子版）で、Web版は学会員限定とされており、本文を実際に読むことはできなかった。目次で「骨髄炎・関節炎」の章の存在は確認できたが、目次は点に数えないため、JG-002 の主出典にはせず、読める論文2点（SRC-7002・SRC-7003）と国家試験の問題と正答で3点を組んだ。
- JK-006 の正式名称等の確認結果：ガイドライン本文（自治体の公式ページに掲載された全文と、厚生労働省の概要資料）で確認した。正式名称は「あん摩業、マッサージ業、指圧業、はり業、きゅう業若しくは柔道整復業又はこれらの施術所に関して広告し得る事項等及び広告適正化のための指導等に関する指針」、通称は「あはき・柔整広告ガイドライン」、日付は令和7年2月18日、発出主体は厚生労働省（医政局長通知）である。本文では、医療広告ガイドライン（平成30年5月8日付け医政発0508第1号厚生労働省医政局長通知別紙3）を参考に作成したことが明記されている。
- JK-007 の確認結果：関東信越厚生局の公表ページ（SRC-7007）で、請求内容に不正又は著しい不当が認められた場合に受領委任の取扱いを中止し措置内容を公表すること、中止前の辞退・施術所廃止の場合は中止相当として公表することを確認した。近畿厚生局の集団指導資料（SRC-7008）で、地方厚生（支）局と都道府県が指導監査要綱に基づき集団指導・個別指導・監査を行う枠組みを確認し、関東信越厚生局の公表文書（SRC-7014、令和7年7月1日）で、監査を経た中止相当の公表事例と「以後原則5年間は新たに受領委任の取扱いができない」ことを確認した。公表事例の個人名・施術所名は本書に写していない。
- JG-003 の確認結果：頭部外傷治療・管理のガイドライン第4版（SRC-1921）は書籍で本文を読めなかったため点に数えなかった。代わりに、本文を読める NICE ガイドライン NG232（SRC-7004）、ANZ Concussion Guidelines（SRC-7009）、高齢者災害時医療ガイドライン2011（試作版）の頭部外傷の節（SRC-7010）の3点で組んだ。
- JG-004 の確認結果：腰痛診療ガイドライン2019 改訂第2版（SRC-1789）の本文（レッドフラッグの記載）は、書籍のため読めなかった（確認できたのは二次的な要約資料のみで、点に数えていない）。本文を読める Traeger ら 2017（SRC-7005）、Casser ら 2016（SRC-7012）、Medicina 2025 の総説（SRC-7011）の3点で組んだ。
- JD-006 の確認結果：「関節可動域表示ならびに測定法」（2022年4月改訂）の全文を公表資料で読み、基本肢位を0度とすること、原則として他動運動の測定値を表記すること、自動運動の場合は明記して括弧で表示すること、通常は5度刻みで測定すること、異なる肢位や特記事項を併記することを確認した。
- 既存出典・参照カードの確認：SRC-5902・SRC-5864・SRC-1921・SRC-1789・SRC-6200・SRC-5456 は data/sources/sources.yaml で番号と書誌を確かめて再利用した（SRC-5864 は本パートでは使わなかった）。参照カード BO-001・BO-003・BO-006・BO-010・BO-011、NI-023・NI-024・NI-025、SP-011、TJ-001・TJ-004・TJ-007・TJ-008 は data/facts/ の実物で存在を確認した。
- 形式の確認：(b) の YAML はパースできることを確認した（書き出し後に検証する）。PMID・DOI は文字列で書いた。「 #」を含むプレーンな値は使っていない。

#### パートB（JF-006〜010）

### 3点の内訳（どの資料の本文で何を確かめたか）

- JF-006（肋骨骨折）：SRC-7020（本文：X線の見逃しとCTの感度、フレイルチェスト・胸壁不安定での手術的固定、保存療法の中心は鎮痛）、SRC-7021（本文：深呼吸・咳・運動で増強する疼痛、酸素飽和度の確認、X線・CTによる診断）、SRC-7022（本文：限局性圧痛・皮下出血・軋轢音、奇異性運動、CTが検出の標準）。3点とも論文の全文をブラウザで読みました。固定帯による胸郭固定は3点のいずれにも根拠がなく、主張に入れていません。
- JF-007（上腕骨近位部骨折）：SRC-7023（本文：機転の聴取、皮膚・脱臼合併、神経血管の記録、スリング様の短期間固定、手術適応の判断材料）、SRC-7024（本文：腋窩神経を中心とする神経・血管確認、複数方向の画像、安定した骨折の保存療法）、SRC-7025（本文：三角筋による腋窩神経確認、末梢脈拍、X線の方向とCT、スリング固定）。型別の整復・固定肢位は3点に共通の記載がなく、入れていません。
- JF-008（上腕骨骨幹部・遠位部骨折）：骨幹部は SRC-7026（本文：橈骨神経確認と操作前後の再確認、脈拍、X線、U字副子・肘上ギプスから機能的装具への流れ）と SRC-7027（本文：U字副子と機能的装具はいずれも用いられる）。遠位部は SRC-7028（本文：X線・CT、非手術は転位のないものに限り一時的副子）と SRC-7029（本文：肘X線とCT、非手術は安定・転位の小さいものに限る、尺骨神経への配慮）。部位で資料を分けたうえで、診察の共通部分（神経・血管・皮膚・X線）は複数資料で一致しています。
- JF-009（前腕骨骨折）：SRC-7030（本文：機転、神経血管・皮膚の確認、X線2方向、両骨骨折のシュガートング副子と手術への接続、尺骨単独骨折の保存の分け方）、SRC-7031（本文：Galeazzi の定義、診察所見、肘・手関節を含むX線）、SRC-7032（本文：Monteggia の定義、肘・手関節を含む前腕全体のX線）。数値基準は1点のみのため不採用としました。
- JF-010（手根骨・中手骨・指骨）：舟状骨は SRC-7033 と SRC-7036、中手骨は SRC-7034、指骨は SRC-7035 と SRC-7036 で、それぞれ本文を読み、診察項目と固定法（母指スパイカ、尺側溝型副子、バディテーピング、整復後のX線確認）の一致を確かめました。固定肢位の角度は1点のみのため不採用としました。

### その他の確認

- 書誌（DOI・PMID・ライセンス表示）は、PMC の各論文ページの本文冒頭（版権・ライセンス表示、PMCID・PMID）と出版社ページで確かめました。PMID・DOI は文字列として書いています。確認できなかったもの（SRC-7022 の PMID、SRC-7030・7036 の DOI）は null とし、理由を (d) に残しました。
- 既存出典との重複：sources.yaml を PMID で検索し、今回の17件はいずれも既存登録がないことを確かめました。新規番号は依頼の範囲 SRC-7020〜7039 から連番で振り、7037〜7039 は未使用です。
- 既存カードとの関係：病態・治療方針の詳細は医学カードが担う範囲とし、本パートのカードは柔道整復の診察と、論文で確認できた固定・紹介の判断に限りました。JT1 の JF-004（Colles骨折）・JF-005（鎖骨骨折）とは部位が重ならず、重複はありません。
- 効果の主張は作っていません。数値は、3点で一致したものがなかったため、主張文には角度・期間・割合の数値を入れていません。
- カード形式は JT1 の JF-004・JF-005 に合わせました（condition は region「日本」・対象「柔道整復師の学生」、kokushi は「柔道整復師国試2022 …」の形、core_curriculum は null、publication_info は created '2026-12-07'・status draft・verifier/verified_at/superseded_by は null）。

#### パートC（JF-011〜014・JL-004〜008）

### 3点の内訳（各カード）

- JF-011：SRC-7040（Medicina 2022、PMC 全文）の Diagnosis の節で、近位部骨折の疼痛・荷重不能・短縮と外旋を確認。SRC-7041（Case Rep Med 2018、PMC 全文）と SRC-7042（Indian J Crit Care Med 2008、PMC 全文）で、脂肪塞栓症候群の3徴（呼吸障害、神経症状、点状出血）と長管骨骨折との関係を確認。書誌（DOI・PMID・PMCID・CC BY 表示）は PMC 本文で照合した。
- JF-012：SRC-7043（Cureus 2021、PMC 全文）で脛骨・腓骨骨幹部骨折後のコンパートメント症候群の症例と、痛みがなくても否定できないことを確認。SRC-7044（Curr Rev Musculoskelet Med 2012、PMC 全文）で手がかりとなる所見と脈拍消失が遅い所見であることを確認。SRC-7045（Malays Orthop J 2023、PMC 全文）で脛骨骨幹部骨折に伴うコンパートメント症候群の臨床診断の進め方を確認。これに国試第31回 午前 問35（SRC-6214）を固定の裏づけとして加えた。
- JF-013：SRC-7046（EFORT Open Rev 2018、PMC 全文）で安定性の評価と内側構造の重要性を確認。SRC-7047（Med J Armed Forces India 1999、PMC 全文）の Classification と Clinical Examination の節で Lauge-Hansen・Danis-Weber の両分類と診察項目を確認。SRC-7048（Annu Proc Assoc Adv Automot Med 2004、PMC 全文）で Lauge-Hansen 分類の各型の記述を確認。
- JF-014：SRC-7049（Mo Med 2018、PMC 全文）の Fractures の節で不完全骨折（塑性変形、隆起骨折、青枝骨折）と Salter-Harris 分類（II型が最も多い）を確認。SRC-7050（Indian J Orthop 2021、PMC 全文）でリモデリングの進み方（年齢とともに小さくなる、回旋はほとんど矯正されない）を確認。SRC-7051（Hand Clin 2013、PMC 全文）で成長板が成熟した骨より弱いこと、厚い骨膜とリモデリングを確認。
- JL-004：SRC-7064（J Clin Orthop Trauma 2021、PMC 全文）を主出典とし、SRC-7052（Pan Afr Med J 2015、PMC 全文）で上腕動脈・正中神経の所見を伴う脱臼の症例と総説、SRC-7053（Sports Health 2014、PMC 全文）で後方脱臼の頻度と評価・整復・整復後の管理を確認。これに国試第31回 午前 問20（SRC-6214、固定肢位90度屈曲位）を加えた。
- JL-005：SRC-7056（Dtsch Arztebl Int 2018、PMC 全文）で診断の進め方とヒポクラテス法の手順（母指の位置、下方への圧の次に後方への圧）を確認。SRC-7054（Ann Ibadan Postgrad Med 2017、PMC 全文）で前方脱臼の症例群とヒポクラテス法による管理を確認。SRC-7055（BMJ Case Rep 2009、PMC 全文）で両側前方脱臼の症例と整復法の総説を確認。
- JL-006：SRC-7057（J Am Acad Orthop Surg 2013、PMC 全文）で PIP 関節の骨折脱臼の型と評価を確認。SRC-7058（Eplasty 2024、PMC 全文）で整復できない原因（掌側板・屈筋腱の入り込み）と観血的整復、安定時のバディテーピングと早期運動を確認。SRC-7053（Sports Health 2014、PMC 全文）で指関節脱臼の評価・整復の枠組みを確認。
- JL-007：SRC-7053（Sports Health 2014、PMC 全文）の Patellar Dislocations の節で外側脱臼、自然整復、関節血腫、不安感と内側圧痛、膝伸展と内側方向の力による整復を確認。SRC-7059（J Orthop 2023、PMC 全文）で不安感をみる検査の位置づけを確認。SRC-7060（EFORT Open Rev 2019、PMC 全文）で内側膝蓋大腿靱帯の役割と整復後の画像確認を確認。
- JL-008：SRC-7061（Case Rep Surg 2017、PMC 全文）で膝関節脱臼後の膝窩動脈血栓性閉塞の症例とスクリーニングの総説を確認。SRC-7062（Trauma Surg Acute Care Open 2018、PMC 全文）で後方脱臼と膝窩動脈損傷、整復後も拍動がない場合の進め方を確認。SRC-7063（Eur J Trauma Emerg Surg 2022、PMC 全文）で膝関節脱臼に伴う膝窩動脈損傷が下肢を脅かす損傷であることを確認。血管損傷の hard signs の枠組みは既存カード TJ-045 を参照した（data/facts/TJ.yaml で実在を確認）。

### 書誌・形式の照合

- 全25件の新規出典の DOI・PMID は PubMed（NCBI E-utilities の esummary 応答）と PMC 本文で照合した。PMID・DOI は文字列で書いた。DOI のない4件は (d) に記録した。
- 既存出典との重複：25件すべての PMID を data/sources/sources.yaml と照合し、既存登録がないことを確認した（新規登録として SRC-7040〜7064 を振った）。SRC-6214 は JT1 追加分で提案された第31回の番号を再利用した。
- 参照した既存カード TJ-045 と JS-002 は data/facts/（TJ.yaml、JS.yaml）で実在を確認した。MS-001、BD-001〜006 は分割案の「既存カードとの関係」に従って参照として uncertainty に書いた。
- 国家試験の採点除外の確認：厚生労働省「第31回柔道整復師国家試験の合格発表について」で、採点除外等の取扱いは午前第123問・午後第57問・第69問（いずれも複数の選択肢を正解として採点）であり、本パートで使った午前問20・問35は対象外であることを確認した（2026-12-07）。問題文・選択肢の文は写していない。
- 形式：JT1 の JF-004・JL-002・JL-003 の構成（assertion は対象を plain_statement_ja に含む形、condition は region「日本」・対象「柔道整復師の学生」、provenance、uncertainty、curriculum、publication_info）を踏襲した。kokushi は「柔道整復師国試2022 …」の形、core_curriculum は null、publication_info は created '2026-12-07'、status draft、verifier・verified_at・superseded_by は null とした。
- 効果の主張は含めていない。数値は、国試の正答そのものである JL-004 の固定肢位（90度屈曲位）を除き、3点で一致した値を確認できなかったものは書いていない。

#### パートD（JS・JB・JH・JU・JM・JD-005）

各カードについて、点に数えた資料の本文で何を確かめたかを記す。いずれのカードも、教科書は点に数えていない。

- JS-004（3点）
  - SRC-7065（Jain ら 2009、PMC全文）：前十字靱帯損傷の診察に Lachman テスト・前方引き出しテスト・pivot shift テストが一般に用いられ、半月板損傷には McMurray テストが用いられること、各検査の精度にはばらつきがあることを本文で確認。
  - SRC-7066（Shekarchi ら 2020、PMC全文）：半月板損傷の診察で McMurray テスト・関節裂隙圧痛・Thessaly テストが比較され、検査ごとに感度・特異度が異なることを本文で確認。
  - SRC-7067（Blyth ら 2015、PMC全文＝HTA報告書）：Thessaly・McMurray・Apley・関節裂隙圧痛の各検査はいずれも単独では診断精度が低く、MRI の代替にはならないことを本文で確認。
  - 3点の一致点：徒手検査の顔ぶれ（靱帯は Lachman・前方引き出し・pivot shift、半月板は関節裂隙圧痛・McMurray など）と、「単独の検査で確定できない」という限界。
- JS-005（3点）
  - SRC-7069（Côté ら 2016、OPTIMa ガイドライン全文）：推奨1（重大な病態を除外してからグレードI〜IIIに分ける）、推奨3（経過がおおむね良好なことを教育し活動と運動の維持を伝える）、推奨4・6・7（頸椎カラーを提供しない）を本文で確認。
  - SRC-7068（Bussières ら 2016、ガイドライン全文）：手技療法・自己管理の助言・運動を組み合わせた多面的な進め方が、発症早期・持続期の頸部痛とむち打ち関連障害の双方で示されることを本文で確認。
  - SRC-7070（IMMEX の臨床ガイドライン、公式ページ本文）：むち打ちのグレードI〜IVの定義（IVは骨折・脱臼）、警告所見（脊髄・神経根の障害、動脈解離など）、画像の要否の判断（Canadian C-spine rule）を本文で確認。
  - 3点の一致点：重大な病態の除外を先に行うこと、グレードで捉えること、説明と活動維持を基本に多面的に進めること。
- JB-004（3点）
  - SRC-7071（Boyd ら 2009、全文）：副子は全周性でなく腫脹に対応でき急性期に向くこと、ギプスは全周性で固定性が高いが合併症の危険が高いこと、固定の前後に皮膚と神経血管の状態を評価することを本文で確認。
  - SRC-7072（University of Hawai'i の教材、本文）：一時的な副子の材料はプラスターとグラスファイバーが主で、石膏は成形性に優れるが重く扱いにくく、グラスファイバーは軽く強く速く固まるが成形の自由度が低いこと、既製の副子があることを本文で確認。
  - SRC-7073（富士市のハンドブック、本文）：副子は骨折部の上下の関節を含む十分な長さ・強さ・幅のものを用いることを本文で確認。
  - 3点の一致点：材料の主役は石膏とグラスファイバーで性質が対照的であること、副子とギプスの使い分けの軸（腫脹への対応と固定性）。
- JH-004（3点。効果の主張は臨床研究に基づく）
  - SRC-7075（Hübscher ら 2010、系統的レビューの全文）：多要素の固有受容・神経筋トレーニングが下肢外傷・急性膝外傷・足関節捻挫のリスクを下げたという統合結果を本文で確認（数値は1資料だけの値のためカードには書いていない）。
  - SRC-7076（Zech ら 2010、系統的レビュー）：バランス訓練が姿勢の制御と機能的バランスを改善することを本文で確認。
  - SRC-7074（Ardern ら 2016、合意声明の全文）：競技復帰は参加への復帰・競技への復帰・パフォーマンスへの復帰の3要素からなる連続体であり、判断は組織の回復・競技の要求・心理的な準備などを評価し関係者で共有して行うことを本文で確認。
- JU-004（3点）
  - SRC-7080（厚生労働省の審議会議事録、本文）：日本柔道整復師会の説明として、柔術の殺法と活法の由来、大正9年の公認による復活、昭和45年に単行法として柔道整復師法が成立したことが述べられていることを本文で確認。
  - SRC-7081（栃木県柔道整復師会の会報、本文）：大正9年の柔道整復術公認、昭和45年3月31日の柔道整復師法の国会可決成立の経緯を本文で確認。
  - SRC-5456（柔道整復師法）：昭和45年法律第19号として制定された現行法であることを法令そのもので確認。
  - 3点の一致点：大正9年の公認と昭和45年の単行法制定という2つの節目。
- JM-003（3点）
  - SRC-7077（Pirker & Katzenschlager 2017、PMC全文）：歩行障害の臨床的な見分け方として、歩行の観察項目と歩行パターンの分類（疼痛性、トレンデレンブルグ、失調性、パーキンソン性など）を本文で確認。
  - SRC-7078（Salzman 2010、全文）：高齢者の代表的な歩行パターンの表で、疼痛性跛行（可動域の制限、跛行、歩幅が短く体重を十分にかけられない）などの特徴を本文で確認。
  - SRC-7079（小児の股関節診察の総説、PMC全文）：疼痛性跛行は患側の立脚期が短くなること、トレンデレンブルグ歩行では支持側と反対の骨盤が下がること、両側の外転筋の弱さではよちよち歩行になることを本文で確認。
  - 3点の一致点：疼痛性跛行とトレンデレンブルグ歩行の特徴づけ。
- JD-005（3点）
  - SRC-7073（富士市のハンドブック、本文）：止血は直接圧迫止血法が基本であること、骨折の手当（骨折部と付近の関節を動かさない、上下の関節を含む長さの副子で固定する、骨を戻そうとしない）、捻挫・脱臼の手当（安静・冷却・圧迫・挙上）を本文で確認。
  - SRC-7082（日本赤十字社の応急手当の解説、本文）：直接圧迫止血が最も基本的で確実な方法であること、骨折が疑われれば骨折として手当てすること、固定後は保温し末梢を観察できるようにすることを本文で確認。
  - SRC-7071（Boyd ら 2009、全文）：固定の前後に皮膚・神経血管の状態を評価することを本文で確認。
  - 3点の一致点：直接圧迫止血が基本であること、骨折は動かさず副子で固定すること、固定前後の神経血管の確認。
- 書誌の照合：論文の DOI・PMID・PMCID は PubMed／PMC の掲載ページで確認した（SRC-7065〜7064、7066、7069〜7074）。PMID・DOI は文字列としてカードに書いた。既存カード TJ-064・OS-044・TJ-007・TJ-008・KN-001・NT-001・EV-016・RB-007・OM-004 は data/facts/ に実在することを確認した（RB-007・OM-004 は JH-005 を作らなかった理由の中で参照した）。

## 6. 納品前検証の記録（独立検証）

作成と分離して、最終ファイル自体を検証した（2026-12-07）。詳細は検証担当の記録による。

- 納品可否に影響する要修正は2件で、いずれも反映した。第一に、SRC-7011（Medicina 2025 の総説）は原典に CC BY 4.0 の明記があったため、ライセンス表示を改め source_class を UNKNOWN から OPEN に変更し、§3 の未解決事項から外した。第二に、SRC-7012 の著者名の誤り（Cassen → Casser）を、出典表・JG-004 の uncertainty・§5 の3か所（計5か所の表記）で訂正した。
- 書誌は、PMID を持つ新規59件が全件 PubMed 原典と一致し、DOI のない8件も矛盾はなかった。JG-001 の SRC-7000（国立がん研究センター）を GOV_JP でなく RESTRICTED とした判断は、公式の利用条件（独自ルール）が原典で確認でき正しいものだった。SRC-7009 の UNKNOWN と、SRC-7012・7049・7053・7056・7064 の RESTRICTED は原典の表示と整合した。
- 件数は、カード28件・欠番2件（JB-005、JH-005）が §4 と一致し、出典表87件（新規74＋国試8＋再利用5）、未使用 SRC の記述も実数と一致した。国試8件（SRC-6209〜6216）の回対応は JT1 追加分の提案表と完全一致し、二重登録はなかった（6208〜6216 は sources.yaml 未登録の提案段階である旨も記録済み）。
- 3点確認は、部位別の骨折・脱臼14件が論文本文を主たる点とし教科書を点に数えていないこと、確認できなかった型・数値が主張に入っていないことを確認した。登録側の判断を求める点として、JF-008・JF-010 の点の構成が「論文3点」の形と異なること、JD-006 が学会文書を主出典とする実質2点で「公的な測定法のため3点不要」という作成側解釈に依っていることを残す（いずれも uncertainty に明記済み）。
- JG-002 で JAID/JSC ガイドラインを主出典にしていないこと、JK-006 の正式名称・発出日・発出主体が原典と一致することを確認した。未解決として残すもの：第24回・第25回・第27回の採点除外の原典再確認（作成側の記録と矛盾する情報はなかった）、JK-006 の通知番号（医政発0218第1号）の原典確定、JG-001 の SRC-7000 の URL の表記（スラッシュ二重）の登録時の再確認、JK-006 のカードの URL が厚労省の概要資料 PDF を指している点の登録時の差し替え検討。

