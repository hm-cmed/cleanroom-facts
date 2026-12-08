# HOLD1a 柔道整復 保留カード23件の補強

作成：2026-12-08。依頼文：`round_HOLD1_request.md`（2026-12-08、三原の決定）。対象は JT1 で保留された柔道整復の23件（JU-003、JM-001・002、JD-001〜004、JF-001〜005、JL-001〜003、JS-001・003、JB-001〜003、JH-001〜003）。もとのカード本文は `raw/JT1_judo_therapy.md`、保留の記録は `proposals/new_professions/JT1_hold_book_check_20261206.md` と `JT1_addendum_20261206.md`。

## 進め方と結果の要約

- 補強ルール（依頼文 §1）に従い、3点確認の点は (a) 柔道整復師国家試験の問題と正答（回が違っても合わせて1点）、(b) WHO 用語集（2007年版・2022年版を合わせて1点）、(c) 論文・公的資料（独立した資料ごとに1点）の3種類だけで数えた。教科書は点に数えていないため、もとのカードの主出典だった教科書（柔道整復学・理論編、実技編、包帯固定学、出題基準など）は本書では出典として使っていない。WHO 用語集は中医学の用語集であり、本23件の主張（整形外科外傷・施術の手順）に対応する用語・定義はなかったため、点として使っていない。
- 主出典は論文・公的資料・法令のいずれかにした。国家試験は主出典にしていない。
- 主張文は、3点でそろった部分だけに絞った。そろわなかった部分（固定肢位・固定期間、説明の項目列挙、評価の目的・時期、基本包帯法の6種、手技療法の基本型7種など）は主張から外し、各カードの uncertainty と本書の未解決事項・欠番候補に、確かめた資料とともに記録した。
- 結果：**作成17件**（JF-001・002・003・004・005、JL-002・003、JD-001・002・003・004、JM-002、JS-001・003、JB-001・002、JH-003）、**欠番にする候補6件**（JU-003、JM-001、JL-001、JB-003、JH-001、JH-002）。
- 新規出典は SRC-8400〜8416・8418〜8428 の28件を割り当て、SRC-8417 と SRC-8429 は未使用（SRC-8417 は、納品前独立検証で既存登録の SRC-6360 と同一出典であることが判明したため、既存番号に差し替えた。詳細は §5 の独立検証の追記）。JT1 で提案済みの SRC-6206（療養費の算定基準の実施上の留意事項通知）は、依頼文 §1-7 の「提案済みの番号があれば使う」に従い、そのまま使った（sources.yaml 未登録である旨は未解決事項に記録）。
- 国家試験の出典は回ごとに1件とし、登録済みの SRC-6210〜6216 を再利用した（第24回の SRC-6209 は本書では使っていない）。第26回は未登録だったため新規に SRC-8427 を割り当てた。使う問題については、厚生労働省の各回合格発表ページで採点除外・正答の訂正の対象でないことを確かめ、回・午前午後・問題番号を各カードの uncertainty に書いた。問題文・選択肢の文は写していない。

## 1. 出典表

### 再利用（既存の登録）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-1952 | Einhorn TA, Gerstenfeld LC. Fracture healing: mechanisms and interventions. Nat Rev Rheumatol. 2015;11(1):45-54 | 10.1038/nrrheum.2014.164 | 25266456 | Nature Reviews Rheumatology（CC表示なし） | B | RESTRICTED | JF-003 |
| SRC-1953 | Beeharry MW, Ahmad B. Principles of Fracture Healing and Fixation: A Literature Review. Cureus. 2024 | 10.7759/cureus.76250 | 39717521 | CC BY 4.0 | B | OPEN | JF-003、JB-001、JH-003 |
| SRC-1957 | Dubois B, Esculier JF. Soft-tissue injuries simply need PEACE and LOVE. Br J Sports Med. 2020;54(2):72-73 | 10.1136/bjsports-2019-101253 | 31377722 | British Journal of Sports Medicine（CC表示を確認できず） | B | RESTRICTED | JS-001 |
| SRC-1962 | Kobayashi L, Coimbra R, Goes AMO, et al. American Association for the Surgery of Trauma-World Society of Emergency Surgery guidelines on diagnosis and management of peripheral vascular injuries. J Trauma Acute Care Surg. 2020;89(6):e175-e182 | 10.1097/TA.0000000000002967 | 33230048 | The Journal of Trauma and Acute Care Surgery（CC表示なし） | B | RESTRICTED | JD-002 |
| SRC-1964 | Järvinen TAH, Järvinen TLN, Kääriäinen M, Kalimo H, Järvinen M. Muscle injuries: biology and treatment. Am J Sports Med. 2005;33(5):745-764 | 10.1177/0363546505274714 | 15851777 | The American Journal of Sports Medicine（CC表示なし） | B | RESTRICTED | JS-003 |
| SRC-5456 | 柔道整復師法（昭和45年法律第19号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | JH-003 |
| SRC-5865 | 医療法（昭和23年法律第205号、現行法） | null | null | 法令本文（著作権法第13条により著作権の目的とならない） | C | GOV_JP | JD-003 |
| SRC-5902 | 日本整形外科学会・日本リハビリテーション医学会・日本足の外科学会. 関節可動域表示ならびに測定法（2022年4月改訂）. 日本整形外科学会雑誌. 2022;96:75-86 | null | null | ライセンス表示を確認できず | B | RESTRICTED | JM-002 |
| SRC-7030 | Patel DS, Statuta SM, Ahmed N. Common Fractures of the Radius and Ulna. Am Fam Physician. 2021;103(6):345-354 | null | 33719378 | © American Academy of Family Physicians（CC表示なし） | B | RESTRICTED | JF-004 |
| SRC-7043 | Aleisawi H, Alsager G, Pasha A. Is It Compartment Syndrome? Two Case Reports and Literature Review. Cureus. 2021;13(10):e19083 | 10.7759/cureus.19083 | 34824949 | CC BY 4.0 | B | OPEN | JD-002 |
| SRC-7044 | Taylor RM, Sullivan MP, Mehta S. Acute compartment syndrome: obtaining diagnosis, providing treatment, and minimizing medicolegal risk. Curr Rev Musculoskelet Med. 2012;5(3):206-213 | 10.1007/s12178-012-9126-y | 22644598 | PMC 収載は著者原稿（CC 表示なし） | B | RESTRICTED | JD-002 |
| SRC-7053 | Skelley NW, McCormick JJ, Smith MV. In-game Management of Common Joint Dislocations. Sports Health. 2014;6(3):246-255 | 10.1177/1941738113499721 | 24790695 | © The Author(s)（CC 表示を確認できず） | B | RESTRICTED | JL-002 |
| SRC-7071 | Boyd AS, Benjamin HJ, Asplund C. Splints and Casts: Indications and Methods. Am Fam Physician. 2009;80(5):491-499 | null | 19725490 | © American Academy of Family Physicians（CC表示なし） | B | RESTRICTED | JD-002、JB-001、JB-002、JH-003 |
| SRC-7074 | Ardern CL, Glasgow P, Schneiders A, Witvrouw E, Clarsen B, Cools A, Gojanovic B, Griffin S, Khan KM, Moksnes H, Mutch SA, Phillips N, Reurink G, Sadler R, Silbernagel KG, Thorborg K, Wangensteen A, Wilk KE, Bizzini M. 2016 Consensus statement on return to sport from the First World Congress in Sports Physical Therapy, Bern. Br J Sports Med. 2016;50(14):853-864 | 10.1136/bjsports-2016-096278 | 27226389 | British Journal of Sports Medicine（CC表示を確認できず） | B | RESTRICTED | JH-003 |
| SRC-7082 | 日本赤十字社. 応急手当（同社ホームページに掲載された止血法・骨折の手当・包帯の解説） | null | null | 日本赤十字社の公表資料（CC表示なし） | B | RESTRICTED | JB-001 |
| SRC-6210 | 厚生労働省. 第25回柔道整復師国家試験 問題および正答番号（2017年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JF-002、JF-003 |
| SRC-6211 | 厚生労働省. 第27回柔道整復師国家試験 問題および正答番号（2019年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JD-003、JD-004 |
| SRC-6212 | 厚生労働省. 第28回柔道整復師国家試験 問題および正答番号（2020年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JF-002、JF-003、JD-002、JH-003 |
| SRC-6213 | 厚生労働省. 第29回柔道整復師国家試験 問題および正答番号（2021年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JL-002、JD-001、JH-003 |
| SRC-6214 | 厚生労働省. 第31回柔道整復師国家試験 問題および正答番号（2023年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JF-001、JF-003、JM-002、JS-001 |
| SRC-6215 | 厚生労働省. 第32回柔道整復師国家試験 問題および正答番号（2024年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JL-003、JD-004、JB-001、JB-002 |
| SRC-6216 | 厚生労働省. 第33回柔道整復師国家試験 問題および正答番号（2025年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JF-005、JD-001、JD-003、JB-001、JB-002、JH-003 |
| SRC-6360 | Bleakley CM, Glasgow P, MacAuley DC. PRICE needs updating, should we call the POLICE? Br J Sports Med. 2012;46(4):220-221 | 10.1136/bjsports-2011-090297 | 21903616 | British Journal of Sports Medicine（CC表示なし） | B | RESTRICTED | JS-001 |

### 提案済み番号の使用（JT1 で提示、sources.yaml 未登録）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-6206 | 厚生労働省保険局医療課長通知. 柔道整復師の施術に係る療養費の算定基準の実施上の留意事項等について（平成9年4月17日 保険発第57号、最終改正 令和8年6月1日） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JD-002、JD-004、JH-003 |

### 新規（SRC-8400〜8429、本書の担当範囲）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-8400 | Meinberg EG, Agel J, Roberts CS, Karam MD, Kellam JF. Fracture and Dislocation Classification Compendium—2018. J Orthop Trauma. 2018;32 Suppl 1:S1-S170 | 10.1097/BOT.0000000000001063 | 29256945 | © 2018 AO Foundation／Orthopaedic Trauma Association（CC表示なし） | B | RESTRICTED | JF-001 |
| SRC-8401 | Patel NK, Horstman J, Kuester V, Sambandam S, Mounasamy V. Pediatric Tibial Shaft Fractures. Indian J Orthop. 2018;52(5):522-528 | 10.4103/ortho.IJOrtho_486_17 | 30237610 | CC BY-NC-SA 4.0 | B | RESTRICTED | JF-001 |
| SRC-8402 | ElHawary H, Baradaran A, Abi-Rafeh J, Vorstenbosch J, Xu L, Efanov JI. Bone Healing and Inflammation: Principles of Fracture and Repair. Semin Plast Surg. 2021;35(3):198-203 | 10.1055/s-0041-1732334 | 34526868 | Thieme（CC表示なし、全権利留保型） | B | RESTRICTED | JF-003 |
| SRC-8403 | Abraham MK, Scott S. The emergent evaluation and treatment of hand and wrist injuries. Emerg Med Clin North Am. 2010;28(4):789-809 | 10.1016/j.emc.2010.06.004 | 20971392 | Elsevier（CC表示なし、全権利留保型） | B | RESTRICTED | JF-004 |
| SRC-8404 | Lim JA, Loh BLC, Sylvestor G, Khan W. Perioperative management of distal radius fractures. J Perioper Pract. 2021;31(10) | 10.1177/1750458920949463 | 32894999 | CC BY-NC 4.0 | B | RESTRICTED | JF-004 |
| SRC-8405 | Waldmann S, Benninger E, Meier C. Nonoperative Treatment of Midshaft Clavicle Fractures in Adults. Open Orthop J. 2018;12:1-6 | 10.2174/1874325001812010001 | 29430265 | CC BY 4.0 | B | OPEN | JF-005 |
| SRC-8406 | Lenza M, Faloppa F. Conservative interventions for treating middle third clavicle fractures in adolescents and adults. Cochrane Database Syst Rev. 2016;(12):CD007121 | 10.1002/14651858.CD007121.pub4 | 27977849 | © 2016 The Cochrane Collaboration（CC表示なし） | B | RESTRICTED | JF-005 |
| SRC-8407 | Watson S, Allen B, Grant JA. A Clinical Review of Return-to-Play Considerations After Anterior Shoulder Dislocation. Sports Health. 2016;8(4):336-341 | 10.1177/1941738116651956 | 27255423 | © The Author(s)（CC 表示を確認できず） | B | RESTRICTED | JL-002 |
| SRC-8408 | Babhulkar A, Pawaskar A. Acromioclavicular joint dislocations. Curr Rev Musculoskelet Med. 2014;7(1):33-39 | 10.1007/s12178-013-9199-2 | 24431027 | © Springer Science+Business Media New York 2014（CC表示なし） | B | RESTRICTED | JL-003 |
| SRC-8409 | de Groot C, Verstift DE, Heisen J, van Deurzen DFP, van den Bekerom MPJ. Management of Acromioclavicular Injuries – Current Concepts. Orthop Res Rev. 2023;15:1-12 | 10.2147/ORR.S340531 | 36814992 | CC BY-NC 3.0 | B | RESTRICTED | JL-003 |
| SRC-8410 | Dent JA (validator: Tibrewal S). Fractures—Long Bones, Upper Limb. Synopsis of Causation. Ministry of Defence (United Kingdom). 2008 | null | null | 英国政府（国防省）の公表文書（ライセンス表示を確認できず） | B | RESTRICTED | JF-002 |
| SRC-8411 | Whiteing NL. Fractures: pathophysiology, treatment and nursing care. Nurs Stand. 2008;23(2):49-57 | 10.7748/ns2008.09.23.2.49.c6671 | 18828294 | Nursing Standard（CC表示なし） | B | RESTRICTED | JF-002 |
| SRC-8412 | Alazzawi S, Sukeik M, King D, Vemulapalli K. Foot and ankle history and clinical examination: A guide to everyday practice. World J Orthop. 2017;8(1):21-29 | 10.5312/wjo.v8.i1.21 | 28144575 | CC BY-NC 4.0 | B | RESTRICTED | JD-001 |
| SRC-8413 | Vomer RP 2nd, York E, DeMatas K, Shah NP, Larick RS, Punj M, Rosario-Concepcion RA, Pujalte GGA. Telemedicine Evaluation of Hip Ailments. Cureus. 2023;15(5):e38900 | 10.7759/cureus.38900 | 37303331 | CC BY 4.0 | B | OPEN | JD-001 |
| SRC-8414 | Masaki S, Ishimoto H, Asai A. Contemporary issues concerning informed consent in Japan based on a review of court decisions and characteristics of Japanese culture. BMC Med Ethics. 2014;15:8 | 10.1186/1472-6939-15-8 | 24495473 | CC BY 2.0 | B | OPEN | JD-003 |
| SRC-8415 | 厚生労働省. 柔道整復師の施術に係る療養費について（平成11年10月20日 保発第144号・老発第682号、厚生省保険局長・厚生省老人保健福祉局長通知。別添に協定書・受領委任の取扱規程を収載） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JD-004、JH-003 |
| SRC-8416 | Mangus BC, Hoffman LA, Hoffman MA, Altenburger P. Basic principles of extremity joint mobilization using a Kaltenborn approach. J Sport Rehabil. 2002;11(4):235-250 | 10.1123/jsr.11.4.235 | null | © 2002 Human Kinetics Publishers, Inc.（CC表示なし） | B | RESTRICTED | JM-002 |
| SRC-8418 | van den Bekerom MPJ, Struijs PAA, Blankevoort L, Welling L, van Dijk CN, Kerkhoffs GMMJ. What is the evidence for rest, ice, compression, and elevation therapy in the treatment of ankle sprains in adults? J Athl Train. 2012;47(4):435-443 | 10.4085/1062-6050-47.4.14 | 22889660 | © by the National Athletic Trainers' Association, Inc（CC表示なし） | B | RESTRICTED | JS-001 |
| SRC-8419 | Mueller-Wohlfahrt HW, Haensel L, Mithoefer K, Ekstrand J, English P, McNally S, Orchard J, Dijk CN, Kerkhoffs GM, Schamasch P, Blottner D, Swaerd L, Goedhart E, Ueblacker P. Terminology and classification of muscle injuries in sport: The Munich consensus statement. Br J Sports Med. 2013;47(6):342-350 | 10.1136/bjsports-2012-091448 | 23080315 | CC BY-NC 3.0 | B | RESTRICTED | JS-003 |
| SRC-8420 | Ernlund L, Vieira LA. Hamstring injuries: update article. Rev Bras Ortop. 2017;52(4):373-382 | 10.1016/j.rboe.2017.05.005 | 28884093 | CC BY-NC-ND 4.0 | B | RESTRICTED | JS-003 |
| SRC-8421 | Heiderscheit BC, Sherry MA, Silder A, Chumanov ES, Thelen DG. Hamstring strain injuries: recommendations for diagnosis, rehabilitation, and injury prevention. J Orthop Sports Phys Ther. 2010;40(2):67-81 | 10.2519/jospt.2010.3047 | 20118524 | PMC 収載は著者原稿（CC 表示なし） | B | RESTRICTED | JS-003 |
| SRC-8422 | Grabau JD, Hoopes HT, Ho C. Upper Extremity Splint Application. J Pediatr Soc North Am (JPOSNA). 2025;12:100239 | 10.1016/j.jposna.2025.100239 | 40799458 | CC BY-NC-ND 4.0 | B | RESTRICTED | JB-001 |
| SRC-8423 | Ramalingam W, Lamer S. Lower Extremity Cast Application. J Pediatr Soc North Am (JPOSNA). 2025;12:100236 | 10.1016/j.jposna.2025.100236 | 40809517 | CC BY-NC-ND 4.0 | B | RESTRICTED | JB-001、JB-002 |
| SRC-8424 | Kingston and Richmond NHS Foundation Trust. Caring for your cast（Kingston Hospital の患者向け案内、同トラストのホームページで公表） | null | null | ライセンス表示を確認できず（英国の公的医療機関の公表ページ） | B | RESTRICTED | JB-002 |
| SRC-8425 | Morshed S. Current Options for Determining Fracture Union. Adv Med. 2014;2014:708574 | 10.1155/2014/708574 | 26556422 | CC BY（Creative Commons Attribution License） | B | OPEN | JH-003 |
| SRC-8426 | Corrales LA, Morshed S, Bhandari M, Miclau T 3rd. Variability in the assessment of fracture-healing in orthopaedic trauma studies. J Bone Joint Surg Am. 2008;90(9):1862-1868 | 10.2106/JBJS.G.01580 | 18762645 | The Journal of Bone and Joint Surgery（CC表示なし） | B | RESTRICTED | JH-003 |
| SRC-8427 | 厚生労働省. 第26回柔道整復師国家試験 問題および正答番号（2018年実施、厚生労働省公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JF-005 |
| SRC-8428 | Saul D, Khosla S. Fracture Healing in the Setting of Endocrine Diseases, Aging, and Cellular Senescence. Endocr Rev. 2022;43(6):984-1002 | 10.1210/endrev/bnac008 | 35182420 | © The Author(s) 2022, Oxford University Press（Standard Journals Publication Model、CC表示なし） | B | RESTRICTED | JF-003 |

未使用：SRC-8417（納品前独立検証で、既存登録の SRC-6360 と同一出典（Bleakley CM ら 2012、POLICE）であることが判明したため、新規番号は使わず既存番号に差し替えた）、SRC-8429（本書の担当範囲 SRC-8400〜8429 のうち、この番号は使わなかった）。

## 2. カード

```yaml
- id: JF-001
  domain: JF
  subdomain: 骨折総論
  assertion:
    plain_statement_ja: 骨折は、骨折線の向きや骨片の数といった形態によって分類される。骨幹部の骨折の形態は、単純な横骨折・斜骨折・螺旋骨折と、より複雑な粉砕骨折（多骨片骨折）に分けられる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8400
    source: Meinberg EG, Agel J, Roberts CS, Karam MD, Kellam JF. Fracture and Dislocation Classification Compendium—2018. J Orthop Trauma. 2018;32 Suppl 1:S1-S170
    doi: 10.1097/BOT.0000000000001063
    pmid: '29256945'
    pmcid: null
    url: null
    source_license: © 2018 AO Foundation／Orthopaedic Trauma Association（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8401（Patel NK ら 2018。骨折パターンを単純な横・斜・螺旋と、より複雑な粉砕・関節内骨折に分ける記述）、SRC-6214（国家試験 第31回 午後 問69・問90。横骨折・斜骨折・螺旋骨折が骨折の型として扱われている）
  uncertainty: "3点で一致を確認：AO/OTA 分類コンペンディウム2018（SRC-8400）の骨幹部骨折の形態の節（simple の下位に spiral・oblique・transverse を置き、多骨片のものを multifragmentary とする）、Patel NK ら（Indian J Orthop、2018、SRC-8401）の分類の段落、国家試験 第31回 午後 問69・問90（SRC-6214）の3点で、形態による分類の一致を確かめた。第31回 午後 問69 は厚生労働省が複数の選択肢を正解として採点した問題であり（同回合格発表で確認。採点上の取扱いの対象は他に午前 問123・午後 問57）、型の存在の傍証としてのみ使った。もとのカードにあった成り立ちによる分類（外傷性・疲労・病的）と皮膚の損傷の有無による分類（開放・閉鎖）は、疲労骨折の傍証（第31回 午後 問70）が国試にあるだけで論文側の正面の裏づけがそろわず、3点に届かなかったため主張に入れていない。Patel らは小児の脛骨骨幹部骨折の総説であり、部位と年代が限られる。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論6 骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-002
  domain: JF
  subdomain: 骨折総論
  assertion:
    plain_statement_ja: 骨折の診察では、疼痛、腫脹、皮下出血斑、機能障害といった症状に加えて、変形、異常可動性、軋轢音の有無を確かめる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8410
    source: 'Dent JA (validator: Tibrewal S). Fractures—Long Bones, Upper Limb. Synopsis of Causation. Ministry of Defence (United Kingdom). 2008'
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 英国政府（国防省）の公表文書（ライセンス表示を確認できず）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8411（Whiteing NL 2008。骨折の身体所見の一覧に異常運動・軋轢音・変形・出血斑・圧痛・機能障害・腫脹を挙げる）、SRC-6212（国家試験 第28回 午後 問68。骨折に固有の症状は骨片の転位）、SRC-6210（国家試験 第25回 午前 問17。異常可動性を確認する際は神経・血管の損傷に注意する）
  uncertainty: "3点で一致を確認：英国防省の公的文書（SRC-8410）の Clinical Features の節（疼痛・腫脹・機能喪失を急性骨折の特徴とし、変形と軋轢音を挙げる）、Whiteing（Nurs Stand、2008、SRC-8411）の骨折の身体所見の一覧、国家試験（第28回 午後 問68、第25回 午前 問17）の3点で、確かめる所見の範囲の一致を確かめた。第28回の採点上の取扱いは午前 問109のみ、第25回は午前 問4のみで、いずれも本カードの問題は対象外（厚生労働省の各回合格発表で確認）。もとのカードにあった、一般的な外傷の症状と骨折に固有の所見の区別は、国家試験では確認できるが論文・公的資料側の明示が弱く、異常可動性や軋轢音を無理に引き起こそうとしない注意も、国家試験（第25回 午前 問17）と英国防省文書（軋轢音は故意に引き起こすべきでないとする）の2点にとどまったため、いずれも主張には入れず、未解決事項に残した。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論6 骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-003
  domain: JF
  subdomain: 骨折総論
  assertion:
    plain_statement_ja: 骨折の治癒は、骨折部に血腫ができて炎症が起きる時期から始まり、軟らかい仮骨（軟性仮骨）ができて骨折部がつながり、やがて硬い骨の仮骨（硬性仮骨）に置き換わり、最後に骨の形と内部構造がもとの状態へ作り替えられるリモデリングの時期へ進む。治癒の進み方は、年齢、固定の安定性、骨折部の血行などに左右される。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-1953
    source: 'Beeharry MW, Ahmad B. Principles of Fracture Healing and Fixation: A Literature Review. Cureus. 2024'
    doi: 10.7759/cureus.76250
    pmid: '39717521'
    pmcid: PMC11665253
    url: null
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-1952（Einhorn & Gerstenfeld 2015。治癒の各相と固定の安定性の節）、SRC-8402（ElHawary ら 2021。二次性治癒の4段階を軟性仮骨・硬性仮骨の語で述べる）、SRC-8428（Saul & Khosla 2022。治癒の4期と加齢による治癒障害）、SRC-6214（国家試験 第31回 午後 問68。治癒過程の順序）、SRC-6210（国家試験 第25回 午後 問70。血腫形成が治癒の起点）、SRC-6212（国家試験 第28回 午後 問72・問76。年齢がリモデリングに関与する側の所見とリモデリング期の段階名）
  uncertainty: "3点で一致を確認：治癒の順序は、Beeharry & Ahmad（Cureus、2024、SRC-1953）の Stages of Fracture Healing の段落（血腫形成から肉芽組織・仮骨形成を経てリモデリングへ）、Einhorn & Gerstenfeld（Nat Rev Rheumatol、2015、SRC-1952）の Phases of fracture healing の節、ElHawary ら（Semin Plast Surg、2021、SRC-8402）の二次性治癒の4段階、国家試験（第31回 午後 問68、第25回 午後 問70）の4資料で一致を確かめた。軟性仮骨・硬性仮骨の語は ElHawary らがそのまま使い、Beeharry らは線維軟骨性仮骨から織骨への置き換えとして対応する過程を述べる。因子については、固定の安定性と血行は SRC-1952・SRC-1953・SRC-8402 で、年齢は SRC-1953（炎症反応と年齢）と Saul & Khosla（Endocr Rev、2022、SRC-8428）と国家試験 第28回 午後 問72で、それぞれ3点の一致を確かめた。第31回の採点上の取扱いは午前 問123・午後 問57・問69、第25回は午前 問4のみ、第28回は午前 問109のみで、本カードの問題はいずれも対象外。もとのカードにあった骨折の部位と形という因子は、国家試験 第28回 午後 問72 の1点しか正面の裏づけがなく、主張に入れていない。各段階の時期の数値は資料間で表記に幅があり書いていない。治癒の枠組み全体（治癒障害を含む）は TJ-035 を参照する。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論6 骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-004
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: Colles骨折は、手をついて転倒したときに生じる橈骨遠位端の骨折で、遠位骨片が背側へ転位し、手関節部がフォーク状に変形する。診察では、疼痛、腫脹、変形に加えて、橈骨動脈の拍動、手指の感覚と運動など神経血管の状態を確かめる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8404
    source: Lim JA, Loh BLC, Sylvestor G, Khan W. Perioperative management of distal radius fractures. J Perioper Pract. 2021;31(10)
    doi: 10.1177/1750458920949463
    pmid: '32894999'
    pmcid: PMC8474299
    url: null
    source_license: CC BY-NC 4.0
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7030（Patel DS ら 2021。受傷機序は手をついて転ぶことが最も多く、神経血管障害の評価が必要）、SRC-8403（Abraham & Scott 2010。背側転位によるフォーク状変形と、正中神経障害に注意した神経血管診察）
  uncertainty: "3点で一致を確認：Lim ら（J Perioper Pract、2021、SRC-8404）の Colles 骨折の節と診察の節（手をついた転倒による受傷、遠位骨片の背側転位と背側への傾き、フォーク状変形、橈骨動脈の拍動・感覚・手指の運動の確認）、Patel DS ら（Am Fam Physician、2021、SRC-7030）、Abraham & Scott（Emerg Med Clin North Am、2010、SRC-8403）の3点で一致を確かめた。もとのカードにあった固定の肢位（整復後に前腕を回内位にし、手関節を軽度に掌屈・尺屈させた肢位で固定するとされる）は、国家試験の正答では確認できる（第31回 午前 問10＝SRC-6214 は手関節の軽度掌屈・尺屈、第30回 午前 問14 は前腕回内を含む組合せ。いずれも採点上の取扱いの対象外）が、論文側は整復後の中間位の固定を基本とし、強い掌屈位の固定は現在の診療では避けられる方向であり、3点がそろわないため主張に入れていない。"
  curriculum:
    kokushi: 柔道整復師国試2022 必修10 コーレス（Colles）骨折の診察および整復、必修11 コーレス（Colles）骨折の固定
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-005
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 鎖骨骨折の保存的な固定法の一つに背8字帯（8字包帯）があり、両肩を後方へ引いた姿勢を保つ。無作為化試験の系統的レビューでは、8字包帯とスリングで肩の機能に差はなく、8字包帯の方が治療中の痛みや不快感が多かったとする試験がある。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8405
    source: Waldmann S, Benninger E, Meier C. Nonoperative Treatment of Midshaft Clavicle Fractures in Adults. Open Orthop J. 2018;12:1-6
    doi: 10.2174/1874325001812010001
    pmid: '29430265'
    pmcid: PMC5791205
    url: null
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-8406（Lenza & Faloppa 2016、Cochrane 系統的レビュー。8字包帯とスリングで肩機能に差がなく、8字包帯で痛み・不快感が多いとした試験がある）、SRC-8427（国家試験 第26回 午前 問21。背8字帯が鎖骨骨折の固定法として扱われている）、SRC-6216（国家試験 第33回 午前 問5。定型的鎖骨骨折の固定で肩甲帯を後方へ引く方向が正答）
  uncertainty: "3点で一致を確認：Waldmann ら（Open Orthop J、2018、SRC-8405）の保存療法の実際（8字包帯が初期治療に一般的に使われること、スリングとの間で治癒期間・偽関節率に差がないこと、8字包帯で不快感・痛みが強いこと）、Lenza & Faloppa の Cochrane 系統的レビュー（2016、SRC-8406）、国家試験（第26回 午前 問21、第33回 午前 問5）の3点で一致を確かめた。第26回の採点上の取扱いは午後 問36のみ、第33回は午前 問39のみで、本カードの問題はいずれも対象外。Waldmann らには、8字包帯による神経圧迫で一過性の腕神経叢麻痺や静脈還流の制限が報告されている旨の記載もある。もとのカードにあった症状（患側の肩が下がって前方へ落ち込む、骨折部の変形・圧痛・異常可動性、肩を動かすときの疼痛）と固定後の確認項目は、Pecci & Kreher（Am Fam Physician、2008）で変形・圧痛・軋轢音の一部を確認したにとどまり、論文・国試の3点がそろわなかったため主張に入れていない（未解決事項参照）。"
  curriculum:
    kokushi: 柔道整復師国試2022 必修6 定型的鎖骨骨折の診察および整復、必修7 定型的鎖骨骨折の固定
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-002
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 肩関節の前方脱臼（烏口下脱臼）では、上腕骨頭が烏口突起の下、前方へ転位し、上腕骨頭を前方に触れることができ、後方（肩峰の下）に陥凹がみられる。整復の前後には、腋窩神経の働き（三角筋の収縮と肩の外側の感覚）を中心に、神経血管の状態を確かめる。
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
    pmcid: null
    url: null
    source_license: © The Author(s)（CC 表示を確認できず）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8407（Watson S ら 2016。前方の膨らみと後方の陥凹を身体所見として挙げ、整復後に腋窩神経を含む神経血管の再評価を求める）、SRC-6213（国家試験 第29回 午前 問14・問16。三角筋胸筋三角の消失と、整復直後に血管損傷・神経麻痺・弾発性固定を確認する）
  uncertainty: "3点で一致を確認：Skelley ら（Sports Health、2014、SRC-7053）の Shoulder の Evaluation と Reduction の節（前方に転位した上腕骨頭を触れること、すべての肩脱臼で整復の前後に腋窩神経を評価すること）、Watson ら（Sports Health、2016、SRC-8407）の Presentation と Reduction の節、国家試験 第29回 午前 問14・問16（SRC-6213）の3点で一致を確かめた。第29回の採点上の取扱いは午後 問38のみで、本カードの問題は対象外。もとのカードにあった固定の肢位と期間（上腕を下垂させ内旋位で固定し、高齢者は約3週間）は、国家試験の正答では確認できる（第33回 午前 問21＝SRC-6216、第31回 午前 問18＝SRC-6214、第32回 午前 問19＝SRC-6215）が、論文側は整復後の固定を内旋位にするか外旋位にするかは決着していないとし、期間の数値も資料により幅があるため、3点がそろわず主張に入れていない。"
  curriculum:
    kokushi: 柔道整復師国試2022 必修16 肩関節前方脱臼の診察および整復、必修17 肩関節前方脱臼の固定
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-003
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 肩鎖関節の上方脱臼では、鎖骨の遠位端が上方へ転位し、肩鎖関節部の変形と疼痛がみられ、鎖骨の遠位端を押すとばねのように沈んで戻るピアノキー徴候がみられることがある。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8408
    source: Babhulkar A, Pawaskar A. Acromioclavicular joint dislocations. Curr Rev Musculoskelet Med. 2014;7(1):33-39
    doi: 10.1007/s12178-013-9199-2
    pmid: '24431027'
    pmcid: PMC4094120
    url: null
    source_license: © Springer Science+Business Media New York 2014（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8409（de Groot C ら 2023。上方への転位と変形、圧迫後に戻るピアノキー徴候）、SRC-6215（国家試験 第32回 午前 問16。肩鎖関節脱臼では鎖骨の外側端が上方に転位する）
  uncertainty: "3点で一致を確認：Babhulkar & Pawaskar（Curr Rev Musculoskelet Med、2014、SRC-8408）の Clinical features の節（鎖骨遠位端を押して沈ませるピアノ徴候、圧痛、変形と非対称）、de Groot ら（Orthop Res Rev、2023、SRC-8409）の症状の節（上方転位、変形、下方への圧迫後に戻るピアノキー徴候）、国家試験 第32回 午前 問16（SRC-6215）の3点で一致を確かめた。第32回の合格発表には採点上の取扱いの掲載がなく、本カードの問題は対象外と扱った。もとのカードにあった整復法とロバート・ジョーンズ絆創膏固定（鎖骨の遠位端を下方へ押し下げる方向に貼る）は、国家試験 第29回 午前 問12・問13（SRC-6213）の正答で確認できるが、論文側に同じ方法の一致した記述がなく、3点がそろわないため主張に入れていない。"
  curriculum:
    kokushi: 柔道整復師国試2022 必修14 肩鎖関節上方脱臼の診察および整復、必修15 肩鎖関節上方脱臼の固定
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-001
  domain: JD
  subdomain: 診察
  assertion:
    plain_statement_ja: 運動器損傷の診察は、医療面接と病歴聴取で主訴や受傷のいきさつを把握することから始める。身体診察は視診を最初に行い、触診、運動と機能の評価、徒手検査（特殊テスト）へと進め、面接で得た主観的な訴えを身体診察の客観的な所見で確かめる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8412
    source: 'Alazzawi S, Sukeik M, King D, Vemulapalli K. Foot and ankle history and clinical examination: A guide to everyday practice. World J Orthop. 2017;8(1):21-29'
    doi: 10.5312/wjo.v8.i1.21
    pmid: '28144575'
    pmcid: PMC5241541
    url: null
    source_license: CC BY-NC 4.0
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8413（Vomer RP 2nd ら 2023。病歴聴取を診察の出発点とし、視診・触診・可動域・筋力・機能・歩行・特殊テストの順に進める）、SRC-6216（国家試験 第33回 午後 問24。損傷の身体診察は視診から始める）、SRC-6213（国家試験 第29回 午後 問24。面接で得る情報は主観的情報、身体診察で得る情報は客観的情報）
  uncertainty: "3点で一致を確認：Alazzawi ら（World J Orthop、2017、SRC-8412）の病歴聴取の節と臨床診察の節（病歴聴取の後に視診・触診・運動の順で進める）、Vomer ら（Cureus、2023、SRC-8413）の股関節診察の手順、国家試験（第33回 午後 問24、第29回 午後 問24）の3点で一致を確かめた。第33回の採点上の取扱いは午前 問39のみ、第29回は午後 問38のみで、本カードの問題はいずれも対象外。もとのカードにあった全身の観察を独立した段階とすること、計測を独立した段階とすること、所見を適否の判断と治療計画につなげることは、部位が限定された2論文では一般論として確認できず、主張に入れていない。Alazzawi らは足・足関節、Vomer らは股関節の遠隔診療が対象であり、部位が限られる点に留意する。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論3 診察の基本
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-002
  domain: JD
  subdomain: 診察
  assertion:
    plain_statement_ja: 整復・固定を行う前には、皮膚の状態と神経血管の状態を確認する。神経血管の確認では、末梢の脈拍、皮膚の色、感覚と運動の状態を確かめる。固定を行った後にも同じ確認を繰り返し、経過の中で繰り返し評価する。拍動性の出血、拡大する血腫、脈拍の消失、遠位の虚血徴候（疼痛、蒼白、知覚異常、麻痺、冷感）といった所見がある場合は、施術を進めず、直ちに医師の診察につなげる。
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
    corroboration: SRC-7044（Taylor RM ら 2012。神経血管の反復評価と、疼痛・知覚異常・麻痺・脈なし・蒼白の徴候）、SRC-7043（Aleisawi H ら 2021。整復・固定の後に脈拍を確認し、神経血管の評価を繰り返す）、SRC-1962（Kobayashi L ら 2020、末梢血管損傷の診療ガイドライン。血管損傷の硬徴候と直ちに確定治療へ進む方針）、SRC-6206（保険発第57号通知 第五の1の(6)。神経障害や臓器出血の疑いがあるときは必ず医師の診療を受けさせる）、SRC-6212（国家試験 第28回 午後 問106・問67。区画症候群の徴候）
  uncertainty: "3点で一致を確認：固定前の皮膚と神経血管の評価と固定後の再評価は、Boyd ら（Am Fam Physician、2009、SRC-7071）の固定前の評価と合併症の節、Taylor ら（Curr Rev Musculoskelet Med、2012、SRC-7044）の反復評価の記述、Aleisawi ら（Cureus、2021、SRC-7043）の症例2の3点で一致を確かめた。医師の診察へ直ちにつなげる所見については、末梢血管損傷ガイドライン（SRC-1962）の硬徴候の定義、保険発第57号通知（SRC-6206）第五の1の(6)（神経障害や臓器出血の疑いがあるときは必ず医師の診療を受けさせる）、Taylor らの区画症候群の徴候の記述で一致を確かめた。第28回の採点上の取扱いは午前 問109のみで、本カードの問題は対象外。もとのカードにあった臓器損傷の確認は通知の1点のみ、全身状態の確認と適否の判断は手順を示す資料がなく、主張の列挙には含めていない（臓器出血の疑いがあるとき医師の診察を受けさせることは通知にある）。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論3 診察の基本
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-003
  domain: JD
  subdomain: 診察
  assertion:
    plain_statement_ja: 医療を提供するに当たっては、適切な説明を行い、医療を受ける者の理解を得るよう努めなければならない。これは医療法第1条の4第2項が医師、歯科医師、薬剤師、看護師その他の医療の担い手に求めるもので、柔道整復師もこの「その他の医療の担い手」に含まれる。説明と同意（インフォームド・コンセント）は、患者の知る権利と自己決定権を支える考え方として位置づけられる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5865
    source: 医療法（昭和23年法律第205号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令本文（著作権法第13条により著作権の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-6216（国家試験 第33回 午前 問1。インフォームド・コンセントは説明と同意と訳される）、SRC-6211（国家試験 第27回 午後 問1。患者の権利に知る権利と自己決定権が含まれる）、SRC-8414（Masaki S ら 2014。「説明と同意」がインフォームド・コンセントの日本語訳であり、選択肢を含む説明が求められることを裁判例の検討から述べる）
  uncertainty: "3点で一致を確認：医療法第1条の4第2項の現行条文（適切な説明を行い、医療を受ける者の理解を得るよう努めなければならない）、国家試験（第33回 午前 問1、第27回 午後 問1）、Masaki ら（BMC Med Ethics、2014、SRC-8414）の3点で一致を確かめた。第33回の採点上の取扱いは午前 問39のみ、第27回は午前 問12・午後 問43・問50で、本カードの問題はいずれも対象外。条文は努力義務の形であり、説明と理解を得ることを求めるもので、同意そのものを直接の文言とはしていない。柔道整復師が「その他の医療の担い手」に含まれることは条文の文言からの解釈である。Masaki らは、日本ではインフォームド・コンセントに関する法的な規範が明確でない面があることも指摘している。もとのカードにあった説明の項目（損傷や疾患の状態、経過の見通し、応急的治療の必要性、治療法）は、出題基準の細目に由来し、論文・公的資料の独立した裏づけがそろわなかったため主張に入れていない。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論2 医療と倫理
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-004
  domain: JD
  subdomain: 評価・記録
  assertion:
    plain_statement_ja: 療養費の支給対象となる施術については、患者ごとに施術録を作成し、負傷の状況・程度・症状、負傷名、施術の内容と経過、所見などを記載する。受領委任に係る施術の施術録は、その他の施術録と区別して作成し、医師の同意を得て行った施術についてはその旨を記載する。施術録は療養費請求の根拠となる記録であり、施術が完結した日から5年間保管する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6206
    source: 厚生労働省保険局医療課長通知. 柔道整復師の施術に係る療養費の算定基準の実施上の留意事項等について（平成9年4月17日 保険発第57号、最終改正 令和8年6月1日）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-8415（厚生労働省通知「柔道整復師の施術に係る療養費について」平成11年10月20日 保発第144号・老発第682号、第三章一七・一八。受領委任に係る施術録を区別して作成し必要な事項を記載して施術完結の日から5年間保存すること、医師の同意を得て行った施術はその旨を施術録に記載すること）、SRC-6211（国家試験 第27回 午後 問70。施術録の5年間の保管）
  uncertainty: "3点で一致を確認：保険発第57号通知（SRC-6206）の第六と別添（患者ごとに施術録を作成すること、負傷の状況・程度・症状、負傷名、施術の内容・経過、施術所見の記載、療養費請求の根拠であること、5年間の保管）、協定・受領委任の取扱規程を収載する厚生労働省通知（平成11年10月20日、SRC-8415）の第三章一七・一八、国家試験 第27回 午後 問70の3点で一致を確かめた。第27回の採点上の取扱いは午前 問12・午後 問43・問50で、本カードの問題は対象外。記載項目の一覧そのものは SRC-6206 の別添に由来し、SRC-8415 は項目の一覧を含まない（区別作成・必要事項の記載・5年保存・医師同意の記載を定める）。もとのカードにあった「評価は目的と時期を定めて、負傷の経過と治療の過程で行う」という部分は、出題基準の細目に由来し、論文・公的資料の裏づけがなかったため主張に入れていない。SOAP の A は評価を指すことは国家試験 第32回 午後 問70（SRC-6215）で確認できるが、記録形式の一般論としては国試の1点のみであり、主張には含めていない。SRC-6206 の最終改正の日付（令和8年6月1日）は、今回開いた厚生労働省の法令データベースのテキストでは直接確認できなかった（未解決事項参照）。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論10 評価・施術録
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JM-002
  domain: JM
  subdomain: 運動学
  assertion:
    plain_statement_ja: 関節の運動は、骨の運動（骨運動）として、屈曲・伸展、外転・内転、回旋、分回しなどの名称で表される。屈曲は体節同士のなす角度が小さくなる運動であり、外転は体節が正中線から遠ざかる運動、分回しは体節が円錐形を描く運動である。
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
    corroboration: SRC-8416（Mangus BC ら 2002。骨運動は四肢を構成する骨の運動であり、関節面の運動と区別される）、SRC-6214（国家試験 第31回 午前 問106。分回し・屈曲・外転・回旋の定義）
  uncertainty: "3点で一致を確認：関節可動域表示ならびに測定法（2022年4月改訂、SRC-5902）の総則（関節の運動は3つの平面を基本面とする運動として名称が定められている）、Mangus ら（J Sport Rehabil、2002、SRC-8416）の Joint Biomechanics の節、国家試験 第31回 午前 問106（SRC-6214）の3点で、運動の名称と定義の一致を確かめた。第31回の採点上の取扱いは午前 問123・午後 問57・問69で、本カードの問題は対象外。もとのカードにあった可動域の表示・測定の原則（原則として他動運動の測定値により、基本肢位を0度として表す）は、SRC-5902 と Pickenbrock ら（Dtsch Arztebl Int、2015）の2点で確認したが3点に届かなかったため主張に入れていない（未解決事項参照）。自動運動と他動運動の区別、関節面の運動（関節包内運動）の詳細も同様に主張に入れていない。"
  curriculum:
    kokushi: 柔道整復師国試2022 解剖学8 運動器系、柔道整復理論 総論4 損傷の診療、総論9 運動学
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-001
  domain: JS
  subdomain: 軟部組織損傷
  assertion:
    plain_statement_ja: 急性の軟部組織損傷の初期管理では、患部を保護し、患肢を挙上し、圧迫することが、従来の RICE・PRICE の枠組みで基本とされてきた。ただし、各要素の有効性についての無作為化試験の根拠は乏しい。冷却については、従来は構成要素の一つとされてきたが、修復の過程への影響を理由に疑問を呈する提案もあり、扱いは分かれている。安静は初期の短期間にとどめ、早期の可動化と最適な負荷への移行が提案されている。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8418
    source: van den Bekerom MPJ, Struijs PAA, Blankevoort L, Welling L, van Dijk CN, Kerkhoffs GMMJ. What is the evidence for rest, ice, compression, and elevation therapy in the treatment of ankle sprains in adults? J Athl Train. 2012;47(4):435-443
    doi: 10.4085/1062-6050-47.4.14
    pmid: '22889660'
    pmcid: PMC3396304
    url: null
    source_license: © by the National Athletic Trainers' Association, Inc（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-1957（Dubois & Esculier 2020、PEACE & LOVE。保護・挙上・圧迫を構成要素とし、冷却は疑問視して構成要素から外す）、SRC-6360（Bleakley CM ら 2012、POLICE。保護・最適な負荷・冷却・圧迫・挙上を基本原則とし、根拠が限られることを併記）、SRC-6214（国家試験 第31回 午後 問77。RICE の E（挙上）は静脈還流の促進を目的とする）
  uncertainty: "3点で一致を確認：van den Bekerom ら（J Athl Train、2012、SRC-8418）の RICE の各要素の定義と結論（全体として無作為化試験の根拠は不十分）、Dubois & Esculier（Br J Sports Med、2020、SRC-1957）の PEACE の構成要素、Bleakley ら（Br J Sports Med、2012、SRC-6360）の POLICE の基本原則、国家試験 第31回 午後 問77の4資料で、保護・挙上・圧迫が初期管理の基本とされてきたことと、根拠が乏しいことの一致を確かめた。冷却については、Bleakley らが構成要素に含める一方で Dubois & Esculier は修復への影響を理由に疑問を呈しており、資料間で扱いが分かれるため、両論を併記した。冷却で腫脹を抑えるという目的は、論文側の裏づけが鎮痛を中心とするため主張に書いていない。安静については、van den Bekerom らが受傷直後の可動化の有益性を示し、Bleakley らの最適な負荷、Dubois & Esculier の負荷の考え方と合わせて、初期の短期間にとどめる方向で一致を確かめた。固定は、保護に含まれる動きの制限として扱った。第31回の採点上の取扱いは午前 問123・午後 問57・問69で、本カードの問題は対象外。van den Bekerom らは成人の足関節捻挫を対象とする系統的レビューである。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論8 軟部組織損傷
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-003
  domain: JS
  subdomain: 軟部組織損傷
  assertion:
    plain_statement_ja: 肉ばなれ（筋損傷）では、受傷直後に疼痛、腫脹、筋力低下の程度を確かめ、組織損傷と機能喪失の程度によって損傷の程度を見立てる。初期は短期間の保護と安静で経過をみて、治癒の進みに合わせて、基準を確かめながら段階的に負荷と運動を戻していく。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-1964
    source: 'Järvinen TAH, Järvinen TLN, Kääriäinen M, Kalimo H, Järvinen M. Muscle injuries: biology and treatment. Am J Sports Med. 2005;33(5):745-764'
    doi: 10.1177/0363546505274714
    pmid: '15851777'
    pmcid: null
    url: null
    source_license: The American Journal of Sports Medicine（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8419（Mueller-Wohlfahrt HW ら 2013、ミュンヘン合意声明。組織損傷と機能喪失の程度による損傷の程度の分類）、SRC-8420（Ernlund L、Vieira LA 2017。程度ごとに疼痛・可動域・筋力を示し、不必要な固定を避けて早期に動かす）、SRC-8421（Heiderscheit BC ら 2010。受傷直後の数日は瘢痕形成を保護し、基準を満たせば段階的に負荷を進める）
  uncertainty: "3点で一致を確認：損傷の程度の見立ては、Järvinen ら（Am J Sports Med、2005、SRC-1964）の重症度と治療の節、Mueller-Wohlfahrt らのミュンヘン合意声明（Br J Sports Med、2013、SRC-8419）の分類、Ernlund & Vieira（Rev Bras Ortop、2017、SRC-8420）の程度ごとの所見の3点で一致を確かめた。初期の保護・安静から段階的な負荷への進め方は、Järvinen ら、Ernlund & Vieira、Heiderscheit ら（J Orthop Sports Phys Ther、2010、SRC-8421）のリハビリテーションの手順の3点で一致を確かめた。国家試験は好発部位や検査の出題が中心で（第32回 午前 問32・問26、第29回 午前 問22・問23、第33回 午前 問35、第31回 午前 問26・問31）、初期管理の手順は問われていないため、国試は点に数えていない。Ernlund & Vieira と Heiderscheit らはハムストリングの損傷を中心とする総説であり、部位が限られる点に留意する。固定期間の具体的な日数は資料間で幅があるため書いていない。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論8 軟部組織損傷
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JB-001
  domain: JB
  subdomain: 固定法
  assertion:
    plain_statement_ja: 固定では、損傷した部位を安静に保ち、損傷していない関節の固定は最小限にとどめる。固定の材料と方法は、損傷の部位と程度に合わせて選ぶ。固定の間も、固定した部位より末梢の循環と神経の状態を確認する。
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
    corroboration: SRC-8422（Grabau JD ら 2025。損傷していない関節の固定を最小限にすべきとする）、SRC-8423（Ramalingam W、Lamer S 2025。固定の範囲を使い分ける比較研究を紹介）、SRC-1953（Beeharry & Ahmad 2024。固定の原則として安定した固定が治癒を助ける）、SRC-7082（日本赤十字社の応急手当。安静と固定、末梢を観察できるようにすること）、SRC-6215（国家試験 第32回 午前 問35。固定時の注意）、SRC-6216（国家試験 第33回 午前 問11。末梢の循環と運動の確認）
  uncertainty: "3点で一致を確認：安静と固定は、国家試験 第32回 午前 問35、Boyd ら（Am Fam Physician、2009、SRC-7071）の固定の方法の節、Beeharry & Ahmad（Cureus、2024、SRC-1953）の固定の原則、日本赤十字社の応急手当（SRC-7082）で一致を確かめた。損傷していない関節の固定を最小限にとどめることは、Boyd ら（過度の固定の害）、Grabau ら（JPOSNA、2025、SRC-8422）の Key Concepts、Ramalingam & Lamer（JPOSNA、2025、SRC-8423）の短下肢ギプスと長下肢ギプスの比較の紹介の3点で一致を確かめた。材料と方法の選択は、Boyd ら（部位・急性度・安定性による選択）と国家試験の正答（部位に応じた当て物）などで確認した。末梢の循環と神経の確認は、国家試験（第32回 午前 問35、第33回 午前 問11）、Boyd ら、日本赤十字社の3点で一致を確かめた。第32回の合格発表には採点上の取扱いの掲載がなく、第33回の取扱いは午前 問39のみで、本カードの問題はいずれも対象外。もとのカードにあった機能的肢位（機能位）は、Boyd らと Grabau らの論文2点で確認できるが3点に届かなかったため主張に入れていない。Grabau らと Ramalingam & Lamer は小児整形外科の総説であり、対象が限られる点に留意する。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論11 包帯・固定の基本
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JB-002
  domain: JB
  subdomain: 固定法
  assertion:
    plain_statement_ja: 固定の後には、固定した部位より末梢の皮膚の色、温度（健側と比べて冷たくないか）、腫脹、感覚（しびれや感覚の低下）と運動（指や趾が動かせるか）の状態を確認する。圧迫による疼痛の増加、皮膚の状態、固定の適合（ゆるみやずれ）にも注意し、異常があれば固定を調整し、必要に応じて医師へ相談する。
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
    corroboration: SRC-8424（Kingston and Richmond NHS Foundation Trust の患者向け案内「Caring for your cast」。指・趾の色、健側より冷たいこと、腫脹の増加、しびれや感覚の喪失、動かしにくさを連絡すべき症状として列挙）、SRC-8423（Ramalingam W、Lamer S 2025。疼痛の増加は調べるべき徴候であり、圧迫による皮膚の障害や整復位の喪失を合併症に挙げる）、SRC-6216（国家試験 第33回 午前 問11。爪を圧迫して循環をみること、指の運動の確認、包帯がきついときの症状への対応指導）、SRC-6215（国家試験 第32回 午前 問31・問13。固定後の疼痛への対応と局所圧迫による疼痛）
  uncertainty: "3点で一致を確認：観察の項目のそろいは、国家試験（第33回 午前 問11、第32回 午前 問31・問13）、Boyd ら（Am Fam Physician、2009、SRC-7071）の合併症と固定後の評価の節、Kingston and Richmond NHS Foundation Trust の患者向け案内（SRC-8424）の3点で一致を確かめた。皮膚の温度については、案内が「健側より冷たい」ことを症状として挙げる形であり、表現をそれに合わせた。疼痛の増加を調べるべき徴候とすることと、固定の適合の再評価は、Boyd らと Ramalingam & Lamer（JPOSNA、2025、SRC-8423）でも確認した。第33回の採点上の取扱いは午前 問39のみ、第32回の合格発表には取扱いの掲載がなく、本カードの問題はいずれも対象外。SRC-8424 は英国の公的医療機関の患者向け案内であり、査読論文ではない。Ramalingam & Lamer は小児の下腿ギプスが対象である。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論11 包帯・固定の基本
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JH-003
  domain: JH
  subdomain: 後療法
  assertion:
    plain_statement_ja: 施術の終了は、損傷の治癒と機能の回復を確認して判断する。骨折の治癒（骨癒合）の確認は、臨床所見（荷重時に骨折部に疼痛や圧痛がないことなど）と画像所見（仮骨や皮質の連続性など）をあわせて行う。治癒が遅れる場合や合併症が疑われる場合は、施術を中止して医師へ紹介する。脱臼と骨折の施術は、応急手当の場合を除いて医師の同意のもとで行われ、同意を得たことは施術録に記載する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8425
    source: Morshed S. Current Options for Determining Fracture Union. Adv Med. 2014;2014:708574
    doi: 10.1155/2014/708574
    pmid: '26556422'
    pmcid: PMC4590948
    url: null
    source_license: CC BY（Creative Commons Attribution License）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-8426（Corrales LA ら 2008。骨癒合の定義は臨床所見と画像所見の組合せが最も多く、臨床所見では荷重時の疼痛・圧痛の消失、画像所見では仮骨の架橋が最も多い）、SRC-7074（Ardern CL ら 2016、復帰の合意声明。組織の治癒と機能を基準に段階的に進める）、SRC-7071（Boyd AS ら 2009。医師への紹介の基準）、SRC-1953（Beeharry & Ahmad 2024。感染などが治癒を妨げる）、SRC-5456（柔道整復師法第17条。脱臼・骨折の施術は応急手当の場合を除き医師の同意を要する）、SRC-6206（保険発第57号通知 第一の2・4。医師の同意と、同意した医師の診療を受けさせること）、SRC-8415（厚生労働省通知 平成11年10月20日 第三章一八。医師の同意を得て行った施術は施術録に記載する）、SRC-6212（国家試験 第28回 午後 問71。血管損傷を伴う脱臼、感染した挫傷、偽関節を呈する骨折は柔道整復の対象外）、SRC-6216（国家試験 第33回 午前 問43）、SRC-6213（国家試験 第29回 午前 問45）
  uncertainty: "3点で一致を確認：終了の判断の基準は、Morshed（Adv Med、2014、SRC-8425）の骨癒合の判定の節（画像・力学・血清・臨床診察を組み合わせて判定し、標準化された方法はない）、Corrales ら（J Bone Joint Surg Am、2008、SRC-8426）の骨癒合の定義の調査、Ardern らの復帰の合意声明（Br J Sports Med、2016、SRC-7074）の3点で一致を確かめた。紹介については、国家試験 第28回 午後 問71、Boyd ら（SRC-7071）の紹介の基準、Beeharry & Ahmad（SRC-1953）の治癒を妨げる因子で一致を確かめた。医師の同意については、柔道整復師法第17条、保険発第57号通知 第一の2・4、厚生労働省通知（平成11年、SRC-8415）第三章一八、国家試験（第33回 午前 問43、第29回 午前 問45）で一致を確かめた。第28回の採点上の取扱いは午前 問109のみ、第33回は午前 問39のみ、第29回は午後 問38のみで、本カードの問題はいずれも対象外。骨癒合の判定に関する論文は骨折についてのものであり、脱臼や軟部組織損傷の治癒の判定への当てはめは類推になる。もとのカードにあった、経過の区切りごとに固定の継続を判断するという部分は、正面の裏づけがそろわず主張に入れていない。"
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論13 後療法
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## 3. 未解決事項

1. **SRC-6206 の登録状態と最終改正日**：SRC-6206（保険発第57号通知）は JT1 の出典表で提案済みの番号であり、sources.yaml には未登録。本書では依頼文 §1-7 に従い提案済み番号をそのまま使った。最終改正の日付（令和8年6月1日）は JT1 の提示によるもので、今回開いた厚生労働省の法令データベースのテキストでは直接確認できなかった。登録時に地方厚生局の公表する最新版で照合が必要。
2. **JF-002 の注意書き（2点どまり）**：「異常可動性・軋轢音を無理に引き起こそうとしない」は、国家試験（第25回 午前 問17、神経・血管損傷への注意）と英国防省文書（SRC-8410、軋轢音は故意に引き起こすべきでない）の2点で確認したが、独立した論文の明示がなく主張に入れていない。一般的な症状と骨折に固有の所見の区別も、論文側の明示が弱く主張に入れていない。追加の論文が見つかれば主張へ戻せる。
3. **JM-002 の測定原則（2点どまり）**：「原則として他動運動の測定値により、基本肢位を0度として表す」は SRC-5902 と Pickenbrock H, Ludwig VU, Zapf A, Dressler D. Conventional Versus Neutral Positioning in Central Neurological Disease: A Multicenter Randomized Controlled Trial. Dtsch Arztebl Int. 2015;112(3):35-42（DOI 10.3238/arztebl.2015.0035、PMID 25657075。neutral-zero method と他動可動域の測定を本文に明記。ただし「0度」の数値定義の文はない）の2点で確認したが、3点に届かず主張に入れていないため、この論文は出典登録を見送った。独立した第3の資料が見つかれば、測定原則を主張へ戻し、この論文を登録できる。
4. **JF-005 の症状（3点未達）**：Pecci M, Kreher JB. Clavicle Fractures. Am Fam Physician. 2008;77(1):65-70（PMID 18236824）で、鎖骨骨折の出血斑・腫脹・局所圧痛・軋轢音と、腕の重みで外側骨片が下方へ引かれることは確認できたが、「患側の肩が下がって前方へ落ち込む」「異常可動性」「肩の運動時の疼痛」は確認できず、症状全体では3点に届かなかったため、症状は主張に入れず、この論文は出典登録を見送った。
5. **Mangus 2002 の PMID**：SRC-8416（Mangus BC ら、J Sport Rehabil. 2002;11(4):235-250）は、DOI 10.1123/jsr.11.4.235 を引用記録で確認したが、PMID は確認できなかったため null とした。登録時に PubMed で再照合すること。
6. **Abraham & Scott 2010 の本文確認の経路**：SRC-8403 は PMC に収載がなく、本文の確認は出版社系の資料による。書誌（Emerg Med Clin North Am. 2010;28(4):789-809、DOI 10.1016/j.emc.2010.06.004、PMID 20971392）は PubMed で確認済み。
7. **国家試験の採点上の取扱いの照合範囲**：使う問題については各回の合格発表ページで取扱いの対象外であることを確かめた。第32回については合格発表ページに採点上の取扱いの掲載自体がなかったため、「対象外」ではなく「掲載なし」として扱った。第24回は本書では使っていない。

## 4. 欠番にする候補

3点がそろわず、カードを作らなかった6件。理由と、確かめた資料を記す。

### JU-003 安全の確保（欠番候補）

- 理由：どの部分も最大で2点までしかそろわなかった。(1) 施術の前に全身の状態と適否を確認し、施行時・施行後に状態の変化を確認するという手順そのものを述べた論文・公的資料は見つからなかった。(2) 施術をしてはならない状態（医師の同意を要する状態）では施術せず、危険な徴候があれば医師の診療を受けさせることは、柔道整復師法（SRC-5456）と保険発第57号通知（SRC-6206）の2点。(3) 医療事故・医療過誤・ヒヤリハットの定義は、国家試験（第32回 午前 問4、第31回 午前 問39）と厚生労働省の医療安全管理関係の指針類の2点で、しかも指針類は国の医療機関向けで柔道整復の施術所を直接の対象としていない。
- 確かめた資料：国家試験 第32回 午前 問3・問4（SRC-6215）、第31回 午前 問39（SRC-6214）、柔道整復師法第17条（SRC-5456）、保険発第57号通知（SRC-6206、第一の2・4、第五の1の(6)）、厚生労働省の医療安全管理指針関係資料、Boyd ら（SRC-7071、固定前後の確認として間接的）。
- なお、同意と危険徴候への対応の骨格は JD-002・JD-003・JH-003 の主張に、3点がそろった範囲で取り込んである。

### JM-001 体表解剖（欠番候補）

- 理由：国家試験に出題がなく（0点）、論文は1件の傍証にとどまった。体表に骨・筋の位置関係を投影して触診や計測に用いるという内容を、査読論文の本文で正面から述べた資料は見つからなかった。
- 確かめた資料：Patra A ら（Med Sci Educ. 2024;34(3):705-713、DOI 10.1007/s40670-024-02018-8、PMID 38887400。体表解剖の臨床的な重要性を述べるが、本カードの内容の直接の裏づけではない）、Azer SA（Med Teach. 2011、PMID 21182390。抄録のみの確認のため点に数えていない）。国家試験の登録済み各回に体表解剖の出題は確認できなかった。

### JL-001 脱臼の総論（欠番候補）

- 理由：脱臼の定義（関節面の接触が完全に失われた状態）と、完全・不完全の区別、外傷性・病的・麻痺性などの成り立ちによる分類を、査読論文の本文で正面から述べた資料が見つからなかった。国家試験では弾発性固定が骨折・脱臼に固有の症状であること（第31回 午後 問73）までは確認できるが、定義と分類そのものは問われていない。
- 確かめた資料：Vaquero-Picado A ら（EFORT Open Rev. 2019;4(9):548-556、DOI 10.1302/2058-5241.4.180019、PMID 31598333。脱臼と亜脱臼の定義は発育性股関節形成不全に限った文脈）、Skelley ら（SRC-7053、部位別の所見はあるが総論の定義・分類はない）、国家試験 第31回 午後 問73（SRC-6214）。

### JB-003 基本包帯法（欠番候補）

- 理由：基本包帯法の6種（環行帯・螺旋帯・蛇行帯・折転帯・亀甲帯・麦穂帯）の一覧は、国家試験（第28回 午前 問34・問37）の1点しか確認できなかった。日本赤十字社の包帯の解説（SRC-7082）には包帯の目的と材料の記載はあるが6種の一覧はなく、富士市の救急手当ハンドブックも同様で、しかも赤十字社の教本に由来するため独立した点にもならない。英語圏の講義資料には5種程度の形の列挙があるが、査読論文・公的資料ではなく、蛇行帯に当たる形もない。
- 確かめた資料：国家試験 第28回 午前 問34・問37（SRC-6212、いずれも採点上の取扱いの対象外）、日本赤十字社の応急手当（SRC-7082）、富士市の救急手当ハンドブック。

### JH-001 後療法の進め方（欠番候補）

- 理由：関節可動域の拡大から筋力の回復、日常生活動作の改善へ進めるという順序を述べた論文・公的資料は見つからなかった。「状態を確かめながら段階的に進める」こと自体は、国家試験（第33回 午後 問72、第25回 午後 問74）と Ardern らの合意声明（SRC-7074）の最大2点にとどまり、固定を続けるかどうかの見直しも正面の裏づけがなかった。
- 確かめた資料：国家試験 第33回 午後 問72（SRC-6216、後療法の構成）、第25回 午後 問74（SRC-6210、固定期間中の早期の手指の運動。第25回の採点上の取扱いの個別照合は未了）、Ardern ら（SRC-7074、基準に基づく段階的な進行）。

### JH-002 手技療法の基本型（欠番候補）

- 理由：基本型の7種（軽擦法・強擦法・揉捏法・叩打法・振戦法・圧迫法・伸長法）の一覧は、論文・公的資料のいずれにも見つからなかった。西洋の古典的なマッサージの分類は5種（軽擦・揉捏・叩打・摩擦・振動）を基本とし、圧迫と伸長を加える資料はあるが、強擦法に当たる独立した手技はなく、7種は柔道整復の教育に固有の分類と考えられる。国家試験にも7種の一覧を問う問題は登録済みの回にはなかった。
- 確かめた資料：Weerapong P ら（Sports Med. 2005。全文未取得のため点に数えていない）、Goats GC（Br J Sports Med. 1994;28(3):149-152、DOI 10.1136/bjsm.28.3.149、PMID 8000809。PMC の全文が画像化されており本文を読めていない）、国家試験 第29回 午後 問75（SRC-6213、適用部位の出題のみ）。

## 5. 納品前検証の記録

作成と検証を分けて実施した。検証は、調査を担当した7つの調査グループによる原典確認（国家試験は厚生労働省の各回合格発表ページで採点除外・正答の訂正を確認、論文は PMC 全文・出版社ページ・PubMed で書誌と本文を確認）と、組み立て後の最終ファイル自体に対する機械点検の二段で行った。

機械点検の結果（2026-12-08、最終ファイル `HOLD1a_judo.md` に対して実施）：

- YAML：```yaml ブロックはパース可能（17件のカードを読み込み）。フェンスの行の直後には改行がある。
- 件数：作成17件（JF-001・002・003・004・005、JL-002・003、JD-001・002・003・004、JM-002、JS-001・003、JB-001・002、JH-003）＋欠番候補6件（JU-003、JM-001、JL-001、JB-003、JH-001、JH-002）＝対象23件と一致。カードIDの重複なし。
- 全カードで assertion が対象（plain_statement_ja、condition に region＝日本と対象）であり、differential・common_misconception は null、provenance にライセンス3欄（source_license・legal_basis・source_class）と書誌、publication_info に status＝draft が入っていることを確認した。
- 全カードの uncertainty に「3点で一致を確認」の記録と、3点それぞれの資料（国試の回・問題番号、論文の節・段落）が書かれていることを確認した。
- DOI：カード内での重複なし。ファイル全体では、主出典の DOI が出典表とカードの2か所に現れるものが11件あるが、これは表とカードの対応であり重複登録ではない。3回以上現れる DOI はない。
- 「 #」を含むプレーンな YAML 値はなく、uncertainty はすべて引用符で囲んだ。組み立て時に、出典名に含まれる「: 」（コロン＋空白）でパースに失敗する箇所が4件あり、引用符を付けて直した（JF-002・JF-003・JD-001 の source と、3カードで使う Boyd 2009 の source）。
- SRC 番号：出典表の全52件がカード側で使われ、カード側で使う SRC はすべて出典表にあることを照合した。新規は SRC-8400〜8416・8418〜8428 の28件で、SRC-8417・8429 は未使用と明記した。再利用の登録済み出典は23件、提案済み番号の使用は SRC-6206 の1件。
- 書誌の原典照合で直したもの：Masaki ら（SRC-8414）の PMID は調査報告に記載がなかったため、PubMed の原典ページで 24495473 であることを確認して入れた。Morshed（SRC-8425）の誌名は調査の初期記録で別誌名となっていたが、原典では Advances in Medicine であり、そちらで登録した。
- 残した未解決：SRC-6206 の登録状態と最終改正日の照合、JF-002 の注意書きと JM-002 の測定原則（いずれも2点どまり）、JF-005 の症状（3点未達）、Mangus 2002 の PMID 未確認、Abraham & Scott 2010 の本文確認の経路。詳細は「3. 未解決事項」に記した。

### 独立検証による追記（2026-12-08、作成者と独立の検証で実施。詳細は `HOLD1a_verification.md`）

- 直した箇所（before → after）：Bleakley CM ら 2012（POLICE、DOI 10.1136/bjsports-2011-090297、PMID 21903616）は出典マスターに SRC-6360 として登録済みだったが、本書では新規 SRC-8417 を割り当てていた → 出典表では既存の SRC-6360 の行を再利用の部へ移し、JS-001 の corroboration と uncertainty の番号も SRC-8417 → SRC-6360 に差し替えた。あわせて冒頭の要約・未使用の明記・本節の件数（新規29件 → 28件、再利用の登録済み出典22件 → 23件）を最終状態にそろえた。主張文の内容は変更していない。
- 未解決として残した点：各カードの curriculum.kokushi が、もとのカード（`raw/JT1_judo_therapy.md`）の記載と11件で食い違う（例：JD-001 は JT1 が「柔道整復理論（総論）2 運動器損傷の診察」、本書は「柔道整復理論 総論3 診察の基本」）。どちらが柔道整復師国家試験出題基準2022年版（SRC-6200）の登録表の行と一致するかは原典でしか決められず、本検証では一方的に直さなかった。登録時に登録表と照合すること。
- 参考所見：SRC-1962（Kobayashi ら 2020）の頁は本書・出典マスターとも e175-e182 だが、PubMed の記録では 1183-1196 となっている（本書の転記はマスターどおりで、本書の誤りではない）。また SRC-7053（Skelley ら 2014）は PubMed では PMCID PMC4000468 が付いているが、出典マスター・本書とも pmcid は null で一致している。
