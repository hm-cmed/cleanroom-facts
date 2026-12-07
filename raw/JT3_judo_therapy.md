# 柔道整復 第3陣（JT3）

作成：2026-12-07。依頼文 `round_JT3_request.md` と受け入れ仕様 `roundJT3.yaml`（目標14〜31件）に基づく。

- 作成は29件で、分割案の候補29件を全て作成した（欠番なし）。内訳は JU 2、JM 1、JD 2、JF 5、JL 4、JS 4、JB 1、JH 1、JG 6、JK 3。
- 出典は新規73件（SRC-7800〜7872）と再利用14件。未使用の番号は SRC-7873〜7899 で、今後も使わない。
- 3点の組み方は第2陣と同じで、教科書（『柔道整復理論』『標準整形外科学』など）は全文が読めないため点に数えていない。部位別の骨折・脱臼・軟部組織損傷は、本文を読める論文3点（部位により複数部位を1枚にまとめたカードは部位ごとに2点以上）を基本とし、国試は本回では使わなかった（論文・法令・公的資料で組めたため）。整復・固定の「型」は、読める資料で確認できた範囲だけを書き、確認できなかった型・数値は各カードの uncertainty と §4 に記録した。
- 保留中の23件（JT1 保留リスト）と同じ題材は作っていない。冠名包帯法は第2陣に続き作らず、JB-006 は三角巾に限定した。患者支援と自己管理指導（総論18）は候補自体を立てていない（分割案の計画どおり）。
- 法令・告示は legal_basis C、通知は B とした。

## 1. 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|

### 再利用（既存の登録 14 件）

| SRC-1960 | Campbell WW. Evaluation and management of peripheral nerve injury. Clin Neurophysiol. 2008;119(9):1951-1965 | 10.1016/j.clinph.2008.03.018 | 18482862 | ライセンス表示を確認できず（雑誌論文） | B | RESTRICTED | JG-008 |
| SRC-1981 | Maffulli N, et al. The clinical diagnosis of subcutaneous tear of the Achilles tendon: a prospective study in 174 patients. Am J Sports Med. 1998;26(2):266-270 | 10.1177/03635465980260021801 | 9548122 | © American Orthopaedic Society for Sports Medicine（CC表示なし） | B | RESTRICTED | JS-006（裏づけ） |
| SRC-5456 | 柔道整復師法（昭和45年法律第19号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | JU-005、JU-006、JK-008（裏づけ）、JK-010（裏づけ） |
| SRC-5459 | 柔道整復師学校養成施設指定規則（昭和47年文部省・厚生省令第2号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | JU-006（裏づけ） |
| SRC-5834 | 厚生労働省. 介護予防マニュアル第4版. 令和4年3月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JH-006（裏づけ） |
| SRC-6260 | 柔道整復師法施行規則（平成2年厚生省令第20号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | JK-008、JK-010、JU-006（裏づけ） |
| SRC-6262 | 厚生労働省. 柔道整復師の施術に係る療養費について（平成22年5月24日 保発0524第2号、令和6年5月29日 保発0529第3号による改正までを反映した現行版） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JK-009（裏づけ） |
| SRC-7008 | 近畿厚生局. 柔道整復施術療養費に関する指導、監査について（集団指導資料、近畿厚生局ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JK-009（裏づけ） |
| SRC-7036 | Cheung K, Hatchell A, Thoma A. Approach to traumatic hand injuries for primary care physicians. Can Fam Physician. 2013;59(6):614-618 | null | 23766041 | © The College of Family Physicians of Canada（CC表示なし） | B | RESTRICTED | JS-008 |
| SRC-7043 | Aleisawi H, Alsager G, Pasha A. Is It Compartment Syndrome? Two Case Reports and Literature Review. Cureus. 2021;13(10):e19083 | 10.7759/cureus.19083 | 34824949 | CC BY 4.0 | B | OPEN | JG-009 |
| SRC-7044 | Taylor RM, Sullivan MP, Mehta S. Acute compartment syndrome: obtaining diagnosis, providing treatment, and minimizing medicolegal risk. Curr Rev Musculoskelet Med. 2012;5(3):206-213 | 10.1007/s12178-012-9126-y | 22644598 | PMC 収載は著者原稿（CC 表示なし） | B | RESTRICTED | JG-009（裏づけ） |
| SRC-7045 | Chng E, Satkunanantham M, Kang YC, Sechachalam S. Compartment Syndrome following Intramedullary Nail Fixation in Closed Tibial Shaft Fractures. Malays Orthop J. 2023;17(2):28-34 | 10.5704/MOJ.2307.005 | 37583522 | Creative Commons Attribution License（CC BY） | B | OPEN | JG-009（裏づけ） |
| SRC-7073 | 富士市. FIRST AID HANDBOOK いざというときの 〜簡易版 応急手当と搬送方法〜（日本赤十字社編「赤十字救急法講習教本」を出典とする市公表のハンドブック） | null | null | 地方自治体の公表資料（富士市ホームページ） | B | GOV_JP | JB-006 |
| SRC-7082 | 日本赤十字社. 応急手当（同社ホームページに掲載された止血法・骨折の手当・包帯の解説。2013年11月時点の掲載内容で確認） | null | null | 日本赤十字社の公表資料（CC表示なし） | B | RESTRICTED | JB-006（裏づけ） |

### 新規（SRC-7800〜7872、73 件）

| SRC-7800 | 厚生労働省（地方厚生局）. 柔道整復師の施術に係る療養費に関する受領委任の取扱規程および協定書（四国厚生支局ホームページに全文を掲載したもの） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JK-009、JU-005（裏づけ） |
| SRC-7801 | Halawi MJ. Pelvic ring injuries: Emergency assessment and management. J Clin Orthop Trauma. 2015;6(4):252-258 | 10.1016/j.jcot.2015.08.002 | 26566339 | © 2015 Delhi Orthopedic Association（CC表示なし） | B | RESTRICTED | JF-015 |
| SRC-7802 | Cano JR, Bogallo JM, Ramirez A, Guerado E. Immediate management of a stable patient with unstable pelvis. EFORT Open Rev. 2024;9(5):434-447 | 10.1530/EOR-24-0055 | 38726989 | CC BY-NC 4.0 | B | RESTRICTED | JF-015（裏づけ） |
| SRC-7803 | Mohanty K, Musso D, Powell JN, Kortbeek JB, Kirkpatrick AW. Emergent management of pelvic ring injuries: an update. Can J Surg. 2005;48(1):49-56 | null | 15757039 | © 2005 CMA Media Inc.（CC表示なし） | B | RESTRICTED | JF-015（裏づけ） |
| SRC-7804 | Gonzales-Portillo B, et al. Evaluation of the Thoracolumbar Injury Classification and Severity (TLICS) Score Over a Two-Year Period at a Level One Trauma Center. Cureus. 2023;15(8):e43762 | 10.7759/cureus.43762 | 37600439 | CC BY 4.0 | B | OPEN | JF-016（裏づけ） |
| SRC-7805 | Pidd KT, Sadauskas D, Tomatis V, Knight EJ. Which is the Superior Thoracolumbar Injury Classification Tool? TLICS Versus AOSpine 2013: A Systematic Review. Global Spine J. 2025;15(4):2536-2546（Epub 2024） | 10.1177/21925682241311303 | 39722528 | CC BY 4.0 | B | OPEN | JF-016（裏づけ） |
| SRC-7806 | Joaquim AF, de Almeida Bastos DC, Torres HHJ, Patel AA. Thoracolumbar Injury Classification and Injury Severity Score System: A Literature Review of Its Safety. Global Spine J. 2016;6(1):80-85 | 10.1055/s-0035-1554775 | 26835205 | © Thieme Medical Publishers（CC表示なし） | B | RESTRICTED | JF-016 |
| SRC-7807 | Bernstein J, Ahn J. In Brief: Fractures in Brief: Calcaneal Fractures. Clin Orthop Relat Res. 2010;468(12):3432-3434 | 10.1007/s11999-010-1345-1 | 20387018 | © The Association of Bone and Joint Surgeons（CC表示なし） | B | RESTRICTED | JF-017 |
| SRC-7808 | Allegra PR, Rivera S, Desai SS, Aiyer A, Kaplan J, Gross CE. Intra-articular Calcaneus Fractures: Current Concepts Review. Foot Ankle Orthop. 2020;5(3):2473011420927334 | 10.1177/2473011420927334 | 35097384 | CC BY-NC 4.0 | B | RESTRICTED | JF-017（裏づけ） |
| SRC-7809 | Garmel GM. Image Diagnosis: Foot Fractures. Perm J. 2009;13(1):70-71 | 10.7812/TPP/08-081 | 21373249 | © 2009 The Permanente Journal（CC表示なし） | B | RESTRICTED | JF-017（裏づけ） |
| SRC-7810 | Bowes J, Buckley R. Fifth metatarsal fractures and current treatment. World J Orthop. 2016;7(12):793-800 | 10.5312/wjo.v7.i12.793 | 28032031 | CC BY-NC 4.0 | B | RESTRICTED | JF-017（裏づけ） |
| SRC-7811 | Eldayrie GE, Smith K, Smith MS. Adult foot fractures: A guide. J Fam Pract. 2018;67(11):E8-E15 | null | 30481254 | ライセンス表示を確認できず（雑誌論文、出版社ページとPDFで本文公開） | B | RESTRICTED | JF-017（裏づけ） |
| SRC-7812 | Proximal Fifth Metatarsal Fractures: Anatomy, Classification, Treatment and Complications. Arch Trauma Res. 2016;5(4):e33298 | 10.5812/atr.33298 | 28144601 | CC BY-NC 4.0 | B | RESTRICTED | JF-017（裏づけ） |
| SRC-7813 | Gwinner C, et al. Current concepts review: Fractures of the patella. GMS Interdiscip Plast Reconstr Surg DGPW. 2016;5:Doc01 | 10.3205/iprs000080 | 26816667 | CC BY 4.0 | B | OPEN | JF-018 |
| SRC-7814 | Evolution in the Management of Patella Fractures. J Clin Med. 2024;13(5):1426 | 10.3390/jcm13051426 | 38592262 | CC BY 4.0 | B | OPEN | JF-018（裏づけ） |
| SRC-7815 | Ali-Qazalbash ZM. Patellar Fractures: A Clinical Narrative Review. Cureus. 2025;17(10):e94600 | 10.7759/cureus.94600 | 41181747 | CC BY 4.0 | B | OPEN | JF-018（裏づけ） |
| SRC-7816 | Wiegand L, Bernstein J, Ahn J. Fractures in Brief: Olecranon Fractures. Clin Orthop Relat Res. 2012;470(12):3637-3641 | 10.1007/s11999-012-2393-5 | 22723241 | © The Association of Bone and Joint Surgeons（CC表示なし） | B | RESTRICTED | JF-019 |
| SRC-7817 | Masood QM, et al. Proximal ulna fractures in adults: A review of diagnosis and management. J Clin Orthop Trauma. 2021;20:101481 | 10.1016/j.jcot.2021.101481 | 34211834 | Crown Copyright © 2021（CC表示なし） | B | RESTRICTED | JF-019（裏づけ） |
| SRC-7818 | van Riet RP, van den Bekerom MPJ, Van Tongel A, Spross C, Barco R, Watts AC. Radial head fractures. Shoulder Elbow. 2020;12(3):212-223 | 10.1177/1758573219876921 | 32565923 | © 2019 The British Elbow & Shoulder Society（CC表示なし、PMC収載） | B | RESTRICTED | JF-019（裏づけ） |
| SRC-7819 | Surgical management of Mason type III radial head fractures. Indian J Orthop. 2013;47(4):323-332 | 10.4103/0019-5413.114907 | 23960274 | CC BY-NC-SA 3.0 | B | RESTRICTED | JF-019（裏づけ） |
| SRC-7820 | Hatch RL, Hacking S. Evaluation and Management of Toe Fractures. Am Fam Physician. 2003;68(12):2413-2418 | null | 14705761 | © American Academy of Family Physicians（CC表示なし） | B | RESTRICTED | JF-017（裏づけ） |
| SRC-7821 | Yates C, Bandy WD, Blasier RD. Traumatic Dislocation of the Hip in a High School Football Player. Phys Ther. 2008;88(6):780-788 | 10.2522/ptj.20070298 | 18372403 | © 2008, American Physical Therapy Association（CC表示なし） | B | RESTRICTED | JL-009 |
| SRC-7822 | Nandi R, Das P, Nandi SN. A Case Report of Bilateral Asymmetrical Traumatic Hip Dislocation – A Rare Presentation. J Orthop Case Rep. 2021;11(8):16-19 | 10.13107/jocr.2021.v11.i08.2346 | 35004367 | CC BY-NC-SA 3.0 | B | RESTRICTED | JL-009（裏づけ） |
| SRC-7823 | Singh J, Garg S, Dahuja A, Bansal K. Traumatic Anterior Hip Dislocation in Elderly Male: An Atypical Case Report. J Orthop Case Rep. 2020;10(1):62-65 | 10.13107/jocr.2020.v10.i01.1638 | 32547981 | CC BY-NC-SA 3.0 | B | RESTRICTED | JL-009（裏づけ） |
| SRC-7824 | Chaniotakis C, et al. Pure Ankle Dislocation: A Case Report and a Narrative Literature Review. Cureus. 2023;15(8):e43071 | 10.7759/cureus.43071 | 37680432 | CC BY 4.0 | B | OPEN | JL-010 |
| SRC-7825 | Elsayed H, Thalava R, Afifi H, Khan M. Open ankle dislocation without associated malleolar fracture: Review of the literature. Trauma Case Rep. 2017;8:20-23 | 10.1016/j.tcr.2017.01.015 | 29644309 | CC BY-NC-ND 4.0 | B | RESTRICTED | JL-010（裏づけ） |
| SRC-7826 | Gan TJ, Li YX, Liu X, Zhang H. Pure Ankle Dislocation Without Associated Fracture: A Series of Cases and Our Clinical Experience. Indian J Orthop. 2022;56(8):1370-1377 | 10.1007/s43465-022-00682-9 | 35928649 | © Indian Orthopaedics Association 2022（CC表示なし） | B | RESTRICTED | JL-010（裏づけ） |
| SRC-7827 | Morell DJ, Thyagarajan DS. Sternoclavicular joint dislocation and its management: A review of the literature. World J Orthop. 2016;7(4):244-250 | 10.5312/wjo.v7.i4.244 | 27114931 | CC BY-NC 4.0（© The Author(s) 2016） | B | RESTRICTED | JL-011 |
| SRC-7828 | Deren ME, et al. Posterior Sternoclavicular Dislocations: A Brief Review and Technique for Closed Management of a Rare But Serious Injury. Orthop Rev (Pavia). 2014;6(1):5245 | 10.4081/or.2014.5245 | 24744842 | CC BY-NC 3.0 | B | RESTRICTED | JL-011（裏づけ） |
| SRC-7829 | Ciatti C, et al. Management Options for Traumatic Posterior Sternoclavicular Joint Dislocation: A Narrative Review with a Single Institution's Experience. J Clin Med. 2024;13(18):5428 | 10.3390/jcm13185428 | 39336915 | CC BY 4.0 | B | OPEN | JL-011（裏づけ） |
| SRC-7830 | Sain A, et al. Lisfranc Injury: Recent Trends in Management. Cureus. 2023;15(8):e43182 | 10.7759/cureus.43182 | 37692589 | CC BY 4.0 | B | OPEN | JL-012 |
| SRC-7831 | Moracia-Ochagavía I, Rodríguez-Merchán EC. Lisfranc fracture-dislocations: current management. EFORT Open Rev. 2019;4(7):430-444 | 10.1302/2058-5241.4.180076 | 31423327 | CC BY-NC 4.0 | B | RESTRICTED | JL-012（裏づけ） |
| SRC-7832 | Quek CX, Leeu JJ, Seng DWR. Diagnosis and management of toe dislocations: Insights from a case series. Trauma Case Rep. 2025;60:101254 | 10.1016/j.tcr.2025.101254 | 41127452 | CC BY-NC-ND 4.0 | B | RESTRICTED | JL-012（裏づけ） |
| SRC-7833 | Bassil J, et al. Dorsal Dislocation of the First and Second Metatarsophalangeal Joint: A Case Report and Literature Review. Cureus. 2023;15(9):e45407 | 10.7759/cureus.45407 | 37854726 | CC BY 4.0 | B | OPEN | JL-012（裏づけ） |
| SRC-7834 | Raj A, et al. Rare Case Report of Closed Traumatic Dislocation of Second to Fifth Metatarsophalangeal Joints. Cureus. 2020;12(11):e11745 | 10.7759/cureus.11745 | 33403175 | CC BY 4.0 | B | OPEN | JL-012（裏づけ） |
| SRC-7835 | Houghton KM. Review for the generalist: evaluation of low back pain in children and adolescents. Pediatr Rheumatol. 2010;8:28 | 10.1186/1546-0096-8-28 | 21092217 | CC BY 2.0 | B | OPEN | JM-004 |
| SRC-7836 | Takatalo J, Ylinen J, Pienimäki T, Häkkinen A. Intra- and inter-rater reliability of thoracic spine mobility and posture assessments in subjects with thoracic spine pain. BMC Musculoskelet Disord. 2020;21:529 | 10.1186/s12891-020-03551-4 | 32778081 | CC BY 4.0（© The Author(s) 2020） | B | OPEN | JM-004（裏づけ） |
| SRC-7837 | Patel DR, Kinsella E. Evaluation and management of lower back pain in young athletes. Transl Pediatr. 2017;6(3):225-235 | 10.21037/tp.2017.06.01 | 28795014 | ライセンス表示を確認できず（PMC収載） | B | RESTRICTED | JM-004（裏づけ） |
| SRC-7838 | Fortin C, Feldman DE, Tanaka C, Houde M, Labelle H. Inter-rater reliability of the evaluation of muscular chains associated with posture alterations in scoliosis. BMC Musculoskelet Disord. 2012;13:80 | 10.1186/1471-2474-13-80 | 22639838 | CC BY 2.0（BMCのオープンアクセス） | B | OPEN | JM-004（裏づけ） |
| SRC-7839 | Hagert E. The clinical triad: a structured approach to diagnosing peripheral nerve compressions. Int Orthop. 2025;49(4):899-909 | 10.1007/s00264-025-06452-0 | 40053068 | CC BY 4.0（© The Author(s) 2025） | B | OPEN | JD-007 |
| SRC-7840 | Tawa N, Rhoda A, Diener I. Accuracy of clinical neurological examination in diagnosing lumbo-sacral radiculopathy: a systematic literature review. BMC Musculoskelet Disord. 2017;18:93 | 10.1186/s12891-016-1383-2 | 28231784 | CC BY 4.0（© The Author(s) 2017） | B | OPEN | JD-007（裏づけ） |
| SRC-7841 | Bulutluöz EG, Balandız H, Özsoy S. Evaluation of traumatic peripheral nerve injuries in terms of Forensic Medicine. Ulus Travma Acil Cerrahi Derg. 2025;31(3):269-277 | 10.14744/tjtes.2024.73076 | 40052316 | CC BY-NC 4.0 | B | RESTRICTED | JD-007（裏づけ） |
| SRC-7842 | Haefeli M, Elfering A. Pain assessment. Eur Spine J. 2006;15 Suppl 1:S17-S24 | 10.1007/s00586-005-1044-x | 16320034 | © Springer-Verlag 2005（CC表示なし。PMC収載は著者原稿系統） | B | RESTRICTED | JD-008 |
| SRC-7843 | Safikhani S, Gries KS, Trudeau JJ, Reasner D, et al. Response scale selection in adult pain measures: results from a literature review. J Patient Rep Outcomes. 2018;2:40 | 10.1186/s41687-018-0053-6 | 30238085 | CC BY 4.0（© The Author(s) 2018） | B | OPEN | JD-008（裏づけ） |
| SRC-7844 | Baamer RM, Iqbal A, Lobo DN, Knaggs RD, et al. Utility of unidimensional and functional pain assessment tools in adult postoperative patients: a systematic review. Br J Anaesth. 2022;128(5):874-888 | 10.1016/j.bja.2021.11.032 | 34996588 | CC BY 4.0（© 2021 The Author(s)） | B | OPEN | JD-008（裏づけ） |
| SRC-7845 | Garras DN, Raikin SM, Bhat SB, Taweel N, et al. MRI is unnecessary for diagnosing acute Achilles tendon ruptures: clinical diagnostic criteria. Clin Orthop Relat Res. 2012;470(8):2268-2273 | 10.1007/s11999-012-2355-y | 22538958 | © The Association of Bone and Joint Surgeons 2012（CC表示なし） | B | RESTRICTED | JS-006 |
| SRC-7846 | Rossie D, et al. A Systematic Approach to the Evaluation of Acute Musculoskeletal Injuries in the Emergency Department. Cureus. 2026;18(6):e111769 | 10.7759/cureus.111769 | 42534234 | CC BY 4.0 | B | OPEN | JS-006（裏づけ） |
| SRC-7847 | Itoi E. Rotator cuff tear: physical examination and conservative treatment. J Orthop Sci. 2013;18(2):197-204 | 10.1007/s00776-012-0345-2 | 23306597 | © The Japanese Orthopaedic Association 2012（CC表示なし） | B | RESTRICTED | JS-007 |
| SRC-7848 | Jain NB, Luz J, Higgins LD, Dong Y, et al. The Diagnostic Accuracy of Special Tests for Rotator Cuff Tear: The ROW Cohort Study. Am J Phys Med Rehabil. 2017;96(3):176-183 | 10.1097/PHM.0000000000000566 | 27386812 | PMC収載は著者原稿（CC表示なし） | B | RESTRICTED | JS-007（裏づけ） |
| SRC-7849 | Gowda CS, Mirza K, Galagali DA, et al. Rotator Cuff Tears: Correlation Between Clinical Examination, Magnetic Resonance Imaging and Arthroscopy. Cureus. 2024;16(3):e56065 | 10.7759/cureus.56065 | 38618461 | CC BY 4.0 | B | OPEN | JS-007（裏づけ） |
| SRC-7850 | Krastman P, Mathijssen NMC, Bierma-Zeinstra SMA, Kraan GA, Runhaar J. Diagnostic accuracy of history taking, physical examination and imaging for non-chronic finger, hand and wrist ligament and tendon injuries: a systematic review update. BMJ Open. 2020;10(11):e037810 | 10.1136/bmjopen-2020-037810 | 33154046 | CC BY 4.0（© Author(s) 2020、BMJ） | B | OPEN | JS-008（裏づけ） |
| SRC-7851 | Lamaris GA, Matthew MK. The Diagnosis and Management of Mallet Finger Injuries. Hand (N Y). 2017;12(3):223-228 | 10.1177/1558944716642763 | 28453357 | © American Association for Hand Surgery 2016（CC表示なし） | B | RESTRICTED | JS-008（裏づけ） |
| SRC-7852 | Braaten JA, Banovetz MT, Rodriguez AN, Thomas P, et al. From Anatomy to Complex Reconstruction: A Modern Review on the Medial Collateral Ligament of the Knee. Arch Bone Jt Surg. 2022;10(10):818-826 | 10.22038/ABJS.2022.66697.3179 | 36452420 | ライセンス表示を確認できず（PMC収載） | B | RESTRICTED | JS-009 |
| SRC-7853 | Vosoughi F, Rezaei Dogahe R, Nuri A, Ayati Firoozabadi M. Medial Collateral Ligament Injury of the Knee: A Review on Current Concept and Management. Arch Bone Jt Surg. 2021;9(3):255-262 | 10.22038/abjs.2021.48458.2401 | 34239952 | ライセンス表示を確認できず（PMC収載） | B | RESTRICTED | JS-009（裏づけ） |
| SRC-7854 | Fortier LM, Stylli JA, Civilette M, Duran NS, et al. An Evidence-Based Approach to Multi-Ligamentous Knee Injuries. Orthop Rev. 2022;14(3):35825 | 10.52965/001c.35825 | 35769647 | ライセンス表示を確認できず（PMC収載） | B | RESTRICTED | JS-009（裏づけ） |
| SRC-7855 | Andrews K, Lu A, Mckean L, Ebraheim N. Review: Medial collateral ligament injuries. J Orthop. 2017;14(4):550-554 | 10.1016/j.jor.2017.07.017 | 28878515 | © 2017 Elsevier（CC表示なし） | B | RESTRICTED | JS-009（裏づけ） |
| SRC-7856 | 越谷市消防局. 応急手当の資料（三角巾の使い方：前腕への被覆と腕の吊り方の手順を含む、越谷市消防局ホームページ公表のPDF） | null | null | 地方自治体（消防局）の公表資料（越谷市ホームページ） | B | GOV_JP | JB-006（裏づけ） |
| SRC-7857 | Sherrington C, Fairhall N, Wallbank G, Tiedemann A, Michaleff ZA, Howard K, Clemson L, Hopewell S, Lamb SE. Exercise for preventing falls in older people living in the community: an abridged Cochrane systematic review. Br J Sports Med. 2020;54(15):885-891 | 10.1136/bjsports-2019-101512 | 31792067 | British Journal of Sports Medicine（CC表示を確認できず） | B | RESTRICTED | JH-006 |
| SRC-7858 | Sherrington C, Fairhall N, Kwok W, Wallbank G, Tiedemann A, Michaleff ZA, et al. Evidence on physical activity and falls prevention for people aged 65+ years: systematic review to inform the WHO guidelines on physical activity and sedentary behaviour. Int J Behav Nutr Phys Act. 2020;17:144 | 10.1186/s12966-020-01041-3 | 33239019 | CC BY 4.0 | B | OPEN | JH-006（裏づけ） |
| SRC-7859 | Emery P, Breedveld FC, Dougados M, Kalden JR, Schiff MH, Smolen JS. Early referral recommendation for newly diagnosed rheumatoid arthritis: evidence based development of a clinical guide. Ann Rheum Dis. 2002;61(4):290-297 | 10.1136/ard.61.4.290 | 11874828 | ライセンス表示を確認できず（雑誌論文、PMC収載） | B | RESTRICTED | JG-005 |
| SRC-7860 | Management of rheumatoid arthritis: summary of NICE guidance. BMJ. 2009;338:b702 | 10.1136/bmj.b702 | 19289413 | © BMJ Publishing Group Ltd 2009（CC表示なし） | B | RESTRICTED | JG-005（裏づけ） |
| SRC-7861 | Wasserman A. Rheumatoid Arthritis: Common Questions About Diagnosis and Management. Am Fam Physician. 2018;97(7):455-462 | null | 29671563 | © American Academy of Family Physicians（CC表示なし） | B | RESTRICTED | JG-005（裏づけ） |
| SRC-7862 | Kim J, et al. A Narrative Review of Chondrocalcinosis: Clinical Presentation, Diagnosis, and Therapies. Cureus. 2024;16(5):e60434 | 10.7759/cureus.60434 | 38882993 | CC BY 4.0（© 2024, Kim et al.） | B | OPEN | JG-006（裏づけ） |
| SRC-7863 | Rosales-Alexander JL, Balsalobre Aznar J, Pérez-Vicente S, Magro-Checa C. Calcium pyrophosphate crystal deposition disease: diagnosis and treatment. Open Access Rheumatol. 2014;6:39-47 | 10.2147/OARRR.S39039 | 27790033 | CC BY-NC 3.0（Dove Medical Press） | B | RESTRICTED | JG-006（裏づけ） |
| SRC-7864 | Cohen-Rosenblum AR, Somogyi JR, Hynes KK, Guevara ME. Orthopaedic Management of Gout. J Am Acad Orthop Surg Glob Res Rev. 2022;6(11) | 10.5435/JAAOSGlobal-D-22-00216 | 36346841 | CC BY 4.0 | B | OPEN | JG-006 |
| SRC-7865 | The limping child — when to worry and when to refer: a GP's guide. Br J Gen Pract. 2020;70(698):467 | 10.3399/bjgp20X712565 | 32855147 | © British Journal of General Practice 2020（CC表示なし） | B | RESTRICTED | JG-007 |
| SRC-7866 | Syed R. Evaluating the Limping Child: A Rheumatology Perspective. Mo Med. 2016;113(2):131-135 | null | 27311224 | © Missouri State Medical Association（CC表示なし、PMC収載） | B | RESTRICTED | JG-007（裏づけ） |
| SRC-7867 | Morancie NA, Helton MR. Evaluating the Child With a Limp. Am Fam Physician. 2023;107(5):474-485 | null | 37192073 | © American Academy of Family Physicians（CC表示なし） | B | RESTRICTED | JG-007（裏づけ） |
| SRC-7868 | Hems T. Nerve injury: Classification, clinical assessment, investigation, and management. Living Textbook of Hand Surgery（GMS、ウェブで本文を公開） | 10.5680/lhhs000030 | null | ライセンス表示を確認できず（ウェブ教科書の章） | B | RESTRICTED | JG-008（裏づけ） |
| SRC-7869 | Peripheral Neuropathy – Clinical and Electrophysiological Considerations. Neuroimaging Clin N Am. 2014;24(1):49-65 | 10.1016/j.nic.2013.03.023 | 24210312 | © 2013 Elsevier Inc.（CC表示なし、PMC収載は著者原稿） | B | RESTRICTED | JG-008（裏づけ） |
| SRC-7870 | UK clinical guideline for the prevention and treatment of osteoporosis（National Osteoporosis Guideline Group）. Arch Osteoporos. 2022;17(1):58 | 10.1007/s11657-022-01061-5 | 35378630 | CC BY 4.0 | B | OPEN | JG-010 |
| SRC-7871 | Sheik Ali A. Osteoporosis: A Narrative Review. Cureus. 2023;15(8):e43031 | 10.7759/cureus.43031 | 37674960 | CC BY 4.0 | B | OPEN | JG-010（裏づけ） |
| SRC-7872 | Adami G, et al. A systematic review on the performance of fracture risk assessment tools: FRAX, DeFRA, FRA-HS. J Endocrinol Invest. 2023;46(11):2287-2297 | 10.1007/s40618-023-02082-8 | 37031450 | ライセンス表示を確認できず（雑誌論文、PMC収載） | B | RESTRICTED | JG-010（裏づけ） |

## 2. カード

```yaml
- id: JU-005
  domain: JU
  subdomain: 業務範囲と医師との連携
  assertion:
    plain_statement_ja: 柔道整復師の業務と医師との連携は、柔道整復師法と療養費の受領委任の取扱いの定めで枠づけられている。脱臼または骨折の患部に施術をするときは、応急手当をする場合を除き、あらかじめ医師の同意を得なければならず、現に医師が診療している骨折・脱臼についても、その医師の同意が得られている場合のほかは施術を行わない。同意を得て骨折・脱臼の施術を行った場合は、その旨を施術録と療養費の支給申請書に記載する。また、関係法令に照らして医師の診療を受けさせることが適当と判断される場合は、患者に医師の診療を受けさせることが受領委任の取扱いで求められている。制度の面では、都道府県知事が衛生上害を生ずるおそれがあると認めて柔道整復師の業務に必要な指示をするとき、医師の団体はその指示に関して都道府県知事に意見を述べることができる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5456
    source: 柔道整復師法（昭和45年法律第19号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/345AC1000000019
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-7800（受領委任の取扱規程 第3章24（施術の方針。現に医師が診療中の骨折・脱臼への施術の制限と、医師の診療を受けさせることが適当な場合の扱い）、第3章22（医師の同意の記載））、JU-001・JK-001（業務の独占と禁止行為は既存カードを参照）、JK-002（医師の同意の要件そのものは既存カードを参照）
  uncertainty: 出典内の位置：柔道整復師法第17条（施術の制限。医師の同意と応急手当の例外）、第18条（都道府県知事の指示と、同条第2項の医師の団体の意見）。e-Gov 法令検索の現行法で確認した（2026-12-07）。医師の診療を受けさせる判断と同意の記録は、受領委任の取扱規程（SRC-7800）の第3章の定めによるもので、受領委任を取り扱う施術についての定めである点に注意する。法に「紹介」を義務づける明文の規定はなく、本カードの連携の内容は、同意の取得、医師の診療を受けさせる判断、同意の記録、都道府県知事の指示への医師団体の意見の4点に限った。業務範囲の総論は JU-001、同意の要件そのものは JK-002 が担い、本カードは連携の枠組みに絞る。主出典が法令のため3点確認は要しない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修1 柔道整復師のプロフェッショナリズム／柔道整復理論 総論1 業務
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JU-006
  domain: JU
  subdomain: 養成と免許の仕組み
  assertion:
    plain_statement_ja: 柔道整復師になるには、大学に入学することができる者で、文部科学大臣の指定した学校または都道府県知事の指定した柔道整復師養成施設において、3年以上、解剖学、生理学、病理学、衛生学その他柔道整復師となるのに必要な知識と技能を修得し、柔道整復師国家試験に合格して、厚生労働大臣の免許を受ける。学校・養成施設の指定の基準は指定規則で定められ、入学・入所の資格を大学に入学することができる者とすること、修業年限が3年以上であること、教育の内容が指定規則の別表に定めるもの以上であること、適当な数の教員と実習室などの施設を備えることなどが求められる。国家試験は厚生労働大臣が行い、試験科目は解剖学、生理学、運動学、病理学概論、衛生学・公衆衛生学、一般臨床医学、外科学概論、整形外科学、リハビリテーション医学、柔道整復理論、関係法規である。合格した者は免許を申請し、柔道整復師名簿への登録によって免許が与えられ、免許証が交付される。試験の実施に関する事務は指定試験機関に、登録の実施等に関する事務は指定登録機関に行わせることができる仕組みがある。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5456
    source: 柔道整復師法（昭和45年法律第19号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/345AC1000000019
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5459（柔道整復師学校養成施設指定規則 第2条。指定基準として入学・入所資格、修業年限3年以上、教育内容、教員と施設の基準を定める）、SRC-6260（柔道整復師法施行規則 第10条の試験科目、第1条の3の免許の申請、第13条の合格証書の交付）、ME-107（免許・受験資格の概要は既存カードを参照）
  uncertainty: 出典内の位置：柔道整復師法第3条（免許）、第10条（試験の実施）、第12条第1項（受験資格）、第6条（登録と免許証の交付）、第8条の2（指定登録機関）、第13条の3（指定試験機関）。e-Gov 法令検索の現行法で確認した（2026-12-07）。指定基準の細目は指定規則（SRC-5459）第2条で確かめた範囲の要約で、教員の資格や教室の面積などの数値の細目は主張に入れていない。試験科目は施行規則（SRC-6260）第10条の列挙による。免許・受験資格の概要は ME-107 と重なるため、本カードは養成から免許までの流れ全体と指定の仕組みに絞った。主出典が法令のため3点確認は要しない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修1 柔道整復師のプロフェッショナリズム／柔道整復理論 総論1 業務
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JK-008
  domain: JK
  subdomain: 施術所の開設届と構造設備基準
  assertion:
    plain_statement_ja: 施術所の開設の届出で届け出なければならない事項は、開設者の氏名と住所（法人については名称と主たる事務所の所在地）、開設の年月日、施術所の名称、開設の場所、業務に従事する柔道整復師の氏名、構造設備の概要と平面図である。届出は開設後10日以内に施術所の所在地の都道府県知事に行い、届出事項に変更が生じたときも同じく10日以内の届出が要る。施術所の構造設備の基準は、6.6平方メートル以上の専用の施術室を有すること、3.3平方メートル以上の待合室を有すること、施術室は室面積の7分の1以上に相当する部分を外気に開放し得ること（これに代わる適当な換気装置があるときを除く）、施術に用いる器具や手指等の消毒設備を有することである。開設者は衛生上の措置として、施術所を常に清潔に保ち、採光、照明と換気を充分にしなければならない。都道府県知事は必要があると認めるときに報告を求め、職員に施術所へ立ち入って構造設備や衛生上の措置の実施状況を検査させることができ、基準に適合しないと認めるときは、期間を定めて施術所の全部または一部の使用の制限・禁止や、構造設備の改善、衛生上の措置を講ずべき旨を命ずることができる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6260
    source: 柔道整復師法施行規則（平成2年厚生省令第20号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=80150000&dataType=0&pageNo=1
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5456（柔道整復師法 第19条（施術所の届出と休止・廃止・再開の届出）、第20条（構造設備の基準への適合と衛生上の措置）、第21条（報告と検査）、第22条（使用制限等））
  uncertainty: 出典内の位置：柔道整復師法施行規則第17条（届出事項の6項目）、第18条（構造設備基準の4項目）、第19条（衛生上必要な措置）。届出の期限と変更・休止等の扱い、立入検査と使用制限等の命令は法（SRC-5456）第19条・第21条・第22条による。いずれも現行条文で確認した（2026-12-07、検証メモ参照）。施術所の届出と構造設備の骨格は JK-003 が担い、本カードは施行規則の届出事項と基準の具体的な中身、および検査・使用制限の制度に絞る。主出典が法令のため3点確認は要しない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修4 柔道整復師法・施行令・施行規則
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JK-009
  domain: JK
  subdomain: 療養費の支給申請と施術録
  assertion:
    plain_statement_ja: 受領委任による療養費の請求では、施術管理者は柔道整復施術療養費支給申請書を所定の様式で月単位に作成する。同一月内の施術は、施術を受けた施術所が変わらない限り申請書を分けず1通にまとめ、受取代理人の欄には患者の自筆で被保険者の住所、氏名、委任年月日の記入を受ける（患者が記入できないやむを得ない理由がある場合は柔道整復師が代理記入し患者から押印を受ける）。申請書は保険者ごとに取りまとめ、総括票を添えて原則として毎月10日までに保険者へ送付し（国民健康保険等柔道整復療養費審査委員会が設置されている場合は国民健康保険団体連合会へ送付する）、不備がある場合は返戻される。施術録については、開設者と施術管理者は、受領委任に係る施術に関する施術録をその他の施術録と区別して整理し、施術を行った場合は必要な事項を遅滞なく記載させ、施術が完結した日から5年間保存しなければならない。施術録に記載する事項の中心は、受給資格の確認の内容、負傷の年月日と原因（いつ、どこで、どうして負傷したか）、負傷の状況と負傷名、初検と施術終了の年月日、転帰、施術回数、同意した医師の氏名と同意日、施術の内容と経過、施術の明細である。骨折・脱臼を医師の同意を得て施術した場合は、その旨を施術録と支給申請書の双方に記載する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7800
    source: 厚生労働省（地方厚生局）. 柔道整復師の施術に係る療養費に関する受領委任の取扱規程（四国厚生支局ホームページに全文を掲載したもの）
    doi: null
    pmid: null
    pmcid: null
    url: https://kouseikyoku.mhlw.go.jp/shikoku/iryo_shido/documents/300524_5.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7008（近畿厚生局の集団指導資料。施術録の記載・整備事項として、受給資格の確認、負傷年月日と原因、負傷名、初検・終了年月日、転帰、施術回数、同意した医師の氏名と同意日、施術の内容と経過、施術明細の項目と、区別して整理し完結日から5年間保管する扱いを示す）、SRC-6262（療養費の支給に関する厚生労働省保険局長通知。支給申請と算定の前提となる通知）、JK-004（療養費の支給対象は既存カードを参照）、JK-005（施術管理者の要件は既存カードを参照）
  uncertainty: 出典内の位置：受領委任の取扱規程（SRC-7800）第3章21（施術録の記載と5年間の保存）、第3章22（医師の同意の記載）、第4章25（申請書の作成）、第4章26（申請書の送付。原則として毎月10日まで）、第4章27（申請書の返戻）。施術録の記載項目の内訳は、取扱規程の「必要な事項」を具体化した地方厚生局の集団指導資料（SRC-7008）の施術録の記載・整備事項による。本カードは制度面（申請の手続きと施術録の記載・保存の要件）に限り、評価や記録の実務そのものは扱っていない（保留中の JD-004 の題材）。取扱規程の確認に用いた公表全文は平成30年の協定・契約の様式例を含む版で、その後の改正（オンライン資格確認への対応等）による細部の差異は未確認のため未解決事項に残す。主出典が通知・規程のため3点確認は要しない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修3 社会保障と医療経済／柔道整復理論 総論10 評価・施術録
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JK-010
  domain: JK
  subdomain: 免許登録・名簿と届出の義務
  assertion:
    plain_statement_ja: 柔道整復師名簿には、登録番号と登録年月日、氏名・生年月日・性別と本籍地都道府県（日本の国籍を有しない者についてはその国籍等）、試験合格の年月、免許の取消しまたは業務の停止の処分に関する事項、再免許の場合にはその旨、免許証または免許証明書を書換え交付し、または再交付した場合にはその旨と理由・年月日、登録の消除をした場合にはその旨と理由・年月日が登録される。柔道整復師は、登録事項のうち氏名、生年月日、性別、本籍地都道府県（国籍等）に変更を生じたときは、30日以内に名簿の訂正を申請しなければならない。登録の消除は申請によるほか、柔道整復師が死亡し、または失踪の宣告を受けたときは、戸籍法による死亡または失踪の届出義務者が30日以内に申請しなければならない。免許証や免許証明書の記載事項に変更を生じたときは書換え交付を、破ったり汚したり失ったりしたときは再交付を、それぞれ申請することができ、登録の消除を申請するときは免許証等を返納し、免許を取り消されたときは5日以内に返納しなければならない。免許を受けようとする者は、合格証書の写しや戸籍の謄本・抄本または住民票の写し、医師の診断書などを添えて申請書を厚生労働大臣に提出する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6260
    source: 柔道整復師法施行規則（平成2年厚生省令第20号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=80150000&dataType=0&pageNo=1
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5456（柔道整復師法 第5条（柔道整復師名簿）、第6条（登録と免許証の交付）、第9条（免許の申請、名簿の登録・訂正・消除等は厚生労働省令で定めること））
  uncertainty: 出典内の位置：柔道整復師法施行規則第2条（名簿の登録事項）、第3条（名簿の訂正。登録事項のうち第2号の事項に変更を生じたとき30日以内）、第4条（登録の消除。死亡・失踪のときは届出義務者が30日以内）、第5条（免許証の書換え交付）、第6条（免許証の再交付）、第7条（免許証の返納。取消しのときは5日以内）、第1条の3（免許の申請）。現行条文で確認した（2026-12-07、検証メモ参照）。注意点として、名簿の登録事項に住所は含まれておらず、訂正申請の対象は氏名・生年月日・性別・本籍地都道府県（国籍等）である。分割案の候補名にあった「住所地の届出」は、現行の施行規則の名簿制度には当たらないため主張に入れていない（未解決事項参照）。再交付の手数料（4,000円）は施行規則第6条第3項に定めがあるが、本カードでは金額までは書いていない。主出典が法令のため3点確認は要しない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修4 柔道整復師法・施行令・施行規則
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-015
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 骨盤骨折の見分けでは、受傷のいきさつ（加わった力の向き）、骨盤部の疼痛・圧痛と変形、会陰部や側腹部の傷や皮下出血、下肢の長さや向きの異常を確かめ、あわせて脈拍・皮膚の循環など出血性ショックの徴候と、尿道口の血液など泌尿器損傷の手がかりを観察する。骨盤は輪（リング）の構造のため、恥骨枝の骨折だけが単独で生じることは少なく、X線で前方の骨折を見つけたら後方の損傷をCTで確かめる。分類では、後方の仙腸関節複合体の安定性で分けるTile分類（Aは安定、Bは回旋方向に不安定で上下方向には安定、Cは回旋・上下の両方向に不安定）と、力の向きで分けるYoung-Burgess分類（側方圧迫・前後圧迫・垂直剪断）が用いられる。不安定な骨盤骨折では出血による循環の不安定が最も危険であり、柔道整復の施術の対象ではなく、骨盤バインダーなどによる応急の安定化を含め、直ちに救急・医師の診察につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7801
    source: 'Halawi MJ. Pelvic ring injuries: Emergency assessment and management. J Clin Orthop Trauma. 2015;6(4):252-258'
    doi: 10.1016/j.jcot.2015.08.002
    pmid: '26566339'
    pmcid: PMC4600881
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4600881/
    source_license: © 2015 Delhi Orthopedic Association（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7802
    - SRC-7803
  uncertainty: 3点で一致を確認：骨盤がリング構造で恥骨枝骨折では後方損傷をCTで確かめる点、Tile分類（A安定・B回旋不安定・C回旋＋上下不安定）とYoung-Burgess分類（側方圧迫・前後圧迫・垂直剪断）の枠組みは SRC-7801（J Clin Orthop Trauma 2015、PMC全文）と SRC-7802（EFORT Open Rev 2024、PMC全文）の本文で一致した。不安定な骨折ほど出血と循環不安定の危険が高く、循環動態と骨盤輪の安定性が初期評価の中心である点、骨盤バインダーや創外固定が応急の安定化に用いられる点は SRC-7801、SRC-7802、SRC-7803（Can J Surg 2005、PMC全文）の本文で一致した。死亡率や出血性ショックの頻度などの数値は資料間で値と対象が異なるため主張に入れていない。骨盤を手で圧迫・離開して安定性を試す手技は、SRC-7803 が出血を悪化させ得るため画像で明らかな不安定がある場合には行わない考え方を示す一方、SRC-7801 では身体所見の感度・特異度の検討にとどまるため、主張には含めていない。柔道整復の整復・固定の型は本文を読める資料で裏づけられなかったため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-016
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 脊椎（胸腰椎）骨折の診察では、受傷のいきさつと背部・腰部の疼痛に加えて、下肢の筋力・感覚、会陰部の感覚、膀胱・直腸の働きといった神経学的な状態を確かめて記録し、経過の中で繰り返し評価する。画像はX線とCTで骨折の形を確かめ、後方の靱帯複合体の損傷や脊髄・神経の状態が問題になる場合はMRIで評価する。分類では、骨折の形、後方靱帯複合体の保たれ方、神経学的な状態の3要素で評価するTLICSと、骨折の形を中心に分けるAOSpine分類が用いられ、安定性の判断と保存療法か手術かの判断材料になる。神経症状がある場合や不安定な骨折が疑われる場合は、柔道整復の施術の対象とせず、脊椎を動かさないよう配慮して直ちに医師の診察につなげる。脊椎疾患一般の警告所見（レッドフラッグ）と紹介の判断は JG-004 を参照する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7806
    source: 'Joaquim AF, de Almeida Bastos DC, Torres HHJ, Patel AA. Thoracolumbar Injury Classification and Injury Severity Score System: A Literature Review of Its Safety. Global Spine J. 2016;6(1):80-85'
    doi: 10.1055/s-0035-1554775
    pmid: '26835205'
    pmcid: PMC4733384
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4733384/
    source_license: © Thieme Medical Publishers（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7804
    - SRC-7805
  uncertainty: 3点で一致を確認：TLICSが骨折の形・後方靱帯複合体の完全性・神経学的な状態の3要素からなる点は SRC-7806（Global Spine J 2016、PMC全文）、SRC-7804（Cureus 2023、PMC全文）、SRC-7805（TLICSとAOSpineの比較の系統的レビュー、PMC全文）の本文で一致した。TLICSとAOSpineが現在主に用いられる分類である点、MRIを加えるとTLICSの評価が変わり得る点は SRC-7805 と SRC-7806 で一致した。TLICSの点数の閾値（4点未満は保存的、4点超は手術、4点は術者の判断という形）は SRC-7806 に明記され SRC-7804 の群分け（3以下・4・5以上）とも整合するが、3点目の資料で同じ形の閾値を確認できなかったため、数値としての閾値は主張に入れていない。脊椎疾患の警告所見そのものは取り込み済みの JG-004（data/facts/JG.yaml に実在を確認、2026-12-07）が担うため、本カードは骨折の診察と分類に限って参照にとどめた。頸椎骨折の細目と、柔道整復のコルセット等の固定の型は、本文を読める資料で3点の一致を確認できなかったため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-017
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 足の骨折は部位を分けてみる。踵骨骨折は高所からの転落などで踵に軸方向の力が加わって生じることが多く、足根骨の骨折で最も多い。踵の腫脹・皮下出血・圧痛と荷重できないことを確かめ、同じ軸方向の力で生じる脊椎などの合併損傷と、反対側の踵の損傷がないかも確かめる。画像は踵骨の側面・軸位のX線が基本で、関節内の骨折では後距踵関節面の状態をCTで確かめる。側面像ではBöhler角の低下が関節内骨折と踵骨の高さの喪失の手がかりになる。中足骨骨折では第5中足骨基部の骨折が代表的で、結節部の裂離骨折（ゾーン1）、骨幹端と骨幹の移行部の骨折（Jones骨折、ゾーン2）、近位骨幹の疲労骨折（ゾーン3）に分けられ、ゾーン2・3は血流の乏しい部位に当たるため骨癒合が遅れやすい。足趾の骨折は、ぶつける軸方向の力や圧挫で生じ、骨折部の限局した圧痛と、趾を軸方向に軽く押したときの疼痛が手がかりになる。転位のない小趾側の骨折は隣の趾と一緒に固定するバディテーピングと硬い靴底の靴で扱い、母趾の骨折、開放骨折、循環の障害、骨折・脱臼や転位した関節内骨折は医師の診察につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7807
    source: 'Bernstein J, Ahn J. In Brief: Fractures in Brief: Calcaneal Fractures. Clin Orthop Relat Res. 2010;468(12):3432-3434'
    doi: 10.1007/s11999-010-1345-1
    pmid: '20387018'
    pmcid: PMC2974888
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2974888/
    source_license: © The Association of Bone and Joint Surgeons（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7808
    - SRC-7809
    - SRC-7810
    - SRC-7811
    - SRC-7812
    - SRC-7820
  uncertainty: 部位ごとに2点以上、全体で6点の一致を確認：踵骨骨折が足根骨で最も多く軸方向の力で生じ、両側性や脊椎などの合併損傷を確かめる点、関節内骨折では細かいCTで後距踵関節面を評価する点は SRC-7807（Clin Orthop Relat Res 2010、PMC全文）と SRC-7808（Foot Ankle Orthop 2020、PMC全文）で、踵骨骨折に脊椎の椎体骨折が伴う点は SRC-7809（Perm J 2009、PMC全文）でも一致した。第5中足骨基部の3ゾーンの分け方と、ゾーン2・3が血流の乏しい分水嶺の部位で癒合が遅れやすい点は SRC-7810（World J Orthop 2016、PMC全文）と SRC-7812（Arch Trauma Res 2016、PMC全文）で一致した。足趾骨折の受傷の形、限局した圧痛と軸圧での疼痛、バディテーピングと硬い靴底、紹介の対象（母趾の骨折、開放骨折、循環障害、骨折・脱臼、転位した関節内骨折）は SRC-7820（Am Fam Physician 2003、本文）と SRC-7811（J Fam Pract 2018、本文）で一致した。Böhler角の正常値は SRC-7807 と SRC-7808 では約25〜40度で一致するが、SRC-7809 では20〜40度とされ3点で一致しないため、数値は主張に入れず「低下が手がかり」とだけ書いた。第5中足骨の転位や角度の手術基準の数値も資料間で表現が異なるため書いていない。足関節（果部）骨折は JF-013、足関節捻挫は JS-002 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-018
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 膝蓋骨骨折の診察では、受傷のいきさつ（膝前面への直接の打撃か、大腿四頭筋の強い収縮による間接の力か）、膝の疼痛・腫脹と関節血腫、触れて分かる骨折部の段差や間隙を確かめ、膝の伸展機構が保たれているかを下肢をまっすぐ挙げられるか（伸展挙上）で評価する。画像は膝の正面・側面のX線が基本で、骨折の形が複雑な場合はCTが助けになる。転位が小さく伸展機構が保たれた骨折は、固定による保存療法の対象になる。転位した骨折や伸展機構が断たれた骨折は、伸展機構と関節面を回復するための手術の判断につなげるため、医師の診察へ紹介する。膝蓋骨は膝の伸展機構の働きを高める種子骨であり、骨折を放置すると伸展の弱さや膝の硬さ、膝蓋大腿関節の変形性変化につながることがある。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7813
    source: 'Gwinner C, et al. Current concepts review: Fractures of the patella. GMS Interdiscip Plast Reconstr Surg DGPW. 2016;5:Doc01'
    doi: 10.3205/iprs000080
    pmid: '26816667'
    pmcid: PMC4717300
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4717300/
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration:
    - SRC-7814
    - SRC-7815
  uncertainty: 3点で一致を確認：診断が受傷機転・身体所見・画像の組合せによる点、直接の打撃と四頭筋の収縮による間接の力の両方で生じる点、疼痛・関節血腫・触知できる間隙と伸展機構の障害（伸展挙上ができないこと）が所見になる点、転位が小さく伸展機構が保たれた骨折は保存的に、転位した骨折は手術で扱う点は SRC-7813（GMS Interdiscip Plast Reconstr Surg DGPW 2016、PMC全文）、SRC-7814（J Clin Med 2024、PMC全文）、SRC-7815（Cureus 2025、PMC全文）の本文で一致した。手術の対象とする転位や関節面の段差の数値（ミリ数）は資料間で範囲の書き方が異なるため主張に入れていない。固定の期間や角度の型は本文を読める資料で3点の一致を確認できなかったため書いていない。膝蓋骨脱臼は JL-007 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-019
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 肘の近位の骨折では、肘頭骨折と橈骨頭骨折を分けてみる。肘頭骨折は肘への直接の打撃や転倒で生じ、肘の疼痛・腫脹と、重力に抗して肘を伸ばせないことが手がかりになる。肘頭は皮下にあるため皮膚の傷の有無を確かめ、肘の正面・側面のX線（特に真の側面像）で転位と粉砕、関節面への広がりを評価し、あわせて鉤状突起の骨折、肘関節脱臼、橈骨頭の損傷がないかを確かめる。分類では転位と肘関節の安定性で分けるMayo分類が用いられ、転位のない型は固定による保存療法、転位した型は手術による固定の判断につなげる。単純な横骨折の手術では、上腕三頭筋の引く力を関節面への圧迫に変える締結（テンションバンド）が用いられる。橈骨頭骨折は手をついた転倒で生じることが多く、肘の外側の疼痛と前腕の回内・回外の制限を確かめる。分類ではMason分類が用いられ、転位のない型は短期間の固定と早期の運動、転位した型で回旋の妨げになるものや粉砕した型は手術の判断につなげる。どちらの骨折でも、整復や固定の前後に神経・血管の状態を確かめて記録する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7816
    source: 'Wiegand L, Bernstein J, Ahn J. Fractures in Brief: Olecranon Fractures. Clin Orthop Relat Res. 2012;470(12):3637-3641'
    doi: 10.1007/s11999-012-2393-5
    pmid: '22723241'
    pmcid: PMC3492613
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3492613/
    source_license: © The Association of Bone and Joint Surgeons（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7817
    - SRC-7818
    - SRC-7819
  uncertainty: 部位ごとに2点以上、全体で4点の一致を確認：肘頭骨折の受傷の形、肘を重力に抗して伸ばせない所見、皮下の骨であるため皮膚の傷を確かめる点、真の側面像で転位・粉砕・関節面への広がりを評価し鉤状突起骨折・脱臼・橈骨頭損傷を探す点、Mayo分類（転位のないI型は保存的、転位したII・III型は手術）で治療を分ける点、単純な横骨折へのテンションバンドの考え方は SRC-7816（Clin Orthop Relat Res 2012、PMC全文）と SRC-7817（J Clin Orthop Trauma 2021、PMC全文。近位尺骨骨折として肘頭・鉤状突起・橈骨頭脱臼の合併を扱う）の本文で一致した。橈骨頭骨折が手をついた転倒で生じる点、Mason分類（転位のない型、転位した部分骨折、粉砕した型、脱臼を伴う型）で分ける点、転位のない型は保存的に、回旋を妨げる転位した型や粉砕した型は手術の判断になる点は SRC-7818（Shoulder Elbow 2020、PMC全文）と SRC-7819（Indian J Orthop 2013、PMC全文。Mason III型の扱い）の本文で一致した。橈骨頭骨折で保存的としてよい転位の数値（ミリ数）は資料間で扱いが定まっていないと SRC-7818 が述べるため主張に入れていない。肘頭骨折の保存的固定の肢位・期間（約90度屈曲で約3週間という形）は SRC-7816 の1点にしか出ないため主張に入れていない。肘関節脱臼は JL-004、Monteggia骨折脱臼は JF-009 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-009
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 股関節脱臼は高エネルギーの外傷で生じることが多く、後方脱臼が最も多い。後方脱臼では下肢は短縮し、股関節は屈曲・内転・内旋の肢位をとる。前方脱臼では下肢は外転・外旋位をとることが多い。診察では、後方脱臼で傷つきやすい坐骨神経の働き（足関節の背屈と足趾の動き、足の感覚）を中心に神経の状態を確かめ、末梢の拍動も確認して、整復の前後で記録する。臼蓋や大腿骨頭の骨折を伴うことがあるため、整復の後は画像（X線とCT）で関節の適合と骨折の合併を確かめる。股関節脱臼は整復が遅れると大腿骨頭の壊死につながることがある緊急の損傷であり、柔道整復の施術の対象ではなく、疑った時点で直ちに医師の診察につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7821
    source: Yates C, Bandy WD, Blasier RD. Traumatic Dislocation of the Hip in a High School Football Player. Phys Ther. 2008;88(6):780-788
    doi: 10.2522/ptj.20070298
    pmid: '18372403'
    pmcid: PMC2409980
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2409980/
    source_license: © 2008, American Physical Therapy Association（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7822
    - SRC-7823
  uncertainty: 3点で一致を確認：後方脱臼が最も多いこと、後方脱臼の下肢の肢位（短縮・屈曲・内転・内旋）と前方脱臼の肢位（外転・外旋）は SRC-7821 の本文（背景の総説部分）で確認し、両側の前方・後方脱臼が同時にみられた症例で左右の肢位がこの型どおりであったことは SRC-7822 の本文で確認した。高エネルギー外傷（交通事故、ダッシュボード損傷）で生じること、臼蓋後壁の骨折を伴うこと、整復後のCTで骨片や骨折を確かめることは SRC-7822 の本文で確認した。前方脱臼も高エネルギー外傷で生じ、整復の遅れが大腿骨頭壊死の危険を高めることは SRC-7823 の本文で確認した。坐骨神経の所見（足の感覚の低下、足関節・足趾の運動の障害）は SRC-7821 の症例で確認した。整復までの時間の目安として「6時間以内」が SRC-7822 と SRC-7823 の2点にだけ出るため、3点で一致した数値として主張には入れず「整復が遅れると壊死につながることがある」とだけ書いた。整復手技（Allis法など）の細目は症例報告ごとに用いられた方法が異なるため主張に入れていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・脱臼
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-010
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 足関節脱臼は、距骨が脛骨・腓骨のほぞ（モーティス）から外れる損傷で、多くは果部の骨折を伴い、骨折を伴わない脱臼（純粋脱臼）はまれである。方向は距骨の位置で表し、後方や後内方への脱臼が多い。診察では変形と腫脹、皮膚の損傷や開放創の有無に加えて、足背動脈と後脛骨動脈の拍動、足の感覚と動きを整復の前後に確かめて記録する。皮膚が強く張っている場合や血行の異常がある場合は、画像の結果を待たず速やかな整復につなげる。応急の固定は、整復した位置で足関節を中間位に保ち、下腿から足部までの副子やギプスで行い、純粋脱臼の報告では6週間程度の固定が行われている。整復できない場合、開放性の脱臼、骨折を伴う場合は医師の診察につなげる。果部骨折そのものの診察と分類は JF-013 を参照する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7824
    source: 'Chaniotakis C, et al. Pure Ankle Dislocation: A Case Report and a Narrative Literature Review. Cureus. 2023;15(8):e43071'
    doi: 10.7759/cureus.43071
    pmid: '37680432'
    pmcid: PMC10481887
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10481887/
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration:
    - SRC-7825
    - SRC-7826
  uncertainty: 3点で一致を確認：骨折を伴わない純粋脱臼がまれであること、後方・後内方への脱臼が扱われる型であること、整復の前後の神経・血管の確認（足背動脈・後脛骨動脈の拍動、感覚）が要ることは SRC-7824、SRC-7825、SRC-7826 の本文で確認した。整復後は下腿までのギプス・副子で中間位に固定し、固定期間は3点とも6週間程度であったため、その範囲で数値を書いた（SRC-7824 は6週間の周状ギプス、SRC-7825 は中間位で6週間の下腿ギプス、SRC-7826 は平均6週間の固定）。開放性の脱臼では創の洗浄・デブリードマンと靱帯の確認が医師の処置になることは SRC-7825 と SRC-7826（開放例を含む症例集積）の本文で確認した。果部骨折を伴う脱臼の分類や固定の細目は本カードでは扱わず、JF-013（果部骨折、取り込み済み。data/facts/JF.yaml で実在を確認）を参照とした。柔道整復の教科書にある整復・固定の型は、本文を読めた資料では確認できなかったため主張に入れていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・脱臼
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-011
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 胸鎖関節脱臼はまれな脱臼で、前方脱臼が多く、後方脱臼は少ないが危険な型である。前方脱臼では胸骨端が前方へ突出して見える。後方脱臼では、胸骨端が後方の縦隔の構造（気管、食道、大血管など）を圧迫することがあり、呼吸困難、嚥下の困難、頸部や上肢の静脈のうっ血といった症状が出ることがあるため、これらの症状の有無を確かめる。単純X線では後方脱臼を捉えにくく、画像の確認にはCTが用いられる。後方脱臼が疑われる場合は、整復の際に縦隔の損傷へ対応できる体制が要るため、柔道整復で整復を試みず、直ちに医師の診察につなげる。前方脱臼も、画像で位置を確認したうえで医師の判断につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7827
    source: 'Morell DJ, Thyagarajan DS. Sternoclavicular joint dislocation and its management: A review of the literature. World J Orthop. 2016;7(4):244-250'
    doi: 10.5312/wjo.v7.i4.244
    pmid: '27114931'
    pmcid: PMC4832225
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4832225/
    source_license: CC BY-NC 4.0（© The Author(s) 2016）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-7828
    - SRC-7829
  uncertainty: 3点で一致を確認：胸鎖関節脱臼がまれで前方脱臼が多いこと、後方脱臼では内側の鎖骨が縦隔の構造（気管・食道・大血管・腕頭静脈など）を圧迫し生命に関わる合併症を起こしうることは SRC-7827、SRC-7828、SRC-7829 の本文で確認した。単純X線では後方脱臼の評価が難しくCTが診断の中心になることは SRC-7827 と SRC-7828 の本文で確認した。後方脱臼の整復は全身麻酔下で、心臓血管外科の待機を含む体制で行われることは SRC-7828 と SRC-7829 の本文で確認し、柔道整復で整復を試みない根拠とした。若年者では胸骨端の骨端線の損傷が脱臼と似た形をとること（骨折脱臼との区別）は SRC-7828 の扱う症例でも触れられるが、3点で一致した形では確かめられなかったため主張に入れていない。固定の方法（八字包帯など）の細目は資料間で一致を十分に確かめられなかったため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・脱臼
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-012
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 中足の脱臼は、足根中足関節（リスフラン関節）の骨折脱臼や靱帯損傷として生じる。底屈した足への軸圧やひねりで生じ、初期に捉えにくく見逃されやすい損傷である。診察では中足部の疼痛と腫脹、足底の皮下出血、荷重の可否を確かめる。画像は足部のX線が基本で、疑いが強い場合は荷重位のX線やCTで第1・第2中足骨間の開きや関節面のずれを確かめる。転位のある損傷や不安定な損傷は手術による整復・固定の判断につなげ、転位のない安定した損傷に限って固定と免荷で扱われる。足趾の脱臼は中足趾節関節の背側脱臼が代表的な型で、変形とX線（2方向）で判断し、徒手整復をまず試みるが、底側板や種子骨などが関節内に入り込んで整復できないことがあり、その場合は無理に繰り返さず観血的整復を含めて医師の診察につなげる。整復の後は関節の安定性を確かめ、副子などで保護する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7830
    source: 'Sain A, et al. Lisfranc Injury: Recent Trends in Management. Cureus. 2023;15(8):e43182'
    doi: 10.7759/cureus.43182
    pmid: '37692589'
    pmcid: PMC10485792
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10485792/
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration:
    - SRC-7831
    - SRC-7832
    - SRC-7833
    - SRC-7834
  uncertainty: リスフラン関節損傷は2点で一致を確認：中足骨が足根に対してずれる損傷で、初期に見逃されやすく、見逃しが中足の不安定やアーチの崩れ、変形性関節症につながることは SRC-7830 と SRC-7831 の本文で確認した。足底の皮下出血が特徴的な手がかりになること、X線で捉えにくい場合は荷重位X線やCTを追加すること、転位のない安定した損傷だけが固定と免荷による保存療法の対象で、それ以外は解剖学的な整復と固定（手術）の判断になることは SRC-7831 の本文で確認し、SRC-7830 の本文でも早期診断と手術的治療の位置づけを確認した。見逃しの割合（約20％）は SRC-7830 と SRC-7831 の2点にだけ出るため、3点で一致した数値として主張には入れず「見逃されやすい」とだけ書いた。第1・第2中足骨間の距離の数値基準も SRC-7831 の1点にだけ出るため書いていない。足趾の脱臼は、中足趾節関節や趾節間関節の脱臼で徒手整復がまず試みられ、種子骨や底側板・腱などの軟部組織の入り込みで整復できないことがあること、整復できない場合は観血的整復になること、整復後の安定性の確認が要ることは SRC-7832 の本文で確認し、第1・第2中足趾節関節の背側脱臼の症例と整復後の固定・早期リハビリテーションは SRC-7833 の本文で、第2〜第5中足趾節関節の背側脱臼で徒手整復が効かず底側板の入り込みが観血的整復で確認された症例は SRC-7834 の本文で確認した。足趾の固定期間の数値は資料間で一致した値を確認できなかったため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・脱臼
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JM-004
  domain: JM
  subdomain: 姿勢の観察と評価
  assertion:
    plain_statement_ja: 姿勢の観察は、立位で前・後ろ・横の3方向から行い、頭の位置、左右の肩と肩甲骨の高さ、骨盤の傾き（上前腸骨棘と上後腸骨棘の高さ）、脊柱の弯曲（頸部の前弯、胸部の後弯、腰部の前弯の程度と、側方への弯曲の有無）、膝と足部の向きと土踏まずの形を、左右を比べて確かめる。脚の長さの左右差も合わせて確かめる。前屈の姿勢（両手を合わせて腕を垂らして前にかがむ）では、背中や腰の片側の隆起（肋骨隆起など）の有無を見て、立位で見えた非対称が残るかどうかを確かめる。観察で得た非対称や弯曲の異常は、その部位と程度を記録し、必要に応じて医師の診察につなげる。本カードは姿勢の観察そのものに限り、体表の目印の位置（体表解剖）や関節の運動そのものは扱わない。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7835
    source: 'Houghton KM. Review for the generalist: evaluation of low back pain in children and adolescents. Pediatr Rheumatol. 2010;8:28'
    doi: 10.1186/1546-0096-8-28
    pmid: '21092217'
    pmcid: PMC3001419
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3001419/
    source_license: CC BY 2.0
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7836（Takatalo ら 2020。姿勢は観察で評価し、傾斜計などの測定と組み合わせる）、SRC-7837（Patel & Kinsella 2017。立位で前屈させて胸郭の隆起を見る Adam テスト、脚長の測定、上前・上後腸骨棘の水平の確認）、SRC-7838（Fortin ら 2012。側弯に伴う姿勢の変化を筋連鎖の観点から観察・評価する項目）
  uncertainty: 3点で一致を確認（検証メモ参照）。保留中の JM-001（体表解剖）・JM-002（関節運動）とは題材が重ならないよう、本カードは立位姿勢の観察項目と異常の見分けに限った。各観察項目の正常値の角度などの数値は、資料間で統一した基準を確認できなかったため主張に入れていない。
  curriculum:
    kokushi: 柔道整復師国試2022 運動学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-007
  domain: JD
  subdomain: 損傷の診察での神経の確認
  assertion:
    plain_statement_ja: 損傷の診察での神経の確認は、健側と比べて左右差を見る形で、感覚・運動・反射の3つを順に確かめる手技である。感覚は、触覚や痛覚が鈍い・ない範囲を、末梢神経の支配域と皮膚分節のどちらに沿うかを含めて確かめる。運動は、神経の走行に沿って近位から遠位へ、個々の筋の筋力を徒手で確かめ（徒手筋力テスト）、どの高さで弱いかを絞る。あわせて、神経が圧迫・障害されている部位の疼痛の有無を確かめる。反射は深部腱反射の左右差を見る。確認した感覚の範囲、筋力の程度、反射の状態は記録に残し、経過で繰り返し確かめる。神経の症状がある場合や経過で悪化する場合は、医師の診察につなげる。本カードは確認の手技そのものに限り、施術前に確かめる項目の一覧一般は扱わない。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7839
    source: 'Hagert E. The clinical triad: a structured approach to diagnosing peripheral nerve compressions. Int Orthop. 2025;49(4):899-909'
    doi: 10.1007/s00264-025-06452-0
    pmid: '40053068'
    pmcid: PMC11971183
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11971183/
    source_license: CC BY 4.0（© The Author(s) 2025）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7840（Tawa ら 2017。神経学的診察は感覚・運動・腱反射・神経伸張の各要素からなることの系統的レビュー）、SRC-7841（Bulutluöz ら 2025。外傷性末梢神経損傷の評価で筋力低下と感覚消失を記録し、筋電図所見を身体診察と統合すること）
  uncertainty: 3点で一致を確認（検証メモ参照）。保留中の JD-002（施術前の確認）とは重ならないよう、本カードは神経の確認の手技（感覚・運動・反射の確かめ方と記録）に絞った。各検査の感度・特異度の数値は資料間で対象疾患が異なるため、3点で一致した数値として主張に入れていない。Tinel 徴候などの個別の誘発テストは、本文を読めた資料のうち複数で同じ手順を確認できなかったため主張に入れていない。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論（総論）2 運動器損傷の診察
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-008
  domain: JD
  subdomain: 疼痛の評価と記録
  assertion:
    plain_statement_ja: 疼痛の評価は、本人の申告を基本に、痛みの部位・性質・始まりと経過に加えて、強さを尺度で数値化して記録する。強さの尺度には、0を「痛みなし」、10を「最悪の痛み」として数字で答える数値評価尺度（NRS）、両端を「痛みなし」と「最悪の痛み」とした直線上の位置で示す視覚的アナログ尺度（VAS）、言葉の段階で答える言語評価尺度（VRS）がある。部位は、人体図に痛みの範囲を書き入れる方法（ペインドローイング）でも残せる。経過の記録では、初めに使ったのと同じ尺度で繰り返し評価し、日時と、安静時か動作時かなどの条件とともに残すことで、痛みの変化と施術への反応を比べられるようにする。強さだけでなく、痛みが日常生活の動作をどれだけ妨げるかも合わせて確かめる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7842
    source: Haefeli M, Elfering A. Pain assessment. Eur Spine J. 2006;15 Suppl 1:S17-S24
    doi: 10.1007/s00586-005-1044-x
    pmid: '16320034'
    pmcid: PMC3454549
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3454549/
    source_license: © Springer-Verlag 2005（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7843（Safikhani ら 2018。成人の疼痛測定では NRS・VAS・VRS が単項目の尺度として使われ、11段階の NRS が最も推奨されることの文献レビュー）、SRC-7844（Baamer ら 2022。VAS・NRS など一次元の疼痛評価ツールの測定特性と、機能への妨げを測るツールの位置づけの系統的レビュー）
  uncertainty: 3点で一致を確認（検証メモ参照）。NRS の 0〜10 の定義と VAS・VRS の形式は3点で一致した。変化を「臨床的に意味がある」とする割合などの数値は、資料ごとに急性痛か慢性痛かで前提が異なるため、3点で一致した数値として主張に入れていない。顔の表情で示すフェイススケールは、本文を読めた資料では小児・術後など対象が限られ、損傷の診察一般の3点には届かなかったため主張に入れていない。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論（総論）2 運動器損傷の診察
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-006
  domain: JS
  subdomain: アキレス腱断裂の診察
  assertion:
    plain_statement_ja: アキレス腱断裂の診察は、受傷のいきさつ（踏み切った・蹴られたような感覚があったかを含む）を聞き、腱の走行に沿って陥凹（へこみ）を触れて確かめ、つま先立ちや底屈の力が弱くなっていないかを見る。ふくらはぎ圧迫テスト（トンプソンテスト）は、うつ伏せで膝を曲げた状態でふくらはぎを握り、足が底屈するかを健側と比べるもので、断裂では底屈がみられなくなる。安静時の足の角度も健側と比べ、断裂側では背屈側に寄ることがある。補助の筋の働きで底屈が少し残ることがあるため、底屈ができることだけで断裂を否定しない。これらの所見を組み合わせて断裂が疑われる場合は、固定のうえ医師の診察につなげる。診断テストの妥当性の数値は TJ-067、手術と保存の比較は TJ-068 を参照し、本カードは診察の進め方に限る。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7845
    source: 'Garras DN, Raikin SM, Bhat SB, Taweel N, et al. MRI is unnecessary for diagnosing acute Achilles tendon ruptures: clinical diagnostic criteria. Clin Orthop Relat Res. 2012;470(8):2268-2273'
    doi: 10.1007/s11999-012-2355-y
    pmid: '22538958'
    pmcid: PMC3392388
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3392388/
    source_license: © The Association of Bone and Joint Surgeons 2012（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-1981（Maffulli ら 1998。触知できる陥凹、ふくらはぎ圧迫テスト、安静時張力の低下などの臨床所見の組み合わせによる診断の前向き研究）、SRC-7846（Rossie ら 2026。急性運動器損傷の系統的評価の中で、ふくらはぎ圧迫で底屈がなければ断裂を疑うこと、補助筋で底屈が残るため見逃しやすいこと）、TJ-067（診断テストの妥当性は既存カードを参照）、TJ-068（手術と保存の比較は既存カードを参照）
  uncertainty: 3点で一致を確認（検証メモ参照）。ふくらはぎ圧迫テストの感度・特異度などの妥当性の数値は TJ-067 の範囲とし、本カードでは書いていない。断裂部位が踵骨付着部から何 cm かという数値は資料間で表現がそろわなかったため、3点で一致した数値として主張に入れていない。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 各論・軟部組織損傷
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-007
  domain: JS
  subdomain: 腱板損傷の診察
  assertion:
    plain_statement_ja: 腱板損傷の診察は、肩の疼痛の部位と経過、夜間痛の有無を聞き、後ろから見て棘下筋などの萎縮がないか、肩甲骨の位置と動きに異常がないかを観察することから始める。次に、自動・他動の可動域、挙上や外転の途中で痛みが出る範囲（有痛弧）、腱板を構成する筋ごとの筋力と誘発テストを組み合わせて確かめる。代表的なテストには、棘上筋を見る Jobe テスト（エンプティカン）とドロップアームテスト、棘下筋を見る外旋ラグサイン、肩甲下筋を見るリフトオフやベリープレステストがある。1つのテストだけで断裂を断定せず、所見の組み合わせと、必要に応じて画像の結果と合わせて判断し、断裂が疑われる場合や筋力低下が明らかな場合は医師の診察につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7847
    source: 'Itoi E. Rotator cuff tear: physical examination and conservative treatment. J Orthop Sci. 2013;18(2):197-204'
    doi: 10.1007/s00776-012-0345-2
    pmid: '23306597'
    pmcid: PMC3607722
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3607722/
    source_license: © The Japanese Orthopaedic Association 2012（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7848（Jain ら 2017。15の肩のスペシャルテストの診断精度を調べたコホート研究で、テストごとの向き不向きが異なること）、SRC-7849（Gowda ら 2024。臨床診察と MRI・関節鏡所見の対応を調べ、診察所見を画像と合わせて判断すること）
  uncertainty: 3点で一致を確認（検証メモ参照）。各テストの感度・特異度・尤度比の数値は資料間で値が異なるため、3点で一致した数値として主張に入れず、テストは組み合わせて使うことだけを書いた。インピンジメント徴候（Neer・Hawkins）は腱板損傷そのもののテストではないため、本カードでは主張の中心に置いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 各論・軟部組織損傷
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-008
  domain: JS
  subdomain: 手指の腱損傷の見分け
  assertion:
    plain_statement_ja: 手指の腱損傷の見分けは、安静時の指の並び（自然な屈曲の連なり＝カスケード）が崩れていないかの観察と、指ごとの自動運動の確認から進める。屈筋腱は、浅指屈筋と深指屈筋を分けて確かめる：他の指を伸ばしたまま固定して近位指節間関節だけを曲げられれば浅指屈筋が働いており、遠位指節間関節の屈曲は深指屈筋を見る。伸筋腱は、指の自動伸展ができるかを見て、遠位指節間関節が伸ばせなくなる槌指（マレットフィンガー）は伸筋腱の終止部の損傷を疑う所見である。傷がある場合は傷の位置と深さ、感覚と血行（神経・血管の合併損傷）も合わせて確かめる。腱の断裂が疑われる場合や、傷を伴う場合は、固定のうえ手の外科・整形外科の診察につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7036
    source: Cheung K, Hatchell A, Thoma A. Approach to traumatic hand injuries for primary care physicians. Can Fam Physician. 2013;59(6):614-618
    doi: null
    pmid: '23766041'
    pmcid: PMC3681444
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC3681444/
    source_license: © The College of Family Physicians of Canada（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7850（Krastman ら 2020。手指・手・手関節の靱帯・腱損傷に対する問診・身体診察・画像の診断精度の系統的レビューで、身体診察の裏づけは限られること）、SRC-7851（Lamaris & Matthew 2017。槌指は伸筋腱終止部の損傷で遠位指節間関節の自動伸展が失われること、診断と紹介の判断）
  uncertainty: 3点で一致を確認（検証メモ参照）。屈筋腱・伸筋腱のゾーン分類の細部と、ゾーンごとの修復方法は、本文を読めた資料では診察の範囲を超えるため主張に入れていない。各テストの診断精度の数値は SRC-7850 で裏づけが限られるとされているため書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 各論・軟部組織損傷
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-009
  domain: JS
  subdomain: 膝の側副靱帯損傷の診察と固定
  assertion:
    plain_statement_ja: 膝の側副靱帯損傷の診察では、受傷のいきさつ（膝の外側から当たったか、捻ったか）と、内側・外側の関節裂隙に沿った圧痛と腫脹を確かめる。ストレス検査は、外反ストレスで内側側副靱帯を、内反ストレスで外側側副靱帯を見て、膝を完全に伸ばした位置（0度）と30度曲げた位置の両方で行い、開き具合と終末感（エンドポイント）の有無を健側と比べる。30度でだけ開く場合は側副靱帯単独の損傷が中心で、0度でも開く場合は十字靱帯や関節包など他の構造の損傷を伴う可能性を考える。あわせて、神経・血管の状態（外側の損傷では総腓骨神経）も確かめる。単独の軽い損傷では、膝用の装具（ブレース）で保護しながら早期に動かす保存的な扱いが基本となり、複数の靱帯の損傷が疑われる場合や不安定性が大きい場合は固定のうえ医師の診察につなげる。十字靱帯と半月板の診察は JS-004 を参照する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7852
    source: 'Braaten JA, Banovetz MT, Rodriguez AN, Thomas P, et al. From Anatomy to Complex Reconstruction: A Modern Review on the Medial Collateral Ligament of the Knee. Arch Bone Jt Surg. 2022;10(10):818-826'
    doi: 10.22038/ABJS.2022.66697.3179
    pmid: '36452420'
    pmcid: PMC9702019
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9702019/
    source_license: ライセンス表示を確認できず（PMC収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7853（Vosoughi ら 2021。外反ストレスで30度でのみ不安定なら内側側副靱帯の損傷、0度でも不安定なら十字靱帯や後内側の構造の損傷を伴うこと、重症度の分類と保存的扱い）、SRC-7855（Andrews ら 2017。健側と比べて診察すること、30度屈曲で靱帯を単独に評価すること、軽い損傷は保存的に扱えること）、SRC-7854（Fortier ら 2022。内反は外側側副靱帯、外反は内側側副靱帯が主に受け止めること、複合靱帯損傷では総腓骨神経など神経・血管の確認が要ること）、JS-004（十字靱帯・半月板の診察は既存カードを参照）
  uncertainty: 内側側副靱帯については3点、外側側副靱帯と複合損傷については SRC-7854 を加えた形で一致を確認（検証メモ参照）。開き具合の mm 単位の数値や重症度の境界値は資料間で基準が異なるため、3点で一致した数値として主張に入れていない。装具の種類や固定期間の具体は資料間で統一を確認できなかったため、「装具で保護しながら早期に動かす」範囲にとどめた。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 各論・軟部組織損傷
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JB-006
  domain: JB
  subdomain: 包帯法（三角巾）
  assertion:
    plain_statement_ja: 三角巾は、広げたまま使う方法と、折りたたんで帯状にして使う方法（たたみ三角巾）がある。腕を吊る場合は、三角巾の頂点を患側の肘の側に置き、底辺の一端を健側の肩にかけ、もう一方の端を患側の肩へ折り上げて両端を首の後ろで結び、肘の側の頂点が抜けないように留める。歩行時の腕の動揺を防ぐため、別の三角巾などで体幹側へ固定を加えることもある。副子の固定には、折りたたんだ三角巾を帯として用い、副子と骨折部の上下の関節を一緒に固定する。傷の被覆には、保護ガーゼの上にたたみ三角巾を当てて巻き、結び目が傷口に重ならないようにする。冠名包帯法（亀甲帯・人字帯・麦穂帯など）の巻き方は本カードには含めない。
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
    corroboration: SRC-7082（日本赤十字社の応急手当の解説。包帯の解説を含む）、SRC-7856（越谷市消防局の応急手当資料。前腕への被覆の手順と腕の吊り方の手順：頂点を肘側に置くこと、両端を首の後ろで結ぶこと、肘の部分を留めて抜けないようにすること、歩行時の動揺を防ぐ固定を加えること）
  uncertainty: 3点で一致を確認（検証メモ参照）。富士市のハンドブック（SRC-7073）の「三角巾を使っての手当」の節で、たたみ三角巾の作り方、腕を吊る手順（頂点を肘側に置き健側の肩に一端をかけ、他端を患側の肩へ折り上げて結ぶ）、副子を八つ折の三角巾で固定することを本文で確認し、越谷市消防局の資料（SRC-7856）でも腕の吊り方と前腕の被覆の手順が一致した。日本赤十字社の解説（SRC-7082）は第2陣で本文確認済みの包帯の解説である。冠名包帯法は第2陣（JB-005欠番）と同じく、本文を読める資料で確認できないため含めていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修34 包帯法／柔道整復理論 総論14 包帯法
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JH-006
  domain: JH
  subdomain: 高齢者の転倒予防と運動指導
  assertion:
    plain_statement_ja: 高齢者の転倒予防の運動指導では、バランスを鍛える運動と、立つ・歩く・椅子から立ち上がるといった日常の動作に近い機能的な運動を中心に据え、必要に応じて筋力増強の運動を組み合わせる。地域で暮らす高齢者を対象とした系統的レビューでは、このような運動が転倒の発生率を下げることが示されている。柔道整復の施術に付随する指導では、転倒の既往、歩行とバランスの状態、筋力、生活環境を確かめたうえで、本人が自宅で続けられる形で運動の内容と進め方を示し、経過の中で実施状況と転倒の有無を確かめ直す。転倒予防の制度と総論は既存カードを参照し、本カードは柔道整復の指導の側に限る。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7857
    source: 'Sherrington C, et al. Exercise for preventing falls in older people living in the community: an abridged Cochrane systematic review. Br J Sports Med. 2020;54(15):885-891'
    doi: 10.1136/bjsports-2019-101512
    pmid: '31792067'
    pmcid: null
    url: https://bjsm.bmj.com/content/54/15/885
    source_license: British Journal of Sports Medicine（CC表示を確認できず）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7858（Sherrington ら 2020 の更新版系統的レビュー。バランス・機能的運動が転倒率を下げ、複合的な運動も転倒率を下げる）、SRC-5834（厚生労働省 介護予防マニュアル第4版。転倒予防の評価と運動の進め方の公的資料）、AG-004・DP-002・DP-003・DP-004（転倒予防と老年の理学療法の総論は既存カードを参照）
  uncertainty: 効果の主張は臨床研究に基づく：SRC-7857（Cochrane 系統的レビューの要約版、本文・抄録で確認）と SRC-7858（WHO ガイドライン策定のための更新版系統的レビュー、PMC全文）の2点で、運動（主にバランス・機能的運動）が転倒率を下げる方向が一致した。転倒率の低下の割合などの数値は、2点で示し方が異なるため主張には書いていない。指導の進め方（評価してから自宅で続けられる形で示す）は SRC-5834 の本文の枠組みで補った。総論は AG-004・DP-002〜004 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論15 高齢者の外傷予防／総論12 後療法
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JG-005
  domain: JG
  subdomain: 炎症性関節疾患の警告所見と紹介判断
  assertion:
    plain_statement_ja: 外傷の経過と合わない関節の腫脹が持続する場合は、関節リウマチなどの炎症性関節疾患を鑑別に入れて医師の診察につなげる。炎症性を疑う手がかりは、滑膜炎による関節の腫脹（特に手足の小関節）、30分以上続く朝のこわばり、中手指節関節や中足趾節関節を横から圧迫したときの疼痛（スクイーズの所見）である。複数の関節に腫脹がある、手足の小関節が侵されている、症状の発現から受診まで時間がたっている場合は、血液検査の結果を待たずに速やかに紹介する。炎症マーカーやリウマトイド因子が正常・陰性でも炎症性関節疾患は否定できない。単一の関節が熱を持って赤く腫れている場合は化膿性関節炎との判別が優先される（JG-002を参照）。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7859
    source: 'Emery P, et al. Early referral recommendation for newly diagnosed rheumatoid arthritis: evidence based development of a clinical guide. Ann Rheum Dis. 2002;61(4):290-297'
    doi: 10.1136/ard.61.4.290
    pmid: '11874828'
    pmcid: PMC1754044
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC1754044/
    source_license: ライセンス表示を確認できず（雑誌論文、PMC収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7860（NICE ガイドラインの要約。原因不明の持続する滑膜炎は紹介し、小関節の侵襲・複数関節・発現からの遅れがある場合は緊急に紹介すること、急性期反応が正常でも紹介を遅らせないこと）、SRC-7861（Wasserman 2018。手関節・近位指節間関節・中手指節関節に多いこと、1時間を超える朝のこわばりが炎症性を示唆すること、滑膜炎による腫脹）、CT-002・CT-003・CT-004（関節リウマチの各論は既存カードを参照）
  uncertainty: 3点で一致を確認（検証メモ参照）。早期紹介の目安（腫脹関節の数、小関節の侵襲、朝のこわばり）は SRC-7859 の本文で、紹介を検査結果で遅らせない点は SRC-7860 で、典型的な分布とこわばりは SRC-7861 で確かめた。朝のこわばりの持続時間は資料により30分以上と1時間超の表記があり、紹介の目安として広く使われる30分以上の形で書いた。関節リウマチの診断・治療の各論は CT-002〜004 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 一般臨床医学／整形外科学（総論）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JG-006
  domain: JG
  subdomain: 結晶性関節炎の警告所見と紹介判断
  assertion:
    plain_statement_ja: 急に1つの関節が強く痛み、熱を持って腫れ上がる発作は、結晶性関節炎を鑑別に入れて医師の診察につなげる。痛風は尿酸一ナトリウム結晶によるもので、第1中足趾節関節に多いが、足関節や膝などにも生じ、繰り返す発作と痛風結節が手がかりになる。ピロリン酸カルシウム結晶による関節炎（偽痛風）は高齢者に多く、膝や手関節などの大きな関節に生じ、発熱を伴うことがある。どちらの結晶性関節炎も、見た目だけでは化膿性関節炎と区別できないため、発熱を伴う急性の単関節炎では化膿性関節炎を念頭に置いて緊急に紹介する。確定には関節液での結晶の確認が要るため、柔道整復では診断を確定せず、発作の様子と部位・経過を記録してつなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7864
    source: Cohen-Rosenblum AR, Somogyi JR, Hynes KK, Guevara ME. Orthopaedic Management of Gout. J Am Acad Orthop Surg Glob Res Rev. 2022;6(11)
    doi: 10.5435/JAAOSGlobal-D-22-00216
    pmid: '36346841'
    pmcid: PMC9645791
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9645791/
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7863（Rosales-Alexander ら 2014。急性のピロリン酸カルシウム結晶関節炎は高齢者に多く膝・手関節・足関節などの大関節に生じ、疼痛・熱感・腫脹を呈し自然に軽快する経過をとること、確定は関節液の結晶確認によること）、SRC-7862（Kim ら 2024。急性の結晶関節炎では局所の炎症に加えて発熱や炎症マーカーの上昇といった全身の炎症を伴うことがあること）、SA-023・SA-024（結晶誘発性関節炎の各論は既存カードを参照）、JG-002（化膿性関節炎の警告所見）
  uncertainty: 3点で一致を確認（検証メモ参照）。痛風の発作の様子と好発部位、化膿性関節炎と紛らわしいことは SRC-7864 の本文で、偽痛風の年齢・部位・経過は SRC-7863 の本文で、全身の炎症を伴うことは SRC-7862 の本文で確かめた。血清尿酸値などの数値は、発作中は変動し3点で一致した判別の目安として書ける形ではなかったため書いていない。各論は SA-023・SA-024 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 一般臨床医学／整形外科学（総論）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JG-007
  domain: JG
  subdomain: 小児の運動器疾患の警告所見と紹介判断
  assertion:
    plain_statement_ja: 小児の跛行や下肢の痛みでは、年齢によって疑う疾患が異なるため、年齢と経過を必ず確かめて医師の診察につなげる。4〜10歳頃の跛行ではペルテス病（大腿骨頭の骨壊死）を、思春期の肥満のある児の股関節・大腿・膝の痛みと跛行では大腿骨頭すべり症を鑑別に入れる。膝の痛みを訴えても原因が股関節にあることがあるため、膝だけを見て判断しない。荷重できない跛行、発熱を伴う跛行、関節の熱感・腫脹を伴う場合は緊急性が高い所見として直ちに紹介し、夜間に強まる痛みや体重減少などの全身の所見がある場合も腫瘍などを含めて鑑別につなげる。大腿骨頭すべり症が疑われる場合は、荷重を避けて紹介する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7865
    source: 'The limping child — when to worry and when to refer: a GP''s guide. Br J Gen Pract. 2020;70(698):467'
    doi: 10.3399/bjgp20X712565
    pmid: '32855147'
    pmcid: PMC7449436
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7449436/
    source_license: © British Journal of General Practice 2020（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7866（Syed 2016。跛行の原因は年齢で異なり、発熱や荷重できない状態は重い病態の手がかりになること）、SRC-7867（Morancie & Helton 2023。思春期の肥満のある児の股関節痛は大腿骨頭すべり症を示唆し、ペルテス病では大腿骨頭の変化が画像でみられること、夜間の痛みは腫瘍でみられること）、JF-014（小児骨折の特徴は既存カードを参照）、JG-002（化膿性疾患の警告所見）
  uncertainty: 3点で一致を確認（検証メモ参照）。年齢別の原因の表（4〜10歳にペルテス病、11〜16歳に大腿骨頭すべり症）は SRC-7865 と SRC-7866 の本文で、股関節の痛みが膝に放散することと荷重できないすべり症では荷重を避けることは SRC-7867 と小児股関節疾患の総説の知見で確かめた。年齢の幅は資料により区切りが少し異なるため、好発の中心として書いた。発生頻度などの数値は書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 一般臨床医学／整形外科学（総論）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JG-008
  domain: JG
  subdomain: 末梢神経損傷の見分けと紹介判断
  assertion:
    plain_statement_ja: 外傷のあとに運動や感覚の異常がみられる場合は、どの神経の領域に異常があるかを見分けて記録し、医師の診察につなげる。見分けは、支配領域に沿った感覚の異常（しびれ・感覚の低下・痛み）、支配筋の筋力低下と萎縮、反射の変化を組み合わせて行い、健側と比べる。代表的な型として、手関節の背屈ができない下垂手は橈骨神経、母指の対立ができない猿手は正中神経、指の開閉ができない鷲手は尺骨神経、足関節の背屈ができない下垂足は腓骨神経の障害を示唆する。神経の走行に沿って叩くと末梢へ放散する痛みが出る所見（チネル徴候）は回復の経過の手がかりになる。開放創に伴う神経症状、進行する麻痺、区画の張りを伴う場合は緊急に紹介する。絞扼による慢性の経過（夜間に強まるしびれなど）も、筋の萎縮が進む前に紹介する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-1960
    source: Campbell WW. Evaluation and management of peripheral nerve injury. Clin Neurophysiol. 2008;119(9):1951-1965
    doi: 10.1016/j.clinph.2008.03.018
    pmid: '18482862'
    pmcid: null
    url: null
    source_license: ライセンス表示を確認できず（雑誌論文）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7868（Hems. Living Textbook of Hand Surgery の神経損傷の章。Seddon の分類（一過性の伝導障害・軸索の断裂・神経の断裂）による重さの見分けと、病歴と診察が評価の中心であること）、SRC-7869（末梢神経障害の臨床評価の総説。病変の分布と経過、電気生理検査を組み合わせて見分けること、絞扼性神経障害を含む局所の神経病変の扱い）、PN-001〜PN-025（末梢神経疾患の各論は既存カードを参照）
  uncertainty: 3点で一致を確認（検証メモ参照）。評価が病歴と診察（運動・感覚・反射）を中心に進むことは SRC-1960 と SRC-7868 の本文で、分布と経過で見分ける枠組みは SRC-7869 の本文で確かめた。個々の神経の代表的な型（下垂手など）は診察の一般的な知見として3点の範囲で一致する範囲に限った。損傷の程度の分類の細目と回復の時期の数値は、資料間で扱いが異なるため書いていない。各論は PN 系の既存カードを参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 一般臨床医学／整形外科学（総論）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JG-009
  domain: JG
  subdomain: 急性コンパートメント症候群の警告所見と紹介判断
  assertion:
    plain_statement_ja: 骨折や打撲のあとに、損傷に釣り合わない強い疼痛が続く場合は、急性コンパートメント症候群を疑って直ちに医師の診察につなげる。手がかりは、釣り合わない強い疼痛、区画内の筋を他動的に伸ばしたときの疼痛、張った腫脹であり、痛みがないことだけでは否定できない。脈拍の消失は遅れて現れる所見とされるため、脈が触れることをもって安心しない。疑った場合は、固定や包帯が締め付けていないかを確認し、患部を安静にして、経過を待たずに緊急に紹介する。下腿骨骨折での観察の進め方は JF-012 を参照する。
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
  uncertainty: 3点で一致を確認：第2陣 JF-012 で本文確認済みの3点（SRC-7043、SRC-7044、SRC-7045）を再利用した。手がかりとなる所見（釣り合わない疼痛、他動伸張時の疼痛、張った区画、脈拍消失は遅い所見、痛みの欠如では否定できないこと）は3点の本文で一致している。区画内圧の数値の閾値は資料間で扱いが異なるため書いていない。本カードは判別の総論とし、骨折に伴う観察の具体は JF-012 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 一般臨床医学／整形外科学（総論）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JG-010
  domain: JG
  subdomain: 脆弱性骨折と骨粗鬆症の判別
  assertion:
    plain_statement_ja: 軽微な外力（立った高さからの転倒など）で生じた骨折は脆弱性骨折として捉え、骨粗鬆症の評価につなげる。判別では、既往の脆弱性骨折（特に椎体と大腿骨近位部）の有無に加えて、年齢、親の大腿骨近位部骨折の家族歴、現在の喫煙、飲酒、ステロイド薬の使用、関節リウマチなどの骨折の危険因子を確かめる。骨折リスクの評価には FRAX のような臨床的な危険因子を組み合わせた評価法が用いられ、骨密度の測定と合わせて医師が判断する。脆弱性骨折の既往がある人では次の骨折の危険が高いため、柔道整復では骨折そのものの経過だけでなく、骨の評価と再骨折の予防につながっているかを確認して紹介する。骨粗鬆症の診断と治療は既存カードを参照する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7870
    source: UK clinical guideline for the prevention and treatment of osteoporosis（National Osteoporosis Guideline Group）. Arch Osteoporos. 2022;17(1):58
    doi: 10.1007/s11657-022-01061-5
    pmid: '35378630'
    pmcid: PMC8979902
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8979902/
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7871（Sheik Ali 2023。骨粗鬆症は無症状に進み脆弱性骨折で明らかになること、大腿骨近位部・橈骨遠位端・椎体の骨折が多いこと）、SRC-7872（Adami ら 2023 の系統的レビュー。FRAX などの骨折リスク評価法が脆弱性骨折の危険の評価に用いられること）、BD-001・BD-002・BD-003・BD-004・BD-005・BD-006（骨粗鬆症の診断・治療は既存カードを参照）、JF-011（大腿骨近位部骨折の診察）
  uncertainty: 3点で一致を確認（検証メモ参照）。FRAX に入る臨床的な危険因子の列挙（既往の脆弱性骨折、親の大腿骨近位部骨折、ステロイド使用、喫煙、飲酒、関節リウマチなど）は SRC-7870 の本文で、脆弱性骨折の部位と無症状に進む経過は SRC-7871 で、リスク評価法の位置づけは SRC-7872 で確かめた。FRAX の確率の数値や介入の閾値は国と版で異なるため書いていない。日本の骨粗鬆症の予防と治療ガイドラインの本文は本パートでは読めていないため点に数えていない（未解決事項参照）。診断・治療は BD-001〜006 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 一般臨床医学／整形外科学（総論）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## 3. 未解決事項


### パートA

1. JK-009 の主出典（SRC-7800、下書き番号）は、四国厚生支局のホームページに掲載された受領委任の協定書・取扱規程の全文で確認したが、掲載版は平成30年の様式例を含む版である。その後の改正（オンライン資格確認への対応、明細書の交付に関する改正など）で申請書・施術録まわりの細部が変わっている可能性がある。登録時に、厚生労働省が公表する現行の受領委任の取扱規程の本文で、今回使った第3章21・22、第4章25〜27 の番号と文言を再確認されたい。あわせて、SRC-7800 の正式な出典名（発出主体と版の表記）は登録時に確定されたい。
2. JK-010 の候補名（分割案）と現行法のずれ：分割案は「住所地・氏名変更等の届出」としたが、施行規則の名簿登録事項に住所はなく、訂正申請の対象外である。登録側で候補名の扱い（カード名は本書の subdomain「免許登録・名簿と届出の義務」とした）を確認されたい。
3. 施行規則の確認に用いた厚生労働省の法令データベースの本文には、令和8年6月25日公布・令和8年10月1日施行の改正（厚生労働省令第107号）の内容が反映された条文が含まれていた（第1条の3、第2条、第3条などの一部改正の注記）。本書の JK-010 の登録事項・訂正の内容はその反映後の本文で確認したが、登録時に e-Gov 法令検索の現行本文と突き合わせて、施行日前後のどちらの本文を正本とするかを確認されたい。
4. JU-006 の指定規則（SRC-5459）の指定基準は、厚生労働省の法令データベースの本文（検索結果に表示された本文を含む）で第2条の主要な号を確認した。別表第一の教育内容の細目までは確認していないため、主張は指定基準の骨格にとどめた。

### パートB

- Böhler角の正常値：SRC-7807・SRC-7808 は約25〜40度、SRC-7809 は20〜40度としており3点で一致しない。JF-017 では数値を書かず「低下が手がかり」とした。登録側で正とする値が決まれば数値の追加を検討できる。
- TLICSの点数の閾値：SRC-7806 に明記され SRC-7804 の群分けとも整合するが、3点目で同じ形を確認できなかったため JF-016 では数値を書かなかった。
- 膝蓋骨骨折・橈骨頭骨折の手術基準の転位の数値（ミリ数）、肘頭骨折の保存的固定の肢位・期間、踵骨・中足骨の固定の型：いずれも1〜2点にしか出ないか資料間で表現が異なるため主張に入れていない。本文を読める資料が増えれば追記できる。
- SRC-7811（Eldayrie ら 2018）と SRC-7820（Hatch ら 2003）は PMC 全文ではなく、出版社のページ・PDFと AAFP の本文で確認した。ライセンス表示は確認できなかったため RESTRICTED とした。
- SRC-7805・SRC-7808・SRC-7812・SRC-7814・SRC-7818 は、PMC 全文ページで題名・雑誌・年・DOI・PMID・PMCID を確認したが、著者名の全員分の転記はしていない（出典表では題名を主として記した）。登録時に書誌を補うこと。

### パートC

1. 新規出典は作成時に下書き番号（SRC-9200〜9213）を使ったが、組み立て時に最終番号（SRC-7821〜7834）へ振り直し済みで、最終ファイル内に下書き番号は残っていない。重複はない。
2. 国家試験の問題と正答は本パートでは1点も使っていません。股関節・足関節・胸鎖関節・足部の脱臼を問う問題がある回を特定し、厚生労働省の合格発表ページで採点除外・正答の訂正を確認し、回・午前午後・問題番号を照合できれば、各カードの裏づけを厚くできます。使う場合は、既提案の SRC-6208〜6216（第16・24・25・27・28・29・31・32・33回）を再利用し、新しい回は下書き番号で新規扱いにしてください。
3. 教科書（柔道整復学・理論編／実技編、標準整形外科学、骨折・脱臼）の本文は本パートでは一切点に数えていません。柔道整復の整復・固定の型（股関節脱臼の整復法、足関節脱臼の固定肢位、胸鎖関節脱臼の八字包帯など）を教科書本文で照合できれば書き足せる可能性がありますが、本文照合は書籍を持つ人による確認が必要です。
4. SRC-7823（J Orthop Case Rep 2020）と SRC-7826（Indian J Orthop 2022）、SRC-7832（Trauma Case Rep 2025）は、PMC 本文の表示範囲で著者名の全員分を確認できなかったため、出典表と provenance では題名から始める形、または確認できた範囲の著者表記にしました。登録側で PubMed の書誌により著者を確定してください。
5. SRC-7821（Phys Ther 2008）は PMC 収載の著者原稿相当で、PMC ページに CC 表示はありませんでした。RESTRICTED とし、数値と方向性だけを自作文で使う扱いにしています。

### パートD

- SRC-7837（Patel & Kinsella 2017）、SRC-7852（Braaten ら 2022）、SRC-7853（Vosoughi ら 2021）、SRC-7854（Fortier ら 2022）は、PMC 全文は読めたがライセンス表示を確定できなかったため RESTRICTED とし、表示の確定は登録側の照合に委ねる。
- SRC-7846（Rossie ら 2026、Cureus）は著者が複数名いる総説だが、本パートでは筆頭著者＋et al. 表記にとどめた。全著者名の確定は登録側の書誌照合に委ねる。
- 国家試験は本パートでは使用しなかった。JM-004・JD-007・JD-008 は分割案で「国試の問題と正答で補う見込み」とされていたが、論文3点で組めたため国試を点に加えていない。この扱いでよいかは登録側の確認事項とする。
- JS-008 の浅指屈筋・深指屈筋を分けて確かめる手順は主出典 SRC-7036（JT2 で登録済み）の本文に基づくが、登録側で同出典の該当箇所を再確認されたい。

### パートE

1. 国家試験は本パートでは1点も使っていない。JG 各カードに当たる問題（炎症性関節疾患・結晶性関節炎・小児股関節疾患・骨粗鬆症など）の回・午前午後・問題番号を、厚生労働省の公表資料（問題本文）で個別に照合できなかったためである。使う場合は、既提案 SRC-6208〜6216 の回で該当問題を照合し、採点除外・正答の訂正を確認してから corroboration に足すこと。
2. SRC-7856（越谷市消防局の資料）は、市のホームページで公表されたPDFの本文で三角巾の手順を確認した。資料の正式な題名と作成年はPDF本文で確定できなかったため、出典表では内容が分かる形で書いた。登録時に市のページで題名・年を確定されたい。
3. SRC-7868（Hems の章）はウェブ教科書（Living Textbook of Hand Surgery）の本文で確認し、DOI（10.5680/lhhs000030）は原典で確認した。PMID はない（PubMed 未収載とみられる）。ライセンス表示は原典で確認できなかったため RESTRICTED とした。
4. JG-010：骨粗鬆症の予防と治療ガイドライン（日本）の本文は読めていないため点に数えず、英国のガイドライン（SRC-7870）などを主軸にした。日本のガイドライン本文が読めるようになれば、危険因子と紹介の目安を差し替える余地がある。
5. JG-005：朝のこわばりの目安は資料により30分以上（紹介基準）と1時間超（典型像）の表記が併存する。カードでは紹介基準の30分以上で統一したが、登録側で表記の扱いを確認されたい。
6. SRC-7865・SRC-7866・SRC-7869 の著者名は、出典表では題名を主とする形で書いたものがある。登録時に PubMed の著者表記で補うこと。

## 4. 作らなかった候補

分割案の候補29件は全て作成したため、作らなかった候補と欠番はない。各パートで、3点に届かず主張に入れなかった細部と、その理由は次のとおり（詳細は各カードの uncertainty にも記録した）。


### パートA

なし。本パートの対象5件（JU-005、JU-006、JK-008、JK-009、JK-010）は、いずれも法令・通知を主出典として3点確認を要しない形で作成できた。ただし、次の内容は現行条文で裏づけられなかったため、各カードの主張に入れていない。

| 候補 | 入れなかった内容 | 確かめた資料と足りない点 |
|---|---|---|
| JU-005 | 法令上の「紹介の義務」そのもの | 柔道整復師法（SRC-5456）の全文に、医師への紹介を義務づける明文の規定は見当たらなかった。受領委任の取扱規程（SRC-7800）第3章24に「医師の診療を受けさせることが適当と判断される場合は医師の診療を受けさせること」とある範囲で書き、義務づけの枠組みとしては同意の取得と記録を中心に構成した |
| JK-010 | 住所地の変更の届出（名簿の訂正として） | 施行規則（SRC-6260）第2条の名簿の登録事項に住所は含まれず、第3条の訂正申請の対象は第2号の事項（氏名、生年月日、性別、本籍地都道府県・国籍等）に限られる。分割案の候補名の「住所地・氏名変更等の届出」のうち住所地は、現行の名簿制度では裏づけられなかった |

### パートB

なし。本パートの対象5件（JF-015〜JF-019）は、いずれも本文を全文読める論文で部位ごとに2点以上・カード全体で3点以上を組めたため、全て作成した。欠番はない。

### パートC

なし。本パートの対象4件（JL-009〜JL-012）はいずれも、本文を全文読める論文3点以上で組めたため全件作成しました。欠番はありません。

ただし、次の内容は3点に届かなかったため、各カードの主張に入れていません（各カードの uncertainty にも記録しました）。

| 候補 | 入れなかった内容 | 確かめた資料と足りない点 |
|---|---|---|
| JL-009 | 整復までの時間の数値（6時間の目安）、整復手技の細目 | 6時間の目安は SRC-7822・SRC-7823 の2点のみ。整復手技は症例ごとに方法が異なり、型として一致を確認できなかった |
| JL-010 | 果部骨折を伴う脱臼の分類・固定の細目、整復手技の細目 | 分類・固定は JF-013（取り込み済み）へ参照とした。整復の力の方向などの細目は症例報告ごとに異なった |
| JL-011 | 固定の方法（八字包帯など）の細目、若年者の骨端線損傷との区別の細目 | 論文3点（SRC-7827〜7829）で固定の細目の一致を十分に確かめられなかった |
| JL-012 | リスフラン損傷の見逃しの割合（約20％）と第1・第2中足骨間の距離の数値基準、足趾の固定期間の数値 | 見逃しの割合は SRC-7830・SRC-7831 の2点のみ、距離の基準は SRC-7831 の1点のみ、固定期間は資料間で一致した値を確認できなかった |

### パートD

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| （パートDの対象7件については）なし | 対象の7件（JM-004、JD-007、JD-008、JS-006、JS-007、JS-008、JS-009）は、いずれも本文を全文読める論文3点（JS-009 の外側側副靱帯は複合靱帯損傷の総説を加えた4点目で補完）を組めたため、全件を作成した。欠番はない。各カードで3点に届かず主張から外した細部（数値・個別テストの手順など）は、各カードの uncertainty に記録した。 |

### パートE

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| （本パートの対象8件については、作らなかった候補はない） | JB-006、JH-006、JG-005〜JG-010 の8件はいずれも、本文を読める資料（論文・ガイドライン・公的資料）で3点を組めたため全件作成した。ただし JB-006 の冠名包帯法は含めていない（第2陣 JB-005 欠番と同じ理由：巻き方は教科書本文でしか確認できない）。JG-010 で日本の骨粗鬆症ガイドライン本文は点に数えていない |

## 5. 納品前検証の記録（作成時）


### パートA

- 柔道整復師法（SRC-5456）：e-Gov 法令検索の現行本文（https://laws.e-gov.go.jp/law/345AC1000000019 ）を全文読み、第2条（定義）、第3条（免許）、第5条（名簿）、第6条（登録と免許証の交付）、第8条の2（指定登録機関）、第9条（省令への委任）、第10条（試験の実施）、第12条（受験資格）、第13条の3（指定試験機関）、第15条〜第17条（業務の禁止、外科手術等の禁止、施術の制限）、第17条の2（秘密保持）、第18条（都道府県知事の指示と医師の団体の意見）、第19条（施術所の届出）、第20条（構造設備等）、第21条（報告と検査）、第22条（使用制限等）、第24条（広告の制限）を確認した（2026-12-07）。
- 柔道整復師法施行規則（SRC-6260）：厚生労働省の法令データベースに掲載された現行本文を全文読み、第1条の3（免許の申請と添付書類）、第2条（名簿の登録事項の7項目）、第3条（名簿の訂正。30日以内）、第4条（登録の消除。死亡・失踪のときは届出義務者が30日以内）、第5条（書換え交付）、第6条（再交付）、第7条（返納。取消しのときは5日以内）、第10条（試験科目の11科目）、第13条（合格証書の交付）、第17条（届出事項の6項目）、第18条（構造設備基準の4項目）、第19条（衛生上必要な措置）を確認した（2026-12-07）。
- 柔道整復師学校養成施設指定規則（SRC-5459）：厚生労働省の法令データベースの本文で、第2条（指定基準）のうち入学・入所資格（大学に入学することができる者）、修業年限3年以上、教育内容は別表第一に定めるもの以上、学校・養成施設の長、教員、一学級の定員30人以下、実習室などの主要な号を確認した（2026-12-07）。
- 受領委任の取扱規程（SRC-7800、下書き番号）：四国厚生支局のホームページに掲載された協定書・受領委任の取扱規程の全文（PDF）を読み、協定書側と取扱規程側の双方で、第3章21（施術録の記載。他の施術録と区別して整理し、遅滞なく記載し、施術が完結した日から5年間保存すること）、第3章22（医師の同意の記載。施術録と申請書への記載）、第3章24（施術の方針。現に医師が診療中の骨折・脱臼の扱い、医師の診療を受けさせることが適当な場合）、第4章25（申請書の作成。様式、月単位、受取代理人欄の患者自筆）、第4章26（申請書の送付。取扱規程側は総括票を添えて原則として毎月10日までに保険者等へ送付）、第4章27（申請書の返戻）の番号と内容が一致することを確認した（2026-12-07）。
- 施術録の記載項目（SRC-7008）：近畿厚生局の集団指導資料に収められた「施術録の記載整備事項について（参考様式）」と指導資料の本文で、記載項目（受給資格の確認、負傷年月日・時間・原因、負傷の状況、負傷名、初検・施術終了年月日、転帰、施術回数、同意した医師の氏名と同意日、施術の内容と経過、施術明細）と、区別して整理し施術完結の日から5年間保管する扱いを確認した（2026-12-07）。
- 既存出典の再利用の確認：SRC-5456、SRC-6260、SRC-5459、SRC-6262、SRC-7008 は data/sources/sources.yaml で番号・書誌・legal_basis・source_class を照合して再利用した。療養費の支給に関する通知は既存登録の SRC-6262 があり、新規には振っていない。柔道整復師法施行令は本パートのカードの根拠として使わなかったため、出典表に入れていない。
- 既存カードとの重なりの確認：data/facts/JU.yaml（JU-001〜JU-004）と JK.yaml（JK-001〜JK-007）を読み、JU-005 は JU-001・JK-002 と、JU-006 は ME-107（data/facts/ME.yaml で実在を確認）と、JK-008 は JK-003 と、JK-009 は JK-004・JK-005 と題材が隣接するため、各カードの uncertainty に役割分担を明記した。JK-009 は施術録の記載要件の制度面のみとし、評価・記録の実務（保留中の JD-004 の題材）には触れていない。
- 形式の確認：カードは JT2 の形式に合わせ、condition は region「日本」・対象「柔道整復師の学生」、kokushi は分割案の被覆表の対応大項目（JU-005・JU-006 は必修1／総論1 業務、JK-008・JK-010 は必修4、JK-009 は必修3／総論10）と一致させ、core_curriculum は null、publication_info は created 2026-12-07・status draft・verifier・verified_at・superseded_by は null とした。JT2 の納品ファイルのカードには history の項目がないため、本パートも history は付けていない（取り込み時に登録側で付される形）。YAML のプレーンな値に「 #」を含む表記は使っていない。

### パートB

- JF-015：SRC-7801 は PMC 全文（PMC4600881）を browser.open で本文確認（リング構造、Tile・Young-Burgess分類の表、恥骨枝骨折と後方損傷、CTの位置づけ）。SRC-7802 は PMC 全文（PMC11099580）を本文確認（CC BY-NC 4.0 の表示、不安定な骨折ほど出血の危険が高いこと、骨盤バインダーの早期使用、分類と循環動態の関係）。SRC-7803 は PMC 全文（PMC3211576）を本文確認（循環動態と骨盤輪の安定性が初期評価の2大要素であること、バインダーと前方創外固定）。
- JF-016：SRC-7806 は PMC 全文（PMC4733384）を browser.open で本文確認（TLICSの3要素と点数の考え方、神経学的な安全性）。SRC-7804・SRC-7805 は PMC の検索結果に示された本文・抄録と分類の記述で確認（TLICSの群分け、TLICSとAOSpineの比較、MRIの影響）。JG-004 の実在は `data/facts/JG.yaml` で確認した（2026-12-07）。
- JF-017：SRC-7807 は PMC 全文（PMC2974888）を browser.open で本文確認（足根骨で最も多いこと、軸方向の力、両側性と合併損傷、Böhler角約25〜40度、関節内骨折へのCT）。SRC-7808 は PMC の本文抜粋で Böhler角25〜40度と関節内骨折の扱いを確認。SRC-7809 は PMC の本文で踵骨骨折と脊椎椎体骨折の合併、Jones骨折の位置を確認。SRC-7810 は PMC 全文（PMC5155254）を browser.open で本文確認（3ゾーンの分類、分水嶺の血流、足3方向のX線）。SRC-7812 は PMC の本文で Lawrence and Botte の3ゾーンと治療の考え方を確認。足趾は SRC-7820（AAFP本文）と SRC-7811（J Fam Pract 2018、出版社ページとPDFの本文）で、受傷の形・軸圧痛・バディテーピング・紹介の対象を確認。
- JF-018：SRC-7813（PMC4717300）、SRC-7814（PMC10934211）、SRC-7815（PMC12576355）はいずれも PMC の本文・抄録で、受傷機転、関節血腫と触知できる間隙、伸展機構の評価、保存療法と手術の分け方を確認。
- JF-019：SRC-7816 は PMC 全文（PMC3492613）を browser.open で本文確認（Mayo分類、真の側面像、重力に抗した伸展、テンションバンドの原理、保存的固定の記述）。SRC-7817 は PMC 全文（PMC8240031）の抄録と本文で近位尺骨骨折の範囲と合併損傷を確認。SRC-7818（PMC7285971）と SRC-7819（PMC3745684）は PMC の本文・抄録で Mason分類と型ごとの扱いを確認。
- 重複確認：本パートの全出典の PMID・DOI を `data/sources/sources.yaml` で検索し、一致はなかった（既存登録なし）。JT2 の出典表（SRC-7000〜7082）とも重ならない。SRC-6208〜6216（国試）は本パートでは使用していない。
- 数値の扱い：3点で一致しない数値（Böhler角、TLICS閾値、転位のミリ数、死亡率など）は主張に入れず、各カードの uncertainty と上記 (d) に記録した。

### パートC

- 3点確認：JL-009 は SRC-7821（Phys Ther 2008、PMC 全文。後方脱臼の肢位、坐骨神経の症例、背景総説）、SRC-7822（J Orthop Case Rep 2021、PMC 全文。前方・後方の両側脱臼の症例で肢位、後壁骨折、整復後CT、大腿骨頭壊死への早期整復の位置づけを確認）、SRC-7823（J Orthop Case Rep 2020、PMC 全文。前方脱臼の高エネルギー外傷と整復遅延と壊死の関係を確認）の3点で組んだ。
- JL-010 は SRC-7824（Cureus 2023、PMC 全文。純粋脱臼の症例と叙述的総説、緊急の徒手整復、6週間のギプス固定、整復前後の脈拍確認）、SRC-7825（Trauma Case Rep 2017、PMC 全文。開放性後内方脱臼の症例と文献レビュー、整復前後の神経・血管の診察の重要性、中間位で6週間の下腿ギプス）、SRC-7826（Indian J Orthop 2022、PMC 全文。純粋脱臼8例の症例集積、緊急整復と平均6週間の固定）の3点で組んだ。果部骨折は JF-013 を参照とし、`data/facts/JF.yaml` で JF-013 の実在を確認した。
- JL-011 は SRC-7827（World J Orthop 2016、PMC 全文。前方脱臼が多いこと、後方脱臼の縦隔合併症、CTが画像の選択になること）、SRC-7828（Orthop Rev 2014、PMC 全文。後方脱臼の縦隔の構造への近接、X線の限界とCT・MRIの位置づけ、心臓血管外科の待機を含む整復体制）、SRC-7829（J Clin Med 2024、PMC 全文。後方脱臼の緊急度と管理の選択肢の叙述的総説）の3点で組んだ。
- JL-012 は、リスフラン関節損傷を SRC-7830（Cureus 2023、PMC 全文）と SRC-7831（EFORT Open Rev 2019、PMC 全文。足底皮下出血、荷重位X線・CT、保存療法は転位のない安定した損傷に限ること）の2点、足趾の脱臼を SRC-7832（Trauma Case Rep 2025、PMC 全文。趾節間・中足趾節関節脱臼の症例集積、整復できない原因と観血的整復、整復後の安定性）、SRC-7833（Cureus 2023、PMC 全文。第1・第2中足趾節関節の背側脱臼）、SRC-7834（Cureus 2020、PMC 全文。第2〜第5中足趾節関節の背側脱臼と底側板の入り込み）の3点で組み、カード全体で3点以上の裏づけとした。
- 出典の重複照合：本パートの14件の DOI・PMID を `data/sources/sources.yaml` 全体と JT1・JT2 の出典表に対して検索し、一致はなかった（いずれも新規）。国家試験の回の出典は本パートでは使用していないため、二重登録はない。
- 書誌の確認：DOI・PMID・PMCID・ライセンス表示は、いずれも PMC の各論文ページの表示で確認した。SRC-7831 の DOI は PMC 本文の引用表記（EFORT Open Rev 2019;4:430-444. DOI: 10.1302/2058-5241.4.180076）で確認した。
- 数値の扱い：主張に数値を入れたのは JL-010 の固定期間（6週間程度）だけで、これは3点（SRC-7824・7825・7826）で一致した。JL-009 の整復までの6時間の目安、JL-012 の見逃しの割合と中足骨間の距離の基準は、3点で一致しなかったため主張に入れていない。
- 形式：JT2 の JL-004〜JL-008 の構成（assertion は対象を plain_statement_ja に含む形、condition は region「日本」・対象「柔道整復師の学生」、provenance、uncertainty、curriculum、publication_info）を踏襲した。kokushi は分割案の被覆表の対応大項目に一致させ「柔道整復師国試2022 必修 定型的損傷／柔道整復理論 各論・脱臼」とし、core_curriculum は null、publication_info は created '2026-12-07'、status draft、verifier・verified_at・superseded_by は null とした。カード YAML は担当指示に従いフェンスなしで記載した。
- 効果の主張は含めていない。問題文・選択肢の文は写していない（国試は本パートでは未使用）。

### パートD

- 書誌照合：新規出典21件（SRC-7835〜7855）の DOI・PMID・PMCID は、NCBI ID Converter と E-utilities（esummary）の応答で照合した（2026-12-07）。再利用の SRC-1981（DOI 10.1177/03635465980260021801、PMID 9548122）と SRC-7036（PMID 23766041）は `data/sources/sources.yaml` の登録値と一致することを確認した。
- 重複照合：新規21件の DOI はすべて `data/sources/sources.yaml` 全体と照合し、既存登録と重なるものはなかった。JT1・JT2 の出典表とも DOI・PMID で照合し、重複は SRC-7036 の再利用（意図したもの）だけだった。
- 参照カードの実在確認：TJ-067・TJ-068 は `data/facts/TJ.yaml` に、JS-004 は `data/facts/JS.yaml` に実在することを確認した。
- 3点の内訳：JM-004＝SRC-7835・7836・7837（＋7838）、JD-007＝SRC-7839・7840・7841、JD-008＝SRC-7842・7843・7844、JS-006＝SRC-7845・SRC-1981・SRC-7846、JS-007＝SRC-7847・7848・7849、JS-008＝SRC-7036・SRC-7850・SRC-7851、JS-009＝SRC-7852・7853・7855（外側・複合損傷は SRC-7854 で補完）。いずれも PMC で本文を読み、主張の各要素が複数資料に共通することを確かめた。教科書・ウェブ解説・辞典は点に数えていない。
- 数値の扱い：3点で一致した数値・形式だけを主張に書いた（JD-008 の NRS 0〜10 と尺度の形式、JS-009 のストレス検査を行う膝の角度 0度と30度）。一致しなかった数値（診断精度、開き具合の mm、断裂部位の cm など）は主張に入れず、各カードの uncertainty に理由を書いた。
- 題材の切り分け：JM-004 は保留中の JM-001・JM-002 と重ならないよう姿勢の観察に限定し、その旨を主張と uncertainty に明記した。JD-007 は保留中の JD-002 と重ならないよう神経の確認の手技そのものに絞った。JS-006 は妥当性を TJ-067、治療の比較を TJ-068 への参照とし、JS-009 は十字靱帯・半月板を JS-004 への参照とした。
- 形式：カードは JT2 の形式に合わせ、condition は region「日本」・対象「柔道整復師の学生」、kokushi は対応大項目と一致させ（JM-004 は運動学、JD-007・JD-008 は総論2 運動器損傷の診察、JS 4件は各論・軟部組織損傷）、core_curriculum は null、publication_info は created 2026-12-07・status draft とした。

### パートE

### 3点の内訳（各カード）

- JB-006（3点）：SRC-7073（富士市ハンドブック本文：第2陣で確認済み。たたみ三角巾、腕を吊る手順、副子の固定）、SRC-7856（越谷市消防局資料本文：前腕の被覆と腕の吊り方の手順。頂点を肘側に置く、両端を首の後ろで結ぶ、肘を留める、動揺防止の固定）、SRC-7082（日本赤十字社の応急手当の解説：第2陣で本文確認済み）。
- JH-006（3点。効果の主張は臨床研究に基づく）：SRC-7857（Cochrane 系統的レビューの要約版：運動が転倒率を下げ、バランス・機能的運動が中心）、SRC-7858（WHO 向け更新版系統的レビュー、PMC全文：同方向の結果と運動の種類別の結果）、SRC-5834（介護予防マニュアル第4版：公的な評価と運動の枠組み。sources.yaml で既存登録を確認）。
- JG-005（3点）：SRC-7859（Emery ら 2002、PMC全文：早期紹介の目安＝腫脹関節・小関節侵襲・朝のこわばり）、SRC-7860（NICE 要約、PMC全文：持続する滑膜炎の紹介と緊急紹介の条件、検査で遅らせない）、SRC-7861（Wasserman 2018、全文：典型的な分布と1時間を超える朝のこわばり、滑膜炎の腫脹）。
- JG-006（3点）：SRC-7864（痛風の総説、PMC全文：急性発作の様子、第1中足趾節関節に多い、化膿性関節炎と紛らわしい）、SRC-7863（CPPD の総説、PMC全文：高齢者の大関節、急性関節炎の様子、関節液の結晶確認が確定法）、SRC-7862（軟骨石灰化症の総説、PMC全文：急性関節炎に全身の炎症を伴うことがある）。
- JG-007（3点）：SRC-7865（BJGP 2020、PMC全文：年齢別の原因、化膿性関節炎の緊急性）、SRC-7866（Syed 2016、PMC全文：年齢で原因が異なる、発熱・荷重不能は重い病態の手がかり）、SRC-7867（AAFP 2023、全文：肥満のある思春期児の股関節痛とすべり症、ペルテス病の画像所見、夜間痛と腫瘍）。
- JG-008（3点）：SRC-1960（Campbell 2008。sources.yaml で既存登録 SRC-1960 を確認し再利用：末梢神経損傷の評価と管理）、SRC-7868（Hems の章、本文：Seddon 分類と病歴・診察中心の評価）、SRC-7869（末梢神経障害の臨床評価の総説、PMC著者原稿：分布と経過による見分け、絞扼を含む局所病変）。
- JG-009（3点）：第2陣 JF-012 で本文確認済みの SRC-7043・SRC-7044・SRC-7045 を再利用（sources.yaml で登録済みを確認）。主張は JF-012 と重ならない判別の総論に限った。
- JG-010（3点）：SRC-7870（NOGG ガイドライン、PMC全文：FRAX の危険因子の列挙と評価の進め方）、SRC-7871（骨粗鬆症の総説、PMC全文：無症状の経過と脆弱性骨折の部位）、SRC-7872（骨折リスク評価法の系統的レビュー、PMC全文：FRAX 等の位置づけ）。

### 書誌・形式の照合

- 新規出典16件の DOI・PMID・PMCID は PubMed（NCBI E-utilities の esummary 応答）と PMC の idconv で照合した（2026-12-07）。PMID・DOI は文字列で書いた。PMCID が確認できたものはカードの provenance に書いた。
- 既存出典との重複：新規16件の PMID は data/sources/sources.yaml と照合し、既存登録がないことを確認した。再利用7件（SRC-7073、SRC-7082、SRC-5834、SRC-1960、SRC-7043〜7045）は sources.yaml で番号と書誌を確かめた。
- 参照カードの実在確認：AG-004、DP-002・DP-003・DP-004、BD-001〜006、CT-002〜004、SA-023・SA-024、PN-001〜025、JF-011、JF-012、JF-014、JG-002 は data/facts/ の実物で存在を確認した。
- 形式：JT2 の形式に合わせ、condition は region「日本」・対象「柔道整復師の学生」、kokushi は「柔道整復師国試2022 …」の形で分割案の対応大項目と一致させ、core_curriculum は null、publication_info は created '2026-12-07'・status draft・verifier/verified_at/superseded_by は null とした。本パートの成果物では YAML をフェンスなしで置いた（依頼の指定）。
- 効果の主張は JH-006 のみで、系統的レビューに基づく。数値は、3点で一致した形にできないもの（転倒率の低下幅、FRAX の確率、朝のこわばりの厳密な閾値など）は主張に入れていない。

### 組み立て時の機械チェック（最終ファイルで実施）

- YAML パース成功。スキーマ（schema/fact.schema.json）照合エラー0件。カード29件の ID に重複はない。
- 出典表87行（再利用14件・新規73件）とカード側の参照（provenance の source_ref と corroboration 内の SRC 番号）は双方向で一致し、出典表にあって使われていない出典、カード側にあって出典表にない出典はともになかった。「使うカード」欄はカード側の実使用から再計算した値と一致する。
- condition.region は全29件「日本」、対象は全件「柔道整復師の学生」、core_curriculum は全件 null、kokushi は全件「柔道整復師国試2022 …」の形で、分割案の対応する大項目と一致させた。
- 下書き番号（SRC-90xx〜94xx）は最終番号（SRC-7800〜7872）への振り直しを §1〜§5 の全てに適用し、最終ファイルに下書き番号は残っていない。未使用の番号は SRC-7873〜7899 で、冒頭に明記した。
- 出典の重複確認：新規出典73件は、data/sources/sources.yaml と第1陣・第2陣の出典表を DOI・PMID で照合し、既存登録と重なるものは再利用に回した（再利用14件）。回内の DOI 重複もない。

## 6. 納品前検証の記録（独立検証）

作成と分離して、最終ファイル自体を検証した（2026-12-07）。詳細は検証担当の記録による。検証は法令系と論文約15件・再利用14件を直接照合した範囲で行い、新規73件すべての原典照合はしていない。

- カード本体と出典表の実質に関わる重大な食い違いはなかった。作成29件は分割案の候補29件と一致し欠番はなく、出典表87行とカードの相互照合は双方向で過不足がなく、未使用範囲（7873〜7899）の記述も正しかった。保留23件との ID・題材の重複はなかった。スキーマエラー0件、region は全件「日本」、対象は全件「柔道整復師の学生」だった。
- 法令系は全て原文で確認し一致した。JK-010 は施行規則第2条の登録事項7項目に住所がなく、訂正対象は氏名・生年月日・性別・本籍地都道府県のみで、令和8年改正（厚労省令第107号、令和8年10月1日施行）は検証時点で施行済みのため、施行後の現行本文が正本として使える。JU-005 は法全文を通読して紹介義務の明文がないことを確認し、枠組みを限定した判断は原文と整合した。JK-009 も取扱規程の条項と一致した。
- 3点確認と数値は妥当だった：Böhler 角・TLICS の閾値・転位量・整復までの時間（6時間）は主張に入っておらず（6時間は uncertainty のみ）、JG-010 で日本の骨粗鬆症ガイドラインを点に数えない扱いも妥当だった。JB-006 は三角巾に限定され、冠名包帯法を含んでいない。
- 修正として次を反映した：§3〜§5 の散文に残っていた下書き番号（SRC-92xx・93xx）5か所を、振り直しの対応（下書き 9200〜9213→最終 7821〜7834、9300〜9320→7835〜7855）で最終番号に書き換えた（§3 の申し送り文は振り直し済みの記録に改めた）。SRC-7827（JL-011 主出典）のライセンス表示を原論文の Open-Access 欄どおり CC BY-NC 4.0 に改めた（区分 RESTRICTED は不変）。SRC-7805 の書誌を著者・巻号・頁つきに補い、題名のみだった出典6件（SRC-7805・7808・7818・7823・7826・7832）の著者を原典で確定して記入した。
- 未解決として残すもの：SRC-7808・7852・7853・7854 のライセンス表示文の登録時再確認、SRC-7812・7814 の著者（未確定のまま）。

