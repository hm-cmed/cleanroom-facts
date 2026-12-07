# 視能訓練 第3陣（VT3）

分割案 `proposals/new_professions/BATCH3_PROPOSAL2_20261207.md` の視能訓練の部と依頼文 `docs/tasks/round_VT3_request.md` に基づく、視能訓練の事実カード第3陣です。対象の接頭辞は VO・VF・VN・VB・VG・VW・VT・LW です。

- 作成したカードは 24 件です（VO 2、VF 2、VN 3、VB 3、VG 4、VW 4、VT 3、LW 3）。受け入れ仕様の目標件数（12〜27件）の範囲内です。
- 作らなかった候補は VF-007（眼鏡レンズの頂点間距離換算とコンタクトレンズ度数への換算）で、本文を読める資料で3点を組めなかったため、番号は欠番にしました。理由は §4 にあります。
- 出典は新規 50 件、既存の再利用 12 件です。新規の出典番号は SRC-8100〜8199 の範囲で、8105〜8119、8134〜8149、8169〜8179、8192〜8199 は未使用です。
- 3点の組み立ては、教科書の本文ではなく、本文を全文読めた論文・ガイドライン・公的資料と、視能訓練士国家試験の問題と正答（第56回、既存登録 SRC-6574。VW-009・VW-010・VT-010 の裏づけに使用）で組みました。本文を読めない教科書は点に数えず、頁も書いていません。法令が主出典のカード（パートA）は、条文と政府公表資料の本文で主張の各要素を確認しました。
- 保留中の6件（VN-002・VB-002・VB-003・VT-003・VT-005・LW-001）と同じ題材は作っていません。参照のみとした大項目（I 基礎医学、II 視器の基礎）も作っていません。
- VT-010 は、分割案で題材を「視能訓練の効果判定に使う評価指標の整理」に狭めた条件付き候補で、論文2点と国試1点で3点が組めたため作成しました。「終了の判断」の手順は含めていません。

## 1. 出典表

### 再利用（既存の登録）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-1266 | Kiuchi Y, Inoue T, Shoji N, Nakamura M, Tanito M; Glaucoma Guideline Preparation Committee, Japan Glaucoma Society. The Japan Glaucoma Society guidelines for glaucoma 5th edition. Jpn J Ophthalmol. 2023;67(2):189-254 | 10.1007/s10384-022-00970-9 | 36780040 | 日本緑内障学会ガイドライン英語版（CC表示なし） | B | RESTRICTED | VN-012 |
| SRC-1301 | Cruz OA, Repka MX, Hercinovic A, Cotter SA, Lambert SR, Hutchinson AK, Sprunger DT, Morse CL, Wallace DK; American Academy of Ophthalmology Preferred Practice Pattern Pediatric Ophthalmology/Strabismus Panel. Amblyopia Preferred Practice Pattern. Ophthalmology. 2023;130(3):P136-P178 | 10.1016/j.ophtha.2022.11.003 | 36526450 | CC表示なし | B | RESTRICTED | VW-009、VW-011、VT-012 |
| SRC-1304 | Sprunger DT, et al.; American Academy of Ophthalmology Preferred Practice Pattern Pediatric Ophthalmology/Strabismus Panel. Esotropia and Exotropia Preferred Practice Pattern®. Ophthalmology. 2023;130(3):P179-P221 | 10.1016/j.ophtha.2022.11.002 | 36526451 | CC 表示なし | B | RESTRICTED | VW-008、VW-009、VW-010 |
| SRC-3864 | 厚生労働省. 障害福祉サービスの内容（厚生労働省ウェブサイト） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | LW-007 |
| SRC-5453 | 視能訓練士法（昭和46年法律第64号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | VO-007 |
| SRC-5816 | 医療法施行規則（昭和23年厚生省令第50号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | VO-008 |
| SRC-5865 | 医療法（昭和23年法律第205号、現行法） | null | null | 法令本文（著作権法第13条により著作権の目的とならない） | C | GOV_JP | VO-007、VO-008 |
| SRC-6574 | 厚生労働省. 第56回視能訓練士国家試験問題および正答（令和8年2月19日実施） | null | null | 厚生労働省ウェブサイト（政府標準利用規約） | B | GOV_JP | VW-009、VW-010、VT-010 |
| SRC-6960 | 道路交通法（昭和35年法律第105号、e-Gov 法令検索の現行本文） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LW-007 |
| SRC-6961 | 道路交通法施行令（昭和35年政令第270号、e-Gov 法令検索の現行本文） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LW-007 |
| SRC-7359 | Martin R. Cornea and anterior eye assessment with slit lamp biomicroscopy, specular microscopy, confocal microscopy, and ultrasound biomicroscopy. Indian J Ophthalmol. 2018;66(2):195-201 | 10.4103/ijo.IJO_649_17 | 29380757 | CC BY-NC-SA 3.0（Indian Journal of Ophthalmology） | B | RESTRICTED | VG-013 |
| SRC-7389 | Convergence Insufficiency Treatment Trial Study Group. Randomized clinical trial of treatments for symptomatic convergence insufficiency in children. Arch Ophthalmol. 2008;126(10):1336-1349 | 10.1001/archopht.126.10.1336 | 18852411 | Archives of Ophthalmology（CC表示なし。PMC に著者原稿 PMC2779032 を収載） | B | RESTRICTED | VB-011、VT-010、VT-011 |

### 新規

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-8100 | 道路交通法施行規則（昭和35年総理府令第60号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LW-008 |
| SRC-8101 | 学校保健安全法施行規則（昭和33年文部省令第18号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LW-009 |
| SRC-8102 | 学校保健安全法（昭和33年法律第56号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LW-009 |
| SRC-8103 | 身体障害者補助犬法（平成14年法律第49号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LW-007 |
| SRC-8104 | 千葉県警察. 適性試験（検査）の合格基準について（安全運転相談、千葉県警察ウェブサイト） | null | null | 政府標準利用規約に準ずる県公表資料（千葉県警察ホームページ） | B | GOV_JP | LW-008 |
| SRC-8120 | 日本コンタクトレンズ学会コンタクトレンズ診療ガイドライン編集委員会. コンタクトレンズ診療ガイドライン（第2版）. 日本眼科学会雑誌. 2014;118(7):557-591 | null | 25095674 | 日本眼科学会雑誌（CC表示なし。日本眼科学会のサイトで全文PDFを公開） | B | RESTRICTED | VF-008 |
| SRC-8121 | Rathi VM, Mandathara PS, Dumpati S. Contact lens in keratoconus. Indian J Ophthalmol. 2013;61(8):410-415 | 10.4103/0301-4738.116066 | 23925325 | CC BY-NC-SA 3.0（Indian Journal of Ophthalmology、PMC3775075） | B | RESTRICTED | VF-008 |
| SRC-8122 | Gustafson B, Whaley S, Giedd B, Montaquila S, Edwards B, Subbaraman LN. Short-Term Fit Assessment of a Novel Daily Disposable, Toric, Silicone Hydrogel Contact Lens. Clin Ophthalmol. 2022;16:3721-3730 | 10.2147/OPTH.S370151 | 36407500 | CC BY-NC 3.0（© 2022 Gustafson et al.、Dove Medical Press） | B | RESTRICTED | VF-008 |
| SRC-8123 | Almubrad TM, Ogbuehi KC. Clinical investigation of the effect of topical anesthesia on intraocular pressure. Clin Ophthalmol. 2007;1(3):305-309 | null | 19668485 | © 2007 Dove Medical Press Limited（PMC2701119） | B | RESTRICTED | VF-009 |
| SRC-8124 | Li N, Deng XG, He MF. Comparison of the Schirmer I test with and without topical anesthesia for diagnosing dry eye. Int J Ophthalmol. 2012;5(4):478-481 | 10.3980/j.issn.2222-3959.2012.04.14 | 22937509 | International Journal of Ophthalmology（CC表示なし。PMC3428545に収載） | B | RESTRICTED | VF-009 |
| SRC-8125 | Messmer EM. The pathophysiology, diagnosis, and treatment of dry eye disease. Dtsch Arztebl Int. 2015;112(5):71-82 | 10.3238/arztebl.2015.0071 | 25686388 | Deutsches Ärzteblatt International（PMC4335585。CC表示は本文で確認できなかったため RESTRICTED として扱う） | B | RESTRICTED | VF-009 |
| SRC-8126 | Wong SH, Plant GT. How to interpret visual fields. Pract Neurol. 2015;15(5):374-381 | 10.1136/practneurol-2015-001155 | 26141298 | Practical Neurology（BMJ、CC表示なし。誌のサイトで全文を公開） | B | RESTRICTED | VN-010 |
| SRC-8127 | Christoforidis JB. Volume of visual field assessed with kinetic perimetry and its application to static perimetry. Clin Ophthalmol. 2011;5:535-541 | 10.2147/OPTH.S18815 | 21573042 | © 2011 Christoforidis, Dove Medical Press（PMC3090309。本文の表示は noncommercial use のオープンアクセス表示で、CCの明記ではないため RESTRICTED として扱う） | B | RESTRICTED | VN-010 |
| SRC-8128 | Dersu I, Wiggins MN, Luther A, Harper R, Chacko J. Understanding Visual Fields, Part I; Goldmann Perimetry. J Ophthalmic Med Technol. 2006;2(2) | null | null | Journal of Ophthalmic Medical Technology（CC表示なし） | B | RESTRICTED | VN-010 |
| SRC-8129 | Tidbury LP, Czanner G, Newsham D. Fiat Lux: the effect of illuminance on acuity testing. Graefes Arch Clin Exp Ophthalmol. 2016;254(6):1091-1097 | 10.1007/s00417-016-3329-7 | 27106623 | CC BY 4.0（Graefe's Archive for Clinical and Experimental Ophthalmology、PMC4884565） | B | OPEN | VN-011 |
| SRC-8130 | Chen AH, Norazman FNN, Buari NH. Comparison of visual acuity estimates using three different letter charts under two ambient room illuminations. Indian J Ophthalmol. 2012;60(2):101-104 | 10.4103/0301-4738.90489 | 22446903 | CC BY-NC-SA 3.0（Indian Journal of Ophthalmology、PMC3339067） | B | RESTRICTED | VN-011 |
| SRC-8131 | International Organization for Standardization. ISO 8596:2017 Ophthalmic optics — Visual acuity testing — Standard and clinical optotypes and their presentation | null | null | ISO規格（CC表示なし。公開サンプルで輝度の条項を確認） | B | RESTRICTED | VN-011 |
| SRC-8132 | Medeiros FA, Weinreb RN, Moore G, Liebmann JM, Girkin CA, Zangwill LM. Integrating event- and trend-based analyses to improve detection of glaucomatous visual field progression. Ophthalmology. 2012;119(3):458-467 | 10.1016/j.ophtha.2011.10.003 | 22266109 | © American Academy of Ophthalmology（Elsevier、CC表示なし。PMC3710401に著者原稿を収載） | B | RESTRICTED | VN-012 |
| SRC-8133 | Wu Z, Medeiros FA. Comparison of Visual Field Point-Wise Event-Based and Global Trend-Based Analysis for Detecting Glaucomatous Progression. Transl Vis Sci Technol. 2018;7(4):20 | 10.1167/tvst.7.4.20 | 30159212 | CC BY-NC-ND 4.0（© 2018 The Authors） | B | RESTRICTED | VN-012 |
| SRC-8150 | Liebermann L, Hatt SR, Leske DA, Klaehn LD, Kramer AM, Holmes JM. Comparison of Methods for Measuring Cyclodeviation. Am J Ophthalmol. 2021;224:332-342 | 10.1016/j.ajo.2020.11.005 | 33253661 | American Journal of Ophthalmology（Elsevier、CC表示なし。PMC8213196 に著者原稿を収載） | B | RESTRICTED | VB-009 |
| SRC-8151 | Liebermann L, Leske DA, Hatt SR, Holmes JM. Test-retest variability of cyclodeviations measured using the double Maddox rod test. J AAPOS. 2018;22(2):146-148.e1 | 10.1016/j.jaapos.2017.09.010 | 29317291 | Journal of AAPOS（Elsevier、CC表示なし。PMC5916581 に著者原稿を収載） | B | RESTRICTED | VB-009 |
| SRC-8152 | Metsing TI, Mathebula SD. Comparative analysis of Modified Thorington to the prism cover, von Graefe and Maddox rod tests. Afr Vision Eye Health. 2022;81(1):a754 | 10.4102/aveh.v81i1.754 | null | CC BY 4.0 | B | OPEN | VB-009 |
| SRC-8153 | Manchandia AM, Demer JL. Sensitivity of the three-step test in diagnosis of superior oblique palsy. J AAPOS. 2014;18(6):567-571 | 10.1016/j.jaapos.2014.08.007 | 25459202 | © 2014 American Association for Pediatric Ophthalmology and Strabismus（PMC4268244 に著者原稿を収載） | B | RESTRICTED | VB-010 |
| SRC-8154 | Kono R, Okanobu H, Ohtsuki H, Demer JL. Absence of Relationship between Oblique Muscle Size and Bielschowsky Head Tilt Phenomenon in Clinically Diagnosed Superior Oblique Palsy. Invest Ophthalmol Vis Sci. 2009;50(1):175-179 | 10.1167/iovs.08-2393 | 18791177 | Investigative Ophthalmology & Visual Science（ARVO、CC表示なし。PMC2839068 に著者原稿を収載） | B | RESTRICTED | VB-010 |
| SRC-8155 | Souza-Dias CR, Goldchmit M, Moraes FP, Jampolsky A. The influence of body position on Bielschowsky's test. Arq Bras Oftalmol. 2014;77(2):88-90 | 10.5935/0004-2749.20140022 | 25076471 | Arquivos Brasileiros de Oftalmologia（SciELO 収載。CC 表示は本文で確認できなかったため RESTRICTED として扱う） | B | RESTRICTED | VB-010 |
| SRC-8156 | Vera J, Jiménez R, Cárdenas D, Redondo B, García JA. Visual function, performance, and processing of basketball players vs. sedentary individuals. J Sport Health Sci. 2020;9(6):587-594 | 10.1016/j.jshs.2017.05.001 | 33308808 | Journal of Sport and Health Science（Elsevier、PMC7749222。本文のライセンス表示は © 2019 Published by Elsevier B.V. on behalf of Shanghai University of Sport で、CC 表示を確認できなかったため RESTRICTED として扱う） | B | RESTRICTED | VB-011 |
| SRC-8157 | Wajuihian SO. Normative values for clinical measures used to classify accommodative and vergence anomalies in a sample of high school children in South Africa. J Optom. 2019;12(3):143-160 | 10.1016/j.optom.2018.03.005 | 29887298 | CC BY-NC-ND 4.0（Journal of Optometry、PMC6612036） | B | RESTRICTED | VB-011 |
| SRC-8158 | Sparrow JR, Yoon KD, Wu Y, Yamamoto K. Interpretations of Fundus Autofluorescence from Studies of the Bisretinoids of the Retina. Invest Ophthalmol Vis Sci. 2010;51(9):4351-4357 | 10.1167/iovs.10-5852 | 20805567 | © Association for Research in Vision and Ophthalmology（PMC2941175） | B | RESTRICTED | VG-011 |
| SRC-8159 | Calvo-Maroto AM, Cerviño A. Spotlight on fundus autofluorescence. Clin Optom (Auckl). 2018;10:25-32 | 10.2147/OPTO.S134637 | 30214339 | © 2018 Calvo-Maroto and Cerviño（Dove Medical Press、PMC6095574。CC の版までは本文で確認できなかったため RESTRICTED として扱う） | B | RESTRICTED | VG-011 |
| SRC-8160 | Gabai A, Veritti D, Lanzetta P. Fundus autofluorescence applications in retinal imaging. Indian J Ophthalmol. 2015;63(5):406-415 | 10.4103/0301-4738.159868 | 26139802 | CC BY-NC-SA 3.0（Indian Journal of Ophthalmology、PMC4501137） | B | RESTRICTED | VG-011 |
| SRC-8161 | Maslin JS, Barkana Y, Dorairaj SK. Anterior segment imaging in glaucoma: An updated review. Indian J Ophthalmol. 2015;63(8):630-640 | 10.4103/0301-4738.169787 | 26576519 | CC BY-NC-SA 3.0（Indian Journal of Ophthalmology、PMC4687188） | B | RESTRICTED | VG-012 |
| SRC-8162 | Kalev-Landoy M, Day AC, Cordeiro MF, Migdal C Optical coherence tomography in anterior segment imaging. Acta Ophthalmol Scand. 2007;85(4):427-430 | 10.1111/j.1600-0420.2007.00876.x | 17355288 | © Acta Ophthalmol Scand 2007（PMC2603270 に著者原稿を収載） | B | RESTRICTED | VG-012 |
| SRC-8163 | Avila M, Li Y, Song JC, Huang D High-speed Optical Coherence Tomography for Management after Laser in Situ Keratomileusis. J Cataract Refract Surg. 2006;32(11):1836-1842 | 10.1016/j.jcrs.2006.07.015 | 17081866 | Journal of Cataract and Refractive Surgery（CC表示なし。PMC1785111 に著者原稿を収載） | B | RESTRICTED | VG-012 |
| SRC-8164 | Vigueras-Guillén JP, van Rooij J, Engel A, Lemij HG, van Vliet LJ, Vermeer KA. Deep Learning for Assessing the Corneal Endothelium from Specular Microscopy Images up to 1 Year after Ultrathin-DSAEK Surgery. Transl Vis Sci Technol. 2020;9(2):49 | 10.1167/tvst.9.2.49 | 32884856 | CC BY-NC-ND 4.0（Translational Vision Science & Technology、PMC7445361） | B | RESTRICTED | VG-013 |
| SRC-8165 | Duman R, Tok Çevik M, Görkem Çevik S, Duman R, Perente İ. Corneal endothelial cell density in healthy Caucasian population. Saudi J Ophthalmol. 2016;30(4):236-239 | 10.1016/j.sjopt.2016.10.003 | 28003782 | Crown Copyright © 2016（Saudi Journal of Ophthalmology、PMC5161821） | B | RESTRICTED | VG-013 |
| SRC-8166 | Khorrami-Nejad M, Khodair AM, Khodaparast M, Babapour Mofrad F, Dehghanian Nasrabadi F. Comparison of the ocular ultrasonic and optical biometry devices in the different quality measurements. J Optom. 2023;16(4):284-295 | 10.1016/j.optom.2023.05.001 | 37567838 | CC BY 4.0（Journal of Optometry、PMC10518768。本文に CC BY license の明記を確認） | B | OPEN | VG-014 |
| SRC-8167 | Nakhli FR. Comparison of optical biometry and applanation ultrasound measurements of the axial length of the eye. Saudi J Ophthalmol. 2014;28(4):287-291 | 10.1016/j.sjopt.2014.04.003 | 25473345 | © 2014 Saudi Ophthalmological Society（PMC4250504、CC表示なし） | B | RESTRICTED | VG-014 |
| SRC-8168 | González-Godínez S, Saucedo-Urdapilleta R, Mayorquín-Ruiz M, Velasco-Barona C, Moragrega-Adame E, Domínguez-Varela IA, Gonzalez-Salinas R. Ocular biometry in dense cataracts: Comparison of partial-coherence interferometry, swept-source optical coherence tomography and immersion ultrasound. Indian J Ophthalmol. 2022;70(1):107-111 | 10.4103/ijo.IJO_854_21 | 34937218 | CC BY-NC-SA 4.0（Indian Journal of Ophthalmology、PMC8917608） | B | RESTRICTED | VG-014 |
| SRC-8180 | Buck D, Hatt SR, Haggerty H, Hrisos S, Strong NP, Steen NI, Clarke MP. The use of the Newcastle Control Score in the management of intermittent exotropia. Br J Ophthalmol. 2007;91(2):215-218 | 10.1136/bjo.2006.097790 | 17020901 | © 2007 BMJ Publishing Group（PMC1857598 に全文収載、CC表示なし） | B | RESTRICTED | VW-008 |
| SRC-8181 | Mohney BG, Cotter SA, Chandler DL, Holmes JM, Wallace DK, Yamada T, Petersen DB, Kraker RT, Morse CL, Melia BM, Wu R; Pediatric Eye Disease Investigator Group. Three-Year Observation of Children 3 to 10 Years of Age with Untreated Intermittent Exotropia. Ophthalmology. 2019;126(9):1249-1260 | 10.1016/j.ophtha.2019.01.015 | 30690128 | Ophthalmology（Elsevier、CC表示なし。PMC6660425 に著者原稿を収載） | B | RESTRICTED | VW-008、VT-010 |
| SRC-8182 | Sreelatha OK, Al-Marshoudi HA, Mameesh M, Al Zuhaibi S, Ganesh A. Accommodative esotropia: An outcome analysis from a tertiary center in Oman. Oman J Ophthalmol. 2022;15(3):274-278 | 10.4103/ojo.ojo_80_22 | 36760956 | CC BY-NC-SA（© 2022 Oman Journal of Ophthalmology） | B | RESTRICTED | VW-009 |
| SRC-8183 | Kothari M, Manurung F, Paralkar S. Use of atropine to predict the accommodative component in esotropia with hypermetropia. Indian J Ophthalmol. 2011;59(6):487-490 | 10.4103/0301-4738.86319 | 22011495 | CC BY-NC-SA（Indian Journal of Ophthalmology） | B | RESTRICTED | VW-009 |
| SRC-8184 | Alrasheed SH, Challa NK, Aljohani S, Almutairi NM, Alnawmasi MM. Effectiveness of treatment modalities for childhood esotropia: a systematic review. PeerJ. 2025;13:e19584 | 10.7717/peerj.19584 | 40538735 | CC BY 4.0（PeerJ、PMC12178246） | B | OPEN | VW-010 |
| SRC-8185 | Holmes JM, Melia M, Bradfield YS, Cruz OA, Forbes B; Pediatric Eye Disease Investigator Group. Factors associated with recurrence of amblyopia on cessation of patching. Ophthalmology. 2007;114(8):1427-1432 | 10.1016/j.ophtha.2006.11.023 | 17363058 | Ophthalmology（Elsevier、CC表示なし。PMC2384230 に著者原稿を収載） | B | RESTRICTED | VW-011 |
| SRC-8186 | Pediatric Eye Disease Investigator Group. Risk of amblyopia recurrence after cessation of treatment. J AAPOS. 2004;8(5):420-428 | 10.1016/S1091853104001612 | 15492733 | Journal of AAPOS（Elsevier、CC表示なし） | B | RESTRICTED | VW-011 |
| SRC-8187 | Park SH. Current Management of Childhood Amblyopia. Korean J Ophthalmol. 2019;33(6):557-568 | 10.3341/kjo.2019.0061 | 31833253 | CC BY-NC 3.0（Korean Journal of Ophthalmology、PMC6911788） | B | RESTRICTED | VW-011 |
| SRC-8188 | Scheiman M, Kulp MT, Cotter SA, Lawrenson JG, Wang L, Li T. Interventions for convergence insufficiency: a network meta-analysis. Cochrane Database Syst Rev. 2020;12:CD006768 | 10.1002/14651858.CD006768.pub3 | 33263359 | © 2020 The Cochrane Collaboration. Published by John Wiley & Sons, Ltd.（PMC8092638 に全文収載、CC表示なし） | B | RESTRICTED | VT-011 |
| SRC-8189 | Shivani, Saini SK, Duggal M, Raj S, Kaur S. Nurse-led counselling programme on the adherence to eye patch application among children with amblyopia: a randomised control trial. BMJ Open Ophthalmol. 2024;9(1):e000834 | 10.1136/bmjophth-2021-000834 | null | CC BY-NC 4.0（BMJ Open Ophthalmology、PMC11149116） | B | RESTRICTED | VT-012 |
| SRC-8190 | Dixon-Woods M, Awan M, Gottlob I. Why is compliance with occlusion therapy for amblyopia so hard? A qualitative study. Arch Dis Child. 2006;91(6):491-494 | 10.1136/adc.2005.090373 | 16531452 | © 2006 BMJ Publishing Group & Royal College of Paediatrics and Child Health（PMC2082779 に全文収載） | B | RESTRICTED | VT-012 |
| SRC-8191 | Aljohani S, Wang J, Scheiman M, Tan QQ, Xu H, Almutairi N, Alshammeri S. The Feasibility of an Educational Cartoon Video for Improving Adherence with Amblyopia Treatment in Children. Clin Ophthalmol. 2023;17:1639-1646 | 10.2147/OPTH.S415892 | 37309368 | CC BY-NC 3.0（Clinical Ophthalmology、Dove Medical Press、PMC10257930） | B | RESTRICTED | VT-012 |

## 2. カード

```yaml
- id: VO-007
  domain: VO
  subdomain: 検査・訓練の場での患者への説明と同意の支援
  assertion:
    plain_statement_ja: 医療を提供するに当たっては、医師、歯科医師、薬剤師、看護師その他の医療の担い手が、適切な説明を行い、医療を受ける者の理解を得るよう努めなければならないとされている（医療法第1条の4第2項）。視能訓練士も医療の担い手の一員であり、その業務は医師の指示の下に行われ（視能訓練士法第17条）、業務を行うに当たっては医師その他の医療関係者との緊密な連携を図り、適正な医療の確保に努めなければならない（同法第18条の2）。この枠組みの中で、検査・訓練の場での視能訓練士の役割は、自分が行う検査や訓練について、その目的と進め方を患者が理解できるように説明し、理解の程度を確かめながら進めることと、診断や治療方針そのものについての説明や同意の取得が必要な場面では、患者の疑問や不安を指示を出した医師の説明へつなぐことである。説明と同意は医師だけの仕事ではなく担い手全体の責務として位置づけられるが、同意の前提となる診断・治療の説明の主体は医師であり、視能訓練士の説明はその橋渡しとして機能する。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 説明と同意は医師だけが行うものと思われがちだが、医療法は医療の担い手全体に適切な説明と理解を得る努力を求めており、検査を行う視能訓練士にも自分の検査・訓練についての説明が求められる。反対に、視能訓練士が診断や治療方針の同意を単独で取るものではない。
  provenance:
    source_ref: SRC-5865
    source: 医療法（昭和23年法律第205号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/323AC0000000205
    source_license: 法令本文（著作権法第13条により著作権の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5453（視能訓練士法。業務は医師の指示の下に行われること（第17条）と、医師その他の医療関係者との緊密な連携を図り適正な医療の確保に努めること（第18条の2））
  uncertainty: 出典内の位置：医療法第1条の4第2項（医療の担い手は、医療を提供するに当たり、適切な説明を行い、医療を受ける者の理解を得るよう努めなければならない）。同項は努力義務の規定であり、説明の具体的な項目（疾患名・予後・代替案など）や同意書の形式は条文には定められていないため、本カードでは書かなかった。視能訓練士法には「説明」や「橋渡し」を直接定めた規定はないため、視能訓練士の役割の部分は、医師の指示の下での業務（第17条）と連携の義務（第18条の2）という確認できる規定の範囲での位置づけとして書いた。連携の総論は VO-004、記録と情報提供は VO-006 が担い、本カードは説明と同意の支援に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 IV 視能訓練士の役割と義務
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VO-008
  domain: VO
  subdomain: 医療機器の安全管理と検査機器の保守点検
  assertion:
    plain_statement_ja: 病院や診療所などの管理者は、医療機器に係る安全管理のための体制の確保に係る措置として、医療機器の安全使用のための責任者（医療機器安全管理責任者）を配置し、従業者に対する医療機器の安全使用のための研修を実施し、医療機器の保守点検に関する計画を策定して保守点検を適切に実施し、医療機器の安全使用のために必要となる情報の収集その他の改善のための方策を実施しなければならない（医療法第6条の12、医療法施行規則第1条の11第2項第3号）。眼科の検査機器もこの枠組みの対象であり、日常点検を含む保守点検は、思いつきで行うものではなく、策定された保守点検計画に位置づけて実施するものとして扱われる。視能訓練士は、検査機器を使う従業者として、この体制の中で研修を受け、計画に沿った点検と、異常や安全に関わる情報の収集・共有に関わる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 検査機器の点検は機器が故障したときに行えばよいと思われがちだが、医療法施行規則は保守点検に関する計画の策定と計画に基づく適切な実施を管理者の措置として求めており、点検は計画に位置づけられた日常的な業務である。
  provenance:
    source_ref: SRC-5816
    source: 医療法施行規則（昭和23年厚生省令第50号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5865（医療法第6条の12。病院等の管理者は、医療機器の安全使用のための責任者の配置など、厚生労働省令で定める医療機器に係る安全管理のための体制の確保に係る措置を講じなければならないとする根拠規定）
  uncertainty: 出典内の位置：医療法施行規則第1条の11第2項第3号（イ 責任者の配置、ロ 従業者への研修、ハ 保守点検に関する計画の策定及び保守点検の適切な実施、ニ 情報の収集その他の改善のための方策）。条文は個別の眼科検査機器の機種名や点検の間隔・項目を定めていないため、機種ごとの点検項目や頻度は本カードでは書かず（各機器の添付文書・取扱説明書と施設の計画による）、制度の枠組みと日常点検の位置づけに限った。医療機器安全管理責任者の資格要件の細目は厚生労働省の通知で示される運用事項であり、本カードでは扱わない。感染対策と医療安全の体制の総論は VO-005 が担い、本カードは機器の安全管理に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 IV 視能訓練士の役割と義務
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VF-008
  domain: VF
  subdomain: コンタクトレンズの種類とフィッティング評価
  assertion:
    plain_statement_ja: コンタクトレンズには、硬質材料のハードコンタクトレンズ（ガス透過性ハードレンズを含む）と、含水性材料のソフトコンタクトレンズ（ハイドロゲルとシリコーンハイドロゲル）などがあり、角膜乱視や角膜形状異常への強さ、装用感、酸素透過性などの特徴が異なるため、眼の状態と用途に合わせて選ぶ。処方は、トライアルレンズを実際に装用させてフィッティングを確かめてから決めるもので、見る点は、レンズが角膜の中心に保たれているか（センタリング）、瞬目や眼球運動に伴うレンズの動きが適度か、固着していないかである。ハードレンズでは、レンズ後面と角膜の間の涙液の状態をフルオレセインパターンで中央部・中間周辺部・最周辺部に分けて評価し、レンズの動きに伴う涙液交換の良さも合わせてみる。ソフトレンズでは、角膜輪部を常に覆っているか、上方視や瞬目で輪部が露出するような緩さ（ルーズ）がないか、下眼瞼越しにレンズを軽く押し上げるプッシュアップで滑らかに動くかを確認する。動きがなさすぎる固着も、動きすぎる緩さも、どちらも適正なフィッティングではない。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: レンズの種類は度数だけで決まると思われがちだが、角膜の形や乱視の性質、装用感との兼ね合いで種類が変わり、処方はトライアルレンズの実際の動きと中心保持を確かめて決めるものである。
  provenance:
    source_ref: SRC-8120
    source: 日本コンタクトレンズ学会コンタクトレンズ診療ガイドライン編集委員会. コンタクトレンズ診療ガイドライン（第2版）. 日本眼科学会雑誌. 2014;118(7):557-591
    doi: null
    pmid: '25095674'
    pmcid: null
    url: https://www.nichigan.or.jp/Portals/0/resources/member/guideline/contact_lens2_5.pdf
    source_license: 日本眼科学会雑誌（CC 表示なし。日本眼科学会のサイトで全文 PDF を公開）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8121（Rathi ら 2013。ガス透過性ハードレンズ、ソフト・トーリックソフト、ハイブリッド、強膜レンズなどの選択肢があり、フィッティングの基本パラメータはレンズ径・ベースカーブ・度数で、静的・動的なフィットを装用後に評価すること）、SRC-8122（Gustafson ら 2022。トーリックソフトレンズの装用評価で、レンズのセンタリング、瞬目に伴う動き・振れ、安定するまでの時間を実際に測って判定したこと）
  uncertainty: 出典内の位置：主出典の第4章（レンズの種類と用途）と第5章（処方。ハードレンズのフルオレセインパターンの部位別判定と涙液交換、ソフトレンズのセンタリング・動き・プッシュアップの確認）。ベースカーブの選び方の具体的な加算量（ハードレンズで角膜曲率半径への加算、ソフトレンズで弱主経線値よりフラットにする量）は主出典に記載があるが、他の2点では同じ数値を確認できなかったため、カードには数値を書かなかった。角膜形状の測定そのもの（ケラトメータ・角膜形状解析の読み方）は VG-008 が担うため本カードでは扱わない。国家試験の問題と正答は、個別の問題番号を原典で特定できなかったため点に数えていない。
  curriculum:
    kokushi: 視能訓練士国試R9 V 視能矯正と生理光学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VF-009
  domain: VF
  subdomain: 検査に影響する点眼薬の確認
  assertion:
    plain_statement_ja: 散瞳薬・調節麻痺薬以外の点眼薬も、検査の結果を変えることがあるため、何を点眼した後かを確かめてから検査値を読む。表面麻酔薬（プロパラカイン、オキシブプロカインなど）は接触式眼圧測定の前提になる薬だが、点眼後に測った眼圧は点眼前より小さく出ることがあり、麻酔薬そのものが眼圧値を下げ側に寄せる可能性を念頭に置く。涙液の検査では、表面麻酔をしてから行うシルマー試験は、麻酔なしで行う場合より濡れ長が短く出る。麻酔の有無で測っている涙液の成分（反射性の分泌を含むかどうか）が変わるため、麻酔ありとなしの値を同じ物差しで比べない。染色に使うフルオレセインは、涙液層を染めて涙液層破壊時間（BUT）を測ったり、角膜・結膜の上皮障害を染め出したりするための薬で、BUT の測定は表面麻酔なしでフルオレセインを入れて行うのが手順とされる。点眼の順番も結果に影響するため、涙液や眼表面の検査は、点眼で状態が変わる前の所見から先に取る進め方を意識する。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 点眼薬で検査に影響するのは散瞳薬だけと思われがちだが、表面麻酔薬は眼圧値とシルマー試験の値を変え、フルオレセインは涙液検査そのものの測定条件になるため、点眼の有無と種類を確認せずに値は読めない。
  provenance:
    source_ref: SRC-8123
    source: Almubrad TM, Ogbuehi KC. Clinical investigation of the effect of topical anesthesia on intraocular pressure. Clin Ophthalmol. 2007;1(3):305-309
    doi: null
    pmid: '19668485'
    pmcid: PMC2701119
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2701119/
    source_license: © 2007 Dove Medical Press Limited（PMC2701119）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8124（Li ら 2012。0.5%プロパラカインによる表面麻酔後のシルマーI試験は麻酔なしより濡れ長が有意に短く、陽性率が高くなったこと）、SRC-8125（Messmer 2015。フルオレセインによる涙液層破壊時間は表面麻酔なしで測ること、フルオレセイン等の染色で眼表面の障害を評価すること、ドライアイ検査の実施順序）
  uncertainty: 出典内の位置：SRC-8123 の本文（正常者120人で、プロパラカイン0.5%とオキシブプロカイン0.4%の1滴点眼後2分・5分に、非接触眼圧計で測った眼圧が点眼前より有意に下がったこと。対照の人工涙液では変化なし）。眼圧低下の大きさは対象が若年正常者で測定機器も非接触式であり、資料間で一致する代表値を確認できなかったため、カードには低下量の数値を書かなかった。眼底検査への影響（染色薬の眼底観察への干渉など）は、本文で3点を組めなかったため本カードでは扱わない。散瞳薬・調節麻痺薬は VF-004 が担うため対象外とした。添付文書は根拠にしていない。国家試験の問題と正答は、個別の問題番号を原典で特定できなかったため点に数えていない。
  curriculum:
    kokushi: 視能訓練士国試R9 III 眼薬理学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VN-010
  domain: VN
  subdomain: 動的量的視野検査（Goldmann視野計）の進め方と読み方
  assertion:
    plain_statement_ja: Goldmann 視野計による動的量的視野検査は、白色の半球ドームの中心に片眼を置き、中心の固視標を見続ける被検者に、検者が周辺の見えていない領域から中心へ向けて光視標を動かし、被検者が初めて見えた時点で合図（ブザー）してもらい、その位置を記録用紙にプロットしていく手動の動的検査である。非検眼は遮閉する。視標の大きさと明るさを変えながら複数の方向から同じ操作を繰り返し、同じ視標で見えた点をつないだ線がイソプター（等感度線）になる。視標は3文字の記号で表し、最初のローマ数字（I〜V）が大きさ、次の数字（1〜4）が明るさ、最後の英字（a〜e）が明るさの細かい段階を示す（例：V4e、I2e）。通常は、最も大きく明るい視標で周辺のイソプターを、弱い視標で中心側のイソプターを描き、盲点と暗点の縁も、見えない領域から見える領域へ視標を動かして描く。記録の読み方では、イソプターが滑らかで間隔がそろっているか、線が交差していないか（交差は信頼できない記録のサイン）、盲点の大きさと位置、中心部の静的検査の結果、固視や注意力についての検者のコメントを合わせて確認する。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: イソプターは視野の輪郭を1本描けばよいと思われがちだが、視標の大きさと明るさを変えた複数のイソプターで感度の丘の形を表すもので、線の交差や間隔の異常は記録の信頼性や病態を読む手がかりになる。
  provenance:
    source_ref: SRC-8126
    source: Wong SH, Plant GT. How to interpret visual fields. Pract Neurol. 2015;15(5):374-381
    doi: 10.1136/practneurol-2015-001155
    pmid: '26141298'
    pmcid: null
    url: https://pn.bmj.com/content/15/5/374
    source_license: Practical Neurology（BMJ、CC表示なし。誌のサイトで全文を公開）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8127（Christoforidis 2011。Goldmann 視野計で I4e、I3e、I2e、I1e の視標を用いて動的検査を行い、各イソプターの範囲で視野を量的に表したこと）、SRC-8128（Dersu ら 2006。周辺は I4e、中心は I2e が常用の視標であること、視標を見えない領域から見える領域へ動かしてイソプターを描く手順、中心30度では年齢に応じた加入を入れた矯正レンズを使うこと）
  uncertainty: 出典内の位置：SRC-8126 の「Goldmann field test」と「Interpreting the Goldmann field test」の節（固視距離、視標記号の読み方、慣例として3本のイソプターを描くこと、イソプターの交差は信頼できないこと）。視標を動かす速さは SRC-8128 のみに具体的な幅の記載があり、他の資料で一致を確認できなかったため、カードには速さの数値を書かなかった。正常視野の広がりの角度（鼻側・耳側・上方・下方）は SRC-8126 に記載があるが、本カードは手順と記録の読み方に絞ったため数値は入れなかった。静的量的視野検査は VN-003、疾患別のパターンは VN-006 が担う。国家試験の問題と正答は、個別の問題番号を原典で特定できなかったため点に数えていない。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（視野検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VN-011
  domain: VN
  subdomain: 視力検査の測定条件
  assertion:
    plain_statement_ja: 視力の値は、測る条件が変わると同じ眼でも変わるため、条件をそろえて測ることが前提になる。視力表の明るさ（照度・輝度）が変わると視力値は動き、照度が上がる範囲では視力は良く出て、近視性のぼけがある眼ではその影響が大きくなる。国際規格（ISO 8596）では、視標の周囲の背景輝度は80〜320 cd/m2の範囲（推奨は200 cd/m2）とされ、視標そのものの輝度は背景の15%以下、視野内にグレア源がないことが条件とされる。使う視力表の種類によっても値は異なり、表を替えた測定値はそのまま比べられない。検査距離は視標の大きさの前提になっているため、決められた距離で測り、距離を変えた場合はその補正や記録が必要になる。単眼視力は他眼を遮閉して片眼ずつ測るもので、遮閉が不十分だと他眼で見た値が混ざる。したがって、経過を比べる視力測定では、表の種類、明るさ、距離、遮閉と矯正の条件を前回とそろえ、条件が違った場合はその旨を記録に残す。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 視力値は眼だけの性質で決まると思われがちだが、表の明るさや種類、距離、遮閉の条件でも値が動くため、条件の違う測定値をそのまま経過比較に使うことはできない。
  provenance:
    source_ref: SRC-8129
    source: 'Tidbury LP, Czanner G, Newsham D. Fiat Lux: the effect of illuminance on acuity testing. Graefes Arch Clin Exp Ophthalmol. 2016;254(6):1091-1097'
    doi: 10.1007/s00417-016-3329-7
    pmid: '27106623'
    pmcid: PMC4884565
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4884565/
    source_license: CC BY 4.0（Graefe's Archive for Clinical and Experimental Ophthalmology、PMC4884565）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-8130（Chen ら 2012。3種類の文字視力表で値が異なり表の種類が値の差の要因になったこと、室内照明の有無の条件をそろえて比較したこと）、SRC-8131（ISO 8596:2017。背景輝度80〜320 cd/m2・推奨200 cd/m2、視標の輝度は背景の15%以下、グレア源を視野内に置かないこと）
  uncertainty: 出典内の位置：SRC-8129 の本文（照度を50〜8000ルクスの範囲で変えると視力が動き、照度の対数1単位の変化で0.06 logMARの変化、近視性のぼけで影響が増すこと。ただしこの数値は本研究の条件での値であり、他の資料で同じ値を確認できなかったためカードには入れなかった）。SRC-8131 の輝度の数値（80〜320 cd/m2）は規格の公開サンプルで条項（4.6 Luminance）を読んで確認したもので、規格本文全体の購入確認は登録側への申し送りとする。日本の臨床で標準とされる検査距離（5メートル）そのものは、本パートで読んだ3点の本文では共通の根拠を確認できなかったため、カードには距離の数値を書かず、距離が視標の前提である旨にとどめた。視力値の表記間の読み替えは VN-001、心因性を疑うときの検査は VN-009 が担う。国家試験の問題と正答は、個別の問題番号を原典で特定できなかったため点に数えていない。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（視力検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VN-012
  domain: VN
  subdomain: 視野検査による緑内障の進行判定
  assertion:
    plain_statement_ja: 緑内障の視野の進行判定には、大きく分けてイベント解析とトレンド解析の2つの考え方がある。イベント解析は、ベースラインの検査と比べて、感度の低下があらかじめ決めた基準を超えた測定点があるかどうかで、進行が起きたかどうかを判定する方法で、Humphrey 視野計の Guided Progression Analysis（GPA）がその代表である。GPA では、ベースラインから有意に悪化した点が、連続する2回の検査で再現されれば「進行の可能性あり」、3回連続で再現されれば「進行の可能性が高い」と段階づけて表示される。トレンド解析は、MD（mean deviation）や VFI（visual field index）などの指標の経時的な傾き（1年あたりの変化量）を回帰で求め、悪化の速さそのものを量として示す方法である。イベント解析は「起きたかどうか」は示すが速さは示さず、トレンド解析は速さを示す代わりに十分な回数の検査がそろうまで傾きが安定しないため、両者は補い合う関係にあり、判定では一方だけに頼らず、検査の信頼性と再現性を確認しながら合わせ読む。緑内障診療ガイドラインでも、視野は緑内障の病期と進行の評価に用いる検査として位置づけられている。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 進行判定は1回の視野の悪化で決められると思われがちだが、視野には測定ごとのばらつきがあるため、イベント解析では悪化の再現が連続する検査で確認されることを段階の条件とし、トレンド解析では複数回の検査から傾きを求める。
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
    corroboration: SRC-8132（Medeiros ら 2012。イベント解析はベースラインとの差が基準を超えたかどうかで進行の有無を判定し GPA がその方法であること、トレンド解析は VFI の傾きで変化の速さを求めること、両者を統合する方法が単独より良かったこと）、SRC-8133（Wu & Medeiros 2018。GPA の「進行の可能性あり」は2回連続、「進行の可能性が高い」は3回連続で有意な変化が再現される段階であること、MD と VFI による全体のトレンド解析と特異度をそろえると検出能は同程度だったこと）
  uncertainty: 出典内の位置：主出典は緑内障診療ガイドライン第5版（SRC-1266）の視野検査の項で、視野が病期・進行の評価に用いられる位置づけを確認した。イベント解析とトレンド解析の定義そのものは SRC-8132 と SRC-8133 の本文で一致を確認した。進行とみなす傾きの具体的なカットオフ値（1年あたりの VFI 低下幅など）は資料によって基準が異なり3点で一致しなかったため、カードには書かなかった。VN-006 は進行判定の基準を範囲外としており、本カードがその残りを担う。緑内障の検査の診断精度は EY-029 を参照する。国家試験の問題と正答は、個別の問題番号を原典で特定できなかったため点に数えていない。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（視野検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VB-009
  domain: VB
  subdomain: Maddox杆試験による眼位の測定
  assertion:
    plain_statement_ja: Maddox杆試験は、片眼の前に平行な円柱レンズを並べたMaddox杆を置き、点光源を見せる自覚的な眼位測定法である。杆を通した眼には点光源が杆の溝と垂直な方向の線（ストリーク）として見え、他眼には点として見えるため、両眼の像が似なくなり融像が働かなくなる。その状態で、線が点光源の上を通るかどうかで、その経線方向の偏位の有無を読み、ずれている場合は線と点が重なるまでプリズムを加えて偏位量を定量する。水平偏位をみるときは線が縦になる向きに、垂直偏位をみるときは線が横になる向きに杆を置く。両眼に杆を置く二重Maddox杆試験では、2本の線が水平にそろうよう試視力表のつまみを回してもらい、線の傾きから回旋偏位（内方・外方回旋のずれ）を度で測る。この試験は融像を外した状態での自覚的な偏位を測るものであり、結果は患者の応答に基づく。斜位か斜視かの区別は本試験だけではできないため、遮閉試験などの他覚的な所見と組み合わせて解釈する。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: Maddox杆試験で斜位と斜視を区別できると思われがちだが、本試験は融像を外した状態の自覚的な偏位量を測るもので、斜位・斜視の区別は遮閉試験と組み合わせて行う。また、杆の溝の方向に線が見えると思われがちだが、線は溝と垂直な方向に現れる。
  provenance:
    source_ref: SRC-8150
    source: Liebermann L, Hatt SR, Leske DA, Klaehn LD, Kramer AM, Holmes JM. Comparison of Methods for Measuring Cyclodeviation. Am J Ophthalmol. 2021;224:332-342
    doi: 10.1016/j.ajo.2020.11.005
    pmid: '33253661'
    pmcid: PMC8213196
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8213196/
    source_license: American Journal of Ophthalmology（Elsevier、CC表示なし。PMC8213196 に著者原稿を収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8151（Liebermann ら 2018。二重Maddox杆試験の手順：試視力枠に右眼は赤・左眼は白のレンズを入れ、わざとずらした線を患者自身が水平にそろえ、両眼の合計を正味の回旋偏位として度で読む）、SRC-8152（Metsing & Mathebula 2022。Maddox杆試験は融像を外した（解離した）斜位を自覚的に測る方法で、プリズム遮閉試験や von Graefe 法など他の測定法と比較された研究）
  uncertainty: 3点の組み立て：Liebermann ら 2021（SRC-8150、本文で単・二重Maddox杆は感覚適応や回旋融像を含む患者の知覚を反映する自覚的測定であり、二重Maddox杆の手順［0.3mの光源、右眼に赤・左眼に白のレンズ、線が水平になるまで調整し度で読む］と単Maddox杆の手順を確認）、Liebermann ら 2018（SRC-8151、本文）、Metsing & Mathebula 2022（SRC-8152、本文で解離した近見水平斜位の測定法としてMaddox杆試験をプリズム遮閉試験等と比較）の3点で、自覚的測定であることと手順の骨格の一致を確かめた。水平・垂直偏位での杆の向き（溝を水平にすると縦の線で水平偏位を、溝を垂直にすると横の線で垂直偏位をみる）は、3点の論文本文では手順として明示されなかったため、主張文では「線が縦になる向き／横になる向き」という結果側の表現にとどめた。二重Maddox杆の再測定で実変化とみなす目安（5度以上）は SRC-8151 の単一資料の結果であるため主張文には書かなかった。回旋偏位の測定距離（0.3m）は SRC-8150・8151 の Mayo Clinic の実施条件であり、施設で異なる可能性がある。他覚的な眼位測定は VB-001・VB-006、赤レンズ試験は VB-008 が担う。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（眼位検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VB-010
  domain: VB
  subdomain: Parksの3ステップ法とBielschowsky頭部傾斜試験
  assertion:
    plain_statement_ja: 上下斜視で麻痺筋を推定する Parks の3ステップ法（Parks-Bielschowsky 3ステップ法）は、座位で頭をまっすぐにした状態から、上下偏位をプリズム遮閉試験で測りながら3段階で候補の筋を絞り込む方法である。第1ステップでは、第一眼位（正面視）でどちらの眼が上斜位（上方偏位）かを見る。麻痺筋の候補は、上方の眼の下転筋（上斜筋・下直筋）か、下方の眼の上転筋（下斜筋・上直筋）の4筋に絞られる。第2ステップでは、左右注視のどちらで上斜位が大きくなるかを見て、候補を2筋に絞る。第3ステップが Bielschowsky 頭部傾斜試験で、頭を左右の肩へ傾けたとき、どちらの傾斜で上斜位が大きくなるかを見る。上斜筋麻痺では、麻痺側への頭部傾斜で上斜位が大きくなり、反対側への傾斜で小さくなる。3ステップすべてで残る1筋が麻痺筋と推定される。ただし本法は、もともと1筋だけの麻痺を前提とした推定法であり、上斜筋麻痺でも3ステップすべてを満たさない例があるため、ステップがそろわないことをもって麻痺を否定せず、眼球運動の観察など他の所見と合わせて判断する。頭部傾斜の比較は、座って頭を起こした姿勢で行うことが前提で、仰臥位では傾斜による偏位の差は小さくなる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 3ステップがすべてそろわなければ上斜筋麻痺ではないと思われがちだが、MRIで上斜筋の萎縮が確認された上斜筋麻痺でも3ステップすべてを満たすのは一部にとどまるため、そろわない例でも麻痺は否定できない。また、Bielschowsky頭部傾斜試験は寝た姿勢でも同じに評価できると思われがちだが、現象は座位（頭を起こした姿勢）を前提とし、仰臥位では差が消える方向に変わる。
  provenance:
    source_ref: SRC-8153
    source: Manchandia AM, Demer JL. Sensitivity of the three-step test in diagnosis of superior oblique palsy. J AAPOS. 2014;18(6):567-571
    doi: 10.1016/j.jaapos.2014.08.007
    pmid: '25459202'
    pmcid: PMC4268244
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4268244/
    source_license: © 2014 American Association for Pediatric Ophthalmology and Strabismus（PMC4268244 に著者原稿を収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8154（Kono ら 2009。上斜筋麻痺の臨床診断基準として、同側の上斜位が反対側注視で大きく、座位で麻痺側への頭部傾斜で反対側への傾斜より大きくなること［Bielschowsky頭部傾斜試験］を用い、交代プリズム遮閉試験で左右30度の傾斜間の上下偏位の差として定量した研究）、SRC-8155（Souza-Dias ら 2014。Bielschowsky試験は座位・両肩への傾斜の3つの頭位で上斜位を測るもので、仰臥位では強制傾斜差が小さくなり・消失し、逆転位では反転することを示した研究）
  uncertainty: 3点の組み立て：Manchandia & Demer 2014（SRC-8153、本文で3ステップの臨床像［①麻痺側の正面視での上斜位、②反対側注視で増大、③麻痺側への頭部傾斜で増大］と、MRIで上斜筋萎縮が確認された50例で3ステップすべてを満たしたのは35例［70％］で、28％は2ステップのみだったことを確認）、Kono ら 2009（SRC-8154、本文）、Souza-Dias ら 2014（SRC-8155、本文）の3点で、手順と読み方の一致を確かめた。第1・第2ステップで候補が4筋→2筋に絞られる論理の細目（各ステップで残る筋の組み合わせ）は、3点の論文では上斜筋麻痺の臨床像としての記載が中心だったため、主張文では絞り込みの骨格のみを書き、筋名の対応表は書かなかった。頭部傾斜の角度（30度）は SRC-8154 の実施条件である。Hess赤緑試験には本カードでは触れない（保留カード VB-003 の題材のため。なお SRC-8154 の診断基準には Hess スクリーンが含まれるが、本カードの主張には用いていない）。麻痺の原因論は EY-046・EY-055〜EY-057 を参照する。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（眼球運動検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VB-011
  domain: VB
  subdomain: 融像幅（融像性輻湊・開散）の測定
  assertion:
    plain_statement_ja: 融像幅（融像性輻湊・開散の幅）は、両眼単一視を保てる輻湊・開散の範囲をプリズムで測る検査である。進め方は、屈折矯正をした状態で調節性の固視標を見せ、片眼の前にプリズムバーを置き、度数を少しずつ上げていく。基底外方（BO）のプリズムは融像性輻湊を、基底内方（BI）のプリズムは融像性開散（負の融像性輻湊）を引き出す。読み方の要点は2つの点である。像がぼける点をぼけ点（ブラーポイント）、両眼単一視が保てなくなり複視になる点を分離点（ブレークポイント）として記録し、そこからプリズムを下げていき単一視に戻る点を回復点（リカバリーポイント）として記録する。測定は遠見と近見の両方で行い、開散（BI）側から先に測る進め方が、輻湊を先に強く刺激して開散の回復値へ影響が残るのを避けるために用いられる。結果は分離点／回復点の対で記録し、斜位量や輻湊近点と合わせて、輻湊不全などの両眼視異常の評価に使う。回復点が分離点に比べて著しく低い場合は、融像を立て直す力が弱いサインとして読む。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 分離点だけを測れば融像幅が評価できると思われがちだが、融像幅の読み方では、分離した後に単一視へ戻れる回復点を対で記録することが要点であり、回復の弱さ自体が所見になる。また、ぼけ点と分離点は同じ点だと思われがちだが、ぼけは調節の限界、分離は融像の限界を示す別の点である。
  provenance:
    source_ref: SRC-8156
    source: Vera J, Jiménez R, Cárdenas D, Redondo B, García JA. Visual function, performance, and processing of basketball players vs. sedentary individuals. J Sport Health Sci. 2020;9(6):587-594
    doi: 10.1016/j.jshs.2017.05.001
    pmid: '33308808'
    pmcid: PMC7749222
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7749222/
    source_license: Journal of Sport and Health Science（Elsevier、PMC7749222。本文のライセンス表示は © 2019 Published by Elsevier B.V. on behalf of Shanghai University of Sport で、CC 表示を確認できなかったため RESTRICTED として扱う）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8157（Wajuihian 2019。高校生1,211人で負の融像性輻湊［開散］と正の融像性輻湊［輻湊］の分離点・回復点を測り、輻湊不全の臨床サインとして近見の融像性輻湊の不足［Sheardの基準を満たさない、または近見BOのぼけ・分離の低下］を用いた研究）、SRC-7389（CITT Study Group 2008。症候性輻湊不全の小児の臨床試験で、融像性輻湊などの両眼視機能の測定を評価項目に含めた研究。VT2 の VT-008 で登録済みの出典）
  uncertainty: 3点の組み立て：Vera ら 2020（SRC-8156、本文で負の融像性輻湊を先に測る理由［輻湊の過剰な刺激で回復値へ影響が残るのを避ける］、プリズムバーを優位眼の前に置いて徐々に上げ、複視になった点を分離点、下げて再び融像した点を回復点として記録する手順を遠見・近見で確認）、Wajuihian 2019（SRC-8157、本文）、CITT 2008（SRC-7389）の3点で、手順と読み方の骨格の一致を確かめた。正常値の数値は3点で一致する単一の範囲が得られなかった（SRC-8156 の成人運動選手・非選手の近見BO分離点は平均20Δ台、SRC-8157 の高校生の正常範囲は近見BO分離16〜35Δ・回復11〜24Δ、近見BI分離12〜23Δ・回復8〜17Δと、対象と方法で幅が異なる）ため、主張文には正常値の数値を書かなかった。ぼけ点の記録は SRC-8157 が参照する基準側の記載が中心で、プリズムバー法ではぼけを自覚しない場合もあるため、主張文ではぼけ点を分離点・回復点の説明の範囲にとどめた。輻湊近点は VB-004、プリズムとバージェンスの理論は VF-003 が担う。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（輻湊検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VG-011
  domain: VG
  subdomain: 眼底自発蛍光検査
  assertion:
    plain_statement_ja: 眼底自発蛍光（FAF）検査は、造影剤を注射せず、眼底にもともとある蛍光物質（内因性フルオロフォア）が励起光で発する蛍光を画像化する非侵襲的な検査である。短波長の自発蛍光の主な発生源は、網膜色素上皮（RPE）細胞内に蓄積したリポフスチンで、その主成分は視覚サイクルの副産物であるビスレチノイド（A2Eなど）である。リポフスチンは、視細胞外節をRPEが貪食・分解する過程の残渣として加齢とともに蓄積する。したがってFAFの画像は、リポフスチンの分布を通してRPEの状態（蓄積の過多や細胞の脱落）を面として表す。読み方の基本は信号の強さである。信号が著しく低下した領域（低自発蛍光）は、RPEの萎縮・脱落により蛍光物質そのものが失われた部位に対応し、地図状萎縮はこの形で描かれる。信号が増強した領域（過自発蛍光）は、リポフスチンの蓄積が進んだ、障害を受けつつあるRPEに対応することが多い。正常眼では、視神経乳頭は蛍光物質がないため暗く、中心窩は黄斑色素が励起光を吸収するため暗く見え、血管も血液が蛍光を遮るため暗く見える。ただし、信号の低下は出血・色素・滲出物などが蛍光を遮ることでも起こるため、低下＝萎縮と即断せず、眼底写真やOCTの所見と照らして読む。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 眼底自発蛍光は造影剤を使う検査だと思われがちだが、使うのは眼内にもともとある蛍光物質であり、注射は不要である。また、暗く見える部位はすべてRPEの萎縮だと思われがちだが、出血や色素による遮蔽でも信号は低下するため、他の画像と照らして読む必要がある。
  provenance:
    source_ref: SRC-8159
    source: Calvo-Maroto AM, Cerviño A. Spotlight on fundus autofluorescence. Clin Optom (Auckl). 2018;10:25-32
    doi: 10.2147/OPTO.S134637
    pmid: '30214339'
    pmcid: PMC6095574
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6095574/
    source_license: © 2018 Calvo-Maroto and Cerviño（Dove Medical Press、PMC6095574。CC の版までは本文で確認できなかったため RESTRICTED として扱う）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8158（Sparrow 2010。眼底自発蛍光の信号はRPEのリポフスチンのビスレチノイドに主に由来し、地図状萎縮は著しく低下した蛍光の領域として認められ、増強した信号はリポフスチンの増加のほか光酸化や視細胞側のビスレチノイド過剰でも起こりうること）、SRC-8160（Gabai ら 2015。FAFは色素注射なしに網膜の代謝と健康状態をみる検査で、信号低下はRPE細胞の減少・リポフスチン低下を、線維化・網膜内液・色素・血液も信号を下げうること、信号増強はリポフスチンの蓄積に対応すること）
  uncertainty: 3点の組み立て：Calvo-Maroto & Cerviño 2018（SRC-8159、本文で短波長FAFは主にRPEのリポフスチン［主成分A2E］に由来し、RPEの健康状態とリポフスチン／メラニンの分布の情報を与える非侵襲的検査であることを確認）、Sparrow 2010（SRC-8158、本文）、Gabai ら 2015（SRC-8160、本文）の3点で、原理と読み方の一致を確かめた。近赤外自発蛍光（メラニン由来）の細目は本カードでは扱わず、短波長FAFを軸にした。励起・発光の波長の数値は資料間で表現の幅がある（リポフスチンの励起300〜600nm・発光480〜800nmなど）ため主張文には書かなかった。個別疾患のFAFパターンの細目は疾患ごとの医学カードが担う。眼底写真撮影は VG-002、蛍光眼底造影は VG-009 が担う。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（眼底検査・画像検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VG-012
  domain: VG
  subdomain: 前眼部OCT
  assertion:
    plain_statement_ja: 前眼部OCT（AS-OCT）は、低コヒーレンス干渉法を用い、非接触で前眼部（角膜・前房・隅角・虹彩）の断層像を短時間に得る画像検査である。進め方では、患者に座位で固視させ、角膜や隅角を横切る断面を撮影する。接触が要らないため、角膜を圧迫して隅角の形を変えてしまうことがなく、明室・暗室など照明条件をそろえた撮影もできる。読み方の要点は2つある。第1に角膜では、断層像から角膜の厚み（パキメトリ）や層の状態を読み、屈折矯正手術後のフラップや残存実質の厚みの計測にも使う。第2に隅角では、強膜岬（scleral spur）を目印に隅角の開き具合を断面で読み、前房深度や虹彩の形（プラトー虹彩の形など）と合わせて、隅角が開いているか・接触（虹彩線維柱帯接触）があるかを評価し、数値として定量することもできる。隅角鏡検査との違いとして、AS-OCTは客観的で定量的な記録が残る一方、隅角鏡のように隅角の構造を直接見て動的に（圧迫で開くかなど）評価する検査ではなく、毛様体より後ろの構造は虹彩色素上皮に遮られて映らないため、プラトー虹彩の原因の評価などでは超音波生体顕微鏡（UBM）と使い分ける。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 前眼部OCTで隅角鏡検査が不要になると思われがちだが、AS-OCTは断層像による客観的・定量的な評価であり、隅角構造の直接観察や動的な評価は隅角鏡が担い、虹彩の後ろの構造はUBMが担うため、検査ごとに役割が異なる。
  provenance:
    source_ref: SRC-8161
    source: 'Maslin JS, Barkana Y, Dorairaj SK. Anterior segment imaging in glaucoma: An updated review. Indian J Ophthalmol. 2015;63(8):630-640'
    doi: 10.4103/0301-4738.169787
    pmid: '26576519'
    pmcid: PMC4687188
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4687188/
    source_license: CC BY-NC-SA 3.0（Indian Journal of Ophthalmology、PMC4687188）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8162（Kalev-Landoy ら 2007。OCTで前房隅角を撮影し、狭隅角・閉塞隅角やプラトー虹彩の虹彩の形が高分解能で描かれ、非接触で迅速な前房評価ができること）、SRC-8163（Avila ら 2006。高速OCTによる角膜の断層撮影で、角膜・フラップ・後方実質の厚みを非接触で測り、LASIK後の管理と合併症の評価に使えること）
  uncertainty: 3点の組み立て：Maslin ら 2015（SRC-8161、本文でAS-OCTは低コヒーレンス干渉法による非接触・迅速な断層撮影で、角膜が透明で座位が取れる場合に用い、隅角の客観的・定量的な評価ができること、UBMは角膜混濁時やプラトー虹彩・毛様体の評価に用いることを確認）、Kalev-Landoy ら 2007（SRC-8162、本文）、Avila ら 2006（SRC-8163、本文）の3点で、原理・進め方・読み方の一致を確かめた。隅角の定量パラメータ（AOD・TISAなど）の定義と基準値の細目は資料・機器で扱いが異なるため主張文には書かなかった。SRC-8162 は後眼部用OCTを前眼部に応用した初期の研究であり、現行の前眼部専用機の性能とは異なる点に注意する。網膜のOCTは VG-001、隅角鏡による隅角検査は VG-004 が担う。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（画像検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VG-013
  domain: VG
  subdomain: 角膜内皮細胞検査（スペキュラーマイクロスコピー）
  assertion:
    plain_statement_ja: 角膜内皮細胞検査（スペキュラーマイクロスコピー）は、角膜内皮と前房水の境界面からの鏡面反射を捉えて内皮細胞の像を撮影し、細胞の数と形を定量する非接触の検査である。内皮細胞は角膜の透明性を保つ働きを担い、生後はほとんど再生しないため、細胞が減ると残った細胞が広がって覆う形で補われる。読み方の指標は主に3つある。細胞密度（ECD／CD）は1平方ミリメートル当たりの細胞数で、内皮の予備力の基本指標である。変動係数（CV）は細胞面積のばらつき（標準偏差÷平均面積）で、値が大きいほど細胞の大きさが不ぞろい（多形性・polymegethism）であることを示す。六角形細胞率（HEX）は六角形の細胞の割合で、値が低いほど細胞の形が不規則（pleomorphism）であることを示す。進め方では、非接触式の機器で角膜中央部を撮影し、十分な数（解析に足る連続した細胞）が写った像を選んで自動解析し、密度・CV・六角形細胞率を合わせて読む。密度の低下にCVの上昇と六角形細胞率の低下が伴う場合は、細胞数の減少に形の不規則化が進んでいる状態として評価する。密度は加齢でも低下するため、値の解釈では年齢を考慮する。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 内皮細胞は減っても再生して戻ると思われがちだが、内皮はほとんど再生せず、減少は残った細胞の拡大と形の不規則化で補われるため、密度だけでなくCVと六角形細胞率を合わせて読む。また、細胞密度だけを見ればよいと思われがちだが、密度が保たれていても形の指標が悪化していることがある。
  provenance:
    source_ref: SRC-8164
    source: Vigueras-Guillén JP, van Rooij J, Engel A, Lemij HG, van Vliet LJ, Vermeer KA. Deep Learning for Assessing the Corneal Endothelium from Specular Microscopy Images up to 1 Year after Ultrathin-DSAEK Surgery. Transl Vis Sci Technol. 2020;9(2):49
    doi: 10.1167/tvst.9.2.49
    pmid: '32884856'
    pmcid: PMC7445361
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7445361/
    source_license: CC BY-NC-ND 4.0（Translational Vision Science & Technology、PMC7445361）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8165（Duman ら 2016。健常者564眼の非接触スペキュラーマイクロスコピーで、細胞密度・平均細胞面積・CV・六角形細胞率・角膜中心厚を測り、加齢とともに細胞密度と六角形細胞率が下がること）、SRC-7359（Martin 2018。細隙灯・スペキュラーマイクロスコピーなどによる角膜・前眼部の評価の総説。VT2 の VG-006［細隙灯顕微鏡検査］の裏づけにも使われた出典で、本カードでは内皮の定量評価の側から再利用した）
  uncertainty: 3点の組み立て：Vigueras-Guillén ら 2020（SRC-8164、本文でスペキュラーマイクロスコピーは内皮と前房水の境界面の鏡面反射を捉える非接触・非侵襲の撮影法で、ECDは1平方ミリメートル当たりの細胞数、CVは細胞の大きさの変動係数［polymegethism］、HEXは六角形細胞の割合［pleomorphism］であることを確認）、Duman ら 2016（SRC-8165、本文）、Martin 2018（SRC-7359、本文）の3点で、原理と3指標の読み方の一致を確かめた。細胞密度などの正常値の数値は対象集団（年齢・人種・疾患）で大きく異なる（例：SRC-8165 の健常成人では平均およそ2,700細胞/mm2台、SRC-8164 の移植後眼では1年で平均1,377細胞/mm2）ため、主張文には基準値の数値を書かなかった。解析に必要な細胞数（像の選定基準）は機器・解析法で異なるため、主張文では「解析に足る連続した細胞」という表現にとどめた。細隙灯による前眼部観察は VG-006 が担い、本カードは内皮の定量評価に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（前眼部検査・角膜検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VG-014
  domain: VG
  subdomain: 光学式眼軸長測定
  assertion:
    plain_statement_ja: 光学式眼軸長測定は、赤外光の干渉（部分コヒーレンス干渉法［PCI］など）を用いて、角膜前面から網膜色素上皮までの光学的な距離を非接触で測る方法で、白内障手術の眼内レンズ度数計算に使う眼軸長の測定の第一選択として広く用いられる。進め方は、座位で機器の固視標を見せた状態で測定し、角膜曲率・前房深度なども同じ機器で合わせて測ることができる。超音波式（Aモード）と比べた特徴は、角膜に触れないため圧迫による眼軸長の短縮がなく、点眼麻酔も不要で、再現性が高いことである。一方で、光を使う測定のため、中間透光体の混濁が強いと信号が網膜まで届かず測定できないことがある。とくに部分コヒーレンス干渉法では、成熟白内障や強い後嚢下白内障で測定不能になる割合が高く、より新しい掃引光源式（スウェプトソースOCT式）の光学式機器では測れる割合が上がるが、それでも測れない場合は、混濁を透過する超音波式（浸漬法など）に切り替える。したがって使い分けは、まず光学式で測り、信号が得られない・質が悪い場合に超音波式で補うのが基本であり、両方式の値はよく一致するが、完全に同一ではないため、方式を変えたときは値の出所を記録に残す。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 光学式で測れない眼はないと思われがちだが、強い白内障など光が網膜まで届かない条件では測定できず、その場合は超音波式が必要になる。また、超音波式は古い方法で劣ると思われがちだが、接触による圧迫の影響を除けば光学式とよく一致し、光学式が使えない場面を担う相補的な方法である。
  provenance:
    source_ref: SRC-8166
    source: Khorrami-Nejad M, Khodair AM, Khodaparast M, Babapour Mofrad F, Dehghanian Nasrabadi F. Comparison of the ocular ultrasonic and optical biometry devices in the different quality measurements. J Optom. 2023;16(4):284-295
    doi: 10.1016/j.optom.2023.05.001
    pmid: '37567838'
    pmcid: PMC10518768
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10518768/
    source_license: CC BY 4.0（Journal of Optometry、PMC10518768。本文に CC BY license の明記を確認）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-8167（Nakhli 2014。光学式生体計測と圧平超音波の眼軸長は強く一致し再現性も高いが、短眼軸では差が出やすく光学式が望ましいこと）、SRC-8168（González-Godínez ら 2022。濃い白内障では眼軸長の測定不能率がPCIで高く［68.57％］、スウェプトソースOCT式では低く［21.43％］、浸漬超音波との比較でも光学式の位置づけを示した研究）
  uncertainty: 3点の組み立て：Khorrami-Nejad ら 2023（SRC-8166、本文で光学式［IOLMaster 700］と超音波式の眼軸長・前房深度の一致は優れ互換的に使えること、接触式超音波は角膜への圧迫で眼軸長・前房深度を短く測る問題があること、PCIの原理を確認）、Nakhli 2014（SRC-8167、本文）、González-Godínez ら 2022（SRC-8168、本文）の3点で、進め方と使い分けの一致を確かめた。測定不能率の数値（PCI 68.57％など）は SRC-8168 の濃い白内障に限った単一研究の結果であり、一般の白内障全体の値ではないため主張文には書かず、本メモの範囲にとどめた。光学式の測定対象（網膜色素上皮まで）と超音波式（内境界膜まで）の基準面の違いによる系統的な差の細目は、3点で表現がそろわなかったため主張文には書かなかった。超音波Aモードによる計測そのものは VG-007 が担う。
  curriculum:
    kokushi: 視能訓練士国試R9 VI 視能検査（画像検査）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VW-008
  domain: VW
  subdomain: 間欠性外斜視の評価（コントロールの評価と経過観察）
  assertion:
    plain_statement_ja: 間欠性外斜視の評価では、斜視角の大きさだけでなく、眼位を正位に保てる程度（コントロール）を繰り返し測ることが中心になる。コントロールの評価尺度の一つである Newcastle Control Score は、家庭での様子（保護者が外斜視や片眼をつぶる様子をどのくらい見るか）と、診察室での様子（遮閉で解離した後に、遠見と近見で眼位がすぐに戻るか、瞬きや再固視で戻るか、顕性のままかをみる）を合わせて点数化するもので、同じ尺度で繰り返し測ることで改善と悪化の経過を追える。もう一つの診察室中心の尺度では、解離前に顕性になる時間の割合と、解離した後に融像が戻るまでの時間から、遠見と近見それぞれに段階づけを行う。経過観察の進め方としては、コントロールの点数に加えて、斜視角と近見・遠見の立体視を同じ条件で繰り返し測り、恒常性外斜視への移行（遠見・近見とも恒常的に顕性になること）や立体視の低下を悪化の目安として捉える。未治療で経過をみた前向き研究では、3年間で恒常性外斜視への移行や立体視の低下に至る例は少数で、コントロールや立体視が安定するか少し改善する例も多かったため、すぐに治療を要しないと判断された子どもでは、悪化の目安を決めたうえでの経過観察が選択肢になる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 斜視角が大きいほど重症で、小さければ経過観察でよいと思われがちだが、間欠性外斜視では顕性になる頻度と融像に戻れる程度（コントロール）が重症度の中心であり、角の大きさだけで判断しない。
  provenance:
    source_ref: SRC-8180
    source: Buck D, Hatt SR, Haggerty H, Hrisos S, Strong NP, Steen NI, Clarke MP. The use of the Newcastle Control Score in the management of intermittent exotropia. Br J Ophthalmol. 2007;91(2):215-218
    doi: 10.1136/bjo.2006.097790
    pmid: '17020901'
    pmcid: PMC1857598
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC1857598/
    source_license: © 2007 BMJ Publishing Group（PMC1857598 に全文収載、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8181（PEDIG、Mohney ら 2019。未治療の間欠性外斜視の3年観察で、悪化を恒常性外斜視への移行と近見立体視の低下で定義し、その頻度は低く、コントロール・立体視・斜視角は安定するか少し改善したこと、診察室コントロール尺度（0から5の段階づけ）を各受診で用いたこと）、SRC-1304（AAO Esotropia and Exotropia PPP。間欠性外斜視の評価と管理の枠組み）
  uncertainty: 評価尺度の項目文は写さず、構成（家庭での頻度と診察室での再整列の様子を遠見・近見でみること）だけを自作の文で書いた。Newcastle Control Score には原版と改訂版があり、配点の合計が異なるため、合計点の数値は資料間で版をそろえて一致を確認できず、カードには書かなかった。コントロールが高い（悪い）状態が手術の判断に関わることは SRC-8180 の本文にあるが、手術の適応そのものと手術前後の評価は VT-004 が担うため本カードでは扱わない。斜視一般の評価は VW-001 が担い、本カードは間欠性外斜視のコントロールの評価に限る。PEDIG の観察研究の対象は、すぐに手術が必要とは判断されなかった未治療の子どもであり、すべての間欠性外斜視に経過観察が当てはまるわけではない。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 斜視の基本的知識
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VW-009
  domain: VW
  subdomain: 調節性内斜視の評価と屈折矯正の進め方
  assertion:
    plain_statement_ja: 調節性内斜視の評価と屈折矯正は、調節麻痺下の屈折検査で得た遠視の値を土台に、その完全矯正の眼鏡を常用させることから始まる。眼鏡で内斜視がほぼ消えるものが完全（屈折性）調節性内斜視、眼鏡で斜視角は減るが一定以上の内斜視が残るものが部分調節性内斜視、眼鏡でほとんど変わらないものが非調節性であり、この見分けは完全矯正下での眼位の経過を追って行う。調節麻痺下で測った眼位は、完全矯正を続けた後の眼位とよく対応するため、調節成分の大きさをあらかじめ見立てる手がかりになる。経過の見方では、遠見と近見の斜視角、両眼視（融像・立体視）、弱視の有無を合わせて繰り返し確かめ、屈折値そのものも成長で変わりうるため調節麻痺下屈折を定期的に測り直す。近見で内斜視が残る型では AC/A 比の評価が加わり、部分調節性で残存する内斜視は眼鏡だけでは消えない部分として扱われる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 遠視の眼鏡は弱めに処方するものと思われがちだが、調節性内斜視では調節麻痺下屈折に基づく完全矯正が進め方の土台であり、眼鏡下の眼位の経過で調節成分と非調節成分を見分ける。
  provenance:
    source_ref: SRC-1304
    source: Sprunger DT, et al.; American Academy of Ophthalmology Preferred Practice Pattern Pediatric Ophthalmology/Strabismus Panel. Esotropia and Exotropia Preferred Practice Pattern®. Ophthalmology. 2023;130(3):P179-P221
    doi: 10.1016/j.ophtha.2022.11.002
    pmid: '36526451'
    pmcid: null
    url: null
    source_license: CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-1301（AAO Amblyopia PPP。調節性内斜視に伴う弱視の評価と屈折矯正の位置づけ）、SRC-8182（Sreelatha ら 2022。調節性内斜視の後ろ向きコホートで、調節麻痺下屈折・眼位・両眼視・弱視を追い、完全調節性と部分調節性で経過が異なること、追跡中に調節麻痺下屈折の値が変わりうること）、SRC-8183（Kothari ら 2011。アトロピンによる調節麻痺下の眼位が、完全矯正3か月後の眼位とよく対応し、調節成分の予測に使えること）、SRC-6574（第56回視能訓練士国家試験 午前第58問。幼児期の内斜視で遠視の屈折矯正により斜視角が改善したときの考え方）
  uncertainty: 3点の内訳は AAO の PPP 2点（SRC-1304・SRC-1301）と本文を読めた論文2点（SRC-8182・SRC-8183）で、国試（SRC-6574、午前第58問）は裏づけに用いた。部分調節性の境目になる残存斜視角の具体的な数値は、資料によって表し方が異なるため、カードには「一定以上」とだけ書き数値は入れなかった。国家試験の第58問については、公開された問題・正答の範囲で調節成分の考え方と矛盾しないことを確かめたが、採点除外・正答訂正の有無の最終確認は登録側の照合に委ねる（未解決事項参照）。不同視の屈折矯正は VW-006 が担い、本カードは調節性内斜視に限る。二重焦点眼鏡などの近見加入の細目は、本文で3点を組めなかったため本カードでは扱わない。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 斜視の基本的知識
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VW-010
  domain: VW
  subdomain: 乳児内斜視の早期評価
  assertion:
    plain_statement_ja: 乳児内斜視は、生後6か月までに発症する、大きくて恒常的な内斜視をいう。早期評価の出発点は発症時期の確認で、家族の訴えに加えて、乳児期の写真など発症の時期を裏づける手がかりを合わせて、いつから内向きだったかを確かめる。生後まもない時期には一時的な眼位のずれがみられることがあるため、恒常的な大きな内斜視かどうかを繰り返しの観察で見極める。評価で確かめる項目は、眼位と斜視角（遮閉試験が難しい乳児では角膜反射による見立てを使う）、固視の様子と交代固視の有無（弱視の手がかりになる固視の偏り）、眼球運動（外転の制限に見える所見が交代固視による見かけのことがある）、調節麻痺下の屈折（年齢相応の範囲を超える遠視があれば調節成分の関与を考える）、眼底を含む器質的疾患の除外である。あわせて、解離性上下斜位や下斜筋過動、潜伏眼振などの随伴所見は発症直後ではなく経過の中で現れてくることがあるため、初回だけでなく経過観察の中で繰り返し確かめる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 乳児の内斜視は見た目（鼻根部の形による仮性内斜視）と区別がつくと思われがちだが、早期評価では発症時期の裏づけと、角膜反射や遮閉による実際の眼位の確認、屈折と眼底の確認を組み合わせて初めて見分けられる。
  provenance:
    source_ref: SRC-1304
    source: Sprunger DT, et al.; American Academy of Ophthalmology Preferred Practice Pattern Pediatric Ophthalmology/Strabismus Panel. Esotropia and Exotropia Preferred Practice Pattern®. Ophthalmology. 2023;130(3):P179-P221
    doi: 10.1016/j.ophtha.2022.11.002
    pmid: '36526451'
    pmcid: null
    url: null
    source_license: CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8184（Alrasheed 2025。小児内斜視の治療法の系統的レビュー本文で、乳児内斜視の位置づけと早期の対応の方向性を確認）、SRC-6574（第56回視能訓練士国家試験 午前第65問。先天内斜視についての出題）
  uncertainty: 3点の内訳は AAO Esotropia and Exotropia PPP（SRC-1304）、本文を読めた系統的レビュー（SRC-8184）、国試（SRC-6574、午前第65問）の3点である。斜視角の大きさの目安や随伴所見の頻度などの数値は資料間で一致する形を確認できなかったため、カードには数値を入れず「大きくて恒常的」という定性的な表し方にとどめた。早期手術の時期そのものは治療の判断であり、本カードは早期の評価の進め方に限り、手術の適応と術式は扱わない。乳幼児の視力評価法そのものは VW-007 が担う。国家試験の第65問の採点除外・正答訂正の有無の最終確認は登録側の照合に委ねる（未解決事項参照）。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 対象となる視能障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VW-011
  domain: VW
  subdomain: 弱視治療後の再発と維持期の評価
  assertion:
    plain_statement_ja: 弱視の治療で視力が改善した後も、治療を終えた後の経過観察が欠かせない。治療成功後に治療をやめた子どもを1年間追った前向き研究では、弱視の再発は登録時から2段階（logMAR で2レベル）以上の視力低下が再検査でも確かめられた場合と定義され、およそ4分の1の子どもに再発がみられた。再発は治療終了後1年を通して起こりうるため、維持期の評価は、治療を終えた時点の視力を基準に、同じ方法で弱視眼の矯正視力を繰り返し測り、低下を早い段階で拾う進め方になる。再発しやすさには、治療終了時の視力が良いこと、治療で改善した行数が大きいこと、過去に再発したことがあることが関係し、終了時に眼位が正位であることや立体視が良いことは再発を防ぐ目安にはならなかった。長く遮閉をしていた子どもでは、治療を急にやめるのではなく、遮閉時間を減らしてから終える進め方の方が再発が少なかったことが同じ研究系統で示されている。低下が確かめられたら、再発として治療の再開を判断する対象になる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 弱視は一度治れば終わりで、眼位や立体視が良ければ再発しないと思われがちだが、治療成功後にも再発は起こり、終了時の眼位や立体視の良さは再発しないことの保証にはならないため、維持期の視力の経過観察が要る。
  provenance:
    source_ref: SRC-8185
    source: Holmes JM, Melia M, Bradfield YS, Cruz OA, Forbes B; Pediatric Eye Disease Investigator Group. Factors associated with recurrence of amblyopia on cessation of patching. Ophthalmology. 2007;114(8):1427-1432
    doi: 10.1016/j.ophtha.2006.11.023
    pmid: '17363058'
    pmcid: PMC2384230
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2384230/
    source_license: Ophthalmology（Elsevier、CC表示なし。PMC2384230 に著者原稿を収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8186（PEDIG 2004。治療成功後に治療を中止した8歳未満の子どもを52週間追い、再発の定義（2段階以上の視力低下を再検査で確認）と再発の割合、時間を減らしてから終えた群で再発が少なかったこと）、SRC-8187（Park 2019。PEDIG の研究系統に基づく弱視管理の総説で、治療を漸減して終えることと、終了後の経過観察で視力低下を確かめること）、SRC-1301（AAO Amblyopia PPP。弱視治療後の経過観察の枠組み）
  uncertainty: 再発の割合（およそ4分の1）は、PEDIG の前向き研究（SRC-8186）とその同じコホートの解析（SRC-8185）、および総説（SRC-8187）の3点で同じ値を確認できたため書いた。ただし SRC-8185 と SRC-8186 は同じ研究コホートの報告であり、独立した別の研究で同じ割合が確かめられたわけではない点に注意する。漸減して終えた場合と急に終えた場合の再発の割合の差は観察研究の結果であり、無作為化比較試験で確かめられたものではないため、カードでは割合の数値を並べず「少なかった」とだけ書いた。再発の定義の「2段階」は logMAR のレベル（行）単位の低下を再検査で確認するものである。対象は不同視弱視と斜視弱視で治療が成功した8歳未満の子どもであり、視覚遮断弱視など他の型への当てはめは出典の範囲外である。遮閉法の実施法と用量は VT-001 が担い、本カードは治療後の評価と経過観察に限る。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 弱視の基本的知識
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VT-010
  domain: VT
  subdomain: 視能訓練の効果判定に使う評価指標の整理
  assertion:
    plain_statement_ja: 弱視・斜視・眼球運動障害の治療研究で治療の成功を判定するときは、疾患ごとに決められた評価指標の組み合わせが使われ、指標は研究ごとにあらかじめ定義される。弱視では矯正視力が中心の指標で、改善や再発は視力の行数（logMAR のレベル）の変化で定義される。間欠性外斜視では、眼位のコントロールの点数、立体視、斜視角が指標になり、悪化や成功は恒常性への移行や立体視の低下のように、複数の指標のどれかに当てはまるかで定義されることがある。輻湊不全では、輻湊近点と陽性融像性輻湊という臨床計測の指標に、症状調査のスコアを組み合わせ、成功は「計測の指標が正常範囲に入り、かつ決められた大きさの改善があること」のような複合の形で定義される。このように、成功の基準は単一の指標ではなく複合で定義されることが多く、その定義は研究ごとに異なるため、異なる研究の成功率を定義の違いを確かめずにそのまま比べることはできない。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 治療の成功は視力や症状など一つの指標が良くなれば判定できると思われがちだが、治療研究では複数の指標を組み合わせた複合の定義があらかじめ決められており、定義は研究ごとに異なる。
  provenance:
    source_ref: SRC-7389
    source: Convergence Insufficiency Treatment Trial Study Group. Randomized clinical trial of treatments for symptomatic convergence insufficiency in children. Arch Ophthalmol. 2008;126(10):1336-1349
    doi: 10.1001/archopht.126.10.1336
    pmid: '18852411'
    pmcid: PMC2779032
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2779032/
    source_license: Archives of Ophthalmology（CC表示なし。PMC に著者原稿 PMC2779032 を収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8181（PEDIG、Mohney ら 2019。間欠性外斜視の悪化を、恒常性外斜視への移行という運動面の基準と近見立体視の低下という感覚面の基準の複合で定義し、コントロールの点数を各受診で測ったこと）、SRC-6574（第56回視能訓練士国家試験 午前第36問。機能弱視の評価には矯正視力を用いること）
  uncertainty: 本カードは条件付き候補であり、論文（本文）2点（SRC-7389・SRC-8181）と国試1点（SRC-6574、午前第36問）の3点が組めたため作成した。国試の点は弱視の評価指標が矯正視力である範囲に限る。成功の定義の細目（正常範囲の値や改善の大きさの数値）は研究ごとに異なり資料間でそろわないため、カードには指標の種類と複合で定義される構造だけを書き、具体的な数値基準は入れなかった。「治療を終えるかどうか」の終了の判断の手順は本カードには含めない（第2陣で欠番にした VT-007 の範囲）。国家試験の第36問の採点除外・正答訂正の有無の最終確認は登録側の照合に委ねる（未解決事項参照）。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 視能矯正訓練と視能リハビリテーションの知識と技術
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VT-011
  domain: VT
  subdomain: 輻湊不全における家庭訓練の位置づけ
  assertion:
    plain_statement_ja: 症状のある輻湊不全の子どもでは、家庭だけで行う訓練（鉛筆や視標を近づけるプッシュアップ訓練、家庭でのコンピュータを使う輻湊・調節訓練）は、施設で行う輻湊・調節訓練に家庭での練習を組み合わせる方式と比べると、治療成功の割合が低いことが、ランダム化比較試験を束ねたネットワークメタ解析で確かめられている。家庭訓練どうしの間や、家庭訓練とプラセボ訓練との間では、成功の差ははっきりしなかった。したがって家庭訓練の位置づけは、単独で治療の中心に置くものではなく、施設での訓練を土台に、それを補う家庭での練習として組み合わせる形が研究で支持されている。成人の輻湊不全については、どの方式がよいかは子どもほどはっきりしていない。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 鉛筆寄せ訓練は自宅で手軽にできるため、それだけで輻湊不全の治療になると考えがちだが、子どものランダム化比較試験の統合では、家庭訓練単独は施設訓練に家庭練習を組み合わせた方式より成功が少なく、プラセボとの差もはっきりしなかった。
  provenance:
    source_ref: SRC-8188
    source: 'Scheiman M, Kulp MT, Cotter SA, Lawrenson JG, Wang L, Li T. Interventions for convergence insufficiency: a network meta-analysis. Cochrane Database Syst Rev. 2020;12:CD006768'
    doi: 10.1002/14651858.CD006768.pub3
    pmid: '33263359'
    pmcid: PMC8092638
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8092638/
    source_license: © 2020 The Cochrane Collaboration. Published by John Wiley & Sons, Ltd.（PMC8092638 に全文収載、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7389（CITT 2008。施設での輻湊・調節訓練に家庭訓練を組み合わせた群が、家庭での鉛筆寄せ訓練だけの群や施設でのプラセボ訓練の群より、所見と症状の改善が大きかったランダム化比較試験）
  uncertainty: 効果の主張は、Cochrane レビュー（SRC-8188、本文）とその中核をなす CITT 系統の臨床研究（SRC-7389、本文）で方向性が一致する範囲に限った。成功の割合やリスク比などの数値は、成功の定義（複合指標の組み合わせ）が解析ごとに異なるため、カードには数値を入れず方向性だけを書いた。レビューの子どもの解析は CITT 系統の試験が中心であり、対象は症状のある輻湊不全の子どもである。成人についてはレビューでも結論がはっきりしていないため、その旨を明記した。施設訓練を中心とした知見は VT-008 が担い、本カードは家庭訓練単独と組み合わせ方式の比較に限る。家庭訓練の具体的な手順（回数・時間の設定）は本カードでは扱わない。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 視能矯正訓練と視能リハビリテーションの知識と技術（両眼視機能訓練）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VT-012
  domain: VT
  subdomain: 弱視の遮閉治療の継続支援
  assertion:
    plain_statement_ja: 弱視の遮閉治療は家庭で家族が担う治療であり、継続の支援は、実施状況の確かめ方と家族への働きかけの組み合わせで進める。実施状況は、家族の申告だけに頼らず、毎日の遮閉の時刻と時間を記録してもらう記録表や、センサーで実際の装着時間を測る方法で確かめることができる。家族がつまずく背景には、子どもの抵抗や見えにくさへの困惑、治療の意味や進み具合が分からないこと、改善が見えないと続ける意味を見失うことがあり、支援では情報の不足だけの問題として扱わず、家族の負担と子どもの様子に合わせて働きかける。実際に家族が使ってきた工夫には、子どもへの説明、ごほうびの仕組み、遮閉具を子どもが選んだり飾ったりすること、生活の決まった流れに組み込むこと、園や学校など周囲の協力を得ることがある。臨床研究では、カウンセリングと実演、小冊子の配布、毎日の記録と電話での励ましを組み合わせた支援で、遮閉の実施状況と視力が通常の説明だけの場合より良かったこと、実施率の低い子どもに教育用の動画を見せた後にセンサーで測った実施率が上がったことが報告されている。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 遮閉が続かないのは家族の理解不足や怠けが原因と思われがちだが、実際には子どもの負担と家族の葛藤が背景にあり、記録で実施状況を確かめながら、家族が使える工夫を一緒に組み立てる支援が要る。
  provenance:
    source_ref: SRC-8189
    source: 'Shivani, Saini SK, Duggal M, Raj S, Kaur S. Nurse-led counselling programme on the adherence to eye patch application among children with amblyopia: a randomised control trial. BMJ Open Ophthalmol. 2024;9(1):e000834'
    doi: 10.1136/bmjophth-2021-000834
    pmid: null
    pmcid: PMC11149116
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11149116/
    source_license: CC BY-NC 4.0（BMJ Open Ophthalmology、PMC11149116）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8190（Dixon-Woods ら 2006。遮閉を担う家族への聞き取り研究で、家族の葛藤と、説明・ごほうび・遮閉具の工夫・生活の流れへの組み込み・周囲の協力という家族自身の工夫を確認）、SRC-8191（Aljohani ら 2023。センサーで測った実施率が低い子どもに教育用動画を見せ、1週間後に実施率の改善を確かめた研究）、SRC-1301（AAO Amblyopia PPP。弱視治療における実施と経過確認の枠組み）
  uncertainty: 支援の効果を主張する部分は、臨床研究の本文で確認できる範囲に限った。SRC-8189 は単一施設のランダム化比較試験（対象70人）で、看護師主導の枠組みを日本の視能訓練の現場へそのまま当てはめるものではないため、カードでは職種を固定せず「支援」として書いた。SRC-8191 は対照を置かない前後比較の実施可能性研究であり、効果の大きさの数値は3点で一致しないため書かなかった。実施率の測り方は研究ごとに異なり（家族の記録・申告とセンサー計測）、数値の単純な比較はできない。遮閉法の実施法と用量そのものは VT-001 が担い、本カードは継続の支援に限る。SRC-8189 の PMID は PMC の掲載ページに表示がなく確認できなかったため null とした（未解決事項参照）。
  curriculum:
    kokushi: 視能訓練士国試R9 VIII 視能矯正訓練と視能リハビリテーションの知識と技術（弱視訓練）
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LW-007
  domain: LW
  subdomain: 視覚障害のある人の移動の支援
  assertion:
    plain_statement_ja: 視覚障害のある人の単独での移動を支える代表的な手段に、白杖と盲導犬がある。目が見えない者（目が見えない者に準ずる者を含む）は、道路を通行するときは、政令で定めるつえを携え、又は政令で定める盲導犬を連れていなければならない（道路交通法第14条第1項）。ここでいうつえは白色又は黄色のつえであり（道路交通法施行令第8条第1項）、盲導犬は、国家公安委員会が指定した法人が盲導犬として必要な訓練をした犬などで、定められた用具を付けたものとされる（同条第2項）。盲導犬は身体障害者補助犬（盲導犬・介助犬・聴導犬）の一つで、身体障害者補助犬法に基づき認定された犬であり、公共施設や公共交通機関、不特定多数の人が利用する施設などでは、やむを得ない理由がある場合を除き、補助犬の同伴を拒むことはできない。どちらの手段を使うかは、その人の見え方や生活の場面によって異なり、どちらか一方が常に優れるものではない。視能訓練士の関わりは、見え方の評価で分かった移動の困難を踏まえ、白杖や盲導犬といった移動手段があることを情報として伝え、歩行の訓練や移動の支援を行う機関・サービスへつなぐことである。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 盲導犬は希望すれば誰でもすぐに使えると思われがちだが、盲導犬は指定法人が訓練し認定した犬であり、使用には訓練と認定の過程がある。また、白杖と盲導犬は優劣で選ぶものではなく、本人の見え方や生活に合わせて選ばれる移動手段である。
  provenance:
    source_ref: SRC-6960
    source: 道路交通法（昭和35年法律第105号、e-Gov 法令検索の現行本文）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/335AC0000000105
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-6961（道路交通法施行令第8条第1項・第2項。つえは白色又は黄色のつえであること、盲導犬は国家公安委員会が指定した法人が必要な訓練をした犬などで定められた用具を付けたものであること）、SRC-8103（身体障害者補助犬法。盲導犬を含む身体障害者補助犬の認定と、施設等における同伴の受け入れ）、SRC-3864（厚生労働省「障害福祉サービスの内容」。移動の支援を含む障害福祉サービスの体系と、支援へのつなぎ先の枠組み）
  uncertainty: 出典内の位置：道路交通法第14条第1項、道路交通法施行令第8条第1項・第2項、身体障害者補助犬法の認定と同伴受け入れの規定（厚生労働省の補助犬受け入れガイドブックで法の枠組みを確認した）。白杖の使い方そのもの（触察の技法など）や歩行訓練の進め方は、法令には定めがなく本文で確認できる一次資料がなかったため、本カードでは移動手段の法的な位置づけと支援へのつなぎ方に限った。同行援護などのサービスそのものは LW-005 が担い、本カードではつなぎ先として触れるにとどめる。
  curriculum:
    kokushi: 視能訓練士国試R9 IV 視能障害のリハビリテーション
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LW-008
  domain: LW
  subdomain: 自動車運転と視機能の基準
  assertion:
    plain_statement_ja: 運転免許の適性試験では、視力は矯正視力を含めて測り、免許の種類ごとに合格基準が定められている（道路交通法施行規則第23条）。普通免許など多くの免許では、両眼で0.7以上、かつ、一眼でそれぞれ0.3以上であることが基準である。一眼の視力が0.3に満たない者や一眼が見えない者については、他眼の視野が左右150度以上で、視力が0.7以上であることが代わりの基準になる。大型免許・中型免許・準中型免許・けん引免許・第二種免許では両眼で0.8以上、かつ、一眼でそれぞれ0.5以上と一段高く、これに加えて深視力（三桿法の奥行知覚検査器により2.5メートルの距離で3回検査し、その平均誤差が2センチメートル以下）が求められる。原付免許と小型特殊免許では両眼で0.5以上（一眼が見えない者は他眼の視野が左右150度以上で視力0.5以上）である。このほか、色彩識別能力として赤色・青色・黄色の識別ができることが求められる。視野の150度の基準は、一眼の視力が基準に届かない場合に他眼に課されるもので、両眼・各眼の視力基準を満たす場合に全員へ別途課されるものではない。基準に届かない場合は、眼鏡等で矯正して基準に達するようにすることがまず進め方になり、適性試験（検査）に合格しなければ免許の更新はできないため、矯正でも届かないときは、眼科での精査と、運転を続けるかどうかを含めた相談へつなぐことが視能訓練士の関わる進め方である。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 運転には全員に視野150度以上の基準があると思われがちだが、視野の基準は一眼の視力が0.3に満たない場合などに他眼へ課されるものであり、通常は両眼0.7以上・各眼0.3以上という視力の基準で判定される。また、視力は裸眼でなければならないわけではなく、矯正視力を含めて判定される。
  provenance:
    source_ref: SRC-8100
    source: 道路交通法施行規則（昭和35年総理府令第60号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-8104（千葉県警察「適性試験（検査）の合格基準について」。免許種別ごとの視力・視野・深視力の基準が施行規則第23条と同じ値で示され、適性検査に合格しない場合は免許証の更新ができないこと、基準に達していない場合は眼鏡等により矯正することが示されている）
  uncertainty: 出典内の位置：道路交通法施行規則第23条第1項の表（視力・色彩識別能力・深視力の合格基準）。数値は条文の原文（両眼0.7・一眼0.3、他眼の視野左右150度・視力0.7、大型等は両眼0.8・一眼0.5、深視力は2.5メートルで3回の平均誤差2センチメートル以下、原付等は両眼0.5）で確認した。聴力・運動能力の基準は本カードの対象外とした。病気や障害がある場合の免許の可否の個別判断（一定の病気等に係る手続きなど）は公安委員会の判断事項であり、本カードでは扱わない。身体障害者手帳の等級評価は LW-003 が担う。
  curriculum:
    kokushi: 視能訓練士国試R9 IV 保健、医療、福祉、介護の推進の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LW-009
  domain: LW
  subdomain: 学校保健における視力検査と事後措置
  assertion:
    plain_statement_ja: 学校保健では、視力検査は就学時健康診断と、毎学年行う児童生徒等の定期健康診断の両方に位置づけられている。就学時健康診断では、視力は国際標準に準拠した視力表を用いて左右各別に裸眼視力を検査し、眼鏡を使用している者については矯正視力についても検査するほか、眼の疾病及び異常の有無も検査の項目になっている（学校保健安全法施行規則第3条第4号・第6号）。定期健康診断は毎学年6月30日までに行い、検査の項目には視力及び聴力と、眼の疾病及び異常の有無が含まれる（同規則第5条・第6条）。定期健康診断でも視力検査の方法は就学時の基準が準用され、眼鏡を使用している者の裸眼視力の検査は除くことができる扱いであり、視力などの予診的事項に属する検査は学校医による診断の前に実施し、学校医はその結果を活用して診断に当たる（同規則第7条）。健康診断を行った学校は、21日以内に結果を児童生徒等とその保護者（学生は本人）に通知するとともに、必要な医療を受けるよう指示することなど、定められた基準による事後措置をとらなければならない（同規則第9条）。したがって学校の視力検査は測って終わりではなく、結果の通知と、必要な場合に医療へつなぐ指示までが一続きの仕組みであり、視力の低下が見つかった子どもが眼科の受診へ進む入口になる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: 学校の視力検査は学校の中で完結する行事と思われがちだが、結果は21日以内に保護者へ通知され、必要な医療を受けるよう指示するなどの事後措置までが規則で定められており、医療へつなぐ仕組みとして位置づけられている。
  provenance:
    source_ref: SRC-8101
    source: 学校保健安全法施行規則（昭和33年文部省令第18号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/333M50000080018/
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-8102（学校保健安全法。就学時の健康診断（第11条）、児童生徒等の健康診断（第13条）、健康診断の結果に基づく措置（第14条）の根拠規定）
  uncertainty: 出典内の位置：学校保健安全法施行規則第3条第4号（就学時の視力の方法）・第6号（眼の疾病及び異常）、第5条（定期健康診断の時期は毎学年6月30日まで）、第6条第1項第4号・第5号（視力及び聴力、眼の疾病及び異常の有無）、第7条（第3条の準用と、視力検査は学校医の診断前に実施すること）、第9条（21日以内の通知と事後措置の基準）。学校現場で使われる視力の判定区分（1.0・0.7・0.3の視標による判定など）は省令の条文にはなく、文部科学省の手引き類の運用事項であるため、本カードの主張には入れなかった。3歳児健診は LW-002、特別支援教育は LW-006 が担う。
  curriculum:
    kokushi: 視能訓練士国試R9 VII 失明（視能障害）予防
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

- SRC-8100（道路交通法施行規則）と SRC-8102（学校保健安全法）・SRC-8103（身体障害者補助犬法）は、e-Gov の法令番号URLを登録側で確認のうえ補完されたい。本パートでは推測でURLを作らず、SRC-8100・SRC-8103 のカードでは url を null とし、SRC-8101 のみ e-Gov で実際に開いて確認したURLを書いた。
- SRC-8104（千葉県警察の公表ページ）のライセンス表示は、県のホームページの利用条件に基づく暫定の書き方である。登録側で千葉県の利用規約の正式な表示に合わせられたい。なお適性試験の基準そのものは主出典の施行規則第23条で確認済みであり、本ページは「合格しなければ更新できない」「眼鏡等で矯正する」という進め方の裏づけにのみ使った。
- 医療法施行規則（SRC-5816）の既存登録は NS1 由来で、カードの url は null とした。e-Gov の現行条文URLを登録側で統一されたい。
- LW-009 で触れなかった学校現場の視力判定区分（1.0・0.7・0.3）は、文部科学省の健康診断マニュアル類で本文確認ができれば、将来の改訂で補う余地がある。本パートでは省令で確認できる範囲に限った。

### パートB（VF・VN）

- SRC-8126（Wong & Plant 2015）の PMID は、独立検証で PubMed により 26141298 と確認し、出典表と VN-010 の出典欄に記入した。
- SRC-8123（Almubrad & Ogbuehi 2007）と SRC-8120（コンタクトレンズ診療ガイドライン第2版）の DOI は、原典（PMC・PubMed・日本眼科学会サイト）で表示を確認できなかったため null とした。
- SRC-8128（Dersu ら 2006）は Journal of Ophthalmic Medical Technology の論文で、全文は同誌系の公開テキストで読んだが、DOI・PMID の表示がなかったため null とした。巻号の細目（号・頁）は登録側で補完されたい。
- SRC-8131（ISO 8596:2017）の輝度の条項は規格の公開サンプルで確認した範囲であり、規格本文の正式な入手・照合は登録側への申し送りとする。VN-011 の主張のうち輝度の数値はこの規格に依拠する。
- SRC-8122 と SRC-8133 は、PMC 本文で CC の版種の明記を確認できなかったため RESTRICTED として扱った。登録側で誌のライセンス表示を再確認されたい。
- 国家試験（既存登録 SRC-6574、第56回）は、本パートのいずれのカードでも点に数えていない。個別の問題番号まで特定して裏づけに使う場合は、回・午前午後・問題番号と採点除外・正答訂正の確認を登録側と分担されたい。
- VF-009 で、染色薬が眼底検査の観察に与える影響については3点を組めなかったため扱っていない。必要なら次陣の候補とする。

### パートC（VB・VG）

- 第56回視能訓練士国家試験（SRC-6574）：本パートの各題材に対応する問題番号の特定と、採点除外・正答の訂正の有無の確認が未実施。確認できれば、VB-009〜011・VG-011〜014 の裏づけに1点ずつ追加できる。登録側で公式PDFを照合する機会があればお願いしたい。
- SRC-8152（Metsing & Mathebula 2022）は、独立検証で Crossref に CC BY 4.0 の明記を確認したため、出典表のライセンス表示と source_class を OPEN に改めた（PMID は存在しないことを確認した）。SRC-8155（Souza-Dias ら 2014）の PMID は独立検証で 25076471 と確認し出典表に記入した。ライセンス表示は本文で確認できなかったため RESTRICTED のまま、登録側の再確認事項とする。
- SRC-8159（Calvo-Maroto & Cerviño 2018、Clinical Optometry）は Dove Medical Press の論文で、PMC 本文の著作権表示は確認したが CC の版（3.0 か等）までは特定できなかったため RESTRICTED とした。
- SRC-8162（Kalev-Landoy ら 2007）と SRC-8163（Avila ら 2006）は、PMC の著者原稿の冒頭で確認できた範囲で第一著者を特定し「et al.」表記にした。登録側で出典マスターへ入れる際に共著者の全名を PubMed 書誌で補完されたい。
- VG-013 と SRC-7359（Martin 2018）の役割分担：同出典は VT2 の VG-006（細隙灯顕微鏡検査）の主出典であり、本パートの VG-013 ではスペキュラーマイクロスコピーを含む総説として裏づけに再利用した。出典マスター側で使うカードの欄に VG-013 を追加されたい。

### パートD（VW・VT）

- 国試（SRC-6574）の採点除外・正答訂正の最終確認：本パートで裏づけに使った第56回午前第36問（VT-010）・第58問（VW-009）・第65問（VW-010）について、厚生労働省の正答表で採点除外・訂正の対象でないことの最終照合は登録側にお願いしたい。作成側では公開された問題・正答の解説情報の範囲で、第1問が採点除外とされる情報に触れたが、対象の3問が除外・訂正に当たるという情報は得られなかった。
- SRC-8189（Shivani ら 2024、BMJ Open Ophthalmol）の PMID：PMC の掲載ページ（PMC11149116）に PMID の表示がなく、作成側では確認できなかったため null とした。登録時に PubMed で補完されたい。
- SRC-8186（PEDIG 2004、J AAPOS）の DOI：書誌（誌名・巻号・頁・PMID 15492733）は PubMed 系の記録で確認したが、DOI は原典で確認できなかったため null とした。
- SRC-8182（Sreelatha ら 2022）と SRC-8183（Kothari ら 2011）のライセンス：PMC 全文で CC 表示文を確認できなかったため、いずれも RESTRICTED として扱った。登録側で誌の標準ライセンス（CC BY-NC-SA 等）の確認ができれば、表示文の差し替えをお願いしたい。
- AAO PPP 2点（SRC-1301・SRC-1304）は既存登録を再利用し、本文の担当範囲の確認は VT1・VT2 の作成時の照合に基づく。本パートでは書誌の同一性のみ再確認した。

## 4. 作らなかった候補

### パートA（VO・LW）

なし（担当候補5件すべてを作成した）。

### パートB（VF・VN）

- VF-007（眼鏡レンズの頂点間距離換算とコンタクトレンズ度数への換算）：確かめた資料は、頂点間距離12ミリメートルを角膜面0ミリメートルへ換算する式と「−4.00D が −3.82D になる」計算例を本文に明記した Hirasawa ら 2017（Int J Ophthalmol、PMC5638978、PMID 29062776）と、術後屈折値を頂点間距離で調整してコンタクトレンズ度数を求めた Trivedi ら 2014（J AAPOS、PMC4080905、PMID 24924278）の2点で、いずれも本文を全文読めた。しかし、換算式そのものを本文で示す3点目は、ウェブ解説や計算ツール（点に数えない資料）以外では見つからず、国家試験についても個別の問題番号（回・午前午後・問題番号）と採点除外・正答訂正の有無を原典で特定できなかったため、論文2点＋国試1点の見込みは本パートでは組めなかった。式は定義から導出できるが、3点確認のルール上、導出だけで3点目に代えることはせず、欠番とした。登録側で国試の該当問題を特定できれば、次陣で再挑戦できる。

### パートC（VB・VG）

なし。担当候補7件（VB-009・VB-010・VB-011、VG-011・VG-012・VG-013・VG-014）すべてについて、本文を全文読める論文で3点を組めたため、全件を作成した。なお、各候補で当初想定されていた「論文2点＋国試1点」の組み立ては、第56回視能訓練士国家試験（SRC-6574）の公式本文の照合（問題番号・採点除外・正答訂正の確認）を本パートの作成作業中に完了できなかったため用いず、全カードを論文3点（VB-011 は論文2点＋既存登録の臨床試験論文1点、VG-013 は新規論文2点＋既存登録の総説1点）で組んだ。国試を裏づけに使わなかったのは、点が足りなかったためではなく、公式本文で確認できていない問題番号を書かないためである。

### パートD（VW・VT）

- なし。担当候補7件（VW-008・VW-009・VW-010・VW-011・VT-010・VT-011・VT-012）はすべて、本文を全文読める論文・ガイドラインと国試の組み合わせで3点を組めたため作成した。欠番はない。
- 条件付き候補 VT-010 は、論文（本文）2点（SRC-7389・SRC-8181）と国試1点（SRC-6574、午前第36問）で3点が組めたため作成した。ただし国試の点は「弱視の評価指標は矯正視力である」範囲に限り、成功の定義の数値基準は研究ごとに異なるため主張文には入れていない（カードの uncertainty 参照）。

## 5. 納品前検証の記録（作成時）

### パートA（VO・LW）

- 法令はすべて e-Gov 法令検索の現行本文または条文を引用する公的資料で照合した。医療法第1条の4第2項（説明と理解）、医療法施行規則第1条の11第2項第3号（責任者配置・研修・保守点検計画の策定と適切な実施・情報収集）、道路交通法第14条第1項と施行令第8条（白杖は白色又は黄色、盲導犬の定義）、道路交通法施行規則第23条（適性試験の合格基準の表）、学校保健安全法施行規則第3条・第5条・第6条・第7条・第9条（就学時と定期の視力検査、21日以内の通知と事後措置）を、それぞれ本文で確認した。
- 数値は条文・公表資料の本文で確認したものだけを書いた。運転の基準（両眼0.7・一眼0.3、他眼の視野左右150度、大型等は両眼0.8・一眼0.5、深視力は2.5メートルで3回の平均誤差2センチメートル以下、原付等は両眼0.5）は施行規則第23条の原文と千葉県警察の公表ページで一致を確認した。学校保健の「毎学年6月30日まで」「21日以内」も省令の原文で確認した。確認できなかった数値（学校の視力判定区分など）は主張に入れていない。
- 出典の重複照合：sources.yaml を題名で検索し、視能訓練士法＝SRC-5453、医療法施行規則＝SRC-5816、医療法＝SRC-5865、道路交通法＝SRC-6960、道路交通法施行令＝SRC-6961、障害福祉サービスの内容＝SRC-3864 の既存登録を確認して再利用した。道路交通法施行規則・学校保健安全法施行規則・学校保健安全法・身体障害者補助犬法には既存登録がなかったため新規 SRC-8100〜8103 を割り当て、千葉県警察の公表ページに SRC-8104 を割り当てた。VT1・VT2 の出典表にも同名出典の重複はないことを確認した。
- 全カードで condition.region が「日本」、condition.対象 が「視能訓練士の学生」、curriculum.core_curriculum が null、kokushi が担当指示の対応大項目と一致する「視能訓練士国試R9 …」の値であることを確認した。history 欄は付けていない。

### パートB（VF・VN）

- 書誌の照合方法：著者・誌名・巻号・頁・年・DOI・PMID は、PMC の全文ページ、PubMed の書誌、日本眼科学会サイトのガイドライン全文 PDF、誌（BMJ）の全文ページで確認した。出典マスター（~/workspace/cleanroom-facts/data/sources/sources.yaml）を DOI・PMID・題名で検索し、新規14件はいずれも既存登録と重複しないことを確認した。VT1・VT2 の出典表も確認し、SRC-1266（緑内障診療ガイドライン第5版）のみを再利用した。
- 3点の内訳：VF-008 はガイドライン（SRC-8120）＋論文2点（SRC-8121、SRC-8122）。VF-009 は論文3点（SRC-8123、SRC-8124、SRC-8125）。VN-010 は論文3点（SRC-8126、SRC-8127、SRC-8128）。VN-011 は論文2点（SRC-8129、SRC-8130）＋規格資料1点（SRC-8131）。VN-012 はガイドライン（SRC-1266、再利用）＋論文2点（SRC-8132、SRC-8133）。いずれも本文を全文読めた資料だけで組み、教科書・抄録のみ・ウェブ解説は点に数えていない。
- 数値の扱い：3点で一致した数値だけを主張文に入れた（VN-011 の背景輝度80〜320 cd/m2 と推奨200 cd/m2、視標輝度は背景の15%以下。VN-012 の GPA の段階づけ＝2回連続で「可能性あり」・3回連続で「可能性が高い」）。資料間で一致しなかった、または1点にしかなかった数値（VF-008 のベースカーブの加算量、VF-009 の眼圧低下量、VN-010 の視標移動速度、VN-011 の照度変化あたりの視力変化量と検査距離5メートル、VN-012 の傾きのカットオフ）は主張文に入れず、各カードの uncertainty にその旨を明記した。
- ライセンス：CC BY 4.0 の明記を PMC 本文で確認できた SRC-8129 のみ OPEN とし、それ以外は、オープンアクセス表示があっても CC の明記を確認できないものを含め、すべて RESTRICTED・legal_basis B とした。

### パートC（VB・VG）

- 書誌の照合方法：全出典について、PMC の全文ページ（著者名・誌名・巻号・頁・年・DOI・PMID・PMCID の表示）で書誌を確認した。SRC-8155 は SciELO の全文（Arq Bras Oftalmol. 2014;77(2):88-90、DOI 10.5935/0004-2749.20140022）で、SRC-8165 は PubMed の書誌表示でも著者名を照合した。出典の重複照合は、作成前に cleanroom-facts の sources.yaml を全候補の PMID で検索し、新規19件はいずれも既存登録がないことを確認した（再利用の SRC-7389・SRC-7359 のみ既存）。VT1・VT2 の出典表とも重複がないことを確認した。
- 3点の内訳：VB-009＝論文3点（SRC-8150・8151・8152）。VB-010＝論文3点（SRC-8153・8154・8155）。VB-011＝論文2点（SRC-8156・8157）＋既存登録の臨床試験論文1点（SRC-7389）。VG-011＝総説3点（SRC-8158・8159・8160）。VG-012＝総説1点＋研究論文2点（SRC-8161・8162・8163）。VG-013＝論文2点（SRC-8164・8165）＋既存登録の総説1点（SRC-7359）。VG-014＝論文3点（SRC-8166・8167・8168）。国試は全カードで点に数えていない。
- 数値の扱い：正常値・基準値に当たる数値は、3点で一致する単一の範囲が得られたものがなかったため、全カードで主張文に入れなかった。具体的には、VB-011 の融像幅の正常範囲（対象・方法で幅が異なる）、VG-013 の細胞密度の基準値（集団で大きく異なる）、VG-014 の光学式の測定不能率（濃い白内障に限った単一研究の結果）は、いずれも uncertainty に資料間の違いとして明記した。VB-010 の「3ステップすべてを満たすのは70％」は単一研究（SRC-8153）の結果であるため、主張文では定性的に「そろわない例がある」と書き、数値は uncertainty に出典を特定して記録した。
- ライセンスの扱い：CC BY 4.0 の明記を本文で確認できた SRC-8166 のみ OPEN とし、それ以外は、CC BY-NC 系の表示があるものを含め VT2 の扱いにそろえて RESTRICTED とした。CC 表示を確認できなかった新規出典（SRC-8150・8151・8152・8155・8156・8159・8162・8163・8165・8167）は、その旨を出典表のライセンス表示欄に書いた。

### パートD（VW・VT）

- 書誌の照合方法：新規出典12件はすべて PMC の全文ページまたは出版社ページで、著者・誌名・巻号・頁・年・DOI・PMID・PMCID を原典表示と照合した（2026-12-07）。出典マスター（sources.yaml）を DOI・PMID・題名で検索し、新規12件すべてに既存登録がないことを確認した。VT1・VT2 の出典表も確認し、SRC-1301・SRC-1304・SRC-6574・SRC-7389 は再利用とした。
- 3点の内訳：VW-008 は論文2点（SRC-8180・SRC-8181）とガイドライン1点（SRC-1304）。VW-009 はガイドライン2点（SRC-1304・SRC-1301）と論文2点（SRC-8182・SRC-8183）、国試は裏づけ。VW-010 はガイドライン1点（SRC-1304）と論文1点（SRC-8184）と国試1点（SRC-6574 午前第65問）。VW-011 は論文3点（SRC-8185・SRC-8186・SRC-8187）とガイドライン1点（SRC-1301）。VT-010 は論文2点（SRC-7389・SRC-8181）と国試1点（SRC-6574 午前第36問）。VT-011 は Cochrane レビュー本文（SRC-8188）と CITT の臨床研究本文（SRC-7389）で、効果の主張はこの2点で方向性が一致する範囲に限った。VT-012 は臨床研究・質的研究の本文3点（SRC-8189・SRC-8190・SRC-8191）とガイドライン1点（SRC-1301）。
- 数値の扱い：主張文に数値を入れたのは VW-011 の再発の割合（およそ4分の1）のみで、PEDIG の前向き研究とその解析・総説の3点で同じ値を確認した（ただし同じコホートの報告である点は uncertainty に明記）。Newcastle Control Score の合計点、部分調節性内斜視の残存角の境目、輻湊不全の成功率・リスク比、遮閉の実施率の改善幅などは、版や定義が資料間でそろわないため主張文に入れず、必要なものは uncertainty に理由を書いた。
- 評価尺度の項目文は写さず、構成だけを自作の文で書いた（VW-008）。StatPearls は出典に使っていない。ウェブ解説（EyeWiki 等）は調査の手がかりにのみ使い、点には数えていない。

### 組み立て時の機械チェック（本体）

- 最終ファイルの YAML ブロックをパースし直し、カード 24 件・ID の重複なしを確認した。スキーマ（schema/fact.schema.json）照合エラーは0件だった。
- 出典表の「使うカード」は、パースしたカードの source_ref と corroboration 内の SRC 番号から再計算した値で、全行が一致した。カードが参照する SRC はすべて出典表にあり、出典表の全行がカードから使われている。
- condition.region は全件「日本」、kokushi は全件「視能訓練士国試R9 …」の形、core_curriculum は全件 null であることを機械的に確認した。
- 新規出典 50 件は SRC-8100〜8199 の範囲内で、未使用は 8105〜8119、8134〜8149、8169〜8179、8192〜8199 で、冒頭の記述と一致する。

## 6. 納品前検証の記録（独立検証）

作成と分離して、最終ファイル自体を検証した（2026-12-07）。詳細は検証担当の記録による。

- 重大な食い違いはなかった。カード24件、スキーマ照合エラー0件、出典表62行（新規50＋再利用12）とカード参照は完全一致し、未使用 SRC 範囲（8105〜8119、8134〜8149、8169〜8179、8192〜8199）の記述も実数と一致した。欠番は VF-007 のみで §4 と一致し、保留6件と同じ題材はなかった。
- 書誌は原典で照合し、PMID を持つものは全件一致した。補完できた細目を反映した：SRC-8126 の PMID 26141298（出典表と VN-010 の出典欄）、SRC-8155 の PMID 25076471、SRC-8186 の DOI（10.1016/S1091853104001612）、SRC-8162・8163 の共著者全名。SRC-8189・8152 の PMID が存在しないことも確認し、null は妥当だった。
- ライセンスの訂正：SRC-8152 は Crossref に CC BY 4.0 の明記があったため OPEN に改めた。指定の4件（SRC-8122・8133・8182・8183）の RESTRICTED はいずれも妥当で、表示文を原典の表示（CC BY-NC 3.0、CC BY-NC-ND 4.0、CC BY-NC-SA）に差し替えた。
- 法令系は、LW-008 の運転基準が道路交通法施行規則第23条の原文と全値一致し、パートA の条文特定も正確だった。軽微な点として、LW-008 の両眼0.8の区分の列挙に中型・準中型が含まれていなかったため、主張文に補った。VT-010 は題材が評価指標の整理に狭められ「終了の判断」の手順を含んでおらず、国試の裏づけの扱いと採点除外の最終照合が未了である旨の記録も妥当だった。融像幅の正常範囲・内皮細胞密度の基準値は主張文に入っていない。
- 軽微な表記の修正として、SRC-8158・8184 の共著者を全名にし、SRC-8181 の題名を原典どおりに直した。未解決として残すもの：SRC-8131（ISO 8596:2017）の輝度の条項の規格本文での正式な照合。

