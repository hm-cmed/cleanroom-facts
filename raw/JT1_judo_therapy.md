# 柔道整復 第1陣（JT1）

分割案 `proposals/new_professions/BATCH1_PROPOSAL2_20261206.md` 第1部と依頼文 `docs/tasks/round_JT1_request.md` に基づく、柔道整復の事実カード第1陣です。対象の接頭辞は JU・JM・JD・JF・JL・JS・JB・JH・JG・JK です。

- 作成したカードは 31 件です（JU 3、JM 2、JD 4、JF 5、JL 3、JS 3、JB 3、JH 3、JK 5。JG は3点確認に届かず0件）。
- 出典は新規 17 件、既存の再利用 9 件です。新規の出典番号は SRC-6200〜6299 の範囲で、6208〜6220、6222、6224〜6241、6243、6246〜6259、6264〜6299 は未使用です。
- 教科書にしか載っていない事実は、依頼文の決まり（CLAUDE.md §4）どおり、互いに独立した3点以上の資料で一致を確認できたものだけを起票しました。主出典を provenance に、残りの資料を corroboration に書き、uncertainty に確認の内訳を記しました。数値は3点で一致したときだけ書いています。効果の主張はこの方法では作っていません。
- パート間で二重に登録した出典は一本化しました：柔道整復師国家試験出題基準2022年版は SRC-6200、柔道整復学・理論編 改訂第7版は SRC-6203、標準整形外科学 第15版は SRC-6207、柔道整復学・実技編 改訂第2版は SRC-6221 です（作成時の 6220・6222・6224・6240・6241・6243 は未使用）。

## 1. 出典表

### 再利用（既存の登録）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-1952 | Einhorn TA, Gerstenfeld LC. Fracture healing: mechanisms and interventions. Nat Rev Rheumatol. 2015;11(1):45-54 | 10.1038/nrrheum.2014.164 | 25266456 | Nature Reviews Rheumatology（CC表示なし） | B | RESTRICTED | JF-003 |
| SRC-1953 | Beeharry MW, Ahmad B. Principles of Fracture Healing and Fixation: A Literature Review. Cureus. 2024 | 10.7759/cureus.76250 | 39717521 | CC BY 4.0 | B | OPEN | JB-001 |
| SRC-1957 | Dubois B, Esculier JF. Soft-tissue injuries simply need PEACE and LOVE. Br J Sports Med. 2020;54(2):72-73 | 10.1136/bjsports-2019-101253 | 31377722 | British Journal of Sports Medicine（CC表示を確認できず） | B | RESTRICTED | JS-001 |
| SRC-1964 | Järvinen TAH, Järvinen TLN, Kääriäinen M, Kalimo H, Järvinen M. Muscle injuries: biology and treatment. Am J Sports Med. 2005;33(5):745-764 | 10.1177/0363546505274714 | 15851777 | The American Journal of Sports Medicine（CC表示なし） | B | RESTRICTED | JS-003 |
| SRC-1974 | Vuurberg G, Hoorntje A, Wink LM, van der Doelen BFW, van den Bekerom MP, Dekker R, et al. Diagnosis, treatment and prevention of ankle sprains: update of an evidence-based clinical guideline. Br J Sports Med. 2018;52(15):956 | 10.1136/bjsports-2017-098106 | 29514819 | British Journal of Sports Medicine（CC表示を確認できず） | B | RESTRICTED | JS-002 |
| SRC-5456 | 柔道整復師法（昭和45年法律第19号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | JU-001、JU-002、JU-003、JH-003、JK-001、JK-002、JK-003 |
| SRC-5865 | 医療法（昭和23年法律第205号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | JD-003 |
| SRC-5901 | 公益社団法人日本理学療法士協会（監修）、一般社団法人日本理学療法学会連合理学療法標準化検討委員会ガイドライン部会（編）. 理学療法ガイドライン 第2版. 医学書院. 2021年. ISBN 978-4-260-04697-8 | null | null | ライセンス表示を確認できず（書籍） | B | RESTRICTED | JH-001、JH-002 |
| SRC-5902 | 日本整形外科学会・日本リハビリテーション医学会・日本足の外科学会. 関節可動域表示ならびに測定法（2022年4月改訂）. 日本整形外科学会雑誌. 2022;96:75-86 | null | null | ライセンス表示を確認できず | B | RESTRICTED | JM-002 |

### 新規

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-6200 | 柔道整復研修試験財団 編. 柔道整復師国家試験出題基準 2022年版. 医歯薬出版. 2020年. ISBN 978-4-263-24089-2 | null | null | 書籍（CC 表示なし） | B | RESTRICTED | JU-001、JU-003、JM-001、JM-002、JD-001、JD-002、JD-003、JD-004、JF-004、JF-005、JL-002、JL-003、JS-001、JS-003、JB-001、JB-002、JB-003、JH-001、JH-002、JH-003 |
| SRC-6201 | 厚生労働省. 柔道整復に係る療養費の概要（社会保障審議会医療保険部会 参考資料、平成26年3月18日） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JU-001 |
| SRC-6202 | 日本柔道整復師会. 柔道整復師倫理綱領（昭和62年6月14日制定） | null | null | 日本柔道整復師会の公表資料（CC 表示なし） | B | RESTRICTED | JU-002 |
| SRC-6203 | 全国柔道整復学校協会 監修、全国柔道整復学校協会教育支援委員会教科書部会 編. 柔道整復学・理論編 改訂第7版. 南江堂. 2022年. ISBN 978-4-524-23318-2 | 10.15106/9784524233182 | null | 書籍（CC 表示なし） | B | RESTRICTED | JU-002、JU-003、JM-001、JM-002、JD-001、JD-002、JD-004、JF-001、JF-002、JF-003、JF-004、JF-005、JL-001、JL-002、JL-003、JS-001、JS-002、JS-003、JB-002、JH-001、JH-002 |
| SRC-6204 | 全国柔道整復学校協会 監修、岸清・石塚寛 著. 解剖学 改訂第2版. 医歯薬出版. 2008年. ISBN 978-4-263-24155-4 | null | null | 書籍（CC 表示なし） | B | RESTRICTED | JM-001 |
| SRC-6205 | 全国柔道整復学校協会 監修、五十嵐公・長尾淳彦・前田和彦 著. 社会保障制度と柔道整復師の職業倫理. 医歯薬出版. 2019年. ISBN 978-4-263-24161-5 | null | null | 書籍（CC 表示なし） | B | RESTRICTED | JU-002、JD-003 |
| SRC-6206 | 厚生労働省保険局医療課長通知. 柔道整復師の施術に係る療養費の算定基準の実施上の留意事項等について（平成9年4月17日 保険発第57号、最終改正 令和8年6月1日） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JD-004 |
| SRC-6207 | 井樋栄二・津村弘 監修、田中栄・高木理彰・松田秀一 編. 標準整形外科学 第15版. 医学書院. 2023年. ISBN 978-4-260-04936-8 | null | null | 書籍（CC 表示なし） | B | RESTRICTED | JD-001、JF-001、JF-002、JL-001、JL-002、JL-003 |
| SRC-6221 | 公益社団法人全国柔道整復学校協会 監修、同協会・教科書委員会 編. 柔道整復学・実技編 改訂第2版. 南江堂. 2012（ISBN 978-4-524-25034-9） | 10.15106/9784524250349 | null | 書籍（南江堂）、CC 表示なし | B | RESTRICTED | JF-004、JF-005、JL-002、JL-003、JS-002、JS-003、JH-001、JH-003 |
| SRC-6223 | 冨士川恭輔・鳥巣岳彦 編. 骨折・脱臼 改訂5版. 南山堂. 2023（ISBN 978-4-525-32005-8） | null | null | 書籍（南山堂）、CC 表示なし | B | RESTRICTED | JF-001、JF-002、JF-003、JF-004、JF-005、JL-001 |
| SRC-6242 | 全国柔道整復学校協会（監修）、全国柔道整復学校協会・教科書委員会（編）. 包帯固定学 改訂第2版. 南江堂. 2014年. ISBN 978-4-524-26577-0 | null | null | 書籍（南江堂、CC表示なし） | B | RESTRICTED | JB-001、JB-003 |
| SRC-6244 | 南山堂 医学大辞典. 南山堂. 2006年. ISBN 978-4-525-01029-4 | null | null | 書籍（南山堂、CC表示なし） | B | RESTRICTED | JB-003 |
| SRC-6245 | 武田功（著）. 上肢骨折の保存療法. 医歯薬出版. 2005年 | null | null | 書籍（医歯薬出版、CC表示なし） | B | RESTRICTED | JB-001、JB-002 |
| SRC-6260 | 柔道整復師法施行規則（平成2年厚生省令第20号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | JK-003 |
| SRC-6261 | 厚生労働省. 柔道整復師等の施術にかかる療養費の取扱いについて（厚生労働省ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JK-002、JK-004 |
| SRC-6262 | 厚生労働省. 柔道整復師の施術に係る療養費について（平成22年5月24日 保発0524第2号、令和6年5月29日 保発0529第3号による改正までを反映した現行版） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JK-004 |
| SRC-6263 | 厚生労働省. 柔道整復師の施術に係る療養費の受領委任を取扱う施術管理者の要件について（平成30年1月16日 保発0116第2号、令和6年2月21日 保発0221第2号による一部改正） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JK-005 |

## 2. カード

```yaml
- id: JU-001
  domain: JU
  subdomain: 定義と業務の範囲
  assertion:
    plain_statement_ja: 柔道整復師とは、厚生労働大臣の免許を受けて、柔道整復を業とする者をいう（柔道整復師法第2条）。医師である場合を除き、柔道整復師でなければ業として柔道整復を行うことはできず（第15条）、外科手術を行ったり、薬品を投与し、若しくはその指示をする等の行為は行えない（第16条）。脱臼又は骨折の患部に施術をするときは、応急手当をする場合を除き、医師の同意を得なければならない（第17条）。療養費の支給対象となる施術は、急性又は亜急性の外傷性の骨折、脱臼、打撲、捻挫、挫傷（肉ばなれ）等に対するものである。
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
    url: https://www.mhlw.go.jp/web/t_doc?dataId=80148000&dataType=0&pageNo=1
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-6201（厚生労働省「柔道整復に係る療養費の概要」。療養費の支給対象の範囲）、SRC-6200（出題基準2022年版 必修1、柔道整復理論（総論）1 業務）
  uncertainty: 出典内の位置：柔道整復師法 第2条（定義）、第15条（業務の独占）、第16条（禁止行為）、第17条（医師の同意）。条文は厚生労働省の法令データベースに掲載された現行条文で確認した（2026-12-06）。療養費の対象範囲は厚生労働省「柔道整復に係る療養費の概要」（社会保障審議会医療保険部会参考資料、平成26年3月18日）による。e-Gov 法令検索の現行ページは SRC-5456（柔道整復師法）の登録 URL を参照した。
  curriculum:
    kokushi: 柔道整復師国試2022 必修1 柔道整復師のプロフェッショナリズム／柔道整復理論（総論）1 業務
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JU-002
  domain: JU
  subdomain: 職業倫理
  assertion:
    plain_statement_ja: 日本柔道整復師会の柔道整復師倫理綱領（昭和62年6月14日制定）は、柔道整復師の職業倫理として、職務に誇りと責任をもち仁慈の心をもって人々への奉仕に努めること、柔道精神を涵養し人格の陶冶に努めること、相互に尊敬と協力に努め、法を守って業務を遂行すること、学問を尊重し技術の向上に努め、患者に真摯な態度と誠意をもって接すること、業務上知りえた秘密を厳守し、人種・信条・性別・社会的地位などにかかわらず患者の回復に全力を尽くすこと、の5項目を掲げる。秘密を守ることは、柔道整復師法第17条の2でも、正当な理由がなく業務上知り得た人の秘密を漏らしてはならない法的義務として定められている。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6202
    source: 日本柔道整復師会. 柔道整復師倫理綱領（昭和62年6月14日制定）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 日本柔道整復師会の公表資料（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6203（柔道整復学・理論編 改訂第7版 第I章2に「業務範囲とその心得および柔道整復師倫理綱領」を置く）、SRC-6205（社会保障制度と柔道整復師の職業倫理 第3編「職業倫理」）、SRC-5456（柔道整復師法 第17条の2、秘密保持の法的義務）
  uncertainty: 3点で一致を確認：倫理綱領の全文は日本柔道整復師会の公式資料（同会65周年記念誌に収載）で確認した。これに加え、柔道整復学・理論編 改訂第7版（南江堂、2022年）が第I章2に綱領を収載すること、社会保障制度と柔道整復師の職業倫理（医歯薬出版、2019年）が第3編で職業倫理を扱うことを各書の目次で確認し、綱領が教育の標準として扱われる点で3点の一致を確かめた。教科書本文の頁対照は未実施で、頁は未確認。綱領の文面には説明と同意や他職種との連携の明示はないため、それらは本カードの主張に含めず、説明と同意は JD-003 で扱う。
  curriculum:
    kokushi: 柔道整復師国試2022 必修1 柔道整復師のプロフェッショナリズム（B 倫理・コミュニケーション、C 患者の権利）
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JU-003
  domain: JU
  subdomain: 医療の安全
  assertion:
    plain_statement_ja: 柔道整復の施術における安全の確保は、施術前に全身状態と施術の適否を確認すること、業務の範囲を超える状態や医師の同意を要する状態では施術を行わず医師の診察につなげること、整復・固定の施行時と施行後に患部と全身の状態を確認することから成る。国家試験出題基準では、医療の安全（リスクマネジメント、医療事故と医療過誤）が必修問題の範囲とされ、柔道整復理論の総論に「患者安全と施術」（施術の適否の判断、医用画像の理解）が置かれている。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6200
    source: 柔道整復研修試験財団 編. 柔道整復師国家試験出題基準 2022年版. 医歯薬出版. 2020年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-5456（柔道整復師法 第16条・第17条。業務の範囲と医師の同意が適否判断の法的枠組みになる）、SRC-6203（柔道整復学・理論編 改訂第7版 第II章5 診察時の注意点、6-1 整復法・6-2 固定法の施行時の配慮と施行後の配慮）
  uncertainty: 3点で一致を確認：出題基準2022年版（必修2 医療の安全、柔道整復理論（総論）4 施術前の確認・17 患者安全と施術）、柔道整復師法（第16条・第17条）、柔道整復学・理論編 改訂第7版（南江堂、2022年）の該当章の3点で、施術前の適否確認と施行時・施行後の確認を安全の柱とする点の一致を、項目・章立てのレベルで確かめた。教科書本文の頁対照は未実施で、頁は未確認。医療事故が起きた場合の報告や対応の具体的な手順は3点で本文確認できなかったため、主張に含めていない。
  curriculum:
    kokushi: 柔道整復師国試2022 必修2 医療の安全／柔道整復理論（総論）17 患者安全と施術
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JM-001
  domain: JM
  subdomain: 体表解剖
  assertion:
    plain_statement_ja: 体表解剖は、体表の区分を基準として、骨・筋・脈管・神経などの体内構造の位置を体表に投影して把握する分野である。柔道整復の診察では、骨の突起、筋の走行、脈拍を触れる部位、神経の走行などを体表から触診する際の目印として用い、患部の観察・触診や計測の基準点を定める手がかりにする。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6204
    source: 全国柔道整復学校協会 監修、岸清・石塚寛 著. 解剖学 改訂第2版. 医歯薬出版. 2008年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6200（出題基準2022年版 解剖学 11 体表解剖）、SRC-6203（柔道整復学・理論編 改訂第7版 付録「解剖と機能」「臨床徒手検査法」）
  uncertainty: 3点で一致を確認：解剖学 改訂第2版（医歯薬出版、2008年）第8章「体表解剖」の構成（体表区分、骨格系、筋系、脈管系、神経系など）を養成校のシラバスで、出題基準2022年版 解剖学11「体表解剖」の項目（A 体表区分、B 骨格、C 筋、D 脈管、E 神経、F 顔面、G 外皮、H 生体計測）を出版社の公式ページで確認し、両者の構成がほぼ一致すること、理論編改訂第7版（南江堂、2022年）の付録に解剖と機能・臨床徒手検査法が置かれることを確かめた。教科書本文の頁対照は未実施で、頁は未確認。個別の構造物の体表投影の位置は3点で本文対照できなかったため、主張に含めていない。
  curriculum:
    kokushi: 柔道整復師国試2022 解剖学 11 体表解剖
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JM-002
  domain: JM
  subdomain: 関節の運動
  assertion:
    plain_statement_ja: 関節の運動は、屈曲・伸展、外転・内転、回旋といった骨の運動として表され、その方向と範囲は関節の構造によって定まる。診察では、患者自身の力で動かす自動運動と、施術者が外から動かす他動運動とを区別して観察する。関節可動域の表示と測定は、原則として他動運動の測定値により、基本肢位を0度として表す。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6200
    source: 柔道整復研修試験財団 編. 柔道整復師国家試験出題基準 2022年版. 医歯薬出版. 2020年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-5902（関節可動域表示ならびに測定法（2022年4月改訂）。表記は原則として他動運動の測定値とする）、SRC-6203（柔道整復学・理論編 改訂第7版 第II章4-2 関節、付録「関節可動域表示ならびに測定法」）
  uncertainty: 3点で一致を確認：出題基準2022年版 運動学（2 運動器の構造と機能、6 四肢と体幹の運動）、柔道整復学・理論編 改訂第7版（南江堂、2022年）、関節可動域表示ならびに測定法（2022年4月改訂）の3点で、関節運動の表し方と他動運動による測定の原則の一致を確かめた（SRC-5902 の内容は PT1 の AS-001 で本文確認済み）。教科書本文の頁対照は未実施で、頁は未確認。関節包内運動（転がり・滑りなど）の詳細は3点で本文確認できなかったため主張に含めていない。歩行周期は PT1 の KN-001 を参照し、本カードでは扱わない。
  curriculum:
    kokushi: 柔道整復師国試2022 運動学 2 運動器の構造と機能／6 四肢と体幹の運動
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-001
  domain: JD
  subdomain: 診察の進め方
  assertion:
    plain_statement_ja: 運動器損傷の診察は、医療面接と病歴聴取で受傷のいきさつと症状を把握し、全身の観察と患部の観察を行ったうえで、触診、機能的診察、計測、徒手検査へと進めるのが基本の流れである。得られた所見を合わせて損傷の種類と程度を判断し、施術の適否の判断と治療計画の作成につなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6200
    source: 柔道整復研修試験財団 編. 柔道整復師国家試験出題基準 2022年版. 医歯薬出版. 2020年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6203（柔道整復学・理論編 改訂第7版 第II章5「診察」。診察手順の概説、治療計画の作成を含む）、SRC-6207（標準整形外科学 第15版 第II編 整形外科診断総論。第11章 医療面接、第12章 整形外科的現症の取り方）
  uncertainty: 3点で一致を確認：出題基準2022年版 柔道整復理論（総論）2「運動器損傷の診察」（A 医療面接、B 全身の観察、C 病歴聴取、D 患部の観察、E 触診、F 機能的診察、G 計測、H 徒手検査）、柔道整復学・理論編 改訂第7版（南江堂、2022年）第II章5「診察」、標準整形外科学 第15版（医学書院、2023年）第II編（医療面接、視診、触診、四肢の計測と筋力評価、各種検査、機能評価）の3点で、面接から観察・触診・機能の診察へ進む手順の一致を目次レベルで確かめた。教科書本文の頁対照は未実施で、頁は未確認。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論（総論）2 運動器損傷の診察
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-002
  domain: JD
  subdomain: 施術前の確認
  assertion:
    plain_statement_ja: 整復・固定を行う前には、全身状態の確認と施術の適否の確認に加えて、皮膚損傷、神経損傷、血管損傷、臓器損傷の有無を確認する。血管損傷については末梢の脈拍、皮膚の色と温度、出血や血腫の様子を確かめ、神経損傷については感覚と運動の状態を確かめる。活動性の出血、拡大する血腫、脈拍の消失、虚血の徴候といった所見がある場合は、施術を進めず、直ちに医師の診察につなげる。整復・固定を行った後にも、同じ確認を繰り返す。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6200
    source: 柔道整復研修試験財団 編. 柔道整復師国家試験出題基準 2022年版. 医歯薬出版. 2020年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6203（柔道整復学・理論編 改訂第7版 6-1 整復法「徒手整復後の確認と配慮」、6-2 固定法「固定後の配慮」）
  uncertainty: 出題基準2022年版 柔道整復理論（総論）4「施術前の確認」（A 全身状態の確認、B 施術の適否の確認、C 皮膚損傷の有無の確認、D 神経損傷の有無の確認、E 血管損傷の有無の確認、F 臓器損傷の有無の確認）と、必修問題の各定型的損傷に置かれた「血管・神経損傷，その他の合併症の確認」を起点に、手順として書いた。血管損傷の重篤な徴候（hard signs）の内容は既存カード TJ-045（四肢血管損傷）を、末梢神経損傷の見方は既存カード TJ-043（末梢神経損傷）を参照した。整復・固定後の確認は、出題基準（総論）11「初期の施術」（整復後の確認、固定後の確認）でも裏づけられる。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論（総論）4 施術前の確認
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-003
  domain: JD
  subdomain: 説明と同意
  assertion:
    plain_statement_ja: 施術に当たっては、損傷や疾患の状態、経過の見通し、応急的治療の必要性、行う治療法について患者に説明し、その理解と同意を得る。医療法第1条の4第2項は、医師、歯科医師、薬剤師、看護師その他の医療の担い手が、医療を提供するに当たり、適切な説明を行い、医療を受ける者の理解を得るよう努めなければならないと定めており、柔道整復師もこの「その他の医療の担い手」に含まれる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6200
    source: 柔道整復研修試験財団 編. 柔道整復師国家試験出題基準 2022年版. 医歯薬出版. 2020年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-5865（医療法 第1条の4第2項。医療の担い手の説明に関する規定）、SRC-6205（社会保障制度と柔道整復師の職業倫理 第3編「職業倫理」。患者への対応を含む）
  uncertainty: 3点で一致を確認：出題基準2022年版 柔道整復理論（総論）3「説明と同意」（A 損傷や疾患の説明、B 経過の説明、C 応急的治療の必要性の説明、D 治療法の説明）、医療法 第1条の4第2項（厚生労働省の法令データベースに掲載された現行条文で確認、2026-12-06）、社会保障制度と柔道整復師の職業倫理（医歯薬出版、2019年）第3編の3点で、説明の内容と理解を得る進め方の一致を確かめた。教科書本文の頁対照は未実施で、頁は未確認。日本柔道整復師会の倫理綱領の文面には説明と同意の明示はないため、綱領は本カードの裏づけに用いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論（総論）3 説明と同意
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JD-004
  domain: JD
  subdomain: 評価と施術録
  assertion:
    plain_statement_ja: 評価は、その目的と時期を定めて行い、損傷の状態と回復の経過を確かめるために用いる。評価の結果と行った施術の内容は施術録に記録する。施術録は療養費の支給申請の基礎となる記録でもあり、療養費の算定基準の実施上の留意事項では、患者から施術に要した材料費等を徴収した場合にその額を施術録に記載することなど、施術録への記載が求められる事項が定められている。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6200
    source: 柔道整復研修試験財団 編. 柔道整復師国家試験出題基準 2022年版. 医歯薬出版. 2020年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6203（柔道整復学・理論編 改訂第7版 第II章5「施術録の扱いと記載」）、SRC-6206（柔道整復師の施術に係る療養費の算定基準の実施上の留意事項等について。施術録の記載に関する規定）
  uncertainty: 3点で一致を確認：出題基準2022年版 柔道整復理論（総論）10「評価・施術録」（A 評価の目的、B 評価の時期、C 施術録）、柔道整復学・理論編 改訂第7版（南江堂、2022年）第II章5の「施術録の扱いと記載」、療養費の留意事項通知（平成9年4月17日 保険発第57号、最終改正 令和8年6月1日）の施術録の記載に関する規定（近畿厚生局の公表資料で確認）の3点で一致を確かめた。教科書本文の頁対照は未実施で、頁は未確認。施術録の保存期間などの詳細は通知本文で直接確認できなかったため、主張に含めていない。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論（総論）10 評価・施術録
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-001
  domain: JF
  subdomain: 骨折総論
  assertion:
    plain_statement_ja: 骨折は、折れ方の形、皮膚の損傷の有無、骨折が起きた成り立ちによって分類される。折れ方の形では、骨折線の向きや骨片の数から横骨折・斜骨折・螺旋骨折・粉砕骨折などに分けられる。皮膚が破れて骨折部が外と通じるものを開放骨折、皮膚が保たれているものを閉鎖性骨折という。成り立ちでは、通常の外力による外傷性骨折のほか、繰り返しの負荷で生じる疲労骨折、腫瘍などで弱くなった骨に軽い外力で生じる病的骨折がある。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6203
    source: 公益社団法人全国柔道整復学校協会 監修. 柔道整復学・理論編 改訂第7版. 南江堂; 2022
    doi: 10.15106/9784524233182
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂）、CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-6223
    - SRC-6207
  uncertainty: 3点で一致を確認：柔道整復学・理論編 改訂第7版（南江堂、2022）第Ⅱ章「骨の損傷」の骨折の分類の節、骨折・脱臼 改訂5版（南山堂、2023）第2章「骨折の定義（用語）と分類」、標準整形外科学 第15版（医学書院、2023）の骨折総論で、分類の軸（骨折線の形、皮膚損傷の有無、成り立ち）が一致することを確かめた。教科書本文は有料のため確認は各書の目次・項目構成の範囲であり、本文の頁の照合は未了（未解決事項参照）。開放骨折の重症度分類の詳細は TJ-037 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論6 骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-002
  domain: JF
  subdomain: 骨折総論
  assertion:
    plain_statement_ja: 骨折を疑う診察では、まず疼痛・腫脹・皮下出血斑・機能障害といった一般的な外傷の症状を確かめる。これらは捻挫や打撲でもみられるため、骨折に固有の所見として、骨片の転位による変形、異常可動性、軋轢音の有無をあわせて確かめる。異常可動性や軋轢音は、骨片で血管や神経を傷つけるおそれがあるため無理に引き起こそうとせず、限局した圧痛や介達痛などの所見と画像診断の結果をあわせて骨折を推定する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6203
    source: 公益社団法人全国柔道整復学校協会 監修. 柔道整復学・理論編 改訂第7版. 南江堂; 2022
    doi: 10.15106/9784524233182
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂）、CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-6223
    - SRC-6207
  uncertainty: 3点で一致を確認：柔道整復学・理論編 改訂第7版（南江堂、2022）第Ⅱ章「骨の損傷」の骨折の症状の節、骨折・脱臼 改訂5版（南山堂、2023）の骨折総論、標準整形外科学 第15版（医学書院、2023）の骨折総論で、一般外傷症状と固有症状（転位・異常可動性・軋轢音）の区別が一致することを確かめた。国家試験第28回（2020）午後問68でも固有症状は転位とされている。教科書本文の頁の照合は未了（未解決事項参照）。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論6 骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-003
  domain: JF
  subdomain: 骨折総論
  assertion:
    plain_statement_ja: 骨折の治癒は、骨折部に血腫ができて炎症が起きる時期から始まり、軟らかい仮骨（軟性仮骨）ができて骨折部がつながり、やがて硬い骨の仮骨（硬性仮骨）に置き換わり、最後に骨の形と内部構造がもとの状態へ作り替えられるリモデリングの時期へ進む。治癒の進み方は、年齢、骨折の部位と形、固定の安定性、骨折部の血行などに左右される。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6203
    source: 公益社団法人全国柔道整復学校協会 監修. 柔道整復学・理論編 改訂第7版. 南江堂; 2022
    doi: 10.15106/9784524233182
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂）、CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-6223
    - SRC-1952
  uncertainty: 3点で一致を確認：柔道整復学・理論編 改訂第7版（南江堂、2022）第Ⅱ章「骨の損傷」の骨折の治癒経過の節、骨折・脱臼 改訂5版（南山堂、2023）第3章「骨折の治癒過程」、Einhorn & Gerstenfeld（Nat Rev Rheumatol 2015、SRC-1952）で、血腫・炎症から軟性仮骨・硬性仮骨を経てリモデリングへ進む段階の進み方が一致することを確かめた。治癒の枠組み全体（治癒障害を含む）は TJ-035 を参照する。各段階の時期の数値は資料間で表記に幅があり、3点で一致した値を確認できなかったため書いていない。教科書本文の頁の照合は未了（未解決事項参照）。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論6 骨折
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-004
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: Colles骨折は、手をついて転倒したときに生じる橈骨遠位端の骨折で、遠位骨片が背側へ転位し、手関節部がフォーク状に変形する。診察では、受傷の経過、変形、圧痛と腫脹、手指の動きと感覚、橈骨動脈の拍動を確かめる。柔道整復の施術では、整復のあと、前腕を回内位にし、手関節を軽度に掌屈・尺屈させた肢位で固定するとされる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6221
    source: 公益社団法人全国柔道整復学校協会 監修. 柔道整復学・実技編 改訂第2版. 南江堂; 2012
    doi: 10.15106/9784524250349
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂）、CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-6203
    - SRC-6200
    - SRC-6223
  uncertainty: 固定の肢位は、教育上の型と現在の診療が分かれることがあるため「柔道整復の施術では〜とされる」の形で書いた。根拠の種類：柔道整復学・実技編 改訂第2版（南江堂、2012）と理論編 改訂第7版（南江堂、2022）の各論「前腕骨遠位端部骨折」（同じ編者・出版社のため3点確認では合わせて1点）、柔道整復師国家試験出題基準 2022年版の必修10・11、および国家試験第30回（2022）午前問14・第31回（2023）午前問10の正答（前腕回内・手関節掌屈・尺屈）、整形外科の成書である骨折・脱臼 改訂5版（南山堂、2023）の上肢の骨折の章で確かめ、3点で一致を確認した。現在の整形外科の診療では、過度な掌屈は正中神経の圧迫や手指の拘縮を招くため避けるとされ、固定肢位には幅がある。理論編の頁は、日本柔道整復師会の解説が改訂第5版の pp.232-235 を引用していることを確認したが、改訂第7版の頁の照合は未了（未解決事項参照）。
  curriculum:
    kokushi: 柔道整復師国試2022 必修10 コーレス（Colles）骨折の診察および整復、必修11 コーレス（Colles）骨折の固定
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JF-005
  domain: JF
  subdomain: 骨折各論
  assertion:
    plain_statement_ja: 鎖骨骨折では、患側の肩が下がって前方へ落ち込み、骨折部の変形・圧痛・異常可動性や、肩を動かすときの疼痛を確かめる。柔道整復の施術では、整復のあと、背8字帯を用いて両肩を後方へ引いた姿勢を保ち、患側の肩を後方へ保持して固定するとされる。固定のあとは、手指の色や感覚、橈骨動脈の拍動など末梢の循環と神経の状態と、固定の緩みがないかを確かめる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6221
    source: 公益社団法人全国柔道整復学校協会 監修. 柔道整復学・実技編 改訂第2版. 南江堂; 2012
    doi: 10.15106/9784524250349
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂）、CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-6203
    - SRC-6200
    - SRC-6223
  uncertainty: 8字帯による固定は、教育上の型と現在の診療が分かれることがあるため「柔道整復の施術では〜とされる」の形で書いた。根拠の種類：柔道整復学・実技編 改訂第2版（南江堂、2012）と理論編 改訂第7版（南江堂、2022）の各論「鎖骨骨折」（合わせて1点）、柔道整復師国家試験出題基準 2022年版の必修6・7、国家試験第26回（2018）午前問21で背8字帯が鎖骨骨折の固定法として扱われていること、骨折・脱臼 改訂5版（南山堂、2023）の上肢の骨折の章で確かめ、3点で一致を確認した。現在の診療では装具や手術など固定法の選択肢は複数あり、本カードは柔道整復の型の記述に限る。教科書本文の頁の照合は未了（未解決事項参照）。
  curriculum:
    kokushi: 柔道整復師国試2022 必修6 定型的鎖骨骨折の診察および整復、必修7 定型的鎖骨骨折の固定
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-001
  domain: JL
  subdomain: 脱臼総論
  assertion:
    plain_statement_ja: 脱臼は、関節面の接触が失われた状態で、接触が完全に失われた完全脱臼と、一部が保たれた不完全脱臼（亜脱臼）に分けられる。成り立ちでは、外傷性脱臼のほか、先天性脱臼、麻痺や関節の病気による病的脱臼があり、脱臼を繰り返すものは反復性脱臼と呼ばれる。症状は、疼痛、関節部の変形、他動的に動かそうとするとばねのように抵抗する弾発性固定、関節の機能障害が代表的である。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6203
    source: 公益社団法人全国柔道整復学校協会 監修. 柔道整復学・理論編 改訂第7版. 南江堂; 2022
    doi: 10.15106/9784524233182
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂）、CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-6223
    - SRC-6207
  uncertainty: 3点で一致を確認：柔道整復学・理論編 改訂第7版（南江堂、2022）第Ⅱ章「関節の損傷」の脱臼の節、骨折・脱臼 改訂5版（南山堂、2023）第2章「脱臼の定義と分類」、標準整形外科学 第15版（医学書院、2023）で、完全脱臼・亜脱臼の分け方と症状が一致することを確かめた。症状の枠組みは TJ-078 を参照するが、同カードは脱臼と亜脱臼を分ける定義の記述を含まないため、定義は教科書3点で裏づけた。教科書本文の頁の照合は未了（未解決事項参照）。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論7 脱臼
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-002
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 肩関節の烏口下脱臼では、上腕骨頭が烏口突起の下へ転位し、肩峰の下が空虚になって陥凹し、弾発性固定がみられ、上腕骨頭を前方に触れる。診察では、整復の前に腋窩神経の働き（三角筋の収縮と肩の外側の感覚）と腋窩動脈・橈骨動脈の拍動を確かめる。整復のあとは、弾発性固定と肩峰下の空虚が消えたことと、血管・神経の状態を再び確かめる。柔道整復の施術では、整復のあと、上腕を体幹に接して下垂させ、肩関節を内旋位に保って固定するとされる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6221
    source: 公益社団法人全国柔道整復学校協会 監修. 柔道整復学・実技編 改訂第2版. 南江堂; 2012
    doi: 10.15106/9784524250349
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂）、CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-6203
    - SRC-6200
    - SRC-6207
  uncertainty: 固定の肢位は、教育上の型と現在の診療が分かれることがあるため「柔道整復の施術では〜とされる」の形で書いた。根拠の種類：柔道整復学・実技編 改訂第2版（南江堂、2012）と理論編 改訂第7版（南江堂、2022）の各論「肩関節脱臼」（合わせて1点）、柔道整復師国家試験出題基準 2022年版の必修16・17、標準整形外科学 第15版（医学書院、2023）で確かめ、3点で一致を確認した。固定肢位の表記について、分割案の候補文にあった「内転・内旋位」は、国家試験第33回（2025）午前問21の正答（軽度外転・30度水平屈曲・内旋位）、第31回の正答（軽度屈曲・内旋位）、認定実技審査要領（第3版 p.25）の標準である「患肢を体幹に内旋位で固定する方法」とも異なるため、要領と正答側の表記に合わせて「下垂・内旋位」とした（腋窩に枕子を入れるため、体幹に密着した内転位にはならない）。現在の研究では外旋位固定も検討されており、再発率で内旋位固定との優劣は定まっていない。整復直後の確認項目は国家試験第29回（2021）午前問16でも問われている。整復法の比較は TJ-052・TJ-053、反復性前方脱臼は OS-022 を参照する。教科書本文の頁の照合は未了（未解決事項参照）。
  curriculum:
    kokushi: 柔道整復師国試2022 必修16 肩関節烏口下脱臼の診察および整復、必修17 肩関節烏口下脱臼の固定
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JL-003
  domain: JL
  subdomain: 脱臼各論
  assertion:
    plain_statement_ja: 肩鎖関節の上方脱臼では、鎖骨の遠位端が上方へ転位し、肩鎖関節部の疼痛・腫脹と段差のある変形がみられ、鎖骨の遠位端を押すとばねのように沈んで戻る（ピアノキー徴候）。柔道整復の施術では、肩峰側を持ち上げて鎖骨の遠位端を下方へ圧迫して整復し、固定では鎖骨の遠位端を下方へ押さえながら上肢を挙上位に保つとされる（ロバート・ジョーンズ絆創膏固定など）。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6221
    source: 公益社団法人全国柔道整復学校協会 監修. 柔道整復学・実技編 改訂第2版. 南江堂; 2012
    doi: 10.15106/9784524250349
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂）、CC 表示なし
    legal_basis: B
    source_class: RESTRICTED
    corroboration:
    - SRC-6203
    - SRC-6200
    - SRC-6207
  uncertainty: 整復と固定の型は、教育上の型と現在の診療が分かれることがあるため「柔道整復の施術では〜とされる」の形で書いた。根拠の種類：柔道整復学・実技編 改訂第2版（南江堂、2012）と理論編 改訂第7版（南江堂、2022）の各論「鎖骨の脱臼」（合わせて1点）、柔道整復師国家試験出題基準 2022年版の必修14・15、国家試験第29回（2021）午前の問題と正答（整復は肩峰側を上げて鎖骨遠位端を下方へ圧迫する、ロバート・ジョーンズ絆創膏固定で最も圧迫をかける部位は鎖骨遠位端である）、標準整形外科学 第15版（医学書院、2023）で確かめ、3点で一致を確認した。転位の程度による分類の詳細は医学カードが担う範囲とし、本カードには書いていない。教科書本文の頁の照合は未了（未解決事項参照）。
  curriculum:
    kokushi: 柔道整復師国試2022 必修14 肩鎖関節上方脱臼の診察および整復、必修15 肩鎖関節上方脱臼の固定
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-001
  domain: JS
  subdomain: 初期の施術
  assertion:
    plain_statement_ja: 打撲、捻挫、挫傷などの軟部組織損傷に対する柔道整復の初期の施術では、患部を保護して安静を保ち、患肢を挙上し、圧迫と冷却で腫脹を抑えることを基本とし、必要に応じて固定する。痛みや腫脹を増すおそれのある処置は避け、経過をみながら次の施術へつなげる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6203
    source: 全国柔道整復学校協会（監修）、全国柔道整復学校協会・教育支援委員会教科書部会（編）. 柔道整復学・理論編 改訂第7版. 南江堂. 2022年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6200（柔道整復師国家試験出題基準2022年版 総論11 D 軟部組織損傷の初期処置）、SRC-1957（Dubois & Esculier 2020、PEACE の構成要素）。枠組みは TJ-040（PEACE & LOVE）も参照
  uncertainty: 出典内の位置：主出典の第II章 総論 6-1 整復法 E．軟部組織損傷の初期処置。確かめた資料の版と位置：柔道整復学・理論編 改訂第7版（南江堂、2022）同節、柔道整復師国家試験出題基準2022年版（医歯薬出版、2020）柔道整復理論 総論11 D、Dubois & Esculier（Br J Sports Med、2020）の PEACE の構成要素（保護・挙上・圧迫・損傷を悪化させる手段の回避）で、初期の施術の進め方について3点で一致を確認した。冷却は教科書の初期処置の伝統的な構成要素として記したが、PEACE では冷却を含む抗炎症手段の回避が提案されており、枠組みの違いは TJ-040 を参照すること。理論編の同節の頁は、公開された目次とシラバスでは確認できなかったため、章・節で位置を示す。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論11 初期の施術
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-002
  domain: JS
  subdomain: 足関節捻挫
  assertion:
    plain_statement_ja: 足関節の外側靱帯損傷では、受傷直後の診察だけでは靱帯損傷の程度を判断しにくく、受傷後4〜5日の遅発性の診察で重症度を評価しやすい。柔道整復の施術では、診察で損傷の程度を見立て、短期間の固定で疼痛と腫脹の緩和を図り、その後は固定に頼らない機能的な回復へ移行する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-1974
    source: 'Vuurberg G, Hoorntje A, Wink LM, van der Doelen BFW, van den Bekerom MP, Dekker R, et al. Diagnosis, treatment and prevention of ankle sprains: update of an evidence-based clinical guideline. Br J Sports Med. 2018;52(15):956'
    doi: 10.1136/bjsports-2017-098106
    pmid: '29514819'
    pmcid: null
    url: https://doi.org/10.1136/bjsports-2017-098106
    source_license: British Journal of Sports Medicine（CC表示を確認できず）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6203（柔道整復学・理論編 改訂第7版 各論・下肢の軟部組織損傷、足関節部）、SRC-6221（柔道整復学・実技編 改訂第2版 各論・下肢 足関節捻挫）
  uncertainty: 出典内の位置：主出典（TJ-060 と同じ足関節捻挫の診療ガイドライン）の遅発性身体診察と固定に関する推奨。受傷後4〜5日の遅発性の診察で重症度を評価しやすいことと、短期間の固定が疼痛と腫脹の緩和に有用なことは TJ-060 が担う根拠で、本カードはその根拠の上に柔道整復の診察と固定の型を置いた。型の裏づけは、理論編 改訂第7版 各論・下肢の軟部組織損傷（足関節部、養成校のシラバスで pp.396-402 と確認）と実技編 改訂第2版 各論・下肢「足関節捻挫」の章立てで確認した（書籍本文の逐語確認は未了）。骨折の除外の判定補助は TJ-061（Ottawa ankle rules）を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 各論・軟部組織損傷
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JS-003
  domain: JS
  subdomain: 肉ばなれ
  assertion:
    plain_statement_ja: 肉ばなれ（筋の挫傷）では、受傷直後に疼痛、腫脹、筋力低下の程度を確かめて損傷の程度を見立てる。初期は患部の安静と固定で経過をみて、治癒の進みに合わせて負荷を戻していく。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6203
    source: 全国柔道整復学校協会（監修）、全国柔道整復学校協会・教育支援委員会教科書部会（編）. 柔道整復学・理論編 改訂第7版. 南江堂. 2022年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-1964（Järvinen ら 2005、筋損傷の治療原則）、SRC-6200（柔道整復師国家試験出題基準2022年版 総論9 A 筋損傷、総論11 D イ 筋損傷の初期処置）、SRC-6221（柔道整復学・実技編 改訂第2版 各論の大腿屈筋群・下腿三頭筋の筋損傷）
  uncertainty: 出典内の位置：主出典の第II章 総論 4-3．筋の損傷（養成校のシラバスで pp.64-71 と確認）。確かめた資料の版と位置：同書同節、柔道整復師国家試験出題基準2022年版 総論9 A・総論11 D イ、Järvinen ら（Am J Sports Med、2005）の筋損傷の治療原則で、受傷直後の所見の確認と初期の安静・固定について3点で一致を確認した。筋損傷の治癒の枠組みは TJ-047、ハムストリング損傷の欠場期間と再発は TJ-058・TJ-059 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論9 軟部組織損傷
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JB-001
  domain: JB
  subdomain: 固定法
  assertion:
    plain_statement_ja: 柔道整復の固定では、損傷した部位を安静に保ち、関節を機能的な肢位に置き、固定の範囲を必要最小限にとどめる。固定の材料と方法は、損傷の部位と程度に合わせて選ぶ。固定の間も、患部の循環と神経の状態を確認する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6242
    source: 全国柔道整復学校協会（監修）、全国柔道整復学校協会・教科書委員会（編）. 包帯固定学 改訂第2版. 南江堂. 2014年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6200（柔道整復師国家試験出題基準2022年版 総論11 E 固定法、必修の固定肢位の項目）、SRC-1953（Beeharry & Ahmad 2024、固定の原則）、SRC-6245（上肢骨折の保存療法、固定法の章立て）
  uncertainty: 出典内の位置：主出典の第1章「固定」（固定の目的、固定の範囲、固定の肢位）。確かめた資料の版と位置：同書同章、柔道整復師国家試験出題基準2022年版 総論11 E 固定法と必修の固定肢位の項目、上肢骨折の保存療法（医歯薬出版、2005）の各章の固定法の構成、Beeharry & Ahmad（Cureus、2024）の固定の原則（安定した固定と血行の保持）で、固定の進め方について3点で一致を確認した。骨折治療の原則そのものは TJ-036 を参照し、本カードは柔道整復の固定の進め方に限る。理論編・実技編・包帯固定学は同じ学校協会・南江堂の教科書系列のため、3点確認では合わせて1点として数えた。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論11 初期の施術
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JB-002
  domain: JB
  subdomain: 固定法
  assertion:
    plain_statement_ja: 固定の後には、固定した部位より末梢の循環（皮膚の色と温度、腫脹）、感覚と運動の状態、固定のゆるみやずれ、皮膚の状態を確認する。異常があれば固定を調整し、必要に応じて医師へ相談する。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6203
    source: 全国柔道整復学校協会（監修）、全国柔道整復学校協会・教育支援委員会教科書部会（編）. 柔道整復学・理論編 改訂第7版. 南江堂. 2022年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6200（柔道整復師国家試験出題基準2022年版 総論11 F 固定後の確認）、SRC-6245（上肢骨折の保存療法「固定後，観察すべき事項」）
  uncertainty: 出典内の位置：主出典の第II章 総論 6-2 固定法 B．固定後の配慮。確かめた資料の版と位置：同書同節、柔道整復師国家試験出題基準2022年版 総論11 F 固定後の確認、上肢骨折の保存療法（医歯薬出版、2005）の「固定後，観察すべき事項」の項で、固定後の確認の項目について3点で一致を確認した。固定による関節拘縮の機序は TJ-073 を参照する。理論編の同節の頁は公開資料で確認できなかったため、章・節で位置を示す。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論11 初期の施術
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JB-003
  domain: JB
  subdomain: 包帯法
  assertion:
    plain_statement_ja: 基本包帯法には、環行帯、螺旋帯、蛇行帯、折転帯、亀甲帯、麦穂帯があり、巻く部位の太さや関節の有無と、被覆・圧迫・固定などの目的に応じて使い分ける。環行帯は同じ位置に重ねて巻き、螺旋帯は包帯を重ねながららせん状に進み、蛇行帯は間隔をあけて巻いて仮どめに用い、折転帯は太さの変わる部位で包帯を折り返しながら巻き、亀甲帯と麦穂帯は関節部で8の字を描くように巻く。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6242
    source: 全国柔道整復学校協会（監修）、全国柔道整復学校協会・教科書委員会（編）. 包帯固定学 改訂第2版. 南江堂. 2014年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6244（南山堂 医学大辞典、包帯法の項）、SRC-6200（柔道整復師国家試験出題基準2022年版 必修34 包帯法、総論14 包帯法）
  uncertainty: 出典内の位置：主出典の第5章「基本包帯法」。確かめた資料の版と位置：同書同章（環行帯、螺旋帯、蛇行帯、折転帯、亀甲帯、麦穂帯の6種の章立て）、南山堂 医学大辞典（南山堂、2006）の包帯法の項（基本包帯法として環行帯・螺旋帯・折転帯・亀甲帯・麦穂帯を挙げ、蛇行帯も四肢の包帯法として記載）、柔道整復師国家試験出題基準2022年版 必修34・総論14（基本包帯法の種類と適応）で、基本包帯法の種類について3点で一致を確認した。分割案の候補文は5種だったが、3点確認では亀甲帯を含む6種が一致したため6種で記した。第28回柔道整復師国家試験の必修問題でも基本包帯法として同じ範囲が問われている（問題の解説は包帯固定学 p.16 を引く）。各巻き方の説明は、包帯固定学の章立てと国家試験の出題内容の範囲で自作した。
  curriculum:
    kokushi: 柔道整復師国試2022 必修34 包帯法
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JH-001
  domain: JH
  subdomain: 後療法
  assertion:
    plain_statement_ja: 後療法は、患部の状態と治癒の進み具合を確かめてから始め、固定の継続の要否を見直しながら進める。進め方は、可動域の回復、筋力の回復、日常生活への復帰の順を基本とする。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6203
    source: 全国柔道整復学校協会（監修）、全国柔道整復学校協会・教育支援委員会教科書部会（編）. 柔道整復学・理論編 改訂第7版. 南江堂. 2022年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6200（柔道整復師国家試験出題基準2022年版 総論12 後療法）、SRC-5901（理学療法ガイドライン 第2版）、SRC-6221（柔道整復学・実技編 改訂第2版 第I章 K 後療法）
  uncertainty: 出典内の位置：主出典の第II章 総論 6-3．後療法。確かめた資料の版と位置：同書同節、柔道整復師国家試験出題基準2022年版 総論12 後療法（固定の継続、手技療法、運動療法、物理療法、後療法の適否の確認）、理学療法ガイドライン第2版（医学書院、2021）の運動療法の進め方で、後療法の進め方について3点で一致を確認した。実技編 改訂第2版 第I章 K．後療法・L．治癒の判定にも同じ進め方が置かれる（同じ教科書系列のため独立した資料としては数えていない）。運動療法の負荷設定の数値は PT1 の ET-001・ET-004 を参照し、本カードには数値を書いていない。理論編の同節の頁は公開資料で確認できなかったため、章・節で位置を示す。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論12 後療法
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JH-002
  domain: JH
  subdomain: 後療法
  assertion:
    plain_statement_ja: 後療法の手技療法には、軽擦法、強擦法、揉捏法、叩打法、振戦法、圧迫法、伸長法の基本型があり、損傷の状態に合わせて選ぶ。運動療法では、関節可動域の訓練と筋力の訓練を組み合わせ、痛みを増さない範囲で段階的に負荷を上げていく。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6203
    source: 全国柔道整復学校協会（監修）、全国柔道整復学校協会・教育支援委員会教科書部会（編）. 柔道整復学・理論編 改訂第7版. 南江堂. 2022年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6200（柔道整復師国家試験出題基準2022年版 総論12 B 手技療法・C 運動療法）、SRC-5901（理学療法ガイドライン 第2版）
  uncertainty: 出典内の位置：主出典の第II章 総論 6-3．後療法 C．手技療法・D．運動療法。確かめた資料の版と位置：同書同節、柔道整復師国家試験出題基準2022年版 総論12 B 手技療法（基本型として軽擦法、強擦法、揉捏法、叩打法、振戦法、圧迫法、伸長法が挙げられる）・C 運動療法、理学療法ガイドライン第2版で、手技療法と運動療法の組み合わせについて3点で一致を確認した。徒手療法の手技の細かなパラメータは一次資料の照合が済んでいないため、本カードは総論にとどめ、効果の主張は書いていない。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論12 後療法
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JH-003
  domain: JH
  subdomain: 施術終了の判断
  assertion:
    plain_statement_ja: 施術の終了は、損傷の治癒と機能の回復を確認して判断する。治癒が遅れる場合や合併症が疑われる場合は、施術を中止して医師へ紹介する。脱臼と骨折の施術は、応急手当の場合を除いて医師の同意のもとで行われることが法に定められており、経過の判断では医科との連携が前提になる。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6221
    source: 全国柔道整復学校協会（監修）、全国柔道整復学校協会・教科書委員会（編）. 柔道整復学・実技編 改訂第2版. 南江堂. 2012年
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 書籍（南江堂、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6200（柔道整復師国家試験出題基準2022年版 総論13 施術終了の判断）、SRC-5456（柔道整復師法第17条）
  uncertainty: 出典内の位置：主出典の第I章 総論 L．治癒の判定、I．医科との連携。確かめた資料の版と位置：同書同節、柔道整復師国家試験出題基準2022年版 総論13 施術終了の判断（治癒の判断、施術を中止する判断）、柔道整復師法第17条（脱臼又は骨折の患部への施術には医師の同意が要ること）で、終了の判断と医師への紹介の進め方について3点で一致を確認した。偽関節の定義と分類は TJ-071・TJ-072、変形治癒は TJ-076 を参照する。
  curriculum:
    kokushi: 柔道整復師国試2022 柔道整復理論 総論13 施術終了の判断
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JK-001
  domain: JK
  subdomain: 業務の制限
  assertion:
    plain_statement_ja: 柔道整復は、医師である場合を除き、柔道整復師の免許を受けた者でなければ業として行うことができない。柔道整復師は、外科手術を行うこと、薬品を投与すること、薬品の投与の指示をすることなどが禁止されている。また、柔道整復師は、正当な理由がなく、その業務上知り得た人の秘密を漏らしてはならず、この義務は柔道整復師でなくなった後も続く。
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
    corroboration: null
  uncertainty: 出典内の位置：柔道整復師法第15条（業務の禁止）、第16条（外科手術、薬品投与等の禁止）、第17条の2（秘密を守る義務）。e-Gov 法令検索の現行法で確認した（2026-12-06）。分割案と依頼文は「名称の独占」も本カードの範囲としたが、現行法に柔道整復師の名称の使用そのものを制限する明文の規定は見当たらず（全文で「名称」に当たるのは第24条第1項第2号の施術所の名称のみ）、カードには書かなかった。未解決事項も参照。免許・受験資格の概要は ME-107 を参照。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JK-002
  domain: JK
  subdomain: 施術の制限
  assertion:
    plain_statement_ja: 柔道整復師が脱臼または骨折の患部に施術するには、医師の同意を得なければならない。同意を得ていない場合は施術できないが、応急手当を行う場合はこの限りでない。療養費の支給でも、骨折と脱臼については、緊急の場合を除き、あらかじめ医師の同意を得ていることが必要とされる。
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
    corroboration: SRC-6261（厚生労働省の公表ページ。骨折及び脱臼については、緊急の場合を除き、あらかじめ医師の同意が必要であること）による
  uncertainty: 出典内の位置：柔道整復師法第17条（施術の制限）。法の例外は「応急手当をする場合」で、療養費側の例外は「緊急の場合」と文言が異なる点に注意する。JD の施術適否の判定（診察の手順側）とは役割を分ける。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JK-003
  domain: JK
  subdomain: 施術所
  assertion:
    plain_statement_ja: 施術所を開設した者は、開設後10日以内に、開設の場所や業務に従事する柔道整復師の氏名など省令で定める事項を都道府県知事に届け出なければならない。届出事項に変更があったときと、施術所を休止・廃止・再開したときも、その日から10日以内に届出が要る。施術所の構造設備は省令で定める基準に適合しなければならず、基準として、6.6平方メートル以上の専用の施術室、3.3平方メートル以上の待合室、施術室の室面積の7分の1以上に相当する部分を外気に開放し得ること（これに代わる適当な換気装置があるときを除く）、施術に用いる器具や手指等の消毒設備が求められる。開設者は、施術所を常に清潔に保ち、採光、照明および換気を充分にするなどの衛生上必要な措置も講じなければならない。施術所に関する広告は、柔道整復師である旨とその氏名および住所、施術所の名称・電話番号・所在の場所、施術日または施術時間、その他厚生労働大臣が指定する事項に限られ、その場合でも技能、施術方法、経歴に関する事項は広告できない。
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
    corroboration: SRC-6260（柔道整復師法施行規則。第17条が届出事項、第18条が構造設備基準、第19条が衛生上必要な措置を定める）による
  uncertainty: 出典内の位置：柔道整復師法第19条（施術所の届出。第2項は休止・廃止・再開の届出）、第20条（施術所の構造設備等）、第24条（広告の制限）。構造設備の数値と衛生措置の内容は施行規則第18条・第19条による。依頼文の指定は法第19条・第24条と施行規則だったが、構造設備の根拠条文は法第20条であるため、あわせて根拠とした。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JK-004
  domain: JK
  subdomain: 療養費
  assertion:
    plain_statement_ja: 柔道整復師の施術に係る療養費の支給対象は、急性または亜急性で、外傷性が明らかな骨折、脱臼、打撲および捻挫（いわゆる肉ばなれを含む）であり、内科的原因による疾患は対象にならない。単なる肩こりや筋肉疲労は対象外で、保険医療機関で同じ負傷の治療を受けている間も支給対象にはならない。骨折と脱臼については、緊急の場合を除き、あらかじめ医師の同意を得ていることが必要である。療養費は、患者がいったん費用を支払い保険者に請求する償還払いが原則だが、柔道整復では、患者の委任を受けて施術管理者が保険者に請求する受領委任の取扱いが例外的に認められている。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6262
    source: 厚生労働省. 柔道整復師の施術に係る療養費について（平成22年5月24日 保発0524第2号、令和6年5月29日 保発0529第3号による改正までを反映した現行版）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-6261（厚生労働省の公表ページ。支給対象の負傷、医師の同意、受領委任の取扱い、対象外の例）による
  uncertainty: 出典内の位置：通知の支給対象の定め（急性又は亜急性の外傷性が明らかな骨折、脱臼、打撲及び捻挫で、内科的原因による疾患ではないもの）。分割案の文言には「挫傷（肉ばなれ）等」とあったが、厚生労働省の公表する対象の列挙では肉ばなれは捻挫に含めて示されており、カードはその形にした。通知の最終改正は令和6年5月29日 保発0529第3号までを現行版の収載で確認した。それ以降の改正の有無は未確認で、未解決事項に残す。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: JK-005
  domain: JK
  subdomain: 施術管理者
  assertion:
    plain_statement_ja: 受領委任を取り扱う施術管理者になるには、柔道整復師の資格取得後の実務経験が3年以上あることと、登録を受けた研修実施者が行う施術管理者研修の課程を修了していることが必要である。実務経験のうち、保険医療機関で従事した期間は2年までしか算入できない。この3年以上の要件は令和6年4月1日から適用されており、それ以前は実務経験2年以上（うち保険医療機関で従事した期間は1年まで）だった。
    condition:
      region: 日本
      対象: 柔道整復師の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-6263
    source: 厚生労働省. 柔道整復師の施術に係る療養費の受領委任を取扱う施術管理者の要件について（平成30年1月16日 保発0116第2号、令和6年2月21日 保発0221第2号による一部改正）
    doi: null
    pmid: null
    pmcid: null
    url: null
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：通知の別紙1（受領委任の届出・申出に必要となる実務経験期間）。令和6年2月21日 保発0221第2号による一部改正で、実務経験が2年以上（うち保険医療機関で従事した期間は1年まで）から3年以上（うち2年まで）へ引き上げられ、令和6年4月1日から適用されたことを、改正通知の本文で確認した。施術管理者研修の修了があわせて要件であることは、受領委任の協定書・取扱規程の文言による。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## 3. 未解決事項

1. 出題基準2022年版の頁数：医歯薬出版の公式ページでは164頁、書店情報では132頁とされ不一致。本文・目次の確認には影響しないが、登録時の書誌確認が残る。
2. 柔道整復師法の条文確認は厚生労働省の法令データベースで行った。e-Gov 法令検索の現行ページは SRC-5456 の登録 URL が到達することを独立検証で確認済みで、JU-001 の uncertainty の記述もそれに合わせて直した。
3. 標準整形外科学の現行版：書店情報で第16版の刊行が示されるが、その目次を確認できなかった。JD-001 の裏づけは目次を確認できた第15版（2023年）で行っており、第16版での照合が残る。
4. 教科書の3点確認の水準：パートAの教科書カード（JU-002、JU-003、JM-001、JM-002、JD-001、JD-003、JD-004）は、目次・項目・養成校シラバスによる構成レベルの照合で、書籍本文の頁対照は未実施。依頼文は uncertainty に「確かめた資料の版と頁」を書くことを求めているが、頁は確認できなかったため各カードに「頁は未確認」と明記した。頁の記入が受け入れの条件になる場合は、書籍現物の確認が必要。
5. 療養費の留意事項通知：施術録への記載要件の一部は近畿厚生局の公表資料で確認したが、施術録の作成・保存に関する要件そのものは通知本文での直接確認が残る。
6. 解剖学 改訂第2版：養成校のシラバス（令和8年度）で現行の指定教科書として使用されていることを確認したが、改訂第3版の有無は未確認。

- 教科書本文の頁の照合：SRC-6203・6207・6221・6223 はいずれも有料の書籍で、本文の頁レベルでの照合は未了である。確認できたのは版・ISBN・目次（章・節の構成）までと、国家試験の問題・正答および日本柔道整復師会の解説による内容確認である。登録側の書籍照合で頁を補う必要がある。例外として、Colles骨折の固定については日本柔道整復師会の解説が柔道整復学・理論編 改訂第5版の pp.232-235 を引用していることを確認した（JF-004 の uncertainty に記録）。
- 出題基準 2022年版（SRC-6200）の ISBN は出典表に記載したが、頁数が情報源で一致しない（医歯薬出版の公式ページは164頁、書店情報は132頁）。登録側の現物確認で確定してほしい。
- JF-003 の治癒の各段階の時期の数値は、書籍本文の照合で3点の一致が取れれば追記できる。

- 教科書（理論編・実技編・包帯固定学）の本文の逐語確認は未了。確認は、出版社の公開目次、図書館の書誌、養成校のシラバスに示された頁範囲、国家試験の出題内容の範囲で行った。理論編 第II章6（治療法）の各節と実技編の各章の頁は公開資料で確認できず、uncertainty では章・節で位置を示した。取り込みの前に、書籍を所蔵する側で本文の照合をしてほしい。
- 実技編 改訂第2版（SRC-6221）の刊行年は未確定である：作成パート間で 2012年と 2019年（電子版の発売日 2019年3月31日に基づく）に分かれ、医書.jp の書誌は印刷版発行年月を2026年2月と表示する。本ファイルでは出典表・カードとも 2012年でそろえたが、ISBN からは確定できなかった。登録側で奥付を確認し、全箇所を統一してほしい。
- 出題基準2022年版の内部の頁：項目構成は医歯薬出版の公開目次で確認した。頁は前身の2020年版の公式PDF（総論11〜14 が pp.89-90、必修の包帯法が p.26）で確認した範囲にとどまり、2022年版そのものの頁は未確認。
- JS-001 の冷却：PEACE（SRC-1957）では冷却を含む抗炎症手段の回避が提案されており、教科書の初期処置の構成要素としての冷却とは温度差がある。カードは柔道整復の初期の施術の型として書き、uncertainty にその旨を明記した。

- kokushi は5件とも null とした。柔道整復師国家試験出題基準2022年版は書籍（柔道整復研修試験財団編）で、原典を確認できなかったためである。分割案では JK-001・JK-002・JK-003 が必修4（柔道整復師法・施行令・施行規則）、JK-004・JK-005 が必修3（社会保障と医療経済）とされているので、原典で確かめられれば「柔道整復師国試2022 必修4 …」の形式で追記すること。
- JK-001 の「名称の独占」：分割案と依頼文は本カードの範囲に含めたが、現行の柔道整復師法に名称使用の制限の明文規定は見当たらなかった。分割案側の前提との食い違いとして、登録側で確認されたい。
- JK-004 の通知（平成22年5月24日 保発0524第2号）は、令和6年5月29日 保発0529第3号による改正までを反映した現行版で確認したが、地方厚生局のページには明細書交付の義務化に伴う関係通知の一部改正の案内があり、令和6年5月29日以降の改正の有無は最終確認が残る。
- SRC-6260（柔道整復師法施行規則）の条文は、厚生労働省の法令データと自治体の公式ページに引用された条文で確認した。e-Gov 法令検索の施行規則そのもののページでの照合は、取り込み時に行われたい。
- JG-001・JG-002 は、『柔道整復学・理論編』付録「注意すべき疾患」など教科書本文の頁を確認できれば、公式文書との3点確認で第2陣に回せる。
- 新規出典の指定範囲 SRC-6260〜6279 のうち、SRC-6264〜6279 は未使用。

## 4. 作らなかった候補

| 分割案の候補 | 理由（参照先のカード、または確かめた資料） |
|---|---|
| JM-001 個別の構造物の体表投影の位置（数値を含む具体的な位置関係） | 教科書本文の頁対照ができず、3点で同じ内容を確かめられなかったため作らなかった。確かめた資料：解剖学 改訂第2版（医歯薬出版、2008年）第8章「体表解剖」の構成、出題基準2022年版 解剖学11、柔道整復学・理論編 改訂第7版（南江堂、2022年）の付録。JM-001 は分野の位置づけと触診の目印としての使い方に絞って作成した |
| JM-002 関節包内運動（転がり・滑り・軸回転など）の詳細 | 3点で本文確認できなかったため作らなかった。確かめた資料：出題基準2022年版 運動学、柔道整復学・理論編 改訂第7版、関節可動域表示ならびに測定法（2022年4月改訂、SRC-5902）。JM-002 は骨運動としての表し方と自動・他動運動の区別、他動運動による測定の原則に絞って作成した |
| JM-002 歩行周期 | PT1 の KN-001 を参照するものとして作らない（依頼文の決まり） |
| JU-003 医療事故が起きた場合の報告・対応の具体的な手順 | 出題基準の項目（必修2 医療事故と医療過誤）以外の資料で手順の本文を確認できず、3点を満たさなかったため作らなかった。JU-003 は施術前の適否確認と施行時・施行後の確認に絞って作成した |
| JU-002 倫理綱領にない内容（説明と同意、他の医療職との連携の明示） | 日本柔道整復師会の倫理綱領の全文を確認したが、文面にこれらの明示はなかったため JU-002 の主張に含めなかった。説明と同意は JD-003 で扱った |

- JF 高齢者の骨折：参照のみのため作らない。骨粗鬆症と高齢者に多い骨折は医学カード BD-001〜006 と PT1 の MS-001 が担う（依頼文の「参照」6件の1つ）。
- JL 肘内障：参照のみのため作らない。医学カード OS-029・OS-030 が担う（依頼文の「参照」6件の1つ）。
- JF-003 の各段階の時期（週数などの数値）：柔道整復学・理論編には骨折の癒合日数の記載があるが、3点で一致した数値を確認できなかったため、カードには数値を書かなかった。確かめた資料は柔道整復学・理論編 改訂第7版、骨折・脱臼 改訂5版、Einhorn & Gerstenfeld 2015（SRC-1952）。
- JL-002 の固定期間：3〜4週とされることが多いが、3点で一致を確認できなかったため書かなかった。

| 分割案の候補 | 理由（参照先のカード、または確かめた資料） |
|---|---|
| JS 捻挫の分類 | 参照（TJ-039。捻挫の重症度分類は既存の医学カードが担うため、JS では作らない） |
| JS アキレス腱断裂 | 参照（TJ-067 診断テスト、TJ-068 手術と保存の比較） |
| JH 高齢者の外傷予防 | 参照（AG-004 介護予防マニュアル第4版、PT1 の DP-002 フレイル・DP-003 サルコペニア・DP-004 ロコモ度テスト） |

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| JG 骨折と鑑別すべき骨腫瘍の警告所見と紹介判断（JG-001） | 教科書の3点確認がそろわなかったため作らなかった。確かめた資料は次のとおり。国立がん研究センター希少がんセンター「骨肉腫」（公式文書。数週間から数か月持続する局所の疼痛や腫脹、運動時痛から安静時痛への進行、軽微な外力による病的骨折を確認したが1点のみ）。『柔道整復学・理論編 改訂第7版』（全国柔道整復学校協会監修、南江堂、2022年、ISBN 978-4-524-23318-2）は付録に「注意すべき疾患」があることを目次で確認したが、本文の警告所見の列挙は照合できなかった。MSDマニュアル家庭版にも当たったが医学百科のため使わない。骨腫瘍の各論は BO-001・BO-003・BO-006・BO-010・BO-011 を参照 |
| JG 外傷と鑑別すべき化膿性疾患（骨髄炎・化膿性関節炎）の警告所見と紹介判断（JG-002） | 教科書の3点確認がそろわなかったため作らなかった。確かめた資料は次のとおり。日本化学療法学会雑誌の化膿性関節炎の症例報告（発熱、関節の熱感・腫脹・疼痛・可動域制限の記載はあるが単一症例で、警告所見の総論の裏づけにはならない）。『柔道整復学・理論編 改訂第7版』は目次の確認にとどまる。感染症の治療ガイドライン（JAID/JSC 感染症治療ガイドラインの骨・関節感染症）の本文には当たれなかった。化膿性疾患の各論は NI-023・NI-024・NI-025 を参照 |
| JG 成人の一次救命処置 | 参照（NT-001）のため作らない（依頼文の決定） |

## 5. 納品前検証の記録（作成時）

- 出典の重複確認：新規8件（出題基準2022年版、療養費の概要、倫理綱領、柔道整復学・理論編 改訂第7版、解剖学 改訂第2版、社会保障制度と柔道整復師の職業倫理、療養費の留意事項通知、標準整形外科学）は、割り当て前に `data/sources/sources.yaml` を出典名で検索し、既存 SRC がないことを確認した。柔道整復師法（SRC-5456）、医療法（SRC-5865）、関節可動域表示ならびに測定法（SRC-5902）は既存番号を再利用した。
- 条文の確認：柔道整復師法の第2条、第15条、第16条、第17条、第17条の2は厚生労働省の法令データベースに掲載された現行条文で全文を確認した。医療法第1条の4第2項も同データベースの現行条文で確認した（いずれも2026-12-06）。
- 出題基準の確認：目次全文を医歯薬出版の公式ページで確認した（必修問題出題基準、解剖学、運動学、柔道整復理論（総論）の各項目）。kokushi の値はすべてこの目次で確かめた項目名で書いた。
- 教科書の確認：柔道整復学・理論編 改訂第7版の目次は電子版の公開目次で確認した（第I章2、第II章4-2・5、6-1・6-2、付録）。解剖学 改訂第2版の第8章「体表解剖」の構成は、出版社の目次と養成校のシラバス（同書を教科書とする授業計画）で確認した。標準整形外科学 第15版の目次は書誌データベースと書店の目次情報で確認した。
- 倫理綱領の確認：全文（全5項目、昭和62年6月14日制定）を日本柔道整復師会の公式サイトに掲載された同会65周年記念誌で確認した。
- 資料の独立性の扱い：理論編（南江堂、全国柔道整復学校協会教育支援委員会教科書部会 編）と、解剖学・社会保障制度と柔道整復師の職業倫理（医歯薬出版、著者が異なる）は、出版社・編著者が異なるため別の資料として数えた。柔道整復学・実技編 改訂第2版（南江堂、同系列）は理論編と同一の1点として扱い、独立した裏づけに数えていない。医療概論（東洋療法学校協会 編、医歯薬出版）は、あん摩マッサージ指圧師・はり師・きゅう師の養成向けの教科書であるため、柔道整復の資料としては採用しなかった。
- 参照カードの確認：TJ-045（四肢血管損傷の hard signs）と TJ-043（末梢神経損傷の分類）は `data/facts/TJ.yaml` の実物を読んで内容を確認した。
- 形式の確認：カード YAML（9件）はパースと `schema/fact.schema.json` による検証を通過し、エラー0件。全カードで condition.region（日本）と対象（柔道整復師の学生）が設定され、出典表と カード側の SRC 参照（主出典・corroboration の合計11件）が過不足なく一致した。「 #」を含む値は引用符で囲んだ（uncertainty の3点確認の文）。

- 出典の重複確認：data/sources/sources.yaml を出典名（柔道整復学・標準整形外科学・骨折・脱臼・出題基準）で検索し、本パートの新規5件はいずれも未登録であることを確認した（柔道整復関連の登録済みは柔道整復師法・柔道整復師学校養成施設指定規則の法令のみ）。SRC-1952（Einhorn 2015）は TJ-035 の出典として登録済みで再利用した（DOI 10.1038/nrrheum.2014.164、PMID 25266456 は登録の値どおり）。
- 書誌の確認：柔道整復学・理論編 改訂第7版（2022、南江堂、ISBN 978-4-524-23318-2、DOI 10.15106/9784524233182）と実技編 改訂第2版（2012、南江堂、ISBN 978-4-524-25034-9、DOI 10.15106/9784524250349）は出版社の電子書籍ページ（医書.jp）と書店の目録で、標準整形外科学 第15版（2023、医学書院、ISBN 978-4-260-04936-8）は医学書院の公式ページで、骨折・脱臼 改訂5版（2023、南山堂、ISBN 978-4-525-32005-8）は書誌データベースで確認した。理論編と実技編は同じ編者・出版社のため、3点確認では合わせて1点と数えた。
- 出題基準の項目番号は、医歯薬出版の公式書籍ページに掲載された「柔道整復師国家試験出題基準 2022年版」の目次で原典確認した（必修6・7 定型的鎖骨骨折、必修10・11 コーレス（Colles）骨折、必修14・15 肩鎖関節上方脱臼、必修16・17 肩関節烏口下脱臼、柔道整復理論 総論6 骨折・総論7 脱臼）。依頼文の様式例にあった番号（必修8）は実番号と異なるため、kokushi には実番号で書いた。
- JL-002 の固定肢位は、分割案の候補文の「内転・内旋位」をそのまま写さず、国家試験の正答（第33回・第31回）と認定実技審査要領（第3版 p.25）の標準（患肢を体幹に内旋位で固定する方法）に合わせた。理由は JL-002 の uncertainty に記録した。
- 参照カードの実在確認：TJ-035・TJ-037・TJ-052・TJ-053・TJ-078・OS-022・OS-029・OS-030・BD-001〜006・MS-001 はリポジトリの実物で存在と内容を確認した。依頼文が指摘するとおり PA-003 は存在しないが、本パートのカードでは PA-003 を参照していない。

- 参照カードの実物確認：TJ-060 を data/facts/TJ.yaml で読み、主出典が SRC-1974（Vuurberg ら 2018、足関節捻挫の診療ガイドライン）であることと、遅発性診察（受傷後4〜5日）と短期間の固定の記載を確認した。TJ-036・TJ-039・TJ-040・TJ-047・TJ-058・TJ-059・TJ-061・TJ-067・TJ-068・TJ-071・TJ-072・TJ-073・TJ-076 の主張も同じファイルで確認した。
- 出題基準の項目確認：2022年版の出版社（医歯薬出版）の公開目次で、総論9 軟部組織損傷、総論11 初期の施術（D 軟部組織損傷の初期処置、E 固定法、F 固定後の確認）、総論12 後療法、総論13 施術終了の判断、総論14 包帯法、必修34 包帯法を確認した。手技療法の基本型7種（軽擦法、強擦法、揉捏法、叩打法、振戦法、圧迫法、伸長法）は、2020年版の公式PDFの本文でも同じ列挙を確認した。
- 教科書の書誌と章立ての確認：理論編 改訂第7版（ISBN 978-4-524-23318-2、2022年、南江堂）は出版社の電子書籍ストアと図書館目録で確認し、目次で 6-1 E 軟部組織損傷の初期処置、6-2 固定法（固定施行時の配慮、固定後の配慮）、6-3 後療法（手技療法、運動療法）の章立てを確認した。包帯固定学 改訂第2版（ISBN 978-4-524-26577-0、2014年、南江堂）は図書館目録で書誌を確認し、目次で第1章 固定（固定の目的、固定の範囲、固定の肢位）と第5章 基本包帯法（環行帯、螺旋帯、蛇行帯、折転帯、亀甲帯、麦穂帯）の章立てを確認した。実技編 改訂第2版（ISBN 978-4-524-25034-9）は出版社の電子書籍ストアで目次を確認した（第I章に整復・固定後の確認、後療法、治癒の判定、医科との連携の節がある）。
- 3点確認の数え方：全国柔道整復学校協会・南江堂の教科書系列（理論編・実技編・包帯固定学）は監修と出版社を同じくするため、合わせて独立した1点として数えた。各カードの残りの点は、出題基準（公式文書）、原著論文・診療ガイドライン、異なる出版社（医歯薬出版、南山堂）の成書で構成した。
- JB-003 の変更：分割案の候補文は基本包帯法を5種としていたが、包帯固定学の章立てと南山堂 医学大辞典の記載で亀甲帯を含む6種が一致したため、6種で作成した。
- 数値：カードに書いた数値は「受傷後4〜5日」（JS-002）のみで、これは教科書ではなく診療ガイドライン（SRC-1974）に基づく。教科書由来の数値は書いていない。
- 効果の主張：3点確認の方法では効果の主張を作っていない。JS-002 の固定の位置づけは診療ガイドラインに基づく記述にとどめた。
- 形式：(b) の YAML はパースでき、全9件に region（日本）と対象（柔道整復師の学生）があり、publication_info は created '2026-12-06'・status draft・他は null。pmid・doi は文字列で書いた。

- JK-001・JK-002・JK-003：柔道整復師法の現行条文を e-Gov 法令検索（https://laws.e-gov.go.jp/law/345AC1000000019）で確認した。第15条（業務の禁止：医師である場合を除き柔道整復師でなければ業として柔道整復を行ってはならない）、第16条（外科手術、薬品投与等の禁止）、第17条（施術の制限：医師の同意と応急手当の例外）、第17条の2（秘密を守る義務）、第19条（施術所の届出：開設後10日以内、休止・廃止・再開も10日以内）、第20条（施術所の構造設備等）、第24条（広告の制限：列挙事項のみ、第2項で技能・施術方法・経歴を除外）。「名称の独占」は、現行法の全文で「名称」を検索し、第24条第1項第2号（施術所の名称）以外に当たらないことを確認した。
- JK-003 の施行規則：柔道整復師法施行規則（平成2年厚生省令第20号）の第17条（届出事項）、第18条（構造設備基準：6.6平方メートル以上の専用の施術室、3.3平方メートル以上の待合室、室面積の7分の1以上の外気開放または換気装置、消毒設備）、第19条（衛生上必要な措置：清潔の保持、採光・照明・換気を充分にすること）を、厚生労働省の法令データに収載された条文と、神奈川県・香川県・姫路市・荒川区・神戸市など自治体の公式ページに引用された条文が一致することで確認した。
- JK-002・JK-004：厚生労働省の公表ページ「柔道整復師等の施術にかかる療養費の取扱いについて」（https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/iryouhoken/jyuudou/index.html）で、保険の対象は骨折、脱臼、打撲及び捻挫（いわゆる肉ばなれを含む）であること、骨折と脱臼は緊急の場合を除きあらかじめ医師の同意が必要なこと、療養費は償還払いが原則で受領委任が例外的に認められていること、単なる肩こり・筋肉疲労は対象外であること、保険医療機関で同じ負傷の治療中は対象にならないことを確認した。依頼文の「柔道整復の施術に係る療養費の概要」はこのページに当たる。
- JK-004 の通知：現行の「柔道整復師の施術に係る療養費について」（平成22年5月24日 保発0524第2号）は九州厚生局の現行版の収載で、最終改正が令和6年5月29日 保発0529第3号であることを確認した。
- JK-005：改正通知（令和6年2月21日 保発0221第2号）の本文（厚生労働省の PDF）で、一部改正後の別紙1に「実務経験期間は3年以上（うち、保険医療機関で従事した期間は2年まで）」とあること、令和6年4月1日から適用されることを確認した。改正前は2年以上（うち1年まで）。令和6年2月21日付け事務連絡（疑義解釈資料）も「令和6年度より原則3年以上」への引き上げを示している。
- JG-001・JG-002：3点確認のための探索範囲は (c) に記録した。警告所見の列挙が柔道整復学の教科書にしかない形では確認できず、依頼文の決まり1により作らなかった。
- 出典の重複確認：割り当て前に data/sources/sources.yaml を出典名で検索した。柔道整復師法は SRC-5456 で登録済みのため再利用した。柔道整復師法施行規則、厚生労働省の療養費の公表ページ、療養費の通知（保発0524第2号）、施術管理者の要件の通知（保発0116第2号）は未登録だったため、指定範囲の SRC-6260〜6263 を新規に割り当てた（SRC-6264〜6279 は未使用）。
- YAML の値に「 #」を含むものはない。フェンスなしのリスト形式で記載した。kokushi は出題基準2022年版の原典を確認できなかったため全件 null とした。
（組み立て時の機械検証）パート間の出典の二重登録を一本化し（出題基準2022年版→SRC-6200、柔道整復学・理論編→SRC-6203、標準整形外科学→SRC-6207、柔道整復学・実技編→SRC-6221）、出典表の「使うカード」は組み立て時にカード側の参照から再計算した。カード全件の YAML パースとスキーマ照合、region の設定は §6 の独立検証で最終確認する。

## 6. 納品前検証の記録（独立検証）

作成者と別の検証者が、完成ファイル（31件）を原典・公式情報と照合した。要点は次のとおり。

- 機械検証は全て合格：YAML パース可、スキーマ検証エラー0件、id の重複・欠番なし、region と対象は全件設定済み、出典表とカードの SRC 参照は双方向で完全一致、新規 SRC の使用実績（17件）と未使用範囲の申告が一致。再利用9件はリポジトリの登録値と全件一致した。
- 法令は全件一致：e-Gov の現行全文で柔道整復師法 第2条・第15条・第16条・第17条・第17条の2・第19条・第20条・第24条と施行規則 第17〜19条を確認し、JU-001・JK-001〜JK-003 と一致した。JK-001 が「名称の独占」を書かなかった判断は妥当である（法文中の「名称」は第24条第1項第2号の施術所の名称のみ）。施術管理者の要件（実務経験3年以上、令和6年4月1日適用）は保発0221第2号・第3号の本文で確認し、JK-005 と一致した。
- 書誌は、照合できた13件（SRC-1952・1953・1957・1964・1974、SRC-6203・6242 など）が一致した。
- 検証を受けて直した点：(1) JL-002 の uncertainty が認定実技審査要領の文言として引いていた「肩関節下垂・内旋位」は要領本文に見当たらなかったため、実文言（第3版 p.25「患肢を体幹に内旋位で固定する方法」）に差し替えた（§5 の該当行も同じ）。(2) SRC-6221（実技編）の刊行年は出典表と JH-003 で 2012年と 2019年に分かれていたため、出典表の 2012年にそろえ、未確定である旨を §3 に明記した。(3) SRC-6203 の DOI（10.15106/9784524233182）が出典表にだけ無かったため出典表に補った。(4) §3 に残っていた一本化前の旧 SRC 番号（6220〜6224）への言及を現行番号に直し、出題基準の ISBN についての誤った記述（「出典表に書いていない」）を、頁数の不一致が残件である形に訂正した。(5) JU-001 の「e-Gov の URL は特定できなかった」という記述は SRC-5456 の登録 URL と矛盾するため直した。
- 未解決として残したもの：標準整形外科学は第16版（医学書院、2026年2月2日刊行、ISBN 978-4-260-06010-3）が現行だが、本ファイルの JD-001 の裏づけは第15版によるもので、第16版での差し替えの要否は登録側の判断に委ねる。SRC-6221 の刊行年と SRC-6200 の頁数は §3 のとおり。JD-002 の uncertainty は「3点で一致」の型ではなく出題基準と既存カード参照の形で書かれている（軽微）。
- JB-003 の包帯法6種は、認定実技審査要領自身が亀甲帯を「基本包帯の部」に分類していることでも裏づけられた（分割案の「冠名包帯法」への分類のほうが財団の扱いと食い違う）。
