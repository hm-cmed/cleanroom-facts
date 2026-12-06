# 理学療法 第2陣（PT2）— BS・KN・AS・ET・PA・MS・NP・CP・LF・AT・DP・PM（25件）

依頼：`docs/tasks/round_PT2_request.md`（三原弘、2026-12-06）。もとになる分割案：`proposals/new_professions/BATCH2_PROPOSAL_20261206.md` 第2部 理学療法（候補31件）。登録側の検討：`proposals/new_professions/review_batch2_20261206.md`。受け入れ仕様：`docs/tasks/specs/roundPT2.yaml`（目標21〜33件）。

- 作成は25件（BS 1、KN 1、AS 1、ET 2、PA 2、MS 4、NP 4、CP 2、LF 2、AT 2、DP 3、PM 1）。作らなかった候補は6件（BS-005、KN-002、AS-006、AS-008、CP-005、DP-007）で、番号は欠番（§4）。
- 出典は新規23件（SRC-6700〜6799 の範囲内）と再利用14件。未使用の番号は SRC-6703〜6709、SRC-6714〜6729、SRC-6732〜6749、SRC-6755〜6769、SRC-6777〜6789、SRC-6792〜6799 で、今後も使わない。
- AS-006（MMT）は、依頼文の指示どおり3点の組み方を先に示し、原典の成書の本文と出題基準の項目が確保できなかったため作らなかった（§4）。
- BS-004 の主出典は、分割案の候補（理学療法ガイドライン第2版の総論）から日本理学療法士協会の理学療法士業務指針（SRC-6700）に変更した。同ガイドラインには総論にあたる章がないためである（§5）。
- PA-004 は、腰痛診療ガイドライン2019の本文で牽引の推奨度が形式上「2（弱く推奨）」である一方、推奨の強さ判定は「明確な推奨ができない」とされているため、分割案の候補文（「推奨されていない」）をそのまま使わず、両方を併記した（§3 に登録側の判断事項として残す）。
- 物理療法の機器の数値（超音波の強度など）は、依頼文の指示どおり本回も書いていない。
- kokushi は記入した（出題基準・令和6年版の大項目・中項目への対応）。core_curriculum は全件 null（協会のモデル・コア・カリキュラムの番号と短い項目名を原典で確認できなかったため。PT1 と同じ扱い）。


## §1 出典表

### 既存出典（再利用）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-312 | 日本循環器学会・日本心臓リハビリテーション学会ほか. 心血管疾患におけるリハビリテーションに関するガイドライン（2021年改訂版）. 2021年3月27日発行 | null | null | （無断転載を禁ずる）© 日本循環器学会・日本心臓リハビリテーション学会 | B | RESTRICTED | CP-003（裏づけ） |
| SRC-1771 | Birnkrant DJ, Bushby K, Bann CM, et al. Diagnosis and management of Duchenne muscular dystrophy, part 1: diagnosis, and neuromuscular, rehabilitation, endocrine, and gastrointestinal management. Lancet Neurol. 2018;17(3):251-267 | 10.1016/S1474-4422(18)30024-3 | 29395989 | Lancet Neurology（Elsevier、CC表示なし） | B | RESTRICTED | NP-005（裏づけ） |
| SRC-1789 | 日本整形外科学会・日本腰痛学会 監修、日本整形外科学会診療ガイドライン委員会・腰痛診療ガイドライン策定委員会 編. 腰痛診療ガイドライン2019 改訂第2版. 南江堂. 2019 | null | null | 書籍（南江堂）、CC 表示なし | B | RESTRICTED | PA-003（裏づけ）、PA-004 |
| SRC-1845 | 厚生労働省. 指定難病に係る診断基準及び重症度分類等：274 骨形成不全症（難病情報センター掲載） | null | null | 厚生労働省の指定難病の診断基準（政府標準利用規約に基づく公的資料として扱う。要最終確認） | B | GOV_JP | DP-008（裏づけ） |
| SRC-1974 | Vuurberg G, Hoorntje A, Wink LM, van der Doelen BFW, van den Bekerom MP, Dekker R, et al. Diagnosis, treatment and prevention of ankle sprains: update of an evidence-based clinical guideline. Br J Sports Med. 2018;52(15):956 | 10.1136/bjsports-2017-098106 | 29514819 | Crossref に CC なし・PMC 刊行版なし | B | RESTRICTED | MS-006（裏づけ） |
| SRC-4431 | 日本脳卒中学会 脳卒中ガイドライン委員会 編. 脳卒中治療ガイドライン2021〔改訂2025〕（第3版）. 協和企画. 2025（ISBN 978-4-87794-241-0） | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | AT-004、NP-007 |
| SRC-5803 | 介護保険法（平成9年法律第123号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LF-004（裏づけ） |
| SRC-5818 | 日本褥瘡学会（編）. 褥瘡予防・管理ガイドライン 第5版. 照林社. 2022年. ISBN 978-4-7965-2553-4 | null | null | ライセンス表示を確認できず | B | RESTRICTED | AT-003 |
| SRC-5834 | 厚生労働省. 介護予防マニュアル第4版. 令和4年3月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | DP-009、ET-006 |
| SRC-5900 | 理学療法士及び作業療法士法（昭和40年法律第137号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | BS-004（裏づけ） |
| SRC-5901 | 公益社団法人日本理学療法士協会（監修）、一般社団法人日本理学療法学会連合理学療法標準化検討委員会ガイドライン部会（編）. 理学療法ガイドライン 第2版. 医学書院. 2021年. ISBN 978-4-260-04697-8 | null | null | ライセンス表示を確認できず（書籍） | B | RESTRICTED | DP-006、DP-008、ET-005、MS-005（裏づけ）、MS-006、MS-007、MS-008、PA-003 |
| SRC-5961 | 厚生省. 住宅改修の種類（平成11年3月31日 厚生省告示第95号） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | LF-004（裏づけ） |
| SRC-5962 | 厚生労働省. 福祉用具・住宅改修の概要（介護保険における住宅改修の概要を含む、介護保険福祉用具・住宅改修評価検討会資料） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | LF-004 |
| SRC-5963 | 補装具の種目、購入又は修理に要する費用の額の算定等に関する基準（平成18年9月29日 厚生労働省告示第528号、令和8年8月31日 こども家庭庁・厚生労働省告示第9号による第18次改正までを反映した現行版） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | AT-003（裏づけ） |

### 新規出典（SRC-6700〜6799）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-6700 | 公益社団法人日本理学療法士協会. 理学療法士業務指針. 2022年4月1日制定（附則に条文の一部修正および追記を令和8年4月4日より施行する旨の記載あり） | null | null | 協会の公表資料（CC表示なし） | B | RESTRICTED | BS-004、PM-002（裏づけ） |
| SRC-6701 | 公益社団法人日本理学療法士協会. 倫理綱領. 平成30年3月4日制定、令和元年7月7日改訂・施行 | null | null | 協会の公表資料（CC表示なし） | B | RESTRICTED | PM-002 |
| SRC-6702 | 公益社団法人日本理学療法士協会. 理学療法とは（「理学療法の対象」を含む協会ホームページの解説ページ） | null | null | 協会の公表資料（CC表示なし） | B | RESTRICTED | BS-004（裏づけ） |
| SRC-6710 | Perry J, Garrett M, Gronley JK, Mulroy SJ. Classification of walking handicap in the stroke population. Stroke. 1995;26(6):982-989 | 10.1161/01.STR.26.6.982 | 7762050 | 出版社（American Heart Association）の標準的な利用条件（オープンライセンスの表示なし） | B | RESTRICTED | KN-003（裏づけ） |
| SRC-6711 | Bowden MG, Balasubramanian CK, Behrman AL, Kautz SA. Validation of a speed-based classification system using quantitative measures of walking performance poststroke. Neurorehabil Neural Repair. 2008;22(6):672-675 | 10.1177/1545968308318837 | 18971382 | PMC 掲載の著者原稿（出版社の標準的な利用条件。CC 等のオープンライセンスではない） | B | RESTRICTED | KN-003 |
| SRC-6712 | Webb EA, Bell S, Lacey RE, Abell JG. Crossing the road in time: Inequalities in older people's walking speeds. J Transp Health. 2017;5:77-83 | 10.1016/j.jth.2017.02.009 | 28702358 | CC BY 4.0（© 2017 The Authors、PMC 掲載ページの表示による） | F | OPEN | KN-003（裏づけ） |
| SRC-6713 | 厚生労働行政推進調査事業費補助金（慢性の痛み政策研究事業）「慢性疼痛診療システムの均てん化と痛みセンター診療データベースの活用による医療向上を目指す研究」研究班（監修）、慢性疼痛診療ガイドライン作成ワーキンググループ（編）. 慢性疼痛診療ガイドライン. 真興交易医書出版部. 2021 | null | null | 書籍（研究班・学会連合の著作物、CC 表示なし） | B | RESTRICTED | AS-007 |
| SRC-6730 | 厚生労働省. 職場における腰痛予防対策指針（平成25年6月18日 基発0618第1号「職場における腰痛予防対策の推進について」により改訂・通知された現行の指針。解説部分は本文と一体のものとして取り扱われる） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | LF-003 |
| SRC-6731 | 厚生労働省. 第59回理学療法士国家試験の問題および正答（令和6年実施） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | LF-003（裏づけ） |
| SRC-6750 | 日本整形外科学会・日本関節鏡・膝・スポーツ整形外科学会 監修、日本整形外科学会診療ガイドライン委員会・前十字靱帯（ACL）損傷診療ガイドライン策定委員会 編. 前十字靱帯（ACL）損傷診療ガイドライン2019（改訂第3版）. 南江堂. 2019 | null | null | 書籍（学会の著作物、CC 表示なし） | B | RESTRICTED | MS-005 |
| SRC-6751 | Japanese Orthopaedic Association (JOA) clinical practice guidelines on the management of anterior cruciate ligament injury – Secondary publication. J Orthop Sci. 2020;25(1):6-45 | 10.1016/j.jos.2019.10.009 | 31843222 | CC BY-NC-ND 4.0（© 2019 The Japanese Orthopaedic Association） | B | RESTRICTED | MS-005（裏づけ） |
| SRC-6752 | Hupperets MDW, Verhagen EALM, van Mechelen W. Effect of unsupervised home based proprioceptive training on recurrences of ankle sprain: randomised controlled trial. BMJ. 2009;339:b2684 | 10.1136/bmj.b2684 | 19589822 | © Hupperets et al 2009（PMC 収載版の表示。CC 表示は確認できず） | B | RESTRICTED | MS-006（裏づけ） |
| SRC-6753 | Blanpied PR, Gross AR, Elliott JM, Devaney LL, Clewley D, Walton DM, Sparks C, Robertson EK. Neck Pain: Revision 2017. Clinical Practice Guidelines Linked to the International Classification of Functioning, Disability and Health From the Orthopaedic Section of the American Physical Therapy Association. J Orthop Sports Phys Ther. 2017;47(7):A1-A83 | 10.2519/jospt.2017.0302 | 28666405 | © 2017 Orthopaedic Section, American Physical Therapy Association / JOSPT（CC 表示なし） | B | RESTRICTED | MS-008（裏づけ） |
| SRC-6754 | Cools AM, Dewitte V, Lanszweert F, Notebaert D, Roets A, Soetens B, Cagnie B, Witvrouw EE. Rehabilitation of scapular muscle balance: which exercises to prescribe? Am J Sports Med. 2007;35(10):1744-1751 | 10.1177/0363546507303560 | 17606671 | © 2007 American Orthopaedic Society for Sports Medicine（CC 表示なし） | B | RESTRICTED | MS-007（裏づけ） |
| SRC-6770 | 日本神経学会（監修）, 筋萎縮性側索硬化症診療ガイドライン作成委員会（編）. 筋萎縮性側索硬化症診療ガイドライン2023. 南江堂. 2023（学会ホームページで全文PDFを公開） | null | null | 許可なく転載することを禁じる（著作権は日本神経学会に属する旨、ガイドライン本文に記載） | B | RESTRICTED | NP-004 |
| SRC-6771 | 日本神経学会・厚生労働省「運動失調症の医療基盤に関する調査研究班」（監修）, 「脊髄小脳変性症・多系統萎縮症診療ガイドライン」作成委員会（編）. 脊髄小脳変性症・多系統萎縮症診療ガイドライン2018. 南江堂. 2018（ISBN 978-4-524-24617-5、学会ホームページで全文PDFを公開） | null | null | © Societas Neurologica Japonica, 2018（ガイドライン本文の奥付） | B | RESTRICTED | NP-006 |
| SRC-6772 | 日本神経学会・日本小児神経学会・国立精神・神経医療研究センター（監修）, 「デュシェンヌ型筋ジストロフィー診療ガイドライン」作成委員会（編）. デュシェンヌ型筋ジストロフィー診療ガイドライン2014. 南江堂. 2014（ISBN 978-4-524-26647-0） | 10.15106/9784524266470 | null | 書籍（南江堂、CC表示なし） | B | RESTRICTED | NP-005 |
| SRC-6773 | Birnkrant DJ, Bushby K, Bann CM, et al. Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone health and orthopaedic management. Lancet Neurol. 2018;17(4):347-361 | 10.1016/S1474-4422(18)30025-5 | 29395990 | Lancet Neurology（Elsevier、CC表示なし。著者原稿が PMC で公開） | B | RESTRICTED | NP-005（裏づけ） |
| SRC-6774 | 日本循環器学会・日本心不全学会. 2025年改訂版 心不全診療ガイドライン. 日本循環器学会. 2025 | null | null | 日本循環器学会ホームページ掲載の公式PDF（CC表示なし） | B | RESTRICTED | CP-003 |
| SRC-6775 | 日本腎臓リハビリテーション学会（編）. 腎臓リハビリテーション診療ガイドライン 改訂第2版. 南江堂. 2026（ISBN 978-4-524-27286-0） | null | null | 書籍（南江堂、CC表示なし） | B | RESTRICTED | CP-004 |
| SRC-6776 | 日本腎臓リハビリテーション学会（編）. 腎臓リハビリテーションガイドライン. 南江堂. 2018（ISBN 978-4-524-24663-2、学会ホームページで公開） | null | null | 書籍（南江堂、CC表示なし） | B | RESTRICTED | CP-004（裏づけ） |
| SRC-6790 | Hoffer MM, Feiwell E, Perry R, Perry J, Bonnett C. Functional ambulation in patients with myelomeningocele. J Bone Joint Surg Am. 1973;55(1):137-148 | 10.2106/00004623-197355010-00014 | 4570891 | Journal of Bone and Joint Surgery（出版社、CC表示なし） | B | RESTRICTED | DP-006（裏づけ） |
| SRC-6791 | 難病情報センター. 骨形成不全症（指定難病274）FAQ（よくある質問と回答） | null | null | © 公益財団法人 難病医学研究財団等。難病情報センターの規定により著作権で保護され、引用には事前連絡と出典明記が必要（パブリックドメイン・CCではない） | B | RESTRICTED | DP-008（裏づけ） |

## §2 カード

```yaml
- id: BS-004
  domain: BS
  subdomain: 理学療法の範囲
  assertion:
    plain_statement_ja: 理学療法の範囲は、身体に障害のある者への治療にとどまらず、予防と健康増進へ広がっている。日本理学療法士協会の理学療法士業務指針では、理学療法士が専門的に行う領域として健康増進、予防、治療・介入、リハビリテーション、ハビリテーションが挙げられ、このうち予防は、機能障害や活動・参加の制限を最小限にし健康を維持する活動で、疾病や障害の悪化の予防（重症化予防、介護予防など）と外傷の予防を含み、原因を取り除く一次予防、早期発見と早期対応の二次予防、機能回復や合併症の削減による三次予防に分けられる。公的保険の対象外でも、介護・転倒・認知症・フレイル等の予防や、健康増進・生活習慣病予防のサービスが理学療法業務の実践の範囲に含まれ、実践の場も対象者への直接の提供に限らず、公衆衛生、地域支援、教育・研究、災害支援等に及ぶ。一方で、理学療法士及び作業療法士法第2条の定義は身体に障害のある者に対する基本的動作能力の回復が中心であり、医行為にあたる業務は医師の指示の下に行うという枠組みは変わらない。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6700
    source: 公益社団法人日本理学療法士協会. 理学療法士業務指針. 2022年4月1日制定
    doi: null
    pmid: null
    pmcid: null
    url: https://www.japanpt.or.jp/about/asset/pdf/5c8b7b66db86497c62fe07077687432b_1.pdf
    source_license: 協会の公表資料（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-5900（理学療法士及び作業療法士法第2条の定義との対比）および SRC-6702（日本理学療法士協会「理学療法とは」のページ。対象の広がり）による
  uncertainty: 出典内の位置：理学療法士業務指針 第4章「理学療法の実践」1（専門的に行う領域として健康増進・予防・治療・介入・リハビリテーション・ハビリテーションを挙げ、予防の定義の中に介護予防を含め、一次・二次・三次予防を分ける。実践の範囲は直接の提供に限らず公衆衛生・地域支援・教育・研究・災害支援等を含む）と、同3（医療保険・介護保険外の実践の範囲に、予防（介護、転倒、認知症、フレイル等）と健康増進・生活習慣病予防サービスを含む）。同第3章1では、対象者の拡大に伴い業務範囲は拡がっていることと、予防領域での理学療法士の名称の使用に関する厚生労働省医政局医事課長通知（医政医発1127第3号）への言及がある。法の定義との対比は SRC-5900（理学療法士及び作業療法士法第2条第1項。PT1 の BS-001 で条文を確認済み）による。裏づけとして、協会ホームページ「理学療法とは」の「理学療法の対象」（SRC-6702）でも、対象が運動機能低下が予想される高齢者の予防対策やメタボリックシンドロームの予防など健康な人々へ広がりつつあること、介護予防事業への案内があることを本文で確認した。分割案の主出典候補だった理学療法ガイドライン第2版（SRC-5901）には総論にあたる章がなく、本カードの主張は同ガイドラインには置いていない（(c)・(e) 参照）。
  curriculum:
    kokushi: PT国試R6 基礎理学療法学 理学療法の範囲
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: KN-003
  domain: KN
  subdomain: 歩行
  assertion:
    plain_statement_ja: 脳卒中後の歩行では、自分で選んだ速さ（自選歩行速度）が、家の中での歩行にとどまるか、地域に出て歩けるかの目安になる。発症から6か月を超えた片麻痺のある59人を対象に速度で3群に分けて検証した研究（Bowdenら、2008）では、毎秒0.4メートル未満を屋内歩行、毎秒0.4メートル以上0.8メートル以下を限られた地域歩行、毎秒0.8メートルを超える場合を地域歩行とし、この分け方が自宅と地域での1日の歩数とも対応することが示された。この速度による分け方は、脳卒中患者147人で歩行速度と自宅・地域での歩行レベルとの関係を調べた Perry ら（1995）の分類に基づく。なお、英国と米国の横断歩道では青信号の間に渡り切るのに毎秒1.2メートルの速さが前提とされており、60歳以上の地域在住者を追った縦断研究（Webbら、2017）では、この速さで歩けた測定は全体の約1割にとどまった。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6711
    source: Bowden MG, Balasubramanian CK, Behrman AL, Kautz SA. Validation of a speed-based classification system using quantitative measures of walking performance poststroke. Neurorehabil Neural Repair. 2008;22(6):672-675
    doi: 10.1177/1545968308318837
    pmid: '18971382'
    pmcid: PMC2587153
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC2587153/
    source_license: PMC 掲載の著者原稿（出版社の標準的な利用条件。CC 等のオープンライセンスではない）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6710、SRC-6712
  uncertainty: 出典内の位置：主出典は PMC で本文を読める著者原稿で、対象（発症6か月超の片麻痺59人）と速度の3区分（毎秒0.4メートル未満、0.4〜0.8メートル、0.8メートル超）、歩数計による自宅・地域の歩数との対応を本文と抄録で確認した。区分の原典である Perry ら（1995、SRC-6710）は抄録のみ確認でき、歩行速度を加えると自宅歩行と地域歩行の判別が良くなることは抄録で確かめられたが、0.4と0.8という境界値そのものは Perry 原著の本文では照合できておらず、Bowden らの本文に Perry 分類として明記された値で確認した。横断歩道の毎秒1.2メートルは英国・米国の信号前提であり（SRC-6712、本文で確認）、日本の信号の前提速度として確認したものではないため、日本の横断歩道にそのまま当てはめない。対象はいずれも脳卒中後または地域在住高齢者であり、疾患を問わない一般の区分として書いていない。
  curriculum:
    kokushi: PT国試R6 基礎理学療法学 理学療法学の基礎
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AS-007
  domain: AS
  subdomain: 痛みの評価
  assertion:
    plain_statement_ja: 慢性疼痛の評価では、痛みの強さを一つのものさしだけで表すことは難しく、強さ以外の面も合わせて把握する。強さの自己報告のものさしには、数値で答える NRS、直線上の位置で示す VAS、言葉の段階で答える VRS、顔の表情の絵から選ぶ FPS-R などがあり、慢性疼痛診療ガイドライン（2021）は、強さだけでなく日常生活の支障、心理状態、痛みの受け止め方などについても評価票を用意し、目的に応じて組み合わせて使うとする。強さの一次元的な評価では NRS が感度と簡便さから使いやすいとされ、VAS は高齢者では理解が難しく適切な結果が得られないことがあるとされる。あわせて、日常生活動作と生活の質、心理社会的な面の評価も行い、痛みの軽減だけを目標にしない包括的な把握が望ましいとされる。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6713
    source: 厚生労働行政推進調査事業費補助金（慢性の痛み政策研究事業）「慢性疼痛診療システムの均てん化と痛みセンター診療データベースの活用による医療向上を目指す研究」研究班（監修）、慢性疼痛診療ガイドライン作成ワーキンググループ（編）. 慢性疼痛診療ガイドライン. 真興交易医書出版部. 2021
    doi: null
    pmid: null
    pmcid: null
    url: http://paincenter.gloomy.jp/paincenter/wp-content/uploads/2022/02/chronicpaintreatmentguide2021j.pdf
    source_license: 書籍（研究班・学会連合の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：B．診断・評価の CQ B-7（評価票は痛みの強さや性質に加え、日常生活支障度、心理状態、痛みの認知などの評価票があり目的に応じて使う。一つの評価票で痛みを表すことは困難）、CQ B-8 と表 B-3（強さの尺度として VAS、NRS、VRS、FPS-R。NRS は筆記具が不要で一次元評価では最も使用しやすいとされるシステマティックレビューの紹介、VAS は高齢者で理解が難しく適切な結果が得られないことがある、強さだけでなく他の評価項目と合わせた包括的な評価が望ましい）、CQ B-10（ADL と QOL の評価）、CQ B-11（心理社会的評価）で本文を確認した。本ガイドラインは厚生労働省の政策研究班の監修による研究班の著作物のため RESTRICTED とし、数値と方向性だけを自作の文で記した。NRS の臨床的に重要な変化の最小量など個別の数値は、対象疾患によって値が異なるため本カードでは扱わない。本ガイドラインは成人の慢性疼痛（がん性疼痛を除く）を対象とする。
  curriculum:
    kokushi: PT国試R6 理学療法評価学 心身機能、身体構造
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ET-005
  domain: ET
  subdomain: 徒手療法
  assertion:
    plain_statement_ja: 理学療法ガイドライン第2版では、関節モビライゼーションは疾患ごとの章で臨床疑問（CQ）として検討される。頸部機能障害の章では、非特異性頸部痛および神経根症の患者に対して頸椎もしくは胸椎への他動的な関節モビライゼーションを行わないことについて、条件付きで推奨するとされた（反対する条件付き推奨、エビデンスの強さはとても弱い）。その条件は、関節モビライゼーション単独の治療を行う場合（運動療法・ホームエクササイズ・患者指導を含む治療の一過程で限定的に行う場合を除く）、医学的な分類のみに基づいて実施の可否を判断し適応の判断ができない場合、必要最小限にとどめず制限なく用いる場合である。背部機能障害の章では、非特異的腰痛に対するモビライゼーションまたはマニピュレーションが条件付きで推奨され、そのエビデンスの強さは弱いから非常に弱いとされた。すなわち関節モビライゼーションは、単独の受け身の治療として制限なく用いるものではなく、適応を判断したうえで、運動療法など能動的な治療を含む全体の中に必要最小限に位置づける介入である。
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
    corroboration: null
  uncertainty: 出典内の位置：第5章 頸部機能障害理学療法ガイドライン CQ1（非特異性頸部痛および神経根症に対する頸椎もしくは胸椎への関節モビライゼーション）と、第6章 背部機能障害理学療法ガイドラインの非特異的腰痛 CQ（モビライゼーションまたはマニピュレーション）。頸部 CQ1 の推奨文・条件・投票結果は、日本理学療法士協会が公開した同ガイドラインのパブリックコメント原稿（CQ1 のシート）で本文を確認した。背部の条件付き推奨とエビデンスの強さ（弱い〜非常に弱い）は、同ガイドラインを引用した査読論文（理学療法学 2023;50(5) の腰痛の患者立脚型アウトカムに関する調査報告）の記述で確認したもので、書籍本文そのものの照合ではない（§4）。手技のグレードや実施方法などのパラメータは本カードでは扱わない。第1版では頸部への関節モビライゼーションは推奨グレードAとされていたが、第2版では単独介入としての評価に変わった点も同 CQ の解説にある。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 運動療法
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: ET-006
  domain: ET
  subdomain: 介護予防の運動プログラム
  assertion:
    plain_statement_ja: 介護予防マニュアル第4版の第2章「運動器の機能向上マニュアル」の運動プログラムは、3〜6か月という比較的短期間の実施で運動機能の改善を図るとともに、利用者自身が改善の方法を習得し生活に定着させることに主眼を置く。実施期間は3か月間を目安とし、おおむね1か月ごとに、組織を運動負荷に慣らすコンディショニング期間（第1期）、日常生活で必要とされる水準よりやや高い負荷で機能向上を目指す筋力向上期間（第2期）、日常生活活動や余暇活動で必要とする複雑な動きを取り入れる機能的運動期間（第3期）の3期に分けて負荷を漸増する。1回のプログラムは、学習時間、ストレッチングによるウォーミングアップ、有酸素運動・バランス運動・筋力増強運動からなる主運動（60分）、ストレッチングとリラクゼーションによるクーリングダウン、学習時間で構成される（全体で90分の例）。筋力や身体機能の改善のためには総実施時間25時間以上が一つの目安とされ、週1回の開催だけでは十分な運動量とは言い難いため、自宅でも運動を行えるよう指導しモニタリングすることが求められる。個別のプログラムは、筋力・バランス能力・柔軟性のうちどの要素がより衰えているか、痛みを増悪しない動作は何か、静的・動的・機能的バランスのどれがより衰えているかに応じて設定し、立つ・座る・歩く・階段を昇降するといった日常生活活動に必要な筋群を対象とする。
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
    corroboration: null
  uncertainty: 出典内の位置：第2章 運動器の機能向上マニュアル §2-2-4「プログラムの実施」（プログラムの趣旨、実施期間・回数と3期の進め方、総実施時間25時間以上の目安、1回の時間配分例とプログラム例、個別プログラムの設定、対象とする筋群）。同マニュアルは看護の AG-004（介護予防の定義と転倒予防の枠組み）と作業療法の OL-003（短期集中予防サービスの枠組み）でも使われており、本カードは運動プログラムの構成に限った。期ごとの反復回数・セット数などの負荷量の細部と、運動の実施・中止に関する数値基準は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 保健、予防
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PA-003
  domain: PA
  subdomain: 超音波療法
  assertion:
    plain_statement_ja: 超音波療法は、理学療法ガイドライン第2版では物理療法の総論として一律に推奨されるものではなく、疾患・病態ごとの臨床疑問（CQ）の中で個別に検討される。具体的には、上腕骨外側上顆炎では低出力レーザー療法と併せて1つの CQ として、橈骨遠位端骨折では電気刺激療法と併せて遷延性の症例を対象に、アキレス腱障害では物理療法（超音波、レーザー、電気、拡散型体外衝撃波）の一つとして、上腕骨小頭離断性骨軟骨炎では低出力超音波パルスの照射として、それぞれ推奨できるかが問われている。腰痛については、腰痛診療ガイドライン2019で、現在のエビデンスは超音波療法を推奨するには不十分であり、メタアナリシスではプラセボまたは偽対照治療と比べて疼痛や機能を改善しないことが示された（ただしエビデンスレベルは低い）とされ、質の高いランダム化比較試験の実施が必要とされた。したがって超音波療法の位置づけは、病態ごとに根拠を確認して判断する補助的な物理療法であり、適応を一律に定められるものではない。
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
    corroboration: SRC-1789（腰痛診療ガイドライン2019 改訂第2版、Clinical Question 3 の超音波療法の解説。エビデンスが推奨に不十分であること、メタアナリシスで疼痛・機能の改善が示されなかったこと）による
  uncertainty: 出典内の位置：理学療法ガイドライン第2版の CQ の構成は Minds ガイドラインライブラリ掲載の同ガイドラインの CQ 一覧で確認した（第8章 肘関節機能障害の上腕骨外側上顆炎 CQ5、第10章 手関節・手指機能障害の橈骨遠位端骨折 CQ4、第14章 足関節・足部機能障害のアキレス腱障害 CQ3、第9章 投球障害肩・肘の上腕骨小頭離断性骨軟骨炎 CQ4）。各 CQ の推奨文そのものは書籍本文で照合できなかったため、本カードでは各病態への推奨の強さや方向は書いていない（§4）。腰痛への超音波については Minds 掲載の腰痛診療ガイドライン2019本文 PDF で解説を確認した。なお同ガイドラインでは超音波療法の形式上の推奨度は2（行うことを弱く推奨する。投票では8名対2名）とされているが、解説の結論（推奨するにはエビデンスが不十分）との関係は PA-004 の uncertainty に記した事情と同じである。変形性膝関節症への超音波治療の位置づけは既存カード PA-002（変形性膝関節症診療ガイドライン2023で実施することを弱く提案）が担うため、本カードでは扱わない。超音波の周波数・強度などの機器の数値は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 物理療法
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PA-004
  domain: PA
  subdomain: 牽引療法
  assertion:
    plain_statement_ja: 腰痛への牽引療法について、腰痛診療ガイドライン2019は、現在報告されている研究は腰痛（坐骨神経痛を含む）患者へ牽引治療を推奨するのに十分なエビデンスを提供していないとしている。大規模で質の高いランダム化比較試験は少なく、メタアナリシスでも、牽引療法がプラセボあるいは偽治療に比べて症状の改善につながることは示されていない。一部の観察研究などでは疼痛改善や機能回復までの期間短縮が報告されているものの、効果が示されたのは短期のみの研究が中心である。同ガイドラインの Clinical Question 3（物理・装具療法）では、物理・装具療法全体について「有用なものも存在するが、高品質な研究は少なく、推奨される治療法は限定的である」とされ、牽引療法の形式上の推奨度は2（行うことを弱く推奨する、合意率80％、エビデンスの強さC）と置かれた一方で、推奨の強さの判定では「明確な推奨ができない」とされた。すなわち牽引療法は、有用性がエビデンスで確立した治療としては位置づけられていない。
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
    corroboration: null
  uncertainty: 出典内の位置：Clinical Question 3「腰痛の治療として物理・装具療法は有用か」の推奨文と解説 1）牽引療法（冒頭の結論文、メタアナリシスの結果、委員会の投票結果）。内容は Minds 掲載のガイドライン本文 PDF で確認した。注意点として、分割案の候補文にあった「牽引は推奨されていない」という表現は本文とそのままでは一致しない。投票結果は「行うことを弱く推奨する」9名・「行わないことを弱く推奨する」1名で形式上は弱い推奨と決定されており、本カードはその形式上の推奨度と、解説の結論（推奨に足る十分なエビデンスがない、推奨の強さは「明確な推奨ができない」）の両方を併記した（§3・§5）。牽引の荷重などの機器の数値は本カードでは扱わない。理学療法ガイドライン第2版では腰椎椎間板ヘルニアに対する物理療法（牽引を含む）が別途 CQ として検討されているが、その推奨は本カードの範囲外である。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 物理療法
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MS-005
  domain: MS
  subdomain: 術後リハビリテーション
  assertion:
    plain_statement_ja: 前十字靱帯（ACL）損傷診療ガイドライン2019（改訂第3版）では、術前リハビリテーションは、術前の膝機能が有意に改善することから行うことが提案され（Clinical Question 15、推奨度2、合意率100％、エビデンスの強さD）、再建術後のリハビリテーションは、術後成績向上のために有用であり行うことが推奨される（Clinical Question 16、推奨度1、合意率100％、エビデンスの強さC）。術後の筋力低下は術後成績を悪化させ、伸展筋力の低下は膝蓋腱の採取と、屈曲筋力の低下は膝屈筋腱の採取と関連するため、採取腱に応じた筋力回復がリハビリテーションの課題になる。一方、スポーツ復帰については、復帰時期とともに筋力や調整力、巧緻性などの運動機能テストが利用されているものの、いずれも根拠が不十分で、満たせば再断裂が減ると示された明確な基準はないとされる（Clinical Question 19、推奨なし）。経験的には術後6か月以降の復帰としている医師が多く、9か月以降の復帰で再受傷率が減少したとの報告もあり、復帰への恐怖心などの心理的要因も復帰の遅れと関係する。したがって競技復帰の判断は、術後期間だけでも単一のテストだけでも決めず、膝の安定性と十分な関節可動域を前提に、筋力・運動機能の回復と心理面を合わせて行う。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6750
    source: 日本整形外科学会・日本関節鏡・膝・スポーツ整形外科学会 監修、日本整形外科学会診療ガイドライン委員会・前十字靱帯（ACL）損傷診療ガイドライン策定委員会 編. 前十字靱帯（ACL）損傷診療ガイドライン2019（改訂第3版）. 南江堂. 2019
    doi: null
    pmid: null
    pmcid: null
    url: https://minds.jcqhc.or.jp/common/summary/pdf/c00503.pdf
    source_license: 書籍（学会の著作物、CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-6751
    - SRC-5901
  uncertainty: 出典内の位置：第6章「リハビリテーション・再断裂・スポーツ復帰」の Clinical Question 15（術前リハビリテーション、p.65）、Clinical Question 16（術後リハビリテーション、p.66）、Clinical Question 19（スポーツ復帰の指標、p.76）と、Background Question 15（術後の筋力低下の原因と術後成績への影響、p.63）。推奨度・合意率・エビデンスの強さと本文の結論は、Minds 掲載のガイドライン本文 PDF で確認した。理学療法ガイドライン第2版（SRC-5901）にも第13章「前十字靱帯損傷理学療法ガイドライン」があり、その CQ7 はスポーツ復帰基準として筋力・関節可動域・動作のいずれが判断材料として推奨されるかを問うており、判断材料を複合的にみる枠組みは本カードと一致する（同書の推奨文本文は未照合、未解決事項参照）。週数ごとの段階的なプロトコル（可動域や荷重の進め方の数値）は本ガイドラインに段階表として示されていないため、本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MS-006
  domain: MS
  subdomain: 足関節捻挫のリハビリテーション
  assertion:
    plain_statement_ja: 理学療法ガイドライン第2版の第15章「足関節捻挫理学療法ガイドライン」は、足関節可動域低下がある足関節内反捻挫への理学療法と関節モビライゼーションの併用（CQ1）、慢性足関節不安定症への理学療法（CQ2）、足関節捻挫手術後への理学療法（CQ3）の3つの CQ で構成される。急性の外側靭帯損傷については、根拠に基づく臨床ガイドライン（Vuurberg ら、2018）で、短期間の固定は疼痛と腫脹の軽減に役立つことがあるものの、患者が最も利益を得るのはテープまたはブレースによる支持と運動プログラムの組み合わせであり、指導下の運動プログラムは受動的な手段より優先され、機能的な関節安定性の回復を促すとされ、再発予防にはブレースの使用が有効な選択肢とされる。再発予防の効果はランダム化比較試験でも示されており、急性外側靭帯捻挫後の競技者522人を対象とした試験（Hupperets ら、2009）では、通常ケアに8週間の在宅固有受容（バランス）訓練を加えた群で、1年間の再発が22パーセント（56/256人）と、対照群の33パーセント（89/266人）より少なく、再発リスクは35パーセント低下した（相対リスク0.63）。急性期は長期の安静・固定ではなく外的な支持を併用した機能的な治療へ移行し、その後のバランス訓練までつなげることが再発予防の軸になる。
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
    - SRC-1974
    - SRC-6752
  uncertainty: 出典内の位置：理学療法ガイドライン第2版 第15章の CQ1〜CQ3 の構成は、Minds ガイドラインライブラリに掲載された同書の CQ 一覧で確認した。同書の推奨文・ステートメントの本文は公開範囲では確認できなかったため（未解決事項参照）、急性期の機能的治療と再発予防の主張は、本文（抄録）で確認した裏づけ2点（SRC-1974 のガイドラインと SRC-6752 の RCT）に置いている。Hupperets らの試験で再発予防の効果が有意だったのは主に、受傷時に医療機関で治療を受けなかった競技者の群であった点に注意が要る。急性期の荷重の進め方の具体的な段階（免荷期間や荷重割合の数値）は、確認した資料の抄録の範囲では特定できなかったため、本カードでは「長期固定ではなく機能的治療へ移行する」という方向性までに限った。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MS-007
  domain: MS
  subdomain: 投球障害への理学療法
  assertion:
    plain_statement_ja: 理学療法ガイドライン第2版の第9章「投球障害肩・肘理学療法ガイドライン」は、投球障害肩について、病態別の CQ（腱板完全損傷、腱板不全損傷、肩関節唇損傷）と、機能障害別の CQ（肩後方タイトネス、肩甲胸郭機能不全、腱板機能不全、投球動作不良）の計7つの CQ で、理学療法（運動療法、物理療法、装具療法、徒手療法）が推奨されるかを問い、投球障害肘については、上腕骨小頭離断性骨軟骨炎を骨端線の閉鎖と病期で分けた CQ や、肘頭骨端線離開、上腕骨内側上顆裂離骨折、肘頭疲労骨折、肘内側側副靱帯損傷など計10の CQ で同じく理学療法の推奨を問う。すなわち投球障害の理学療法では、損傷組織の病態だけでなく、肩の後方の硬さ、肩甲胸郭の機能、腱板の機能、投球動作そのものを分けて評価し、それぞれに対応づけて介入を組み立てるのが同章の枠組みである。肩甲胸郭機能不全への運動の選び方については、僧帽筋の筋内バランスの回復を目的とする研究（Cools ら、2007）で、僧帽筋下部・中部の活動が高く上部の活動が低い運動（側臥位での外旋と前方挙上、腹臥位での外旋位水平外転と伸展）が、バランス回復に適する運動として選ばれている。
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
    - SRC-6754
  uncertainty: 出典内の位置：理学療法ガイドライン第2版 第9章の CQ 構成（投球障害肩 CQ1〜CQ7、投球障害肘 CQ1〜CQ10）は、Minds ガイドラインライブラリに掲載された同書の CQ 一覧で確認した。同書の推奨文・ステートメントの本文は公開範囲では確認できなかったため、本カードは同章の CQ の枠組み（病態と機能障害の分け方）までに主張を限り、各 CQ への推奨の向きや強さは書いていない（未解決事項参照）。Cools ら（SRC-6754）の運動選択は健常者45人を対象とした筋電図研究（対照実験室研究）に基づくもので、投球障害患者への治療効果を示した研究ではない。段階的な投球プログラムの段階・距離・球数は、本文で確認できる資料が確保できなかったため本カードでは扱わない（作らなかった候補参照）。同論文の PMID（17606671）は独立検証で確認し、出典表に記入した。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MS-008
  domain: MS
  subdomain: 頸部痛への運動療法
  assertion:
    plain_statement_ja: 理学療法ガイドライン第2版の第5章「頸部機能障害理学療法ガイドライン」は、非特異性頸部痛への運動療法として、頸部深層屈筋もしくは頸部深層伸筋群のトレーニング（筋力増強・筋持久力増強・制御能力の改善）を他の保存療法と比較する CQ（CQ3）と、頸部の非特異的な筋力トレーニングや筋持久力トレーニングを問う CQ（CQ6）を置き、深部頸筋の訓練を頸部痛の運動療法の検討項目の中心の一つに位置づけている。頸部痛の臨床実践ガイドライン（Blanpied ら、2017）では、頸部痛を可動性低下型、運動協調障害型（むち打ち関連障害を含む）、頭痛型、放散痛型の4つに分類し、運動協調障害型の評価には頭頸部屈曲（cranial cervical flexion）と頸屈筋の持久力のテストを用いる。介入では、慢性の可動性低下型に対して、神経筋運動（協調、固有感覚、姿勢の訓練）、ストレッチング、筋力増強、持久力訓練などを組み合わせた多面的なアプローチが示され、亜急性の可動性低下型には頸部と肩甲帯の持久力運動が示される。深部頸屈筋の動員訓練は、上肢の筋力・持久力運動と組み合わせた場合に、対照と比べて即時の疼痛軽減の利益を示した研究がある。深部頸屈筋の訓練は単独の治療としてではなく、持久力と運動制御を高める訓練として、頸部・肩甲胸郭部の運動を組み合わせたプログラムの一要素に置くのが、ガイドラインに沿った位置づけである。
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
    - SRC-6753
  uncertainty: 出典内の位置：理学療法ガイドライン第2版 第5章の CQ3・CQ6 の設定は、Minds ガイドラインライブラリに掲載された同書の CQ 一覧で確認した。同書の推奨文・ステートメントの本文は公開範囲では確認できなかったため（未解決事項参照）、分類・評価・介入の具体的な内容は、推奨要約とエビデンス表の本文で確認した裏づけ（SRC-6753、JOSPT 掲載のガイドライン全文）に基づく。SRC-6753 の深部頸屈筋に関する記載は、慢性の運動協調障害型への推奨文そのものではなく、可動性低下型のエビデンス表における「深部頸屈筋の動員と上肢の筋力・持久力運動の組み合わせで即時の疼痛軽減の利益」と、運動協調障害型の評価項目（頭頸部屈曲・頸屈筋持久力テスト）であり、本カードはその範囲で位置づけを述べた。訓練の負荷・回数などの具体的な処方は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NP-004
  domain: NP
  subdomain: 筋萎縮性側索硬化症
  assertion:
    plain_statement_ja: 筋萎縮性側索硬化症（ALS）のリハビリテーション医療は、根治的な治療法がない中で、残存した能力を維持し、補助具などを用いて最大限に発揮できるようにすることで、心身機能と日常生活活動を可能な限り維持・改善し、社会参加を促し、患者と家族の生活の質を維持・向上させることを目的とする。理学療法では、関節可動域エクササイズと体位変換、日常生活動作練習を全病期を通じて行い、頸部・肩関節・胸郭・肩甲帯の可動域の維持は呼吸機能の低下を防ぐうえでも早期から対応する。軽度から中等度の筋力低下がある筋に対しては、適度の筋力増強訓練と有酸素運動が一時的に有効である可能性があるが、過剰な運動負荷は筋力低下を悪化させる（過用性筋力低下）おそれがあるため、翌日に筋肉痛・疲労感・呼吸器症状の出現や増悪がないよう注意深く行い、進行の速さや障害部位、呼吸・栄養障害の合併を踏まえて負荷と介入部位を調整する。呼吸については、呼吸症状が出現する前に、吸気筋トレーニング、肺活量を増やすためのトレーニング、徒手的咳嗽補助などの呼吸リハビリテーションを開始する。嚥下やコミュニケーションへの支援は、言語聴覚療法や意思伝達装置の導入を含め、多職種と連携して切れ目なく進める。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6770
    source: 日本神経学会（監修）, 筋萎縮性側索硬化症診療ガイドライン作成委員会（編）. 筋萎縮性側索硬化症診療ガイドライン2023. 南江堂. 2023
    doi: null
    pmid: null
    pmcid: null
    url: https://neurology-jp.org/guidelinem/pdf/als_2023.pdf?20231212
    source_license: 許可なく転載することを禁じる（著作権は日本神経学会に属する旨、ガイドライン本文に記載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：Q&A 8-1（リハビリテーション医療の目的、p.172）、Q&A 8-2（四肢体幹に対するリハビリテーション医療、p.173-174）、Q&A 7-2（呼吸機能障害に対するリハビリテーション、p.146）。Q&A 8-2 では、軽度から中等度の筋力低下の症例に対する20〜45分/回・週3〜5回程度の筋力増強運動・エルゴメーター運動が、5つの無作為化比較試験で有害事象の増加なく施行可能であったこと、半年から1年後の日常生活動作の改善・維持への効果は乏しかったことも併記されているため、本カードでは効果を断定せず「一時的に有効である可能性がある」とした。ガイドライン本文（日本神経学会ホームページ掲載の公式PDF）で直接確認した。ALS の病態・診断・薬物治療（リルゾール、エダラボン等）は医学カードを参照し、本カードは理学療法の考え方に限る。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NP-005
  domain: NP
  subdomain: デュシェンヌ型筋ジストロフィー
  assertion:
    plain_statement_ja: デュシェンヌ型筋ジストロフィーの理学療法を含む筋骨格系のケアは、運動機能をできるだけ長く保ち、関節拘縮を最小限にし、脊柱をまっすぐに保ち、骨の健康を促すことを目標とし、理学療法士・作業療法士を含む多職種チームで、病期に応じて進める。関節拘縮への対応は、筋の伸張性の維持のためのストレッチ、装具、福祉用具の活用を組み合わせて行う。呼吸については、歩行可能な時期から呼吸機能を定期的に測って経過を追い、非歩行の時期には座位の肺活量などを少なくとも6か月ごとに測る。肺活量が予測値の60パーセント以下になったら肺容量リクルートメント（用手換気バッグ等による深い吸気の補助）を始め、肺活量が予測値の50パーセント未満、最大咳嗽流量が270 L/分未満、最大呼気圧が60 cmH2O未満のいずれかになったら、徒手的および機械的咳嗽補助を導入する。このように、呼吸の合併症が進む前に先回りして介入するのがケアの基本である。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6772
    source: 日本神経学会・日本小児神経学会・国立精神・神経医療研究センター（監修）, 「デュシェンヌ型筋ジストロフィー診療ガイドライン」作成委員会（編）. デュシェンヌ型筋ジストロフィー診療ガイドライン2014. 南江堂. 2014（ISBN 978-4-524-26647-0）
    doi: 10.15106/9784524266470
    pmid: null
    pmcid: null
    url: https://doi.org/10.15106/9784524266470
    source_license: 書籍（南江堂、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-1771（Birnkrant ら、Lancet Neurol 2018、part 1。リハビリテーション管理の章で、ストレッチ・装具・福祉用具による拘縮管理を扱う）、SRC-6773（同 part 2。筋骨格系ケアの目標と呼吸管理の閾値を本文で確認）
  uncertainty: 版の確認：国内の診療ガイドラインは2014年版（南江堂、2014年6月）が刊行済みの最新版で、改訂作業は厚生労働科学研究「筋ジストロフィーの標準的医療普及のための調査研究」班で進められたが、2023年度の総括研究報告書の時点でシステマティックレビュー段階から停滞し、新版は刊行されていない（§5）。2014年版の書籍本文の逐語照合はできていないため、主張の数値と目標は、国際的なケア指針の更新版である Birnkrant ら（2018、part 2）の本文（PMC 掲載の著者原稿）で確認した範囲に限った：筋骨格系ケアの目標（運動機能の維持、拘縮の最小化、脊柱をまっすぐに保つこと、骨の健康）、肺容量リクルートメントの開始基準（肺活量が予測値の60パーセント以下）、咳嗽補助の導入基準（肺活量50パーセント未満、最大咳嗽流量270 L/分未満、最大呼気圧60 cmH2O未満）、非歩行期の呼吸機能の測定間隔（少なくとも6か月ごと）。理学療法ガイドライン第2版（SRC-5901）にもデュシェンヌ型筋ジストロフィーの章があることは医学書院の公式ページで確認したが、その本文の照合は未実施。疾患の病態・遺伝・薬物治療は医学カード（NM 等）を参照する。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NP-006
  domain: NP
  subdomain: 脊髄小脳変性症・多系統萎縮症
  assertion:
    plain_statement_ja: 小脳失調を主体とする脊髄小脳変性症に対しては、バランスや歩行に対する理学療法を集中的に行うと、小脳失調や歩行が改善する（グレード1B）。集中的な理学療法の内容は、静的・動的バランス練習、平地や凹凸地での歩行、階段昇降、体幹と四肢の協調運動、重症度や個別性に配慮した立位・移動に関連する日常生活動作練習、転倒防止のためのステップ練習、肩と脊椎の拘縮予防などで、研究では1回1〜2時間、週3〜7回を4週間行う介入で、運動失調の重症度（SARA）や歩行速度の短期的な改善が得られ、改善は6〜12か月維持された報告もある。自主練習としては、20分/回、週4〜6回、6週間のバランス練習で歩行が改善した報告がある。転倒の予防と転倒時の外傷の防止には、支持基底面を広げる杖や歩行器の使用、動線に沿った手すりの設置、プロテクターの着用や柔らかい床材の使用といった補助具の活用と環境調整が現実的な対策となる。多系統萎縮症に対する理学療法の効果はほとんど検討されていないため、実際には症状に応じて小脳失調やパーキンソニズムに対する運動療法を行い、病状が進行して随意的咳嗽力が低下してきたら呼吸理学療法や機械的排痰補助の導入を検討する。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6771
    source: 日本神経学会・厚生労働省「運動失調症の医療基盤に関する調査研究班」（監修）, 「脊髄小脳変性症・多系統萎縮症診療ガイドライン」作成委員会（編）. 脊髄小脳変性症・多系統萎縮症診療ガイドライン2018. 南江堂. 2018（ISBN 978-4-524-24617-5）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.neurology-jp.org/guidelinem/sd_mst/sd_mst_2018.pdf
    source_license: © Societas Neurologica Japonica, 2018（ガイドライン本文の奥付）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：第7章「リハビリテーション・福祉サービス」CQ 7-1 a．理学療法（p.258-259）の推奨文と解説。感覚性失調を呈する変性疾患ではバランス練習の効果は明確でないこと、下肢装具による感覚フィードバックの検証は十分でないことも同CQに記されている。ガイドライン本文（日本神経学会ホームページ掲載の公式PDF）で直接確認した。版の確認：2018年版の後に改訂版が刊行された形跡は確認できず、2018年版が現行（§5）。疾患の病態・診断は医学カードを参照し、本カードは理学療法に限る。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NP-007
  domain: NP
  subdomain: 脳卒中後の痙縮
  assertion:
    plain_statement_ja: 脳卒中後の痙縮への対応では、上下肢の痙縮を軽減し、もしくはその運動機能を改善するために、ボツリヌス毒素療法を行うことが勧められる（推奨度A、エビデンスレベル高）。ボツリヌス毒素療法は生活期に行われることが多いが、亜急性期に行うことも妥当とされる（推奨度B、エビデンスレベル中）。ボツリヌス毒素療法で得られた運動機能の改善を持続させるためには、訓練を継続して併用することが重要であり、理学療法では装具療法（推奨度B、エビデンスレベル中）や経皮的末梢神経電気刺激（推奨度A、エビデンスレベル高）などと組み合わせて進める。その他の選択肢として、フェノールによるモーターポイントブロック、髄腔内バクロフェンポンプ療法、体外衝撃波治療はいずれも推奨度B、経口筋弛緩薬は推奨度B（エビデンスレベル高）と位置づけられる。筋電計や超音波などのガイドを用いて投与すると、痙縮の軽減がより大きくなることも示されている。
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
    corroboration: null
  uncertainty: 出典内の位置：亜急性期以後の障害に対するリハビリテーション診療「痙縮」の項（改訂2025、p.275-277）の推奨文と解説。改訂2025では痙縮については解説文のみが改定され、推奨文の改定はなかったことが、改訂内容の解説資料で確認できる。推奨文そのものは、改訂2025の該当ページを引用した講演資料（藤田医科大学のリハビリテーション医学講座の研修会資料）で確認したもので、書籍本文の逐語照合は未実施（§4）。薬剤の国内承認・保険適用：A型ボツリヌス毒素製剤（ボトックス注用）は、国内で上肢痙縮・下肢痙縮を含む効能・効果で承認されていることを、PMDA の審査報告書（令和8年4月27日、下肢痙縮に対する最大投与量の増量に関する一部変更承認の審査報告書。効能・効果の一覧に上肢痙縮・下肢痙縮が含まれる）で確認した。本カードでは個別製剤の用量・投与間隔には触れない。脳卒中の病態・急性期治療は医学カード、脳卒中の理学療法の総論は NP-001・NP-002 を参照する。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CP-003
  domain: CP
  subdomain: 心不全
  assertion:
    plain_statement_ja: 心不全の運動療法は、左室駆出率による分類によらず、運動耐容能と生活の質の改善を目的として回復期に行うことが推奨される（推奨クラスI、エビデンスレベルA）。入院中は、早期離床と個別的な運動療法、多職種による介入を組み合わせて進める。運動処方は、心肺運動負荷試験で得た嫌気性代謝閾値を目安に強度を設定するのが基本で、負荷試験ができない場合は自覚的運動強度（Borg指数）を用い、心不全例では11から13を目安とする。有酸素運動にレジスタンストレーニングを組み合わせ、回復期から維持期・在宅へ切れ目なく継続し、その間は体重の急な増加、浮腫の出現、安静時や軽い労作での呼吸困難の増強といった心不全増悪のサインを確かめながら進める。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6774
    source: 日本循環器学会・日本心不全学会. 2025年改訂版 心不全診療ガイドライン. 日本循環器学会. 2025
    doi: null
    pmid: null
    pmcid: null
    url: https://www.j-circ.or.jp/cms/wp-content/uploads/2025/03/JCS2025_Kato.pdf
    source_license: 日本循環器学会ホームページ掲載の公式PDF（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-312（心血管疾患におけるリハビリテーションに関するガイドライン2021年改訂版。運動処方の FITT-VP の枠組み、Borg指数の目安（心不全例で11から13）、運動療法の中止基準を本文で確認済み。PT1 の AS-005・ET-001・ET-002 で使用）
  uncertainty: 出典内の位置：2025年改訂版心不全診療ガイドラインのリハビリテーション・運動療法の推奨（p.183 に「左室駆出率による分類によらず、運動耐容能・QOL の改善を目的とした回復期の運動療法を行う」ことが推奨クラスI、エビデンスレベルAとされる）。この推奨文は、県の心臓リハビリテーション資料が同ガイドライン p.183 を引用する形で確認し、入院中の早期離床・個別的運動療法・多職種介入の推奨クラスIは、2025年改訂を解説する二次資料で確認した。ガイドライン公式PDFそのものの本文抽出は本検証では行えなかったため、書籍・公式PDFでの逐語照合は登録側に委ねる（§4）。版の確認：最新版は2025年改訂版（2025年3月公開、「急性・慢性心不全診療ガイドライン」から「心不全診療ガイドライン」へ名称変更。§5）。心不全の病態・薬物治療は医学カードを参照し、心血管疾患一般の運動処方・中止基準は ET-001・ET-002 を参照する。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CP-004
  domain: CP
  subdomain: 慢性腎臓病・透析
  assertion:
    plain_statement_ja: 腎臓リハビリテーションは、腎疾患や透析医療に基づく身体的・精神的影響を軽減させ、症状を調整し、生命予後を改善し、心理社会的ならびに職業的な状況を改善することを目的として、運動療法、食事療法と水分管理、薬物療法、教育、精神・心理的サポートなどを行う、長期にわたる包括的なプログラムであり、その根幹は運動療法である。運動療法については、保存期の慢性腎臓病患者には、年齢や身体機能を考慮しながら可能な範囲で運動療法を行うことが提案され、透析患者には、運動耐容能、歩行機能、身体的QOLの改善効果が示唆されるため運動療法を行うことが推奨された。有酸素運動とレジスタンストレーニングを併用した研究では、運動耐容能の改善がより大きかった。進め方の目安として、有酸素運動は1回20〜60分、週3〜5回、レジスタンストレーニングは各種目を10〜15回反復する1セットから始め、週2〜3回へ進める形が示されており、弱い運動を短時間から開始し、疲労が蓄積するような過度の運動を避けて段階的に進める。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6775
    source: 日本腎臓リハビリテーション学会（編）. 腎臓リハビリテーション診療ガイドライン 改訂第2版. 南江堂. 2026（ISBN 978-4-524-27286-0）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6776（腎臓リハビリテーションガイドライン、2018年版。CQ3（保存期CKD患者への運動療法の提案）、CQ4（透析患者への運動療法の推奨）と、総論の標準的な運動療法プロトコールの内容を確認）
  uncertainty: 版の確認：最新版は改訂第2版（南江堂、2026年4月発行、ISBN 978-4-524-27286-0）で、書名が「腎臓リハビリテーション診療ガイドライン」となった（§5）。腎臓リハビリテーションの定義文は、改訂第2版の序文（出版社の書籍ページで公開）で確認した。一方、保存期・透析期の CQ の推奨文と運動プロトコールの数値（有酸素運動20〜60分・週3〜5回等）は2018年版（SRC-6776）の記載に基づくもので、改訂第2版の本文で CQ の構成や推奨がどう更新されたかは未照合である（§3）。取り込みの前に、改訂第2版の本文で CQ3・CQ4 に相当する推奨を確認されたい。慢性腎臓病の病態・透析療法そのものは医学カードを参照する。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LF-003
  domain: LF
  subdomain: 移乗・移動の介助
  assertion:
    plain_statement_ja: 移乗・移動の介助は、対象者の残存機能（自立歩行、立位保持、座位保持が可能か）と介助への協力度を踏まえて方法を選ぶ。厚生労働省の職場における腰痛予防対策指針では、移乗介助・入浴介助・排泄介助における対象者の抱え上げは介助者の腰部に著しく負担がかかるため、全介助の必要な対象者にはリフト等を積極的に使用し、原則として人力による人の抱え上げは行わないこととされる。対象者が座位保持できる場合にはスライディングボード等の使用、立位保持できる場合にはスタンディングマシーン等の使用を含めて検討し、対象者に適した方法で移乗介助を行う。介助の際は前屈やひねり等の不自然な姿勢を取らないようにし、作業対象にできるだけ身体を近づけて作業する。あわせて、対象者の状態、活用できる福祉用具の状況、作業人数、作業時間、作業環境を考慮して、対象者ごと・介助の種類ごとに作業標準を策定し、対象者の状態が変わるたびに見直すこととされる。車椅子から床への移乗のように手順が定まる介助では、車椅子のブレーキの確認、殿部を座面の前方へ移動させること、非麻痺側の足部を十分後方へ引くことが手順の要点となる。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6730
    source: 厚生労働省. 職場における腰痛予防対策指針（平成25年6月18日 基発0618第1号により改訂・通知）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=00tb9484&dataType=1
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-6731（第59回理学療法士国家試験 午後第24問とその正答。軽度の片麻痺患者が車椅子から床へ移乗する手順について、誤っている選択肢として「上体を前傾させて麻痺側の膝を床につく」が正答（4）とされ、ブレーキの確認・殿部の前方移動・非麻痺側足部を十分後方へ引くことが正しい手順として扱われた）による
  uncertainty: 出典内の位置：主出典は指針の別紙「福祉・医療分野等における介護・看護作業」のリスクの回避・低減措置（対象者の残存機能等の活用、福祉用具の利用、抱上げと不自然な姿勢の見直し、作業標準の策定）の項で本文を確認した。国試の裏づけは第59回理学療法士国家試験（令和6年実施）午後第24問で、厚生労働省公表の正答値表で正答が4であることを確認した。同回の採点除外等の対象は午前第42問・午後第22問（理学療法士）であり本問は対象外で、正答の訂正の対象にもなっていないことを厚生労働省の公表資料で確認した。問題文・選択肢の文は写していない。分割案が想定した「成書2点＋国試1点」の構成については、編者の異なる理学療法の成書2点の本文を本作業では確認できなかったため、その構成では作らず、公的資料（指針）を主出典とし国試の正答を裏づけとする構成に組み替えた（§3・§5）。そのため、ベッドと車椅子の間の移乗など個別の移乗手順の一般論は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 基本動作
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LF-004
  domain: LF
  subdomain: 住宅環境の評価
  assertion:
    plain_statement_ja: 住宅環境の評価では、利用者の心身の状況と日常生活上の動線だけではなく、住宅の状況、福祉用具の導入状況、家族構成や介護の状況、改修の予算を合わせて把握し、総合的に勘案する。介護保険の住宅改修で必要となる「住宅改修が必要な理由書」の枠組みでは、改善しようとしている生活動作ごとに、具体的に困難な状況、改修の目的と方針、改修項目（箇所）を結び付けて整理し、改修によってその動作がどのように改善されるかの予測まで含めて検討することとされる。住宅の状況として見る対象は、改修の種類として定められた範囲、すなわち手すりの取付けの要否、段差の有無と程度、床や通路面の滑りやすさ、扉の開閉のしやすさ、便器の形式など、日常生活動作に直結する箇所である。理学療法士が訪問して行う評価は、このように生活動作と環境のずれを特定し、どの箇所をどう変えれば動作が改善するかを示すことにあり、支給の手続きそのものとは役割が異なる。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5962
    source: 厚生労働省. 福祉用具・住宅改修の概要（介護保険における住宅改修の概要を含む、介護保険福祉用具・住宅改修評価検討会資料）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5961（住宅改修の種類を定める平成11年厚生省告示第95号。手すりの取付け、段差の解消、床・通路面の材料の変更、扉の取替え、便器の取替えと付帯工事の6種類）および SRC-5803（介護保険法。居宅介護住宅改修費は第45条、介護予防住宅改修費は第57条）による
  uncertainty: 出典内の位置：理由書の記載の枠組み（心身の状況及び日常生活上の動線、住宅の状況、福祉用具の導入状況、改善しようとしている生活動作と困難な状況・改修目的と方針・改修項目、改修による動作改善の予測）は、国通知に基づく理由書の様式と記載要領を示す自治体の手引き（相模原市の住宅改修 Q&A、三条市・さいたま市の住宅改修の手引）で確認したもので、国の通知そのものの原文の照合は行っていない（§4）。支給限度基準額や事前申請などの支給手続きは既存カード LF-002 が担い、本カードは評価の視点に限った。手すりの設置高さなどの寸法の数値は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅴ 地域理学療法学 評価と支援
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AT-003
  domain: AT
  subdomain: 車椅子のシーティング
  assertion:
    plain_statement_ja: 車椅子のシーティングは、座位姿勢の保持と褥瘡の予防・管理の両面から適合を調整する支援である。日本褥瘡学会の褥瘡予防・管理ガイドライン第5版（2022）では、リハビリテーションの領域に、車椅子利用者に対して褥瘡の発生予防に車椅子用クッションが有用か（CQ6）、褥瘡の治癒促進に車椅子用クッションが有用か（CQ7）という2つの臨床疑問が置かれ、車椅子に座ること自体が褥瘡の予防と治癒の両面で検討対象とされている。制度の面では、補装具の基準の告示で車椅子と姿勢保持装置が補装具の種目として定められ、車椅子の付属品としてクッション（カバー付き）や背クッションが別表に定められているほか、姿勢保持装置には頭頸部・体幹・骨盤と大腿などの保持部品と高さの調節機構が定められており、座面と支持部の構成要素ごとに適合を調整できる枠組みになっている。
    condition:
      region: 日本
      対象: 理学療法士の学生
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
    corroboration: SRC-5963（補装具の種目、購入又は修理に要する費用の額の算定等に関する基準。第1項の種目に車椅子と姿勢保持装置が含まれ、別表の車椅子の付属品にクッション（カバー付き）・背クッションが、姿勢保持装置に保持部品と調節機構が定められる）による
  uncertainty: 版の確認結果：現行版は第5版（日本褥瘡学会編、照林社、2022年4月発行、ISBN 978-4-7965-2553-4）で、Minds 診療ガイドライン作成マニュアル2017に準拠し14の CQ が設定されたことを出版社の公開情報と書誌情報で確認した。CQ6・CQ7 の推奨文そのものは書籍本文で照合できなかったため、本カードではクッションの有用性についての推奨の方向や強さは書いていない（§4）。なお、検索で容易に見つかる「褥瘡を持つ脊髄損傷者の車椅子にはどのような注意をはらえばよいのか（シーティングの検討と体圧のチェックを推奨）」という CQ は、日本皮膚科学会の創傷・熱傷ガイドライン委員会報告（2011年）に載る旧来の褥瘡診療ガイドラインのもので、第5版の記載ではないため本カードでは使っていない。クッションの厚さや座面の寸法などの数値は本カードでは扱わない。OT 側の OW-005（シーティング評価）と RM-007（適合評価の共通枠組み）とは、こちらが PT 側の適合調整と褥瘡予防の位置づけである点で役割を分ける。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅴ 地域理学療法学 評価と支援
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AT-004
  domain: AT
  subdomain: 短下肢装具
  assertion:
    plain_statement_ja: 脳卒中片麻痺への短下肢装具は、脳卒中治療ガイドライン2021で、内反尖足がある患者に対して歩行機能を改善させるために使用することは妥当とされた（推奨度B、エビデンスレベル高）。これに対し、膝伸展筋力もしくは股関節周囲筋力が十分でない患者に対しては、歩行機能を訓練するために長下肢装具を使用することは妥当とされた（推奨度B、エビデンスレベル低）。すなわち装具の選択は、足関節と足部の制御で足りるか、膝と股関節の支持まで含める必要があるかによって分けるのがガイドラインの考え方であり、短下肢装具は内反尖足のように足部の問題が中心で膝の支持性が保たれる場合の選択肢となる。下垂足への機能的電気刺激の効果は短下肢装具と同等であることが改訂2025の解説でも確認されており、装具以外の選択肢と比較して選ぶ場面もある。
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
    corroboration: null
  uncertainty: 出典内の位置：歩行障害の装具療法の推奨（短下肢装具は推奨度B・エビデンスレベル高、長下肢装具は推奨度B・エビデンスレベル低）。推奨文と推奨度は、脳卒中治療ガイドライン2021の推奨を引用した総説（専門リハビリテーション 2022;21:15-20 の表11）で確認した。版の確認結果：改訂2025（日本脳卒中学会が2025年6月30日に公開した改訂項目52項目）では歩行障害の項は歩行訓練が差し替えられ、頻回な歩行訓練（推奨度A・エビデンスレベル高）などが更新されたが、装具療法の項は改訂項目に含まれておらず、2021の推奨が現行版（第3版）の構成に残ることを公式の改訂項目 PDF の目次と本文で確認した。同 PDF の歩行訓練の解説には、機能的電気刺激の効果は短下肢装具と同等である旨の記載がある。既存カード NP-002 は長下肢装具による歩行訓練の1枚で、本カードは短下肢装具の選択の考え方に限った。装具の種類ごとの構造や継手の詳細は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 義肢、装具、支援機器、自助具等
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: DP-006
  domain: DP
  subdomain: 小児・疾患別
  assertion:
    plain_statement_ja: 二分脊椎症（脊髄髄膜瘤）児の歩行能力の見通しは、麻痺のレベルによって大きく異なる。Hofferらの報告（1973、56例）では、胸髄レベルの例では歩行を獲得した例はなく、仙髄レベルの例では全例が歩行した。腰髄レベルの40例（上位21例・下位19例）では、地域歩行者（屋内外を歩く）が14例、家庭内歩行者（屋内のみ歩く）が5例で、残りの21例は車椅子による移動（19例）か、訓練の場面でのみ歩く非機能的歩行（2例）であった。このように歩行能力は、地域歩行・家庭内歩行・非機能的歩行・非歩行の水準で表される。理学療法ガイドライン第2版の小児の章では、二分脊椎症について歩行可能な児と歩行困難な児に分けてクリニカルクエスチョン（CQ）を置き、ハンドリング、ポジショニング・姿勢保持具の使用、装具療法、立位保持具や歩行器などの支援機器、電動車いすなどのパワーモビリティ機器、家族支援、多職種連携などを検討の対象としている。移動手段の目標は損傷レベルに応じた歩行能力の見通しに基づいて設定し、装具と車椅子を使い分けることが理学療法の組み立ての土台になる。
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
    corroboration: SRC-6790（Hoffer MM, et al. Functional ambulation in patients with myelomeningocele. J Bone Joint Surg Am. 1973;55(1):137-148）による。麻痺レベルと歩行能力の関係（胸髄レベルでは歩行なし、仙髄レベルでは全例歩行、腰髄レベルでは地域歩行14例・家庭内歩行5例・車椅子19例・非機能的歩行2例）は同論文の抄録で確認した
  uncertainty: 出典内の位置：理学療法ガイドライン第2版 第4章「小児理学療法ガイドライン」の二分脊椎症の項（CQ1が歩行可能な児、CQ2が歩行困難な児を対象とする。Mindsガイドラインライブラリの公開ページでCQ文を確認した）。各CQへの推奨文・ステートメントの内容そのものは書籍本文が公開されておらず確認できなかったため、本カードでは推奨の方向や強さには触れていない。Hofferらの分類の水準名（地域歩行者・家庭内歩行者・非機能的歩行者）は抄録の用語（community ambulators、household ambulators、non-functional ambulators）に基づく。Hofferらの対象は1973年当時の56例であり、現在の治療環境での割合をそのまま示すものではない。損傷レベルの細かな分類（Sharrard分類など）と装具の種類ごとの対応は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: DP-008
  domain: DP
  subdomain: 小児・疾患別
  assertion:
    plain_statement_ja: 骨形成不全症は、軽微な外力でも骨折を繰り返す易骨折性を特徴とする疾患で、日本では指定難病（告示番号274）に指定されている。理学療法ガイドライン第2版の小児の章では、骨形成不全症について2つのクリニカルクエスチョン（CQ）を置いている。1つは粗大運動発達の障害のある児を対象とし、ハンドリングによる介入、筋力増強トレーニング、装具療法、ポジショニング、姿勢保持具の使用、トレッドミルトレーニング、全身振動療法、家族支援、多職種連携、電動車いすなどを検討の対象とする。もう1つは脊柱側弯や四肢関節の屈曲拘縮、脚長差などの変形・拘縮を呈する児を対象とし、関節可動域運動やストレッチングを含む介入を検討の対象とする。日常生活では、重症度に応じて、骨に負荷がかかるスポーツ（柔道やラグビーなど）を避けることや、他者との接触による転倒を防ぐことが必要とされ、歩いて登校できないほどの重症例では校内の移動への配慮が求められる。理学療法は、骨折のリスクに配慮しながら運動機能と移動・姿勢を支援する位置づけで行う。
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
    corroboration: SRC-6791（難病情報センター「骨形成不全症（指定難病274）FAQ」。学校生活での注意点として、骨に負荷がかかるスポーツを避けること、接触による転倒防止、重症例での校内移動への配慮が本文に記載されている）および SRC-1845（厚生労働省の指定難病274の診断基準等。指定難病であることと易骨折性を含む診断基準は既存カード BD-017 が同出典に基づく）
  uncertainty: 出典内の位置：理学療法ガイドライン第2版 第4章「小児理学療法ガイドライン」の骨形成不全症の項（CQ1が粗大運動発達障害のある児、CQ2が変形・拘縮を呈する児を対象とする。Mindsガイドラインライブラリの公開ページでCQ文を確認した）。各CQへの推奨文・ステートメントの内容は書籍本文が公開されておらず確認できなかったため、本カードはCQで検討される介入の範囲と、難病情報センターFAQの日常生活上の注意点に限っており、個別の介入が推奨されるかどうか（効果の主張）は述べていない。疾患の診断基準そのものは既存カード BD-017（主出典 SRC-1845）が扱うため、本カードでは繰り返していない。個別の運動の強度や骨折時の対応は本カードでは扱わない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 疾患、障害
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: DP-009
  domain: DP
  subdomain: 老年・予防
  assertion:
    plain_statement_ja: 高齢者の転倒予防は、介護予防マニュアル第4版では第2章「運動器の機能向上マニュアル」の枠組みで扱われる。まず基本チェックリストで「この1年間に転んだことがあるか」「転倒に対する不安は大きいか」を含む運動器の状態を把握して転倒のリスクを評価し、そのうえで下肢の筋力やバランスを維持・向上させる運動と、生活環境の調整を組み合わせて進める。理学療法では、この評価と介入の組み立てが、フレイルやロコモティブシンドロームなどの評価と対になる予防の実践となる。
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
    corroboration: null
  uncertainty: 出典内の位置：介護予防の定義と環境調整を含む考え方は序章「介護予防マニュアルについて」、転倒予防を含む運動器のプログラムは第2章「運動器の機能向上マニュアル」。同マニュアルに基づく転倒予防の枠組みは看護の AG-004 も扱っており、本カードは理学療法の評価・介入の組み立てに焦点を置いたものである。関連する評価のカードとして DP-002（改訂J-CHS基準によるフレイルの判定）と DP-004（ロコモ度テスト）がある。運動器の機能向上プログラムの個別の運動種目（筋力トレーニング・バランス運動等の構成）は ET-006 の範囲とし、本カードでは繰り返していない。運動の実施・中止に関する数値基準（血圧・脈拍等）も同マニュアルにあるが、本カードでは扱っていない。
  curriculum:
    kokushi: PT国試R6 専門分野 Ⅳ 理学療法治療学 保健、予防
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PM-002
  domain: PM
  subdomain: 職業倫理
  assertion:
    plain_statement_ja: 日本理学療法士協会の倫理綱領は、理学療法士の社会的な信頼の確立と、職能団体である協会が公益に資することを目的として定められ、9つの項目からなる。理学療法士は、全ての人の尊厳と権利を尊重し、国籍、人種、民族、宗教、文化、思想、信条、家柄、社会的地位、年齢、性別などにかかわらず全ての人に平等に接し、対象者に接する際には誠意と謙虚さを備え、責任をもって最善を尽くす。業務上知り得た個人情報については秘密を守り、情報の発信や公開には細心の注意を払う。専門職として生涯にわたり研鑽を重ね、関係職種とも連携して質の高い理学療法を提供し、後進の育成と理学療法の発展、普及・啓発に寄与する。不当な要求・収受は行わず、国際社会の保健・医療・福祉の向上のために知識・技術・経験を可能な限り提供し、国の動向や国際情勢を鑑み、関係機関とも連携して理学療法の適用に努める。
    condition:
      region: 日本
      対象: 理学療法士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6701
    source: 公益社団法人日本理学療法士協会. 倫理綱領. 平成30年3月4日制定、令和元年7月7日改訂・施行
    doi: null
    pmid: null
    pmcid: null
    url: https://www.japanpt.or.jp/pt/announcement/pt/ethics/
    source_license: 協会の公表資料（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6700（理学療法士業務指針。守秘義務の根拠法令として理学療法士及び作業療法士法第16条と刑法第134条を挙げる点の確認）による
  uncertainty: 出典内の位置：倫理綱領の序文（目的）と9項目の本文。協会ホームページ「理学療法士の倫理に関する取り組み」のページ本文で9項目と令和元年7月7日施行を確認し、各項目の解説付きPDFでも同じ9項目を確認した（制定・改訂の日付は解説付きPDFの末尾の記載による）。対象者への説明と自己決定の尊重は、解説付きの第1項目の解説（対象者の自律的な意思、自己決定を十分に尊重し、その時その人にとって最良のものになるよう支援する）による。守秘の根拠法令は、解説付きの第4項目の解説と理学療法士業務指針（SRC-6700）第3章2が、理学療法士及び作業療法士法第16条と刑法第134条を挙げている。業務指針は倫理綱領（令和元年）を基礎として策定された文書であり、責務（人間の尊厳と権利の尊重、平等、研鑽）と守秘義務の内容は綱領と一致する。条文の文言そのものは写さず、項目の内容を自作の文で要約した。
  curriculum:
    kokushi: PT国試R6 理学療法管理学 職業倫理
    core_curriculum: null
  publication_info:
    created: '2026-12-07'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## §3 未解決事項


### パートA（BS・PM）

- BS-005：理学療法ガイドライン第2版の「ガイドラインを読むための用語と解説」の章（書籍本文）に、根拠に基づく理学療法の進め方や用語の定義があれば、書籍を所蔵する登録側でその本文を確認のうえ、改めて起票できる可能性がある。本パートでは公開範囲で本文を確認できなかったため未解決として残す。
- SRC-6700（理学療法士業務指針）の版の扱い：協会ホームページ掲載の PDF には「2022年4月1日制定」と、附則に「条文の一部修正および追記を行い、令和8年4月4日より施行する」旨の記載がある。取り込み時点（2026-12-07）では令和8年4月4日は経過しているため現行の公表版として扱ったが、修正・追記の具体的な範囲は PDF 内では特定できなかった。登録時に協会の公表情報で改定の履歴を確認されたい。
- core_curriculum は2件とも null とした。日本理学療法士協会のモデル・コア・カリキュラムについて、番号と短い項目名を原典で確認できなかったためで、確認できれば後から付ける（PT1 と同じ扱い）。
- kokushi の大項目名（理学療法の範囲、職業倫理）は、分割案の被覆表が理学療法士国家試験出題基準・令和6年版の対応表で確認した表記に基づく。PT1 のパートAが同出題基準の原典 PDF を通読して大項目を確認した実績があるが、本パートでは原典 PDF の再通読はしていない。登録時に原典で最終確認されたい。

### パートB（KN・AS）

- KN-003：Perry ら（1995）の境界値（毎秒0.4メートル、0.8メートル）は、原著の本文ではなく Bowden ら（2008）の本文に Perry 分類として明記された値と Perry 原著の抄録で確認した。原著の本文（Stroke 誌掲載版）が読める機会があれば、境界値と6段階の歩行ハンディキャップ分類の本文照合を追加すること。
- KN-003：横断歩道の毎秒1.2メートルは英国・米国の前提である。日本の信号機の青時間の前提速度を公的資料で確認できれば、日本向けの目安として差し替えるか併記すること（今回は日本の前提としては書いていない）。
- AS-007：慢性疼痛診療ガイドラインのライセンス表示は、公開 PDF の奥付範囲では CC 等の表示を確認できなかったため RESTRICTED とした。書籍版の奥付で表示を再確認すること。
- 全件：core_curriculum は、日本理学療法士協会のモデル・コア・カリキュラムの原典で番号と項目名を確認できなかったため null とした。原典が確保できれば記入すること。
- KN-002・AS-008：成書の本文が図書館等で確保できた場合は、版・頁を記録して3点の再判定を行うこと。AS-006 は、出題基準側の数え方の扱いが登録側で変わらない限り、成書が読めても再判定の対象にならない。

### パートC（ET・PA・LF・AT）

- PA-004：分割案の候補文「腰痛への牽引は推奨されていないこと」は、腰痛診療ガイドライン2019の本文とそのままでは一致しない（形式上の推奨度は2＝行うことを弱く推奨する、合意率80％。一方で推奨の強さの判定は「明確な推奨ができない」、解説の結論は「推奨するのに十分なエビデンスを提供していない」）。本パートでは両方を併記したが、登録側で候補文の側の修正が必要かどうか判断されたい。
- ET-005・PA-003：理学療法ガイドライン第2版の書籍本文の照合が残る。ET-005 の背部（非特異的腰痛）の条件付き推奨は査読論文経由、PA-003 の各 CQ は CQ 一覧（Minds）までの確認であり、取り込み前に書籍本文で推奨文を照合されたい。ET-005 の頸部 CQ1 は協会公開のパブリックコメント原稿で確認しており、刊行版との差異の有無も併せて照合されたい。
- AT-003：褥瘡予防・管理ガイドライン第5版 CQ6・CQ7 の推奨文の本文照合が残る。推奨の方向が確認できれば、クッションの有用性の主張を1枚に足せる。
- AT-004：装具療法の推奨文は総説の引用経由で確認した。改訂2025で装具療法が差し替え対象外であることは公式改訂項目 PDF で確認済みだが、書籍（第3版）本文での逐語照合は未了である。
- LF-004：理由書の記載の枠組みは自治体の手引き（国通知の引用・様式の転載）経由の確認である。国の通知（住宅改修費の支給に関する通知）そのものの原文照合が残る。
- core_curriculum は8件とも null とした。日本理学療法士協会のモデル・コア・カリキュラムの番号と短い項目名を原典で確認できれば差し替えられたい。

### パートD（MS）

- 理学療法ガイドライン第2版（SRC-5901）の推奨文・ステートメントの本文は、第13章（前十字靱帯損傷）・第15章（足関節捻挫）・第9章（投球障害肩・肘）・第5章（頸部機能障害）のいずれについても、公開範囲（Minds の CQ 一覧、医学書院の書籍紹介ページ）では確認できなかった。MS-006〜MS-008 は CQ の構成と、本文で確認した裏づけ資料に基づく範囲に主張を限ってある。取り込み前に書籍本文で各 CQ の推奨の向き・強さと照合すること。
- ACL 診療ガイドラインの第4版は、日本整形外科学会のサイトでパブリックコメント募集用原稿が公開された段階であり（検証メモ参照）、刊行されたら MS-005 の主出典の差し替えと推奨の再照合が要る。
- SRC-6754（Cools ら、2007）の PMID は作成時に未照合だったが、独立検証で PubMed により 17606671 を確認し、出典表に記入した。DOI（10.1177/0363546507303560）と書誌は Crossref 相当の掲載情報で確認済み。
- kokushi は PT1 の MS カード（MS-001〜MS-004）と同じ大項目表記（専門分野 Ⅳ 理学療法治療学 疾患、障害）で統一した。出題基準・令和6年版の原典での個別の再照合は登録側に委ねる。
- core_curriculum は4件とも null。協会のモデル・コア・カリキュラムの番号・項目名を原典で確認できれば追記する（PT1 でも全件 null のままである）。

### パートE（NP・CP）

- NP-005：デュシェンヌ型筋ジストロフィー診療ガイドライン2014（SRC-6772）の書籍本文の逐語照合が未実施。主張の数値・目標は Birnkrant ら（2018、part 1・part 2）で確認した範囲に限った。国内ガイドラインの改訂版が刊行されたら、版を差し替えて数値を再照合すること。
- NP-007：脳卒中治療ガイドライン2021〔改訂2025〕（SRC-4431）の痙縮の項（p.275-277）の書籍本文の逐語照合が未実施。推奨文は改訂2025の該当ページを引用した講演資料で確認した。PT1 の NP-001・NP-002・PA-001 と同じく、登録側で本文照合のうえ細部を見直されたい。
- CP-003：2025年改訂版心不全診療ガイドライン（SRC-6774）の公式PDFの本文抽出ができず、運動療法の推奨文（p.183）は二次資料の引用で確認した。公式PDF・書籍での逐語照合が要る。
- CP-004：腎臓リハビリテーション診療ガイドライン改訂第2版（SRC-6775、2026）の本文照合が未実施。CQ の推奨文と運動プロトコールの数値は2018年版（SRC-6776）に基づくため、改訂第2版で推奨の向きや数値が変わっていないかを確認すること。
- 全件：core_curriculum は、理学療法士のモデル・コア・カリキュラムの番号と項目名を原典で確認できなかったため null とした。原典が入手できたら追記すること。
- 全件：国家試験の問題と正答による裏づけは本パートでは行っていない（ガイドライン等の本文で確認できる範囲に限って作成したため）。必要なら第59回以降の理学療法士国家試験の問題と正答で裏づけを追加すること。

### パートF（DP）

- DP-006・DP-008：理学療法ガイドライン第2版の二分脊椎症・骨形成不全症の各CQに対する推奨文・ステートメントの本文は、書籍が公開されていないため照合できていない。両カードとも推奨の方向・強さには触れていないが、取り込みの前に書籍本文での照合が要る（PT1の BS-002・BS-003 と同じ留保）。
- DP-008：SRC-1845（厚生労働省の指定難病274の診断基準等）の GOV_JP としての区分は、既存カード BD-017 の uncertainty でも「要最終確認」とされている。本カードでは裏づけとしてのみ用い、主張の主根拠にはしていない。
- DP-009：介護予防マニュアル第4版の第2章本文のうち、転倒予防に直接関わる記載範囲（基本チェックリストの運動器項目と運動・環境調整の組み合わせ）は AG-004 の検証で確認済みの範囲に基づく。個別の運動プログラムの数値（頻度・強度等）は本カードでは扱っておらず、ET-006 との重複を避けた。
- 全件：core_curriculum は、理学療法士協会のモデル・コア・カリキュラムの番号と項目名を原典で確認できなかったため null とした。

## §4 作らなかった候補


### AS-006 の3点の組み方（先に示すもの）

依頼文の指示による組み方で1点ずつ本文を確認した結果、3点は組めなかったため AS-006 は作らない（欠番）。

| 点 | 組み方の指定 | 確かめた資料と本文での確認結果 | 判定 |
|---|---|---|---|
| 1点目 | 原典の成書の本文（Daniels & Worthingham の筋力テスト） | Daniels & Worthingham の成書（新・徒手筋力検査法の原著）そのものの本文は、公開範囲では読めなかった。読めたのは二次資料だけである。McGraw-Hill の教育サイトに載る徒手筋力テストの章の抜粋には Daniels らの段階表（5は最大抵抗に抗して保持、4は中等度抵抗、3は重力に抗して保持、2は重力を除いた全可動域、1は触知できる収縮のみ、0は収縮なし）が本文として載るが、これは Daniels 原典ではなく別の教科書の章であり、原典の本文として数えることはできない。Physiopedia の解説ページも同様に二次的な解説で、成書の本文ではない。 | 不成立（原典の本文を読めていない） |
| 2点目 | 出題基準の項目の一覧（理学療法評価学の心身機能・身体構造に MMT が項目として載ること） | 理学療法士・作業療法士国家試験出題基準・令和6年版の本文（厚生労働省公表 PDF）を全文で確かめた。理学療法評価学の大項目3「心身機能、身体構造」の中項目 F「運動」の小項目 f は「筋機能（筋力、持久力、協調性）」であり、「徒手筋力テスト」「MMT」の語は出題基準の本文のどこにも載っていない（全文検索で該当なし）。したがって、MMT が項目として載るという形では確認できない。なお CLAUDE.md §4 では、出題基準はカードの内容が項目の一覧そのものであるときだけ1点と数える決まりでもある。 | 不成立（項目名として載っていない） |
| 3点目 | 国家試験の問題と正答で段階づけが問われていること | 成立する分は確認できた。第59回理学療法士国家試験（2024年実施）では、午前問8で Daniels らの徒手筋力テストの実施方法が、午後問2で肩関節屈曲の段階3の測定時の代償が問われ、厚生労働省の正答値表で正答は午前問8が4、午後問2が4であることを確認した。第60回（2025年実施）午前問1でも Daniels らの徒手筋力テストが問われている。採点除外を示す空欄はこの2問にはなく、正答の訂正も確認されなかった。問題文と選択肢は写していない。 | 成立（ただし1点のみ） |

結論：3点のうち成立は国試の1点だけで、原典の本文と出題基準の項目掲載の2点が本文で組めない。依頼文の「組めなければ作らない」に従い、段階の判定文を二次資料から転記・要約して作ることはしない。

### パートA（BS・PM）

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| BS-005 根拠に基づく理学療法の進め方（臨床疑問の定式化、文献検索と批判的吟味、患者の価値観と臨床経験の統合） | 作らなかった。確かめた資料：(1) 理学療法ガイドライン第2版（SRC-5901）の医学書院の書籍紹介ページ。本文として読めるのは序文と「作成経過について」で、そこでは Minds の作成方法に準じたこと、修正デルファイ法で CQ を決めたこと、検索式の提出とフィードバック、推奨文とステートメントの2形式でまとめたことが述べられるが、これはガイドラインの作り方の経過であり、臨床家が臨床疑問を定式化し、文献を批判的に吟味し、患者の価値観と自らの臨床経験を統合して目の前の対象者へ適用する、という実践の手順の記述ではない。目次には総論にあたる章がなく、疾患・領域別の21章のみである（作成経過には「ガイドラインを読むための用語と解説」を作った旨があるが、その本文は公開範囲では読めなかった）。(2) Sackett らの BMJ 1996 年の論説（Evidence based medicine: what it is and what it isn't）の全文。根拠に基づく医療の定義と、個々の臨床経験と系統的な研究による最良の外部エビデンスを統合すること、患者の置かれた状況・権利・意向への配慮は本文で確認できたが、臨床疑問の定式化から検索、批判的吟味、適用、評価へ進む手順そのものはこの論説には書かれていない。(3) 日本理学療法士協会の理学療法士業務指針（SRC-6700）。科学的根拠の啓発や研鑽、臨床研究への取り組みは責務として述べられるが、根拠に基づく実践の手順の記述はない。足りない点：理学療法の実践の手順として、定式化・検索・批判的吟味・統合（患者の価値観と臨床経験）・適用を一続きに述べた一次資料（ガイドライン・協会文書・原著）の本文を確認できなかったため、依頼文の決まり（本文で確認できない場合は作らない）により作らない。BS-003（ガイドラインの推奨の読み方）との役割分け以前の問題として、手順の主張そのものを固定できなかった。 |

### パートB（KN・AS）

| 候補 | 確かめた資料 | 足りない点 |
|---|---|---|
| KN-002 運動学習の原理 | 成書2点の見込みとして、編者の異なる運動学習・運動制御の成書（Schmidt & Lee の運動学習の成書、Shumway-Cook & Woollacott の運動制御の成書）を当たったが、いずれも本文を公開範囲で読めず、版と頁を本文で確かめられなかった。国試の1点は確認できた。第59回午後問74で運動学習が問われ（正答5、厚生労働省正答値表で確認、採点除外なし）、第56回共通午前問74では遂行の知識（KP）が問われていることも過去問のまとめで見たが、公式の正答での再照合までは行っていない。原著論文では Winstein & Schmidt（1990）の結果の知識の頻度と保持に関する抄録と、Kleim & Jones（2008）の経験依存性可塑性の抄録を確認したが、分割案の見込み（結果の知識と遂行の知識、分散・集中練習、保持と転移の全体）をこの2点の抄録だけでまかなうことはできず、効果の主張に当たる部分も含むため論文への置き換えもしなかった。 | 成書2点の本文（編者の異なる2冊で、KR と KP の区別、分散練習と集中練習、保持と転移が同じ内容で書かれていることの本文確認と版・頁）。これが読める形で確保できれば、国試の1点と合わせて3点が組める。 |
| AS-006 徒手筋力テスト（MMT）の段階づけ | §(c) のとおり。原典の成書の本文、出題基準・令和6年版の本文、第59回・第60回の問題と厚生労働省正答値表を確かめた。 | 原典（Daniels & Worthingham）の本文の確保と、出題基準に MMT の項目掲載がないことの扱い（現行の出題基準では「筋機能」の小項目までしか載らない）。2点目を指定の形で数える根拠がない限り、成書の本文が読めても指定の3点にはならない。 |
| AS-008 基本動作の評価 | 成書2点の見込みとして理学療法評価の成書を当たったが、本文を公開範囲で読めるものがなく、寝返り・起き上がり・立ち上がり・移乗について、自立度と介助量とできない理由を分けて把握するという主張が2冊で同じ内容で書かれていることを本文で確かめられなかった。PT1 で作成済みの LF-001（Barthel Index）と AS-004（Timed Up and Go）は活動レベルの尺度であり、基本動作そのものの観察評価の裏づけにはならないため流用しなかった。国試では基本動作を扱う実地問題が毎回出ることは過去問一覧で見たが、特定の回の問題と正答を公式資料で特定する照合までは行っていない。 | 成書2点の本文（編者の異なる理学療法評価の成書で、対象の4動作と把握の分け方が一致することの本文確認と版・頁）と、それに対応する国試1点の公式照合。 |

### パートC（ET・PA・LF・AT）

本パートの担当8件は全件作成した。ただし、次の範囲は「候補の一部として作らなかったもの」として欠番扱いではなく主張の範囲外とし、理由をここに残す。

| 分割案の候補 | 作らなかった範囲と理由（確かめた資料と足りない点） |
|---|---|
| ET-005 徒手療法（関節モビライゼーション）の位置づけ | 腰椎椎間板ヘルニアに対するモビライゼーションまたはマニピュレーション（第6章 背部 CQ2）の推奨の方向は作らなかった。CQ の存在は Minds の CQ 一覧で確認したが、推奨文の本文（協会のパブリックコメント原稿等）を本作業で特定できず、方向を断定できないため。頸部 CQ1 と非特異的腰痛の範囲でカードを作成した。 |
| PA-003 超音波療法の位置づけ | 理学療法ガイドライン第2版の各 CQ（肘・手・足・投球障害）における超音波療法の推奨の強さ・方向は書かなかった。CQ の構成は Minds の CQ 一覧で確認したが、各 CQ の推奨文は書籍本文で照合できなかったため。カードは「病態ごとに CQ で個別に検討される」という位置づけと、本文を確認できた腰痛への評価（SRC-1789）に限った。 |
| LF-003 移乗・移動の介助と移動支援 | 分割案の想定構成（成書2点＋国試の正答1点）では作らなかった。編者・出版社の異なる理学療法の成書2点について、移乗介助の本文（版と頁）を本作業で確認できず、3点確認の教科書構成が組めなかった。代わりに、本文を確認できた厚生労働省の腰痛予防対策指針（SRC-6730）を主出典とし、第59回国試の正答（SRC-6731）を裏づけとする構成で、指針が扱う範囲（方法の選択と介助者の腰痛予防、作業標準）に限って作成した。 |
| AT-003 車椅子のシーティング | 褥瘡予防・管理ガイドライン第5版 CQ6・CQ7 の推奨の方向・強さは書かなかった。第5版の版と CQ の設定は出版社・書誌情報で確認したが、推奨文は書籍本文で照合できなかったため。カードは CQ の設定範囲と補装具告示（SRC-5963）の構成要素に限った。 |

### パートD（MS）

本パートの担当候補（MS-005〜MS-008）は4件すべて作成した。ただし、次の部分は本文で確認できる資料が確保できず、カードに含めなかった（番号の欠番はない）。

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| MS-005 のうち、週数で区切る段階的プロトコル（術後週数ごとの可動域・荷重・運動種目の数値） | ACL 診療ガイドライン2019（改訂第3版）本文（Minds 掲載 PDF）を確認したが、同ガイドラインは CQ 形式で段階表を持たず、週数ごとの数値は示されていない。施設のプロトコル資料はウェブ解説に当たり、3点確認の点に数えられないため作らなかった。 |
| MS-006 のうち、急性期プロトコルの名称と期間（PEACE & LOVE 等の手順、固定期間・荷重開始時期の数値） | 確かめた資料は理学療法ガイドライン第2版第15章の CQ 一覧、Vuurberg ら（2018、SRC-1974）の抄録、Hupperets ら（2009、SRC-6752）の本文。急性期手順の名称や期間の数値はこの範囲では特定できず、カードは機能的治療への移行という方向性までに限った。 |
| MS-007 のうち、段階的投球プログラム（投球の段階、距離、球数） | 理学療法ガイドライン第2版第9章は CQ10 件超の構成まで確認できたが推奨本文は未公開で、段階的投球プログラムの数値を本文で示す臨床研究・公的評価を本検証では確保できなかった。プログラムの数値は創作せず作らなかった。 |

### パートE（NP・CP）

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| CP-005 周術期の理学療法（術前の呼吸訓練と、術後の早期離床・呼吸合併症の予防） | 依頼で主出典に指定された理学療法ガイドライン第2版（SRC-5901）には、周術期を扱う章がないことを確かめた。医学書院の公式書籍ページに掲載された序文によれば、第2版が扱うのは41の疾患・領域（脳卒中、脊髄損傷、筋萎縮性側索硬化症、脊髄小脳変性症、パーキンソン病、脳性麻痺、低出生体重児、二分脊椎症、骨形成不全症、デュシェンヌ型筋ジストロフィー、頸部機能障害、腰椎椎間板ヘルニア、非特異的腰痛、腰部脊柱管狭窄症、肩関節周囲炎、上腕骨外側上顆炎、肘部管症候群、投球障害肩、投球障害肘、橈骨遠位端骨折、手指屈筋腱損傷、関節リウマチ、手根管症候群、大腿骨近位部骨折、変形性股関節症、寛骨臼大腿骨症候群（原文ママ）、鼡径部痛症候群、変形性膝関節症、膝蓋大腿関節症、前十字靭帯損傷、アキレス腱障害、足関節捻挫、大血管疾患、心不全、慢性閉塞性肺疾患、間質性肺疾患、人工呼吸器管理、糖尿病、軽度認知障害、フレイル、地域理学療法）で、周術期の領域は含まれない。大血管疾患や人工呼吸器管理の章に術前・術後の理学療法が部分的に含まれる可能性は否定できないが、本文が公開されておらず、どの章のどの範囲が周術期に当たるかを本文で確かめられなかった。代替の主出典候補として、教科書『内部障害理学療法学 第2版』（医学書院、標準理学療法学シリーズ）に「胸腹部外科周術期」の章（術前・術後の理学療法の評価と治療）があることは目次で確かめたが、目次は3点確認に数えられず、本文を読んで版と頁を書ける形での確認と、独立した2点目・3点目（成書・国家試験の問題と正答等）の組み立てが本パートでは完了しなかった。以上により、3点を組める形にならないため作らない。番号 CP-005 は欠番とする。看護の AD-004（周術期の観察）とは役割を分けるという分割案の方針自体は維持し、再挑戦する場合は上記の教科書の本文確認から始めること。 |

### パートF（DP）

| 分割案の候補 | 理由（確かめた資料と足りない点） |
|---|---|
| DP-007 低出生体重児の発達支援（NICU退院後の発達フォローアップの枠組みと、理学療法の関わり） | 確かめた資料：(1) ハイリスク児フォローアップ研究会の健診プロトコールは、二次資料（甲南女子大学リポジトリ収載の博士論文『極低出生体重児の発達に関する臨床心理学的研究』、助産雑誌60巻2号「退院後のフォローアップ」の抄録）経由では内容を確認できた（健診時期は乳児健診4・7・10か月、修正1歳6か月、3歳、6歳、小学3年生（9歳）をキー年齢とし、修正1歳6か月・3歳で新版K式発達検査、6歳・9歳で知能検査を行う枠組み）。しかしプロトコール原典（三科潤ほか、周産期医学 2000;30(10):1263-1272）は有料閲覧で本文を読めず、研究会公式サイトの健診スケジュール説明ページはウェブ解説であり、CLAUDE.md §4の数え方では点に数えられない。(2) 地方自治体の公表資料（広島県の「退院後のフォローアップ」説明資料、東京都保健医療局のNICU退院児向け冊子）本文は読めたが、いずれも保護者向けの一般的な説明で、理学療法の関わりを本文で確かめられる水準の記述がなかった。(3) 理学療法ガイドライン第2版の小児の章には低出生体重児のCQが6件あるが、対象はNICU入院中の呼吸障害・姿勢運動・哺乳への介入であり、分割案の範囲である「退院後のフォローアップ」とは場面が異なるため、範囲をずらしての起票はしなかった。足りない点：退院後フォローアップの枠組み（キー年齢・評価内容）と理学療法の関わりを、本文を読める学会・公的資料（プロトコール原典、厚生労働科学研究報告書等）で確認すること。確保できれば次回に起票できる。番号は欠番とする。 |

## §5 納品前検証の記録（作成時）


### パートA（BS・PM）

- 出典の重複確認：新規割り当ての前に `data/sources/sources.yaml` を書名・団体名で検索した。理学療法ガイドライン第2版は SRC-5901、理学療法士及び作業療法士法は SRC-5900 として登録済みのため再利用した（理学療法ガイドライン第2版は本パートでは主出典に使わなかった）。理学療法士業務指針、日本理学療法士協会の倫理綱領、同協会の「理学療法とは」のページは登録がなかった（登録があるのは日本柔道整復師会の柔道整復師倫理綱領のみで、別団体の別文書）ため、指定範囲 SRC-6700〜6709 の先頭から SRC-6700〜6702 を新規に割り当てた。PT1 の出典表（`~/workspace/PT1_physical_therapy.md` §1）とも DOI・PMID・書名で照合し、重複はない（本パートの新規出典はいずれも DOI・PMID を持たない）。
- BS-004 の主出典の変更について：分割案の主出典候補は理学療法ガイドライン第2版の総論だったが、医学書院の書籍紹介ページで目次を確認したところ、同書は「策定にあたって」と疾患・領域別の21章からなり、総論にあたる章はない。理学療法の範囲の広がり（予防・健康増進・介護予防を含む実践の範囲）を本文で述べる協会の一次資料として、理学療法士業務指針（協会ホームページ掲載 PDF）の本文を通読し、第4章1の領域の列挙と予防・健康増進の定義、第4章3の保険外の実践の範囲、第3章1の業務範囲の拡大の記述を確認して主出典とした。本文で確認できた範囲だけを主張に書いた。
- BS-004 の裏づけ：協会ホームページ「理学療法とは」（https://www.japanpt.or.jp/about_pt/therapy/）の本文を読み、「理学療法の対象」で対象が予防対策やメタボリックシンドロームの予防など健康な人々へ広がりつつあること、「理学療法を受けるには」で介護予防事業への案内があることを確認した。ウェブ解説は3点確認の点には数えないため、あくまで裏づけとして出典表に分け、主出典は業務指針の本文とした。
- PM-002：協会ホームページ「理学療法士の倫理に関する取り組み」（https://www.japanpt.or.jp/pt/announcement/pt/ethics/）の本文で、倫理綱領の序文と9項目、令和元年7月7日施行を確認した。あわせて同ページからリンクされる解説付き PDF（倫理綱領・解説付き）の本文を読み、第1項目の解説（自己決定の尊重）、第4項目の解説（守秘の根拠として理学療法士及び作業療法士法第16条と刑法第134条）、末尾の制定・改訂の日付（平成30年3月4日制定、令和元年7月7日改訂）を確認した。理学療法士業務指針が倫理綱領（令和元年）を基礎として策定されたことも業務指針の序文で確認した。最新版の確認：2026-12-07 の時点で協会ホームページに掲載されている綱領はこの令和元年改訂のもので、それより新しい改訂は確認できなかった。
- 理学療法ガイドライン第2版の最新版の確認：医学書院の書籍紹介ページでは第2版（2021年10月発行、ISBN 978-4-260-04697-8）が現行で、正誤表の更新が2025年5月26日にあったことが示されるが、第3版の刊行は確認できなかった。書誌は PT1 の SRC-5901 の登録と一致する。
- 効果の主張は本パートの2件とも含んでいない（範囲と倫理の記述のみ）。
- 形式の点検：カードは PT1 のカード形式（assertion は対象形式、provenance、uncertainty、curriculum、publication_info）にそろえ、condition.region は「日本」、対象は「理学療法士の学生」、created は '2026-12-07'、status は draft とした。YAML 部分は組み立て後に PyYAML でパースし、2件とも読み込めること、condition.region・対象・created・status が全件そろっていることを確認した。

### パートB（KN・AS）

- 出典の重複確認：sources.yaml 全体と PT1 の出典表を、DOI（10.1161/01.STR.26.6.982、10.1177/1545968308318837、10.1016/j.jth.2017.02.009）と PMID（7762050、18971382、28702358）で照合し、いずれも既存登録はなかった。慢性疼痛診療ガイドラインも既存登録はなかった。新規番号は SRC-6710〜6713 を使用し、SRC-6714〜6729 は未使用とした。
- 書誌の確認：Perry らと Bowden らは PubMed の書誌（誌名・年・巻号・頁・DOI・PMID）で、Bowden らは PMC の著者原稿本文でも確認した。Webb らは PMC の本文で著者・誌名・年・頁・PMCID・PMID と CC BY 4.0 の表示を確認した（そのため legal_basis F、source_class OPEN とした）。慢性疼痛診療ガイドラインは公開 PDF の表紙・奥付相当部分と本文（B．診断・評価の各 CQ）で、監修・編集・発行年（2021）・発行元を確認した。
- 数値の一致：KN-003 の速度区分（0.4、0.8）は Bowden らの本文と抄録の両方で一致し、横断歩道の 1.2 は Webb らの本文と抄録で一致した。AS-007 には疾患で値が変わる数値（MCID 等）を入れていない。
- 国試の確認：第59回の正答は厚生労働省の正答値表（公式 PDF）で午前問8が4、午後問2が4、午後問74が5であることを直接確認した。対象の各問に採点除外を示す空欄はなかった。問題文・選択肢は成果物のどこにも写していない。
- 出題基準の確認：令和6年版の本文 PDF を全文検索し、「徒手筋力」の語がないことと、理学療法評価学の心身機能、身体構造の中項目 F の小項目 f が「筋機能（筋力、持久力、協調性）」であることを確認した。kokushi の値は PT1 の記法に倣い、出題基準の大項目名で記した。
- 形式の確認：カードは PT1 の形式（assertion は対象を plain_statement_ja 内に持ち、condition は region と対象のみ、ライセンス3欄と書誌は provenance 内、status 等は publication_info 内）に倣った。condition.region は「日本」、対象は「理学療法士の学生」、created は '2026-12-07'、status は draft とした。YAML のプレーンな値に「 #」を含む表記はない。
- 作成と検証の分離：本パートの検証は上記の原典照合によるもので、内容の専門家監修（verifier）は未実施であり、全件 draft のままである。

### パートC（ET・PA・LF・AT）

- 版の確認結果：
  - 理学療法ガイドライン第2版（SRC-5901）：PT1 で登録済みの書誌（医学書院、2021、ISBN 978-4-260-04697-8）を再利用し、Minds ガイドラインライブラリの CQ 一覧（全21章）が同版のものであることを確認した。
  - 腰痛診療ガイドライン2019 改訂第2版（SRC-1789）：Minds 掲載の本文 PDF で CQ3 の推奨表と牽引・超音波の解説、投票結果まで本文を確認した。新版の公表は確認できなかった。
  - 介護予防マニュアル第4版（SRC-5834）：令和4年3月版が現行であること、第2章の本文（プログラムの実施の節）を厚生労働省公表のマニュアル本文で確認した。NS1 の AG-004・OT1 の OL-003 で使用済みの番号を再利用した。
  - 褥瘡予防・管理ガイドライン第5版（SRC-5818）：第5版（照林社、2022年4月、ISBN 978-4-7965-2553-4）が現行で、14 CQ のうち CQ6・CQ7 が車椅子用クッションに関するものであることを出版社の目次公開情報で確認した。2011年の日本皮膚科学会誌に載る旧ガイドラインのシーティング CQ は第5版と取り違えやすいため使っていない。
  - 脳卒中治療ガイドライン2021〔改訂2025〕（SRC-4431）：公式の改訂項目 PDF（2025年6月30日公開、52項目）で、歩行障害の差し替えが歩行訓練のみであり装具療法が含まれないことを確認した。
  - 補装具の基準の告示（SRC-5963）：PT1 で確認済みの現行版（第18次改正まで反映）を再利用し、車椅子の付属品（クッション等）と姿勢保持装置の部品構成は厚生労働省掲載の告示文でも再確認した。
- 出典の重複確認：`data/sources/sources.yaml` と PT1・NS1・OT1 の出典表を DOI・題名で照合した。再利用9件はいずれも既存登録の番号を使い、新規は SRC-6730（腰痛予防対策指針。通知のため legal_basis B、GOV_JP）と SRC-6731（第59回 PT 国試の問題と正答。回ごとに1件の登録とし、legal_basis B、GOV_JP）の2件のみを割り当てた。介護予防マニュアル第4版は NS1・OT1 の SRC-5834 を再利用し、新番号は付けていない。
- 3点確認の扱い：ガイドライン・公的資料を主出典とするカード（ET-005・ET-006・PA-003・PA-004・AT-004）は、本文（または公式の公開原稿・改訂項目）で確認した範囲に主張を限定した。LF-003 は教科書構成が組めなかったため公的資料＋国試の構成に組み替え、国試は裏づけ（corroboration）と3点の1点にだけ使い、主出典にしていない。採点除外・正答訂正の有無は厚生労働省の公表資料で確認し、uncertainty に回・午前午後・問題番号を書いた。効果の主張（PA-004 のメタアナリシスの結果など）は診療ガイドラインの本文に基づく範囲に限った。
- 数値の扱い：物理療法の機器の数値（超音波の強度・周波数、牽引の荷重）と徒手療法の手技パラメータは依頼文の判断どおり書いていない。ET-006 の時間配分（主運動60分、全体90分の例、総実施時間25時間以上の目安）は機器の数値ではなくプログラムの構成としてマニュアル本文で確認した値のみを書いた。
- 形式の点検：カードは PT1 の形式に倣い、assertion は対象（plain_statement_ja、condition はその中、region「日本」、対象「理学療法士の学生」、differential・common_misconception は null）、ライセンス3欄と出典書誌は provenance 内、status・created は publication_info 内（created '2026-12-07'、status draft）とした。YAML のプレーンな値に「 #」を含む表記がないことを確認した。

### パートD（MS）

- **ACL ガイドラインの最新版の確認結果（必須項目）**：刊行済みの最新版は「前十字靱帯（ACL）損傷診療ガイドライン2019（改訂第3版）」（南江堂、2019年）である。根拠は次の3点。(1) Minds ガイドラインライブラリ掲載の本文 PDF（c00503.pdf）の表紙・策定組織ページで、監修が日本整形外科学会と日本関節鏡・膝・スポーツ整形外科学会、版が改訂第3版であることを本文で確認した。(2) 英語の二次出版（J Orthop Sci. 2020;25(1):6-45、DOI 10.1016/j.jos.2019.10.009、PMID 31843222、PubMed で確認）が、原著を「2019年・第3版・南江堂刊」と明記し、監修2学会と CQ21・BQ23 の構成が日本語版と一致する。(3) 第4版については、日本整形外科学会の公式サイトに「診療ガイドライン2026（第4版）」のパブリックコメント募集用原稿（2026年4月掲載の PDF）が公開されていることを確認したが、これは刊行前の原稿であり、監修も日本整形外科学会・日本膝関節学会・日本スポーツ整形外科学会へ変わる予定のものである。したがって第4版は主出典に使わず、MS-005 の主出典は刊行済みの改訂第3版（SRC-6750）とした。なお依頼文・分割案が挙げた「日本関節鏡・膝・スポーツ整形外科学会」は改訂第3版の監修表記と一致する。
- 出典の重複確認：sources.yaml と PT1 の出典表を DOI・PMID で照合した。Vuurberg ら（2018）は既存の SRC-1974 として登録済みだったため再利用し、新規登録はしなかった。理学療法ガイドライン第2版は SRC-5901 を再利用。新規の SRC-6750・6751・6752・6753・6754 は、sources.yaml 内に同一 DOI・PMID の登録がないことを確認してから割り当てた（範囲は指定の SRC-6750〜6769 内、6755〜6769 は未使用）。
- 数値・推奨の照合：MS-005 の推奨度・合意率・エビデンスの強さ（CQ15：2・100％・D、CQ16：1・100％・C、CQ19：推奨なし・71.4％）は Minds 掲載のガイドライン本文 PDF の第6章で確認した。MS-006 の再発率（22％対33％、相対リスク0.63、リスク35％低下、対象522人・8週間）は Hupperets らの PMC 収載本文（抄録）で確認した。MS-008 の分類4型、運動協調障害型の評価項目、慢性可動性低下型への多面的運動の組み合わせは、Blanpied ら（2017）の JOSPT 掲載全文の推奨要約で確認した。
- CQ 構成の照合：理学療法ガイドライン第2版の第13章 CQ1〜CQ9、第15章 CQ1〜CQ3、第9章（肩 CQ1〜CQ7・肘 CQ1〜CQ10）、第5章 CQ1〜CQ10 は、Minds ガイドラインライブラリ掲載の同書 CQ 一覧で確認した。これは目次ではなくガイドラインの CQ として公表された一覧であるが、推奨本文ではないため、カードの主張は CQ の枠組みと裏づけ本文で確認できる範囲に限定し、その旨を各カードの uncertainty に明記した（CLAUDE.md §4 の「本文で確認できない資料は数えない」運用への配慮）。
- 効果の主張の置き場：再発予防の効果（MS-006）は RCT（SRC-6752）を、深部頸屈筋訓練の疼痛軽減（MS-008）はガイドラインのエビデンス表が示す臨床研究の結果を根拠とし、教科書・ガイドラインの CQ 構成そのものを効果の根拠にはしていない。
- 形式の点検：カードは PT1 の形式に倣い、condition.region「日本」、対象「理学療法士の学生」、created '2026-12-07'、status draft、verifier null とした。YAML 内の「 #」を含むプレーン値は使っていない（「合意率100％」等は引用符付きの uncertainty 内でも # を含まないことを確認）。

### パートE（NP・CP）

### ガイドラインの最新版の確認結果（本パート分）

| ガイドライン | 確認結果 | 確認方法 |
|---|---|---|
| 筋萎縮性側索硬化症診療ガイドライン | 最新版は2023年版（日本神経学会監修、2023年5月）。2013年版の改訂版で、それより新しい版は確認できなかった | 日本神経学会ホームページ掲載の公式PDFの前付け（発行にあたって、序）で、2013年版の改訂として2023年版が公表されたことを確認。本文も同PDFで直接読んだ |
| デュシェンヌ型筋ジストロフィー診療ガイドライン | 刊行済みの最新版は2014年版（日本神経学会・日本小児神経学会・国立精神・神経医療研究センター監修、南江堂、2014年6月、ISBN 978-4-524-26647-0、DOI 10.15106/9784524266470）。改訂作業は研究班で進められたが、2023年度総括研究報告書の時点で停滞が報告され、新版は未刊行 | 出版社の電子版書誌（発行年月・ISBN・DOI）と、厚生労働科学研究「筋ジストロフィーの標準的医療普及のための調査研究」班の総括研究報告書（改訂作業の経過と停滞の記載）で確認 |
| 脊髄小脳変性症・多系統萎縮症診療ガイドライン | 最新版は2018年版（日本神経学会・厚生労働省研究班監修、南江堂、2018年6月、ISBN 978-4-524-24617-5）。ガイドライン本文には5年ごとの改訂予定が記されているが、改訂版の刊行は確認できなかった | 南江堂の書籍ページ（ISBN・発行年月）と、日本神経学会ホームページ掲載の公式PDFの本文・奥付で確認。本文も同PDFで直接読んだ |
| 脳卒中治療ガイドライン | 現行版は2021〔改訂2025〕（第3版、協和企画、2025、SRC-4431で登録済み）。痙縮については改訂2025で解説文のみの改定で、推奨文の改定はなし | PT1 の登録情報と、改訂2025のリハビリテーション診療の変更点を整理した解説資料、改訂2025の痙縮のページ（p.275-277）を引用した講演資料で確認 |
| 心不全診療ガイドライン | 最新版は2025年改訂版（日本循環器学会・日本心不全学会、2025年3月28日オンライン公開）。前身の「急性・慢性心不全診療ガイドライン（2017年改訂版）」と2021年のフォーカスアップデート版を全面改訂し、名称から「急性・慢性」が外れた | 日本循環器学会ホームページ掲載の公式PDFのURL（JCS2025）と、改訂のポイントを解説する二次資料（改訂年月・名称変更・全面改訂の経緯）で確認 |
| 腎臓リハビリテーションガイドライン | 最新版は改訂第2版（日本腎臓リハビリテーション学会編、南江堂、2026年4月、ISBN 978-4-524-27286-0）。書名は「腎臓リハビリテーション診療ガイドライン」。初版は2018年版（南江堂、2018年6月、ISBN 978-4-524-24663-2） | 南江堂の書籍ページで、改訂第2版と初版の両方のISBN・発行年月を確認。改訂第2版の序文（理事長の序と外部評価者の序）も同ページで公開されており、定義文はそこで確認した |
| 理学療法ガイドライン | 第2版（2021、SRC-5901で登録済み）が現行。41の疾患・領域からなり、周術期の章はない（CP-005 を作らなかった理由。§3） | 医学書院の公式書籍ページの序文（41の疾患・領域の一覧）で確認 |
| 関節リウマチ診療ガイドライン（本パートの担当外。依頼文の「この回で確かめる点」に含まれるため記録する） | 最新版は2024改訂（日本リウマチ学会編、診断と治療社、2024年5月、ISBN 978-4-7878-2633-6）。正式な書名は「日本リウマチ学会 関節リウマチ診療ガイドライン2024改訂 ―若年性特発性関節炎 少関節炎型・多関節炎型 診療ガイドラインを含む」。2020年版からの改訂で、72のクリニカルクエスチョンと推奨、6つのQ&Aを収載。理学療法ガイドライン第2版にも関節リウマチの章がある | 診断と治療社の公式ページ（推奨文・治療アルゴリズムの公開資料、ISBN）と電子書籍の書誌（発行日・改訂の経緯）で確認。本パートではカードは作っていない（担当は MS のパート） |

### 書誌・出典の照合

- 出典の重複確認は、`data/sources/sources.yaml` 全体と PT1 の出典表に対して行った。脳卒中治療ガイドライン2021〔改訂2025〕は SRC-4431、理学療法ガイドライン第2版は SRC-5901、心血管疾患におけるリハビリテーションに関するガイドライン（2021年改訂版）は SRC-312、Birnkrant ら（2018、part 1）は SRC-1771 で登録済みのため再利用し、新規登録はしなかった。Birnkrant ら（2018、part 2）は出典マスターに登録がなかったため SRC-6773 で新規とした。
- 新規出典の DOI・PMID は、確認できたものだけを書いた。SRC-6772 の DOI（10.15106/9784524266470）は出版社の電子版書誌で、SRC-6773 の DOI（10.1016/S1474-4422(18)30025-5）と PMID（29395990）は PMC 掲載の著者原稿の書誌で確認した。ガイドライン類（SRC-6770、SRC-6771、SRC-6774、SRC-6775、SRC-6776）に DOI・PMID は確認できなかったため null とした。
- ライセンスは、学会・出版社の文書と書籍はすべて RESTRICTED、legal_basis は B（非保護の事実を自作文で記述）とした。SRC-6770 は本文に「許可なく転載することを禁じる」「著作権は日本神経学会に属する」と明記されていることを本文で確認し、SRC-6771 は奥付の © 表示を確認した。

### 内容の照合

- NP-004：ガイドライン2023の公式PDF本文で、Q&A 8-1（目的）、Q&A 8-2（四肢体幹のリハビリテーション。ROM エクササイズの全病期実施、過用性筋力低下への注意、翌日の筋肉痛・疲労感・呼吸器症状の確認）、Q&A 7-2（呼吸リハビリテーションは呼吸症状が出現する前に開始し、吸気筋トレーニング・肺活量を増やすトレーニング・徒手的咳嗽補助が行われる）を直接確認した。効果の主張は、ガイドラインが紹介する無作為化比較試験の結果の範囲に限り、断定を避けた。
- NP-006：ガイドライン2018の公式PDF本文で、CQ 7-1 の推奨文（グレード1B）と解説（介入量1〜2時間/回・週3〜7回×4週間、プログラムの構成要素、SARA・歩行速度の短期改善と6〜12か月の維持、自主練習20分/回・週4〜6回×6週間、転倒予防の補助具と環境調整、多系統萎縮症ではエビデンスがほとんどないこと、進行時の呼吸理学療法・機械的排痰補助の検討）を直接確認した。
- NP-007：改訂2025の痙縮の推奨は、該当ページ（p.275-277）を引用した講演資料で、ボツリヌス毒素療法（推奨度A、エビデンスレベル高）、亜急性期の実施（推奨度B、中）、装具療法（推奨度B、中）、経皮的末梢神経電気刺激（推奨度A、高）、フェノール・髄腔内バクロフェン・体外衝撃波（いずれも推奨度B）、経口筋弛緩薬（推奨度B、高）、および「運動機能の改善を持続させるためには訓練を継続して併用することが重要」との解説を確認した。A型ボツリヌス毒素製剤の国内承認は PMDA の審査報告書で効能・効果を確認した（添付文書そのものは出典にしていない）。
- CP-003：2025年改訂版の運動療法の推奨文（p.183）は、県の心臓リハビリテーション資料がガイドラインを引用する形で確認した。処方の目安（嫌気性代謝閾値、Borg指数）は SRC-312 の本文で PT1 時に確認済みの内容を用いた。
- CP-004：定義文は改訂第2版の序文で確認した。CQ の推奨（保存期は提案、透析は推奨）と運動プロトコールの数値は2018年版の記載を解説する資料で確認したもので、改訂第2版本文との差異は未照合（§4）。
- CP-005：理学療法ガイドライン第2版の41領域の一覧は医学書院の公式ページの序文で確認し、周術期の章がないことをもって主出典の前提が崩れるため作らなかった（§3）。
- 医学カードとの役割分担：各カードとも、疾患の病態・診断・薬物治療は医学カード参照とし、主張は理学療法の考え方・進め方に限った。NP-007 は NP-001・NP-002（脳卒中の理学療法）と、CP-003 は ET-001・ET-002（心血管疾患一般の運動処方・中止基準）と重ならない範囲に絞った。

### パートF（DP）

- 出典の重複確認：data/sources/sources.yaml 全体と PT1・NS1・OT1 の出典表を検索し、理学療法ガイドライン第2版＝SRC-5901（PT1で登録）、介護予防マニュアル第4版＝SRC-5834（NS1の AG-004・OT1の OL-003 で使用済み）、厚生労働省の指定難病274の診断基準等＝SRC-1845（既存カード BD-017 の主出典）を再利用した。新規の SRC-6790・SRC-6791 は、sources.yaml と既存の各回成果物に同番号の登録がないことを確認して割り当てた（範囲は依頼の指定どおり SRC-6790〜6799 の内側）。
- DP-006：Mindsガイドラインライブラリの理学療法ガイドライン第2版の公開ページ（https://minds.jcqhc.or.jp/summary/c00687/）で、第4章小児の二分脊椎症CQ1・CQ2の文（歩行可能／歩行困難の区別と、検討される介入の一覧）を確認した。Hoffer 1973 の書誌（J Bone Joint Surg Am. 1973;55(1):137-148、DOI 10.2106/00004623-197355010-00014、PMID 4570891）は Europe PMC の登録情報で照合し、麻痺レベル別の結果（胸髄レベルでは歩行なし、仙髄レベルでは全例歩行、腰髄40例の内訳）は出版社（Ovid）掲載の抄録で確認した。CC表示がないため RESTRICTED とした。
- DP-008：同じMinds公開ページで骨形成不全症CQ1・CQ2の文を確認した。難病情報センターの骨形成不全症（指定難病274）FAQページ（https://www.nanbyou.or.jp/entry/4569）の本文で、学校生活での注意点（骨に負荷がかかるスポーツを避ける、接触による転倒防止、重症例での校内移動への配慮）と骨折治癒に関する記載を確認した。難病情報センターの区分は CLAUDE.md の決定（2026-11-13）により RESTRICTED とし、ライセンス表示は既存の難病情報センター出典（SRC-055等）の記載にそろえた。効果の主張は含めていない（CQの推奨方向が未確認のため）。
- DP-007（作らなかった候補）：上記§3のとおり。プロトコール原典は有料で本文を読めず、研究会サイトはウェブ解説（点に数えない）、自治体資料は保護者向け一般説明で理学療法の関わりが確かめられず、理学療法ガイドラインの低出生体重児CQは入院中の介入で範囲が異なる、という4点を確認したうえで見送った。
- DP-009：主出典 SRC-5834 の書誌・ライセンス・区分は sources.yaml の登録および AG-004・OL-003 の出典表と一致することを確認した。主張の範囲は AG-004 の納品前検証で第2章の枠組みとして確認済みの内容（基本チェックリストの転倒歴・転倒不安の項目、下肢筋力・バランスの運動と生活環境調整の組み合わせ）に限り、数値基準や個別種目は扱っていない。
- 形式：PT1の見本に倣い、condition.region「日本」、対象「理学療法士の学生」、created '2026-12-07'、status draft、verifier null とした。主張文はすべて自作の文で、出典の文・表は写していない。「 #」を含むプレーンなYAML値はないことを確認した。

### 組み立て時の機械チェック

- 全25件を1つの YAML ブロックにまとめ、パースできることを確認した。`schema/fact.schema.json` での照合はエラー0件。
- 出典表（再利用14件・新規23件）とカードの相互照合を行った。主出典（source_ref）と、corroboration 内の SRC 番号（文字列・リストの両形式から抽出）の全てに出典表の行があり、出典表の全行が少なくとも1件のカードで使われている。
- 全カードの condition.region は「日本」、対象は「理学療法士の学生」で統一した。
- カード番号は受け入れ仕様（roundPT2.yaml）の開始番号以上で、分割案の候補番号と一致する。欠番は BS-005、KN-002、AS-006、AS-008、CP-005、DP-007。
- 新規出典の番号は SRC-6700〜6799 の範囲内で、未使用範囲は冒頭に明記した。
- ガイドラインの最新版の確認：前十字靭帯損傷診療ガイドラインは刊行済みの最新が2019年・改訂第3版（第4版は2026年4月のパブリックコメント段階で未刊行）、心不全診療ガイドラインは2025年改訂版が最新、腎臓リハビリテーションガイドラインは改訂第2版（2026年4月）、ALS診療ガイドライン2023・デュシェンヌ型筋ジストロフィー診療ガイドライン2014・脊髄小脳変性症・多系統萎縮症診療ガイドライン2018 がいずれも現行。関節リウマチ診療ガイドラインは2024改訂（日本リウマチ学会）が最新であることをパートEの検証で確認した（本回に該当カードはない）。

## 6. 納品前検証の記録（独立検証）

作成と分離して、最終ファイル自体を検証した（2026-12-07）。詳細は検証担当の記録による。

- 重大な食い違いはなかった。作成25件・欠番6件（BS-005、KN-002、AS-006、AS-008、CP-005、DP-007）は §4 と一致し、合計31件＝分割案の候補数と一致した。新規出典23件は全件 SRC-6700〜6799 の範囲内で、未使用範囲の記述は実使用の補集合と一致した。出典表37行の「使うカード」とカード側の実使用も全件一致し、スキーマ照合エラーは0件だった。
- 書誌は原典（PubMed・PMC・出版社原文・Minds 掲載 PDF・書誌）で照合し、数値・DOI・PMID の食い違いは下記の PMID 欠落1件を除いてなかった。PA-004 の併記（腰痛診療ガイドライン2019 改訂第2版 CQ3：形式上の推奨度2と「明確な推奨ができない」）は Minds 掲載の本文 PDF で原典どおりと確認し、分割案の候補文を使わなかった判断は正しいものだった。
- AS-006（MMT）を作らなかった判断の記録は正確だった（原典の本文は読めず、出題基準の本文に MMT の項目名はなく、国試の1点のみ成立）。ガイドラインの版の主張（ACL 2019 改訂第3版、心不全2025年改訂版、腎臓リハ改訂第2版、ALS 2023・DMD 2014・SCD/MSA 2018）はすべて一次情報と一致した。物理療法の機器の数値は全件に書かれていないことを走査で確認した。
- 軽微な修正として次を反映した：SRC-6754（Cools ら 2007）の PMID 17606671 を出典表に追加し、MS-007 の uncertainty と §3 の「照合できなかったため null」の記述を、独立検証で確認済みの内容に直した。SRC-6751 のライセンス表示を原典の表示文（CC BY-NC-ND 4.0、© 2019 The Japanese Orthopaedic Association）に書き換えた（source_class は RESTRICTED のまま）。SRC-6770（ALS 診療ガイドライン2023）の発行所に南江堂を併記した。PA-004 と CP-004 の uncertainty の節番号の参照ずれ（§4→§3）を直した。
- 未解決として残すもの：SRC-6700（理学療法士業務指針）の附則の改定日の一次確認、CP-003・NP-007 の推奨文の経由確認、CP-004 の改訂第2版本文の逐語照合、理学療法ガイドライン第2版（SRC-5901）の各 CQ の推奨文の書籍本文照合（カード側は推奨の向き・強さに触れない範囲に主張を限っている）。core_curriculum の全件 null は、協会の項目番号を本文で確かめられる公開原典が独立検証でも確保できなかったため妥当と判断した。

