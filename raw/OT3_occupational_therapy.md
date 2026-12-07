# 作業療法 第3陣（OT3）— OP・OE・OB・ON・OM・OD・OL・OI・OW・OU（25件）

依頼：`docs/tasks/round_OT3_request.md`（三原弘、2026-12-07）。もとになる分割案：`proposals/new_professions/BATCH3_PROPOSAL_20261207.md` 第3部 3. 作業療法（候補33件）。登録側の検討：`proposals/new_professions/review_batch3_20261207.md`。受け入れ仕様：`docs/tasks/specs/roundOT3.yaml`（目標16〜35件）。

- 作成は25件（OP 2、OE 6、OB 3、ON 3、OM 1、OD 3、OL 2、OI 1、OW 2、OU 2）。候補33件のうち8件は、3点確認（CLAUDE.md §4、2026-12-06 三原の決定）が組めなかったため作らず、欠番とした（OP-009、OU-008、OU-009、OE-008、OE-011、OM-009、OI-008、OI-010。理由は §4）。条件付きの2件（OE-008 作業遂行の課題分析、OM-009 精神科の集団作業療法）は、成書の本文（版と頁を書けるもの）の確保という条件を満たせず、いずれも作らなかった。
- 出典は新規47件（SRC-7600〜7699 の範囲内）と再利用17件。このほかに、作らなかった候補や関連題材の検討で参照しただけの出典2件（SRC-5818、SRC-6713）を出典表に残した。未使用の番号は SRC-7608〜7619、SRC-7628〜7639、SRC-7653〜7659、SRC-7673〜7680、SRC-7686〜7699 で、今後も使わない。なお WHO『車椅子提供ガイドライン』（2023）は2つのパートで別々に新規登録しかけたため SRC-7620 に統一し、重複側の SRC-7680 は未使用とした。
- kokushi は全件「OT国試R6 …」の形で記入し、分割案の被覆表の「対応する大項目」と一致させた。core_curriculum は全件 null（協会のモデル・コア・カリキュラム／教育ガイドラインの番号・項目名を原典で確認できなかったため。第1陣・第2陣からの継続課題として §3 に記録）。
- 国家試験の問題と正答は、OI-009（第59回午後20）と OW-008（第55回午後36）の裏づけにだけ使い、主出典にはしていない。いずれも厚生労働省の公表で採点除外・正答訂正の対象でないことを確かめ、回・午前午後・問題番号を各カードの uncertainty に書いた。他の候補では、問題の特定と公式確認まで至らなかったため点に数えていない。
- 出題基準の大項目 III-8（疾患、障害の評価）は OE-013（脳卒中後の上肢機能の評価）で、IV-2（心身機能、身体構造への治療）は OB-006（慢性疼痛への活動管理）で、それぞれ個別の題材により部分的に覆った。総論のカードは作っていない（依頼文の指定どおり）。

## §1 出典表

### 既存出典（再利用）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-4431 | 日本脳卒中学会 脳卒中ガイドライン委員会 編. 脳卒中治療ガイドライン2021〔改訂2025〕（第3版）. 協和企画. 2025（ISBN 978-4-87794-241-0） | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | OE-013（裏づけ）、OE-015（裏づけ） |
| SRC-5818 | 日本褥瘡学会（編）. 褥瘡予防・管理ガイドライン 第5版. 照林社. 2022年. ISBN 978-4-7965-2553-4 | null | null | ライセンス表示を確認できず | B | RESTRICTED | OW-007（検討で参照。本文は有料書籍で読めず点に数えていない。OW-002 の主出典） |
| SRC-5834 | 厚生労働省. 介護予防マニュアル第4版. 令和4年3月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OE-014 |
| SRC-5900 | 理学療法士及び作業療法士法（昭和40年法律第137号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | OP-007（裏づけ）、OU-006（裏づけ） |
| SRC-5963 | 補装具の種目、購入又は修理に要する費用の額の算定等に関する基準（平成18年9月29日 厚生労働省告示第528号、令和8年8月31日 こども家庭庁・厚生労働省告示第9号による第18次改正までを反映した現行版） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | OE-012（裏づけ）、OW-008（裏づけ） |
| SRC-5964 | 補装具の適切な支給実現のための制度・仕組みの提案に関する研究班. 補装具費支給判定基準マニュアル ―支援者のための―. 平成28年3月（平成27年度厚生労働科学研究費補助金（障害者対策総合研究事業）、国立障害者リハビリテーションセンター研究所） | null | null | 厚生労働科学研究費補助金による研究報告書（ライセンス表示を確認できず） | B | GOV_JP | OE-012（裏づけ）、OW-008（裏づけ） |
| SRC-6000 | 一般社団法人日本作業療法士協会. 作業療法の定義（2018年5月26日 定時社員総会承認） | null | null | 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OP-007（裏づけ） |
| SRC-6023 | Cicerone KD, Goldin Y, Ganci K, et al. Evidence-based cognitive rehabilitation: systematic review of the literature from 2009 through 2014. Arch Phys Med Rehabil. 2019;100(8):1515-1533 | 10.1016/j.apmr.2019.02.011 | 30926291 | 出版社（Elsevier）の標準的な利用条件（Crossref のライセンス情報はテキスト・データマイニング用のみ） | B | RESTRICTED | ON-010、ON-011 |
| SRC-6044 | Gitlin LN, Winter L, Dennis MP, Hodgson N, Hauck WW. A biobehavioral home-based intervention and the well-being of patients with dementia and their caregivers: the COPE randomized trial. JAMA. 2010;304(9):983-991 | 10.1001/jama.2010.1253 | 20810376 | JAMA（American Medical Association、CC表示なし） | B | RESTRICTED | OL-007（裏づけ） |
| SRC-6060 | Schaaf RC, Benevides T, Mailloux Z, et al. An intervention for sensory difficulties in children with autism: a randomized trial. J Autism Dev Disord. 2014;44(7):1493-1506 | 10.1007/s10803-013-1983-8 | 24214165 | CC BY 2.0 | B | OPEN | OD-009（裏づけ） |
| SRC-6062 | Novak I, McIntyre S, Morgan C, Campbell L, Dark L, Morton N, Stumbles E, Wilson SA, Goldsmith S. A systematic review of interventions for children with cerebral palsy: state of the evidence. Dev Med Child Neurol. 2013;55(10):885-910 | 10.1111/dmcn.12246 | 23962350 | 出版社（Wiley）の利用条件（オープンライセンスではない） | B | RESTRICTED | OD-010（裏づけ） |
| SRC-6063 | 文部科学省. 障害のある子供の教育支援の手引～子供たち一人一人の教育的ニーズを踏まえた学びの充実に向けて～. 令和3年6月 | null | null | 政府標準利用規約（文部科学省ホームページ） | B | GOV_JP | OD-011（裏づけ） |
| SRC-6616 | 障害者の日常生活及び社会生活を総合的に支援するための法律（平成17年法律第123号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | OI-009、OW-008 |
| SRC-6713 | 厚生労働行政推進調査事業費補助金（慢性の痛み政策研究事業）研究班（監修）、慢性疼痛診療ガイドライン作成ワーキンググループ（編）. 慢性疼痛診療ガイドライン. 真興交易医書出版部. 2021 | null | null | 書籍（研究班・学会連合の著作物、CC 表示なし） | B | RESTRICTED | OB-006（関連参照のみ。裏づけの点には数えない） |
| SRC-6803 | Fisher AG. Occupational Therapy Intervention Process Model: A Model for Planning and Implementing Top-down, Client-centered, and Occupation-based Interventions. Fort Collins, CO: Three Star Press; 2009 | null | null | 書籍（Three Star Press、CC表示なし） | B | RESTRICTED | OE-009（裏づけ）、OE-010（裏づけ） |
| SRC-6860 | Dunn W. Supporting children to participate successfully in everyday life by using sensory processing knowledge. Infants & Young Children. 2007;20(2):84-101 | 10.1097/01.IYC.0000264477.05076.5d | null | Wolters Kluwer Health / Lippincott Williams & Wilkins（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OD-009（裏づけ） |
| SRC-6880 | 厚生労働省. 令和6年版 理学療法士作業療法士国家試験出題基準（令和6年の理学療法士・作業療法士国家試験から適用） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OU-006（裏づけ）、OU-007（裏づけ） |
| SRC-6881 | 一般社団法人日本作業療法士協会 教育部. 作業療法教育ガイドライン（作業療法士養成教育モデル・コア・カリキュラムを含む）. 2019年10月 | null | null | 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OU-007（裏づけ） |
| SRC-6885 | 厚生労働省. 理学療法士作業療法士養成施設ガイドライン（平成30年10月5日改正、令和2年4月1日適用） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OU-007 |

### 新規出典（SRC-7600〜7699）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-7600 | 厚生労働省. 医療スタッフの協働・連携によるチーム医療の推進について（平成22年4月30日 医政発0430第1号 厚生労働省医政局長通知） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OP-007 |
| SRC-7601 | 一般社団法人日本作業療法士協会. 協会案内2024（作業療法の定義、法による定義、作業療法の範囲、活躍の場を収載） | null | null | 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OP-007（裏づけ） |
| SRC-7602 | Lim KH, Iwama MK. Emerging models: an Asian perspective — the Kawa (River) Model. In: Duncan EAS (ed). Foundations for Practice in Occupational Therapy. 4th ed. Edinburgh: Elsevier Churchill Livingstone; 2006 | null | null | 書籍の章（Elsevier、CC表示なし） | B | RESTRICTED | OP-008 |
| SRC-7603 | Naidoo O, Christopher CJ, Lingah T, Mnguni S, et al. The Kawa Model: a self-reflection tool for occupational therapy student development in practice placements in Australia. Occup Ther Int. 2023;2023:2768898 | 10.1155/2023/2768898 | 36711189 | CC BY（Occupational Therapy International、Wiley/Hindawi） | F | OPEN | OP-008（裏づけ） |
| SRC-7604 | Ober JL, Newbury RS, Lape JE. The dynamic use of the Kawa Model: a scoping review. Open J Occup Ther. 2022;10(2):Article 7 | 10.15453/2168-6408.1952 | null | オープンアクセス誌（ScholarWorks@WMU で無料公開。CC 表示は確認できなかった） | B | RESTRICTED | OP-008（裏づけ） |
| SRC-7605 | 一般社団法人日本作業療法士協会. 倫理綱領・倫理綱領解説・作業療法士の職業倫理指針（職業倫理指針は2023年10月21日理事会で改訂案を承認） | null | null | 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OU-006 |
| SRC-7606 | World Federation of Occupational Therapists. Code of Ethics (revised, Council Meeting 2016) | null | null | 世界作業療法士連盟の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OU-006（裏づけ） |
| SRC-7607 | 理学療法士及び作業療法士の学校養成施設指定規則（現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | OU-007（裏づけ） |
| SRC-7620 | World Health Organization. Wheelchair provision guidelines. Geneva: World Health Organization; 2023 | null | null | CC BY-NC-SA 3.0 IGO（WHO 刊行物の標準表示） | B | RESTRICTED | OE-012、OW-007（裏づけ） |
| SRC-7621 | 一般社団法人日本作業療法士協会. 作業療法ガイドライン2024年度版. 一般社団法人日本作業療法士協会; 2024 | null | null | 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OE-009、OE-010（裏づけ） |
| SRC-7622 | American Occupational Therapy Association. Occupational Therapy Practice Framework: Domain and Process — Fourth Edition. Am J Occup Ther. 2020;74(Suppl 2):7412410010 | 10.5014/ajot.2020.74S2001 | 34780625 | 米国作業療法士協会（AOTA）の公式文書（© 2020 American Occupational Therapy Association、CC等のオープンライセンスではない） | B | RESTRICTED | OE-009（裏づけ）、OE-010 |
| SRC-7623 | Prange-Lasonder GB, Alt Murphy M, Lamers I, Hughes AM, Buurke JH, Feys P, Keller T, Klamroth-Marganska V, Tarkka I, Timmermans A, Burridge JH. European evidence-based recommendations for clinical assessment of upper limb in neurorehabilitation (CAULIN): data synthesis from systematic reviews, clinical practice guidelines and expert consensus. J Neuroeng Rehabil. 2021;18:162 | 10.1186/s12984-021-00951-y | 34749752 | CC BY 4.0（Journal of NeuroEngineering and Rehabilitation、BioMed Central） | F | OPEN | OE-013 |
| SRC-7624 | Pohl J, Held JPO, Verheyden G, Alt Murphy M, Engelter S, Flöel A, Keller T, Klamroth-Marganska V, Lamers I, Lindberg P, Schwab S, Veerbeek JM. Consensus-Based Core Set of Outcome Measures for Clinical Motor Rehabilitation After Stroke — A Delphi Study. Front Neurol. 2020;11:875 | 10.3389/fneur.2020.00875 | 33013624 | CC BY 4.0（Frontiers in Neurology、Frontiers） | F | OPEN | OE-013（裏づけ） |
| SRC-7625 | Huang EY, Lam SC. Review of frailty measurement of older people: Evaluation of the conceptualization, included domains, psychometric properties, and applicability. Aging Med. 2021;4(4) | null | 34964008 | CC BY-NC-ND 4.0（© 2021 The Authors、Aging Medicine、Wiley） | B | RESTRICTED | OE-014（裏づけ） |
| SRC-7626 | Blum L, Korner-Bitensky N. Usefulness of the Berg Balance Scale in stroke rehabilitation: a systematic review. Phys Ther. 2008;88(5):559-566 | 10.2522/ptj.20070205 | 18292215 | 出版社（Oxford University Press、Physical Therapy）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | OE-015 |
| SRC-7627 | Miyata K. Berg Balance Scale is a valid measure for plan interventions and for assessing changes in postural balance in patients with stroke. J Rehabil Med. 2022;54:4443 | 10.2340/jrm.v54.4443 | 36484715 | CC BY-NC 4.0（Journal of Rehabilitation Medicine、Medical Journals Sweden） | B | RESTRICTED | OE-015（裏づけ） |
| SRC-7640 | Guy L, McKinstry C, Bruce C. Effectiveness of pacing as a learned strategy for people with chronic pain: a systematic review. Am J Occup Ther. 2019;73(3):7303205060p1-7303205060p10 | 10.5014/ajot.2019.028555 | 31120836 | American Occupational Therapy Association（American Journal of Occupational Therapy、CC等のオープンライセンスではない） | B | RESTRICTED | OB-006 |
| SRC-7641 | Antcliff D, et al. Activity pacing: moving beyond taking breaks and slowing down. Qual Life Res. 2018;27(7):1933-1935 | 10.1007/s11136-018-1794-7 | 29396652 | CC BY 4.0（© The Author(s) 2018、PMC 掲載ページの表示による） | F | OPEN | OB-006（裏づけ） |
| SRC-7642 | Andrews NE, Strong J, Meredith PJ. Activity pacing, avoidance, endurance, and associations with patient functioning in chronic pain: a systematic review and meta-analysis. Arch Phys Med Rehabil. 2012;93(12):2109-2117 | null | 22728699 | 出版社（Elsevier）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | OB-006（裏づけ） |
| SRC-7643 | National Institute for Health and Care Excellence. Stroke rehabilitation in adults. NICE guideline NG236. 2023 | null | null | NICE（© NICE、ガイドライン本文は NICE のウェブサイトで全文公開） | B | RESTRICTED | OB-007（裏づけ）、ON-009 |
| SRC-7644 | Intercollegiate Stroke Working Party. National Clinical Guideline for Stroke for the UK and Ireland. London: Intercollegiate Stroke Working Party; 2023 | null | null | ガイドライン（Intercollegiate Stroke Working Party、本文は strokeguideline.org で全文公開） | B | RESTRICTED | OB-007、ON-009（裏づけ） |
| SRC-7645 | Gillen G, Nilsen DM, Attridge J, Banakos E, Morgan M, Winterbottom L, York W. Effectiveness of interventions to improve occupational performance of people with cognitive impairments after stroke: an evidence-based review. Am J Occup Ther. 2015;69(1):6901180040p1-6901180040p9 | 10.5014/ajot.2015.012138 | 25553743 | American Occupational Therapy Association（American Journal of Occupational Therapy、CC等のオープンライセンスではない） | B | RESTRICTED | ON-009（裏づけ）、ON-011（裏づけ） |
| SRC-7646 | Ada L, Foongchomcheay A, Canning CG. Supportive devices for preventing and treating subluxation of the shoulder after stroke. Cochrane Database Syst Rev. 2005;(1):CD003863 | 10.1002/14651858.CD003863.pub2 | 15674917 | Cochrane Database of Systematic Reviews（Wiley）。PMC 収載のフリー記事だが、CC等のオープンライセンスの表示は確認できなかった | B | RESTRICTED | OB-007（裏づけ） |
| SRC-7647 | Omura KM, Folha OADC, Moreira PS, Bittencourt ES, Seabra AD, Cardoso MM. Energy conservation, minimum steps, and adaptations when needed: a scoping review. Hong Kong J Occup Ther. 2022;35(2):125-136 | 10.1177/15691861221137223 | 36467518 | オープンアクセス誌（SAGE、PMC 収載。CC 表示は本文で確認できなかったため RESTRICTED として扱う） | B | RESTRICTED | OB-008 |
| SRC-7648 | Kim S, Xu Y, Dore K, Gewurtz R, Larivière N, Letts L. Fatigue self-management led by occupational therapists and/or physiotherapists for chronic conditions: a systematic review and meta-analysis. Chronic Illn. 2022;18(3):441-457 | 10.1177/17423953211039783 | 34515530 | CC BY 4.0（© The Author(s) 2021、PMC 掲載ページの表示による） | F | OPEN | OB-008（裏づけ） |
| SRC-7649 | Blikman L, Huisstede B, Kooijmans H, Stam H, Bussmann H, van Meeteren J. Effectiveness of energy conservation treatment in reducing fatigue in multiple sclerosis: a systematic review and meta-analysis. Arch Phys Med Rehabil. 2013;94(7):1360-1376 | 10.1016/j.apmr.2013.01.025 | 23399455 | 出版社（Elsevier）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | OB-008（裏づけ） |
| SRC-7650 | Moinuddin A, et al. A systematic review on strategy training: a novel standardized occupational therapy program for apraxia patients to perform activities of daily living. Cureus. 2022;14(3):e23547 | 10.7759/cureus.23547 | 35494920 | CC BY 4.0（© 2022 Moinuddin et al.、PMC 掲載ページの表示による） | F | OPEN | ON-010（裏づけ） |
| SRC-7651 | Alashram AR, Annino G, Aldajah S, Raju M, Padua E. Rehabilitation of limb apraxia in patients following stroke: a systematic review. Appl Neuropsychol Adult. 2022;29(6):1658-1668 | 10.1080/23279095.2021.1900188 | 33851895 | 出版社（Taylor & Francis）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | ON-010（裏づけ） |
| SRC-7652 | Krasny-Pacini A, Chevignard M, Evans J. Goal management training for rehabilitation of executive functions: a systematic review of effectiveness in patients with acquired brain injury. Disabil Rehabil. 2014;36(2):105-116 | 10.3109/09638288.2013.777807 | 23597002 | 出版社（Taylor & Francis）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | ON-011（裏づけ） |
| SRC-7660 | Christie L, Inman J, Davys D, Cook PA. A systematic review into the effectiveness of occupational therapy for improving function and participation in activities of everyday life in adults with a diagnosis of depression. J Affect Disord. 2021;282:962-973 | 10.1016/j.jad.2020.12.080 | 33601741 | 出版社（Elsevier）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | OM-010 |
| SRC-7661 | Phadsri S, Shioji R, Tanimura A, Jaknissai J, Apichai S, Sookruay T. Nonpharmacological Treatment for Supporting Social Participation of Adults with Depression. Occup Ther Int. 2021;2021:8850364 | 10.1155/2021/8850364 | 34007254 | CC BY（© 2021 Phadsri et al.、Hindawi） | F | OPEN | OM-010（裏づけ） |
| SRC-7662 | Uphoff E, Ekers D, Robertson L, Dawson S, Sanger E, South E, Samaan Z, Richards D, Meader N, Churchill R. Behavioural activation therapy for depression in adults. Cochrane Database Syst Rev. 2020;2020(7):CD013305 | 10.1002/14651858.CD013305.pub2 | 32628293 | Cochrane Database of Systematic Reviews（© The Cochrane Collaboration、Wiley。CC等のオープンライセンスではない） | B | RESTRICTED | OM-010（裏づけ） |
| SRC-7663 | Piller A, McHugh Conlin J, Glennon TJ, Andelin L, Auld-Wright K, Teng K, Tarver T. Systematic review of sensory-based interventions for children and youth (2015–2024). Front Pediatr. 2025;13:1720179 | 10.3389/fped.2025.1720179 | 41321460 | CC BY（© 2025 Piller et al.、Frontiers） | F | OPEN | OD-009 |
| SRC-7664 | Novak I, Morgan C, Fahey M, Finch-Edmondson M, Galea C, Hines A, et al. State of the Evidence Traffic Lights 2019: Systematic Review of Interventions for Preventing and Treating Children with Cerebral Palsy. Curr Neurol Neurosci Rep. 2020;20(2):3 | 10.1007/s11910-020-1022-z | 32086598 | CC BY 4.0（© The Author(s) 2020、Springer） | F | OPEN | OD-010 |
| SRC-7665 | Engel C, Lillie AK, Zurawski S, Travers BG. Curriculum-Based Handwriting Programs: A Systematic Review With Effect Sizes. Am J Occup Ther. 2018;72(3):7203205010p1-7203205010p8 | 10.5014/ajot.2018.027110 | 29689170 | American Occupational Therapy Association（© 2018 AOTA。CC等のオープンライセンスではない） | B | RESTRICTED | OD-011 |
| SRC-7666 | Hoy MMP, Egan MY, Feder KP. A systematic review of interventions to improve handwriting. Can J Occup Ther. 2011;78(1):13-25 | 10.2182/cjot.2011.78.1.3 | 21395194 | SAGE Publishing（Canadian Journal of Occupational Therapy。CC等のオープンライセンスではない） | B | RESTRICTED | OD-011（裏づけ） |
| SRC-7667 | Graff MJL, Vernooij-Dassen MJM, Thijssen M, Dekker J, Hoefnagels WHL, Olde Rikkert MGM. Community based occupational therapy for patients with dementia and their care givers: randomised controlled trial. BMJ. 2006;333(7580):1196 | 10.1136/bmj.39001.688843.BE | 17114212 | BMJ Publishing Group（© 2006。CC等のオープンライセンスではない） | B | RESTRICTED | OL-007 |
| SRC-7668 | Clemson L, Stark S, Pighills AC, Fairhall NJ, Lamb SE, Ali J, Sherrington C. Environmental interventions for preventing falls in older people living in the community. Cochrane Database Syst Rev. 2023;2023(3):CD013258 | 10.1002/14651858.CD013258.pub2 | 36893804 | Cochrane Database of Systematic Reviews（© 2023 The Cochrane Collaboration、Wiley。CC等のオープンライセンスではない） | B | RESTRICTED | OL-008 |
| SRC-7669 | Gillespie LD, Robertson MC, Gillespie WJ, Sherrington C, Gates S, Clemson L, Lamb SE. Interventions for preventing falls in older people living in the community. Cochrane Database Syst Rev. 2012;(9):CD007146 | 10.1002/14651858.CD007146.pub3 | 22972103 | Cochrane Database of Systematic Reviews（Wiley。CC等のオープンライセンスの表示は確認できなかった） | B | RESTRICTED | OL-008（裏づけ） |
| SRC-7670 | Stark S, Keglovits M, Arbesman M, Lieberman D. Effect of Home Modification Interventions on the Participation of Community-Dwelling Adults With Health Conditions: A Systematic Review. Am J Occup Ther. 2017;71(2):7102290010p1-7102290010p11 | 10.5014/ajot.2017.018887 | 28218595 | American Occupational Therapy Association（© 2017 AOTA。CC等のオープンライセンスではない） | B | RESTRICTED | OL-007（裏づけ）、OL-008（裏づけ） |
| SRC-7671 | 認知症施策推進関係閣僚会議. 認知症施策推進大綱. 令和元年6月18日決定（厚生労働省ホームページ掲載の概要・本文） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OL-007（裏づけ） |
| SRC-7672 | Dong VAQ, Tung IHH, Siu HWY, Fong NK. Studies comparing the efficacy of constraint-induced movement therapy and bimanual training in children with unilateral cerebral palsy: a systematic review. Dev Neurorehabil. 2013;16(2):133-143 | 10.3109/17518423.2012.702136 | 22946588 | 出版社（Taylor & Francis）の標準的な利用条件（CC等のオープンライセンスではない） | B | RESTRICTED | OD-010（裏づけ） |
| SRC-7681 | National Pressure Injury Advisory Panel, European Pressure Ulcer Advisory Panel and Pan Pacific Pressure Injury Alliance. Preventing Pressure Injuries in Seated Individuals. In: Prevention and Treatment of Pressure Ulcers/Injuries: Clinical Practice Guideline. The International Guideline: Fourth Edition. Emily Haesler (Ed.). 2025（座位・シーティング章、国際ガイドライン公式サイトで全文公開） | null | null | © NPIAP/EPUAP/PPPIA（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OW-007 |
| SRC-7682 | European Wound Management Association. Seating and devices for individuals with a spinal cord injury: Information for healthcare providers（All Wales Tissue Viability Nurse Forum / Wounds UK のベストプラクティス文書（2019年）を基に作成された EWMA の公表文書。発行年は資料自体に明記なし） | null | null | 団体の公表文書（CC等のオープンライセンスの表示なし） | B | RESTRICTED | OW-007（裏づけ） |
| SRC-7683 | 厚生労働省社会・援護局障害保健福祉部障害福祉課長. 就労定着支援の実施について（令和3年3月30日 障障発0330第1号通知） | null | null | 政府標準利用規約（厚生労働省の通知） | B | GOV_JP | OI-009（裏づけ） |
| SRC-7684 | 厚生労働省. 第59回作業療法士国家試験問題および正答（令和6年2月18日実施、厚生労働省ホームページで公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OI-009（裏づけ） |
| SRC-7685 | 厚生労働省. 第55回作業療法士国家試験問題および正答（令和2年2月23日実施、厚生労働省ホームページで公表） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | OW-008（裏づけ） |

## §2 カード

```yaml
- id: OP-007
  domain: OP
  subdomain: 作業療法の範囲
  assertion:
    plain_statement_ja: 作業療法の範囲は、法令上の定義だけでは具体像がつかみにくいため、厚生労働省医政局長通知（2010年）では、法第2条第2項の作業療法に含まれる業務として、日常生活活動に関する訓練、家事や外出等の手段的日常生活活動の訓練、作業耐久性の向上や作業手順の習得、就労環境への適応等の職業関連活動の訓練、福祉用具の使用等に関する訓練、退院後の住環境への適応訓練、発達障害や高次脳機能障害等に対するリハビリテーションが挙げられ、作業療法士を積極的に活用することが望まれるとされている。実践の場は、病院等の医療の場にとどまらず、介護、福祉、保健、教育、労働、司法などの領域に広がり、対象も身体、精神、発達、高齢期の障害や環境への不適応により日々の作業に困難が生じている、または生じることが予測される人や集団に及ぶ。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7600
    source: 厚生労働省. 医療スタッフの協働・連携によるチーム医療の推進について（平成22年4月30日 医政発0430第1号 厚生労働省医政局長通知）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-6000（日本作業療法士協会「作業療法の定義」2018：医療・保健・福祉・教育・職業の各領域で行われること、対象は身体・精神・発達・高齢期の障害や環境への不適応により日々の作業に困難が生じている、または予測される人や集団であること）、SRC-7601（日本作業療法士協会「協会案内2024」：同通知の作業療法の範囲の抜粋と、医療・介護・福祉・保健・教育・労働・司法の活躍の場の一覧。協会の定義と同一団体の文書のため、協会側の確認は SRC-6000 と合わせて1点と数えた）、SRC-5900（理学療法士及び作業療法士法第2条第2項・第4項：定義の土台。OU-003 が扱う）
  uncertainty: 出典内の位置：主出典の通知の「作業療法の範囲」の節（法第2条第2項の文言だけでは手工芸を行うこととの誤認が広がっているとし、作業療法に含まれる業務を列挙した部分）。業務の列挙は通知本文で確認し、同じ列挙は協会案内2024（SRC-7601）の抜粋とも一致した。場の広がり（医療・介護・福祉・保健・教育・労働・司法）は協会案内2024の「活躍をしています」の一覧で確認した。本カードは定義そのものを扱う OP-001（協会の定義文）と、法令の定義文を扱う OU-003 と主張を分け、通知による業務範囲の具体化と場・対象の広がりに限った。分割案の3点目だった国家試験の問題と正答は、作業療法の範囲を問う問題の回・午前午後・問題番号の特定と採点除外・正答訂正の公式確認まで至らなかったため点に数えず、本文を読める文書3点（通知、協会の定義、法令）で組んだ。通知の業務列挙の文は写さず、自作の文で記した。
  curriculum:
    kokushi: OT国試R6 専門分野 I 基礎作業療法学 2 作業療法の範囲
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OP-008
  domain: OP
  subdomain: 理論・モデル
  assertion:
    plain_statement_ja: Kawa（川）モデルは、Iwama らが日本の作業療法士とともに作った作業療法の概念モデルで、人の生活を川の流れにたとえて捉える。川を流れる水は、その人の生活の流れ（生命の流れ）を表し、流れが深く滞りなく流れる状態が安寧（ウェルビーイング）に対応する。川の壁と川底は、その人をとりまく物理的・社会的な環境を、川の中の岩は、病気や障害、困難な出来事など流れを妨げる生活上の問題や状況を、流木は、その人の性格や価値観、技能、資源といった個人的な特性や持ち物を表し、流木は流れを助けることも妨げることもある。岩や流木の間のすき間は、水がなお流れ続ける余地であり、作業療法では、このすき間を広げて生活の流れを高めることが介入の考え方になる。このモデルは、西洋の個人主義的な前提とは異なる、集団や環境との調和を重んじる東洋的な世界観を土台に、文化に配慮した作業療法を行うために作られた。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7602
    source: 'Lim KH, Iwama MK. Emerging models: an Asian perspective — the Kawa (River) Model. In: Duncan EAS (ed). Foundations for Practice in Occupational Therapy. 4th ed. Edinburgh: Elsevier Churchill Livingstone; 2006'
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍の章（Elsevier、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7603（Naidoo et al. 2023、PMC 全文：川が生活を、水が安寧と生活の流れを、川壁と川底が環境を、岩が生活上の状況を、流木が資産と負債を表すこと、2006年に Iwama らが提示したモデルであること）、SRC-7604（Ober et al. 2022、スコーピングレビュー全文：文化に配慮した作業療法の枠組みとして用いられ、クライエント中心の質的な情報を得ることや治療関係の構築に役立つとされたこと）
  uncertainty: 出典内の位置：主出典の章のモデルの提示部分（川の比喩の成り立ち、水・岩・川壁と川底・流木・すき間の各要素の意味、調和を中心概念とすること）。各要素の意味は、本文を読める独立した論文2点（SRC-7603 の PMC 全文、SRC-7604 の全文）でも同じ内容であることを確かめた。成書としての原著は Iwama MK『The Kawa Model（副題 Culturally Relevant Occupational Therapy）』（Churchill Livingstone、2006）で、モデルの開発は1990年代に日本の作業療法士との共同作業で進められたとされる。本カードでは成書そのものの本文は読めていないため、主出典は原著者の章（SRC-7602）とした。モデルの図は写していない。効果の主張は含めていない（SRC-7604 はモデルの使い方に関するスコーピングレビューで、臨床効果の検証ではない）。
  curriculum:
    kokushi: OT国試R6 専門分野 I 基礎作業療法学 3 作業療法学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-009
  domain: OE
  subdomain: 作業療法評価の目的
  assertion:
    plain_statement_ja: 作業療法の評価は、対象者が大切にしている作業と、現在の作業遂行の状態を把握し、作業遂行を妨げている問題と、それを支えている要素を特定するために行う。評価では、本人の語りから作業に関する経歴や希望、遂行への満足を聞き取ること（作業プロフィール）と、実際の作業遂行を観察して遂行の質を分析することの2つを組み合わせる。評価で得られた問題の整理が、そのまま目標設定と介入計画の土台になるため、評価は介入の前に置かれる独立した作業ではなく、目標と計画に直結する過程として位置づけられる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7621
    source: 一般社団法人日本作業療法士協会. 作業療法ガイドライン2024年度版. 一般社団法人日本作業療法士協会; 2024
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7622（OTPF-4、米国作業療法士協会 2020。評価は作業プロフィールと作業遂行の分析からなり、評価の結果が介入計画につながる過程として本文で提示）、SRC-6803（Fisher 2009、OTIPM。評価と目標設定の局面で本人の語る強みと作業遂行上の問題を把握し遂行分析を行う枠組み）
  uncertainty: 出典内の位置：協会ガイドライン2024年度版は、第2陣（OT2）の作業で本文全文が読めることを確認済みの文書であり、本カードでは評価の目的と進め方の総論部分を用いた（本パートでの評価目的に絞った逐語の再照合は未了で、未解決事項に残す）。評価が作業プロフィールと作業遂行の分析からなること、評価結果が目標設定・介入計画に接続することは、OTPF-4 本文（Process の章、Evaluation の節。本文全文を本作業で確認、2026-12-07）と OTIPM（SRC-6803、OT2 で本文確認済み）でも同じ内容であることを確かめ、合わせて3点とした。分割案の見込みにあった「出題基準の構成の一覧」は、評価の目的そのものは項目の一覧ではないため点に数えていない。国家試験の問題と正答は、特定の問題番号まで公式公表で照合できなかったため点に数えていない。
  curriculum:
    kokushi: OT国試R6 専門分野 III 作業療法評価学 1 目的
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-010
  domain: OE
  subdomain: 作業療法評価の時期と手順
  assertion:
    plain_statement_ja: 作業療法の評価は、介入の開始時だけでなく、介入の経過の中と終了の時点でも繰り返し行う。開始時の評価では、情報収集と作業プロフィールの把握、実際の作業遂行の観察による遂行分析を経て、問題を解釈し、本人中心の目標を設定する。介入の後は、作業遂行の質と満足度がどう変わったかを再評価で確かめ、目標が達成されなければ評価に戻って問題の捉え直しと計画の修正を行う。このように、評価、介入、再評価は一方向の手順ではなく、再評価の結果で評価に戻る循環として進める。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7622
    source: 'American Occupational Therapy Association. Occupational Therapy Practice Framework: Domain and Process — Fourth Edition. Am J Occup Ther. 2020;74(Suppl 2):7412410010'
    doi: 10.5014/ajot.2020.74S2001
    pmid: null
    pmcid: null
    url: null
    source_license: 米国作業療法士協会（AOTA）の公式文書（© 2020 American Occupational Therapy Association、CC等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6803（Fisher 2009、OTIPM。評価と目標設定、介入、再評価の3局面と、再評価で問題が残れば評価の局面に戻る循環）、SRC-7621（日本作業療法士協会『作業療法ガイドライン2024年度版』。作業療法の過程の総論）
  uncertainty: 出典内の位置：OTPF-4 本文の Process の章（pp. 17-28。過程の概要、Evaluation、Intervention、Outcomes の構成。本文全文を本作業で確認、2026-12-07）。評価・介入・成果の繰り返しと、再評価で評価に戻る循環は、OTIPM（SRC-6803）の3局面の構成でも同じ内容であることを確かめた（OT2 の OP-006 で本文確認済み）。「初期評価・経過の評価・終了時評価」という日本の実践での呼び分けそのものは、3点の本文で逐語が一致する形では確認できなかったため、カードでは過程の循環の記述にとどめ、呼び分けの定義としては書いていない。手順の細部（個々の評価法の実施手順）は書いていない。国家試験の問題と正答は点に数えていない（問題番号の特定と採点除外・正答訂正の公式確認が未了）。
  curriculum:
    kokushi: OT国試R6 専門分野 III 作業療法評価学 2 時期と手順
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-012
  domain: OE
  subdomain: 義肢・装具・支援機器の適合評価
  assertion:
    plain_statement_ja: 支援機器の適合を評価するときは、機器そのものの性能ではなく、本人の身体の状態、行いたい作業と生活の場面、使う環境に照らして、その機器が本人の作業の要求に合っているかを確かめることが出発点になる。車椅子の提供に関する世界保健機関（WHO）のガイドライン（2023年）では、提供は、個別の評価に基づく選択（Select）、評価結果に基づく準備と適合（Fit）、使い方の訓練（Train）、継続して合っているかを確かめる追跡（Follow-up）の4つの段階からなるサービスとして行うものとされ、選択の前提となる個別評価では、身体面、機能面、環境面、生活様式と本人の希望を合わせて把握する。作業療法の評価では、この個別評価の中で、本人がその機器を使って行いたい作業と、実際の使用場面の条件を具体的に確かめることが、適合を判断する視点になる。機器の給付や機種の選定そのものは本カードの範囲ではない。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7620
    source: 'World Health Organization. Wheelchair provision guidelines. Geneva: World Health Organization; 2023'
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: CC BY-NC-SA 3.0 IGO（WHO 刊行物の標準表示）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-5964（補装具費支給判定基準マニュアル。補装具の判定では本人の身体状況と使用目的に照らした適合の確認が求められる枠組み）、SRC-5963（補装具の基準告示。補装具の種目と支給の基準の枠組み。給付の基準そのものは本カードの主張には含めていない）
  uncertainty: 出典内の位置：WHO ガイドライン2023のサービス提供の4段階（Select、Fit、Train、Follow-up）と、Select の前提となる個別評価（身体面・機能面・環境面・生活様式と希望の把握）。4段階と個別評価の構成は、同ガイドライン本文に基づく公表解説でも同じ内容であることを本作業で確認した（2026-12-07）。WHO ガイドラインの ISBN と表紙のライセンス表示の逐語確認は未了で、未解決事項に残す。本カードは車椅子を例に適合評価の視点を述べたもので、義肢・装具一般への当てはめは補装具側の2点（SRC-5964、SRC-5963）の枠組みで補った。個別の機器の適合判定の手順や寸法の基準値は書いていない。補装具の給付・選定の制度そのものは OW-006・OW-008（第3陣の別候補）が扱う範囲であり、本カードでは扱わない。
  curriculum:
    kokushi: OT国試R6 専門分野 III 作業療法評価学 7 義肢、装具、支援機器、自助具等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-013
  domain: OE
  subdomain: 脳卒中後の上肢機能の評価の組み立て
  assertion:
    plain_statement_ja: 脳卒中後の上肢機能の評価は、心身機能の水準の評価と、活動の水準での課題遂行の評価を組み合わせて組み立てる。欧州の根拠に基づく推奨（CAULIN、2021年）では、系統的レビュー、診療ガイドライン、専門家の合意を統合し、臨床と研究の中心となる評価（コアセット）として、心身機能の水準では Fugl-Meyer 上肢評価（FMA-UE）、活動の水準では Action Research Arm Test（ARAT）を挙げている。脳卒中後の運動リハビリテーションの成果指標の合意研究（Delphi 法、2020年）でも、上肢については FMA-UE が心身機能の領域で、ARAT が活動の領域で最も高く位置づけられた。作業療法では、これらの標準化された評価による機能と活動の把握に、本人の生活で必要な作業の実際の遂行の観察を組み合わせ、どの水準に問題があるかを分けて捉えることが、評価の組み立ての考え方になる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7623
    source: 'Prange-Lasonder GB, Alt Murphy M, Lamers I, Hughes AM, Buurke JH, Feys P, Keller T, Klamroth-Marganska V, Tarkka I, Timmermans A, Burridge JH. European evidence-based recommendations for clinical assessment of upper limb in neurorehabilitation (CAULIN): data synthesis from systematic reviews, clinical practice guidelines and expert consensus. J Neuroeng Rehabil. 2021;18:162'
    doi: 10.1186/s12984-021-00951-y
    pmid: '34749752'
    pmcid: PMC8573909
    url: null
    source_license: CC BY 4.0（Journal of NeuroEngineering and Rehabilitation、BioMed Central）
    legal_basis: F
    source_class: OPEN
    corroboration: SRC-7624（Pohl et al. 2020。上肢のコアセットとして Fugl-Meyer 運動評価と ARAT を推奨し、FMA-UE が心身機能、ARAT が活動の領域で最高位）、SRC-4431（脳卒中治療ガイドライン2021〔改訂2025〕。脳卒中後のリハビリテーション評価の国内の枠組み。書籍で本文の逐語照合はできていないため、点の数には含めず参照にとどめる）
  uncertainty: 出典内の位置：主出典の抄録と本文（12の評価法を心身機能と活動の水準に分けて整理し、コアセットとして FMA-UE と ARAT を推奨。妥当性・信頼性・反応性・臨床的有用性の強い根拠があり、少なくとも2つの情報源で推奨されるものをコアセットと定義）。FMA-UE と ARAT の組み合わせは SRC-7624 の本文でも一致した。書誌・DOI・PMID・PMCID は PMC 本文で照合した（2026-12-07）。各評価法の項目文・実施手順・得点の基準値は写していない。本カードは III 大項目8（疾患、障害）の部分被覆であり、疾患ごとの評価の総論ではない。脳卒中の病態・診断・治療そのものは医学カードと脳卒中治療ガイドラインを参照。実際の作業遂行の観察を組み合わせる部分は、作業療法の評価の一般原則（OE-009・OE-010）に基づく自作の接続であり、主出典の推奨そのものではない。
  curriculum:
    kokushi: OT国試R6 専門分野 III 作業療法評価学 8 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-014
  domain: OE
  subdomain: 介護予防・フレイルの評価
  assertion:
    plain_statement_ja: 介護予防の場面で高齢者の生活機能の低下を捉える公的な道具として、基本チェックリストがある。これは高齢者の生活機能を評価し、要介護状態になる危険を予測することを目的に作られた25項目の質問票で、手段的日常生活活動、運動機能、栄養、口腔機能、閉じこもり、認知機能、うつの領域に分けて把握する。結果は領域ごとに見ることができ、低下している領域に合わせて、運動器の機能向上、栄養改善、口腔機能向上などの支援につなげる。作業療法では、このような領域別の把握を、本人の生活行為と参加の状態の評価と組み合わせ、予防の支援の目標を立てる際の出発点として用いる。項目の文そのものは本カードには写さない。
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
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7625（Huang & Lam 2021。フレイル測定のレビューで、基本チェックリスト（Kihon Checklist）が25項目からなり認知・気分・コミュニケーション・移動・バランス・身体・栄養・IADL/ADL・社会性の領域を含む自己報告式の測定として整理されている）
  uncertainty: 出典内の位置：介護予防マニュアル第4版の序章（基本チェックリストは高齢者の生活機能を評価し要介護状態となるリスクを予測することを目的に開発された25項目の質問票であること、領域の内訳は No.1〜5が手段的日常生活活動、No.6〜10が運動機能、No.11・12が栄養、No.13〜15が口腔機能、No.16・17が閉じこもり、No.18〜20が認知機能、No.21〜25がうつであること。マニュアル本文（PDF 全文）で確認、2026-12-07）。25項目と領域構成は SRC-7625 の本文の表でも一致した。基本チェックリストの項目文は写していない。各領域の判定の目安となる該当数（マニュアルの図表に示される基準）は、2点目での一致確認ができていないためカードには書いていない。介護予防の定義と通所型サービスCは OL-003 が扱い、本カードは評価の枠組みに限る。フレイルの身体的側面の判定基準（改訂日本版CHS基準等）は本カードでは扱わない。
  curriculum:
    kokushi: OT国試R6 専門分野 III 作業療法評価学 9 保健、予防
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OE-015
  domain: OE
  subdomain: 姿勢・バランスの観察評価
  assertion:
    plain_statement_ja: 姿勢とバランスの評価は、座位や立位での姿勢の保持と、姿勢を変える課題の遂行を観察して行う評価が中心になる。脳卒中後のバランス障害の測定として広く使われる Berg Balance Scale（BBS）は、機能的な課題の遂行を観察して姿勢バランスを測る尺度で、脳卒中を対象とした系統的レビューでは、内的一貫性と検者間・検者内信頼性が高く、Barthel Index や Fugl-Meyer 評価のバランス部分など他の指標との相関も示され、測定特性の確かな尺度とされた。一方で、床効果と天井効果が報告されているため、BBS だけで判断せず、他のバランスの評価と組み合わせて使うことが勧められる。作業療法では、BBS のような観察評価の結果を、本人が生活行為を行う場面での姿勢の崩れや介助の必要性と結びつけて解釈する。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7626
    source: 'Blum L, Korner-Bitensky N. Usefulness of the Berg Balance Scale in stroke rehabilitation: a systematic review. Phys Ther. 2008;88(5):559-566'
    doi: 10.2522/ptj.20070205
    pmid: '18292215'
    pmcid: null
    url: null
    source_license: 出版社（Oxford University Press、Physical Therapy）の標準的な利用条件（CC等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7627（Miyata 2022。脳卒中患者156人の Rasch 分析で BBS の測定特性を確認し、目標設定と介入計画に使える keyform を提示）、SRC-4431（脳卒中治療ガイドライン2021〔改訂2025〕。脳卒中後のリハビリテーション評価の国内の枠組み。書籍で本文の逐語照合はできていないため参照にとどめる）
  uncertainty: 出典内の位置：主出典の抄録（脳卒中を対象とした21研究の系統的レビュー。内的一貫性 Cronbach α 0.92〜0.98、検者間信頼性 ICC 0.95〜0.98 等の測定特性、Barthel Index・Fugl-Meyer バランス部分等との相関、床効果・天井効果の報告があり他のバランス評価との併用が勧められること）。数値は主出典の抄録で確認した範囲だけを書いた（2026-12-07）。BBS の項目数・満点・項目文は、3点でそろえた確認ができていないためカードには書いていない。SRC-7627 は測定特性の裏づけであり、姿勢・バランスの観察評価一般の総論ではない。本カードは III 大項目3（心身機能、身体構造）のうち姿勢・バランスに限る拡充であり、座位・立位の観察項目の一覧そのものは、成書の本文が確保できていないため書いていない。
  curriculum:
    kokushi: OT国試R6 専門分野 III 作業療法評価学 3 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OB-006
  domain: OB
  subdomain: 慢性疼痛への活動管理
  assertion:
    plain_statement_ja: 慢性疼痛のある人への作業療法では、活動のペース配分（ペーシング）を、本人が学んで使う方略として指導する。ペーシングは、休憩を挟んで活動を調整することだけではなく、活動をあらかじめ計画すること、活動量を一定に保つこと、今の能力を受け入れたうえで活動を少しずつ増やすこと、目標を設定することを含む多面的な方略である。痛みに応じて活動を止めるのではなく、あらかじめ決めた量や時間を目安に活動と休息を組み合わせ、過活動と活動回避の行き来を抑えて、日常生活の活動を段階的に広げていく進め方がその中身になる。慢性疼痛へのペーシングの系統的レビュー（無作為化比較試験7編）では、ペーシングは痛みの強さそのものは下げず、心理的な特性も変えなかったが、疲労による生活への支障と関節のこわばりを和らげ、身体活動量のばらつきを小さくすることが支持された。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7640
    source: 'Guy L, McKinstry C, Bruce C. Effectiveness of pacing as a learned strategy for people with chronic pain: a systematic review. Am J Occup Ther. 2019;73(3):7303205060p1-7303205060p10'
    doi: 10.5014/ajot.2019.028555
    pmid: '31120836'
    pmcid: null
    url: null
    source_license: American Occupational Therapy Association（American Journal of Occupational Therapy、CC等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7641（Antcliff et al. 2018、PMC 全文。ペーシングは活動の計画、活動量の一定化、活動の漸増、目標設定を含む多面的な方略であること）、SRC-7642（Andrews et al. 2012、系統的レビューとメタ解析の抄録。活動の回避と過活動はいずれも不良な経過と結びつくこと）
  uncertainty: 出典内の位置：主出典の抄録（対象は無作為化比較試験7編。ペーシングは痛みの強さを下げず、疲労の支障と関節のこわばり、身体活動量のばらつきには効果が支持された）。ペーシングの構成（計画、一定の活動量、漸増、目標設定）は SRC-7641 の PMC 全文で同じ内容であることを確かめた。書誌・DOI・PMID は PubMed と PMC で照合した（2026-12-07）。本カードは専門分野 IV 大項目2（心身機能、身体構造）の部分被覆であり、慢性疼痛への作業療法のうち活動管理に限る。分割案の主出典候補である慢性疼痛診療ガイドライン（SRC-6713）は書籍で本文が公開されていないため点に数えず、関連参照にとどめた。作業療法士国家試験の問題と正答は、第58回午前31（慢性疼痛）が二次情報では特定できたが、厚生労働省の公式公表での採点除外・正答訂正の確認が未了のため点に数えていない。慢性疼痛の病態・薬物治療は医学カードを参照。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 2 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OB-007
  domain: OB
  subdomain: 脳卒中後の肩の痛みと亜脱臼への対応
  assertion:
    plain_statement_ja: 脳卒中後に腕の機能を失った人では、片麻痺性肩痛は上肢の筋力低下や肩関節の亜脱臼としばしば結びついて起こる。作業療法を含む支援では、肩の痛みの危険を下げるために、腕を注意深く位置づけ、上肢の重さを支えること（車椅子のアームレストの利用を含む）、医療スタッフと家族・介護者が麻痺側の腕を正しく扱い、機械的なストレスや過度な関節の動きを避けること、頭上に腕を吊るタイプのスリングや滑車（プーリー）を使わないことが求められる。上肢を支えるスリング類は、亜脱臼を減らすうえでしばしば効果がなく、腕を内転・内旋・肘屈曲の位置に置くため筋の短縮を招きうるので、慎重に使う。肩へのストラッピング（テーピングによる固定）については、コクランレビューで、痛みの出現を遅らせる根拠はあるが、痛みの強さや上肢機能、拘縮への効果は示されず、スリング等の支持器具が亜脱臼や痛みを防ぐかどうかを結論づける根拠は不十分とされた。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7644
    source: 'Intercollegiate Stroke Working Party. National Clinical Guideline for Stroke for the UK and Ireland. London: Intercollegiate Stroke Working Party; 2023'
    doi: null
    pmid: null
    pmcid: null
    url: https://www.strokeguideline.org
    source_license: ガイドライン（Intercollegiate Stroke Working Party、本文は strokeguideline.org で全文公開）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7643（NICE NG236、推奨1.14 肩の痛みの管理。本人と家族・介護者への痛みの予防に関する情報提供を含む）、SRC-7646（Ada et al. 2005、コクランレビュー、PMC 全文。支持器具の根拠は不十分で、ストラッピングは痛みの出現を遅らせるが強さは下げない）
  uncertainty: 出典内の位置：主出典の第4章 4.23.3（肩の亜脱臼と痛み）の推奨Aと本文（片麻痺性肩痛は脳卒中後の人の30〜65%にみられ、上肢の筋力低下・亜脱臼・可動域制限と結びつくこと、スリングへの注意）。割合の数値（30〜65%）は主出典の本文で確認した範囲に限って書いた。支持器具とストラッピングの効果の範囲は SRC-7646 の PMC 全文（対象4試験・142人）で確かめた。分割案の主出典候補である脳卒中治療ガイドライン2021〔改訂2025〕（SRC-4431）は書籍で本文が公開されていないため点に数えず、関連参照にとどめた。国家試験の問題と正答は、該当問題の公式公表での特定と採点除外・正答訂正の確認が未了のため点に数えていない。脳卒中そのものの病態・治療は医学カードと OB-001 を参照。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OB-008
  domain: OB
  subdomain: 内部障害へのエネルギー保存
  assertion:
    plain_statement_ja: 心・呼吸器疾患などの内部障害のある人への作業療法では、息切れや疲労を抑えて生活行為を行うために、エネルギー保存の考え方を使って活動と環境を工夫する。エネルギー保存の実践は、活動の計画と整理、優先順位づけ、活動分析（活動の手順と負担の分解）、活動と休息のバランス、負担の大きい作業の他人への委任、身体的・環境的な適応（道具や配置の工夫）の組み合わせに整理される。痛みと疲労が、エネルギー保存の方略を使う目安になる症状である。慢性疾患のある人への疲労の自己管理を扱った系統的レビューとメタ解析（38研究）では、エネルギー保存を焦点とするプログラムの結果は研究によりまちまちで、疲労への効果は一貫しなかった。多発性硬化症に限った系統的レビューでは、エネルギー保存の指導が短期的には疲労の影響を軽くし、生活の質の一部の領域を改善する根拠が示されたが、長期の結果を報告した研究はなかった。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7647
    source: 'Omura KM, Folha OADC, Moreira PS, Bittencourt ES, Seabra AD, Cardoso MM. Energy conservation, minimum steps, and adaptations when needed: a scoping review. Hong Kong J Occup Ther. 2022;35(2):125-136'
    doi: 10.1177/15691861221137223
    pmid: '36467518'
    pmcid: PMC9716468
    url: null
    source_license: オープンアクセス誌（SAGE、PMC 収載。CC 表示は本文で確認できなかったため RESTRICTED として扱う）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7648（Kim et al. 2022、PMC 全文。エネルギー保存を含む疲労の自己管理の分類と、結果が一貫しないこと）、SRC-7649（Blikman et al. 2013、抄録。多発性硬化症で短期的な疲労の影響の軽減が示されたこと）
  uncertainty: 出典内の位置：主出典の抄録と本文の結論（対象18編。エネルギー保存の実践は計画と整理、優先順位、活動分析、活動と休息のバランス、作業の委任、身体的・環境的適応に凝縮されること、痛みと疲労がその目安であること）。書誌・DOI・PMID・PMCID は PubMed と PMC で照合した（2026-12-07）。分割案の主出典候補である心血管疾患におけるリハビリテーションに関するガイドラインは書籍であり、エネルギー保存の記載を本文で確かめられなかったため出典に使っていない。疾患別の運動療法そのものは PT の CP 区分と医学カードに任せ、本カードは生活行為の工夫に限る。国家試験の問題と正答は点に数えていない（公式公表での特定・確認が未了）。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ON-009
  domain: 'ON'
  subdomain: 半側空間無視への環境調整と家族指導
  assertion:
    plain_statement_ja: 半側空間無視（視覚性不注意）のある人への作業療法では、まず標準化された評価と行動観察で、移動、更衣、食事、車椅子の使用などの機能的な課題に無視がどう影響しているかを確かめる。介入は、もとにある障害を踏まえながら、関係する機能的な課題そのものに焦点を当てて行い、無視された側へ走査（スキャン）するのを助ける工夫（ページの端に色のついた線やマーカーを引くなど）、音で注意を向ける合図、更衣のような課題の繰り返し、視野を広げるプリズム眼鏡などが例として挙げられる。本人だけでなく家族・介護者も支援の対象であり、認知の問題の程度と影響を理解できるよう教育と支援を行い、家族が治療に参加することや、車椅子の使用場面での空間的な手がかり付けも、作業遂行を高める介入として位置づけられている。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7643
    source: National Institute for Health and Care Excellence. Stroke rehabilitation in adults. NICE guideline NG236. 2023
    doi: null
    pmid: null
    pmcid: null
    url: https://www.nice.org.uk/guidance/ng236/chapter/recommendations
    source_license: NICE（© NICE、ガイドライン本文は NICE のウェブサイトで全文公開）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7644（英国・アイルランド脳卒中ガイドライン2023、第4章。認知の問題について本人と家族・介護者へ情報提供と教育を行うこと、家族・介護者が本人の自立を助ける方法の訓練を含むこと）、SRC-7645（Gillen et al. 2015、AOTA のエビデンスレビュー本文。無視への介入の根拠と、代償的な進め方・方略訓練に共通点があること。AOTA 実践ガイドラインの推奨では家族の治療への参加と空間的手がかり付けが無視への介入に含まれる）
  uncertainty: 出典内の位置：主出典の推奨1.5.2（本人と家族・介護者への教育と支援）、1.5.3（標準化された評価と行動観察による機能的課題への影響の評価）、1.5.4（機能的課題に焦点を当てた介入の例）。いずれも NICE のウェブサイトの本文で確かめた（2026-12-07）。本カードは第2陣で作らなかった ON-007 の復帰分であり、第2陣で不足したガイドライン本文は、本陣では NICE NG236 と英国・アイルランド脳卒中ガイドライン2023 の本文で組めた。生活場面の物品の配置そのもの（無視側への段階的な配置替え等）を直接に述べた本文は、今回確かめた範囲ではガイドラインの推奨文にはなかったため、主張は手がかり付けと機能的課題への介入、家族への教育・参加の範囲に限った。無視の評価法そのものは OE-004（BIT）と ON-001（CBS）が扱う。国家試験の問題と正答は点に数えていない。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ON-010
  domain: 'ON'
  subdomain: 失行への対応
  assertion:
    plain_statement_ja: 脳卒中後の失行のある人への対応では、身ぶり（ジェスチャー）の訓練や方略訓練が用いられる。左半球の脳卒中後の失行については、急性期のリハビリテーションの時期に、特定の身ぶり訓練や代償的な方略訓練を行うことが実践標準（Practice Standard）とされている。作業療法の方略訓練は、日常生活活動そのものを題材に、代償の方略を本人に教えることで活動の遂行を高める進め方で、行動の計画を立てる段階（開始）、計画を実行する段階（実行）、行った結果を確かめる段階（統制）の3つの段階で組み立てられる。脳卒中後の上肢失行への介入の系統的レビューでは、方略訓練単独、または身ぶり訓練と組み合わせた方略訓練が作業遂行の改善に結びついたとする質の低い根拠が示され、別の系統的レビューでも方略訓練と身ぶり訓練の効果は有望とされたにとどまる。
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
    corroboration: SRC-7650（Moinuddin et al. 2022、PMC 全文。方略訓練の3段階と、代償の方略を教える標準化された作業療法プログラムとしての位置づけ）、SRC-7651（Alashram et al. 2022、抄録。方略訓練と身ぶり訓練の効果が有望とされたこと）
  uncertainty: 出典内の位置：主出典の視知覚障害の治療に関する推奨（左半球脳卒中後の失行への特定の身ぶり訓練・方略訓練が実践標準）。推奨文の内容は、主出典の本文を再掲した ASHA のエビデンスマップとカナダ脳卒中ベストプラクティス推奨のエビデンス表でも照合した（2026-12-07）。Cicerone らの推奨が指す失行には、発話に伴う身ぶり・言語面の失行を含む整理があり、肢の失行に限った効果の大きさは主張していない。方略訓練の3段階は SRC-7650 の PMC 全文で確かめた。国家試験の問題と正答は点に数えていない。高次脳機能障害そのものの病態・診断は医学カードを参照。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ON-011
  domain: 'ON'
  subdomain: 遂行機能障害への代償と環境支援
  assertion:
    plain_statement_ja: 遂行機能障害のある人への作業療法では、メタ認知方略訓練が中心になる。外傷性脳損傷後の軽度から中等度の遂行機能障害に対しては、自己監視と自己調整を教えるメタ認知方略訓練が、亜急性期以降の回復段階における実践標準（Practice Standard）とされ、その中には問題解決や目標管理の定式化された進め方と、日常生活の場面や機能的な活動への当てはめが含まれる。目標管理訓練（GMT）については、系統的レビューで、単独では根拠が不十分であり、問題解決療法、本人の目標設定、現在の課題に訓練を当てはめるための外的な手がかりや促し、日常生活の活動を用いた訓練などと組み合わせた包括的なプログラムとして行うときに効果が大きいとされた。外的な手がかりのような環境側の支えは、本人が段取りを保つための代償として、この組み合わせの中で位置づけられる。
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
    corroboration: SRC-7652（Krasny-Pacini et al. 2014、抄録。GMT は他の介入と組み合わせたときに効果が大きく、単独使用を支持する根拠は不十分なこと、外的な手がかりや促しとの組み合わせが有効な介入に含まれること）、SRC-7645（Gillen et al. 2015、AOTA のエビデンスレビュー本文。脳卒中後の遂行機能障害への介入の根拠は限られること）
  uncertainty: 出典内の位置：主出典の遂行機能障害の治療に関する推奨（メタ認知方略訓練が実践標準。問題解決・目標管理の定式化された進め方と日常生活への当てはめを含む）。推奨文の内容は ASHA のエビデンスマップでも照合した（2026-12-07）。主出典の実践標準は主として外傷性脳損傷後の知見に基づくため、脳卒中後にそのまま当てはめる範囲には限界があり、SRC-7645 では脳卒中後の遂行機能への根拠は限られるとされている点を併記した。遂行機能障害への対応の総論は RB-011 に置き、本カードは作業療法の個別対応に限る。日課の構造化そのものを直接に述べた本文は今回確かめた範囲では限られたため、主張は外的な手がかりと目標管理の組み合わせの範囲に寄せた。国家試験の問題と正答は点に数えていない。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OM-010
  domain: OM
  subdomain: うつ病のある人への作業療法
  assertion:
    plain_statement_ja: うつ病のある人への作業療法は、症状そのものではなく、日常生活の機能と活動・参加の回復を対象とする。系統的レビューでは、作業療法の復職（仕事への復帰）を支える介入については、うつ症状の改善を支持する強い根拠がある一方、生活様式に働きかける介入の根拠は限られ、作業療法全体の根拠はまだ限られているとされている。進め方の一つである行動活性化は、本人が意味を見いだせる活動を再び始められるよう、活動の予定を立てて環境との関わり方を変えていく短い心理療法的アプローチで、コクランレビュー（53研究・5,495人）では、通常治療と比べて短期の効果が高いという中程度の確実性の根拠が示されたが、認知行動療法との差はなく、感度分析では通常治療との差が残らなかった。作業療法では、この考え方を、活動の記録と段階づけによる生活行為の再構築に用いる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7660
    source: Christie L, Inman J, Davys D, Cook PA. A systematic review into the effectiveness of occupational therapy for improving function and participation in activities of everyday life in adults with a diagnosis of depression. J Affect Disord. 2021;282:962-973
    doi: 10.1016/j.jad.2020.12.080
    pmid: '33601741'
    pmcid: null
    url: null
    source_license: 出版社（Elsevier）の標準的な利用条件（CC等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7661（Phadsri et al. 2021、うつ病の社会参加への非薬物療法の系統的レビュー。作業に基づく介入と認知行動療法に基づく介入の双方に、肯定的な行動変容と抑うつ症状の軽減による社会参加の促進について強い確実性・低いバイアスリスクのプログラムがあったこと）、SRC-7662（Uphoff et al. 2020、行動活性化のコクランレビュー。53研究・5,495人、通常治療より短期の効果が高い中程度の確実性の根拠と、認知行動療法との差がないこと、感度分析の留保）
  uncertainty: 出典内の位置：主出典の抄録（対象6研究。復職介入への強い根拠、生活様式介入への限られた根拠、全体の根拠は限られるとの結論）。3点の構成は、作業療法の系統的レビュー（SRC-7660）、作業療法の社会参加の系統的レビュー（SRC-7661）、行動活性化のコクランレビュー（SRC-7662）の3点で、いずれも本文（抄録・全文）を読んで確かめた。うつ病診療ガイドライン2025（既存登録 SRC-3629）は書籍で本文を読める形で確保できなかったため、点に数えず本カードの出典にも使っていない。効果の主張は各レビューの範囲に限り、個別化したクライエント中心の作業療法を評価した研究は主出典でも「なかった」とされている点に注意する。うつ病の診断・薬物治療は医学カードを参照する。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-009
  domain: OD
  subdomain: 自閉スペクトラム症のある子どもへの環境調整
  assertion:
    plain_statement_ja: 感覚の特徴のある子どもへの作業療法では、感覚処理の知識を、家庭や学校などの自然な生活の場面と日常の流れ（ルーティン）の中で使うことが基本になる。子ども・青年を対象とする感覚に基づく介入の系統的レビュー（2025年、21研究）では、感覚方略の使い方を介護者に教えること（介護者トレーニング）と、深い圧迫による触覚入力については、機能的な成果を支持する強い根拠があるとされた。一方、感覚面の環境調整（照明や音などの物理的環境の変更）そのものの効果については、根拠が不足しているとされた。そのため、場面と日課の調整は、介護者と共有する感覚方略の一部として位置づけ、環境だけを変える介入の効果を単独で主張しない。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7663
    source: Piller A, McHugh Conlin J, Glennon TJ, Andelin L, Auld-Wright K, Teng K, Tarver T. Systematic review of sensory-based interventions for children and youth (2015–2024). Front Pediatr. 2025;13:1720179
    doi: 10.3389/fped.2025.1720179
    pmid: '41321460'
    pmcid: PMC12658592
    url: null
    source_license: CC BY（© 2025 Piller et al.、Frontiers）
    legal_basis: F
    source_class: OPEN
    corroboration: SRC-6860（Dunn W. 2007、感覚処理の知識を自然な文脈と日常の流れの中で使い、参加を支えるという枠組み。OD-005 の主出典）、SRC-6060（Schaaf et al. 2014、感覚の問題をもつ自閉スペクトラム症の子どもへの感覚統合の原則に基づく作業療法の無作為化比較試験で、個別目標の達成度が高く、セルフケアと社会化での介助量が少なかったこと。OD-001 の主出典）
  uncertainty: 出典内の位置：主出典の抄録（21研究。介護者トレーニングと深圧触覚入力への強い根拠、代替座席は注意を改善しない中程度の根拠、複数の感覚系を対象とする方が単一より有効という中程度の根拠、感覚面の環境調整の効果は根拠不足）。主出典の対象は感覚統合・処理の困難のある子ども・青年全般で、自閉スペクトラム症に限らないため、自閉スペクトラム症そのものへの適用は裏づけ SRC-6060（同症の子どもを対象とした無作為化比較試験）で補った。本カードは介入・環境調整側に限り、感覚処理の評価そのものは OD-005 が扱う。環境調整単独の効果は根拠不足であることを主張文に含めた。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-010
  domain: OD
  subdomain: 脳性麻痺のある子どもへの両手使用の支援
  assertion:
    plain_statement_ja: 脳性麻痺のある子どもへの両手使用の支援では、両手を一緒に使う課題そのものを練習する両手訓練（バイマニュアル訓練）が有効な介入の一つとされている。脳性麻痺の介入の裏づけを整理した系統的レビューの総説（2019年版）では、両手訓練と、目標指向型訓練を用いる家庭プログラムが、有効な関連職種の介入（グリーンライト）に含まれる。片側性脳性麻痺の子どもで両手訓練と拘束誘導性運動療法を比べた研究の系統的レビューでは、両者は麻痺側上肢の両手・片手の能力と全体の機能に同じような改善をもたらし、両手訓練では両手の遂行と本人が決めた生活目標の改善がみられやすいとされた。家庭プログラムは、家族と一緒に決めた目標の課題を家庭で練習する形で、日常生活での両手使用を促す進め方になる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7664
    source: 'Novak I, Morgan C, Fahey M, Finch-Edmondson M, Galea C, Hines A, et al. State of the Evidence Traffic Lights 2019: Systematic Review of Interventions for Preventing and Treating Children with Cerebral Palsy. Curr Neurol Neurosci Rep. 2020;20(2):3'
    doi: 10.1007/s11910-020-1022-z
    pmid: '32086598'
    pmcid: PMC7035308
    url: null
    source_license: CC BY 4.0（© The Author(s) 2020、Springer）
    legal_basis: F
    source_class: OPEN
    corroboration: SRC-6062（Novak et al. 2013、OD-003 の主出典。両手使用訓練と家庭プログラムが実施を支持される介入に含まれること）、SRC-7672（Dong et al. 2013、両手訓練と拘束誘導性運動療法の比較研究7編の系統的レビュー。両手の遂行と本人が決めた目標での改善）
  uncertainty: 出典内の位置：主出典の抄録（有効な関連職種の介入の一覧に両手訓練と家庭プログラムが含まれること）と本文の信号分類。3点の構成は、2019年版の総説（SRC-7664）、2013年版の総説（SRC-6062、OD-003 の出典系）、両手訓練の比較レビュー（SRC-7672）の3点。主出典と SRC-6062 は同じ研究グループの版違いの総説であるため、独立した裏づけとして SRC-7672 を加えた。分割案の主出典候補だった脳性麻痺リハビリテーションガイドラインは、本文を読める形で確保できなかったため点に数えていない。訓練の量や頻度の数値は資料間で条件が異なるため書いていない。脳性麻痺の病態そのものは医学カードを参照する。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 7 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OD-011
  domain: OD
  subdomain: 学校生活における書字・学習活動への支援
  assertion:
    plain_statement_ja: 学校生活における書字への作業療法の支援は、書字そのものの練習を中心に置く。書字介入の系統的レビューでは、書字の練習を含まない介入と、練習の回数が20回に満たない介入は効果がなかったとされ、書字を改善する作業療法には十分な書字練習が要るとされた。教室で行うカリキュラム型の書字プログラム（就学前から小学校低学年を対象とした系統的レビュー、13研究）では、読みやすさ（判読性）に小さめから中程度の改善がみられたが、速さへの効果は結果が分かれ、流暢さへの効果は根拠が不十分だった。学校では、作業療法士は外部専門家として教員への助言等を行う立場で関わり、授業場面の活動への参加を支える。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7665
    source: 'Engel C, Lillie AK, Zurawski S, Travers BG. Curriculum-Based Handwriting Programs: A Systematic Review With Effect Sizes. Am J Occup Ther. 2018;72(3):7203205010p1-7203205010p8'
    doi: 10.5014/ajot.2018.027110
    pmid: '29689170'
    pmcid: PMC5915229
    url: null
    source_license: American Occupational Therapy Association（© 2018 AOTA。CC等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7666（Hoy et al. 2011、書字介入11研究の系統的レビュー。書字練習を含まない介入と20回未満の練習は効果がなく、有効な作業療法には十分な書字練習が要ること）、SRC-6063（文部科学省の手引。学校に作業療法士等の外部専門家を配置し教員に助言等を行う仕組み。OD-004 の主出典）
  uncertainty: 出典内の位置：主出典の抄録（13研究、判読性への小〜中程度の改善、速さは結果が混在、流暢さは根拠不十分）と本文（書字の困難は学校の作業療法への相談の主な理由の一つであること）。3点の構成は、カリキュラム型プログラムのレビュー（SRC-7665）、書字介入のレビュー（SRC-7666）、文部科学省の手引（SRC-6063）の3点。分割案の題材にあった姿勢・道具・課題の調整の個別の進め方は、本文で3点一致を確認できなかったため主張に含めず、練習を中心とする支援の枠組みに限った。学校機能の評価そのものは OE-007、学校における作業療法士の制度上の位置づけは OD-004 が扱う。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 5 背景因子等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OL-007
  domain: OL
  subdomain: 認知症のある人の家族介護者への支援
  assertion:
    plain_statement_ja: 認知症のある人の家族介護者への作業療法の支援は、本人と介護者を一組として自宅で関わる形で行われる。地域で暮らす軽度から中等度の認知症の人とその介護者135組を対象とした無作為化比較試験では、5週間に10回の作業療法（認知面の低下を補う補助具の使い方を本人に練習してもらい、介護者には対処の仕方と見守り方を指導する）により、本人の日常生活の機能が改善し、介護者の負担が減り、その効果は3か月時点でも残った。在宅の認知症の人と介護者を対象とする COPE でも、本人の能力と困難を評価したうえで、家族に住まいの安全対策、課題の単純化、ストレス軽減の方法を指導する関わりで、介護者のウェルビーイングの改善が示されている。国の認知症施策でも、介護者の負担軽減の推進は施策の柱の一つに置かれている。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7667
    source: 'Graff MJL, Vernooij-Dassen MJM, Thijssen M, Dekker J, Hoefnagels WHL, Olde Rikkert MGM. Community based occupational therapy for patients with dementia and their care givers: randomised controlled trial. BMJ. 2006;333(7580):1196'
    doi: 10.1136/bmj.39001.688843.BE
    pmid: '17114212'
    pmcid: PMC1693594
    url: null
    source_license: BMJ Publishing Group（© 2006。CC等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6044（Gitlin et al. 2010、COPE の無作為化比較試験。237組を割付、4か月時点で介護者のウェルビーイングが改善。OL-002 の主出典）、SRC-7670（Stark et al. 2017、住環境の改修の系統的レビューで、認知症の介護の改善に中程度の根拠があること）、SRC-7671（認知症施策推進大綱。医療・ケア・介護サービス・介護者への支援の柱に、認知症の人の介護者の負担軽減の推進が含まれること）
  uncertainty: 出典内の位置：主出典の抄録（135組、5週10回、本人の機能と介護者の力量感（sense of competence）の改善、3か月時点でも有意）。3点の構成は、地域作業療法の無作為化比較試験（SRC-7667）、COPE の無作為化比較試験（SRC-6044）、住環境改修の系統的レビュー（SRC-7670）の3点に、国の施策文書（SRC-7671）を加えた。認知症疾患診療ガイドライン2026（既存登録 SRC-6043）は書籍で、介護者支援の記載を本文で逐語確認できなかったため点に数えず、本カードの出典にも使っていない。いずれの試験も海外で実施されたもので、日本の介護保険の場での実施形態は異なる。認知症そのものの診断・治療は医学カードを、本人の活動への介入は OL-001・OL-002 を参照する。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 5 背景因子等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OL-008
  domain: OL
  subdomain: 高齢者の転倒予防への作業療法の関わり
  assertion:
    plain_statement_ja: 高齢者の転倒予防における作業療法の関わりは、自宅の転倒の危険（段差、散らかり、滑りやすい場所など）を評価し、環境の安全面の調整や行動面の工夫につなげる住環境の介入が中心になる。環境介入のコクランレビュー（2023年、22研究・8,463人）では、自宅の危険を減らす介入は転倒の発生率をおそらく26パーセント減らし（発生率比0.74、中程度の確実性）、転倒のリスクが高い人に対象を絞った場合は38パーセント減った（発生率比0.62、高い確実性）が、リスクで選んでいない人では減少の根拠はなかった。先行するコクランレビューでも、住まいの安全の評価と改修は転倒の発生率と転倒する人の割合を減らし、その効果は作業療法士が行う場合と、重い視覚障害のある人など転倒のリスクが高い人で大きかったとされている。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7668
    source: Clemson L, Stark S, Pighills AC, Fairhall NJ, Lamb SE, Ali J, Sherrington C. Environmental interventions for preventing falls in older people living in the community. Cochrane Database Syst Rev. 2023;2023(3):CD013258
    doi: 10.1002/14651858.CD013258.pub2
    pmid: '36893804'
    pmcid: PMC9998238
    url: null
    source_license: Cochrane Database of Systematic Reviews（© 2023 The Cochrane Collaboration、Wiley。CC等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7669（Gillespie et al. 2012、転倒予防のコクランレビュー。住まいの安全の評価と改修で発生率比0.81・リスク比0.88、作業療法士が行う場合により有効）、SRC-7670（Stark et al. 2017、住環境の改修の系統的レビュー。住環境の改修を含む単独・多要素の介入が転倒の発生率とリスクを減らす強い根拠）
  uncertainty: 出典内の位置：主出典の抄録（22研究・8,463人。自宅の危険低減は12研究・5,293人で発生率比0.74［95パーセント信頼区間0.61〜0.91、中程度の確実性］、高リスクに絞った9研究・1,513人で発生率比0.62［0.56〜0.70、高い確実性］、リスクで選んでいない6研究・3,780人では発生率比1.05で減少の根拠なし）。3点の構成は、環境介入のレビュー（SRC-7668）、転倒予防のレビュー（SRC-7669）、住環境改修のレビュー（SRC-7670）の3点で、いずれも本文（抄録・全文）を読んで確かめた。効果は対象を転倒リスクで選んだ場合に限られることを主張文に含めた。運動による転倒予防そのものは理学療法の DP-009 等が扱い、本カードは住環境と生活行為の行い方の側に限る。退院前訪問指導の制度は OI-007 を参照する。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 8 保健、予防
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OI-009
  domain: OI
  subdomain: 就労定着支援
  assertion:
    plain_statement_ja: 就労定着支援は、障害者総合支援法に基づく障害福祉サービスの一つで、就労移行支援などの就労に向けた支援を受けて、通常の事業所に新たに雇用された障害のある人が対象である。利用できるのは、就労移行支援事業所等が行う就職後の職場定着のための支援の期間（就職後6か月）が過ぎた後からで、支給決定の期間は最大3年とされる。支援の内容は、その事業所での就労の継続を図るために、事業主、障害福祉サービス事業者、医療機関等との連絡調整を行い、就労に伴う環境の変化によって生じた日常生活上・社会生活上の課題の解決に向けて必要な支援を行うことである。就職そのものに向けた訓練や職場探しを行う就労移行支援とは、支援の段階が異なる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6616
    source: 障害者の日常生活及び社会生活を総合的に支援するための法律（平成17年法律第123号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-7683（厚生労働省通知「就労定着支援の実施について」令和3年3月30日：対象は就労移行支援等を利用して通常の事業所に新たに雇用された人で、事業所側の職場定着支援の義務・努力義務期間である6か月を経過した後に利用すること、支給決定期間は最大3年間であること、企業・障害福祉サービス事業者・医療機関等との連絡調整と環境変化により生じた課題解決への支援を行うサービスであること）、SRC-7684（第59回作業療法士国家試験：就労定着支援の対象と期間の理解を前提とする問題。裏づけと3点の1点にだけ使用し、主出典にはしていない）
  uncertainty: 出典内の位置：主出典は同法第5条の就労定着支援の定義（就労に向けた支援を受けて通常の事業所に新たに雇用された障害者につき、就労の継続を図るために必要な事業主・障害福祉サービス事業者・医療機関等との連絡調整その他の便宜を供与すること）。6か月・最大3年の期間は、法の委任を受けた運用を示す SRC-7683 の本文（就労定着支援の趣旨と支給決定の取扱いの部分）で確認し、第59回国家試験の問題の前提とも一致した。国家試験は第59回午後20（実地問題。就労定着支援の利用を勧めることが適切でない場面を問う問題で、正答は就労定着支援ではない選択肢）を使った。厚生労働省公表の採点除外等の対象問題（作業療法士：午前7・午前32、共通：午前52・53・72・87、午後71・79）に午後20は含まれず、正答の訂正の対象でもないことを同省の公表ページで確認した（2026-12-07）。問題文・選択肢の文は写していない。就労移行支援そのものは OI-004、就労支援の制度の横断整理は RB-010 が扱い、本カードは就職後の定着支援の枠組みに限る。作業療法士が医療機関側の一員として連絡調整に関わる場面は制度上想定されるが、職種固有の業務として法令に定められたものではないため、主張文には含めていない。
  curriculum:
    kokushi: OT国試R6 専門分野 V 地域作業療法学 2 評価と支援
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OW-007
  domain: OW
  subdomain: 車椅子のシーティング評価
  assertion:
    plain_statement_ja: 車椅子のシーティング評価では、座位で過ごす人の褥瘡のリスク全体と既にある褥瘡の部位、姿勢・変形・非対称が圧の分布に与える影響、体の大きさ・形と体重の分布、自立度や移動・活動のニーズ、本人の希望とケアの目標を合わせて評価する。その評価に基づいて、座位では圧を再び分散させる性質を持つクッションを用い、背もたれの支持や側方の支持はクッションと組み合わせて全体として姿勢の支持・圧の再分配・ずれ（剪断）の管理が成り立つように選び、座面の幅・奥行き・高さや足台の高さが本人の体格と機能に合っているかを確かめる。体重・体格・機能的能力は時間とともに変わるため、一度適合させて終わりではなく、経過の中で再評価して選び直すことが必要になる。車椅子の提供全体は、本人の個別の評価に基づく選定、適合、訓練、追跡という過程で進めるものであり、シーティング評価はその選定と適合の土台になる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7681
    source: 'National Pressure Injury Advisory Panel, European Pressure Ulcer Advisory Panel and Pan Pacific Pressure Injury Alliance. Preventing Pressure Injuries in Seated Individuals. In: Prevention and Treatment of Pressure Ulcers/Injuries: Clinical Practice Guideline. The International Guideline: Fourth Edition. Emily Haesler (Ed.). 2025'
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: © NPIAP/EPUAP/PPPIA（CC等のオープンライセンスの表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7620（World Health Organization. Wheelchair provision guidelines. 2023：提供は訓練を受けた担当者による個別の評価、適合、訓練、追跡の過程で行われること）、SRC-7682（EWMA の脊髄損傷者のシーティングに関する公表文書：姿勢と圧は切り離せないこと、骨盤・大腿・足・腕・背で接触を広げて圧を分散させる原則、座面の幅・高さ・奥行きと足台の不適合が姿勢と圧に与える影響、クッション選定でみる観点）
  uncertainty: 出典内の位置：主出典の座位章の S1（椅子・車椅子の選定で考慮する要素：褥瘡リスク全体、自立・移動・活動のニーズ、体の大きさ・形・体重分布、姿勢・変形・非対称と圧分布への影響、既存の褥瘡の解剖学的な部位、本人の希望とケアの目標）とその実施上の考慮（個人の寸法に合った機器の選定、背支持はクッションや側方支持と合わせて処方すること、体重・寸法・機能の変化に応じた再評価）、S2（圧再分配の性質を持つ座位支持面の使用。強い推奨、エビデンスの確実性は中等度。根拠となったメタ解析では褥瘡発生の相対リスク0.86［95%信頼区間0.74〜1.01］で有意差には至っていないため、本カードでは効果の大きさは主張していない）。WHO ガイドライン2023の4段階（選定・適合・訓練・追跡）は、WHO の公式公表ページの概要と同ガイドラインの推奨内容で確認した（ガイドライン本体 PDF は取得環境の都合で直接開けなかったため、本体固有の細部は主張に含めていない）。座面と膝裏の間隔などの具体的な数値は、資料間でそろえた確認ができていないため書いていない。褥瘡予防の総論（臥位の体圧分散・体位変換を含む）は OW-002、車椅子の適合調整の PT 側の扱いは AT-003 が担い、本カードは作業療法の観点からのシーティング評価（座位姿勢と圧分布の評価に基づくクッション・支持部の選定）に限る。第2陣で作らなかった OW-005 と同じ題材の復帰であり、今回は評価手順を本文で読めるガイドライン3点がそろったため作成した。褥瘡予防・管理ガイドライン第5版（SRC-5818）は本文を読めないため点に数えていない。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 6 義肢、装具、支援機器、自助具等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OW-008
  domain: OW
  subdomain: 補装具費支給
  assertion:
    plain_statement_ja: 補装具費の支給は、障害者総合支援法に基づく自立支援給付の一つで、市町村が実施する。補装具は、障害のある人の身体機能を補い、または代替し、長期間にわたり継続して使われる用具で、義肢、装具、車いすなどがこれに当たり、種目と、購入・借受け・修理に要する費用の基準は厚生労働大臣が定める基準（告示）で定められる。支給は、障害者または障害児の保護者の申請に基づき、障害の状態からみて補装具の購入・借受け・修理が必要と認められるときに行われ、所得が一定の基準以上である場合は支給されない。費用は、大臣の定める基準により算定した額を基礎に、家計の負担能力に応じて定められる額（基準額の合計の10%が上限）を差し引いて支給される。市町村は、支給に当たって必要があると認めるときは、身体障害者更生相談所その他の定められた機関の意見を聴くことができる。市町村の地域生活支援事業として行われる日常生活用具の給付とは、給付の仕組みが異なる。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6616
    source: 障害者の日常生活及び社会生活を総合的に支援するための法律（平成17年法律第123号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5963（補装具の種目、購入又は修理に要する費用の額の算定等に関する基準、告示第528号の現行版：種目と費用の算定基準が告示で定められること）、SRC-5964（補装具費支給判定基準マニュアル ―支援者のための―：支給の判定の基準が支援者向けの枠組みとして示されていること）、SRC-7685（第55回作業療法士国家試験：補装具が自立支援給付に含まれ、日常生活用具の給付は市町村の地域生活支援事業に含まれるという区別を問う問題。裏づけと3点の1点にだけ使用し、主出典にはしていない）
  uncertainty: 出典内の位置：主出典は同法第5条の補装具の定義（身体機能を補完し、または代替し、長期間にわたり継続して使用されるものとして、義肢、装具、車いすその他の厚生労働大臣が定めるもの）と、第76条（市町村は申請に基づき、障害の状態から購入・借受け・修理が必要と認めるときに補装具費を支給すること、所得による制限、費用の算定と控除の仕組みは基準額の10%を上限とすること、必要があるときは身体障害者更生相談所等の意見を聴くことができること）。国家試験は第55回午後36（補装具と日常生活用具の給付の区分を問う問題、正答は日常生活用具の給付・貸与が地域生活支援事業に含まれるという選択肢）を使った。厚生労働省公表の採点除外等の対象問題（作業療法士：午後35、共通：午前53・78・83・84）に午後36は含まれないことを同省の公表ページで確認した（2026-12-07）。問題文・選択肢の文は写していない。種目ごとの基準額や耐用年数などの数値は告示の改定で変わるため書いていない。日常生活用具給付等事業そのものは OW-006 が扱い、本カードは補装具費支給の流れと、適合の判定に更生相談所等の意見が関わる枠組みに限る。判定基準マニュアル（SRC-5964）の個別の判定基準の内容は本カードの主張には含めていない。
  curriculum:
    kokushi: OT国試R6 専門分野 IV 作業療法治療学 6 義肢、装具、支援機器、自助具等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OU-006
  domain: OU
  subdomain: 職業倫理
  assertion:
    plain_statement_ja: 日本作業療法士協会の倫理綱領（1986年制定）は、作業療法士に、人々の健康を守るために知識と良心を捧げること、知識と技術について常に最高の水準を保つこと、個人の人権を尊重し思想・信条・社会的地位等によって差別しないこと、職務上知り得た個人の秘密を守ること、必要な報告と記録の義務を守ること、他の職種の人々を尊敬し協力しあうこと、後輩の育成と教育水準の高揚に努めること、公共の福祉に寄与すること、不当な報酬を求めないこと、法と人道にそむく行為をしないことを求めている。これを具体化する作業療法士の職業倫理指針（2005年策定、2023年改訂）では、自己研鑽、業務上の最善努力、誠実、人権尊重と差別の禁止、専門職上の責任、実践水準の維持、安全性への配慮と事故防止、守秘義務、記録の整備と保守、職能間の協調、教育、報酬、研究倫理、インフォームド・コンセント、法の遵守、情報の管理といった観点から、日常の行動の指針が示されている。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-7605
    source: 一般社団法人日本作業療法士協会. 倫理綱領・倫理綱領解説・作業療法士の職業倫理指針（職業倫理指針は2023年10月21日理事会で改訂案を承認）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 日本作業療法士協会の公表文書（CC等のオープンライセンスの表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-7606（World Federation of Occupational Therapists『Code of Ethics』2016年改訂：対象者への責任、誠実さと生涯学習、学生の指導、研究における対象者の権利の優先など、職務の課題と責任の枠組みが協会の綱領・指針と重なること）、SRC-5900（理学療法士及び作業療法士法：作業療法士でなくなった後も業務上知り得た秘密を漏らしてはならないとする守秘の法的土台）、SRC-6880（令和6年版出題基準：作業療法管理学の中項目に職業倫理が置かれる構成。本カードの内容が綱領・指針の項目の整理に寄る範囲で、構成の裏づけとして使った）
  uncertainty: 出典内の位置：主出典の冊子の倫理綱領の本文（1986年、第21回総会で承認）、倫理綱領解説、職業倫理指針の各項（第1項から第16項）と、指針が2005年に策定され2023年10月21日の理事会で改訂案が承認された経緯（冊子の「はじめに」）。綱領と指針の項目文は写さず、求められることの内容を自作の文で整理した。利益相反については、指針に独立した項目名としては立てられておらず、報酬や専門職上の責任、情報の管理の項の中で扱われる範囲にとどまるため、主張文でも独立の項目としては書いていない。分割案の3点目だった国家試験の問題と正答は、倫理綱領そのものを問う問題の特定（回・午前午後・問題番号）と採点除外・正答訂正の公式確認まで至らなかったため点に数えず、本文を読める文書（協会の冊子、WFOT の倫理綱領、法令）で組んだ。
  curriculum:
    kokushi: OT国試R6 専門分野 II 作業療法管理学 1 職業倫理
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: OU-007
  domain: OU
  subdomain: 作業療法教育と臨床実習指導の枠組み
  assertion:
    plain_statement_ja: 作業療法士の養成教育は、理学療法士及び作業療法士の学校養成施設指定規則に基づき都道府県知事等の指定を受けた養成施設で行われ、施設の基準や教育内容の枠組みは、厚生労働省の理学療法士作業療法士養成施設ガイドラインに示されている。2018年の指定規則改正では、臨床実習の在り方の見直しが行われ、臨床実習指導者については、厚生労働省が指定する臨床実習指導者講習会を修了した者などが指導にあたる体制が整えられた。日本作業療法士協会は、作業療法士養成教育モデル・コア・カリキュラムを含む作業療法教育ガイドライン（2019年）を示し、養成教育で育てるべき内容の標準を提示している。本カードは教育制度の枠組みに限り、臨床実習そのものの進め方は扱わない。
    condition:
      region: 日本
      対象: 作業療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6885
    source: 厚生労働省. 理学療法士作業療法士養成施設ガイドライン（平成30年10月5日改正、令和2年4月1日適用）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-7607（理学療法士及び作業療法士の学校養成施設指定規則：養成施設の指定の基準そのもの。2018年10月5日に改正され、2020年度入学生から適用された）、SRC-6881（日本作業療法士協会「作業療法教育ガイドライン」2019：養成教育モデル・コア・カリキュラムを含む協会側の教育の標準）、SRC-6880（令和6年版出題基準：作業療法管理学の中項目に教育が置かれる構成）
  uncertainty: 出典内の位置：主出典のガイドラインの制定経緯と、指定規則改正（平成30年10月5日）に伴い定められたこと、臨床実習の在り方の見直しが改正の背景にあったことは、厚生労働省のガイドラインに関するQ&A（令和元年5月29日改訂版）の本文でも確認した（臨床実習指導者講習会が2019年2月から順次開催されていること、講習会の実施主体に制限はないことなど）。臨床実習指導者の具体的な要件（実務経験の年数等）は、指定規則と講習会の開催指針の本文での逐語確認が未了のため、本カードでは年数などの数値は書いていない。分割案の3点目だった国家試験の問題と正答は、教育制度を問う問題の特定と採点除外・正答訂正の公式確認まで至らなかったため点に数えず、本文を読める文書3点（政府のガイドライン、指定規則、協会の教育ガイドライン）で組んだ。専門分野 VI（臨床実習）の実習そのものは、第1陣以来の判断で対象外のままとし、本カードは教育制度の枠組みに限った。
  curriculum:
    kokushi: OT国試R6 専門分野 II 作業療法管理学 3 教育
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## §3 未解決事項

### パートA（OP・OU）

- core_curriculum は全件 null。日本作業療法士協会のモデル・コア・カリキュラム／教育ガイドラインの番号と短い項目名を原典（本文）で確認できたら埋める（第1陣・第2陣からの継続課題）。OU-007 では協会の教育ガイドライン（SRC-6881）そのものを裏づけに使ったが、カード単位の番号・項目名の対応づけまでは行っていない。
- 国家試験の問題と正答は本パートでは1件も使っていない。分割案で3点目に予定されていた各候補について、該当問題の回・午前午後・問題番号の特定と、厚生労働省公表の採点除外・正答訂正の確認ができれば、裏づけとして追加できる（第58回午後26の守秘義務の問題など、二次資料で所在の見当がついたものはあるが、公式の正答表と採点除外一覧での照合が未了のため点に数えなかった）。
- OP-008 の主出典（SRC-7602）は原著者の章の公開 PDF で本文を確認した。成書 Iwama MK『The Kawa Model: Culturally Relevant Occupational Therapy』（2006）の本文そのものの確認ができれば、主出典を成書へ差し替えるかは登録側の判断に委ねる。
- OU-007 の臨床実習指導者の具体的な要件（実務経験年数、講習会の時間数等）は、指定規則と臨床実習指導者講習会の開催指針の本文での逐語確認が未了のため書いていない。本文が確保できれば数値を追加できる。
- OU-006 の利益相反は、協会の職業倫理指針に独立項目としては立てられていないことを確認した範囲で書いた。協会が利益相反を独立に扱う文書（利益相反の指針等）を別に公表しているかは未確認で、確認できれば uncertainty への追記が要る。
- SRC-7604（Ober et al. 2022）の CC ライセンス表示は確認できなかったため、無料公開でも RESTRICTED とした。登録側で表示が確認できれば OPEN への変更を検討できる。

### パートB（OE）

- 国家試験の問題と正答：本パートの全候補について、該当する問題の回・午前午後・問題番号の特定と、厚生労働省公表での採点除外・正答訂正の確認ができなかった。そのため国試はどのカードでも3点の1点に数えていない。公式の試験問題・正答表（厚生労働省）で特定できれば、各カードの裏づけに追加できる。
- OE-009：主出典の協会『作業療法ガイドライン2024年度版』は第2陣で本文全文が読めることを確認済みの文書だが、本パートでは評価の目的に絞った記載の逐語の再照合が未了である。取り込み前に、評価の目的を述べた箇所の頁と文面の照合が要る。同ガイドラインは出典マスター（sources.yaml）に既存登録がなかったため新規 SRC-7621 として割り当てた。登録側で既存の別登録と重なる場合は付け替えが要る。
- OE-012：WHO『Wheelchair provision guidelines』（2023）の ISBN と表紙のライセンス表示（CC BY-NC-SA 3.0 IGO）の逐語確認が未了である。取り込み前に WHO の刊行物ページ（IRIS）で書誌を照合すること。
- OE-013・OE-015：脳卒中治療ガイドライン2021〔改訂2025〕（SRC-4431）は書籍で本文が公開されておらず、本パートでは点に数えず参照にとどめた。本文が確認できれば裏づけとして格上げできる。
- OE-015：BBS の項目数・満点は3点でそろえた確認ができていないため書いていない。原著（Berg et al.）の本文で確認できれば追記できる。
- core_curriculum は全件 null。日本作業療法士協会のモデル・コア・カリキュラム／教育ガイドラインの番号と項目名を原典で確認できたら埋める（第1陣からの継続課題）。
- kokushi の対応は分割案（BATCH3_PROPOSAL_20261207.md）の対応大項目と SRC-6880 の区分名に基づく。令和6年版出題基準の原典での個別照合は取り込み前に要る。

### パートC（OB・ON）

- 国家試験の問題と正答の公式確認が未了である。第58回午前31（慢性疼痛）は二次情報サイトで問題と正答を特定できたが、厚生労働省の公式ページでの問題・正答の公表内容と、採点除外・正答の訂正の有無の照合は本作業では完了しなかった。他の5候補についても該当問題の特定は行っていない。公式確認ができれば、各カードの裏づけに1点として追加できる。
- core_curriculum は全件 null である。日本作業療法士協会の作業療法士養成教育モデル・コア・カリキュラムと作業療法教育ガイドラインの番号・項目名を原典で確認できていない（第1陣・第2陣からの継続課題）。
- SRC-7647（Omura et al. 2022）のライセンスは、PMC 収載のオープンアクセス誌であることは確認したが、CC の種別の表示を本文で特定できなかったため RESTRICTED として扱った。登録側でライセンス表示を確認できれば OPEN への付け替え候補である。
- SRC-7645（Gillen et al. 2015）と SRC-7649（Blikman et al. 2013）の PMID は、本作業で照合できなかったため null とした（DOI は照合済み）。
- ON-009 で、生活場面の物品の配置そのもの（無視側への段階的な配置替え等）を直接に述べたガイドライン本文は確認できなかった。配置の工夫を主張に含める場合は、本文を読める追加資料が必要である。
- OB-006 は IV 2（心身機能、身体構造）の部分被覆にとどまる（分割案の見立てどおり）。心身機能への介入全体を覆うには個別の題材の追加が要る。

### パートD（OM・OD・OL）

- うつ病診療ガイドライン2025（SRC-3629、既存登録）と認知症疾患診療ガイドライン2026（SRC-6043、既存登録）は書籍で本文を読めなかったため、OM-010・OL-007 では点に数えず出典にも使っていない。書籍本文を照合できれば、両カードの裏づけに加えるかどうかは登録側の判断とする。
- 脳性麻痺リハビリテーションガイドラインは本文を読める形で確保できず、OD-010 では点に数えていない。版と本文が確保できれば裏づけへの追加を検討する。
- OD-009 の主出典（SRC-7663）の対象は感覚統合・処理の困難のある子ども・青年全般であり、自閉スペクトラム症に限定した環境調整の系統的レビューは見つからなかった。自閉スペクトラム症への適用は SRC-6060 で補ったが、環境調整単独の効果の根拠不足は今後の更新で見直す。
- OD-011 の題材のうち姿勢・道具の調整の個別の進め方は、本文で3点一致を確認できず主張から外した。成書等の本文が確保できれば追加を検討する。
- core_curriculum は6件とも null。協会の教育ガイドライン・モデル・コア・カリキュラムの番号と項目名を原典で確認できれば記入する（第1陣以来の継続課題）。
- 国家試験の問題と正答は本パートの6件では使用していない。使う場合は、回・午前午後・問題番号の特定と、厚生労働省の公表での採点除外・正答の訂正の確認が前提になる。

### パートE（OI・OW）

- core_curriculum は3件とも null。日本作業療法士協会の作業療法士養成教育モデル・コア・カリキュラム／教育ガイドラインの番号と項目名を原典で確認できなかったためで、第1陣・第2陣からの継続課題として登録側の判断に委ねる。
- OW-007 の WHO ガイドライン2023（SRC-7620）は、WHO 公式公表ページの概要と同ガイドラインの推奨内容（4段階の枠組み）で確認したが、本体 PDF は今回の取得環境では直接開けなかった（iris.who.int がアクセスを拒否）。本体の頁単位の照合は登録側の環境で補うことが望ましい。
- OI-009 で使った第59回午後20は実地問題であり、厚生労働省の採点除外等の公表は一般問題の番号体系で示される。午後20が対象に含まれないことは公表の一覧で確認したが、実地問題と公表番号の対応づけは登録側でも再確認されたい。
- SRC-6616（障害者総合支援法）は出典マスター内に同一法令の別登録（SRC-6902）が存在する。本パートでは OI・OW の既存カードとの整合から SRC-6616 を使ったが、重複登録の整理は登録側の判断事項とする。
- OI-008・OI-010 は欠番とする。次陣で成書の本文が確保できた場合に限り復帰候補とする。

## §4 作らなかった候補

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| OP-009 職業領域の作業療法 | 確かめた資料：厚生労働省「事業場における治療と仕事の両立支援のためのガイドライン」（令和6年3月版）と、その後身の治療と就業の両立支援指針（令和8年厚生労働省告示第28号）の本文では、事業場側の産業保健スタッフは産業医等・保健師・看護師等、医療機関側の関係者は主治医等や医療ソーシャルワーカー等が中心に置かれ、作業療法士の役割が本文で明記される形にはなっていなかった。日本作業療法士協会側は、就労支援の取組紹介ページと、療養・就労両立支援指導料の相談支援加算への作業療法士の職名追記を要望している段階であることを示す2025年度重点活動項目の解説は読めたが、職業領域における作業療法の位置づけを本文で述べた協会の公式文書（事例集を含む）は確保できなかった。国家試験の問題と正答についても、職業領域を問う問題の回・午前午後・問題番号の特定と採点除外・正答訂正の確認まで至らなかった。したがって公的資料1点＋協会文書1点＋国試1点の見込みは実質0〜1点にとどまり、作らなかった。両立支援の枠組みそのものは、作業療法士固有の役割を裏づけられないため本候補の主張には使えない。 |
| OU-008 地域作業療法の安全管理 | 確かめた資料：介護保険の訪問リハビリテーションの運営基準では、事故発生時の市町村・家族等への連絡と記録、感染症の予防とまん延防止の委員会・指針・研修、業務継続計画などが定められるとされるが、本パートでは省令（指定居宅サービス等の事業の人員、設備及び運営に関する基準）と解釈通知の本文そのものを読んで条文で確かめるまでには至らず、確認できたのは研修制度を整理した二次解説のみで、点に数えられない。医療法に基づく医療安全の枠組み（RB-009、SRC-5816・SRC-5865）は病院等の施設内の体制を定めるもので、訪問場面の安全管理そのものを述べた資料ではない。日本作業療法士協会の地域作業療法に関する文書で、訪問場面のリスク把握・事故や感染への対応・緊急時の連絡体制を本文で述べたものも確保できなかった。したがって分割案の3点（公的資料、医療法の枠組み、協会文書）はいずれも訪問場面の安全管理の本文として組めず、作らなかった。省令・解釈通知の本文と、協会の地域・訪問作業療法の安全管理文書の本文が確保できれば起票できる。 |
| OU-009 作業療法部門の業務の自己評価 | 確かめた資料：日本作業療法士協会『作業療法ガイドライン2024年度版』は、第2陣で部門自己評価表を含む本文全文が読めることが確認済みとされるが、本パートの作業では、同ガイドラインの発行のお知らせと、自己評価に関する別文書（精神科作業療法機能の自己評価票、2025年度。構造・過程・結果の3次元で部門の実践状況を自己評価する枠組み）まではウェブで確認できたものの、2024年度版ガイドライン本文の自己評価表の構造と項目を自分の目で本文で再確認することはできなかった。精神科の自己評価票は領域を精神科に限る別文書であり、本候補の主出典（部門全般の自己評価）にはならない。出題基準（SRC-6880）は職場管理の構成を示すにとどまり、自己評価の進め方そのものの裏づけにはならない。国家試験の問題と正答も、部門の自己評価を問う問題の特定まで至らなかった。したがって協会ガイドライン1点＋出題基準1点＋国試1点の見込みは組めず、作らなかった。2024年度版ガイドライン本文で自己評価表を直接確認できれば起票できる。部門運営の実務の数値基準には、分割案と本パートの指示どおり踏み込んでいない。 |
| OE-008 作業遂行の課題分析（条件付き） | 条件を満たさなかったため作らない。確かめた資料：OTPF-4（SRC-7622）の本文全文は本作業で読めた（Process の章に Evaluation の節があり、Table 11「Occupation and Activity Demands」で課題の要求の構成が示されることまで確認）。しかし分割案と本パートの指示が課した条件は「OTPF-4 本文＋成書1点の本文（版と頁を書けるもの）の確保」であり、Thomas『Occupational and Activity Analysis』第3版（2023）等の成書は、書誌と目次レベルの確認にとどまり本文を読めなかった（第2陣 OE-006 の §4 の記録と同じ不足が解消していない）。国家試験の問題と正答についても、課題分析を問う問題の回・午前午後・問題番号の特定と、採点除外・正答訂正の公式確認ができなかった。したがって条件付き候補の起票条件を満たさず、作らない。番号 OE-008 は欠番とする。成書1点の本文（版と頁）と国試問題の特定がそろえば次陣で起票できる。 |
| OE-011 基本動作の評価 | 3点が組めなかったため作らない。確かめた資料：分割案の見込みは「編者の異なる評価学の成書2点＋国家試験の問題と正答1点」だが、作業療法評価学の成書はいずれも本文を読める形で確保できなかった（書誌・目次レベルの確認のみで、CLAUDE.md §4 により点に数えられない）。本文を読めた公的・論文資料は、Barthel Index 等の活動水準の尺度に関するもの（LF-001・RM-005 が既に扱う範囲）で、寝返り・起き上がり・座位・立ち上がり・移乗という基本動作そのものの観察評価（自立度と介助量、できない理由の切り分け）を OT の観点（生活行為への接続）で述べた本文は特定できなかった。国家試験の問題と正答も、基本動作の評価を問う問題の特定と公式確認が未了である。成書2点の本文が確保できれば起票できる。番号 OE-011 は欠番とする。 |
| OM-009 精神科の集団作業療法の枠組み（条件付き） | 分割案の条件どおり、成書の本文（版と頁を書けるもの）が確保できた場合に限って作る候補である。確かめた資料は次のとおり。(1) 作業療法士国家試験 第57回午後42（集団作業療法）は、分割案で採点除外等の対象（午前28、午後2・25・68・99）に含まれないことが確認済みで、国試1点の見込みは維持できる。(2) 日本作業療法士協会『作業療法ガイドライン2024年度版』は第2陣で本文全文を読めたが、集団の記述は介入計画上の注意と部門自己評価表の項目にとどまり、開放集団・閉鎖集団の区別や集団の組み立ての枠組みは書かれていなかった（OT2 §4 の OM-005 の記録どおり）。(3) 今回あらためてウェブで本文を読める資料を探したが、開放集団・閉鎖集団の区別や凝集性の違いを本文で述べる資料は、国家試験の解説サイト等の二次情報しか見つからず、CLAUDE.md §4 により点に数えられない。精神科作業療法の成書（協会監修の教科書類）は、版と頁を書ける形で本文を確保できなかった。したがって3点が組めず、条件を満たさないため作らなかった。番号 OM-009 は欠番とする。 |
| OI-008 基本動作の訓練（対応する大項目：専門分野 IV 作業療法治療学 3 基本動作） | 分割案の設計は「作業療法治療学の成書2点＋国家試験の問題と正答1点」で、成書の本文（版と頁を書けるもの）が確保できることが前提だった。今回、編者の異なる治療学の成書2点について、本文を読める形での確保はできなかった（書籍で公開本文なし）。本文で確認できた国家試験の問題は、第57回午後3（ベッドから車椅子への移乗場面の初回「評価」における配置を問う問題）であり、これは OE-011（評価側）に対応する題材で、訓練の進め方（介助量の段階づけ、生活場面への般化）を問うものではないため、本候補の裏づけにはならない。したがって3点は1点も本文で数えられず、依頼の条件（成書の本文が確保できない場合は無理に作らない）に従い作らなかった。番号 OI-008 は本陣では欠番とする。成書2点の本文と、訓練側を問う国家試験の問題（回・午前午後・問題番号、採点除外・正答訂正の確認）がそろえば起票できる。PT 側の基本動作の支援は LF-003 が扱う。 |
| OI-010 調理・買い物等の IADL の練習（対応する大項目：専門分野 IV 作業療法治療学 4 活動、参加） | 分割案の設計は「公的資料1点＋成書1点＋国家試験の問題と正答1点」。公的資料側では、IADL 改善プログラムに関する老人保健健康増進等事業の実践マニュアルの存在は確認できたが、調理・買い物という実際の生活課題を用いた練習の進め方と、段取り・安全面の工夫の指導を本文で確かめるには至らなかった。成書1点は本文を読める形で確保できなかった。本文で確認できた IADL に関する系統的レビュー（地域在住高齢者への作業・活動に基づく介入のレビュー等）は、介入の効果と種類の総論であり、調理・買い物の練習手順そのものを定める資料ではないため、設計の組み替え（レビューを主軸にする）も行わなかった。国家試験についても、確認できたのは IADL の評価尺度を問う問題が中心で、調理・買い物の練習そのものを問う問題の特定と採点除外・正答訂正の確認まで至らなかった。以上により3点が組めないため作らなかった。番号 OI-010 は本陣では欠番とする。調理・買い物を実際の課題として用いる練習の進め方を本文で読める公的資料・成書がそろえば起票できる。IADL の評価尺度は OI-001・OI-002、服薬管理・金銭管理の支援は OI-006 が扱う。 |

なお、パートCの対象候補6件（OB-006、OB-007、OB-008、ON-009、ON-010、ON-011）はすべて作成した。

## §5 納品前検証の記録（作成時）

### パートA（OP・OU）

- 3点確認の数え方：`cleanroom-facts/CLAUDE.md` §4（2026-12-06 三原の決定）を原文で読んでから着手した。本文を読めない資料は点に数えない、目次・章立て・シラバスは数えない、同じ団体の文書は合わせて1点、国試の問題と正答は裏づけと1点までで主出典にしない、数値は3点で一致したときだけ書く、効果の主張は臨床研究か公的な評価を出典にする場合だけ、という条件を適用した。本パートの4件はいずれも効果の主張を含まない。
- 出典の重複確認：新規8件（SRC-7600〜7607）について、`data/sources/sources.yaml` 全体を題名・DOI・PMID で検索し、既存登録と重複しないことを確認した。再利用は SRC-5900（理学療法士及び作業療法士法）、SRC-6000（協会の作業療法の定義）、SRC-6880（出題基準）、SRC-6881（協会の作業療法教育ガイドライン）、SRC-6885（養成施設ガイドライン）の5件で、いずれもマスターに登録済みのものをそのまま使った。日本作業療法士協会『作業療法ガイドライン2024年度版』はマスターに登録がなく、本パートでは本文を直接確認できなかったため出典に使っていない（OU-009 の不作理由）。
- 書誌の原典確認：SRC-7603 は PMC 全文で書誌・DOI（10.1155/2023/2768898）・PMID（36711189）・PMCID（PMC9851780）と CC BY の表示を確認した。SRC-7604 は出版元（ScholarWorks@WMU）の論文ページで書誌と DOI（10.15453/2168-6408.1952）を確認した（PMID は PubMed 未収載のため null）。SRC-7600 は、協会案内2024（SRC-7601）に抜粋された通知文（平成22年4月30日、医政局長通知、チーム医療の推進）と本文の業務列挙が一致することで確認した。SRC-7605 は協会の公表 PDF の本文で、倫理綱領の制定年（1986年）、職業倫理指針の策定（2005年）と2023年10月21日の理事会での改訂承認、指針の全16項の見出しを確認した。SRC-7606 は WFOT の倫理綱領（2016年理事会改訂版）の公表 PDF の本文で、職務の課題と対象者・他職種・社会への責任の構成を確認した。
- 版の確認：倫理綱領は1986年制定のものが現行で、職業倫理指針は2023年改訂が現行であることを冊子の「はじめに」で確認した。養成施設ガイドラインと指定規則は2018年（平成30年）改正・2020年度入学生適用の現行の枠組みであることを Q&A 文書で確認した。両立支援については、ガイドライン（令和6年3月版）の後身として令和8年に告示の指針が出ていることを確認したが、OP-009 の不作判断は両版とも作業療法士の役割の明記がないことによる。
- 数値の扱い：本パートで書いた数値は、制定・改訂の年と指針の項数（16項）など、主出典の本文で直接確認したものだけである。臨床実習指導者の要件の年数など、本文の逐語確認が未了の数値は書いていない。
- 形式の点検：カードは OT2 の §2 の見本と完全に同じ項目構成（id、domain、subdomain、assertion の対象の形、provenance、uncertainty、curriculum、publication_info）とし、PMID・DOI は文字列または null、created は '2026-12-07'、status は draft、verifier・verified_at は null とした。kokushi は分割案の対応大項目と一致させた（OP-007 は I 2 作業療法の範囲、OP-008 は I 3 作業療法学の基礎、OU-006 は II 1 職業倫理、OU-007 は II 3 教育）。綱領・指針の項目文は写さず、自作の文で整理した。YAML のプレーンな値に「 #」を含む表記がないことを確認した。

### パートB（OE）

- 出典の重複照合：`sources.yaml` 全体を DOI・PMID・PMCID・題名キーワードで検索した（2026-12-07）。再利用6件（SRC-4431、SRC-5834、SRC-5963、SRC-5964、SRC-6803、SRC-6880）は既存登録の書誌・ライセンス区分をそのまま用いた。新規8件（SRC-7620〜7627）は、DOI・PMID・PMCID のいずれでも既存登録と重ならないことを確認した。SRC-7628〜7639 は未使用。
- 本文確認の範囲：OTPF-4 は本文全文（目次・Process の章・Table 11 の構成を含む）を本作業で読んだ。介護予防マニュアル第4版は本文 PDF（序章の基本チェックリストの定義と領域の内訳）を読んだ。CAULIN（SRC-7623）と Pohl et al.（SRC-7624）は PMC 本文・抄録で、コアセット（FMA-UE と ARAT）と水準の対応を確認した。Huang & Lam（SRC-7625）は PMC 本文で基本チェックリストの25項目・領域構成とライセンス表示（CC BY-NC-ND 4.0）を確認した。Blum & Korner-Bitensky（SRC-7626）は PubMed 抄録で測定特性の数値と床・天井効果を確認した。Miyata（SRC-7627）は PMC 抄録で Rasch 分析の結果と CC BY-NC 4.0 の表示を確認した。WHO 車椅子提供ガイドライン2023は、4段階（Select・Fit・Train・Follow-up）と個別評価の構成を、ガイドライン本文に基づく公表解説で確認した（ガイドライン本体 PDF の逐語照合は未了として未解決事項に残した）。
- 書誌照合：SRC-7623 は DOI 10.1186/s12984-021-00951-y、PMID 34749752、PMCID PMC8573909 を PMC で照合。SRC-7624 は DOI 10.3389/fneur.2020.00875、PMID 33013624、PMCID PMC7496361 を検索結果の PMC 記録で照合。SRC-7626 は DOI 10.2522/ptj.20070205、PMID 18292215 を PubMed で照合。SRC-7627 は DOI 10.2340/jrm.v54.4443、PMID 36484715、PMCID PMC9774015 を PMC で照合。SRC-7622 は DOI 10.5014/ajot.2020.74S2001 を Crossref 由来の刊行記録で照合し、PMID は確実な照合ができなかったため null とした。PMID は全件文字列で書いた。
- ライセンス区分：CC BY は F・OPEN（SRC-7623、SRC-7624）、CC BY-NC・CC BY-NC-SA・CC BY-NC-ND と学会・協会文書と書籍は B・RESTRICTED、告示は C・GOV_JP、厚生労働省のマニュアル・通知類は B・GOV_JP とした（指示の区分どおり）。
- 数値の扱い：OE-014 の「25項目」と領域の内訳はマニュアル本文と SRC-7625 の2点で一致したため書いた。OE-015 の信頼性係数は主出典の抄録の範囲だけを書いた。3点で一致しない数値（基本チェックリストの領域別の判定目安、BBS の項目数・満点）は書いていない。
- 項目文の非転載：基本チェックリスト、BBS、FMA-UE、ARAT のいずれも項目文・実施手順は写さず、構成と枠組みだけを自作の文で記した。
- 形式照合：カード6件はいずれも OT2 の §2 の見本と同じ項目構成（id、domain、subdomain、assertion、provenance、uncertainty、curriculum、publication_info）で、domain は全件 OE、created は '2026-12-07'、status は draft、verifier・verified_at・superseded_by は null、core_curriculum は null とした。
- OE-012 の範囲：主張は適合評価の視点に限り、機器の給付・選定そのものは書いていない。OE-011 を作らなかったため、基本動作の評価は本パートでは未被覆のまま残る。

### パートC（OB・ON）

- 出典の重複照合：新規出典13件の DOI・PMID を `cleanroom-facts/data/sources/sources.yaml` 全体と照合し、重複はなかった。再利用の SRC-6023、SRC-6713、SRC-4431 は同ファイルで実在と書誌を確認した。新規番号は指定範囲 SRC-7640〜7659 のうち SRC-7640〜7652 を使用し、SRC-7653〜7659 は未使用である。
- 本文確認の内訳：PMC 全文で読んだものは SRC-7641、SRC-7646、SRC-7647、SRC-7648、SRC-7650。ウェブサイトのガイドライン本文で読んだものは SRC-7643（推奨1.5.2〜1.5.4、1.14）と SRC-7644（第4章 4.23.3 ほか）。成書系の本文 PDF で読んだものは SRC-7645。抄録で内容を確認したものは SRC-7640、SRC-7642、SRC-7649、SRC-7651、SRC-7652 で、いずれも主張は抄録で確かめられる範囲に限った。SRC-6023 の推奨文は、本文を再掲した ASHA エビデンスマップとカナダ脳卒中ベストプラクティス推奨のエビデンス表で照合した。
- 効果の主張は系統的レビュー等の範囲に限った。OB-006 では「痛みの強さは下げない」ことを含め主出典のレビューの結論どおりに書き、OB-008 ではエネルギー保存の効果が一貫しないことを明記し、ON-010 では根拠の質が低いことを明記した。
- 数値は3点確認の考え方に沿い、本文で確認できたものだけを書いた（OB-007 の片麻痺性肩痛 30〜65% は主出典の本文、OB-006 の対象7編・OB-008 の対象38編と18編は各出典の抄録・本文）。評価尺度・検査の項目文は写していない。
- 形式は OT2 の §2 のカードと同一にした（id、domain、subdomain、assertion、provenance、uncertainty、curriculum、publication_info の構成、PMID は文字列、created は '2026-12-07'、status は draft）。YAML としての妥当性は組み立て後にパースして点検する。

### パートD（OM・OD・OL）

- 3点確認の数え方：CLAUDE.md §4（2026-12-06 三原の決定）を原文で読み、本文を読める独立した資料3点で同じ内容を確認できた候補だけを作った。本文を読めない資料（うつ病診療ガイドライン2025、認知症疾患診療ガイドライン2026、脳性麻痺リハビリテーションガイドライン、精神科作業療法の成書）は点に数えていない。目次・ウェブ解説・辞典は点に数えていない。OM-009 は成書の本文が確保できず条件を満たさないため作らなかった。
- 出典の重複確認：新規12件すべての DOI・PMID を `data/sources/sources.yaml` 全体で検索し、既存登録との重複はなかった。再利用5件（SRC-6060、SRC-6860、SRC-6062、SRC-6063、SRC-6044）は既存登録の番号・書誌をそのまま使った。OD-003 の出典系は `data/facts/OD.yaml` で確認し、SRC-6062（Novak et al. 2013）を OD-010 の裏づけに再利用した。
- 書誌の原典確認：論文は PubMed・PMC の本文で書誌・DOI・PMID・PMCID を照合した（2026-12-07）。SRC-7664 は PMC 本文（PMC7035308）で CC BY 4.0 の表示と抄録の介入一覧を、SRC-7663 は PMC（PMC12658592）で CC BY の表示と抄録の根拠の強さを、SRC-7661 は PMC（PMC8102128）で CC BY の表示を、それぞれ確認した。SRC-7671 は厚生労働省ホームページ掲載の認知症施策推進大綱の概要・本文で、介護者の負担軽減の推進が施策の柱に含まれることを確認した。
- ライセンスの判定：CC BY は F・OPEN（SRC-7661、SRC-7663、SRC-7664）、学会・出版社の文書と論文は B・RESTRICTED、政府資料は B・GOV_JP とした。再利用出典の legal_basis・source_class は出典マスターの登録値をそのまま用いた。
- 数値の扱い：主張文に書いた数値は主出典の本文で確認したものだけである（OM-010 の53研究・5,495人、OL-007 の135組・5週10回、OL-008 の22研究・8,463人と発生率比0.74・0.62）。効果の主張は系統的レビュー・無作為化比較試験の範囲に限り、確実性の留保（感度分析、対象を絞った場合に限る効果、環境調整単独の根拠不足）を主張文に含めた。
- 形式の点検：カードの項目構成・並びは OT2 §2 の見本と完全に同じにした（assertion は対象の形、provenance の各欄、publication_info は created '2026-12-07'・verifier null・verified_at null・status draft・superseded_by null）。PMID は文字列で書いた。評価尺度の項目文は写していない。文はすべて自作し、出典の文・表・図は写していない。

### パートE（OI・OW）

- 3点確認の数え方：`cleanroom-facts/CLAUDE.md` §4（2026-12-06 三原の決定）を原文で読み、本文を読めない資料は点に数えない、同じ団体の教科書は合わせて1点、国家試験の問題と正答は裏づけと3点の1点までで主出典にしない、効果の主張は臨床研究か公的な評価を出典にする場合だけ、という条件を適用した。
- 3点確認の内訳：OI-009 は法令（SRC-6616）＋厚生労働省通知の本文（SRC-7683）＋国家試験の問題と正答（SRC-7684）の3点。OW-007 は国際褥瘡ガイドライン第4版の座位章の本文（SRC-7681）＋WHO 車椅子提供ガイドライン2023（SRC-7620）＋EWMA／Wounds UK 系の脊髄損傷者シーティング文書の本文（SRC-7682）の3点で、いずれも本文を読んで同じ内容（個別評価に基づく選定、姿勢・圧分布の評価、圧再分配クッションと支持部の組み合わせ、再評価）を確認した。OW-008 は法令（SRC-6616）＋基準告示（SRC-5963）＋判定基準マニュアル（SRC-5964）＋国家試験の問題と正答（SRC-7685）で、法令本文を主軸に告示・マニュアル・国試で裏づけた。
- 出典の重複確認：新規6件について、`data/sources/sources.yaml` 全体を題名・ISBN・文書名で検索し、既存登録と重複しないことを確認した。法令は既存の SRC-6616、基準告示は SRC-5963、判定基準マニュアルは SRC-5964、褥瘡予防・管理ガイドライン第5版は SRC-5818、出題基準は SRC-6880 を再利用し、新規番号は振っていない。新規 SRC は SRC-7681〜7685 を使用し、WHO 車椅子提供ガイドラインは SRC-7620 に統一した（SRC-7680 は未使用）。SRC-7686〜7699 は未使用。
- 書誌・本文の照合：WHO ガイドラインは WHO 公式公表ページ（2023年6月5日公表、91頁、ISBN 978-92-4-007452-1、CC BY-NC-SA の表示）で確認した。国際褥瘡ガイドライン第4版の座位章は公式サイト掲載 PDF の本文（S1〜S4 の推奨と実施上の考慮、S2 のメタ解析の数値を含む）を読んで主張を確かめた。EWMA 文書は EWMA サイト掲載 PDF の本文（姿勢と圧の関係、座面の幅・高さ・奥行き、足台、クッション選定の観点）を読んだ。就労定着支援は e-Gov の現行法本文（第5条の定義）と厚生労働省通知の本文（沖縄県サイト掲載の通知 PDF で全文を確認）で確かめた。補装具費は e-Gov の現行法本文（第5条の定義、第76条）で確かめた。
- 国家試験の確認：使う場合は採点除外・正答の訂正を厚生労働省の公表で確かめる条件に従い、第59回は同省の訂正・採点除外等の公表ページ（作業療法士の対象は午前7・午前32、共通分は午前52・53・72・87、午後71・79）で午後20が対象外であること、第55回は同省の合格発表ページ（作業療法士の対象は午後35、共通分は午前53・78・83・84）で午後36が対象外であることを確認した。回・午前午後・問題番号は各カードの uncertainty に書いた。問題文・選択肢の文は写していない。
- 数値の扱い：書いた数値は、OI-009 の6か月・最大3年（通知本文と国家試験の前提で一致）、OW-008 の控除の上限10%（法第76条の本文）のみ。OW-007 では、S2 の効果量（相対リスク0.86、95%信頼区間0.74〜1.01）が有意差に至っていないため主張文に効果の数値は入れず、uncertainty に記録にとどめた。座面寸法などの数値は3点で一致を確認できなかったため書いていない。
- 効果の主張：OW-007 の圧再分配クッションの使用は国際ガイドラインの強い推奨に基づく枠組みの記述にとどめ、効果の大きさは主張していない。他の2件は制度の枠組みの記述で、効果の主張は含まない。
- 形式の点検：カードは OT2 §2 の見本と完全に同じ項目構成（id、domain、subdomain、assertion の対象の形、provenance、uncertainty、curriculum、publication_info）とし、PMID は文字列または null、created は '2026-12-07'、status は draft とした。kokushi は分割案の対応大項目と一致させた（OI-009 は専門分野 V 2、OW-007・OW-008 は専門分野 IV 6）。評価尺度の項目文は写していない。YAML のプレーンな値に「 #」を含む表記がないことを確認した。

### 組み立て時の機械チェック（最終ファイルに対して実施）

- カードは25件（OP-007・008、OE-009・010・012・013・014・015、OB-006〜008、ON-009〜011、OM-010、OD-009〜011、OL-007・008、OI-009、OW-007・008、OU-006・007）で、候補33件から作らなかった8件（OP-009、OU-008、OU-009、OE-008、OE-011、OM-009、OI-008、OI-010）を引いた数と一致する。ID の重複はない。
- YAML パースは成功し、`schema/fact.schema.json` でのスキーマ照合エラーは0件だった。condition.region は全件「日本」、condition.対象 は全件「作業療法士の学生」、kokushi は全件「OT国試R6 …」の形、core_curriculum は全件 null であることをプログラムで確認した。
- 出典表とカードの相互照合：カードが参照する SRC（provenance の source_ref と、corroboration 内の SRC 番号）はすべて出典表にあり、出典表の「使うカード」はカード側の実使用から再計算した値と一致する。出典表にあってカードから使われていないのは、検討・関連参照のみの2件（SRC-5818、SRC-6713）だけである。
- 新規出典の DOI・PMID は、パートごとに `data/sources/sources.yaml` 全体と照合し、既存登録があるものは再利用に切り替えた。WHO 車椅子提供ガイドライン（2023）の重複登録は SRC-7620 に統一した（SRC-7680 は未使用）。
- 未使用の新規出典番号は SRC-7608〜7619、SRC-7628〜7639、SRC-7653〜7659、SRC-7673〜7680、SRC-7686〜7699 で、冒頭に明記したとおりである。

## 6. 納品前検証の記録（独立検証）

作成と分離して、最終ファイル自体を検証した（2026-12-07）。詳細は検証担当の記録による。

- 重大な食い違いはなかった。カード25件、スキーマ照合エラー0件、欠番8件（OP-009、OU-008、OU-009、OE-008、OE-011、OM-009、OI-008、OI-010）は §4 と完全一致し、出典表66行とカード参照は相互に一致、未使用 SRC 範囲の記述も再計算と完全一致した。kokushi は全件「OT国試R6 …」の形で分割案の大項目と一致し、III-8（OE-013）と IV-2（OB-006）の部分被覆は依頼文の指定どおりだった。検討・関連参照のみの2件（SRC-5818、SRC-6713）の残置も、点に数えない旨が明記され妥当だった。
- 書誌・数値は原典で照合し、OM-010 の53研究・5,495人（Uphoff 2020）、OL-008 の22研究・8,463人と発生率比（Clemson 2023）など主要な数値は全て一致した。評価尺度の項目文は写されておらず、効果の主張には確実性の留保が含まれていた。国試（OI-009 第59回午後20、OW-008 第55回午後36）は裏づけのみで、採点除外等の対象外であることも厚労省の公表で確認した。
- SRC-7621（協会『作業療法ガイドライン2024年度版』）の新規登録は妥当だった（出典マスター全体を再検索し、同文書の既存登録がないことを確認）。障害者総合支援法が SRC-6616 と SRC-6902 に重複登録されているという作成側の指摘は事実で、本回が SRC-6616 を使い整理を登録側の判断事項として残した扱いは妥当である。
- 軽微な修正として次を反映した：PMID の補完漏れ3件（SRC-7622 は 34780625、SRC-7645 は 25553743、SRC-7649 は 23399455）を出典表に記入した。§3・§5 のパートEに残っていた旧番号 SRC-7680 への言及（WHO 車椅子提供ガイドラインを指す箇所）を、統一後の SRC-7620 に直した（カードと出典表はもともと SRC-7620 で統一済み）。
- 数え方の注記：分割案が「未被覆の大項目を覆う候補」と分類する13件のうち、実際に作成されたのは9件で、4件（OP-009、OE-011、OI-008、OU-008）は §4 のとおり欠番である。ファイル全体は「作成25件＋欠番8件＝候補33件」で整合している。

