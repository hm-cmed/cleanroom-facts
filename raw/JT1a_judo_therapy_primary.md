# 柔道整復 第1陣（JT1）— 先行取り込み分（法令・公式文書・診療ガイドラインが主出典の8件）

分割案 `proposals/new_professions/BATCH1_PROPOSAL2_20261206.md` 第1部と依頼文 `docs/tasks/round_JT1_request.md` に基づく、柔道整復の事実カード第1陣です。対象の接頭辞は JU・JM・JD・JF・JL・JS・JB・JH・JG・JK です。

- 作成したカードは 31 件です（JU 3、JM 2、JD 4、JF 5、JL 3、JS 3、JB 3、JH 3、JK 5。JG は3点確認に届かず0件）。
- 出典は新規 17 件、既存の再利用 9 件です。新規の出典番号は SRC-6200〜6299 の範囲で、6208〜6220、6222、6224〜6241、6243、6246〜6259、6264〜6299 は未使用です。
- 教科書にしか載っていない事実は、依頼文の決まり（CLAUDE.md §4）どおり、互いに独立した3点以上の資料で一致を確認できたものだけを起票しました。主出典を provenance に、残りの資料を corroboration に書き、uncertainty に確認の内訳を記しました。数値は3点で一致したときだけ書いています。効果の主張はこの方法では作っていません。
- パート間で二重に登録した出典は一本化しました：柔道整復師国家試験出題基準2022年版は SRC-6200、柔道整復学・理論編 改訂第7版は SRC-6203、標準整形外科学 第15版は SRC-6207、柔道整復学・実技編 改訂第2版は SRC-6221 です（作成時の 6220・6222・6224・6240・6241・6243 は未使用）。

## 1. 出典表

### 再利用（既存の登録）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-1974 | Vuurberg G, Hoorntje A, Wink LM, van der Doelen BFW, van den Bekerom MP, Dekker R, et al. Diagnosis, treatment and prevention of ankle sprains: update of an evidence-based clinical guideline. Br J Sports Med. 2018;52(15):956 | 10.1136/bjsports-2017-098106 | 29514819 | British Journal of Sports Medicine（CC表示を確認できず） | B | RESTRICTED | JS-002 |
| SRC-5456 | 柔道整復師法（昭和45年法律第19号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | JU-001、JU-002、JU-003、JH-003、JK-001、JK-002、JK-003 |

### 新規

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-6200 | 柔道整復研修試験財団 編. 柔道整復師国家試験出題基準 2022年版. 医歯薬出版. 2020年. ISBN 978-4-263-24089-2 | null | null | 書籍（CC 表示なし） | B | RESTRICTED | JU-001、JU-003、JM-001、JM-002、JD-001、JD-002、JD-003、JD-004、JF-004、JF-005、JL-002、JL-003、JS-001、JS-003、JB-001、JB-002、JB-003、JH-001、JH-002、JH-003 |
| SRC-6201 | 厚生労働省. 柔道整復に係る療養費の概要（社会保障審議会医療保険部会 参考資料、平成26年3月18日） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | JU-001 |
| SRC-6202 | 日本柔道整復師会. 柔道整復師倫理綱領（昭和62年6月14日制定） | null | null | 日本柔道整復師会の公表資料（CC 表示なし） | B | RESTRICTED | JU-002 |
| SRC-6203 | 全国柔道整復学校協会 監修、全国柔道整復学校協会教育支援委員会教科書部会 編. 柔道整復学・理論編 改訂第7版. 南江堂. 2022年. ISBN 978-4-524-23318-2 | 10.15106/9784524233182 | null | 書籍（CC 表示なし） | B | RESTRICTED | JU-002、JU-003、JM-001、JM-002、JD-001、JD-002、JD-004、JF-001、JF-002、JF-003、JF-004、JF-005、JL-001、JL-002、JL-003、JS-001、JS-002、JS-003、JB-002、JH-001、JH-002 |
| SRC-6205 | 全国柔道整復学校協会 監修、五十嵐公・長尾淳彦・前田和彦 著. 社会保障制度と柔道整復師の職業倫理. 医歯薬出版. 2019年. ISBN 978-4-263-24161-5 | null | null | 書籍（CC 表示なし） | B | RESTRICTED | JU-002、JD-003 |
| SRC-6221 | 公益社団法人全国柔道整復学校協会 監修、同協会・教科書委員会 編. 柔道整復学・実技編 改訂第2版. 南江堂. 2012（ISBN 978-4-524-25034-9） | 10.15106/9784524250349 | null | 書籍（南江堂）、CC 表示なし | B | RESTRICTED | JF-004、JF-005、JL-002、JL-003、JS-002、JS-003、JH-001、JH-003 |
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
