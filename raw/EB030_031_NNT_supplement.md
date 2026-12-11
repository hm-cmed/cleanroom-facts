> 登録側の注記（2026-12-11）：番号は作り手の仮番号のまま（EB-030・EB-031、SRC-9001・9002）で登録。Wald & Morris の PMID とMurad らのライセンス表示を PubMed で確認して書き込んだ（主張文は変更なし）。

# NNTの限界に関する補強カード（EB-030・EB-031 仮番号、新規2件）

動画 EB_005「NNTは『何人に1人効く』ではない？」の根拠は Cook & Sackett, BMJ 1995（根拠カード EB-016、作成側番号 EB-015、裏づけ Altman 1998）で古いため、近年の方法論文で補足する補強カードを作成した。

- **EB-030（仮）**：Wald & Morris, Int J Epidemiol 2020。NNTの見落とされがちな2つの限界（評価期間への依存の具体例と、「効く人／効かない人」の二分法が発症を遅らせる利益を数え落とすこと）。全文を原典（Oxford Academic）で確認した。
- **EB-031（仮）**：Murad et al., J Clin Epidemiol 2025。GRADE関係者らによる「意思決定の場面ではNNTの使用をやめ、絶対リスク差を使うべきだ」という提案。全文は購読制で届かず、主張は抄録で確認できる範囲に限った（uncertainty に明記）。

番号はいずれも作成側の仮番号であり、登録時に振り直される。EB-029 は EB_004 補強（Greenland ら 2016）で使用済みのため、次の EB-030・EB-031 を仮番号とした。出典番号 SRC-9001・SRC-9002 も仮番号で、登録時に出典マスター全体と DOI・PMID で重複照合し、既存出典であれば既存番号を再利用すること（作成時点でワークスペース内の成果物に両論文の既存登録は見つからなかった）。

## 1. 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9001（仮） | Wald NJ, Morris JK. Two under-recognized limitations of number needed to treat. Int J Epidemiol. 2020;49(2):359-360 | 10.1093/ije/dyz267 | 31965151 | © The Author(s) 2020; all rights reserved（原典の表示、CC表示なし） | B | RESTRICTED | EB-030 |
| SRC-9002（仮） | Murad MH, Falck-Ytter Y, Ramachandran N, Davitkov P, Morgan RL. The number needed to treat: it is time to bow out gracefully. J Clin Epidemiol. 2025;187:111924 | 10.1016/j.jclinepi.2025.111924 | 40782977 | Copyright © 2025 Elsevier Inc. All rights reserved.（PubMed の表示） | B | RESTRICTED | EB-031 |

## 2. 事実カード（YAML）

```yaml
- id: EB-030
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: NNT（治療必要数）には見落とされがちな限界が2つある。1つ目は、評価する期間に強く依存することである。たとえば1年間でイベント割合が治療群5%・対照群10%ならNNTは20だが、同じ相対リスク減少50%のまま5年間で25%対50%になればNNTは4になり、期間を明示しないNNTは意味を持たない。2つ目は、NNTのもとになる絶対リスク減少が「イベントを避けられた人」と「まったく利益のない人」の二分を前提にしていることである。実際には、慢性疾患の予防では多くの人でイベントの発症が遅れる形で利益が生じており、発症を遅らせて得られた「イベントのない生存年数」はNNTでは数えられない。そのため、短い期間のNNTだけを見ると、予防的治療の利益を大きく過小評価することがある。
    condition:
      region: 国際
      対象: 医療者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9001
    source: 'Wald NJ, Morris JK. Two under-recognized limitations of number needed to treat. Int J Epidemiol. 2020;49(2):359-360'
    doi: 10.1093/ije/dyz267
    pmid: '31965151'
    pmcid: null
    url: https://doi.org/10.1093/ije/dyz267
    source_license: '© The Author(s) 2020; all rights reserved. Published by Oxford University Press（原典の表示、CC表示なし）'
    legal_basis: B
    source_class: RESTRICTED
    corroboration: 'NNTの定義と信頼区間の扱いは既存カード EB-016（Cook & Sackett 1995、裏づけ Altman 1998）で担われており、本カードは期間依存の具体例と「発症を遅らせる利益を数え落とす」限界を補う'
  uncertainty: '全文は原典（Oxford Academic、2020年1月21日オンライン公開）で確認した。数値例（1年で20、5年で4、相対リスク減少はいずれも50%）は出典の仮定例であり、実在の治療の実測値ではない。代替指標として出典が提案する「生涯で何らかの利益を受ける人の割合」と「その人たちの平均の、イベントなしで得られる生存年数」は、生命表解析による推定を前提とする提案であり、標準的な報告様式として確立したものではないため、主張文では提案として書いていない。PMID は登録時に PubMed で照合し 31965151 と確認した（2026-12-11）。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-11'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: EB-031
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: NNTは分かりやすい絶対効果の指標だが、ガイドライン作成・政策決定・医療技術評価のような意思決定の場面では使うのをやめるべきだ、という提案が2025年に出されている。理由は2つある。1つ目は、絶対リスク差の信頼区間が「差なし」を含む場合、NNTの信頼区間は無限大を挟んで分断され、利益側と害側にまたがる解釈しにくい形になることである。2つ目は、複数のアウトカムで利益と害を比べるとき、NNTの尺度では比較が複雑になることである。意思決定では、NNTではなく絶対リスク差そのもの（たとえば1000人あたり何件の差か）を使う方が適切だとされる。
    condition:
      region: 国際
      対象: 医療者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9002
    source: 'Murad MH, Falck-Ytter Y, Ramachandran N, Davitkov P, Morgan RL. The number needed to treat: it is time to bow out gracefully. J Clin Epidemiol. 2025;187:111924'
    doi: 10.1016/j.jclinepi.2025.111924
    pmid: '40782977'
    pmcid: null
    url: https://doi.org/10.1016/j.jclinepi.2025.111924
    source_license: 'Copyright © 2025 Elsevier Inc. All rights reserved.（PubMed の表示、2026-12-11 登録時に確認）'
    legal_basis: B
    source_class: RESTRICTED
    corroboration: '信頼区間が無限大を挟む形になることは既存カード EB-016（Altman 1998 の裏づけ）でも扱われており、本カードはそれを意思決定の場面での使用中止提案として位置づけ直す2025年の議論を補う'
  uncertainty: '全文は購読制で届かなかったため、主張は抄録（PubMed収載）で確認できる範囲に限った。「1000人あたり何件」という表し方は絶対リスク差の一般的な提示形式であり、出典抄録の文言そのものではない。著者らはGRADEの関係者を含むが、本論文はGRADE Working Groupの公式ガイダンスではなく、著者らの提案（proposal）である。ライセンスは登録時に PubMed の表示（Elsevier の権利留保）で確認し、RESTRICTED とした。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-11'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## 3. 独立検証の記録（2026-12-11）

- Wald & Morris 2020：書誌（著者・誌名・年・巻・号・頁・DOI）は原典ページ（Oxford Academic）の Cite 表示で照合。主張文の各文は全文で確認した（期間依存の数値例、二分法の前提、発症遅延による利益、過小評価の帰結）。ライセンスは原典末尾の表示「© The Author(s) 2020; all rights reserved」で確認し RESTRICTED。PMID は確認できず null（後付け再照合の対象）。
- Murad et al. 2025：書誌（著者5名・誌名・2025年11月・187巻・論文番号111924・DOI・PMID 40782977）は PubMed 収載情報で照合。主張は抄録の範囲内のみ（2つの限界と使用中止の提案、絶対リスク差が適切という結論）。全文未確認であることと、公式ガイダンスではなく提案であることを uncertainty に明記した。ライセンス未確認のため RESTRICTED。
- 番号：EB-030・EB-031 は仮番号（EB-029 使用済みを確認）。SRC-9001・SRC-9002 も仮番号。両論文ともワークスペース内の既存成果物に登録が見当たらなかったが、出典マスター全体との DOI・PMID 照合は登録時に行うこと。
- YAML はパースして値が原文どおりか点検済み（「 #」を含むプレーン値はなし）。

## 4. EB_005 動画への組み込み案

現行 EB_005 は9場面・55.4秒。場面8（信頼区間が無限大を挟む形）の直後、締めの前に1〜2場面を足すのが自然。

- **案A（1場面追加、推奨）**：Murad 2025 の提案を締め前に置く。「2025年には、ガイドラインなどの意思決定ではNNTをやめて、1000人あたりの差で示そうという提案も出ています」。締めは「NNTを見るときは、もとのリスクと期間、そして絶対差そのものも見てください」に更新。出典行に Murad 2025 を追加し、根拠カードは EB-016＋EB-031（仮）になる。長さは約62秒で、自然な速さを優先する方針の範囲内。
- **案B（2場面追加）**：案Aに Wald 2020 の「発症を遅らせる利益は数えられない」を場面5（群の平均）の後か場面7（期間）の後に追加。「効く人と効かない人に分ける見方では、発症が遅れる利益は数えられません」。約68秒になるため、既存場面の統合（場面3・4の統合など）で尺を抑えるのがよい。
- 説明文には両論文の書誌を追記し、「NNTの使用をやめるべき」は著者らの提案であって公式の決定ではない旨を1行入れる。
