# 視能訓練 第2陣（VT2）

分割案 `proposals/new_professions/BATCH2_PROPOSAL2_20261206.md` 第4部と依頼文 `docs/tasks/round_VT2_request.md` に基づく、視能訓練の事実カード第2陣です。対象の接頭辞は VO・VF・VN・VB・VG・VW・VT・LW です。

- 作成したカードは 24 件です（VO 2、VF 2、VN 4、VB 4、VG 5、VW 3、VT 2、LW 2）。受け入れ仕様の目標件数（10〜28件）の範囲内です。
- 作らなかった候補は VT-007（視能訓練の効果判定と終了の判断）と VT-009（家庭訓練の指導）で、いずれも本文を読める資料で3点を組めなかったため、番号は欠番にしました。理由は §4 にあります。
- 出典は新規 61 件、既存の再利用 9 件です。新規の出典番号は SRC-7300〜7399 の範囲で、7304〜7319、7339〜7349、7377〜7379、7388、7392〜7399 は未使用です。
- 3点の組み立ては、教科書の本文ではなく、本文を全文読めた論文・ガイドライン・公的資料と、視能訓練士国家試験の問題と正答（第56回、既存登録 SRC-6574。VB-006・VB-007 の裏づけに使用）で組みました。本文を読めない教科書は点に数えず、頁も書いていません。
- 依頼文の指定事項の結果：VN-006 は緑内障診療ガイドライン第5版（SRC-1266）の視野の項を主出典にしました。VT-006（弱視のデジタル治療）は、PMDA の承認情報データベースの直接照合が作成側の手段では完了できず、公開情報の範囲では国内で承認された弱視のデジタル治療製品は確認できなかったため、その旨をカードの uncertainty と §3 に明記しました（GOV_JP として使える承認情報そのものは得られていません）。
- 再利用の SRC-6508（Bicas 2014）は、VT1 の取り込み時点で著者・年・DOI・PMID が未確認でしたが、今回 NCBI の書誌で同定できたため、§1 の表には同定後の書誌を書き、出典マスターの補完を §3 で申し送ります。

## 1. 出典表

### 再利用（既存の登録）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-1266 | Kiuchi Y, Inoue T, Shoji N, Nakamura M, Tanito M; Glaucoma Guideline Preparation Committee, Japan Glaucoma Society. The Japan Glaucoma Society guidelines for glaucoma 5th edition. Jpn J Ophthalmol. 2023;67(2):189-254 | 10.1007/s10384-022-00970-9 | 36780040 | 日本緑内障学会ガイドライン英語版（CC表示なし） | B | RESTRICTED | VN-006 |
| SRC-1301 | Cruz OA, Repka MX, Hercinovic A, Cotter SA, Lambert SR, Hutchinson AK, Sprunger DT, Morse CL, Wallace DK; American Academy of Ophthalmology Preferred Practice Pattern Pediatric Ophthalmology/Strabismus Panel. Amblyopia Preferred Practice Pattern. Ophthalmology. 2023;130(3):P136-P178 | 10.1016/j.ophtha.2022.11.003 | 36526450 | CC表示なし | B | RESTRICTED | VW-006 |
| SRC-1304 | Sprunger DT, et al.; American Academy of Ophthalmology Preferred Practice Pattern Pediatric Ophthalmology/Strabismus Panel. Esotropia and Exotropia Preferred Practice Pattern®. Ophthalmology. 2023;130(3):P179-P221 | 10.1016/j.ophtha.2022.11.002 | 36526451 | CC 表示なし | B | RESTRICTED | VB-006 |
| SRC-3864 | 厚生労働省. 障害福祉サービスの内容（厚生労働省ウェブサイト） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | LW-005 |
| SRC-5453 | 視能訓練士法（昭和46年法律第64号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | VO-006 |
| SRC-6104 | 厚生労働省 チーム医療の推進に関する検討会. チーム医療の推進について（平成22年3月19日取りまとめ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | VO-006 |
| SRC-6508 | Bicas HE. A new unity for angular measurements in strabismus. Arq Bras Oftalmol. 2014;77(5):275-279 | 10.5935/0004-2749.20140070 | 25494370 | Arquivos Brasileiros de Oftalmologia（SciELO 収載。VT1 登録時は著者・年・DOI 未確認だったが、今回 NCBI の書誌で同定した。登録側での出典マスターの補完を (d) に申し送る） | B | RESTRICTED | VF-005 |
| SRC-6571 | 日本ロービジョン学会. ロービジョン関連用語ガイドライン（2016年3月改訂版、学会サイトで公開） | null | null | 日本ロービジョン学会の公表資料（CC 表示なし） | B | RESTRICTED | LW-005 |
| SRC-6574 | 厚生労働省. 第56回視能訓練士国家試験問題および正答（令和8年2月19日実施） | null | null | 厚生労働省ウェブサイト（政府標準利用規約） | B | GOV_JP | VB-006、VB-007 |

### 新規

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-7300 | アデノウイルス結膜炎院内感染対策委員会. アデノウイルス結膜炎院内感染対策ガイドライン. 日本眼科学会雑誌. 2009;113(1):25-46 | 19227929 | null | 日本眼科学会雑誌（CC 表示なし。日本眼科学会のサイトで全文 PDF を公開） | B | RESTRICTED | VO-005 |
| SRC-7301 | 厚生労働省医政局総務課医療安全推進室. 医療安全対策のための医療法施行規則一部改正について（平成14年8月30日） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | VO-005 |
| SRC-7302 | 文部科学省. 2. 特別支援教育の現状（文部科学省ウェブサイト） | null | null | 政府標準利用規約（文部科学省ホームページ） | B | GOV_JP | LW-006 |
| SRC-7303 | 文部科学省 中央教育審議会. 今後の特別支援教育の在り方について（最終報告）「2. 特別支援教育のセンター的機能について」 | null | null | 政府公表資料（文部科学省ホームページ、CC 表示なし） | B | GOV_JP | LW-006 |
| SRC-7320 | Irsch K. Optical Issues in Measuring Strabismus. Middle East Afr J Ophthalmol. 2015;22(3):265-270 | 10.4103/0974-9233.159691 | 26180462 | CC BY-NC-SA 3.0（Middle East African Journal of Ophthalmology、PMC4502167） | B | RESTRICTED | VF-005 |
| SRC-7321 | Zou L, Liu H, Wang S, Tian T, Fang C, Luo G, Liu R. Effective prism diopter for strabismus measurement: Conversion from anterior Prentice position to posterior parallel position and from glass prism to acrylic prism. Indian J Ophthalmol. 2025;73(2):297-302 | 10.4103/IJO.IJO_1113_24 | 39446811 | CC BY-NC-SA 4.0（Indian Journal of Ophthalmology、PMC11991568） | B | RESTRICTED | VF-005 |
| SRC-7322 | Madrolu VSK, Male SR, Bhardwaj R, Theagarayan B. Influence of prismatic effect due to decentration of optical center in ophthalmic lens. Health Sci Rep. 2023;6(8):e1472 | 10.1002/hsr2.1472 | 37538961 | CC BY-NC-ND 4.0（Health Science Reports、PMC10394263） | B | RESTRICTED | VF-005 |
| SRC-7323 | Luo X, Kymes SM, Gordon MO, Bassnett S. Lens fluorescence and accommodative amplitude in pre-presbyopic and presbyopic subjects. Exp Eye Res. 2007;84(5):1013-1017 | 10.1016/j.exer.2007.01.012 | 17359974 | Experimental Eye Research（Elsevier、CC表示なし。PMC2682368 に著者原稿を収載） | B | RESTRICTED | VF-006 |
| SRC-7324 | Kaufman PL, Lütjen Drecoll E, Croft MA. Presbyopia and Glaucoma: Two Diseases, One Pathophysiology? The 2017 Friedenwald Lecture. Invest Ophthalmol Vis Sci. 2019;60(5):1801-1812 | 10.1167/iovs.19-26899 | 31038661 | CC BY-NC-ND 4.0（Investigative Ophthalmology & Visual Science、PMC6540935） | B | RESTRICTED | VF-006 |
| SRC-7325 | Chrysanthopoulos A, Pateras E, Plakitsi A. Assessment and Clinical Classification of Accommodative Dysfunctions in Non-presbyopic Patients: A Narrative Clinical Review. Cureus. 2026;18(3):e105684 | 10.7759/cureus.105684 | 42028498 | CC BY 4.0（Cureus、PMC13102466） | B | OPEN | VF-006 |
| SRC-7326 | Vandersnickt MF, van Eijgen J, Lemmens S, Stalmans I, Pinto LA, Vandewalle EM. Visual field patterns in glaucoma: A systematic review. Saudi J Ophthalmol. 2024;38(4):306-315 | 10.4103/sjopt.sjopt_143_24 | 39943959 | Saudi Journal of Ophthalmology（PMC11811403 に全文収載、CC表示は未確認のため RESTRICTED として扱う） | B | RESTRICTED | VN-006 |
| SRC-7327 | Patel SC, Smith SM, Kessler AT, Bhatt AA. Imaging of the Primary Visual Pathway based on Visual Deficits. J Clin Imaging Sci. 2021;11:19 | 10.25259/JCIS_12_2021 | 33880244 | CC BY-NC-SA 4.0（Journal of Clinical Imaging Science、PMC8053434） | B | RESTRICTED | VN-006 |
| SRC-7328 | Glisson CC. Visual Loss Due to Optic Chiasm and Retrochiasmal Visual Pathway Lesions. Continuum (Minneap Minn). 2014;20(4):907-921 | 10.1212/01.CON.0000453312.37143.d2 | 25099100 | © 2014 American Academy of Neurology（PMC10564022 に著者原稿を収載） | B | RESTRICTED | VN-006 |
| SRC-7329 | Jorge J, Queirós A, Almeida JB, Parafita MA. Retinoscopy/autorefraction: which is the best starting point for a noncycloplegic refraction? Optom Vis Sci. 2005;82(1):64-68 | null | 15630406 | Optometry and Vision Science（American Academy of Optometry、CC表示なし） | B | RESTRICTED | VN-007 |
| SRC-7330 | Prabakaran S, Dirani M, Chia A, Gazzard G, Fan Q, Leo SW, Ling Y, Au Eong KG, et al. Cycloplegic refraction in preschool children: comparisons between the hand-held autorefractor, table-mounted autorefractor and retinoscopy. Ophthalmic Physiol Opt. 2009;29(4):422-426 | 10.1111/j.1475-1313.2008.00616.x | 19523087 | Ophthalmic and Physiological Optics（College of Optometrists、CC表示なし） | B | RESTRICTED | VN-007 |
| SRC-7331 | Cordero I. Understanding and looking after a retinoscope and trial lens set. Community Eye Health. 2017;30(98):40-41 | 10.56920/cehj.388 | 29070929 | CC BY-NC（Community Eye Health Journal） | B | RESTRICTED | VN-007 |
| SRC-7332 | Pelli DG, Robson JG, Wilkins AJ. The design of a new letter chart for measuring contrast sensitivity. Clin Vis Sci. 1988;2(3):187-199 | null | null | © 1988 Pergamon Press（Clinical Vision Science） | B | RESTRICTED | VN-008 |
| SRC-7333 | Thayaparan K, Crossland MD, Rubin GS. Clinical assessment of two new contrast sensitivity charts. Br J Ophthalmol. 2007;91(6):749-752 | 10.1136/bjo.2006.109280 | 17166891 | British Journal of Ophthalmology（CC表示なし。PMC1955579 に収載） | B | RESTRICTED | VN-008 |
| SRC-7334 | Williamson TH, Strong NP, Sparrow J, Aggarwal RK, Harrad R. Contrast sensitivity and glare in cataract using the Pelli-Robson chart. Br J Ophthalmol. 1992;76(12):719-722 | 10.1136/bjo.76.12.719 | 1486072 | British Journal of Ophthalmology（CC表示なし。PMC504390 に収載） | B | RESTRICTED | VN-008 |
| SRC-7335 | Pelli DG, Bex P. Measuring contrast sensitivity. Vision Res. 2013;90:10-14 | 10.1016/j.visres.2013.04.015 | 23643905 | Vision Research（Elsevier、CC表示なし。PMC3744596 に著者原稿を収載） | B | RESTRICTED | VN-008 |
| SRC-7336 | Bruce BB, Newman NJ. Functional visual loss. Neurol Clin. 2010;28(3):789-802 | 10.1016/j.ncl.2010.03.012 | 20638000 | Neurologic Clinics（Elsevier、CC表示なし。PMC2907364 に著者原稿を収載） | B | RESTRICTED | VN-009 |
| SRC-7337 | Ramsay N, McKee J, Al-Ani G, Stone J. How do I manage functional visual loss. Eye (Lond). 2024;38(12):2257-2266 | 10.1038/s41433-024-03126-w | 38778139 | Eye（Springer Nature、PMC11306732 に全文収載、CC表示は未確認のため RESTRICTED として扱う） | B | RESTRICTED | VN-009 |
| SRC-7338 | Kini A, Thandampallayam Ajjeya M, Sudhakar P. Nonorganic Vision Loss. Eur Ophthalmic Rev. 2020;14(1):26-31 | 10.17925/EOR.2020.14.1.26 | null | European Ophthalmic Review（touchOPHTHALMOLOGY、CC表示は未確認のため RESTRICTED として扱う） | B | RESTRICTED | VN-009 |
| SRC-7350 | Read SA. Stereo vision and strabismus. Eye (Lond). 2015;29(2):214-224 | 10.1038/eye.2014.279 | 25475234 | © 2015 Royal College of Ophthalmologists（PMC に著者原稿 PMC4330289 を収載） | B | RESTRICTED | VB-005 |
| SRC-7351 | Nabie R, Andalib D, Khojasteh H, Aslanzadeh S. Comparison of the Effect of Different Types of Experimental Anisometropia on Stereopsis Measured with Titmus, Randot and TNO Stereotests. J Ophthalmic Vis Res. 2019;14(1):48-51 | 10.4103/jovr.jovr_189_17 | 30820287 | CC BY-NC-SA 4.0（Journal of Ophthalmic and Vision Research） | B | RESTRICTED | VB-005 |
| SRC-7352 | Neupane S, Skerswetat J, Bex PJ. Comparison of Foraging Interactive D-prime and Angular Indication Measurement Stereo with different methods to assess stereopsis. PLoS One. 2024;19(6):e0305036 | 10.1371/journal.pone.0305036 | 38848392 | CC BY 4.0 | B | OPEN | VB-005 |
| SRC-7353 | Tengtrisorn S, Tungsattayathitthan A, Na Phatthalung S, Singha P, Rattanalert N, Bhurachokviwat S, Chouyjan S. The reliability of the angle of deviation measurement from the Photo-Hirschberg tests and Krimsky tests. PLoS One. 2021;16(12):e0258744 | 10.1371/journal.pone.0258744 | 34851974 | CC BY 4.0 | B | OPEN | VB-006 |
| SRC-7354 | Kumar R, Passi N, Mishra S, Prajapat M. Synoptophore in binocular vision anomalies: A short review. J Clin Ophthalmol Res. 2025;13(2):214-219 | 10.4103/jcor.jcor_211_24 | null | CC BY-NC-SA 4.0（Crossref の license 表示） | B | RESTRICTED | VB-007 |
| SRC-7355 | Pateras E, Tzamouranis D. Technique for Measuring Strabismus with Synoptophore – Review. Asian J Res Rep Ophthalmol. 2020;3(2):6-12 | null | null | Asian Journal of Research and Reports in Ophthalmology（CC 表示なし） | B | RESTRICTED | VB-007 |
| SRC-7356 | Morya AK, Solanki K, Bhandari S, Naidu A. Binocular Functions. In: Binocular Vision. IntechOpen. 2019（書籍の章） | 10.5772/intechopen.84162 | null | © 2019 The Author(s). Licensee IntechOpen（CC BY） | B | OPEN | VB-007 |
| SRC-7357 | Yoo HS, Park E, Rhiu S, Chang HJ, Kim K, Yoo J, Heo JH, Nam HS. A computerized red glass test for quantifying diplopia. BMC Ophthalmol. 2017;17:71 | 10.1186/s12886-017-0465-8 | 28514951 | CC BY 4.0 | B | OPEN | VB-008 |
| SRC-7358 | Iliescu DA, Timaru CM, Alexe N, Gosav E, De Simone A, Batras M, Stefan C. Management of diplopia. Rom J Ophthalmol. 2017;61(3):166-170 | 10.22336/rjo.2017.31 | 29450393 | Romanian Journal of Ophthalmology（CC 表示なし） | B | RESTRICTED | VB-008 |
| SRC-7359 | Martin R. Cornea and anterior eye assessment with slit lamp biomicroscopy, specular microscopy, confocal microscopy, and ultrasound biomicroscopy. Indian J Ophthalmol. 2018;66(2):195-201 | 10.4103/ijo.IJO_649_17 | 29380757 | CC BY-NC-SA 3.0（Indian Journal of Ophthalmology） | B | RESTRICTED | VG-006 |
| SRC-7360 | Meyer PAR. Living histopathology - interrogation of ocular tissues by light: a celebration of the slit-lamp and a repertoire of clinical techniques. Eye (Lond). 2025;39(4):688-699 | 10.1038/s41433-024-03139-5 | 39414939 | CC BY 4.0 | B | OPEN | VG-006 |
| SRC-7361 | Jiménez-Villar A, Matteson A, Huang D, Redd TK, Kim D, Chen S. Stereo slit-scanning tomography of the anterior segment of the human eye. Sci Rep. 2024;14:27454 | 10.1038/s41598-024-78101-2 | 39523379 | CC BY-NC-ND 4.0（Scientific Reports） | B | RESTRICTED | VG-006 |
| SRC-7362 | Kadakia A, Zhang J, Yao X, Zhou Q, Heiferman MJ. Ultrasound in ocular oncology: Technical advances, clinical applications, and limitations. Exp Biol Med. 2023;248(5):371-379 | 10.1177/15353702231169539 | 37212384 | © 2023 Society for Experimental Biology and Medicine（CC 表示なし） | B | RESTRICTED | VG-007 |
| SRC-7363 | Raharja A, Gooch J, Diafas A, Zambarakji H, Kirkpatrick B. Practical applications of ultrasound B-scan in vitreoretinal conditions: A narrative review. Eur J Ophthalmol. 2026;36(6):1540-1552 | 10.1177/11206721261452073 | 42153938 | CC BY 4.0 | B | OPEN | VG-007 |
| SRC-7364 | Rabinowitz MP, Carrasco JR. Update on advanced imaging options for thyroid-associated orbitopathy. Saudi J Ophthalmol. 2012;26(4):385-392 | 10.1016/j.sjopt.2012.07.006 | 23961023 | CC BY-NC-ND 3.0（Saudi Journal of Ophthalmology） | B | RESTRICTED | VG-007 |
| SRC-7365 | Martin R. Cornea and anterior eye assessment with placido-disc keratoscopy, slit scanning evaluation topography and scheimpflug imaging tomography. Indian J Ophthalmol. 2018;66(3):360-366 | 10.4103/ijo.IJO_850_17 | 29480244 | CC BY-NC-SA 3.0（Indian Journal of Ophthalmology） | B | RESTRICTED | VG-008 |
| SRC-7366 | Cavas-Martínez F, De la Cruz Sánchez E, Nieto Martínez J, Fernández Cañavate FJ, Fernández-Pacheco DG. Corneal topography in keratoconus: state of the art. Eye Vis (Lond). 2016;3:5 | 10.1186/s40662-016-0036-8 | 26904709 | CC BY 4.0（Eye and Vision） | B | OPEN | VG-008 |
| SRC-7367 | Zhang X, Munir SZ, Karim SSA, Munir WM. A review of imaging modalities for detecting early keratoconus. Eye (Lond). 2021;35(1):173-187 | 10.1038/s41433-020-1039-1 | 32678352 | © The Author(s), under exclusive licence to The Royal College of Ophthalmologists（CC 表示なし。PMC に PMC7853137 を収載） | B | RESTRICTED | VG-008 |
| SRC-7368 | Kamiya K, Ayatsuka Y, Kato Y, Shoji N, Mori Y, Miyata K. Diagnosability of Keratoconus Using Deep Learning With Placido Disk-Based Corneal Topography. Front Med (Lausanne). 2021;8:724902 | 10.3389/fmed.2021.724902 | 34671618 | CC BY 4.0（Frontiers in Medicine） | B | OPEN | VG-008 |
| SRC-7369 | Behboudi H, Pourhabibi A, Heidarzade A, Haghbin A. Slow versus Rapid Fluorescein Injection in Angiographic Studies for Retinal Vascular Disorders. J Ophthalmic Vis Res. 2009;4(4):228-231 | null | 23198078 | Journal of Ophthalmic and Vision Research（CC 表示は PMC 本文で確認できず） | B | RESTRICTED | VG-009 |
| SRC-7370 | Marziali E, Testi I, MacPhee B, Ibanez P, Allen M, Dahlmann-Noor A, Thomas D. A prospective evaluation of adverse events occurring in children undergoing fundus fluorescein and indocyanine green angiography. Eye (Lond). 2022;36(9):1837-1839 | 10.1038/s41433-022-01951-5 | 35094031 | © The Author(s), under exclusive licence to The Royal College of Ophthalmologists 2022 | B | RESTRICTED | VG-009 |
| SRC-7371 | Littlewood R, Mollan SP, Pepper IM, Hickman SJ. The Utility of Fundus Fluorescein Angiography in Neuro-Ophthalmology. Neuroophthalmology. 2019;43(4):217-234 | 10.1080/01658107.2019.1604764 | 31528186 | Neuro-Ophthalmology（Taylor & Francis、CC 表示なし） | B | RESTRICTED | VG-009 |
| SRC-7372 | Witkin AJ, Salz DA. Imaging in Diabetic Retinopathy. Middle East Afr J Ophthalmol. 2015;22(2):145-157 | 10.4103/0974-9233.151887 | 25949070 | Middle East African Journal of Ophthalmology（CC 表示は PMC 本文で確認できず） | B | RESTRICTED | VG-009 |
| SRC-7373 | Anvari P, Ashrafkhorasani M, Habibi A, Ghasemi Falavarjani K. Artifacts in Optical Coherence Tomography Angiography. J Ophthalmic Vis Res. 2021;16(2):271-286 | 10.18502/jovr.v16i2.9091 | 34055264 | CC BY-NC-SA 4.0（Journal of Ophthalmic and Vision Research） | B | RESTRICTED | VG-010 |
| SRC-7374 | Chalam KV, Sambhav K. Optical Coherence Tomography Angiography in Retinal Diseases. J Ophthalmic Vis Res. 2016;11(1):84-92 | 10.4103/2008-322X.180709 | 27195091 | CC BY-NC-SA 3.0（Journal of Ophthalmic and Vision Research） | B | RESTRICTED | VG-010 |
| SRC-7375 | Borrelli E, Sadda SR, Uji A, Querques G. Pearls and Pitfalls of Optical Coherence Tomography Angiography Imaging: A Review. Ophthalmol Ther. 2019;8(2):215-226 | 10.1007/s40123-019-0178-6 | 30868418 | CC BY-NC 4.0（Ophthalmology and Therapy） | B | RESTRICTED | VG-010 |
| SRC-7376 | McGee S. Evidence-Based Physical Diagnosis. Elsevier. Chapter 59: Nerves of the Eye Muscles (III, IV, and VI): Approach to Diplopia（章の本文を Internet Archive の全文で確認。© 2017 Elsevier） | null | null | 書籍（CC 表示なし） | B | RESTRICTED | VB-008 |
| SRC-7380 | Morad Y, Werker E, Nemet P. Visual acuity tests using chart, line, and single optotype in healthy and amblyopic children. J AAPOS. 1999;3(2):94-97 | 10.1016/s1091-8531(99)70077-7 | 10221802 | Journal of AAPOS（Elsevier、CC表示なし） | B | RESTRICTED | VW-005 |
| SRC-7381 | Sen S, Singh P, Saxena R. Management of amblyopia in pediatric patients: Current insights. Eye (Lond). 2022;36(1):44-56 | 10.1038/s41433-021-01669-w | 34234293 | © The Author(s), under exclusive licence to The Royal College of Ophthalmologists 2021 | B | RESTRICTED | VW-005、VW-006、VW-007 |
| SRC-7382 | Hess RF, Dakin SC, Tewfik M, Brown B. Contour interaction in amblyopia: scale selection. Vision Res. 2001;41(17):2285-2296 | 10.1016/S0042-6989(01)00099-2 | 11448720 | Vision Research（Elsevier、CC表示なし） | B | RESTRICTED | VW-005 |
| SRC-7383 | Pediatric Eye Disease Investigator Group. Treatment of Anisometropic Amblyopia in Children with Refractive Correction. Ophthalmology. 2006;113(6):895-903 | 10.1016/j.ophtha.2006.01.068 | 16751032 | Ophthalmology（Elsevier、CC表示なし。PMC に著者原稿 PMC1790727 を収載） | B | RESTRICTED | VW-006 |
| SRC-7384 | Joo HJ, et al. Clinical usefulness of the teller acuity cards test in preliterate children and its correlation with optotype test: A retrospective study. PLoS One. 2020;15(6):e0235290 | 10.1371/journal.pone.0235290 | 32598392 | CC BY 4.0（PLoS One） | B | OPEN | VW-007 |
| SRC-7385 | Huurneman B, Boonstra FN. Assessment of near visual acuity in 0-13 year olds with normal and low vision: a systematic review. BMC Ophthalmol. 2016;16:215 | 10.1186/s12886-016-0386-y | 27931205 | CC BY 4.0（BMC Ophthalmology） | B | OPEN | VW-007 |
| SRC-7386 | Xiao S, Angjeli E, Wu HC, Gaier ED, Gomez S, Travers DA, Binenbaum G, Langer R, Hunter DG, Repka MX; Luminopia Pivotal Trial Group. Randomized Controlled Trial of a Dichoptic Digital Therapeutic for Amblyopia. Ophthalmology. 2022;129(1):77-85 | 10.1016/j.ophtha.2021.09.001 | 34534556 | Ophthalmology（Elsevier、CC表示なし） | B | RESTRICTED | VT-006 |
| SRC-7387 | Wygnanski-Jaffe T, Kushner BJ, Moshkovitz A, Belkin M, Yehezkel O; CureSight Pivotal Trial Group. An Eye-Tracking-Based Dichoptic Home Treatment for Amblyopia: A Multicenter Randomized Clinical Trial. Ophthalmology. 2023;130(3):274-285 | 10.1016/j.ophtha.2022.10.020 | 36306974 | Ophthalmology（Elsevier、CC表示なし） | B | RESTRICTED | VT-006 |
| SRC-7389 | Convergence Insufficiency Treatment Trial Study Group. Randomized clinical trial of treatments for symptomatic convergence insufficiency in children. Arch Ophthalmol. 2008;126(10):1336-1349 | 10.1001/archopht.126.10.1336 | 18852411 | Archives of Ophthalmology（CC表示なし。PMC に著者原稿 PMC2779032 を収載） | B | RESTRICTED | VT-008 |
| SRC-7390 | CITT-ART Investigator Group. Treatment of Symptomatic Convergence Insufficiency in Children Enrolled in the Convergence Insufficiency Treatment Trial-Attention & Reading Trial: A Randomized Clinical Trial. Optom Vis Sci. 2019;96(11):825-835 | 10.1097/OPX.0000000000001443 | 31651593 | Optometry and Vision Science（Wolters Kluwer、CC表示なし。PMC に PMC6855327 を収載） | B | RESTRICTED | VT-008 |
| SRC-7391 | Scheiman M, Cotter S, Kulp MT, Mitchell GL, Cooper J, Gallaway M, Hopkins KB, Bartuccio M, Chung I; Convergence Insufficiency Treatment Trial Study Group. Treatment of accommodative dysfunction in children: results from a randomized clinical trial. Optom Vis Sci. 2011;88(11):1343-1352 | 10.1097/OPX.0b013e31822f4d7c | 21873922 | Optometry and Vision Science（Wolters Kluwer、CC表示なし。PMC に著者原稿 PMC3204163 を収載） | B | RESTRICTED | VT-008 |

## 2. カード

```yaml
- id: VO-005
  domain: VO
  subdomain: 眼科診療における感染対策と医療安全
  assertion:
    plain_statement_ja: 眼科の検査・診療では、患者の眼に触れるため、医療従事者の手指や検査器具を介した接触感染が起こりやすい。とくにアデノウイルスによる流行性角結膜炎は感染力が強く、院内感染が広がると診療機能が麻痺することもあるため、眼科のリスクマネージメントの重要課題とされる。日常の対策の土台は手指衛生の徹底と、器具の正しい滅菌・消毒である。点眼瓶が汚染されると長期間にわたり感染源になるため、睫毛などに触れない点眼方法を徹底し、検査用の点眼薬は毎日新しいものに交換する。アデノウイルス結膜炎が疑われる患者への対応では、診察後の手洗いを必ず行い、眼圧計のチップや点眼瓶など涙液に触れるものは患者ごとの使い捨てとし、使い捨てにできない器具は適切な消毒（滅菌あるいは高水準消毒）をしてから次の患者に使う。疑いのある患者は専用の診察台で診察し、待合の空間も可能な範囲で分ける。院内で感染が確認された場合は、確定診断を行って感染者数を把握し、感染制御部門へ連絡して、眼科だけで対応せず院内の感染対策の枠組みで病院全体の対策を講じる。医療安全の体制としては、病院や有床診療所の管理者は、安全管理のための指針の整備、委員会の開催、職員研修の実施、事故報告など安全確保を目的とした改善のための方策を講じる体制を確保することとされている。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 感染対策は結膜炎の患者にだけ注意すればよいと思われがちだが、感染は潜伏期の患者や汚染された器具・点眼瓶からも広がるため、日常の標準的な対策の積み重ねが土台になる。
  provenance:
    source_ref: SRC-7300
    source: アデノウイルス結膜炎院内感染対策委員会. アデノウイルス結膜炎院内感染対策ガイドライン. 日本眼科学会雑誌. 2009;113(1):25-46
    doi: null
    pmid: '19227929'
    pmcid: null
    url: https://www.nichigan.or.jp/Portals/0/resources/member/guideline/adenovirus01.pdf
    source_license: 日本眼科学会雑誌（CC 表示なし。日本眼科学会のサイトで全文 PDF を公開）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7301（厚生労働省「医療安全対策のための医療法施行規則一部改正について」。病院・有床診療所の管理者に、安全管理のための指針の整備、委員会の開催、職員研修の実施、事故報告等の改善のための方策を義務づけた改正の内容）
  uncertainty: 出典内の位置：ガイドライン第1章「感染防止と発症時の対策」（日本眼科学会サイトの PDF 本文で、入院患者・外来患者・感染対策委員会の各節を読んだ。2026-12-07）。本カードで使ったのは第1章の範囲で、器具ごとの消毒方法の細目（薬剤の種類・濃度・浸漬時間など）は第2章以降の担当範囲として本カードでは書かなかった。なお、ウイルス性結膜炎診療ガイドラインは2025年版が刊行されており（日本眼科学会雑誌 2025;129）、院内感染対策の記述はそちらで更新されている可能性があるため、本カードの消毒の進め方は2009年版ガイドラインに基づくものとして扱う。医療安全の体制の部分は、平成14年の省令改正を説明する厚生労働省の公表資料に基づき、体制の骨格までに限った。
  curriculum:
    kokushi: 視能訓練士国試R9 IV 視能訓練士の役割と義務
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VO-006
  domain: VO
  subdomain: 視能訓練士の記録と情報提供
  assertion:
    plain_statement_ja: 視能訓練士の業務は、医師の指示の下に行われるものであり（視能訓練士法第2条・第17条）、視能訓練士は、その業務を行うに当たって、医師その他の医療関係者との緊密な連携を図り、適正な医療の確保に努めなければならない（同法第18条の2）。チーム医療の枠組みでは、連携の取組として、手順書やプロトコールによる役割分担の明確化とともに、医療スタッフ間における患者情報の共有や日常的なコミュニケーションの推進が示されている。したがって、視能訓練士が行った検査や矯正訓練の結果と経過は、指示を出した医師をはじめとするチームの関係職種と共有され、次の診療や訓練の判断につなげられる情報として扱われる。紹介や情報提供の場面でも、この連携の枠組みの中で、関係職種間で患者情報を共有して進めることが土台になる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 検査結果は検査した職種だけが持っていればよいと思われがちだが、視能訓練士の業務は医師の指示と関係職種との連携を前提としており、結果と経過はチームで共有されるものである。
  provenance:
    source_ref: SRC-5453
    source: 視能訓練士法（昭和46年法律第64号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/346AC0000000064
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-6104（厚生労働省 チーム医療の推進に関する検討会「チーム医療の推進について」。手順書・プロトコールによる役割分担の明確化、医療スタッフ間の患者情報の共有や日常的なコミュニケーションの推進を連携の取組として示す）
  uncertainty: 出典内の位置：視能訓練士法第2条（定義）、第17条（眼科に係る検査等）、第18条の2（他の医療関係者との連携）。条文は VT1 の作成時に e-Gov 法令検索の現行版で照合済みの範囲を用いた。視能訓練士法には、視能訓練士自身に記録の作成・保存を義務づける規定は、VT1 の条文照合の範囲では見当たらなかったため、本カードは「記録」そのものの義務を主張せず、医師の指示の下での業務、連携の義務、チーム内での情報共有という確認できる範囲に限った。紹介状の様式や紹介の手続きの細目は、確認できる一次資料がなかったため本カードでは扱わない。秘密保持の義務（第19条）は VO-003 が担う。
  curriculum:
    kokushi: 視能訓練士国試R9 IV 視能訓練士の役割と義務
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VF-005
  domain: VF
  subdomain: プリズム処方の計算の考え方
  assertion:
    plain_statement_ja: プリズム処方の計算は、斜視角（眼位の偏位量）をプリズムジオプター（Δ）で表すことから始まる。1Δは、プリズムから1メートルの距離で光が1センチメートル偏位する強さと定義される。Δと角度の換算は正接の関係で、角度＝arctan（Δ÷100）、Δ＝100×tan（角度）であり、両者は直線的には比例しない。小さい角度では1Δがおよそ0.57度、1度がおよそ1.75Δという近似が使えるが、角度が大きくなるほどこの近似は成り立たなくなる。処方する量は、プリズム遮閉試験などで測った偏位量を土台に決めるが、プリズムの置き方（前面の Prentice の位置か、後面を平行にする位置か）と材質（ガラスかアクリルか）によって、表示されたΔと実際に働く実効のΔがずれるため、測定と処方では条件をそろえて扱う。眼鏡レンズでは、光学中心から外れた位置を通して見るとプリズム効果が生じ、その大きさは Prentice の式（プリズム効果［Δ］＝中心からのずれ［センチメートル］×レンズの度数［D］）で見積もることができ、意図しないプリズム効果の点検や、中心をずらしてプリズムを組み込む計算に使う。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: Δと度は比例すると思われがちだが、換算は正接の関係であり、大きい角度では1度あたりのΔは増えていくため、単純な比例計算はできない。
  provenance:
    source_ref: SRC-7320
    source: Irsch K. Optical Issues in Measuring Strabismus. Middle East Afr J Ophthalmol. 2015;22(3):265-270
    doi: 10.4103/0974-9233.159691
    pmid: '26180462'
    pmcid: PMC4502167
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4502167/
    source_license: CC BY-NC-SA 3.0（Middle East African Journal of Ophthalmology、PMC4502167）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6508（Bicas 2014。プリズムジオプターの定義と、角度＝arctan（P÷100）、P＝100×tan（角度）の換算式、1Δ＝およそ0.573度・1度＝およそ1.75Δ）、SRC-7321（Zou ら 2025。プリズムの置き方と材質で表示値と実効値がずれ、とくに30Δを超えるガラスプリズムで差が大きいこと）、SRC-7322（Madrolu ら 2023。Prentice の式 P＝cF による、レンズの中心ずれで生じるプリズム効果の見積もり）
  uncertainty: 出典内の位置：SRC-7320 の「Quantification of strabismic deviations（prism diopters versus degrees）」の節（定義と正接による換算、45度未満では1度がおよそ2Δという粗い近似にとどまること）。1度＝およそ1.75Δの値は SRC-6508 の本文の換算（tan 1度から計算）によるもので、SRC-7320 の「およそ2Δ」は粗い近似として本文中でも位置づけが異なるため、カードには精密な側の値を書いた。プリズムを両眼に分けて処方する分割の進め方や、手術量への換算は、本文で3点を組めなかったため本カードでは扱わない。国家試験の問題と正答は点に数えていない（(c) 参照）。
  curriculum:
    kokushi: 視能訓練士国試R9 V 視能矯正と生理光学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VF-006
  domain: VF
  subdomain: 調節機能の検査と老視の評価
  assertion:
    plain_statement_ja: 調節力（調節幅）は、遠点と近点の屈折力の差をディオプター（D）で表したもので、その人が出せる調節の最大量を示す。調節力は加齢とともにほぼ直線的に低下し、若い頃に大きかった調節幅が中年以降は近くのものに焦点を合わせるのに足りなくなる状態が老視である。調節力の測り方には、視標を近づけていき持続的にぼける点を近点とするプッシュアップ法、ぼけた状態から遠ざけて見えるようになる点をみるプッシュダウン法、近方の視標にマイナスレンズを加えてぼけるまで負荷をかけるマイナスレンズ法などがあり、主観的な応答に基づくため方法によって得られる値が異なる（プッシュアップ法は被写界深度の影響で大きめに出やすい）。老視の評価では、年齢から推定される調節力は目安にとどめ、実測した調節力と近方作業の困難の訴えを合わせて判断する。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 調節力は年齢だけで決まると思われがちだが、測定法によって値が異なり、年齢からの推定値と実測値はずれることがあるため、推定だけで老視の程度を判断しない。
  provenance:
    source_ref: SRC-7323
    source: Luo X, Kymes SM, Gordon MO, Bassnett S. Lens fluorescence and accommodative amplitude in pre-presbyopic and presbyopic subjects. Exp Eye Res. 2007;84(5):1013-1017
    doi: 10.1016/j.exer.2007.01.012
    pmid: '17359974'
    pmcid: PMC2682368
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2682368/
    source_license: Experimental Eye Research（Elsevier、CC表示なし。PMC2682368 に著者原稿を収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7324（Kaufman ら 2019。調節幅は10代で最大となり、その後ほぼ直線的に低下して40歳前後から老視の症状が現れること）、SRC-7325（Chrysanthopoulos ら 2026。プッシュアップ法・プッシュダウン法・マイナスレンズ法の進め方と、プッシュアップ法が大きめに出やすいこと、年齢推定式（Hofstetter の式）の予測と実測がずれること）
  uncertainty: 出典内の位置：SRC-7323 の本文（調節力は近点と遠点の屈折力の差［D］であること、加齢で着実に低下すること）。調節力がほぼゼロになる年齢は資料で一致しなかった（SRC-7323 は55歳頃、SRC-7324 は40代半ばとする）ため、カードにはその年齢の数値を書かなかった。Hofstetter の推定式そのものの係数（最小値・平均値・最大値の式）は SRC-7325 のみに記載があり3点で一致していないため、カードには書かず、推定と実測がずれる旨だけを書いた。近見加入度（ADD）の決め方の手順は本カードでは扱わない。
  curriculum:
    kokushi: 視能訓練士国試R9 V 両眼視機能と眼球運動
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VN-006
  domain: VN
  subdomain: 視野検査の疾患別の読み方
  assertion:
    plain_statement_ja: 視野欠損の形と分布は、障害の部位と疾患を推し量る手がかりになる。緑内障では、網膜神経線維束の走行に沿った欠損が典型的で、弓状暗点、鼻側ステップ、傍中心暗点などが現れ、欠損は鼻側の水平子午線を越えない形をとることが多い。視神経や網膜の病変では、その眼だけに中心暗点などの欠損が出る。視交叉の病変では、両眼の耳側半分が欠ける両耳側半盲が代表的な形である。視交叉より後ろ（視索・視放線・後頭葉）の病変では、病変と反対側の半分が両眼とも欠ける同名半盲となり、視放線のうち側頭葉を通る部分の病変では反対側の上方の四半盲、頭頂葉を通る部分の病変では反対側の下方の四半盲の形をとる。読み分けでは、欠損が垂直子午線を境にするか水平子午線を境にするか、片眼か両眼か、両眼で形がそろっているかを合わせてみる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 半盲はすべて脳の病変で起こると思われがちだが、両耳側半盲は視交叉の病変、同名半盲は視交叉より後方の病変と、欠損の形によって障害部位が異なる。
  provenance:
    source_ref: SRC-1266
    source: Kiuchi Y, Inoue T, Shoji N, Nakamura M, Tanito M; Glaucoma Guideline Preparation Committee, Japan Glaucoma Society. The Japan Glaucoma Society guidelines for glaucoma 5th edition. Jpn J Ophthalmol. 2023;67(2):189-254
    doi: 10.1007/s10384-022-00970-9
    pmid: '36780040'
    pmcid: null
    url: null
    source_license: 日本緑内障学会ガイドライン英語版（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7326（Vandersnickt ら 2024。緑内障の視野欠損は弓状欠損・鼻側ステップ・傍中心暗点など神経線維束に沿った形で、鼻側水平子午線を尊重し、中心は末期まで保たれやすいこと）、SRC-7327（Patel ら 2021。視野欠損と病変部位の対応表：片眼の中心暗点は同側の視神経、両耳側半盲は視交叉、同名半盲は反対側の視索、上方の同名四半盲は反対側の側頭葉の視放線、下方の同名四半盲は反対側の頭頂葉の視放線）、SRC-7328（Glisson 2014。視交叉病変の典型は両耳側半盲で、最も多い原因は下垂体腺腫であること、交叉後方の病変では同名性の欠損になること）
  uncertainty: 出典内の位置：主出典は緑内障診療ガイドライン第5版（SRC-1266）の視野検査の項で、緑内障の欠損の形は SRC-7326 の系統的レビューの本文でも同じ形で確認した。神経疾患のパターンは SRC-7327 の対応表と SRC-7328 の本文で一致を確認した。緑内障の進行判定の基準（イベント解析・トレンド解析の進め方）や、視野の感度低下の程度を示す数値基準は本カードでは扱わない。視神経炎や虚血性視神経症など個別の神経眼科疾患の欠損の細目は、疾患ごとの医学カードを参照する。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（視野検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VN-007
  domain: VN
  subdomain: 屈折検査の機器別の操作手順
  assertion:
    plain_statement_ja: 検影法は、検影器（レチノスコープ）の光を眼に入れ、瞳孔内に映る網膜からの反射（反射光）の動きを見て屈折を測る他覚的検査である。反射が検影器の動きと同じ向きに動く（同行）場合はプラスレンズを、反対向きに動く（逆行）場合はマイナスレンズを加えていき、反射が瞳孔全体に広がって動かなくなる点（中和点）を求める。中和に使ったレンズの度数には、検査する距離（作動距離）に応じた分が含まれているため、作動距離の逆数に当たる度数（たとえば67センチメートルではおよそ1.50D）を差し引いて、その眼の屈折値とする。オートレフラクトメータは、眼に入れた光の反射を器械が自動で測り、球面度数・円柱度数・軸を短時間で表示する。器械の値は調節の影響を受けやすく、調節麻痺をしていない状態では実際より近視寄りに出ることがあるため、検影法の値や自覚的屈折検査と合わせて、処方の出発点として使う。調節の影響が強い小児では、調節麻痺下で測ることが前提になる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: オートレフラクトメータの表示値をそのまま処方値にできると思われがちだが、器械の値は調節の影響を受けた出発点であり、検影法や自覚的検査で確かめて処方値を決める。
  provenance:
    source_ref: SRC-7329
    source: 'Jorge J, Queirós A, Almeida JB, Parafita MA. Retinoscopy/autorefraction: which is the best starting point for a noncycloplegic refraction? Optom Vis Sci. 2005;82(1):64-68'
    doi: null
    pmid: '15630406'
    pmcid: null
    url: null
    source_license: Optometry and Vision Science（American Academy of Optometry、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7331（Cordero 2017。検影法は患者の応答に依らない他覚的な屈折測定で、反射の同行はプラスレンズ、逆行はマイナスレンズで中和すること、検影器にはストリーク型とスポット型があること）、SRC-7330（Prabakaran ら 2009。就学前児の調節麻痺下で、据置型オートレフラクトメータ・手持ち型オートレフラクトメータ・検影法の値を比べた研究）
  uncertainty: 出典内の位置：SRC-7329 の本文（非調節麻痺下では、熟練者が行う検影法の方がオートレフラクトメータより自覚的屈折に近い出発点になり、オートレフラクトメータは近視寄りの値を出すこと）。作動距離の補正の数値（67センチメートルでおよそ1.50D）は、作動距離の逆数という定義からの計算値である。SRC-7329 の DOI は NCBI の書誌に表示がなく確認できなかったため null とした（(d) 参照）。検影法の軸や乱視の細かい求め方（スキューの見方など）の手順は、本文で3点を組めなかったため本カードでは扱わない。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（屈折検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VN-008
  domain: VN
  subdomain: コントラスト感度検査とグレア検査
  assertion:
    plain_statement_ja: コントラスト感度は、背景との明暗の差（コントラスト）が小さい対象を見分けられる能力で、黒い文字と白い背景という高いコントラストで測る通常の視力検査では捉えられない見え方の低下を拾う。Pelli-Robson 表は、大きさが一定の文字を3文字ずつの組にして並べ、組ごとにコントラストを0.15 log単位ずつ下げていく視標表で、読めた最も低いコントラストの組から、その人の log コントラスト感度を決める（組の中の2文字以上が読めた組を閾値とする決め方が原著の方法で、1文字を0.05 log単位として数える方法もある）。グレア検査は、まぶしさの光源がある条件でもう一度視力やコントラスト感度を測り、光源がない条件との差で、まぶしさによる見え方の低下（グレア障害）の程度を見る方法である。白内障の眼では、視力が比較的保たれていても、コントラスト感度の低下やグレアによる低下が目立つことがある。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 視力が良ければ見え方の質も良いと思われがちだが、コントラスト感度やグレアへの弱さは視力とは別に低下することがあり、別の検査で確かめる必要がある。
  provenance:
    source_ref: SRC-7332
    source: Pelli DG, Robson JG, Wilkins AJ. The design of a new letter chart for measuring contrast sensitivity. Clin Vis Sci. 1988;2(3):187-199
    doi: null
    pmid: null
    pmcid: null
    url: https://mail.denispelli.com/pubs/pelli1988chart.pdf
    source_license: © 1988 Pergamon Press（Clinical Vision Science）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7333（Thayaparan ら 2007。Pelli-Robson 表は大きさ一定の Sloan 文字を16組の3文字組で並べ、1メートルで測り、1文字0.05 log単位の数え方と、組で2文字外した時点で終える進め方）、SRC-7334（Williamson ら 1992。白内障の眼で、ペンライトの光源によるグレアの条件を加えるとコントラスト感度が最も大きく下がったこと）、SRC-7335（Pelli & Bex 2013。コントラスト感度の測定法の総説）
  uncertainty: 出典内の位置：SRC-7332 の原著の要旨と本文（文字の大きさは変えずコントラストだけを下げ、組ごとにコントラストが下がり、組の3文字のうち2文字以上が正答できた最も低いコントラストを閾値とすること）。組ごとの低下幅0.15 log単位は、原著の「組ごとにコントラストが下がる」設計と SRC-7333・SRC-7335 の記載で一致を確認した。Pelli-Robson 表の正常値の具体的な数値（log値の範囲）は資料によって対象や条件が異なり3点で一致しなかったため、カードには書かなかった。グレア検査の専用器械（輝度を使うグレアテスター類）の機種ごとの手順は本カードでは扱わない。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（視力検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VN-009
  domain: VN
  subdomain: 心因性視覚障害・詐瞞を疑うときの検査法
  assertion:
    plain_statement_ja: 心因性（機能性）の視覚障害や詐瞞が疑われる場合は、器質的な病変が見つからないという消去法だけで決めるのではなく、視機能が保たれていることを示す積極的な所見を集めることが原則である。片眼の視力低下の訴えでは、霧視法が使われる。見えている方の眼に強いプラスレンズなどを入れてその眼では読めないようにしたうえで両眼で視力表を読ませ、読めた文字は訴えのある方の眼で見ていることの証拠になる。円柱レンズを組み合わせて良い方の眼を霧視する方法もある。このほか、プリズムを眼の前に置いたときの眼の動きや、立体視が保たれているかも手がかりになる。視野では、検査距離を変えても欠損の範囲の大きさが変わらない管状視野など、生理学的な説明がつきにくい形が手がかりになる。ただし、器質的な疾患を同時に持つ人もいるため、これらの検査は通常の眼科検査で器質的な病変を確かめる検討と並行して行い、所見の食い違いを記録に残す。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 器質的な異常が見つからなければ心因性と決められると思われがちだが、機能性の視覚障害は視機能が保たれている積極的な所見があって初めて言えるもので、器質的疾患の合併もありうる。
  provenance:
    source_ref: SRC-7336
    source: Bruce BB, Newman NJ. Functional visual loss. Neurol Clin. 2010;28(3):789-802
    doi: 10.1016/j.ncl.2010.03.012
    pmid: '20638000'
    pmcid: PMC2907364
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2907364/
    source_license: Neurologic Clinics（Elsevier、CC表示なし。PMC2907364 に著者原稿を収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7337（Ramsay ら 2024。霧視法の具体的な進め方：良い方の眼を強い度数のレンズや、正負の円柱レンズの組み合わせの軸をずらす方法で霧視し、訴えのある眼の視機能を示すこと。視機能の所見を治療の説明にも使う進め方）、SRC-7338（Kini ら 2020。霧視法や垂直プリズムなどの検査で視機能の保たれ方を示す進め方と、所見が客観的な検査と食い違うことが手がかりになること）
  uncertainty: 出典内の位置：SRC-7336 の本文（機能性視覚障害は除外診断ではなく、正常な視機能を示す積極的な所見が必要であること、器質的疾患を同時に持つ例があること）。霧視法で使うレンズの度数の具体的な数値（良い方の眼にプラス5D程度など）は SRC-7337 と SRC-7338 でおおむね一致するが、資料により幅があるため、カードには数値を書かず「強いプラスレンズ」とした。詐瞞と心因性（本人の意識に上らないもの）の区別は検査だけでは決められないため、本カードは検査の進め方に限り、診断の確定は医師の判断とする。国家試験の問題と正答は点に数えていない（(c) 参照）。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（視力検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VB-005
  domain: VB
  subdomain: 立体視検査
  assertion:
    plain_statement_ja: 立体視検査は、両眼視差から奥行きを知覚する働き（立体視）を測る検査で、結果は秒（視角の秒）で表し、数値が小さいほど細かい視差を判別できていることを示す。臨床で広く用いられる近見の検査には、偏光眼鏡で左右眼に別々の図形を見せる Titmus ステレオテストと Randot ステレオテスト、赤緑眼鏡とランダムドット図形を用いる TNO ステレオテストなどがあり、いずれも近見（おおむね40cm）で視差の段階を変えながら、浮き出て見える図形を答えさせる。読み方で注意すべき点は、検査法によって得られる値が異なるため、異なる検査の値をそのまま比べたり読み替えたりできないことである。また、Titmus や Randot の円図形のように単眼でも輪郭のずれが見える図形では、片眼の手がかりだけで正答してしまう（単眼手がかりによる偽陽性）ことがあるのに対し、TNO のようなランダムドット方式では単眼手がかりが使えない。したがって、結果は用いた検査名とともに記録し、検査法ごとの特性を踏まえて読む。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: どの立体視検査でも同じ値が得られると思われがちだが、検査法によって値は系統的に異なり、互換ではない。また、Titmus の円図形は単眼手がかりで正答しうるため、両眼視がなくても「できた」ように見えることがある。
  provenance:
    source_ref: SRC-7350
    source: Read SA. Stereo vision and strabismus. Eye (Lond). 2015;29(2):214-224
    doi: 10.1038/eye.2014.279
    pmid: '25475234'
    pmcid: PMC4330289
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4330289/
    source_license: © 2015 Royal College of Ophthalmologists（PMC に著者原稿 PMC4330289 を収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7351（Nabie ら 2019。Titmus・Randot・TNO の比較。Titmus と Randot の円図形では単眼手がかりが偽陽性を生じ、TNO は単眼手がかりに依らない）、SRC-7352（Neupane ら 2024。複数の立体視測定法の比較。方法によって結果が異なる）
  uncertainty: 3点で一致を確認：Read 2015（SRC-7350、臨床用立体視検査の一覧表で Titmus・Randot・TNO の方式・近見距離・視差の範囲を整理し、単眼手がかりの問題を論じた総説）、Nabie ら 2019（SRC-7351）、Neupane ら 2024（SRC-7352）の本文で、立体視は両眼視差に基づくこと、結果は秒で表すこと、検査法間で値が互換でないこと、Titmus・Randot の円図形には単眼手がかりがあることを確かめた。各検査の視差の範囲の数値は版や製品で異なるため、主張文には書かなかった。正常値の秒数を単一の値として主張文に書いていない（資料により扱いが異なるため）。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（両眼視機能検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VB-006
  domain: VB
  subdomain: 角膜反射法による眼位の測定（Hirschberg 法・Krimsky 法）
  assertion:
    plain_statement_ja: 角膜反射法は、ペンライトなどの光源を固視させ、両眼の角膜に映る光の反射（角膜反射）の位置を比べて眼位のずれを見積もる方法である。Hirschberg 法では、固視眼の反射の位置を基準に、偏位眼の反射がどれだけ・どの方向へずれているかを観察する。反射のずれは眼の偏位と反対の方向に現れる（内斜視では反射は耳側へ、外斜視では鼻側へずれる）。Krimsky 法は、眼の前にプリズムを置き、両眼の角膜反射の位置がそろう（対称になる）までプリズムを強め、そのプリズムの量を偏位角とする方法で、Hirschberg 法より定量的に測れる。これらの方法は、遮閉試験がしにくい場合、たとえば視力が低く固視が保てない眼や協力が得にくい小児の眼位の見積もりに用いられる。反射のずれの大きさから偏位角への換算は見積もりの域を出ないため、結果は概算として扱い、可能であればプリズム遮閉試験などと併せて評価する。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 角膜反射のずれは偏位と同じ方向に現れると思われがちだが、反射は偏位と反対の方向へずれて見える。また、反射のずれから換算した角度は精密な測定値ではなく概算である。
  provenance:
    source_ref: SRC-7353
    source: Tengtrisorn S, Tungsattayathitthan A, Na Phatthalung S, Singha P, Rattanalert N, Bhurachokviwat S, Chouyjan S. The reliability of the angle of deviation measurement from the Photo-Hirschberg tests and Krimsky tests. PLoS One. 2021;16(12):e0258744
    doi: 10.1371/journal.pone.0258744
    pmid: '34851974'
    pmcid: PMC8635364
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8635364/
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-1304（AAO の内斜視・外斜視 PPP。感覚運動検査の一つとして角膜反射による眼位の評価を含む）、SRC-6574（第56回視能訓練士国家試験。固視ができない低視力の症例で Hirschberg 法と Krimsky 法を選ぶ問題）
  uncertainty: 3点の組み立て：Tengtrisorn ら 2021（SRC-7353、本文で Photo-Hirschberg 法と Krimsky 法の手順と、交代プリズム遮閉試験との比較で Krimsky 法の方が一致度が高かったことを確認）、AAO PPP（SRC-1304）、第56回視能訓練士国家試験（SRC-6574、午前第70問：左眼が手動弁の外斜視症例で、行う眼位検査として Krimsky 試験と Hirschberg 試験が正答。採点除外は午前第1問・第37問で、第70問は含まれないことを厚生労働省の合格発表資料で確認）の3点で、角膜反射で眼位を見積もること、Krimsky 法はプリズムで反射をそろえて定量すること、固視できない眼で用いることを確かめた。問題文・選択肢の文は写していない。換算値の注意：反射のずれ1mm当たりの換算は、伝統的な約15Δ（約7°）とする資料と、写真計測で約21Δとする研究（Tengtrisorn らが用いた係数は内斜視21.31Δ/mm・外斜視17.27Δ/mm）とで一致しないため、主張文には換算値を書かなかった。κ角による見かけのずれ（仮性斜視）の細目は本カードでは扱わない。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（眼位検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VB-007
  domain: VB
  subdomain: 大型弱視鏡による両眼視機能検査
  assertion:
    plain_statement_ja: 大型弱視鏡（シノプトフォア）は、左右それぞれの眼に別々の絵（スライド）を独立した筒（アーム）を通して見せるハプロスコープ型の機器で、接眼部には調節を休ませるためのレンズ（+6.5D 程度）が組み込まれている。両眼視機能はスライドの種類で段階的に評価する。第1段階の同時視では、互いに異なる2つの絵（例：一方が家、他方が人物）を重ねて1つの絵として見えるかをみる。第2段階の融像では、一部が欠けた互いに似た2つの絵を1つの完全な絵として見えるかを確認し、アームを内方・外方へ動かして融像が保てる範囲（融像幅）も測る。第3段階の立体視では、視差をつけたスライドで奥行きの知覚があるかをみる。あわせて、スライドが重なる位置から自覚的斜視角を、角膜反射と眼の動きから他覚的斜視角を測ることができ、両者の差から網膜対応の状態を推し量る。同時視の絵の大きさを変えることで、中心窩・黄斑・傍黄斑のどの範囲で同時視しているかも分けられる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 大型弱視鏡は斜視角だけを測る機器と思われがちだが、本来は同時視・融像・立体視の3段階の両眼視機能と網膜対応を評価する機器である。
  provenance:
    source_ref: SRC-7354
    source: 'Kumar R, Passi N, Mishra S, Prajapat M. Synoptophore in binocular vision anomalies: A short review. J Clin Ophthalmol Res. 2025;13(2):214-219'
    doi: 10.4103/jcor.jcor_211_24
    pmid: null
    pmcid: null
    url: https://www.ovid.com/jnls/jcor/fulltext/10.4103/jcor.jcor_211_24~synoptophore-in-binocular-vision-anomalies-a-short-review
    source_license: CC BY-NC-SA 4.0（Crossref の license 表示）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7355（Pateras & Tzamouranis 2020。大型弱視鏡の構造（+6.5D の接眼レンズ、度とプリズムディオプターの目盛）と、斜視角の他覚的・自覚的測定、融像範囲の測定の総説）、SRC-7356（Morya ら 2019『Binocular Functions』。同時視スライドで他覚的・自覚的斜視角を測り網膜対応を評価する枠組み）、SRC-6574（第56回視能訓練士国家試験。大型弱視鏡で一眼を遮閉して測る項目として κ 角が問われた問題）
  uncertainty: 3点の組み立て：Kumar ら 2025（SRC-7354、本文で Grade I 同時視・Grade II 融像・Grade III 立体視のスライドの使い方を確認）、Pateras & Tzamouranis 2020（SRC-7355、本文）、Morya ら 2019（SRC-7356、本文）の3点で、2本のアームで別々の像を見せる構造、同時視・融像・立体視の段階評価、斜視角（他覚的・自覚的）の測定と網膜対応の評価が重なることを確かめた。第56回視能訓練士国家試験（SRC-6574、午前第33問：大型弱視鏡で一眼を遮閉した状態で検査するのは κ 角であることが正答。採点除外は午前第1問・第37問で、第33問は含まれない）は κ 角の測定が大型弱視鏡の用途に含まれることの裏づけとして併せて記録する。問題文・選択肢の文は写していない。接眼レンズの度数（+6.5D）は SRC-7354 と SRC-7355 の2点で一致したが、機種で異なる可能性があるため「程度」とした。Pateras & Tzamouranis 2020 は小規模誌の総説であり、主張の骨格は他の2点でも確認できる範囲に限った。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（両眼視機能検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VB-008
  domain: VB
  subdomain: 赤レンズ試験と複視の評価
  assertion:
    plain_statement_ja: 赤レンズ試験は、片眼（慣例として右眼）の前に赤いガラス（赤レンズ）を置き、光源を見せて複視の状態を調べる検査である。まず片眼を遮閉して複視が消えるかを確認し、両眼性複視（眼位のずれによるもの）と単眼性複視とを分ける。両眼性複視では、赤レンズを置いた眼の像が赤く見えるため、2つの像のどちらがどちらの眼の像かを区別できる。読み方の原則は3つある。第1に、より外側（周辺側）に見える像は、偏位している眼（麻痺のある眼）の像である。第2に、像の離れ具合（分離）は、麻痺筋の作用方向を見たときに最も大きくなる。第3に、複視が最も強くなる注視方向から、関与する筋のおおよその当たりをつける。進め方は、正面視に加えて上下左右と斜めを含む注視方向ごとに、像の色・位置関係・分離の大きさを尋ねて記録する。赤レンズ試験は簡便な初期評価であり、定量性は高くないため、結果は眼球運動の観察や遮閉試験などの所見と合わせて解釈する。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 周辺側に見える像が正常な眼の像と思われがちだが、周辺側の像は偏位している眼（麻痺のある眼）の像である。また、赤レンズ試験だけで麻痺筋を確定できると思われがちだが、本試験は定量的ではなく、他の検査と合わせて判断する初期評価である。
  provenance:
    source_ref: SRC-7357
    source: Yoo HS, Park E, Rhiu S, Chang HJ, Kim K, Yoo J, Heo JH, Nam HS. A computerized red glass test for quantifying diplopia. BMC Ophthalmol. 2017;17:71
    doi: 10.1186/s12886-017-0465-8
    pmid: '28514951'
    pmcid: PMC5436439
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5436439/
    source_license: CC BY 4.0
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7358（Iliescu ら 2017。複視の評価の総説。偽像（麻痺のある眼の像）は常に周辺側にあり、分離は麻痺筋の作用方向で最大になること、赤ガラス試験が偏位の測定に有用なこと）、SRC-7376（McGee『Evidence-Based Physical Diagnosis』第59章。複視の鑑別は単眼性と両眼性の区別から始め、6つの基本方向で複視が最も強くなる方向を絞ったうえで、赤ガラス試験や遮閉試験で弱い筋を同定する進め方）
  uncertainty: 3点の組み立て：Yoo ら 2017（SRC-7357、本文で右眼に赤ガラスを置き9つの基本注視方向で白い点と赤い点の分離をみる方法と、従来の赤ガラス試験は定量的でないことを確認）、Iliescu ら 2017（SRC-7358、本文）、McGee（SRC-7376、章の本文を全文で確認）の3点で、単眼性・両眼性の区別から始めること、周辺側の像が麻痺のある眼の像であること、分離が麻痺筋の作用方向で最大になることの一致を確かめた。Hess 赤緑試験には本カードでは触れない（保留中の VB-003 と題材を重ねないため）。麻痺の原因の鑑別は医学カード（EY-046・EY-055〜057）が担い、本カードでは扱わない。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（眼球運動検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VG-006
  domain: VG
  subdomain: 細隙灯顕微鏡検査
  assertion:
    plain_statement_ja: 細隙灯顕微鏡検査は、調整できる細隙（スリット）状の照明と、両眼の実体顕微鏡とを備えた機器で前眼部を拡大して観察する検査である。照明系と観察系は共通の軸を中心に独立して回転でき、光束の幅・高さ・角度・明るさとフィルターを変えられる。観察は、眼瞼・睫毛、結膜、角膜、前房、虹彩、水晶体、前部硝子体の順に、外側の構造から内側へ進めるのが基本である。照明法を使い分けることで見えるものが変わる。拡散照明は全体の概観をみる。直接焦点照明のうち、細い光束による光学切片（オプティカルセクション）は角膜や水晶体の断面を示し、所見の深さの判定に用い、やや幅のある光束（平行六面体）は角膜の面の所見をみる。短く細い光束は前房内の細胞とフレアの観察に用いる。後方照明（レトロイルミネーション）は後方の構造で反射した光を背景にして前方の混濁を浮かび上がらせ、鏡面反射は角膜内皮などの滑らかな面の観察に、強膜散乱は角膜全体の淡い混濁の検出に用いる。所見は、観察した部位と照明法とともに記録する。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 細隙灯顕微鏡は拡大して見るだけの機器と思われがちだが、照明法の使い分けによって、同じ構造でも深さの情報や、直接照明では見えない混濁が得られる点に特徴がある。
  provenance:
    source_ref: SRC-7359
    source: Martin R. Cornea and anterior eye assessment with slit lamp biomicroscopy, specular microscopy, confocal microscopy, and ultrasound biomicroscopy. Indian J Ophthalmol. 2018;66(2):195-201
    doi: 10.4103/ijo.IJO_649_17
    pmid: '29380757'
    pmcid: PMC5819094
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5819094/
    source_license: CC BY-NC-SA 3.0（Indian Journal of Ophthalmology）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7360（Meyer 2025。細隙灯の光学と、光学切片・後方照明をはじめとする観察技法の総説）、SRC-7361（Jiménez-Villar ら 2024。細隙灯は照明系と生体顕微鏡の2要素からなり両者が独立に回転すること、光学切片が形態の観察に最も弁別的であること）
  uncertainty: 3点の組み立て：Martin 2018（SRC-7359、本文で観察系と照明系の2つのアームが独立に回転すること、倍率と照明の調整、直接・間接・後方・強膜散乱などの照明法と光束の幅（平行六面体と光学切片）の使い分けを確認）、Meyer 2025（SRC-7360、本文）、Jiménez-Villar ら 2024（SRC-7361、本文）の3点で一致を確かめた。観察の順序（外側から内側へ）は臨床の標準的な進め方として3点の記述の対象範囲（眼瞼から前部硝子体までの前眼部構造）に基づくが、順序そのものを単一の資料の手順書として写したものではない。前房の細胞・フレアの半定量的なグレード分類の細目は本カードでは扱わない。眼科基本検査の枠組みは HX-007 を参照する。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（前眼部検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VG-007
  domain: VG
  subdomain: 超音波検査（Aモード・Bモード）
  assertion:
    plain_statement_ja: 眼科の超音波検査は、表示の方式で A モードと B モードに分けられる。A モード（A スキャン）は、反射エコーを一次元の振幅の波形（スパイク）として表示する方式で、スパイクの位置から眼軸長などの距離を測る生体計測（眼内レンズの度数計算に使う）に用いられ、スパイクの高さや形（内部反射性）から組織の性状の推定にも使う。B モード（B スキャン）は、エコーの強さを輝度に変えて二次元の断層像を表示する方式で、眼球と眼窩の形態をその場で（リアルタイムに）観察でき、眼を動かしながら見る動的な評価もできる。B モードの主な適応は、中間透光体が濁って眼底が直接見えない場合（濃い白内障、硝子体出血、角膜混濁など）に、網膜剥離や眼内腫瘍などの後眼部の状態を確かめることである。超音波は光と違い混濁した組織も透過するため、光学的な検査ができない条件でも後眼部の評価ができる一方、空間分解能は光学式の画像検査より低い。A モードと B モードは組み合わせて使うことで、形態と計測・性状の情報を補い合う。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: B モードだけで超音波検査が完結すると思われがちだが、眼軸長などの計測と組織の反射性の評価は A モードが担い、両者は役割が異なる。
  provenance:
    source_ref: SRC-7362
    source: 'Kadakia A, Zhang J, Yao X, Zhou Q, Heiferman MJ. Ultrasound in ocular oncology: Technical advances, clinical applications, and limitations. Exp Biol Med. 2023;248(5):371-379'
    doi: 10.1177/15353702231169539
    pmid: '37212384'
    pmcid: PMC10281622
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10281622/
    source_license: © 2023 Society for Experimental Biology and Medicine（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7363（Raharja ら 2026。B スキャンの実践的な総説。A スキャン（time-amplitude）は眼軸長の生体計測に用い、超音波は角膜浮腫・前房出血・成熟白内障・硝子体出血などの混濁を透過して後眼部をみる）、SRC-7364（Rabinowitz & Carrasco 2012。標準化エコーグラフィは A スキャンと B スキャンを組み合わせ、病変の計測と組織の性状の評価に使う）
  uncertainty: 3点の組み立て：Kadakia ら 2023（SRC-7362、本文で A スキャンは一次元のエコー振幅表示で眼軸長測定と腫瘍のエコー性状に、B スキャンは二次元の灰色調の断層像に使うこと、光学式より透過性に優れ分解能は低いことを確認）、Raharja ら 2026（SRC-7363、本文）、Rabinowitz & Carrasco 2012（SRC-7364、本文）の3点で一致を確かめた。探触子の周波数の数値は資料間で表記が異なる（例：A スキャン7〜11MHz・B スキャン10〜20MHz とする資料と、診断用 A スキャン8MHz・B スキャン10MHz とする資料がある）ため、主張文には周波数を書かなかった。第56回視能訓練士国家試験（SRC-6574）では午後第31問で超音波 B モード検査が問われているが、本カードの3点には数えていない。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（画像検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VG-008
  domain: VG
  subdomain: 角膜形状検査（ケラトメータ・角膜トポグラフィ）
  assertion:
    plain_statement_ja: 角膜形状の検査には、角膜前面の中心部の曲率を測るケラトメータと、角膜前面の広い範囲の形状を面として表す角膜トポグラフィとがある。ケラトメータは、角膜に映した指標（マイヤー像）の反射から中心部の限られた範囲の曲率を測る機器で、最も平らな経線と最も急な経線の曲率（K 値）とその軸方向が得られ、角膜乱視の量と軸の評価に使う。測定範囲が中心部に限られるため、周辺部の形状の異常は捉えられない。角膜トポグラフィは、同心円の指標（プラチドリング）を角膜に投影し、その反射像の間隔から角膜前面の広い範囲の曲率・屈折力を計算して、色分けしたマップ（カラーコードマップ）として表示する検査である。読み方では、マップの色の分布と対称性から、規則的な乱視のパターンか、下方が急になるなどの非対称な突出のパターンかをみる。ケラトメータの指標のゆがみや、トポグラフィで下方の急峻化と非対称なパターンがみられる場合は、円錐角膜を疑う手がかりになる。トポグラフィは前面の形状をみる検査であり、後面や角膜全体の厚みの評価にはトモグラフィなどの別の検査が要る。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: ケラトメータで角膜全体の形状が分かると思われがちだが、ケラトメータが測るのは中心部の限られた範囲であり、周辺部を含む形状の評価にはトポグラフィが要る。
  provenance:
    source_ref: SRC-7365
    source: Martin R. Cornea and anterior eye assessment with placido-disc keratoscopy, slit scanning evaluation topography and scheimpflug imaging tomography. Indian J Ophthalmol. 2018;66(3):360-366
    doi: 10.4103/ijo.IJO_850_17
    pmid: '29480244'
    pmcid: PMC5859588
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC5859588/
    source_license: CC BY-NC-SA 3.0（Indian Journal of Ophthalmology）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7366（Cavas-Martínez ら 2016。角膜トポグラフィの技術と円錐角膜の形態的な特徴・評価指標の総説）、SRC-7367（Zhang ら 2021。ケラトメータは中心部の曲率を測り測定範囲が中心部に限られること、指標のゆがみや急な角膜が円錐角膜の手がかりになること）、SRC-7368（Kamiya ら 2021。プラチド式角膜トポグラフィのカラーコードマップが日常臨床で広く使われ円錐角膜の判別に用いられること）
  uncertainty: 3点の組み立て：Martin 2018 第2部（SRC-7365、本文でプラチド式ケラトスコピーとトポグラフィの原理を確認）、Cavas-Martínez ら 2016（SRC-7366、本文）、Zhang ら 2021（SRC-7367、本文）の3点で、ケラトメータは中心部の曲率測定で範囲が限られること、トポグラフィは反射像から前面全体の屈折力マップを作ること、円錐角膜では非対称な急峻化が手がかりになることの一致を確かめ、Kamiya ら 2021（SRC-7368）をカラーコードマップの臨床利用の裏づけとした。K 値の正常範囲などの数値は資料間で単一の基準が定まらないため主張文には書かなかった。円錐角膜の診断基準そのものは医学カードが担い、本カードでは検査の読み方の範囲に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（角膜検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VG-009
  domain: VG
  subdomain: 蛍光眼底造影検査
  assertion:
    plain_statement_ja: 蛍光眼底造影検査は、蛍光色素フルオレセインを静脈内（通常は肘部の静脈）に注射し、励起フィルターと障壁（バリア）フィルターを備えた眼底カメラで、色素が網膜と脈絡膜の血管を流れる様子を注射直後から連続して撮影する検査である。青い励起光（465〜490nm）で励起されたフルオレセインは黄緑色の蛍光（520〜530nm）を発し、障壁フィルターがこの蛍光だけを通すことで血管の像が得られる。検査の進め方では、散瞳したうえで、注射前にカラー眼底写真と無赤色（レッドフリー）写真を撮り、注射と同時に撮影を開始して、早期から後期まで時間を追って撮影する。この検査では、血管からの色素の漏れや、灌流のない領域（無灌流域）、新生血管などを、色素の流れに沿って動的に評価できる。安全面では、軽い反応として吐き気・嘔吐・かゆみ・くしゃみ・血管迷走神経反応が比較的よくみられ、じんま疹や失神などの中等度の反応、気管支攣縮やアナフィラキシーなどの重い反応はまれである。実施にあたっては、事前にアレルギーや既往の反応の有無を確認して同意を取り、反応が起きたときに直ちに対応できる備え（救急対応の準備）をしたうえで行い、注射部位から色素が漏れた場合（血管外漏出）は局所の痛みや組織障害に注意する。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 蛍光眼底造影は眼底写真の撮影と同じだと思われがちだが、静脈注射した色素の流れを時間を追って撮影する動的な検査であり、造影剤への反応への備えが要る点が通常の眼底写真撮影と異なる。
  provenance:
    source_ref: SRC-7371
    source: Littlewood R, Mollan SP, Pepper IM, Hickman SJ. The Utility of Fundus Fluorescein Angiography in Neuro-Ophthalmology. Neuroophthalmology. 2019;43(4):217-234
    doi: 10.1080/01658107.2019.1604764
    pmid: '31528186'
    pmcid: PMC6736131
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6736131/
    source_license: Neuro-Ophthalmology（Taylor & Francis、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7372（Witkin & Salz 2015。蛍光眼底造影の実施法。静脈注射したフルオレセインが青い光（約480nm）で励起され黄緑色の蛍光（約525nm）を発し、励起・障壁フィルターを備えた眼底カメラで撮影すること）、SRC-7369（Behboudi ら 2009。蛍光眼底造影の副作用の分類。軽度は吐き気・嘔吐・かゆみ・くしゃみ・血管迷走神経反応、中等度はじんま疹・失神など、重度は気管支攣縮・アナフィラキシーなどで、大半は軽度であること）、SRC-7370（Marziali ら 2022。小児の蛍光眼底造影の有害事象の前向き評価。多くは吐き気・嘔吐・かゆみ・血管外漏出などの軽い反応で、重い反応はまれであること）
  uncertainty: 3点の組み立て：Littlewood ら 2019（SRC-7371、本文で散瞳、注射前の写真撮影、肘部静脈への注射、励起光465〜490nm・蛍光520〜530nm・障壁フィルターの原理を確認）、Witkin & Salz 2015（SRC-7372、本文）、Behboudi ら 2009（SRC-7369、本文）および Marziali ら 2022（SRC-7370、本文）の4点で、検査の原理・進め方と副作用の重みづけの一致を確かめた。波長の数値（465〜490nm、520〜530nm）は SRC-7371 と SRC-7372（約480nm・約525nm）とで整合する範囲で書いた。色素の到達時間（腕から眼までの時間）や各相の秒数は資料や個人で幅があるため主張文には書かず、撮影相の細かな名称の列挙もしていない。国内で用いる製剤の効能・効果と保険適用の範囲は添付文書を根拠に確認していないため、本カードでは扱わない。眼底写真撮影そのものは VG-002 が担う。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（眼底検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VG-010
  domain: VG
  subdomain: OCTアンギオグラフィの読み方
  assertion:
    plain_statement_ja: OCT アンギオグラフィ（OCTA）は、同じ部位の OCT の B スキャンを繰り返し取得し、赤血球の動きによる信号の変化（モーションコントラスト）を血流の信号として画像化する検査で、造影剤の注射なしに網膜と脈絡膜の血管を深さ方向に分けて表示できる。読み方の基本は、層（スラブ）ごとに分けた正面像（en face 像）で血管の分布を読むことである。黄斑部では、表層の毛細血管網（表層毛細血管叢）と深層の毛細血管網（深層毛細血管叢）、脈絡膜毛細血管板などを分けて観察し、血管が途絶えた領域（無灌流域・血流欠損）、中心窩無血管域の形と大きさ、異常な血管の網（新生血管）の有無を評価する。蛍光眼底造影との違いとして、OCTA は深さごとに血管を分けられる一方、色素の漏れは映らないため、漏れの有無の評価には使えない。また画角は比較的狭い。画像の質の確認が読み方の前提になる。眼球運動によるアーチファクト、層の切り分け（セグメンテーション）の誤り、表層血管の像が深い層に写り込む投影アーチファクト、信号の低下による欠損などがあると、血管密度などの定量値や血流欠損の判定が誤るため、アーチファクトがないかを確認し、構造の OCT 像と照らして読む。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: OCTA で色素の漏れまで評価できると思われがちだが、OCTA が映すのは血流の信号であり、漏れは映らない。また、血流信号の欠損がそのまま無灌流を意味するとは限らず、アーチファクトや信号低下でも欠損のように見えるため、画像の質の確認が欠かせない。
  provenance:
    source_ref: SRC-7374
    source: Chalam KV, Sambhav K. Optical Coherence Tomography Angiography in Retinal Diseases. J Ophthalmic Vis Res. 2016;11(1):84-92
    doi: 10.4103/2008-322X.180709
    pmid: '27195091'
    pmcid: PMC4860994
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4860994/
    source_license: CC BY-NC-SA 3.0（Journal of Ophthalmic and Vision Research）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7373（Anvari ら 2021。OCTA のアーチファクトの総説。眼球運動・層の誤認識・投影・信号低下によるアーチファクトが多く、診断と定量を誤らせること）、SRC-7375（Borrelli ら 2019。OCTA の原理と解釈の総説。繰り返し B スキャンの比較で血流を検出すること、表層・中間・深層の毛細血管叢と脈絡膜毛細血管板を分けて表示すること、アーチファクトの種類と対策）
  uncertainty: 3点の組み立て：Chalam & Sambhav 2016（SRC-7374、本文でモーションコントラストによる非侵襲の血流画像化、蛍光眼底造影との比較で深層の毛細血管網を分けられること、漏れが映らないこと、画角が狭いこと、アーチファクトが多いことを確認）、Anvari ら 2021（SRC-7373、本文）、Borrelli ら 2019（SRC-7375、本文）の3点で一致を確かめた。毛細血管叢の分け方は資料により表層・深層の2層とするものと、中間層を含めるものがあるため、主張文では表層と深層を軸に書き、中間層の細目は書かなかった。血管密度などの定量値の基準値は機器と解析方法で異なるため、主張文には数値を書いていない。OCT による層構造の評価そのものは VG-001 が担い、本カードは血流の評価に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（画像検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VW-005
  domain: VW
  subdomain: 弱視の視機能評価の追加（混み合い現象）
  assertion:
    plain_statement_ja: 弱視眼では、周囲に他の視標がある条件（並列視標・視力表全体）で測る視力は、視標を1つだけ呈示して測る視力より悪く出る。この差を混み合い現象（クラウディング）という。単独視標で測ると弱視の程度を軽く見積もるおそれがあるため、弱視の視力評価では周囲視標のある条件で測ることが基本になる。1行だけの呈示は混み合いを減らすが完全にはなくならず、呈示の仕方で測定値が変わるため、経過観察では呈示方法（視力表全体か、1行か、単独視標か）をそろえて比べる必要がある。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 単独視標で測った視力が良ければ弱視が改善したと考えがちだが、単独視標では混み合いがかからないため視力が良く出るだけで、並列視標での視力とはそのまま比べられない。
  provenance:
    source_ref: SRC-7380
    source: Morad Y, Werker E, Nemet P. Visual acuity tests using chart, line, and single optotype in healthy and amblyopic children. J AAPOS. 1999;3(2):94-97
    doi: 10.1016/s1091-8531(99)70077-7
    pmid: '10221802'
    pmcid: null
    url: null
    source_license: Journal of AAPOS（Elsevier、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7381（Sen ら 2022。弱視では単独視標の方が並列視標より視力が良く出るのは混み合い現象のためであり、評価の際に念頭に置くべきこと）、SRC-7382（Hess ら 2001。弱視では単一文字の視力が1列の文字より良いこと（crowding）が古くから知られていることの実験的検討）
  uncertainty: 3点で一致を確認：Morad ら 1999（本文。視力表全体→1行→単独視標の順に視力が良くなり、その改善は弱視眼で健常眼より大きく、1行呈示は混み合いを減らすが消しはしないため呈示方法を記録し経過でそろえるべきこと）、Sen ら 2022（本文「Clinical assessment」の項）、Hess ら 2001（本文。序文と要旨）の3点。測定値の差の具体的な数値（行数・logMAR）は3点で一致しないため書かなかった。Morad ら 1999 の PMID（10221802）は独立検証で確認し、出典表と出典欄に記入した。固視の評価は VW-004、弱視の分類と臨界期は VW-002 が担い、本カードは視力評価の進め方に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 弱視の基本的知識
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VW-006
  domain: VW
  subdomain: 不同視の評価と屈折矯正の進め方
  assertion:
    plain_statement_ja: 不同視は、左右眼の屈折値に差がある状態で、像の鮮明さが左右で異なるために不同視弱視の原因になる。評価では調節麻痺下の屈折検査で左右の屈折値とその差を確かめ、弱視の有無と程度を視力で評価する。進め方の第一歩は、調節麻痺下屈折に基づく適正な眼鏡による屈折矯正であり、未治療の不同視弱視では眼鏡矯正だけで視力が改善し、弱視が解ける場合もある。そのため、眼鏡を常用させながら視力の経過を追い、改善が頭打ちになってから遮閉法などの追加治療を判断する進め方がとられる。不同視は自覚症状に乏しく健眼側の視力で日常生活が成り立つため、早期発見には健診や受診の機会に左右別の視力と屈折を確かめることが要る。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 不同視弱視では眼鏡処方と同時に遮閉法を始めるものと思われがちだが、まず屈折矯正だけで改善する部分があるため、眼鏡常用下で視力の経過を見てから追加治療を判断する。
  provenance:
    source_ref: SRC-1301
    source: Cruz OA, Repka MX, Hercinovic A, Cotter SA, Lambert SR, Hutchinson AK, Sprunger DT, Morse CL, Wallace DK; American Academy of Ophthalmology Preferred Practice Pattern Pediatric Ophthalmology/Strabismus Panel. Amblyopia Preferred Practice Pattern. Ophthalmology. 2023;130(3):P136-P178
    doi: 10.1016/j.ophtha.2022.11.003
    pmid: '36526450'
    pmcid: null
    url: null
    source_license: CC表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7383（PEDIG 2006。未治療の不同視弱視の小児で、最適な屈折矯正だけで視力が改善し、一部で弱視が解けたことを示した前向き研究）、SRC-7381（Sen ら 2022。不同視弱視の成り立ちと、光学矯正を含む治療の進め方の総説）
  uncertainty: 3点で一致を確認：AAO Amblyopia PPP（SRC-1301、VT1 で主出典として使用した既存登録。不同視弱視の評価と屈折矯正を第一とする進め方）、PEDIG 2006（本文。屈折矯正のみの期間を置いて視力を追う研究デザインと結果）、Sen ら 2022（本文）の3点。不同視の量的な定義（何ディオプター以上の差か）と、屈折矯正だけで弱視が解ける割合などの数値は、3点で一致した形では確認できないため書かなかった。弱視の分類そのものは VW-002 が担い、本カードは不同視に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 弱視の基本的知識
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VW-007
  domain: VW
  subdomain: 乳幼児の視力評価法（選好注視法・Teller アキュイティカード）
  assertion:
    plain_statement_ja: 文字や絵視標に答えられない乳幼児では、縞模様（格子）を均一な灰色より好んで見る性質を使う選好注視法で、格子視力を測る。Teller アキュイティカードはこの方法をカード化したもので、格子の太さが段階的に異なるカードを呈示し、検者がのぞき孔から子どもの視線の向きを観察して、見分けられた最も細かい格子から視力を推定する。選好注視法は0〜3歳の評価の標準的な方法とされるが、得られるのは格子視力であり、後になって測る視標視力（認識視力）とは値がそのまま一致せず、低めに出る傾向がある。一方、左右眼の視力差は後の視標視力の左右差と関係するため、片眼の弱視の検出には使える。応答が得にくい年齢では、固視の様子（固視の中心性・安定性・維持）や遮閉への反応も合わせてみる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: Teller アキュイティカードで得た値をそのまま小数視力と同じものとして扱いがちだが、格子視力と認識視力は別の測り方の値であり、年齢が上がって視標視力に切り替えた際に値が変わって見えることがある。
  provenance:
    source_ref: SRC-7384
    source: 'Joo HJ, et al. Clinical usefulness of the teller acuity cards test in preliterate children and its correlation with optotype test: A retrospective study. PLoS One. 2020;15(6):e0235290'
    doi: 10.1371/journal.pone.0235290
    pmid: '32598392'
    pmcid: PMC7323984
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7323984/
    source_license: CC BY 4.0（PLoS One）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-7385（Huurneman & Boonstra 2016。0〜3歳では選好注視法が標準で、格子視力と認識視力は別の値になることの系統的レビュー）、SRC-7381（Sen ら 2022。乳児では固視の質（中心性・安定性・維持）と眼の好み・遮閉への抵抗を視力の目安として評価すること）
  uncertainty: 3点で一致を確認：Joo ら 2020（本文。TAC は選好注視法の一つで非言語期の子どもの格子視力の評価に使われること、TAC の値は後の視標視力より低めに出ること、左右差は片眼弱視の検出に使えること）、Huurneman & Boonstra 2016（本文。0〜3歳の標準は選好注視法で、6〜36か月の規準があること）、Sen ら 2022（本文。固視評価の位置づけ）の3点。TAC のカードの枚数・検査距離・年齢別の規準値などの数値は3点で一致しないため書かなかった。選好注視法の原著（Teller らの原論文）は本文を読めなかったため点に数えていない。3歳児健診のスクリーニングは LW-002 が担い、本カードは精密な評価法に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 対象となる視能障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VT-006
  domain: VT
  subdomain: 弱視のデジタル治療薬の位置づけ
  assertion:
    plain_statement_ja: 弱視のデジタル治療は、左右の眼に別々の映像を見せる二眼分離提示を使い、両眼を同時に働かせることを狙うプログラム医療機器による治療である。代表的な方式では、映像コンテンツを両眼で異なるコントラストや像の加工で提示し（VR ヘッドセットで番組映像を見る方式や、アイトラッキングで健眼側の中心視野にぼかしをかける方式）、子どもが自宅で映像を見ながら治療する形をとり、屈折矯正の眼鏡の常用と併用する。海外では小児を対象にしたランダム化比較試験が行われ、眼鏡のみとの比較で弱視眼の視力改善が大きかった報告や、遮閉法に対して非劣性であった報告がある。位置づけとしては、遮閉法（VT-001）やペナリゼーション（VT-002）に代わる・並ぶ選択肢として海外で検証が進んでいる段階の治療であり、視能訓練の現場では、処方の下で使う機器として、使用状況（実施時間）の記録と視力の経過評価を担う形で関わる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 一般向けに配信されている弱視トレーニングアプリと、処方のもとで使う治療用プログラム医療機器は同じものと思われがちだが、臨床試験で検証され規制当局の審査を受けた機器と、そうでないアプリは位置づけが異なる。
  provenance:
    source_ref: SRC-7386
    source: Xiao S, Angjeli E, Wu HC, Gaier ED, Gomez S, Travers DA, Binenbaum G, Langer R, Hunter DG, Repka MX; Luminopia Pivotal Trial Group. Randomized Controlled Trial of a Dichoptic Digital Therapeutic for Amblyopia. Ophthalmology. 2022;129(1):77-85
    doi: 10.1016/j.ophtha.2021.09.001
    pmid: '34534556'
    pmcid: null
    url: null
    source_license: Ophthalmology（Elsevier、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7387（Wygnanski-Jaffe ら 2023。アイトラッキングを使う二眼分離提示の家庭用治療（CureSight）と遮閉法を比べた多施設ランダム化非劣性試験）
  uncertainty: 国内の承認・保険適用：PMDA の承認情報で、日本で承認された弱視のデジタル治療（治療用プログラム医療機器）は本作成時点で確認できなかった（(d)(e) 参照）。国内では VR を用いた小児弱視訓練用プログラム医療機器が橋渡し研究・特定臨床研究の準備段階にあるとの研究報告（順天堂大学らの助成研究成果集、2025年）があり、承認済み製品として臨床で使える段階ではない。したがって本カードの主張は海外の臨床研究で確認できた範囲（仕組みと試験結果の方向性）に限り、日本で承認・保険適用のある治療としては書いていない。視力改善の具体的な数値（行数・logMAR）は試験ごとに対照と条件が異なり、3点で一致する形にできないため書かなかった。対象年齢も製品・試験ごとに異なるため数値としては書かなかった。米国では FDA の認可を受けた製品があるが、その手続きの詳細は本カードの出典の範囲外である。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 視能矯正訓練と視能リハビリテーションの知識と技術（弱視訓練）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VT-008
  domain: VT
  subdomain: 輻湊不全への視能訓練
  assertion:
    plain_statement_ja: 症状のある輻湊不全の子どもへの視能訓練は、施設で行う輻湊・調節訓練に家庭での訓練を組み合わせる方式が、ランダム化比較試験で検証されている。この方式は、家庭で行う鉛筆寄せ訓練（プッシュアップ）だけの場合や、施設でのプラセボ訓練と比べて、輻湊近点や近見での陽性融像性輻湊などの所見と症状の改善が大きかった。一方、症状の自己評価（症状調査のスコア）だけでは治療の成否を判定しきれないことが後の試験でも示されており、効果判定は症状と輻湊近点・融像性輻湊などの他覚的な指標を合わせて行う。訓練で改善した調節機能（調節力・調節効率）の改善は、治療後も一定期間保たれることが同じ試験系統で報告されている。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 輻湊不全の訓練は自宅での鉛筆寄せ訓練だけで十分と思われがちだが、ランダム化比較試験では、施設での輻湊・調節訓練に家庭訓練を組み合わせた方式の方が、家庭だけの訓練より改善が大きかった。
  provenance:
    source_ref: SRC-7389
    source: Convergence Insufficiency Treatment Trial Study Group. Randomized clinical trial of treatments for symptomatic convergence insufficiency in children. Arch Ophthalmol. 2008;126(10):1336-1349
    doi: 10.1001/archopht.126.10.1336
    pmid: '18852411'
    pmcid: PMC2779032
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2779032/
    source_license: Archives of Ophthalmology（CC表示なし。PMC に著者原稿を収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7390（CITT-ART 2019。施設での輻湊・調節訓練はプラセボ訓練より輻湊近点と陽性融像性輻湊を改善したが、症状スコアの改善は両群で同程度で、症状だけを成否の指標にすべきでないこと）、SRC-7391（Scheiman ら 2011。CITT の枠組みで、輻湊不全に調節機能障害を伴う子どもの調節力・調節効率が訓練で改善し、1年後も再低下は一部にとどまったこと）
  uncertainty: 効果の主張の根拠は臨床研究（CITT 系統のランダム化比較試験、本文を読めたもの）に限った。国家試験の正答は効果の根拠に使っていない。対象は各試験とも学童期の子ども（試験により年齢範囲が異なる）で、成人や他の両眼視異常への当てはめは出典の範囲外である。改善率や輻湊近点の変化量などの数値は試験ごとに条件が異なり、3点で一致する形にできないため書かなかった。輻湊の測定そのものは VB-004 が担い、本カードは訓練の知見に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 視能矯正訓練と視能リハビリテーションの知識と技術（両眼視機能訓練）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LW-005
  domain: LW
  subdomain: ロービジョンケアの連携と社会資源
  assertion:
    plain_statement_ja: ロービジョンケアは、眼科の医療だけで完結せず、福祉の制度や地域の支援につなぐことが一部になる。視覚障害のある人の外出と移動を支える障害福祉サービスとして、同行援護がある。同行援護は、視覚障害により移動に著しい困難を有する障害者等について、外出時に同行し、移動に必要な情報の提供と移動の援護、その他外出の際の必要な援助を行うサービスで、障害支援区分の認定を必要としない。障害福祉サービスは、個々の障害の程度や社会活動・介護者・居住などの状況を踏まえて市町村が個別に支給決定を行い、利用者一人一人に個別支援計画が作成される仕組みである。このほか、機能の維持・回復のための自立訓練（機能訓練）や、就労に向けた就労移行支援なども障害福祉サービスの体系の中にあり、見え方の評価で分かった困難に応じて、医療側からこれらの社会資源の情報提供と利用へのつなぎを行うことが、ロービジョンケアの連携の進め方である。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 視覚障害への支援は眼科の治療と補助具で終わると思われがちだが、外出・移動の支援（同行援護）や訓練・就労の支援など、障害福祉サービスの体系につなぐこともケアの一部である。
  provenance:
    source_ref: SRC-3864
    source: 厚生労働省. 障害福祉サービスの内容（厚生労働省ウェブサイト）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/hukushi_kaigo/shougaishahukushi/service/naiyou.html
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-6571（日本ロービジョン学会『ロービジョン関連用語ガイドライン』。ロービジョンに関連する用語を、医療・教育・福祉など複数の分野にまたがるものとして整理した学会の公表資料）
  uncertainty: 出典内の位置：厚生労働省「障害福祉サービスの内容」のページ本文で、サービスの体系（障害福祉サービスと地域生活支援事業への大別、個別の支給決定と個別支援計画）、同行援護（対象者と援助の内容、障害支援区分の認定を必要としないこと）、自立訓練（機能訓練）、就労移行支援の各節を読んだ（2026-12-07）。市町村が実施する地域生活支援事業の移動支援については、同ページでは事業の大別に触れる範囲までしか読めなかったため、本カードでは移動の支援の柱を同行援護に置き、移動支援の細目は書かなかった。身体障害者手帳の等級評価は LW-003、補助具の選定と指導は LW-001 が担い、本カードは制度へのつなぎ方に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 IV 保健、医療、福祉、介護の推進の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LW-006
  domain: LW
  subdomain: 特別支援教育と視覚障害児の支援
  assertion:
    plain_statement_ja: 視覚障害のある児童生徒の教育は、特別支援教育の枠組みの中で、障害の状態に応じた複数の学びの場で進められる。特別支援学校（視覚障害）は、障害のある幼児児童生徒に小学校・中学校・高等学校に準ずる教育を行うとともに、障害による学習上・生活上の困難を克服し自立を図るために必要な知識技能を授けることを目的とする学校で、対象障害種に視覚障害が含まれる。小・中学校等の特別支援学級には弱視者を対象とする学級があり、通級による指導は、通常の学級に在籍して学習におおむね参加できる児童生徒のうち弱視者などを対象に、障害に応じた特別の指導を行う指導形態である。これらの学びの場は、通常の学級から特別支援学校まで連続性のある多様な場として整備され、一人一人の教育的ニーズに応える指導が提供される。特別支援学校には、地域の小・中学校等への支援や相談・情報提供、福祉・医療・労働などの関係機関との連絡・調整といった、地域の特別支援教育のセンター的機能も期待されており、視能訓練士を含む医療側は、見え方の評価の情報を学校側と共有する立場で、この連携に関わる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 視覚障害のある子どもの学びの場は特別支援学校だけだと思われがちだが、通常の学級での通級による指導や弱視の特別支援学級など、障害の状態に応じた連続性のある複数の学びの場がある。
  provenance:
    source_ref: SRC-7302
    source: 文部科学省. 2. 特別支援教育の現状（文部科学省ウェブサイト）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mext.go.jp/a_menu/shotou/tokubetu/002.htm
    source_license: 政府標準利用規約（文部科学省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7303（文部科学省 中央教育審議会「今後の特別支援教育の在り方について（最終報告）」。特別支援学校のセンター的機能として、小・中学校等の教員への支援、相談・情報提供、福祉・医療・労働などの関係機関等との連絡・調整などを例示）
  uncertainty: 出典内の位置：文部科学省「2. 特別支援教育の現状」のページ本文で、学びの場の種類と対象障害種（特別支援学校・特別支援学級・通級による指導・通常の学級）の各節を読んだ（2026-12-07）。センター的機能の部分は中央教育審議会の最終報告に基づく例示であり、報告では「特別支援学校（仮称）」の表記が使われている点に留意する。就学先の決定の手続き（就学相談・教育委員会の決定）の細目と、個別の教育支援計画の様式は本カードでは扱わない。視能訓練士と学校との連携の具体的な手続きを定めた公表資料は確認できなかったため、視能訓練士の関わりは、見え方の評価の情報を共有する立場という範囲に限った。3歳児健診の視覚検査は LW-002 が担う。
  curriculum:
    kokushi: 視能訓練士国試R9 IV 視能障害のリハビリテーション
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## 3. 未解決事項

### パートA（VO・LW）

- VO-005：ウイルス性結膜炎診療ガイドライン（2025年版、日本眼科学会雑誌 2025;129:1145-1183）の本文は今回読めていない。院内感染対策の記述が2009年版から更新されていれば、本カードの消毒・隔離の進め方の差し替えが要る。
- VO-005：ガイドライン第2章以降（器具ごとの消毒方法の細目）は本文を読んでいないため、カードに含めていない。
- VO-006：視能訓練士法の全文の条文一覧の再照合は、今回 e-Gov の本文抽出ができず実施できていない（引用条文は VT1 の照合済み範囲）。記録に関する規定の有無の最終確認は、登録側の照合に委ねる。
- LW-005：地域生活支援事業の移動支援の細目（対象・実施主体）は、厚生労働省の個別ページの本文まで読めていないため、カードに含めていない。
- LW-006：センター的機能の裏づけに使った中央教育審議会の最終報告は制度転換前の文書で、現行の学習指導要領等での位置づけの再確認はしていない。
- 共通：kokushi は依頼で指定された値をそのまま書いた。出題基準（令和9年版）の原典での項目単位の照合は未実施。

### パートB（VF・VN）

- SRC-6508（Bicas 2014）の出典マスター登録は、VT1 の取り込み時点で著者・年・DOI・PMID が未確認のままになっている。今回 NCBI の書誌で Bicas HE、2014年、Arq Bras Oftalmol 77(5):275-279、DOI 10.5935/0004-2749.20140070、PMID 25494370 と同定できたので、登録側で出典マスターの補完をお願いしたい。本パートの出典表には同定後の書誌を書いた。
- SRC-7329（Jorge ら 2005）の DOI は、NCBI の書誌情報に表示がなく、Crossref でも同定できなかったため null とした。出版社ページでの確認が残る。
- SRC-7332（Pelli ら 1988）は Clinical Vision Science 誌の論文で、PubMed に収載がなく PMID・PMCID は null。書誌（誌名・巻・頁）は著者のサイトで公開されている原著 PDF の表紙と、後年の論文の引用書誌（SRC-7333 の参考文献など）で一致を確認した。DOI は確認できていない。
- SRC-7326（Vandersnickt ら 2024）と SRC-7337（Ramsay ら 2024）、SRC-7338（Kini ら 2020）は、PMC や出版社サイトで全文を読めたが、ライセンス表示（CC の種別）を本文中で確定できなかったため、いずれも RESTRICTED として扱った。登録側でライセンス表示を確認できれば、source_class の見直しが要る。
- VN-006 の主出典 SRC-1266（緑内障診療ガイドライン第5版）は既存登録を用いた。本パートでは英語版ガイドラインの視野の項の内容を緑内障の欠損パターンの裏づけの一つとして使ったが、項レベルの頁対照は登録側の既存の照合に委ねる。
- 第56回視能訓練士国家試験の問題と正答（SRC-6574）の公式本文の照合（問題番号・採点除外・正答訂正の有無）は未実施で、今後の回の裏づけ追加の際に残る。

### パートC（VB・VG）

- VB-006：Hirschberg 法の換算値（反射のずれ1mm当たり）は資料間で一致しない（伝統的な約15Δ/mm と、写真計測による約21Δ/mm など）。3点で一致しないため主張文には数値を入れていない。登録側で教科書本文の頁対照ができれば、換算値の扱いを再検討されたい。
- VB-007：大型弱視鏡の同時視スライドの絵柄の例（家と人物など）は SRC-7354 の本文の例示に基づく。国内の教科書（『視能学』第3版など）の本文の頁対照は未実施で、頁は書いていない。他の候補も同様に、教科書本文の頁対照は行っていない（本文を読めない教科書は点に数えていない）。
- VG-009：国内製剤の効能・効果・保険適用は添付文書で確認していないため、カードには書いていない。
- 全件：kokushi は依頼文で指定された対応づけを用いた。出題基準（令和9年版）の原典での項目単位の照合は未実施である。
- SRC-7355（Pateras & Tzamouranis 2020）は DOI・PMID がなく、小規模誌の総説である。VB-007 の主張の骨格は他の2点（SRC-7354・SRC-7356）でも確認できる範囲に限ってあるが、登録側で差し替え可能な本文資料があれば検討されたい。
- SRC-7376（McGee の成書の章）は版の確定が本文の表示（© 2017 Elsevier）までで、版次と発行年を書誌データベースで照合できていない。

### パートD（VW・VT）

- VT-006 の国内承認の確認方法：PMDA の承認情報（医療機器の承認検索）そのものの直接照会は、本担当の手段（公開ウェブ検索と本文取得）では完了できなかった。公開情報の範囲では、国内承認された弱視デジタル治療製品は見つからず、国内は開発・橋渡し研究段階の報告のみだったため、カードの uncertainty には「確認できなかった」と正直に書いた。登録側で PMDA の承認データベースを直接照会し、承認品目の有無を最終確認されたい。
- VW-005 の Morad ら 1999 と Hess ら 2001 の PMID は作成時に確認できず null としたが、独立検証で確認できたため出典表に記入した（Morad 10221802、Hess 11448720。DOI は原典・引用文献で確認）。
- CureSight の多国籍ランダム化試験（Scientific Reports）は本文を全文読めたが、著者一覧を原典の誌面で確定できなかったため出典登録を見送った（SRC-7388 は未使用）。VT-006 の裏づけは登録済みの2試験に限っている。
- 第56回視能訓練士国家試験（SRC-6574）は、今回の5カードでは裏づけに使わなかった。各カードの題材に対応する問題番号の特定と、採点除外・正答訂正の確認ができていないためであり、使う場合はその確認が前提になる。

## 4. 作らなかった候補

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| VT-007 視能訓練の効果判定と終了の判断 | 分割案の見込みは「視能訓練学の成書2点（出版社の異なるもの）の本文＋国試1点」だったが、本文を読める成書が手元になく、頁を書けない。本文を全文読める資料としては、輻湊不全に限った CITT 系統の追跡報告（治療後の改善の持続）はあるが、これは VT-008 の題材であり、視能訓練一般の「目標設定・効果判定・終了の判断」を同じ内容で述べる独立した資料は本文を読める形で3点そろわなかった。一般論の判定手順を1試験系統から書くことはしないため作らなかった。 |
| VT-009 家庭訓練の指導 | 分割案の見込みは成書2点＋国試1点だったが、VT-007 と同じく本文を読める成書がない。本文を読める臨床研究では、家庭訓練は輻湊不全の試験（CITT 系統）の中で施設訓練の補助または比較群として扱われているだけで、「自宅で行う訓練の指示と継続の支援」という指導の内容そのものを同じ形で述べた独立資料が3点そろわなかった。輻湊不全に限った家庭訓練の知見は VT-008 に含めた。一般の家庭訓練指導のカードは作らなかった。 |
| VO-006 視能訓練士の記録と情報提供（範囲の一部） | 当初想定の「記録」そのものは作れなかった。視能訓練士法（SRC-5453）の条文照合（VT1 で照合済みの範囲）では、視能訓練士自身に記録の作成・保存を義務づける規定は見当たらず、紹介の手続きを定めた一次資料も確認できなかったため、カードは医師の指示の下での業務・連携の義務（第18条の2）・チーム内の患者情報の共有（SRC-6104）という確認できる範囲に絞って作成した。 |

パートB（VF-005・VF-006、VN-006〜009）とパートC（VB-005〜008、VG-006〜010）は、担当候補の全件で3点を組めたため、作らなかった候補はありません。なおパートBでは、第56回国家試験（SRC-6574）の公式 PDF を作成作業中に直接確かめられなかったため、どのカードの点にも数えていません（公式本文を読める機会があれば VF-005・VN-009 の裏づけに1点追加できます）。

## 5. 納品前検証の記録（作成時）

### 機械チェック（最終ファイルに対して実施）

- カード 24 件を YAML としてパースでき、リポジトリのスキーマ（schema/fact.schema.json）照合でエラー 0 件でした。
- 全カードで condition.region が「日本」、condition.対象 が設定され、curriculum.core_curriculum が null、kokushi が依頼文指定の「視能訓練士国試R9 …」の値であることを確認しました。
- 出典表とカードの相互照合：カードが参照する SRC（主出典と、corroboration の文中の SRC トークンを含む）はすべて出典表にあり、出典表の全行がカードから使われています。「使うカード」欄はカード側から再計算した値と全件一致しました。
- 回内の DOI の重複はありません。新規出典の DOI は出典マスター（sources.yaml）に既存登録がないことを確認しました。
- YAML にアンカー・エイリアスはありません。欠番は VT-007・VT-009 で、理由は冒頭と §4 に明記しました。未使用の SRC 範囲は冒頭に明記しました。
- 保留中のカード（VN-002、VB-002、VB-003、VT-003、VT-005、LW-001）と同じ題材は作っていません。

### パートごとの検証メモ（本文確認の範囲と3点の組み立て）

#### パートA（VO・LW）

- SRC-7300（アデノウイルス結膜炎院内感染対策ガイドライン）：日本眼科学会サイトの PDF（第1章「感染防止と発症時の対策」、日本眼科学会雑誌 113巻1号 pp.26-29 相当）を全文読んだ。入院患者への対策（手指衛生、点眼方法と点眼薬の交換）、外来患者への対応（診察後の手洗い、涙液に触れるものの使い捨て、器具の消毒、専用診察台と待合の分離）、発症時の初動と感染制御部門・感染対策委員会との連携までを確認した。第2章以降は未読。
- SRC-7301（厚生労働省「医療安全対策のための医療法施行規則一部改正について」）：厚生労働省のページ本文を読み、改正の概要（病院・有床診療所の管理者に対する安全管理のための指針の整備・委員会の開催・職員研修の実施・事故報告等の改善方策の義務づけ）と省令の条文（第11条）を確認した。
- SRC-5453（視能訓練士法）：VT1 の作成時に e-Gov 現行版で照合された条文（第2条・第17条・第18条の2）を用いた。今回、e-Gov ページの本文抽出はできなかったため再照合はしていない（(d) 参照）。
- SRC-6104（チーム医療の推進について）：取りまとめの抜粋本文（福祉医療機構の資料 PDF に収載された抄）で、連携の取組（手順書・プロトコールによる役割分担の明確化、医療スタッフ間の患者情報の共有や日常的なコミュニケーションの推進）を確認した。
- SRC-3864（厚生労働省「障害福祉サービスの内容」）：ページ本文を通読し、サービスの体系、同行援護、自立訓練（機能訓練）、就労移行支援・就労継続支援・就労定着支援の各節を確認した。出典マスター（sources.yaml）で既存登録 SRC-3864 であることを DOI・タイトルで照合した（ライセンス表示欄はマスターで未登録だったため、出典表では厚生労働省ホームページの政府標準利用規約と書いた）。
- SRC-6571（ロービジョン関連用語ガイドライン）：日本ロービジョン学会サイトのガイドラインのページ本文（序と目次、用語の構成）を読んだ。本文は用語の定義が中心で、LW-005 では連携の枠組みの裏づけとしてのみ使った。
- SRC-7302（文部科学省「2. 特別支援教育の現状」）：ページ本文を通読し、学びの場の種類と対象障害種、少人数学級編制の各節を確認した。
- SRC-7303（中教審最終報告「センター的機能について」）：文部科学省サイトの本文を通読し、センター的機能の具体的内容（教員への支援、相談・情報提供、関係機関との連絡・調整など）の例示を確認した。
- 出典の重複確認：sources.yaml と VT1 の出典表を、タイトル・キーワード（同行援護、障害福祉サービス、特別支援教育、アデノウイルス、医療安全、ロービジョン）で検索した。再利用は SRC-5453・SRC-6104・SRC-3864・SRC-6571 で、新規は SRC-7300〜7303 を割り当てた（SRC-7304〜7319 は未使用）。

#### パートB（VF・VN）

どの資料の本文をどこまで読んだかと、候補ごとの3点の組み立てを記録する。共通事項として、書誌（著者・誌名・年・巻号・頁・DOI・PMID・PMCID）は NCBI E-utilities と Europe PMC の応答で照合し、sources.yaml と VT1 の出典表に同じ DOI・PMID の既存登録がないことを検索で確かめた（再利用の SRC-1266・SRC-6508 を除く）。

- VF-005（プリズム処方の計算）
  - 読んだ本文：Irsch 2015（PMC4502167 の全文。プリズムジオプターの定義と度への換算の節）、Bicas 2014（SciELO の全文。定義と換算式、1Δと1度の換算値）、Zou ら 2025（PMC11991568 の全文。要旨と、プリズムの置き方・材質で実効値がずれる本文）、Madrolu ら 2023（PMC10394263 の全文。Prentice の式 P＝cF の使い方）。
  - 3点の組み立て：定義と換算式は Irsch と Bicas の独立した2点で一致し、測定条件で実効値が変わる点は Zou、レンズの中心ずれによるプリズム効果の計算は Madrolu が担い、全体で3点を超える。数値（1Δの定義、1Δ＝およそ0.57度、1度＝およそ1.75Δ）は定義と換算式からのもので、2点の本文と一致する。
- VF-006（調節機能の検査と老視の評価）
  - 読んだ本文：Luo ら 2007（PMC2682368 の著者原稿の全文。調節力の定義と年齢低下）、Kaufman ら 2019（PMC6540935 の全文。調節幅の年齢変化と老視の現れ方）、Chrysanthopoulos ら 2026（PMC13102466 の総説の本文。プッシュアップ法・プッシュダウン法・マイナスレンズ法の進め方と方法間の差、Hofstetter の推定式と実測のずれ）。
  - 3点の組み立て：定義と加齢低下は Luo と Kaufman の独立した2点で一致し、測定法の進め方と方法による値の違いは Chrysanthopoulos が担う。一致しなかった数値（調節力がほぼゼロになる年齢）は書かず、uncertainty に残した。
- VN-006（視野検査の疾患別の読み方）
  - 読んだ本文：緑内障診療ガイドライン第5版（SRC-1266、既存登録。視野検査の項）、Vandersnickt ら 2024（PMC11811403 の系統的レビューの本文。緑内障の欠損パターンの総括）、Patel ら 2021（PMC8053434 の全文。視野欠損と病変部位の対応表と視路の解剖）、Glisson 2014（PMC10564022 の著者原稿の本文。視交叉病変の典型が両耳側半盲であること）。
  - 3点の組み立て：緑内障のパターンはガイドラインと Vandersnickt の2点、神経疾患のパターンは Patel と Glisson の2点で、それぞれ独立に一致を確認した。
- VN-007（屈折検査の機器別の操作手順）
  - 読んだ本文：Jorge ら 2005（Optom Vis Sci の全文 PDF。検影法とオートレフラクトメータと自覚的屈折の比較）、Cordero 2017（Community Eye Health Journal の全文。検影法の反射の見方と中和の進め方、検影器と試しレンズの扱い）、Prabakaran ら 2009（本文と抄録。就学前児の調節麻痺下での3方法の比較）。
  - 3点の組み立て：検影法の手順（同行・逆行・中和）は Cordero と Jorge、オートレフラクトメータの位置づけ（出発点、調節で近視寄り）は Jorge と Prabakaran で一致を確認した。作動距離の補正の数値は定義からの計算値として書いた。
- VN-008（コントラスト感度検査とグレア検査）
  - 読んだ本文：Pelli ら 1988（著者公開の原著 PDF の全文。視標表の設計と閾値の決め方）、Thayaparan ら 2007（PMC1955579 の全文。Pelli-Robson 表の構成と採点の進め方）、Williamson ら 1992（PMC504390 の全文。白内障でのグレア条件の追加とコントラスト感度の低下）、Pelli & Bex 2013（PMC3744596 の著者原稿。コントラスト感度測定の総説）。
  - 3点の組み立て：視標表の設計と採点は原著と Thayaparan の2点で一致し、グレアの評価と白内障での現れ方は Williamson が担い、測定法全体の位置づけは Pelli & Bex で補った。正常値の数値は3点で一致しなかったため書いていない。
- VN-009（心因性視覚障害・詐瞞を疑うときの検査法）
  - 読んだ本文：Bruce & Newman 2010（PMC2907364 の著者原稿の全文。機能性視覚障害は除外診断ではなく積極的な所見が必要なこと、器質的疾患の合併）、Ramsay ら 2024（PMC11306732 の全文と所見の表。霧視法の具体的な進め方）、Kini ら 2020（European Ophthalmic Review の全文。霧視法・プリズムなどの検査の進め方）。
  - 3点の組み立て：原則（積極的な所見が必要）は Bruce & Newman を主軸に3点とも同じ方向で、霧視法の進め方は Ramsay と Kini の2点で一致を確認した。レンズの度数の数値は資料に幅があったため書いていない。

#### パートC（VB・VG）

3点の数え方：CLAUDE.md §4 と依頼文のとおり、本文を読めた資料だけを数え、目次・章立て・シラバス・ウェブ解説・辞典・抄録のみの論文は数えていない。本文を読めない教科書は数えず、頁も書いていない。国家試験の問題と正答は裏づけと3点の1点までに限り、主出典にしていない。数値は3点で一致したものだけを主張文に入れた。

候補ごとの本文確認の範囲：
- VB-005：Read 2015（Eye の総説、PMC4330289 の本文。臨床用立体視検査の一覧表と単眼手がかりの議論まで）、Nabie ら 2019（PMC6388517 の本文。序文の単眼手がかりの記述と3検査の比較方法・結果）、Neupane ら 2024（PMC11161055 の本文。複数の立体視測定法の比較）の3点。
- VB-006：Tengtrisorn ら 2021（PMC8635364 の本文。Photo-Hirschberg 法と Krimsky 法の方法・結果・考察）、AAO PPP（SRC-1304、VT1 で登録済みの本文）、第56回視能訓練士国家試験（SRC-6574、厚生労働省公表。午前第70問の内容は公表問題で当たり、採点除外が午前第1問・第37問であることは合格発表資料で確認。第70問は採点除外に含まれない）の3点。換算値は3点で一致しなかったため数値を書いていない（(d) 参照）。
- VB-007：Kumar ら 2025（J Clin Ophthalmol Res の総説本文。機器の設計、Grade I 同時視・Grade II 融像・Grade III 立体視のスライドの使い方、診断への利用）、Pateras & Tzamouranis 2020（総説本文。構造、斜視角の他覚的・自覚的測定、融像範囲の測定）、Morya ら 2019（IntechOpen『Binocular Vision』の章の本文。同時視スライドによる他覚的・自覚的斜視角と網膜対応の評価）の3点。第56回国家試験の午前第33問（κ 角）は補助的な裏づけとして uncertainty に記録した。
- VB-008：Yoo ら 2017（PMC5436439 の本文。赤ガラス試験の位置づけと9つの基本注視方向での実施方法）、Iliescu ら 2017（PMC5710033 の本文。複視の評価。偽像は周辺側にあること、分離は麻痺筋の作用方向で最大になること、赤ガラス試験の有用性）、McGee『Evidence-Based Physical Diagnosis』第59章（Internet Archive の全文。複視へのアプローチの手順と赤ガラス試験による弱い筋の同定）の3点。Hess には触れていない。
- VG-006：Martin 2018 第1部（PMC5819094 の本文。細隙灯の構造、照明系と観察系、照明法と光束の使い分け）、Meyer 2025（PMC11885458 の本文。細隙灯の光学、光学切片と後方照明などの技法）、Jiménez-Villar ら 2024（PMC11551192 の本文。細隙灯が標準的な前眼部評価機器で、照明系と顕微鏡の2要素が独立に回転すること、光学切片の位置づけ）の3点。
- VG-007：Kadakia ら 2023（PMC10281622 の本文。A スキャン・B スキャン・UBM・ドプラの技術と応用、光学式との透過性と分解能の比較）、Raharja ら 2026（PMC13672910 の本文。超音波の原理、A スキャンの生体計測、混濁を透過して後眼部をみる適応）、Rabinowitz & Carrasco 2012（PMC3729571 の本文。標準化エコーグラフィは A スキャンと B スキャンの組み合わせであること）の3点。周波数の数値は資料間で一致しないため書いていない。
- VG-008：Martin 2018 第2部（PMC5859588 の本文。プラチド式ケラトスコピー、トポグラフィ、トモグラフィ）、Cavas-Martínez ら 2016（PMC4762162 の本文。トポグラフィの技術、円錐角膜の形態的特徴と評価指標）、Zhang ら 2021（PMC7853137 の本文。ケラトメータの測定範囲と円錐角膜の手がかり）の3点に、Kamiya ら 2021（PMC8520919 の本文。プラチド式トポグラフィのカラーコードマップの臨床利用）を裏づけとして加えた。
- VG-009：Littlewood ら 2019（PMC6736131 の本文。蛍光眼底造影の実施手順と励起・蛍光の波長、フィルターの原理）、Witkin & Salz 2015（PMC4411609 の本文。蛍光眼底造影の実施法）、Behboudi ら 2009（PMC3498860 の本文。副作用の重症度別の分類と頻度の位置づけ）、Marziali ら 2022（PMC9391385 の本文。小児での有害事象の内訳）の4点。
- VG-010：Chalam & Sambhav 2016（PMC4860994 の本文。OCTA の原理、蛍光眼底造影との比較、限界）、Anvari ら 2021（PMC8126744 の本文。アーチファクトの種類・頻度・対策の総説）、Borrelli ら 2019（PMC6513942 の本文。原理、毛細血管叢の層別の表示、解釈の注意点）の3点。論文が主軸の候補であり、本文を読める総説・論文だけで3点を組んだ。

出典の重複確認：新規出典27件はすべて、sources.yaml と VT1 の出典表を DOI・PMID で検索し、既存登録がないことを確認したうえで SRC-7350〜7376（このパートの割当範囲 SRC-7350〜7379 の内側）に割り当てた。書誌（著者・誌名・巻・頁）と PMID・PMCID・DOI は NCBI ID Converter と Crossref、PubMed の応答で照合した。ライセンスは PMC 本文の表示と Crossref の license 表示で確認し、CC BY は OPEN、CC BY-NC 系・CC 表示なしは RESTRICTED とした。

#### パートD（VW・VT）

3点の数え方は CLAUDE.md §4 のとおり（本文で確認、目次・ウェブ解説・辞典・抄録のみは数えない、数値は3点一致のときだけ）。

- VW-005：①Morad ら 1999（J AAPOS）— 全文 PDF で本文を通読（視力表全体・1行・単独視標の比較方法と結果、考察の「1行呈示は混み合いを減らすが消さず、呈示方法を記録して経過でそろえる」まで）。②Sen ら 2022（Eye、PMC8727565）— 本文を通読し「Clinical assessment」の混み合いの記述を確認。③Hess ら 2001（Vision Res）— 全文 PDF で要旨と序文を読み、弱視では単一文字視力が並列視力より良いことが crowding として知られる旨を確認。→ 3点成立。数値は一致しないため不記載。
- VW-006：①AAO Amblyopia PPP（SRC-1301、既存登録。VT1 で主出典として本文使用済み。不同視弱視の評価・屈折矯正第一の進め方）。②PEDIG 2006（PMC1790727）— 著者原稿の本文を通読（未治療の不同視弱視84例に最適屈折矯正のみを行い視力を追った方法と結果）。③Sen ら 2022 — 本文の不同視弱視の成り立ちと治療の項を確認。→ 3点成立。不同視の量的定義と解ける割合は3点一致の形にできず不記載。
- VW-007：①Joo ら 2020（PLoS One、PMC7323984、CC BY）— 本文を通読（TAC の手続き、再現性、視標視力との相関と低めに出ること、左右差と片眼弱視の検出）。②Huurneman & Boonstra 2016（BMC Ophthalmol、PMC5146813、CC BY）— 本文を通読（0〜3歳の標準は選好注視法、格子視力と認識視力の区別）。③Sen ら 2022 — 本文の乳児の固視評価（中心性・安定性・維持、眼の好み、遮閉への抵抗）の記述を確認。→ 3点成立。Teller らの原著は本文を読めなかったため数えていない。カードの枚数・検査距離などの数値は不記載。
- VT-006：分割案で「3点確認の対象ではない（承認情報と論文が主軸）」とされた候補。①Xiao ら 2022（Luminopia の第3相ランダム化試験）— 抄録と試験の枠組み（4〜7歳、二眼分離提示のデジタル治療を自宅で1日1時間・週6日＋眼鏡常用、対照は眼鏡のみ）を確認。本文の全文取得はできなかったため、主張は仕組みと結果の方向性に限った。②Wygnanski-Jaffe ら 2023（CureSight の多施設ランダム化非劣性試験）— 抄録に加え、学会（AAOpt）のフォローアップ報告 PDF と学術誌の論評 PDF で本文相当の内容（アイトラッキングとアナグリフによる二眼分離提示、遮閉法との非劣性、16週時点の結果）を確認。③CureSight 多国籍試験（Scientific Reports）— 本文を全文通読したが著者一覧を確定できず出典未登録（裏づけの点には数えていない）。国内承認：PMDA 承認情報の直接照会は未完了。公開検索では国内承認製品は見つからず、順天堂大学らの助成研究成果集（2025年）で VR 弱視訓練用プログラム医療機器が PMDA 相談・特定臨床研究の準備段階にあることを確認したため、uncertainty にその旨を書いた。
- VT-008：効果の主張のため臨床研究のみを根拠にした。①CITT 2008（Arch Ophthalmol、PMC2779032）— 著者原稿の本文を通読（9〜17歳221例、4群比較、施設での輻湊・調節訓練＋家庭強化が症状スコアで他群より改善）。②CITT-ART 2019（PMC6855327）— 本文を通読（輻湊近点・陽性融像性輻湊は訓練群が優位、症状スコアは両群同程度）。③Scheiman ら 2011（PMC3204163）— 本文を通読（調節機能の改善と1年後の維持）。→ 主張は3試験で共通する方向性に限し、数値は不記載。国試の正答は使っていない。
- VT-007・VT-009：確かめた資料は、本文を読める成書（視能学・視能訓練学の成書は本文未読のため点に数えられない）、CITT 系統の追跡報告（輻湊不全に限る）、ウェブ解説（点に数えない）。一般論として3点を組めず不作成（(c) 参照）。
- 出典の重複確認：新規候補11件すべての DOI を `data/sources/sources.yaml` と VT1 の出典表で検索し、既存登録がないことを確認した（SRC-1301 のみ既存再利用）。新規番号は SRC-7380〜7391 を使用し、SRC-7388 は未使用。

## 6. 納品前検証の記録（独立検証）

作成と分離して、最終ファイル自体を検証した（2026-12-07）。詳細は検証担当の記録による。

- 重大な食い違いはなかった。カード24件、スキーマ照合エラー0件、新規出典61件・再利用9件、欠番 VT-007・VT-009 は §4 と一致し、未使用 SRC 範囲（7304〜7319、7339〜7349、7377〜7379、7388、7392〜7399）の記述も再計算と完全一致した。PMID を持つ52件は NCBI 原典で全件照合し、題名・年・誌名・DOI・巻・頁に食い違いはなかった。ライセンスも PMC 本文・Crossref で実地確認し、source_class と矛盾はなかった。
- 軽微な修正として、PMID の補完漏れ4件を反映した：SRC-7300（19227929）、SRC-7331（29070929）、SRC-7380（10221802）、SRC-7382（11448720）。いずれも題名・DOI で同一論文であることを確認済みで、出典表に記入し、主出典の VO-005・VW-005 はカードの出典欄にも記入した。VW-005 の uncertainty の「確認できなかったため null」の記述も実態に合わせて直した。
- VT-006（弱視のデジタル治療）は、主張が海外2試験（Luminopia 第3相、CureSight 非劣性試験）の方向性に限られ、全文通読でないことが明記されていることを確認した。国内承認は検証側の公開情報調査でも見つからず記録は正確だが、PMDA データベース自体の直接照会は検証側でもできておらず、最終確認は §3 の申し送りどおり登録側に残る。
- 国試（SRC-6574）は VB-006・VB-007 の裏づけのみで主出典にはなっておらず、採点除外は厚労省の別紙原典で午前第1問・第37問と確認し、ファイルの記述と一致した。資料間で一致しない数値（Hirschberg 換算値、超音波の周波数、調節力がほぼゼロになる年齢、Pelli-Robson 正常値）は主張文に入っていない。VN-006 の主出典（SRC-1266 の視野の項）、VO-006 が視能訓練士法第18条の2の範囲に絞られていること、SRC-6508（Bicas 2014）の同定の正しさも確認した。
- 未解決（軽微）として残すもの：SRC-7338 の終了頁「31」は Crossref で確認できなかった。SRC-7330 の著者欄の表記（et al. の混入）も登録時に原典で整えられたい。

