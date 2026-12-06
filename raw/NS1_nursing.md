# 看護学 第1陣（NS1）— PP・SW・NA・AD・AG・CD・MA・MH・HC・NT（33件）

依頼：`docs/tasks/round_NS1_request.md`（三原弘、2026-12-06）。もとになる分割案：`proposals/new_professions/BATCH1_PROPOSAL_20261206.md` 第1部 看護学。レポジトリ側の検討：`proposals/new_professions/review_batch1_20261206.md`。受け入れ仕様：`docs/tasks/specs/roundNS1.yaml`（目標25〜40件）。

- 作成は33件（PP 2、SW 4、NA 4、AD 3、AG 4、CD 3、MA 3、MH 3、HC 4、NT 3）。HB は分割案・依頼文どおり全件参照のため作成していない。
- 出典は新規33件（SRC-5800〜5899 の範囲内）と再利用2件。未使用の番号は SRC-5805〜5814、SRC-5821〜5829、SRC-5838〜5844、SRC-5847、SRC-5853〜5859、SRC-5861、SRC-5868〜5899 で、今後も使わない。
- 組み立て時に直した点（作成パート間の重複と欠番）：
  1. 母子保健法がパート3（CD-001 の主出典）とパート4（MA-003 の裏づけ）で別々に新規登録されていたため、SRC-5835 に一本化した（旧 SRC-5847 は未使用）。
  2. 介護保険法がパート1（SW-003 の主出典）とパート5（HC-002 の主出典・HC-001 の裏づけ）で別々に新規登録されていたため、SRC-5803 に一本化した（旧 SRC-5861 は未使用）。
  3. ストーマ保有者への支援は、周術期の観察を作らなかったため AD-004 から AD-003 に番号を詰めた。
- NA-001 の出典（看護学教育モデル・コア・カリキュラム令和6年度改訂版）は、ME-078・ME-110 訂正パッケージで割り当て済みの SRC-5721 を使った。同パッケージの扱いによっては振り直しが要る（§3 参照）。

## §1 出典表

### 既存出典（再利用）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-3861 | 精神保健及び精神障害者福祉に関する法律（昭和25年法律第123号）. 現行施行版（最終改正：令和7年法律第87号、2026年10月1日施行） | null | null | 法令本文（著作権法第13条により著作権の目的とならない） | C | GOV_JP | MH-001（裏づけ） |
| SRC-5721 | 文部科学省 看護学教育モデル・コア・カリキュラム改訂に関する連絡調整委員会. 看護学教育モデル・コア・カリキュラム（令和6年度改訂版）. 令和7年3月17日 | null | null | 政府標準利用規約（文部科学省ホームページ） | B | GOV_JP | NA-001 |

### 新規出典（SRC-5800〜5899）

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-5800 | 厚生労働省. 重篤副作用疾患別対応マニュアル スティーヴンス・ジョンソン症候群（皮膚粘膜眼症候群）. 平成18年11月（平成29年6月改定）、PMDA掲載 | null | null | 公共データ利用規約（第1.0版）（PMDAウェブサイト） | B | GOV_JP | PP-001、PP-002 |
| SRC-5801 | 厚生労働省. 国民の健康の増進の総合的な推進を図るための基本的な方針（令和5年5月31日 厚生労働省告示第207号） | null | null | 法令（告示。著作権法13条により権利の目的とならない） | C | GOV_JP | SW-001 |
| SRC-5802 | 厚生労働省. 標準的な健診・保健指導プログラム（令和6年度版） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | SW-002 |
| SRC-5803 | 介護保険法（平成9年法律第123号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | SW-003、HC-001（裏づけ）、HC-002 |
| SRC-5804 | 高齢者の医療の確保に関する法律（昭和57年法律第80号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | SW-002（裏づけ）、SW-004 |
| SRC-5815 | 平成29年度厚生労働科学特別研究「医薬品の安全使用のための業務に関する手順書の策定に関する研究」（研究代表者 土屋文人）. 「医薬品の安全使用のための業務手順書」作成マニュアル（平成30年改訂版）. 平成30年5月（厚生労働省ホームページ掲載） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | NA-002 |
| SRC-5816 | 医療法施行規則（昭和23年厚生省令第50号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | NA-003 |
| SRC-5817 | 公益社団法人全日本病院協会. 看護師の特定行為研修における実習指導（共通科目）の手引き. 平成30年3月（平成29年度厚生労働省看護職員確保対策特別事業、厚生労働省ホームページ掲載） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | NA-004 |
| SRC-5818 | 日本褥瘡学会（編）. 褥瘡予防・管理ガイドライン 第5版. 照林社. 2022年. ISBN 978-4-7965-2553-4 | null | null | ライセンス表示を確認できず | B | RESTRICTED | AD-001 |
| SRC-5819 | 日本摂食嚥下リハビリテーション学会 嚥下調整食委員会. 日本摂食嚥下リハビリテーション学会嚥下調整食分類2021. 日本摂食嚥下リハビリテーション学会雑誌. 2021;25(2):135-149 | null | null | ライセンス表示を確認できず | B | RESTRICTED | AD-002 |
| SRC-5820 | 日本ストーマ・排泄リハビリテーション学会、日本創傷・オストミー・失禁管理学会、日本大腸肛門病学会、日本泌尿器科学会. ストーマ合併症の処置に関する指針. 2024年8月24日作成、2025年2月5日改訂（学会ホームページ掲載 PDF） | null | null | ライセンス表示を確認できず | B | RESTRICTED | AD-003 |
| SRC-5830 | 厚生労働省. 高齢者の特性を踏まえた保健事業ガイドライン第3版. 令和6年3月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AG-001 |
| SRC-5831 | 共生社会の実現を推進するための認知症基本法（令和5年法律第65号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | AG-002 |
| SRC-5832 | 政府. 認知症施策推進基本計画. 令和6年12月3日閣議決定 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AG-002（裏づけ） |
| SRC-5833 | 厚生労働省. 高齢者の医薬品適正使用の指針（総論編）. 平成30年5月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AG-003 |
| SRC-5834 | 厚生労働省. 介護予防マニュアル第4版. 令和4年3月 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | AG-004 |
| SRC-5835 | 母子保健法（昭和40年法律第141号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | CD-001、MA-003（裏づけ） |
| SRC-5836 | 予防接種法（昭和23年法律第68号、現行法） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | CD-002 |
| SRC-5837 | こども家庭庁. こどもを事故から守る！事故防止ハンドブック. 令和8年3月版（もとは消費者庁が平成29年4月に発行） | null | null | 政府標準利用規約（こども家庭庁ホームページ） | B | GOV_JP | CD-003 |
| SRC-5845 | 「授乳・離乳の支援ガイド」改定に関する研究会. 授乳・離乳の支援ガイド（2019年改定版）. 2019年3月 | null | null | 政府標準利用規約（こども家庭庁ホームページ） | B | GOV_JP | MA-001 |
| SRC-5846 | 厚生省児童家庭局母子保健課長・厚生省保健医療局地域保健・健康増進栄養課生活習慣病対策室長通知「神経管閉鎖障害の発症リスク低減のための妊娠可能な年齢の女性等に対する葉酸の摂取に係る適切な情報提供の推進について」（平成12年12月28日、健医地生発第78号・児母第72号） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | MA-002 |
| SRC-5848 | こども家庭庁. 産前・産後サポート事業ガイドライン／産後ケア事業ガイドライン. 令和8年3月 | null | null | 政府標準利用規約（こども家庭庁ホームページ） | B | GOV_JP | MA-003 |
| SRC-5849 | 精神保健及び精神障害者福祉に関する法律第三十七条第一項の規定に基づき厚生労働大臣が定める基準（昭和63年4月8日厚生省告示第130号、現行） | null | null | 法令（著作権法13条により権利の目的とならない） | C | GOV_JP | MH-001 |
| SRC-5850 | 内閣府. ゲートキーパー養成研修用テキスト（第3版）. 2013年 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | MH-002 |
| SRC-5851 | 精神障害にも対応した地域包括ケアシステムの構築に係る検討会. 「精神障害にも対応した地域包括ケアシステムの構築に係る検討会」報告書 ―誰もが安心して自分らしく暮らすことができる地域共生社会の実現を目指して―. 令和3年3月18日 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | MH-003 |
| SRC-5852 | 令和3年度厚生労働行政推進調査事業費補助金（障害者政策総合研究事業）「地域精神保健医療福祉体制の機能強化を推進する政策研究」研究報告書 | null | null | ライセンス表示を確認できず（厚生労働科学研究成果データベースに公表） | B | GOV_JP | MH-003（裏づけ） |
| SRC-5860 | 厚生労働省. 地域包括ケアシステム（厚生労働省ホームページ） | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | HC-001 |
| SRC-5862 | 健康保険法（大正11年法律第70号、現行法） | null | null | 法令本文（著作権法第13条により著作権の目的とならない） | C | GOV_JP | HC-002（裏づけ） |
| SRC-5863 | 厚生労働省. 人生の最終段階における医療・ケアの決定プロセスに関するガイドライン（平成30年3月改訂） | null | null | 政府標準利用規約（厚生労働省） | B | GOV_JP | HC-003 |
| SRC-5864 | 日本蘇生協議会（監修）. JRC蘇生ガイドライン2025. 医学書院、2026年 | null | null | CC表示なし（書籍。図表等の転載は医学書院への許諾申請が必要と日本蘇生協議会が案内） | B | RESTRICTED | NT-001 |
| SRC-5865 | 医療法（昭和23年法律第205号、現行法） | null | null | 法令本文（著作権法第13条により著作権の目的とならない） | C | GOV_JP | NT-002 |
| SRC-5866 | 厚生労働省保険局医療課長通知. 診療報酬の算定方法の一部改正に伴う実施上の留意事項について（令和2年3月5日 保医発0305第1号）別添1 | null | null | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | HC-004 |
| SRC-5867 | 東京都福祉保健局. トリアージハンドブック（平成31年1月） | null | null | 東京都の公表資料（CC表示なし） | B | GOV_JP | NT-003 |

## §2 カード

```yaml
- id: PP-001
  domain: PP
  subdomain: 重篤副作用の早期発見
  assertion:
    plain_statement_ja: スティーヴンス・ジョンソン症候群（皮膚粘膜眼症候群）は、医薬品による重篤な副作用で、原因と考えられる医薬品の服用後2週間以内に発症することが多い。早期に認められる症状は、発熱（38℃以上）、眼の充血、眼脂（めやに）、まぶたの腫れ、目が開けづらいこと、口唇や陰部のびらん、咽頭痛、紅斑であり、看護師は薬物療法中の患者にこれらの症状が現れていないかを観察し、現れた場合は速やかに医師・薬剤師へ報告する。これらの症状の持続や急激な悪化が認められる場合は、早急に入院設備のある皮膚科の専門機関への紹介につなげる必要がある。発熱、粘膜症状、多発する紅斑の3つが主要徴候で、眼病変は皮膚や粘膜の病変とほぼ同時に、あるいは半日から1日程度先行して現れ、両眼性の急性結膜炎を生じる。
    condition:
      region: 日本
      対象: 看護師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5800
    source: 厚生労働省. 重篤副作用疾患別対応マニュアル スティーヴンス・ジョンソン症候群（皮膚粘膜眼症候群）. 平成18年11月（平成29年6月改定）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.pmda.go.jp/files/000218908.pdf
    source_license: 公共データ利用規約（第1.0版）（PMDAウェブサイト）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：B．医療関係者の皆様へ「1．早期発見と早期対応のポイント」の（1）早期に認められる症状、（2）副作用の好発時期、（5）医療関係者の対応のポイント。数値（38℃以上、服用後2週間以内、眼病変の半日〜1日程度の先行）は同節で確認した。マニュアルは紹介の主体を「医療関係者」と記しており、本カードの「看護師が観察し医師・薬剤師へ報告する」は、看護師の実務の場面に合わせた記述である。発症頻度は人口100万人当たり年間1〜6人と報告されている（同マニュアル B「2．副作用の概要」（8））。
  curriculum:
    kokushi: 看護師国試R5 疾病の成り立ちと回復の促進 疾病に対する医療
    core_curriculum: 看護コアカリR6 QS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: PP-002
  domain: PP
  subdomain: 服薬指導
  assertion:
    plain_statement_ja: 重篤な副作用は、初期症状をあらかじめ患者が知っていることで早期に気づけるものがある。スティーヴンス・ジョンソン症候群では、高熱（38℃以上）、目の充血、めやに（眼分泌物）、まぶたの腫れ、目が開けづらいこと、くちびるや陰部のただれ、排尿・排便時の痛み、のどの痛み、皮ふの広い範囲が赤くなることが、副作用の黄色信号である初期症状として示されている。看護師は、薬物療法を受ける患者にこれらの初期症状を事前に伝え、症状がみられて持続したり急激に悪化したりした場合は、放置せず、服薬の継続や中止を自己判断せずに、ただちに医師・薬剤師へ連絡するよう指導する。連絡の際には、服用した医薬品の種類と、服用を始めてからどのくらい経っているかを伝えるよう併せて伝える。
    condition:
      region: 日本
      対象: 看護師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5800
    source: 厚生労働省. 重篤副作用疾患別対応マニュアル スティーヴンス・ジョンソン症候群（皮膚粘膜眼症候群）. 平成18年11月（平成29年6月改定）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.pmda.go.jp/files/000218908.pdf
    source_license: 公共データ利用規約（第1.0版）（PMDAウェブサイト）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：A．患者の皆様へ（冒頭の説明と「2．早期発見と早期対応のポイント」）。初期症状の一覧と、気づいたら直ちに医師・薬剤師へ連絡すること、連絡時に服用した医薬品の種類と服用からの期間を伝えることは同編に明記されている。「服薬の継続や中止を自己判断しない」は患者編の文言そのままではなく、服薬を中止すべきか継続すべきかは個別事例で判断される旨を記した「本マニュアルについて」の記載と、患者編の連絡の指示とに基づく表現である。
  curriculum:
    kokushi: 看護師国試R5 疾病の成り立ちと回復の促進 疾病に対する医療
    core_curriculum: 看護コアカリR6 QS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: SW-001
  domain: SW
  subdomain: 健康増進施策
  assertion:
    plain_statement_ja: 健康日本21（第三次）は、健康増進法第7条第1項に基づいて定められた「国民の健康の増進の総合的な推進を図るための基本的な方針」（令和5年厚生労働省告示第207号、令和6年4月1日から適用）により推進される国民健康づくり運動で、期間は令和6年度から令和17年度までである。基本的な方向の第一は健康寿命の延伸と健康格差の縮小であり、その実現に向けて、個人の行動と健康状態の改善、社会環境の質の向上、ライフコースアプローチを踏まえた健康づくりを併せて進める。具体的な目標は計画開始後おおむね9年間（令和14年度まで）を目途として設定され、計画開始後6年（令和11年度）を目途に中間評価、10年（令和15年度）を目途に最終評価を行う。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5801
    source: 厚生労働省. 国民の健康の増進の総合的な推進を図るための基本的な方針（令和5年5月31日 厚生労働省告示第207号）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=00012990&dataType=0
    source_license: 法令（告示。著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：告示の前文（健康増進法第7条第1項に基づく全部改正であること、令和6年4月1日から適用すること、令和6年度から令和17年度までの健康日本21（第三次）を推進するものであること）、「第一 国民の健康の増進の推進に関する基本的な方向」（一〜四）、「第二 国民の健康の増進の目標に関する事項」（目標設定と中間評価・最終評価の時期）。目標の個別の項目と数値は本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 健康支援と社会保障制度 保健活動の基盤と制度
    core_curriculum: 看護コアカリR6 SO
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: SW-002
  domain: SW
  subdomain: 特定健康診査・特定保健指導
  assertion:
    plain_statement_ja: 特定健康診査・特定保健指導は、高齢者の医療の確保に関する法律に基づき、保険者に実施が義務づけられた制度で、対象は40歳から74歳までの加入者である。進め方として、特定健康診査の受診者全員に情報提供を行い、健診結果から生活習慣病のリスクに応じて階層化したうえで、特定保健指導として動機付け支援または積極的支援を行う。階層化は、腹囲（男性85cm以上、女性90cm以上）またはBMI 25以上で内臓脂肪の蓄積を判定し、血圧・脂質・血糖の各リスクと喫煙の有無を数えて行い、追加リスクの数に応じて支援の程度を判定する。血圧・脂質・血糖の治療薬を服用している者は特定保健指導の対象にならず、65歳以上の者は積極的支援の対象に当たっても動機付け支援とする。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5802
    source: 厚生労働省. 標準的な健診・保健指導プログラム（令和6年度版）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/10900000/001172491.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5804（高齢者の医療の確保に関する法律 第18条・第20条・第24条）による
  uncertainty: 出典内の位置：プログラム第1編第1章1-3（保険者が義務として実施する対象年齢は40歳から74歳まで）、1-4（4）（受診者全員への情報提供、リスクに応じた階層化、特定保健指導としての動機付け支援・積極的支援）、第2編第3章「保健指導対象者の選定と階層化」（ステップ1の腹囲・BMI、ステップ2の追加リスク、治療薬を服用している者は対象にならないこと、ステップ4の65歳以上の扱い）。根拠法の高確法では、特定健康診査の対象は「40歳以上の加入者」とされ（第20条）、74歳までの上限は75歳から後期高齢者医療の被保険者となることによる。階層化の判定値のうち腹囲とBMI以外の数値（血圧130/85mmHgなど）は本カードでは扱わない。
  curriculum:
    kokushi: 看護師国試R5 健康支援と社会保障制度 生活者の健康増進
    core_curriculum: 看護コアカリR6 SO
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: SW-003
  domain: SW
  subdomain: 介護保険制度
  assertion:
    plain_statement_ja: 介護保険の要介護認定は、介護保険法第27条に定められた流れで行われる。介護給付を受けようとする被保険者は、被保険者証を添付して市町村に申請する。申請を受けて市町村は、職員に被保険者と面接させ、心身の状況や置かれている環境などを調査させるとともに、主治医に対して疾病・負傷の状況等についての意見を求める。市町村は、調査の結果と主治医の意見を介護認定審査会に通知して審査・判定を求め、認定審査会は厚生労働大臣が定める基準に従って、要介護状態への該当と要介護状態区分を審査・判定する。市町村はその結果に基づいて要介護認定を行い、被保険者に通知する。認定は申請のあった日に遡って効力を生じる。
    condition:
      region: 日本
      対象: 看護学生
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
    corroboration: null
  uncertainty: 出典内の位置：介護保険法第27条第1項（市町村への申請）、第2項（職員による面接調査）、第3項（主治医の意見）、第4項（認定審査会への通知と審査・判定の求め）、第5項（認定審査会の審査及び判定）、第7項（認定と被保険者への通知）、第8項（申請日への遡及）。介護給付を受けるには市町村の認定が必要であることは第19条による。認定の有効期間（新規・更新の期間）は厚生労働省令に委ねられており、本カードでは扱わない。要支援認定は第32条に同様の流れが定められている。
  curriculum:
    kokushi: 看護師国試R5 健康支援と社会保障制度 社会保険制度の基本
    core_curriculum: 看護コアカリR6 SO
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: SW-004
  domain: SW
  subdomain: 高齢者医療制度
  assertion:
    plain_statement_ja: 後期高齢者医療制度は、高齢者の医療の確保に関する法律に基づく医療制度である。被保険者は、後期高齢者医療広域連合の区域内に住所を有する75歳以上の者と、65歳以上75歳未満で政令で定める程度の障害の状態にある旨の広域連合の認定を受けた者である。運営主体は後期高齢者医療広域連合で、市町村が、都道府県の区域ごとにその区域内のすべての市町村が加入する広域連合を設ける。保険料の徴収の事務など一部の事務は広域連合の処理する事務から除かれ、市町村が担う。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5804
    source: 高齢者の医療の確保に関する法律（昭和57年法律第80号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/357AC0000000080
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：高齢者の医療の確保に関する法律第47条（後期高齢者医療は高齢者の疾病、負傷又は死亡に関して必要な給付を行う）、第48条（広域連合の設立と、保険料の徴収の事務等の除外）、第50条（被保険者）。生活保護を受けている世帯に属する者などは第51条で適用除外とされる。制度の開始時期（平成20年4月）は本カードの主張には含めていない。
  curriculum:
    kokushi: 看護師国試R5 健康支援と社会保障制度 社会保険制度の基本
    core_curriculum: 看護コアカリR6 SO
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NA-001
  domain: NA
  subdomain: 看護過程
  assertion:
    plain_statement_ja: 看護過程は、対象の身体・心理・社会的ニーズをアセスメントし、問題を明確化する分析、目標・アウトカムの設定と計画立案、実施、評価・改善へと進む循環的な問題解決の過程である。看護学教育モデル・コア・カリキュラム（令和6年度改訂版）では、患者ケアのための臨床スキル（CS）の第2階層「専門的知識に基づいた看護過程」（CS-01）として位置づけられ、看護過程の各段階（アセスメント、分析、計画、実施、評価）を説明できることが学修目標に示されている。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5721
    source: 文部科学省 看護学教育モデル・コア・カリキュラム改訂に関する連絡調整委員会. 看護学教育モデル・コア・カリキュラム（令和6年度改訂版）. 令和7年3月17日
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mext.go.jp/content/20250317_mxt_igaku-000040938_1.pdf
    source_license: 政府標準利用規約（文部科学省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：資質・能力（学修目標）CS-01（第2階層「専門的知識に基づいた看護過程」）と、その第4階層 CS-01-01-02「看護で用いる思考プロセスであるクリティカルシンキング、臨床推論、看護過程（アセスメント、分析、計画、実施、評価）等を説明できる」。改訂版では段階名に「看護診断」ではなく「分析」が使われている。本文（第1部）では、GE の包括的アセスメントが看護過程における対象理解の基盤とされる。SRC-5721 は ME-078 訂正パッケージで割り当て済みの番号で、sources.yaml への登録は同パッケージの取り込み待ちである。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 CS-01-01-02
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NA-002
  domain: NA
  subdomain: 医療安全・与薬
  assertion:
    plain_statement_ja: 医薬品の安全使用のための業務手順書は、すべての医療機関等に作成が求められている手順書であり、各施設は規模や特性に応じて実施可能な手順書を作成し、それに基づいて業務を行う。厚生労働省の作成マニュアル（平成30年改訂版）は、与薬の安全について、患者への確実な与薬を行うための手順（看護業務手順など）を作成して周知すること、医薬品の使用前に医薬品・対象患者・使用部位を確認することなどを、手順書に定める事項として示している。
    condition:
      region: 日本
      対象: 看護師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5815
    source: 平成29年度厚生労働科学特別研究「医薬品の安全使用のための業務に関する手順書の策定に関する研究」（研究代表者 土屋文人）. 「医薬品の安全使用のための業務手順書」作成マニュアル（平成30年改訂版）. 平成30年5月
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/10800000/000903657.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：冒頭「本マニュアル（改訂版）の活用に当たって」（手順書の設置が義務づけられて10年余という経緯と、施設ごとの手順書作成の位置づけ）、本編 第4章（病棟・各部門への医薬品の供給）6．投与（1）の「与薬」（確実な与薬の手順の作成と周知）、第5章（外来患者への医薬品使用）2．の「医薬品使用前の確認」（医薬品、対象患者、使用部位）。マニュアル自体は手順書の作成例・視点を示すもので、記載内容そのままの遵守を求めるものではないと冒頭に明記されている。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 QS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NA-003
  domain: NA
  subdomain: 療養環境
  assertion:
    plain_statement_ja: 病院・診療所の構造設備の基準は医療法施行規則第16条に定められており、病院の病室の床面積は内法による測定で患者1人につき6.4平方メートル以上とすること、病室は原則として地階または3階以上の階に設けないことなどが定められている。看護における療養環境の調整は、この基準を前提に行われる。
    condition:
      region: 日本
      対象: 看護師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5816
    source: 医療法施行規則（昭和23年厚生省令第50号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/323M40000100050
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：第16条第1項第2号（病室を設ける階）および第3号イ（病院の病室と診療所の療養病床に係る病室の床面積）。2026-12-06 に e-Gov 法令検索の現行法で条文を確認した。診療所の一般の病室は第3号ロで別の基準（1人室は6.3平方メートル以上、2人以上を収容する室は患者1人につき4.3平方メートル以上）であり、本カードの数値は病院の病室についてのものである。主張の末文（療養環境の調整はこの基準を前提に行われる）は省令そのものの文言ではなく、看護の場面での位置づけを示す枠組み文である。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 QS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NA-004
  domain: NA
  subdomain: フィジカルアセスメント
  assertion:
    plain_statement_ja: 身体診察の手技は組み合わせて行うが、腹部の診察では順序が異なる。打診や触診は腸の蠕動を人為的に刺激するため、聴診を打診・触診より先に行い、腹部の診察は視診、聴診、打診（叩打診を含む）、触診の順に進める。聴診では腸蠕動音と腹部の血管音を聴取する。
    condition:
      region: 日本
      対象: 看護師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5817
    source: 公益社団法人全日本病院協会. 看護師の特定行為研修における実習指導（共通科目）の手引き. 平成30年3月
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/001602109.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：事例6「身体診察（研修生同士による実習）：腹部」（手引き31〜34ページ）。実習の進め方の中で視診、聴診、打診、叩打診、触診の順に実施内容が示され、留意点に「聴診は、蠕動が人為的に刺激される打診や触診の前に行う」「1か所で1分以上聴取する」と明記されている。手引きは平成29年度厚生労働省看護職員確保対策特別事業により作成され厚生労働省ホームページに掲載された公式文書だが、対象は特定行為研修の実習指導であり、看護基礎教育の教科書的記述とは位置づけが異なる。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 CS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-001
  domain: AD
  subdomain: 褥瘡
  assertion:
    plain_statement_ja: 褥瘡の発生予防のケアでは、ブレーデンスケールなどのリスクアセスメントスケールを用いて患者の危険度を評価し、その評価に応じて、定期的な体位変換と体圧分散マットレスなどの体圧分散用具の使用を組み合わせて計画する。日本褥瘡学会の褥瘡予防・管理ガイドライン第5版（2022）では、体圧分散マットレスを使用している場合でも4時間を超えない間隔で体位変換を行うことが、高齢者や重症集中ケアを受ける患者の褥瘡発生予防に有用かという臨床課題（CQ）が検討されている。
    condition:
      region: 日本
      対象: 看護師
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
    corroboration: null
  uncertainty: 出典内の位置：Part2 の CQ12・CQ13（体圧分散マットレス使用下での4時間を超えない体位変換間隔）と CQ14（体圧分散用具）、Part3 総論の「発生予測」「体位変換」「体圧分散マットレス」の各節。本書は有料書籍（ISBN 978-4-7965-2553-4）のため、CQ の文言と目次構成は出版社の公開情報で確認し、本文そのものの照合は行っていない。既存カード TR-028 は ICU 患者を対象とする多成分予防プログラムの系統的レビューであり、本カードは国内ガイドラインに基づくケア手順の組み立てを扱う点で範囲が異なる。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 QS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-002
  domain: AD
  subdomain: 摂食・嚥下
  assertion:
    plain_statement_ja: 嚥下調整食の形態は、日本摂食嚥下リハビリテーション学会の嚥下調整食学会分類2021でコードにより段階づけられている。食事は、重度の症例の評価・訓練用の嚥下訓練食品（コード0j、0t）から、嚥下調整食1j、2-1、2-2、3、4の順に、必要な咀嚼能力に応じて段階が上がる。とろみは、薄いとろみ、中間のとろみ、濃いとろみの3段階に分類され、粘度の目安は薄いとろみが50〜150 mPa・s、中間のとろみが150〜300 mPa・s、濃いとろみが300〜500 mPa・sと示されている。
    condition:
      region: 日本
      対象: 看護師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5819
    source: 日本摂食嚥下リハビリテーション学会 嚥下調整食委員会. 日本摂食嚥下リハビリテーション学会嚥下調整食分類2021. 日本摂食嚥下リハビリテーション学会雑誌. 2021;25(2):135-149
    doi: null
    pmid: null
    pmcid: null
    url: https://www.jsdr.or.jp/doc/classification2021.html
    source_license: ライセンス表示を確認できず
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：学会分類2021（食事）早見表（コードと形態、必要な咀嚼能力）と、学会分類2021（とろみ）早見表（3段階と粘度・LST値・シリンジ法残留量）。分類は原則として形態のみで段階を示し、量や栄養成分は設定していない（本文の解説による）。粘度は回転粘度計による測定値の目安である。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 CS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AD-003
  domain: AD
  subdomain: ストーマ
  assertion:
    plain_statement_ja: ストーマ保有者への支援では、ストーマケアに熟練した看護師が、的確なアセスメントとケアに加えて生活指導を行うことが、ストーマ合併症の早期改善と重症化の予防につながる。日本ストーマ・排泄リハビリテーション学会など4学会が共同で作成した「ストーマ合併症の処置に関する指針」は、こうした関わりにより、予定外の外来受診・入院が手術に至るケースの低減と、ストーマ保有者の身体的・精神的・経済的負担の軽減が可能になるとしている。
    condition:
      region: 日本
      対象: 看護師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5820
    source: 日本ストーマ・排泄リハビリテーション学会、日本創傷・オストミー・失禁管理学会、日本大腸肛門病学会、日本泌尿器科学会. ストーマ合併症の処置に関する指針. 2024年8月24日作成、2025年2月5日改訂
    doi: null
    pmid: null
    pmcid: null
    url: https://www.coloproctology.gr.jp/uploads/files/news/stomajscp_ver2_20250205.pdf
    source_license: ライセンス表示を確認できず
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 出典内の位置：指針「2．ストーマ合併症に対する処置の意義」。この指針はストーマ合併症の処置に焦点を当てた公式文書であり、分割案の候補にあった「排泄の自己管理と日常生活・社会参加への適応を支える」という支援の全体像は本カードでは扱っていない。学会のストーマリハビリテーション学用語集は、学会サイトで語彙の一覧のみが公開されており、「ストーマリハビリテーション」の定義文は確認できなかった。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 GE
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AG-001
  domain: AG
  subdomain: 高齢者の保健事業
  assertion:
    plain_statement_ja: フレイルは、加齢に伴い心身の活力が低下した脆弱な状態で、要介護状態の前段階と位置づけられ、適切な介入により生活機能の維持・改善が期待できる。後期高齢者の健康状態を総合的に把握する道具として「後期高齢者の質問票」が用いられ、健康状態、心の健康状態、食習慣、口腔機能、体重変化、運動・転倒、認知機能、喫煙、社会参加、ソーシャルサポートの10類型・15項目から構成される。質問票は後期高齢者の健康診査で標準的な質問票に代えて用いられるほか、通いの場や医療機関でも活用され、回答内容と健診・医療・介護の情報をあわせて、必要な保健事業や医療機関受診につなげるために使われる。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5830
    source: 厚生労働省. 高齢者の特性を踏まえた保健事業ガイドライン第3版. 令和6年3月
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/stf/shingi2/0000204952.html
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：質問票の役割・10類型・15項目はガイドライン第3版の「後期高齢者の質問票」の節（厚生労働省の行政説明資料でも同じ内容を確認）。質問票そのものは第2版（令和元年10月）で作成され、令和2年度から後期高齢者の健康診査で使用が始まった。第3版は第2版と第2版補足版（令和4年3月）を統合したもので、令和6年3月29日に公表された。フレイルの位置づけは、質問票の目的（フレイルなど高齢者の特性を踏まえた健康状態の総合的把握）に基づく一般的な整理で、個別の診断基準を示すものではない。
  curriculum:
    core_curriculum: 看護コアカリR6 GE
    kokushi: 看護師国試R5 老年看護学 大項目6 さまざまな健康状態にある高齢者の看護
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AG-002
  domain: AG
  subdomain: 認知症施策
  assertion:
    plain_statement_ja: 認知症施策の基本法は「共生社会の実現を推進するための認知症基本法」（令和5年法律第65号、令和6年1月1日施行）であり、認知症の人が尊厳を保持しつつ希望を持って暮らすことができるよう、認知症施策を総合的かつ計画的に推進し、認知症の人を含めた国民一人一人が個性と能力を発揮し、支え合いながら共生する社会の実現を推進することを目的とする。政府は同法第11条に基づき認知症施策推進基本計画を策定することとされ、第1期の基本計画（令和6年12月3日閣議決定）は、認知症になってもできること・やりたいことがあり、住み慣れた地域で自分らしく暮らし続けることができるという「新しい認知症観」を示し、認知症の人の視点に立って基本的施策を推進するとしている。都道府県と市町村は、国の基本計画を基本として、それぞれの認知症施策推進計画を策定するよう努めるものとされる。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5831
    source: 共生社会の実現を推進するための認知症基本法（令和5年法律第65号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/505AC1000000065
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-5832
  uncertainty: 出典内の位置：目的は第1条、認知症施策推進基本計画は第11条、都道府県・市町村の推進計画（努力義務）は第12条・第13条、基本的施策は第14条〜第25条。基本計画（第1期）の計画期間は令和6年12月から令和11年度までのおおむね5年間で、基本的施策は12項目が設定されている（基本計画の概要で確認）。これに先立つ認知症施策推進大綱（令和元年6月、認知症施策推進関係閣僚会議）は「共生」と「予防」を車の両輪とする前の段階の枠組みであり、現行の主たる根拠は基本法と基本計画に移っている。制度の時点は2026-12-06現在の現行法・第1期基本計画による。
  curriculum:
    core_curriculum: 看護コアカリR6 GE
    kokushi: 看護師国試R5 老年看護学 大項目2 高齢者の生活
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AG-003
  domain: AG
  subdomain: 薬物療法
  assertion:
    plain_statement_ja: 高齢者の医薬品適正使用の指針（総論編）は、ポリファーマシーを、単に服用する薬剤数が多いことではなく、それに関連して薬物有害事象のリスク増加、服用過誤、服薬アドヒアランス低下などの問題につながる状態と定義している。薬物有害事象は服用薬剤の数にほぼ比例して増加し、6種類以上で特に増加と関連したというデータがあるため、服薬支援では剤数の確認にとどまらず、複数の医療機関・診療科にまたがる服用薬全体の把握、重複処方や相互作用の確認、処方の見直しへの働きかけが求められる。同指針は主たる利用対象を医師・歯科医師・薬剤師としつつ、患者の服薬状況や症状の把握と服薬支援の点で看護師が参考にすることも期待するとしている。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5833
    source: 厚生労働省. 高齢者の医薬品適正使用の指針（総論編）. 平成30年5月
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=00tc3422&dataType=1
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：ポリファーマシーの定義は指針「1．ポリファーマシーの概念」と、通知（平成30年5月29日、医政安発0529第1号・薬生安発0529第1号）の記の2。6種類以上で薬物有害事象の発生増加に関連したというデータは同節の記載で、日本老年医学会「高齢者の安全な薬物療法ガイドライン2015」から改変引用された図に基づく。看護師の関与への期待は指針「はじめに」。指針の対象は65歳以上の患者で、75歳以上の高齢者に特に重点が置かれている。個別の医薬品の承認・保険適用を述べるカードではない。
  curriculum:
    core_curriculum: 看護コアカリR6 QS
    kokushi: 看護師国試R5 老年看護学 大項目5 高齢者の生活を支える看護
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: AG-004
  domain: AG
  subdomain: 介護予防
  assertion:
    plain_statement_ja: 介護予防マニュアル第4版は、介護予防を、要介護状態の発生をできる限り防ぎ、要介護状態にあっても悪化を防ぎ軽減を目指すことと定義し、心身機能の改善だけでなく環境調整を通じて日常生活の活動性を高めることを目指すとしている。転倒予防は第2章「運動器の機能向上マニュアル」の枠組みで扱われ、基本チェックリストで「この1年間に転んだことがあるか」「転倒に対する不安は大きいか」を含む運動器の状態を把握したうえで、下肢の筋力やバランスを維持・向上させる運動と、生活環境の調整を組み合わせて進める。
    condition:
      region: 日本
      対象: 看護学生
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
  uncertainty: 出典内の位置：介護予防の定義と環境調整を含む考え方は序章「介護予防マニュアルについて」、運動器のプログラムは第2章。第4版は令和4年3月に公表された約10年ぶりの改訂で、エビデンスを踏まえた介護予防マニュアル改訂委員会による。分割案にあった平成24年3月の改訂版は古いため使っていない。運動の実施・中止に関する数値基準（血圧・脈拍等）も同マニュアルにあるが、本カードでは扱っていない。
  curriculum:
    core_curriculum: 看護コアカリR6 CS
    kokushi: 看護師国試R5 老年看護学 大項目5 高齢者の生活を支える看護
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CD-001
  domain: CD
  subdomain: 母子保健
  assertion:
    plain_statement_ja: 乳幼児健康診査のうち、1歳6か月児健康診査と3歳児健康診査は母子保健法第12条に基づき市町村が実施を義務づけられた健康診査である。同条は、満1歳6か月を超え満2歳に達しない幼児と、満3歳を超え満4歳に達しない幼児に対し、内閣府令の定めるところにより健康診査を行うことを市町村に義務づけている。これ以外の時期の妊産婦や乳児・幼児に対する健康診査は同法第13条に基づき、必要に応じて市町村が行い、または受診を勧奨するものであり、第12条の健診とは法的性格が異なる。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5835
    source: 母子保健法（昭和40年法律第141号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/340AC0000000141
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：健康診査の義務は第12条（第1号が満1歳6か月を超え満2歳に達しない幼児、第2号が満3歳を超え満4歳に達しない幼児）、任意の健康診査は第13条。現行条文は「内閣府令」とされており、母子保健行政の所管は令和5年4月に厚生労働省からこども家庭庁へ移管された。条文は2026-12-06現在の現行法で確認した。
  curriculum:
    core_curriculum: 看護コアカリR6 SO
    kokushi: 看護師国試R5 小児看護学 大項目1 子どもと家族を取り巻く環境
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CD-002
  domain: CD
  subdomain: 予防接種
  assertion:
    plain_statement_ja: 予防接種法に基づく定期接種の対象疾病は、同法第2条でA類疾病とB類疾病に区分される。A類疾病は、人から人への伝染による発生とまん延を予防すること（集団予防）を主な目的とする疾病（ジフテリア、百日せき、急性灰白髄炎、麻しん、風しん、日本脳炎、破傷風、結核、Hib感染症、小児の肺炎球菌感染症、ヒトパピローマウイルス感染症など）であり、定期接種には市町村長による勧奨（第8条）と対象者の努力義務（第9条）がある。B類疾病は、個人の発病や重症化を防止し、併せてまん延の予防に資することを目的とする疾病（インフルエンザのほか、政令で定める疾病）であり、定期接種に努力義務は課されていない。定期接種はいずれの区分でも市町村長が期日または期間を指定して実施する（第5条）。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5836
    source: 予防接種法（昭和23年法律第68号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/323AC0000000068
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：A類疾病の定義は第2条第2項、B類疾病の定義は同条第3項、定期接種の実施は第5条、勧奨は第8条、努力義務は第9条（A類疾病の定期接種と臨時の予防接種が対象で、B類疾病の定期接種は対象外）。個別の疾病の追加は政令で行われるため、対象疾病の顔ぶれは時点により変わりうる。条文は2026-12-06現在の現行法で確認した。
  curriculum:
    core_curriculum: 看護コアカリR6 QS
    kokushi: 看護師国試R5 小児看護学 大項目3 小児各期における健康増進のための子どもと家族への看護
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: CD-003
  domain: CD
  subdomain: 事故防止
  assertion:
    plain_statement_ja: 子どもの事故は発達段階によって起こりやすい種類が異なり、こども家庭庁の「こどもを事故から守る！事故防止ハンドブック」は、0歳から6歳の未就学児を対象に、窒息・誤飲、水まわりの事故（溺水）、やけど、転落・転倒などの事故を、首がすわる、寝返り、ハイハイ、つかまり立ちといった発達の時期と結びつけて整理している。同ハンドブックは、予防の中心を子どもの行動を制限することではなく、周囲の大人が安全な製品を選び、正しく使い、子どもの身の回りの環境を整えることに置いており、保護者への事故防止の指導の根拠となる。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5837
    source: こども家庭庁. こどもを事故から守る！事故防止ハンドブック. 令和8年3月版
    doi: null
    pmid: null
    pmcid: null
    url: https://www.cfa.go.jp/policies/child-safety-actions/handbook
    source_license: 政府標準利用規約（こども家庭庁ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：対象年齢と事故の整理はハンドブック冒頭の「子どもの発達と起こりやすい事故」の部分、各事故の注意ポイントは各論。ハンドブックはもとは消費者庁消費者安全課が平成29年4月26日に発行したもので、消費者庁版（令和5年1月版）を経て、現在はこども家庭庁が改訂・公表しており、令和8年3月版が最新版として同庁のページに掲載されている（2026-12-06確認）。主張の末文（保護者への事故防止の指導の根拠となる）はハンドブックの直接の文言ではなく、その趣旨に沿った位置づけを示す枠組み文である。
  curriculum:
    core_curriculum: 看護コアカリR6 QS
    kokushi: 看護師国試R5 小児看護学 大項目3 小児各期における健康増進のための子どもと家族への看護
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MA-001
  domain: MA
  subdomain: 授乳・離乳の支援
  assertion:
    plain_statement_ja: 授乳・離乳の支援ガイド（2019年改定版）では、授乳の支援に当たっては、母乳か育児用ミルクかといった乳汁の種類にかかわらず、母子の健康の維持とともに、健やかな母子・親子関係の形成を促し、育児に自信をもたせることを基本とするとされている。母子の健康等の理由から育児用ミルクを選択する場合は、その決定を尊重し、母親の心の状態等に十分に配慮した支援が必要とされる。離乳は、生後5〜6か月頃を目安に開始し、子どもの発育・発達の状況や様子を見ながら、離乳食の形態や食材を段階的に進める。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5845
    source: 「授乳・離乳の支援ガイド」改定に関する研究会. 授乳・離乳の支援ガイド（2019年改定版）. 2019年3月
    doi: null
    pmid: null
    pmcid: null
    url: https://www.cfa.go.jp/policies/boshihoken/junyuu/
    source_license: 政府標準利用規約（こども家庭庁ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：授乳の支援の基本は第II章-1「授乳の支援」の「授乳の支援に関する基本的考え方」、離乳の開始時期は第II章-2「離乳の支援」の離乳の進め方の目安による。ガイドは保健医療従事者向けに作成されたもので、2019年3月に厚生労働省の下で改定され、現在はこども家庭庁のウェブサイトで公表されている（母子保健の所管は2023年4月に厚生労働省からこども家庭庁へ移管）。
  curriculum:
    kokushi: 看護師国試R5 母性看護学 大項目6 産褥期の看護
    core_curriculum: 看護コアカリR6 GE
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MA-002
  domain: MA
  subdomain: 葉酸と神経管閉鎖障害の予防
  assertion:
    plain_statement_ja: 厚生省は2000年（平成12年）12月28日付けの通知（健医地生発第78号・児母第72号）により、神経管閉鎖障害の発症リスク低減のため、妊娠可能な年齢の女性等への葉酸の摂取に係る適切な情報提供を推進した。通知の別紙の情報提供要領では、妊娠を計画している女性に対して、妊娠の1か月以上前から妊娠3か月までの間、栄養のバランスがとれた食事に加えて、栄養補助食品から1日0.4mgの葉酸を摂取すれば、集団としてみた場合に発症リスクの低減が期待できる旨を情報提供することとされ、あわせて、医師の管理下にある場合を除き、葉酸の摂取量は1日当たり1mgを超えるべきではないことも必ず情報提供することとされている。情報提供は、本人の判断に基づく適切な選択を可能にすることを目的とする。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5846
    source: 厚生省児童家庭局母子保健課長・厚生省保健医療局地域保健・健康増進栄養課生活習慣病対策室長通知「神経管閉鎖障害の発症リスク低減のための妊娠可能な年齢の女性等に対する葉酸の摂取に係る適切な情報提供の推進について」（平成12年12月28日、健医地生発第78号・児母第72号）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=00ta3803&dataType=1&pageNo=1
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：発出日・文書番号・発出者は通知の表題部分、摂取時期（妊娠の1か月以上前から妊娠3か月まで）と摂取量（栄養補助食品から1日0.4mg、上限1日1mg）は別紙「神経管閉鎖障害の発症リスク低減のための妊娠可能な年齢の女性等に対する葉酸の摂取に関する情報提供要領」の第五および第六で確認した。通知は厚生省（当時）の発出で、母子保健の所管は2023年4月にこども家庭庁へ移管されている。要領は、我が国における発症リスク低減の効果について明確な疫学的根拠は確立していないことを前提に、情報提供として行うものである旨を断っている。
  curriculum:
    kokushi: 看護師国試R5 母性看護学 大項目4 妊娠期の看護
    core_curriculum: 看護コアカリR6 PS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MA-003
  domain: MA
  subdomain: 産後ケア事業
  assertion:
    plain_statement_ja: 産後ケア事業は、母子保健法第17条の2に基づき、市町村が実施するよう努める事業であり、出産後1年以内の女子であって産後ケアを必要とする者とその乳児を対象に、助産師等の看護職が中心となり、母親の身体的ケア、適切な授乳のためのケア（乳房のケアを含む）、心理的ケア、育児の手技についての指導および相談などを行い、母親の身体的回復と心理的な安定を促進するとともに、母子の愛着形成を促すことを目的とする。対象は初産婦・経産婦を問わない。実施の形態には、病院、診療所、助産所等に短期間入所する短期入所（ショートステイ）型、日帰りで利用する通所（デイサービス）型、対象者の居宅を訪問する居宅訪問（アウトリーチ）型の3種類がある。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5848
    source: こども家庭庁. 産前・産後サポート事業ガイドライン／産後ケア事業ガイドライン. 令和8年3月
    doi: null
    pmid: null
    pmcid: null
    url: https://www.cfa.go.jp/assets/contents/node/basic_page/field_ref_resources/ff38becb-bbd1-41f3-a95e-3a22ddac09d8/317bd576/20260331_policies_boshihoken_173.pdf
    source_license: 政府標準利用規約（こども家庭庁ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5835（母子保健法第17条の2、法令）による
  uncertainty: 出典内の位置：ガイドライン第III部「産後ケア事業ガイドライン」の1（事業の目的）、3（対象者）、4（対象時期）、6（事業の種類）。ガイドラインの初版は平成29年8月に厚生労働省から公表され、母子保健法の改正による市町村の努力義務化（令和3年度から）に伴う改定を経て、現行は令和8年3月版（こども家庭庁）である。令和7年4月からは、子ども・子育て支援法に基づく地域子ども・子育て支援事業にも位置付けられている（ガイドライン「本ガイドラインの位置付け」）。母子保健の所管は2023年4月からこども家庭庁。対象時期の上限「出産後1年以内」は母子保健法第17条の2の定めで、市町村が定める具体的な対象時期は自治体により異なる。
  curriculum:
    kokushi: 看護師国試R5 母性看護学 大項目6 産褥期の看護
    core_curriculum: 看護コアカリR6 SO
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MH-001
  domain: MH
  subdomain: 行動制限と身体的拘束
  assertion:
    plain_statement_ja: 精神科病院における身体的拘束は、精神保健及び精神障害者福祉に関する法律に基づく行動制限の一つであり、その処遇の基準は、厚生労働大臣が定める基準（昭和63年厚生省告示第130号）に定められている。同基準では、身体的拘束は、当該患者の生命を保護することおよび重大な身体損傷を防ぐことに重点を置いた行動の制限であり（切迫性）、自殺企図または自傷行為が著しく切迫している場合などに該当する患者について、身体的拘束以外によい代替方法がない場合に限り行われるものとされ（非代替性）、代替方法が見出されるまでの間のやむを得ない処置として、できる限り早期に他の方法に切り替えるよう努めなければならないとされている（一時性）。また、処遇に当たって患者の自由の制限が必要とされる場合においても、その制限は患者の症状に応じて最も制限の少ない方法により行われなければならない。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5849
    source: 精神保健及び精神障害者福祉に関する法律第三十七条第一項の規定に基づき厚生労働大臣が定める基準（昭和63年4月8日厚生省告示第130号、現行）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=80136000&dataType=0&pageNo=1
    source_license: 法令（著作権法13条により権利の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: SRC-3861（精神保健及び精神障害者福祉に関する法律。第36条が行動制限の根拠、第37条第1項が処遇基準の根拠）による
  uncertainty: 出典内の位置：基本理念は告示の第一、身体的拘束の基本的な考え方と対象は第四の一および二。「切迫性・非代替性・一時性」は、告示の文言（生命の保護と重大な身体損傷の防止への重点、代替方法がない場合に限る、代替方法が見出されるまでの間のやむを得ない処置で早期に他の方法へ切り替える）を三要件に整理した通称であり、告示自体にこの三語の列挙はない。隔離についても同基準の第三に同様の枠組みが定められている。身体的拘束の定義自体は、同法第36条第3項に基づく別の告示（昭和63年厚生省告示第129号）に定められている。告示第130号は令和5年厚生労働省告示第117号による改正を含む現行の本文で確認した。
  curriculum:
    kokushi: 看護師国試R5 精神看護学 大項目6 精神保健医療福祉の変遷と法や施策；大項目5 安全な治療環境の提供
    core_curriculum: 看護コアカリR6 PR
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MH-002
  domain: MH
  subdomain: ゲートキーパー
  assertion:
    plain_statement_ja: ゲートキーパーとは、自殺対策において、悩んでいる人に気づき、声をかけ、話を聞いて、必要な支援につなげ、見守る人のことである。専門的な支援（医療）の手前の段階で自殺の危険性に気づき、声かけや傾聴を通して心理的な働きかけを行い、必要であれば支援に結びつける役割を担うもので、家族、ボランティア、教師、職域の従事者など身近な人が担い、特別な資格は必要としない。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5850
    source: 内閣府. ゲートキーパー養成研修用テキスト（第3版）. 2013年
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/text3_09_140-148.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：定義はテキスト第3版の「ゲートキーパーQ&A（回答編）」におけるゲートキーパーの定義と解説による。2026-12-06の確認では、養成研修用テキストに第3版（2013年）以降の版はなく、第3版が最新である（厚生労働省のゲートキーパーのページには、令和5年度作成の「誰でもゲートキーパー手帳」や研修用動画など別の教材も掲載されている）。資格が不要な点は、厚生労働省のゲートキーパー紹介ページでも「特別な研修や資格は必要ありません。誰でもゲートキーパーになることができます」と明示されている。テキストは内閣府の作成で、自殺対策の所管は現在は厚生労働省であり、テキストは厚生労働省のウェブサイトで公開されている。
  curriculum:
    kokushi: 看護師国試R5 精神看護学 大項目1 精神保健の基本
    core_curriculum: 看護コアカリR6 CM
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: MH-003
  domain: MH
  subdomain: リカバリーとストレングス
  assertion:
    plain_statement_ja: 精神障害のある人への支援では、本人の意思を尊重し、一人ひとりの本人の困りごと、本人の関心事や自己実現への想い、本人の強み（ストレングス）に着目しながら、その人が地域の一員として安心して自分らしく暮らし、内面的にも社会的にもリカバリー（回復）していく過程を支えることが、精神障害にも対応した地域包括ケアシステムの基本的な考え方として示されている。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5851
    source: 精神障害にも対応した地域包括ケアシステムの構築に係る検討会. 「精神障害にも対応した地域包括ケアシステムの構築に係る検討会」報告書 ―誰もが安心して自分らしく暮らすことができる地域共生社会の実現を目指して―. 令和3年3月18日
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/content/12601000/000755255.pdf
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: SRC-5852（令和3年度厚生労働行政推進調査事業費補助金（障害者政策総合研究事業）「地域精神保健医療福祉体制の機能強化を推進する政策研究」研究報告書。「本人のストレングスに注目し『希望する生活の実現』にむけた支援」「パーソナル・リカバリーの視点」として本人の強みへの着目を明記）による
  uncertainty: 出典内の位置：報告書第2の1（基本的な考え方：精神障害の有無や程度にかかわらず、誰もが安心して自分らしく暮らすこと）、第2の2（本人の困りごと等に寄り添い本人の意思が尊重される支援体制）、第3の5（当事者・ピアサポーター：精神障害を有する方等が内面的にも社会的にもリカバリーしていくことの重要性）。「ストレングス（強み）」の語は報告書本文には現れず、本人の強みへの着目は裏づけ資料（SRC-5852）で確認した。報告書は厚生労働省の検討会の取りまとめであり、制度そのものを定める文書ではない。
  curriculum:
    kokushi: 看護師国試R5 精神看護学 大項目3 精神看護の対象の理解と支援のための概念
    core_curriculum: 看護コアカリR6 GE
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: HC-001
  domain: HC
  subdomain: 地域包括ケアシステム
  assertion:
    plain_statement_ja: 地域包括ケアシステムは、重度な要介護状態となっても住み慣れた地域で自分らしい暮らしを人生の最後まで続けることができるよう、住まい・医療・介護・介護予防・生活支援が一体的に提供される体制であり、保険者である市町村や都道府県が、地域の自主性や主体性に基づき、地域の特性に応じて作り上げていくものである。その単位は、おおむね30分以内に必要なサービスが提供される日常生活圏域（具体的には中学校区）として想定されている。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5860
    source: 厚生労働省. 地域包括ケアシステム（厚生労働省ホームページ）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/hukushi_kaigo/kaigo_koureisha/chiiki-houkatsu/
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: 法的な位置づけとして、介護保険法（SRC-5803）第5条第3項は、被保険者が可能な限り住み慣れた地域で自立した日常生活を営むことができるよう、医療、介護、介護予防、住まい及び自立した日常生活の支援が包括的に確保される体制（地域包括ケアシステム）を構築することを、国及び地方公共団体の責務として規定している。
  uncertainty: 出典内の位置：厚生労働省ホームページ「地域包括ケアシステム」の「地域包括ケアシステムの構築について」の説明と、概念図の注記（おおむね30分以内に必要なサービスが提供される日常生活圏域を単位として想定）。日常生活圏域の具体的な範囲は、各市町村が介護保険事業計画において、地理的条件・人口・交通事情等を勘案して定める。PT・OT の回では本カードを参照する（依頼文 §4-8 の本籍の決定による）。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 SO
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: HC-002
  domain: HC
  subdomain: 訪問看護の制度
  assertion:
    plain_statement_ja: 訪問看護は、介護保険と医療保険のいずれからも給付されるサービスであるが、要介護または要支援の認定を受けた人については原則として介護保険が優先し、介護保険の訪問看護として提供される。ただし、厚生労働大臣が定める疾病等に該当する場合と、急性増悪等のために特別訪問看護指示書が交付された期間については、要介護認定を受けていても医療保険の訪問看護療養費による。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5803
    source: 介護保険法（平成9年法律第123号、現行法）
    doi: null
    pmid: null
    pmcid: null
    url: https://laws.e-gov.go.jp/law/409AC0000000123
    source_license: 法令本文（著作権法第13条により著作権の目的とならない）
    legal_basis: C
    source_class: GOV_JP
    corroboration: 医療保険側の給付は健康保険法（SRC-5862）第88条の訪問看護療養費による。厚生労働大臣が定める疾病等は、訪問看護療養費に係る指定訪問看護の費用の額の算定に関する基準（厚生労働省告示）の別表第7に定められた、末期の悪性腫瘍、筋萎縮性側索硬化症、人工呼吸器を使用している状態などである。精神科訪問看護指示書に基づく訪問看護も医療保険によるが、本カードの主張には含めていない。
  uncertainty: 出典内の位置：訪問看護の定義は介護保険法第8条第4項（看護師等が行う療養上の世話又は必要な診療の補助）、居宅介護サービス費としての給付は同法第41条。介護保険の優先は、両保険の給付の調整による運用であり、単一条文の文言ではない点に注意する。急性増悪時の医療保険への切り替えは、診療報酬上の特別訪問看護指示書（交付日から14日以内の期間、原則として月1回まで交付）による。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 SO
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: HC-003
  domain: HC
  subdomain: 人生の最終段階における医療・ケア
  assertion:
    plain_statement_ja: 人生の最終段階における医療・ケアは、医師等の医療従事者から適切な情報の提供と説明がなされ、それに基づいて本人が多専門職種の医療・介護従事者から構成される医療・ケアチームと十分な話し合いを行い、本人による意思決定を基本として進める。本人の意思は時間の経過や心身の状態の変化に応じて変化しうるため、家族等も含めて話し合いを繰り返し行い（アドバンス・ケア・プランニング）、話し合った内容はその都度、文書にまとめておく。本人の意思が確認できない場合には、家族等が本人の意思を推定できる場合、その推定意思を尊重し、本人にとっての最善の方針をとることを基本とする。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5863
    source: 厚生労働省. 人生の最終段階における医療・ケアの決定プロセスに関するガイドライン（平成30年3月改訂）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.wam.go.jp/wamappl/26kyoto/26bb01kj.nsf/bb01d8a8451715f5492567d00007331a/4c7058c5b55b3b0f492582640030c410/$FILE/%E3%82%AC%E3%82%A4%E3%83%89%E3%83%A9%E3%82%A4%E3%83%B3%E6%9C%AC%E4%BD%93.pdf
    source_license: 政府標準利用規約（厚生労働省）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：「1 人生の最終段階における医療・ケアの在り方」の①と、「2 人生の最終段階における医療・ケアの方針の決定手続」の（1）②③および（2）①。平成19年に「終末期医療の決定プロセスに関するガイドライン」として策定され、平成30年3月に現名称に改訂されて、在宅や介護施設での活用と ACP の考え方が取り入れられた（医政発0314第7号・第8号通知）。生命を短縮させる意図をもつ積極的安楽死は本ガイドラインの対象外である。URL は厚生労働省のガイドライン本文を掲載した福祉医療機構（WAM）のページである。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 PR
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: HC-004
  domain: HC
  subdomain: 退院支援
  assertion:
    plain_statement_ja: 退院支援では、患者が安心して退院し、早期に住み慣れた地域で療養や生活を継続できるよう、入院の早期から患者の状況を把握して退院困難な要因を有する患者を抽出し、患者および家族と病状や退院後の生活を含めた話し合いを行い、入院後7日以内に退院支援計画の作成に着手して、退院後の療養を担う医療機関等との連絡や調整、介護サービス等の導入に係る支援を行う。診療報酬の入退院支援加算は、このような入院早期からの退院支援の取組を評価するものである。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5866
    source: 厚生労働省保険局医療課長通知. 診療報酬の算定方法の一部改正に伴う実施上の留意事項について（令和2年3月5日 保医発0305第1号）別添1
    doi: null
    pmid: null
    pmcid: null
    url: https://www.mhlw.go.jp/web/t_doc?dataId=00tc4894&dataType=1
    source_license: 政府標準利用規約（厚生労働省ホームページ）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：別添1の「A246 入退院支援加算」の（1）から（6）。入退院支援加算1では、原則として入院後3日以内に患者の状況を把握するとともに退院困難な要因を有する患者を抽出し、入院後7日以内に病棟の看護師、入退院支援職員、入退院支援部門の看護師・社会福祉士等が共同してカンファレンスを実施するとされている。本文の確認は日本病院薬剤師会のサイトに掲載された通知の写しで行い、URL は独立検証の指摘を受けて厚生労働省法令等データベースの原典に差し替えた。確認した通知は令和2年3月5日付けであり、その後の診療報酬改定でも入退院支援加算の枠組みは継続しているが、現行版の通知での逐語確認は登録側の照合に委ねる。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 IP
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NT-001
  domain: NT
  subdomain: 一次救命処置
  assertion:
    plain_statement_ja: 成人の一次救命処置では、胸骨圧迫を胸骨の下半分の位置（目安は胸の真ん中）に、約5cm（6cmを超えない）の深さで、1分間に100から120回のテンポで行い、人工呼吸、電気ショック、救助者の交代などによる胸骨圧迫の中断を最小にする。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5864
    source: 日本蘇生協議会（監修）. JRC蘇生ガイドライン2025. 医学書院、2026年
    doi: null
    pmid: null
    pmcid: null
    url: https://www.jrc-cpr.org/jrc-guideline-2025/
    source_license: CC表示なし（書籍。図表等の転載は医学書院への許諾申請が必要と日本蘇生協議会が案内）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: "出典内の位置：第1章 一次救命処置（BLS）。2025年版は、オンライン版（パブリックコメント用）が2025年10月に ILCOR の CoSTR 2025 と同時に公開され、書籍版が2026年7月に刊行された現行の最新版であり、JRC蘇生ガイドライン2020を置き換える。圧迫の数値は、消防庁通知「「救急蘇生法の指針2025（市民用）」への対応について」（令和8年10月23日 消防救第385号）の別紙が JRC蘇生ガイドライン2025 に基づく市民向けの一次救命処置として示す値（位置は胸骨の下半分、深さは約5cm、テンポは100から120回/分、中断時間は最小にすべき）と一致することを照合した。2025年版では、中断時間の目標としての「10秒以内」の表現は用いられず「可能なかぎり短くする」とされた。書籍本文の逐語確認は行っていないため、「6cmを超えない」という上限の2025年版における記載は、登録側で書籍により照合されたい。"
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 CS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NT-002
  domain: NT
  subdomain: 医療安全対策
  assertion:
    plain_statement_ja: 医療事故調査制度では、病院、診療所または助産所の管理者は、当該医療機関に勤務する医療従事者が提供した医療に起因し、または起因すると疑われる死亡または死産であって、管理者が予期しなかったもの（医療事故）が発生したときは、遺族に対して説明を行ったうえで、遅滞なく医療事故調査・支援センターに報告し、医療の安全を確保するため、速やかに院内調査を行って、その結果を遺族に説明し、センターに報告しなければならない。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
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
    corroboration: null
  uncertainty: 出典内の位置：医療事故の定義とセンターへの報告は第6条の10、院内調査は第6条の11（院内調査を行うに当たっては、医療事故調査等支援団体に支援を求めるものとされている）。制度は平成27年10月1日に開始された。センターの業務は一般社団法人日本医療安全調査機構が行う。医療行為に過誤があったかどうかは、報告および調査の要件ではない。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 QS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: NT-003
  domain: NT
  subdomain: 災害看護
  assertion:
    plain_statement_ja: 災害時のトリアージは、災害発生時などに多数の傷病者が発生した場合に、傷病の緊急度や重症度に応じて治療の優先度を決めるものであり、区分は第1順位の最優先治療群（赤）、第2順位の待機的治療群（黄）、第3順位の保留群（緑）、第4順位の無呼吸群および死亡群（黒）とされる。一次トリアージで用いられるSTART法では、歩行ができるかどうかを確認したうえで、呼吸、循環、意識の生理学的評価をこの順に行って区分する。
    condition:
      region: 日本
      対象: 看護学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5867
    source: 東京都福祉保健局. トリアージハンドブック（平成31年1月）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.hokeniryo.metro.tokyo.lg.jp/iryo/kyuukyuu/saigai/triage
    source_license: 東京都の公表資料（CC表示なし）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 出典内の位置：東京都保健医療局「トリアージ」のページに掲載された「トリアージの実施基準」の表（東京都福祉保健局「トリアージハンドブック（平成31年1月発行）」による）と、同ハンドブックに示される一次トリアージの手順。START法の呼吸の評価では、呼吸数が30回/分以上または10回/分未満の場合に赤とされる。循環の評価は、原法では毛細血管再充満時間を用い、橈骨動脈の触知を用いる変法も広く用いられており、資料によって扱いが異なるため、本カードでは評価の順序と構成にとどめた。ハンドブックは随時改訂される。
  curriculum:
    kokushi: null
    core_curriculum: 看護コアカリR6 CS
  publication_info:
    created: '2026-12-06'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## §3 未解決事項

### 組み立て・全体

- kokushi は NA・AD・HC・NT の14件で null のままである。出題基準（令和5年版）の大項目名を原典 PDF で確認できたパート（PP・SW・AG・CD・MA・MH の19件）は記入済みで、確認できなかったパートは依頼文の指示どおり空にした。原典で確認でき次第、記入すること。
- SW-001（告示）の legal_basis は CLAUDE.md の決まりに従い C としたが、出典マスターの既存例（SRC-364、告示を含む通知）では B が使われている。登録側で統一されたい。
- MH-001 の裏づけに使った SRC-3861（精神保健福祉法）の登録上の legal_basis は B だが、本成果物では依頼文の指定どおり法令は C とした。登録側で統一されたい。

### パート1（PP・SW）

- PP-001・PP-002：PMDA の現行一覧ページで、スティーヴンス・ジョンソン症候群のマニュアルが平成18年11月作成・平成29年6月改定であることを確認し、現行版 PDF（pmda.go.jp/files/000218908.pdf）の本文で確認した。初期症状の一覧・38℃以上・服用後2週間以内・眼病変の先行（半日〜1日）は、医療関係者編 B「1．早期発見と早期対応のポイント」と患者編 A の両方で一致することを確かめた。旧版（平成18年版のみ、info.pmda.go.jp 掲載）とは改定版で推定原因医薬品の記載（抗菌薬・抗けいれん薬）などが変わっているため、数値と症状は改定版でそろえた。
- SW-001：告示本文（厚生労働省法令等データベースの告示第207号）で、根拠条文（健康増進法第7条第1項）、適用日（令和6年4月1日）、期間（令和6年度〜令和17年度）、基本的な方向の4項目、目標設定（おおむね9年間＝令和14年度まで）と中間評価（6年＝令和11年度）・最終評価（10年＝令和15年度）の時期を確認した。
- SW-002：高確法の条文（e-Gov 法令検索の現行法）で第18条（特定健康診査等基本指針）、第20条（特定健康診査は40歳以上の加入者）、第24条（特定保健指導）を確認した。階層化の手順と数値（腹囲 男性85cm以上・女性90cm以上、BMI 25以上、服薬中の者は対象外、65歳以上は動機付け支援）はプログラム（令和6年度版）第2編第3章で、対象年齢40〜74歳と階層化の考え方は第1編第1章1-3・1-4で確認した。
- SW-003：介護保険法の条文（e-Gov の現行法）で第27条第1項〜第8項と第19条を通読し、申請・調査・主治医意見・認定審査会の審査判定・認定・申請日遡及の流れが条文どおりであることを確認した。
- SW-004：高確法の条文で第47条・第48条・第50条・第51条を確認した。被保険者の年齢（75歳以上、65歳以上75歳未満の障害認定者）と、広域連合が都道府県の区域ごとに全市町村加入で設けられることは条文どおりである。
- kokushi の大項目：厚生労働省「保健師助産師看護師国家試験出題基準 令和5年版」の看護師分冊 PDF 本文で確認した。計画（plan_nursing.md）の記載と異なる点が2つあった。(1) PP の2件：計画の大項目「薬物の作用と取り扱い」は実在せず（「薬物の作用とその管理」は必修問題の大項目）、科目「疾病の成り立ちと回復の促進」の大項目は「疾病に対する医療」（中項目「薬物の特性」、小項目に「薬理作用と副作用（有害事象）」）が該当する。(2) SW の介護保険・後期高齢者：計画の「社会福祉の基本」「社会保障の基本」ではなく、大項目「社会保険制度の基本」（中項目「介護保険制度」「医療保険制度」）が該当する。SW-001 の健康日本21は大項目「保健活動の基盤と制度」（中項目「地域保健」のキーワードに健康日本21）、SW-002 は大項目「生活者の健康増進」（中項目「生活習慣病の予防」のキーワードに特定健康診査・特定保健指導）に対応する。
- カリキュラム欄の core_curriculum は、依頼文の例示形式（「看護コアカリR6 」＋記号）に従い、PP は QS、SW は SO とした。

### パート2（NA・AD）

1. kokushi は本パートの全カードで null とした。看護師国家試験出題基準（令和5年版）の大項目名を厚生労働省の PDF 原典で確認できなかったためである。二次資料の転記によれば、令和5年版の大項目は分割案の表記と異なり、基礎看護学は大項目2「看護の展開」、大項目3「看護における基本技術」（中項目に看護過程、フィジカルアセスメント、安全管理）、大項目4「日常生活援助技術」、大項目5「診療に伴う看護技術」（中項目に与薬、皮膚・創傷管理）、成人看護学は大項目5「周術期」、大項目6「慢性疾患がある患者と家族の看護」、大項目12「消化・吸収機能障害」などとなっている。原典で確認でき次第、「看護師国試R5 科目名 大項目○○」の形で記入すること。
2. NA-001 の SRC-5721 は、ME-078 訂正パッケージで割り当てられた番号で sources.yaml には未登録である。同パッケージが採用されない場合は、SRC-5815〜5829 の範囲で振り直しが必要になる。
3. AD-001 の褥瘡予防・管理ガイドライン第5版は有料書籍のため本文照合ができていない（目次と CQ の文言は出版社の公開情報で確認）。ブレーデンスケールを含むリスクアセスメントの具体的な記述は、総論「発生予測」の節に位置づくが、文面の細部は未確認である。
4. AD-003 の主張は、確認できた公式文書（合併症の指針）の範囲に絞った。分割案の候補文（排泄の自己管理、日常生活・社会参加への適応）まで広げるには、学会の用語集や講習会テキストなど定義文のある公式文書の確認が要る。

### パート3（AG・CD）

- AG-002：基本計画の基本的施策12項目の個別の内容は、基本計画の概要（厚生労働省資料）で項目名を確認した範囲にとどめ、本文の精査はしていない。カード本文では項目数と方針のみを述べた。
- AG-004：介護予防マニュアル第4版の第2章で転倒予防が運動器の機能向上の枠組みに置かれることは厚生労働省の公表資料と同マニュアル収載の基本チェックリストの転倒関連項目で確認したが、転倒予防に特化した章立てはない。運動の実施・中止基準などの数値は本カードの範囲外とした。
- CD-003：令和8年3月版ハンドブックの存在と位置づけはこども家庭庁のページで確認したが、各論の文面は消費者庁版（令和5年1月版まで）の内容と照合した範囲であり、最新版での細部の改訂までは照合していない。
- 認知症基本法の e-Gov URL は、法令ID（505AC1000000065）を日本法令索引等の法令番号情報で確認し、e-Gov 法令検索の URL 形式に従って記載した。母子保健法・予防接種法の URL は e-Gov の検索結果で実在を確認済み。

### パート4（MA・MH）

- SRC-3861（精神保健及び精神障害者福祉に関する法律）の出典マスター上の legal_basis は B で、既存の PX-007 も B を用いているが、本パートでは依頼文 §5 の指定（法令は legal_basis C）に合わせて C とした。登録側での統一が望ましい。
- 告示第130号について、e-Gov 法令検索上の当該告示の URL を確認できなかったため、厚生労働省の法令等データベースの URL を用いた。
- MH-003 の「本人の強み（ストレングス）への着目」は、主出典（SRC-5851）本文の語ではなく裏づけ資料（SRC-5852）に基づく。主出典のみで主張を立てる運用にする場合は、assertion の表現の調整が要る。
- MA-002 の通知は厚生省（当時）の発出文書であり、現在の所管はこども家庭庁である。出典表記は発出当時の主体のままとした。

### パート5（HC・NT）

1. kokushi は本パートの全カードで null とした。看護師国家試験出題基準（令和5年版）の PDF 本体で大項目名の逐語確認ができなかったためで、依頼文 §1-3 の「確かめられなければ、空にしてください」に従った。分割案に挙げた大項目名（HC「地域包括ケアシステム」「在宅看護の制度」「在宅における終末期看護」「在宅看護の展開」、NT「救急看護」「医療安全対策」「災害看護」）は、令和5年版では記載事項の番号が廃止され構成も見直されているため、そのまま転記しなかった。
2. NT-001 の「6cmを超えない」という圧迫深度の上限は、JRC蘇生ガイドライン2025 の書籍本文では逐語確認できていない（消防庁通知の市民向け別紙には深さ約5cmの記載のみ）。2020年版および ILCOR の推奨の流れに基づく値であり、登録側で書籍により照合されたい。
3. HC-004 の出典とした留意事項通知は令和2年3月5日付けのもので確認した。令和6年度以降の診療報酬改定後の現行通知での再確認が望ましい。
4. NT-003 の source_class は、地方公共団体の公表資料について登録済みの区分に専用のものがないため GOV_JP とした。登録側の判断で改められたい。
5. 法令の e-Gov URL は、本リポジトリの既存カードの形式（https://laws.e-gov.go.jp/law/ に法令番号を続けたもの）に合わせて記載した。介護保険法・健康保険法・医療法はいずれも data/sources/sources.yaml に未登録だったため、本パートの範囲（SRC-5860から5879）で新規に割り当てた。

## §4 作らなかった候補

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| HB 刺激伝導系の興奮伝播の順序と心電図の基本波形 | 参照（分割案・依頼文どおり。医学カードで主張が言える） |
| HB 肺胞と毛細血管の間のガス交換 | 参照（同上） |
| HB 体液のpHの調節（緩衝系・呼吸・腎臓） | 参照（同上） |
| PP 炎症の局所所見と全身反応 | 参照（同上） |
| PP 病原体の感染経路と経路別の予防策 | 参照（同上） |
| NT 標準予防策 | 参照（IG-014 と同じ主張。依頼文 §3） |
| MA 妊婦健康診査（14回程度・公費負担） | 参照（PD-001 と同じ主張。依頼文 §3） |
| MH 精神科の入院形態 | 参照（PX-007 と同じ主張。依頼文 §3） |
| AD 周術期の観察 | 一次資料・公式文書を探したが確認できなかった（詳細はパート2の記録） |
| CD プレパレーション | 一次資料・公式文書を探したが確認できなかった（詳細はパート3の記録） |

### パート2（NA・AD）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| AD 周術期の観察（術後の出血・呼吸・循環の変化とドレーンの性状の観察、早期離床） | 一次資料・公式文書を探したが、主張を裏づける形では確認できなかった。探した範囲：日本手術医学会「手術医療の実践ガイドライン」第3版 第6章 周術期看護（公開されているのはドラフトで、術前からの早期離床の説明はあるが、病棟での術後観察の項目立ては確認できなかった）、日本手術看護学会「手術看護業務基準」改訂第2版（2025、書籍・有料で本文未確認）、厚生労働省の周術期関連の公表文書（術後の観察項目を定めた公式文書は見つからなかった） |

### パート3（AG・CD）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| CD プレパレーション（検査・処置を受ける子どもへの発達段階に応じた説明と準備） | 一次資料・公式文書を探したが、厚生労働省・こども家庭庁の指針・手引き類にはプレパレーションを扱う文書が見当たらず、根拠は学会誌の解説（小児保健研究の2009年の論稿など）や書籍（Thompson のガイドラインの邦訳）、厚生労働科学研究報告書（強度行動障害のある児者への医療支援の文脈での引用）に限られたため作らなかった |

### パート4（MA・MH）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| MA 妊婦健康診査（14回程度・公費負担） | 既存の PD-001 と同じ主張のため、新規に作らず参照とする（依頼文 §3 の決定） |
| MH 精神科の入院形態 | 既存の PX-007 と同じ主張のため、新規に作らず参照とする（依頼文 §3 の決定）。看護師の役割（説明、権利擁護など）に絞った形での新規化は、本パートでは行わなかった |

### パート5（HC・NT）の記録

| 分割案の候補 | 理由（参照先のカード、または探した範囲） |
|---|---|
| NT 標準予防策 | 既存の IG-014（標準予防策、主出典 SRC-2198＝CDC/HICPAC 2007 Guideline for Isolation Precautions、GOV_US）と主張が重なるため新規に作らず参照とする（依頼文 §3、検討メモ §2） |

なお、HC 退院支援と NT 災害時のトリアージ（START法）は、公式文書で主張が書けることを確認できたため、それぞれ HC-004、NT-003 として作成した（探した範囲は (e) 検証メモに記録）。

## §5 納品前検証の記録

### 機械チェック（組み立て後の最終ファイルで実施、2026-12-06）

- YAML ブロックは PyYAML でパースでき、カードは33件。接頭辞ごとの件数と番号は PP-001〜002、SW-001〜004、NA-001〜004、AD-001〜003、AG-001〜004、CD-001〜003、MA-001〜003、MH-001〜003、HC-001〜004、NT-001〜003 で、欠番はない。
- 全33件で condition.region が「日本」に設定され、対象も入っている。publication_info は全件 status: draft、created: 2026-12-06。
- リポジトリのスキーマ（schema/fact.schema.json）で検証し、エラーは0件だった。
- 出典表と カードの照合：カードが参照する SRC はすべて出典表にあり、出典表の全行がカードから使われている。DOI は全件 null のため重複はない。
- curriculum の書式：core_curriculum は全件「看護コアカリR6 」＋記号、kokushi は記入済みの19件すべて「看護師国試R5 」で始まる。

### 作成時の検証メモ（パート別）

#### パート2（NA・AD）

- 出典の重複確認：割り当て前に data/sources/sources.yaml を出典名で検索した。看護学教育モデル・コア・カリキュラム（令和6年度改訂版）は未登録だが ME-078 訂正パッケージで SRC-5721 が割り当て済みのため同番号を再利用した。医薬品の業務手順書作成マニュアル、医療法施行規則、特定行為研修の実習指導の手引き、褥瘡予防・管理ガイドライン第5版、嚥下調整食学会分類2021、ストーマ合併症の処置に関する指針はいずれも未登録で、SRC-5815〜5820 を新規に割り当てた（SRC-5815〜5829 の範囲内）。
- NA-001：コア・カリキュラム令和6年度改訂版の本文 PDF と資質・能力 PDF を取得し、CS-01 と CS-01-01-02 の文面を原典で確認した。改訂版の段階名は「分析」であり、分割案の「看護診断（対象の問題の明確化）」と異なるため、原典の語に合わせた。
- NA-002：作成マニュアル（平成30年改訂版）の PDF を厚生労働省サイトから取得し、該当箇所（冒頭、第4章、第5章）を本文で確認した。
- NA-003：医療法施行規則第16条第1項第2号・第3号を e-Gov の現行法で確認した。病院の病室の床面積は患者1人につき6.4平方メートル以上（内法）である。
- NA-004：分割案では「要照合」だったが、厚生労働省の事業で作成され同省サイトに掲載された実習指導の手引き（事例6、腹部）に、診察の順序と「聴診は打診や触診の前に行う」旨の留意点が明記されていることを本文で確認できたため、新規に作成した。
- AD-001：ガイドライン第5版の書誌（日本褥瘡学会編、照林社、2022年、ISBN 978-4-7965-2553-4）と CQ12〜14 の文言を出版社の公開情報で確認した。主張は看護のケア手順に絞り、TR-028（ICU の多成分プログラムの系統的レビュー）と重ならないようにした。legal_basis と source_class は TR-028 の provenance（B・RESTRICTED）に合わせた。
- AD-002：学会分類2021のコード（0j、0t、1j、2-1、2-2、3、4）と、とろみの3段階および粘度の目安（50〜150、150〜300、300〜500 mPa・s）を、学会の早見表に基づく公開資料で照合した。分類の本文は同学会雑誌25巻2号（2021年）135〜149ページに掲載され、学会サイトに分類ページがある。
- AD-003：4学会共同の指針 PDF（2025年2月5日改訂版）を本文で確認し、主張をその範囲に限定した。
- 数値の照合：6.4平方メートル（NA-003）、とろみの粘度3区分（AD-002）、体位変換4時間（AD-001）は、いずれも原典または出典の公開情報で確認した。
- YAML の値に「 #」を含むものはない。フェンスなしのリスト形式で記載した。

#### パート3（AG・CD）

- 出典の重複：data/sources/sources.yaml を「医薬品適正使用」「保健事業」「介護予防」「認知症」「母子保健法」「予防接種法」で検索し、本パートの主出典の既存登録がないことを確認したうえで SRC-5830〜5837 を新規に割り当てた（範囲 5830〜5844 の内側）。
- AG-001：質問票の15項目・10類型（健康状態、心の健康状態、食習慣、口腔機能、体重変化、運動・転倒、認知機能、喫煙、社会参加、ソーシャルサポート）は厚生労働省の行政説明資料に掲載された質問票そのもので照合した。ガイドライン第3版の公表日（令和6年3月29日）は厚生労働省・福祉医療機構の公表情報で確認した。
- AG-002：認知症基本法の法律番号（令和5年法律第65号）、公布（令和5年6月16日）・施行（令和6年1月1日）は内閣官房・厚生労働省の概要資料と日本法令索引で確認。基本計画の閣議決定日（令和6年12月3日）と計画期間（令和11年度まで）は厚生労働省の基本計画概要で確認した。認知症施策推進大綱（2019）は主出典にせず uncertainty に前の段階として記録した（依頼文§4-1、検討メモ§4どおり）。
- AG-003：ポリファーマシーの定義と「6種類以上」のデータ、看護師への言及は、厚生労働省の通知本文（医政安発0529第1号・薬生安発0529第1号、平成30年5月29日）に収載された指針本文で直接確認した。
- AG-004：介護予防マニュアルは第4版（令和4年3月、厚生労働省の公表ページ）を使い、平成24年3月の改訂版は使っていない（依頼文§4-2、検討メモ§4どおり）。介護予防の定義文は翻訳ではなく序章の趣旨を自分の言葉で要約した。
- CD-001：母子保健法第12条・第13条の条文は e-Gov 法令検索の現行法で確認した。現行条文が「内閣府令」となっていること、所管がこども家庭庁であることを uncertainty に記録した（依頼文§4-6どおり）。
- CD-002：予防接種法第2条・第5条・第8条・第9条は e-Gov 法令検索の現行法の本文で確認した。A類疾病の例示は第2条第2項の列挙から主なものを挙げ、水痘など条文の列挙全体の転写はしていない。
- CD-003：ハンドブックの対象（0〜6歳）、発達段階と事故の種類の対応、環境整備を中心とする予防の考え方は、消費者庁版ハンドブック本文で確認した。具体的な文書名と版（こども家庭庁、令和8年3月版）は同庁の「こどもの事故防止ハンドブックについて」のページで特定した。
- カリキュラム欄：core_curriculum は計画の表どおり AG は GE・QS・CS、CD は SO・QS を割り当てた。kokushi の大項目名と番号は、厚生労働省「保健師助産師看護師国家試験出題基準 令和5年版」（看護師国家試験出題基準）の PDF 本文で科目ごとに確認した（老年看護学の大項目2・5・6、小児看護学の大項目1・3。計画の表にあった「高齢者の健康と生活」等の大項目名は令和5年版の表記と異なるため、原典の表記に直した）。中項目まで確認できたものも、大項目までの記載にそろえた。
- 形式：assertion は対象形式（condition に region: 日本 と 対象: 看護学生）、differential・common_misconception は null、provenance の8項目と publication_info（created: '2026-12-06'、status: draft、他は null）を全カードでそろえた。「 #」を含む値は本パートにはない。

#### パート4（MA・MH）

- 出典の重複確認：data/sources/sources.yaml を「授乳・離乳」「産後ケア」「葉酸（通知）」「ゲートキーパー」「告示第130号」「母子保健法」「地域包括ケアシステムの構築に係る検討会」で検索した。授乳・離乳の支援ガイド、産後ケア事業ガイドライン、母子保健法、告示第130号、ゲートキーパー養成研修用テキスト、にも包括検討会報告書はいずれも未登録のため新規（SRC-5845〜5852 を本パートの範囲内で採番）。精神保健福祉法は SRC-3861 が登録済みのため再利用した。葉酸については e-ヘルスネットの解説ページ（SRC-1995）が登録済みだが二次的な解説のため使わず、通知そのものを主出典とした。
- MA-001：ガイド本文（2019年改定版）で「乳汁の種類にかかわらず、母子の健康の維持とともに、健やかな母子・親子関係の形成を促し、育児に自信をもたせることを基本とする」の文と、離乳開始の目安（生後5〜6か月頃）を直接確認した。定義文の逐語転記はせず、自分の言葉で書き直した。
- MA-002：厚生労働省の通知データベースで通知本文を直接確認した。発出は平成12年12月28日、文書番号は健医地生発第78号・児母第72号、発出者は厚生省児童家庭局母子保健課長と厚生省保健医療局地域保健・健康増進栄養課生活習慣病対策室長。0.4mg（栄養補助食品から、食事に加えて）と上限1mg、摂取時期（妊娠の1か月以上前から妊娠3か月まで）は別紙の情報提供要領の第五・第六で確認した。依頼文にあった通知名の「女性等への」は、原典の題名どおり「女性等に対する」に直した。
- MA-003：こども家庭庁のページで、ガイドラインの現行版が令和8年3月版であることを確認し、本文で対象（出産後1年以内の女子で産後ケアを必要とする者と乳児、初産・経産を問わない）と3種類の形態（短期入所型・通所型・居宅訪問型）を確認した。根拠条文は母子保健法第17条の2（ガイドライン第III部1が同条第2項・第3項に基づく旨を明記）。母子保健法の e-Gov ページ（昭和40年法律第141号）の存在を確認した。
- MH-001：告示第130号の原文（厚生労働省の法令等データベース）を直接確認した。第一（基本理念：最も制限の少ない方法）、第四の一（代替方法が見出されるまでの間のやむを得ない処置、早期の切り替え、生命の保護と重大な身体損傷の防止への重点）、第四の二（自殺企図・自傷行為が著しく切迫している場合等で、身体的拘束以外によい代替方法がない場合に限る）。三要件の語は告示の文言を整理した通称である旨を uncertainty に明記した。
- MH-002：テキスト第3版の Q&A 部分で定義（気づき、声をかけ、話を聞いて、必要な支援につなげ、見守る）を確認した。第3版以降の版がないことは、厚生労働省のゲートキーパー関連ページの掲載教材（第3版テキスト、令和5年度作成の手帳・動画）との照合で確認した。資格不要は厚生労働省の紹介ページの明示でも裏づけた。
- MH-003（リカバリー）：依頼文 §1-2 の「探して判断するもの」として、厚生労働省の検討会報告書（令和3年3月18日）を主出典にできることを確認して作成した。報告書は「自分らしく暮らす」「本人の意思の尊重」「内面的にも社会的にもリカバリー」を明記する。「ストレングス」の語は報告書にないため、厚生労働科学研究の報告書（令和3年度、厚生労働科学研究成果データベースで公表）で「本人のストレングスに注目し希望する生活の実現にむけた支援」の記述を確認し、裏づけとして併記した。
- カリキュラム欄：kokushi は、厚生労働省「保健師助産師看護師国家試験出題基準 令和5年版」の公式 PDF で大項目名を直接確認した（母性看護学 大項目4 妊娠期の看護・大項目6 産褥期の看護、精神看護学 大項目1 精神保健の基本・大項目3 精神看護の対象の理解と支援のための概念・大項目5 安全な治療環境の提供・大項目6 精神保健医療福祉の変遷と法や施策）。core_curriculum は計画の表の記号どおり（MA-001 GE、MA-002 PS、MA-003 SO、MH-001 PR、MH-002 CM、MH-003 GE）。
- 形式：assertion は対象形式（condition に region と対象、differential・common_misconception は null）、provenance は3欄（source_license・legal_basis・source_class）と書誌項目を provenance 内に、status 等は publication_info 内に置いた。「 #」を含む値はない。

#### パート5（HC・NT）

- 出典の重複確認：data/sources/sources.yaml を出典名で検索し、人生の最終段階における医療・ケアの決定プロセスに関するガイドライン、JRC蘇生ガイドライン、医療法、介護保険法、健康保険法、地域包括ケア、医療事故調査のいずれも未登録であることを確認した（新規 SRC-5860から5867 を割り当て）。CDC の隔離予防策ガイドラインは SRC-2198（source_class GOV_US、legal_basis B）として登録済みだったが、本パートでは標準予防策を作らないため使用していない。
- 版の確認（NT-001）：日本蘇生協議会の公式ページで、JRC蘇生ガイドライン2025（オンライン版は2025年10月公開、書籍版は2026年7月13日刊行）が最新版であることを確認し、分割案の2020年版から差し替えた。
- 数値の照合：胸骨圧迫の位置・深さ・テンポは、消防庁通知（令和8年10月23日 消防救第385号）別紙の「主に市民が行う一次救命処置」の表と照合した。地域包括ケアシステムの「おおむね30分以内」「日常生活圏域（具体的には中学校区）」は厚生労働省の公表資料で確認した。入退院支援加算の「入院後3日以内に状況把握・要因の抽出」「入院後7日以内に退院支援計画の作成に着手」は、留意事項通知の A246 の項で確認した。
- 条文の特定：医療事故の定義と報告は医療法第6条の10、院内調査は同法第6条の11。訪問看護の定義は介護保険法第8条第4項、給付は同法第41条、医療保険側は健康保険法第88条。地域包括ケアシステムの法的規定は介護保険法第5条第3項。
- HC 退院支援の探索範囲：診療報酬の入退院支援加算（A246）の施設基準・留意事項（厚生労働省保険局医療課長通知）を確認し、「入院早期からの評価（退院困難な要因の抽出）と地域のサービスとの調整」の主張が公式文書で書けるため HC-004 として作成した。
- NT トリアージの探索範囲：厚生労働省・消防庁の資料では START法の手順そのものを示す公表資料は見つからなかったが、東京都福祉保健局「トリアージハンドブック」（平成31年1月、東京都保健医療局のページで公表）で、トリアージの区分と、歩行・呼吸・循環・意識の生理学的評価による一次トリアージの手順が確認できたため NT-003 として作成した。
- 件数：作成7件（HC 4件、NT 3件）、作らなかった候補1件。


### 独立検証の記録（2026-12-06、作成者と独立の立場で最終ファイルを原典と照合）

- 書誌35件（新規33・再利用2）は、文書名・発行主体・年・法令番号・文書番号の水準で重大な相違なし。重点確認の9件（厚労省告示第207号、認知症基本法＝令和5年法律第65号、認知症施策推進基本計画＝令和6年12月3日閣議決定、葉酸の通知＝平成12年12月28日・健医地生発第78号・児母第72号、行動制限の基準＝昭和63年厚生省告示第130号、産後ケア事業ガイドライン令和8年3月版、保健事業ガイドライン第3版、介護予防マニュアル第4版、JRC蘇生ガイドライン2025）はすべて原典で実在と版を確認した。
- AG-002 の認知症基本法の e-Gov URL は、e-Gov 印刷出力を収載した自治体資料で実在を確認した（形式からの推定ではなかった）。
- 主要数値は原典と一致した：特定健診の階層化（腹囲 男85cm以上・女90cm以上、BMI 25以上、65歳以上は動機付け支援）、病室の床面積 6.4㎡（医療法施行規則第16条第1項第3号イを逐語確認）、とろみ粘度 50–150／150–300／300–500 mPa・s（分類2021の論文PDF）、後期高齢者の質問票 15項目・10類型（類型の列挙まで一致）、葉酸 0.4mg・上限1mg・妊娠1か月以上前〜妊娠3か月（通知の別紙要領 第五・第六）、一次救命処置の約5cm・100〜120回/分。
- 法令カードの条文対応はすべて一致した：介護保険法第27条第1〜8項、母子保健法第12条・第13条・第17条の2、予防接種法第2条・第5条・第8条・第9条、医療法第6条の10・第6条の11。
- SRC-5721 は ME-078・ME-110 訂正パッケージの割当と同一の出典（書誌・URL・ライセンスとも一致）であることを確認した。
- 学会ガイドライン等の RESTRICTED 判定（SRC-5818・5819・5820・5864）は妥当と判断した。

検証を受けて直した点（現状 → 修正後）：
1. AD-003：「予定外の外来受診や緊急入院に至るケースの低減」→「予定外の外来受診・入院が手術に至るケースの低減」（指針の趣旨文に寄せた）。
2. HC-004／SRC-5866：URL を日本病院薬剤師会サイトの写し → 厚生労働省法令等データベースの原典（dataId=00tc4894）に差し替え、source_license を「政府標準利用規約（厚生労働省ホームページ）」に統一した（出典表とカードの両方）。
3. SW-002：「追加リスクの数が多いほど支援の程度を上げる」→「追加リスクの数に応じて支援の程度を判定する」（原典は閾値型の判定のため）。
4. AD-002／SRC-5819：著者表記「日本摂食嚥下リハビリテーション学会医療検討委員会」→「日本摂食嚥下リハビリテーション学会 嚥下調整食委員会」（論文PDFの著者表記に合わせ、出典表とカードの両方）。
5. NA-003・CD-003：主張の末文が出典に直接ない枠組み文である旨を、各カードの uncertainty に明記した（AG-001 のフレイル定義は作成時に自己申告済み）。

未確認のまま残す点（検証で原典に当たれなかったもの）：
- NT-001 の「6cmを超えない」は JRC蘇生ガイドライン2025 の書籍本文では未確認（JRC2025準拠の公開資料には同表現があり、2025版の内容と矛盾しない）。登録側での書籍照合までは未確認として扱う。同カードの uncertainty にある消防庁通知（消防救第385号）の番号・日付も逐語確認は未了。
- AD-001 の褥瘡予防・管理ガイドライン第5版の本文（有料書籍のため未照合。作成時から明記済み）。
- HC-004 の留意事項通知について、令和6年度以降の現行通知での A246 の文言の再確認は未了（登録側への申し送りどおり）。
- AG-004・MA-001・NA-004 は要約水準では矛盾なしだが原典の逐語照合は未実施。NT-003 の START 法の手順の細部はハンドブック本文では未確認（区分表は東京都のページで確認済み）。健康保険法第88条・精神保健福祉法の条文の逐語照合は未実施（法令番号は公知のものと一致）。

登録側への判断事項（本成果物の範囲を超えるもの）：
- 政府文書の source_license の表示名。各府省の利用規約は2024年7月以降「公共データ利用規約（第1.0版）」への移行が進んでおり、「政府標準利用規約」の表示は旧名称だが、規約上は従前の条件が継続するため誤りではない。表記の現行名称への統一はレポジトリ全体での一括判断が望ましい。
