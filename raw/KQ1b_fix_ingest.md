# KQ1 保留の解消分（NX-018・VT-014・LW-010）

元：raw/KQ1_fix_sources.md（NX-018）、raw/KQ1_fix_resubmit.md（VT-014・LW-010）

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-8703 | Doherty CM, Forbes RB. Diagnostic Lumbar Puncture. Ulster Med J. 2014;83(2):93-102 | null | 25075138 | © The Ulster Medical Society 2014（全文はPMC4113153に収載） | B | RESTRICTED | NX-018（候補） |
| SRC-8803 | Nakashima H, Ito K, Katayama Y, et al. The Level of Conus Medullaris in 629 Healthy Japanese Individuals. J Clin Med. 2021;10(14):3182 | 10.3390/jcm10143182 | 34300348 | CC BY 4.0（PMC 掲載ページの表示） | B | OPEN | NX-018 |
| SRC-8684 | 岡真由美, 米田剛. 後天眼球運動障害による複視の視能訓練. 理学療法ジャーナル. 2024;58(7):768-772 | 10.11477/mf.1551203513 | null | 理学療法ジャーナル（医学書院、CC 表示なし） | B | RESTRICTED | VT-014（裏づけ） |
| SRC-8685 | 深井小久子. 科学研究費助成事業 研究成果報告書「新しい視能矯正学の開発（Development of New Orthoptics）」（課題番号 08672045、川崎医療福祉大学、1996〜1997年度） | null | null | KAKEN データベースで公開（CC 表示なし） | B | RESTRICTED | VT-014 |
| SRC-8686 | 日本眼科啓発会議. アイフレイル啓発公式サイト（eye-frail.jp） | null | null | 日本眼科啓発会議の公表資料（CC 表示なし） | B | RESTRICTED | LW-010 |

## カード

```yaml
- id: NX-018
  domain: NX
  subdomain: 腰椎穿刺の穿刺部位
  assertion:
    plain_statement_ja: 成人の脊髄は第1腰椎から第2腰椎の高さで脊髄円錐として終わるため、腰椎穿刺はそれより尾側の腰椎の間（第3・第4腰椎の間や第4・第5腰椎の間など）から行い、脊髄そのものを針で傷つけないようにする。穿刺部位を決める目安として、両側の腸骨稜の頂点を結ぶ線が第4腰椎棘突起の高さに当たることが用いられる。円錐より下の脊柱管内には馬尾の神経根が髄液の中を走っており、針が触れても脊髄のような損傷にはなりにくい。
    condition:
      region: 日本
      study: 腰椎穿刺の手技に関する総説（Doherty CM, Forbes RB. 2014）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8703
    source: Doherty CM, Forbes RB. Diagnostic Lumbar Puncture. Ulster Med J. 2014;83(2):93-102
    doi: null
    pmid: '25075138'
    pmcid: PMC4113153
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4113153/
    source_license: © The Ulster Medical Society 2014（全文はPMC4113153に収載）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8803（Nakashima H, Ito K, Katayama Y, et al. J Clin Med. 2021。日本人健常者629人のMRI計測で、脊髄円錐の典型は第1腰椎の下部で、分布はL1 45.8%・L1-2 12.6%・L2 1.4%）、SRC-8700（第120回医師国家試験 B問題第20問。腰椎穿刺で脊髄を避けることが正答の前提）による
  uncertainty: 3点を確認した。(1) 主出典 SRC-8703 の本文（解剖と手技の節）で、穿刺は第3・第4腰椎の間を標準とすること、腸骨稜を結ぶ線（Tuffier線）が第4腰椎棘突起の目安になることを確認した。(2) 脊髄円錐の高さは、今回追加した Nakashima ら（SRC-8803）の本文で確認した：日本人健常者629人のMRI計測で円錐の典型は第1腰椎の下部にあり、L1-2・L2で終わる例も合わせると、第1〜第2腰椎の高さで終わるという記載と実測分布が一致する（旧版で「標準解剖の記載に依る」としていた部分を、本文を読める資料で置き換えた）。(3) 国家試験：SRC-8700（第120回医師国家試験 B問題第20問）で裏づけた。問題文・選択肢の文は写していない。本回に採点除外・正答の訂正の公表はなく、同問は通常採点である。国試は主出典にせず裏づけの1点としてのみ使う。小児では円錐の位置がより尾側になるため、本カードは成人を対象として書いた。kokushi は登録時に医師国家試験出題基準で照合する。
  curriculum:
    core_curriculum: null
    kokushi: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: VT-014
  domain: VT
  subdomain: Fusion lock 訓練の位置づけ
  assertion:
    plain_statement_ja: Fusion lock 訓練は、後天の眼球運動障害に対する視能訓練の一つで、眼球運動の改善が得られた段階で行う融像の訓練である。部分的な融像が残っている例に最も適し、第一眼位で安定した融像が得られるようになることで、融像の範囲（融像野）の拡大が期待できる。眼球運動そのものの改善が得られていない時期に行う訓練ではなく、衝動性眼球運動訓練などで運動の改善を図った後に置かれる。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8685
    source: 深井小久子. 科学研究費助成事業 研究成果報告書「新しい視能矯正学の開発（Development of New Orthoptics）」（課題番号 08672045、川崎医療福祉大学、1996〜1997年度）
    doi: null
    pmid: null
    pmcid: null
    url: https://kaken.nii.ac.jp/en/grant/KAKENHI-PROJECT-08672045/
    source_license: KAKEN データベースで公開（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-8684（岡真由美・米田剛 2024。後天眼球運動障害による複視への視能訓練の総説）、SRC-6574（第56回視能訓練士国家試験。午後第47問＝Fusion lock 訓練について誤っているものとして、発症後長期間が経過した慢性の後天眼球運動障害に適しているという記述を問う）
  uncertainty: 主出典の報告書概要（KAKEN データベースで公開）で、後天眼球運動障害のプログラムでは眼球運動の改善が得られた後に Fusion lock 訓練が有効だったこと、部分的な融像の例に最も適していたこと、第一眼位で安定した融像が得られれば融像範囲が拡大しうることを確認した。なお、初版にあった「発症から長期間が経過して固定した慢性の例では、この訓練の適応は限られる」という文は、主出典の報告書に明記がなく、国試の前提と訓練の段階づけからの読みにとどまっていたため、受け入れ時の保留を受けて、出し直しにあたって主張文から除いた。第56回の採点除外は午前第1問・午前第37問のみで午後第47問は含まれず、正答の訂正の公表もない。kokushi は VT-003・VT-005 の扱いに倣って null とした。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
- id: LW-010
  domain: LW
  subdomain: アイフレイルの概念と自己チェック
  assertion:
    plain_statement_ja: アイフレイルは、加齢に伴って目の機能が低下した状態を指す概念で、日本眼科啓発会議が提唱した。その背景には、白内障、緑内障、糖尿病網膜症、加齢黄斑変性などの眼疾患が隠れていることがある。啓発の道具として10項目の自己チェックリストが示され、2項目以上に当てはまればアイフレイルの可能性があるとして、眼科で検査を受けるきっかけにする。失明予防の健診・検診の枠組みは LW-004 が担う。
    condition:
      region: 日本
      対象: 視能訓練士の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8686
    source: 日本眼科啓発会議. アイフレイル啓発公式サイト（eye-frail.jp）
    doi: null
    pmid: null
    pmcid: null
    url: https://www.eye-frail.jp/
    source_license: 日本眼科啓発会議の公表資料（CC 表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: SRC-6574（第56回視能訓練士国家試験。午前第10問＝アイフレイルに関与する疾患として白内障と緑内障を問う）
  uncertainty: 主出典は日本眼科啓発会議の公式サイトで、アイフレイルの定義、背景になりうる疾患（白内障・緑内障・糖尿病網膜症・加齢黄斑変性）、10項目の自己チェックリストと「2項目以上でアイフレイルの可能性」という目安を確認した。なお、初版にあった「2024年の検証研究でチェックリストの該当と眼疾患との有意な関連が示された」という文は、その検証研究（山田昌和ら、日本眼科学会雑誌 2024、旧 SRC-8687）を論文本文ではなく二次資料での引用でしか確かめられていなかったため、受け入れ時の保留を受けて、出し直しにあたって主張文から除き、同出典は corroboration と出典表からも外した。第56回の採点除外は午前第1問・午前第37問のみで午前第10問は含まれず、正答の訂正の公表もない。kokushi は LW-001・LW-004 の扱いに倣って null とした。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-08'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```
