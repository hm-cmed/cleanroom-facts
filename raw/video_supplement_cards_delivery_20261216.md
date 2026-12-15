# 動画補強カード納品文書（仮番号17枚）

作成：2026-12-16。動画改訂で文献検索を追加した際に作業コピー（~/workspace/video_studio/data/facts/ME.yaml・EB.yaml）に仮番号で作成した補強カード17枚（ME-128〜137、EB-030〜036）の納品文書です。Claudeへ渡し、ダブルチェック（独立検証）→受け入れ検査→レポジトリ登録をお願いします。

## 経緯と注意

- 2026-12-11の分担見直し以降、動画改訂時の補強カードが「仮番号で作業コピーに追加→動画公開」までで止まり、事実票側のダブルチェック→登録が積み残っていました。本納品でその未了分をまとめて渡します。
- 全17枚とも status: draft、verifier: null、verified_at: null で、作成と分けた独立検証は未実施です。
- カード番号（ME-128〜137、EB-030〜036）と出典番号（SRC-9101〜9110、SRC-9001〜9007）は仮番号です。登録時に、出典マスター全体・前後の回とDOI・PMIDで重複照合し、既存文献には既存SRC番号を使い、番号の衝突がないか確認して正式化してください。SRC-9101はレポジトリ側で別文脈のヒットがあったとの報告もあるため、特に確認をお願いします。
- EB-030・EB-031については、レポジトリ取り込み済み（SRC-9001・9002正式）との調査報告と、未登録との調査報告が食い違っています。登録済みであれば二重登録を避け、その旨を返してください。
- ライセンスは下表のとおり未確認・暫定が大半です。登録時に実際の表示文で確認し、source_license・legal_basis・source_classを確定してください。CC BYと暫定記載のものもsource_classはRESTRICTEDのままです。
- PMIDがnullのもの（ME-129、EB-030、EB-035、EB-036）は登録時に再照合してください。ME-131とME-133は同一資料（厚労省資料1）を出典とするため、SRC番号を分けるか共通化するか判断をお願いします。
- 動画は大半が公開済みです。登録時にカード番号が変わる場合は、動画説明文の根拠カード番号の差し替えが必要になるため、新旧対応表を返してください。

## 一覧

| カード | 作成日 | 動画（公開状況） | 出典 | 仮SRC | ライセンス確認状況 |
|---|---|---|---|---|---|
| ME-128 | 2026-12-12 | ME_019 医師の燃え尽きへの介入（公開済み 2026-12-12 https://youtube.com/shorts/iWs3wVYPaiM） | Haslam A, Tuia J, Miller SL, Prasad V. Systematic Review and Meta-Analysis of Randomized Trials Testing Interventions to Reduce Physician Burnout. Am J Med. 2024;137(3):249-257.e1 | SRC-9101 | 実表示確認済み（カード記載の範囲）：Copyright © 2023 Elsevier Inc. All rights reserved（PubMed収載の表示、CC表示なし）（legal_basis B、source_class RESTRICTED） |
| ME-129 | 2026-12-12 | ME_019（同上） | National Academy of Medicine. National Plan for Health Workforce Well-Being. 2022 | SRC-9102 | 未確認：未確認（公式ページにCC表示を確認できず。登録時に実際の表示で確認すること）（legal_basis B、source_class RESTRICTED） |
| ME-130 | 2026-12-12 | ME_019（同上） | Fazen LE, Roemer EC, Kent KB, Wilson LM, Zhang A, Gharibani T, Wong A, Tao XG, Goetzel RZ, Ahmed A, Saldanha IJ. Predictors, Consequences, and Organizational Interventions for Burnout Among Healthcare Workers: A Systematic Review of Longitudinal Studies. AHRQ Evidence-based Practice Center Systematic Review. Bookshelf ID NBK625536 | SRC-9103 | 未確認：未確認（全文ページに到達できず。登録時に実際の表示で確認すること）（legal_basis B、source_class RESTRICTED） |
| ME-131 | 2026-12-13 | ME_020 新専門医制度（公開済み 2026-12-14 https://youtube.com/shorts/yrWWf7r8TbY） | 厚生労働省. 令和8年度第1回 医道審議会医師分科会医師専門研修部会 資料1「令和8年度の専攻医採用と令和9年度の専攻医募集について」. 2026年7月15日 | SRC-9104 | 暫定（登録時に実表示確認が必要）：政府公開資料（厚生労働省ウェブサイト掲載。登録時に実際の表示で確認すること）（legal_basis B、source_class RESTRICTED） |
| ME-132 | 2026-12-13 | ME_020（同上） | 厚生労働省. 令和8年度第5回 医道審議会医師分科会医師専門研修部会 参考資料3「サブスペシャルティ認定領域一覧（2025年12月19日現在 機構資料）」. 2026年3月18日 | SRC-9105 | 暫定（登録時に実表示確認が必要）：政府公開資料（厚生労働省ウェブサイト掲載。登録時に実際の表示で確認すること）（legal_basis B、source_class RESTRICTED） |
| ME-133 | 2026-12-13 | ME_020（同上） | 厚生労働省. 令和8年度第1回 医道審議会医師分科会医師専門研修部会 資料1「令和8年度の専攻医採用と令和9年度の専攻医募集について」. 2026年7月15日 | SRC-9106 | 暫定（登録時に実表示確認が必要）：政府公開資料（厚生労働省ウェブサイト掲載。登録時に実際の表示で確認すること）（legal_basis B、source_class RESTRICTED） |
| ME-134 | 2026-12-15 | ME_022 ポートフォリオによる評価（公開済み 2026-12-16 https://youtube.com/shorts/rwyf_kS2NaU） | Lim AJS, Hong DZ, Pisupati A, Ong YT, Yeo JYH, Chong EJX, Koh YZ, Wang M, Tan R, Koh KK, Ting JJQ, Lam BKY, Chiam M, Lee ASI, Chin AMC, Fong W, Wijaya L, Tan LHS, Krishna LKR. Portfolio use in postgraduate medical education: a systematic scoping review. Postgrad Med J. 2023;99(1174):913-927 | SRC-9107 | 暫定（登録時に実表示確認が必要）：出版社サイトで確認。登録時に実際の表示で確認すること（legal_basis B、source_class RESTRICTED） |
| ME-135 | 2026-12-15 | ME_022（同上） | Shadan M, Shalaby RH, Ziganshina A, Ahmed S. Integrating portfolio and mentorship in competency-based medical education: a Middle East experience. BMC Med Educ. 2025;25(1):36 | SRC-9108 | 暫定（登録時に実表示確認が必要）：CC BY（BMC Medical Education）。登録時に実際の表示で確認すること（legal_basis B、source_class RESTRICTED） |
| ME-136 | 2026-12-15 | ME_022（同上） | Nawa N, Okada E, Akaishi Y, Kashimada A, Okada H, Okuhara T, Kiuchi T, Takahashi M, Ohde S, Fukui T, Tanaka Y, Yamawaki M. Analysis of the growth trajectories of junior residents in Japan: a longitudinal cohort study using data from a nationwide e-portfolio system (EPOC2). BMJ Open. 2025;15(1):e087625 | SRC-9109 | 暫定（登録時に実表示確認が必要）：CC BY（BMJ Open）。登録時に実際の表示で確認すること（legal_basis B、source_class RESTRICTED） |
| ME-137 | 2026-12-15 | ME_022（同上） | Furzer E, Newton PM. Is reflective writing a valid summative assessment in the era of GenAI? A scoping review. Med Teach. 2026;48(11):1992-2005 | SRC-9110 | 暫定（登録時に実表示確認が必要）：出版社サイトで確認。登録時に実際の表示で確認すること（legal_basis B、source_class RESTRICTED） |
| EB-030 | 2026-12-11 | EB_005 NNT（レビュー待ち（未公開、キュー記録）） | Wald NJ, Morris JK. Two under-recognized limitations of number needed to treat. Int J Epidemiol. 2020;49(2):359-360 | SRC-9001 | 実表示確認済み（カード記載の範囲）：© The Author(s) 2020; all rights reserved. Published by Oxford University Press（原典の表示、CC表示なし）（legal_basis B、source_class RESTRICTED） |
| EB-031 | 2026-12-11 | EB_005（同上） | Murad MH, Falck-Ytter Y, Ramachandran N, Davitkov P, Morgan RL. The number needed to treat: it is time to bow out gracefully. J Clin Epidemiol. 2025;187:111924 | SRC-9002 | 未確認：未確認（Elsevier、CC表示を確認できず。登録時に実際の表示で確認すること）（legal_basis B、source_class RESTRICTED） |
| EB-032 | 2026-12-12 | EB_006 事前確率と尤度比（公開済み 2026-12-12 https://youtube.com/shorts/LKZ4TRvOUgA） | Morgan DJ, Pineles L, Owczarzak J, Magder L, Scherer L, Brown JP, Pfeiffer C, Terndrup C, Leykum L, Feldstein D, Foy A, Stevens D, Koch C, Masnick M, Weisenberg S, Korenstein D. Accuracy of Practitioner Estimates of Probability of Diagnosis Before and After Testing. JAMA Intern Med. 2021;181(6):747-755 | SRC-9003 | 未確認：未確認（PMC収載あり。登録時に実際の表示で確認すること）（legal_basis B、source_class RESTRICTED） |
| EB-033 | 2026-12-12 | EB_006（同上） | Kohn MA. Key concepts in clinical epidemiology: reporting on the accuracy of continuous tests. J Clin Epidemiol. 2022;141:157-160 | SRC-9004 | 実表示確認済み（カード記載の範囲）：Copyright © 2021 Elsevier Inc. All rights reserved（PubMed収載の表示、CC表示なし）（legal_basis B、source_class RESTRICTED） |
| EB-034 | 2026-12-13 | EB_007 生存曲線の読み方（公開済み 2026-12-14 https://youtube.com/shorts/gACzosipL24） | Morris TP, Jarvis CI, Cragg W, Phillips PPJ, Choodari-Oskooei B, Sydes MR. Proposals on Kaplan-Meier plots in medical research and a survey of stakeholder views: KMunicate. BMJ Open. 2019;9:e030215 | SRC-9005 | 暫定（登録時に実表示確認が必要）：CC BY（BMJ Open、登録時に実際の表示で確認すること）（legal_basis B、source_class RESTRICTED） |
| EB-035 | 2026-12-13 | EB_007（同上） | Han K, Jung I. Restricted Mean Survival Time for Survival Analysis: A Quick Guide for Clinical Researchers. Korean Journal of Radiology. 2022;23(5):495-499 | SRC-9006 | 未確認：未確認（登録時に実際の表示で確認すること）（legal_basis B、source_class RESTRICTED） |
| EB-036 | 2026-12-13 | EB_007（同上） | Keene ON, Lynggaard H, Englert S, Lanius V, Wright D. Why estimands are needed to define treatment effects in clinical trials. BMC Medicine. 2023;21:276 | SRC-9007 | 暫定（登録時に実表示確認が必要）：CC BY（BMC Medicine、登録時に実際の表示で確認すること）（legal_basis B、source_class RESTRICTED） |

## カード本文（raw YAML）

各カードは作業コピーからそのまま抜き出したものです。```yaml の行の直後には改行を入れています。

### ME-128（ME_019 医師の燃え尽きへの介入／公開済み 2026-12-12 https://youtube.com/shorts/iWs3wVYPaiM）

```yaml
id: ME-128
domain: ME
subdomain: 医療者教育
assertion:
  plain_statement_ja: 医師の燃え尽きへの介入の効果を、無作為化試験だけに絞って統合した2024年の系統的レビュー・メタ解析（2023年1月までの検索、38件）では、介入群と対照群の差は、情緒的消耗スコアで平均マイナス1.11ポイント（95%信頼区間マイナス2.14〜マイナス0.09、20件）、脱人格化スコアで平均マイナス0.32ポイント（マイナス0.63〜マイナス0.01、17件）にとどまった。個人的達成感の差は平均プラス1.11ポイントだったが、信頼区間は差なしを含んでいた。著者らは、数値上の改善が臨床的に意味のある燃え尽きの変化につながるかは疑わしく、追跡期間の短さ、評価の偏り、介入効果のばらつきから、燃え尽きの原因のより細かな理解が必要だと結論している。
  condition:
    region: 国際
    対象: 医師・研修医・その他の医療者
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9101
  source: Haslam A, Tuia J, Miller SL, Prasad V. Systematic Review and Meta-Analysis of Randomized Trials Testing Interventions to Reduce Physician Burnout. Am J Med. 2024;137(3):249-257.e1
  doi: 10.1016/j.amjmed.2023.10.003
  pmid: '37890569'
  pmcid: null
  url: https://doi.org/10.1016/j.amjmed.2023.10.003
  source_license: Copyright © 2023 Elsevier Inc. All rights reserved（PubMed収載の表示、CC表示なし）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 介入で燃え尽きが下がる方向自体は既存カード ME-019（West et al. Lancet 2016）で担われており、本カードは無作為化試験のみの統合では効果量が小さいという更新を補う
uncertainty: 主張は抄録（PubMed収載）で確認できる範囲に限った。対象は医師だけでなく研修医とその他の医療者を含み、38件中31件がMaslach Burnout Inventoryを用いていた。異質性は情緒的消耗でI2 74.5%、脱人格化で54.2%と大きい。West 2016の前後比較中心の低下幅と単純比較はできない（設計と estimand が異なる）。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-12'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### ME-129（ME_019／同上）

```yaml
id: ME-129
domain: ME
subdomain: 医療者教育
assertion:
  plain_statement_ja: 2022年にNational Academy of Medicineが公表したNational Plan for Health Workforce Well-Beingは、医療者の燃え尽きをシステムの問題と位置づけ、個人の努力に委ねず、医療機関・政府・支払者・教育機関など複数主体の集団行動で取り組むことを求めている。優先領域は7つで、（1）前向きな職場・学習環境と文化の創出と維持、（2）測定・評価・戦略・研究への投資、（3）精神的健康の支援と偏見の解消、（4）日常業務の規制・法令・方針上の障壁への対処、（5）効果的なテクノロジー手段の活用、（6）ウェルビーイングを長期的な価値として制度化すること、（7）多様で包摂的な医療人材の確保と定着である。投資は複数の水準から行われるべきだとされている。
  condition:
    region: 米国
    対象: 医療者全般
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9102
  source: National Academy of Medicine. National Plan for Health Workforce Well-Being. 2022
  doi: null
  pmid: null
  pmcid: null
  url: https://nam.edu/news-and-insights/national-academy-of-medicine-publishes-national-plan-for-health-workforce-well-being-and-calls-for-collective-movement-to-address-burnout-crisis/
  source_license: 未確認（公式ページにCC表示を確認できず。登録時に実際の表示で確認すること）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 組織向け介入の存在と効果は既存カード ME-019（West et al. Lancet 2016）で担われており、本カードは対策の重心がシステム全体の集団行動へ移ったという政策水準の更新を補う
uncertainty: 本計画は米国の医療制度を前提とした提言文書であり、介入効果を検証した研究ではない。優先領域の列挙は公式発表ページの記載に基づく。日本へのそのままの適用はできない。DOIは確認できなかったため null とし、登録時に再照合すること。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-12'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### ME-130（ME_019／同上）

```yaml
id: ME-130
domain: ME
subdomain: 医療者教育
assertion:
  plain_statement_ja: 米国の医療者を対象に、燃え尽きの予測因子・帰結・組織介入を縦断研究だけで統合したAHRQの系統的レビュー（2014年1月から2025年6月3日までの検索、140件）では、システムレベルの介入72件（無作為化試験15件、非無作為化比較試験8件、前後比較49件）のうち、研修介入、資源介入、勤務調整介入についてはエビデンスの強さが低く、確かな結論は出せなかった。ピア・チーム支援のうち悲嘆支援を含む介入は、共感疲労などに影響しないことが中等度のエビデンスで示された。一方、電子カルテの使用量が多いほど燃え尽き全体が多い関連と、燃え尽きが高いほど離職が多い関連（医師が医療システムを離れる調整オッズ比2.68など）は中等度のエビデンスで示された。介入の害を報告した研究はなかった。
  condition:
    region: 米国
    対象: 医療者全般
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9103
  source: 'Fazen LE, Roemer EC, Kent KB, Wilson LM, Zhang A, Gharibani T, Wong A, Tao XG, Goetzel RZ, Ahmed A, Saldanha IJ. Predictors, Consequences, and Organizational Interventions for Burnout Among Healthcare Workers: A Systematic Review of Longitudinal Studies. AHRQ Evidence-based Practice Center Systematic Review. Bookshelf ID NBK625536'
  doi: 10.23970/AHRQEPCSRBURNOUT
  pmid: '42902623'
  pmcid: null
  url: https://doi.org/10.23970/AHRQEPCSRBURNOUT
  source_license: 未確認（全文ページに到達できず。登録時に実際の表示で確認すること）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 組織向け介入の効果の方向は既存カード ME-019（West et al. Lancet 2016）で担われており、本カードは組織介入のエビデンスの強さがなお低いという最新の留保を補う
uncertainty: 主張はPubMed収載の抄録で確認できる範囲に限った。対象は米国の医療者の縦断研究のみで、横断研究は除外されている。公表年は作成時点で確定できなかったため書誌に年を入れていない（検索は2025年6月3日まで）。ライセンス表示は未確認のため RESTRICTED とし、登録時に原典の表示で確認すること。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-12'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### ME-131（ME_020 新専門医制度／公開済み 2026-12-14 https://youtube.com/shorts/yrWWf7r8TbY）

```yaml
id: ME-131
domain: ME
subdomain: 医療者教育
assertion:
  plain_statement_ja: 2026年度の専攻医採用は9,998人で、専門研修が開始された2018年度の8,410人から増え、2018〜2026年度の中で最も多い。専攻医採用実績数は2018年8,410人、2019年8,615人、2020年9,082人、2021年9,183人、2022年9,448人、2023年9,325人、2024年9,454人、2025年9,762人、2026年9,998人と推移している。
  condition:
    region: 日本
    対象: 医師・専攻医
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9104
  source: 厚生労働省. 令和8年度第1回 医道審議会医師分科会医師専門研修部会 資料1「令和8年度の専攻医採用と令和9年度の専攻医募集について」. 2026年7月15日
  doi: null
  pmid: null
  pmcid: null
  url: https://www.mhlw.go.jp/content/10803000/001723771.pdf
  source_license: 政府公開資料（厚生労働省ウェブサイト掲載。登録時に実際の表示で確認すること）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 新専門医制度の枠組み自体は既存カード ME-020（厚労省検討会報告書2013）で担われており、本カードは制度開始後の専攻医採用規模の現在値を補う
uncertainty: 数値は資料中の「専攻医採用実績数 診療科別一覧表（令和8年3月2日時点 確定値）」の合計で確認した。「過去最多」は2018〜2026年度の範囲内での最大を指す。動画補強用に2026-12-13作成した仮番号カードで、レポジトリ登録は未実施。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-13'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### ME-132（ME_020／同上）

```yaml
id: ME-132
domain: ME
subdomain: 医療者教育
assertion:
  plain_statement_ja: 二段階目のサブスペシャルティ領域は、2025年12月19日時点で31領域が一覧に並び、うち27領域で整備基準が承認されている。2025年には新生児、小児循環器、小児神経、婦人科腫瘍の4領域が新たに認定・承認された。一方、アレルギー・感染症・老年科の3領域は承認保留で、全領域が認定済みというわけではない。
  condition:
    region: 日本
    対象: 医師・専門医
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9105
  source: 厚生労働省. 令和8年度第5回 医道審議会医師分科会医師専門研修部会 参考資料3「サブスペシャルティ認定領域一覧（2025年12月19日現在 機構資料）」. 2026年3月18日
  doi: null
  pmid: null
  pmcid: null
  url: https://www.mhlw.go.jp/content/10803000/001675411.pdf
  source_license: 政府公開資料（厚生労働省ウェブサイト掲載。登録時に実際の表示で確認すること）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 二段階制という枠組み自体は既存カード ME-020 で担われており、本カードは二段階目の整備が2025年にも進んでいる現在値を補う
uncertainty: 領域数と承認数は一覧表で数えて確認した。内分泌代謝内科は整備基準の提出を見送った旨の注記があるため、「31領域すべて認定済み」とは言わない。動画補強用に2026-12-13作成した仮番号カードで、レポジトリ登録は未実施。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-13'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### ME-133（ME_020／同上）

```yaml
id: ME-133
domain: ME
subdomain: 医療者教育
assertion:
  plain_statement_ja: 2026年度の専攻医募集のシーリングは算出方法が見直され、通常プログラムの定員は当該診療科の全国専攻医採用数と都道府県人口を加味して算出されるようになった。あわせて、大学病院等の基幹病院から地域へ指導医を派遣した実績がある場合、その実績に応じて通常プログラムの定員数を増加させる仕組みが導入された。
  condition:
    region: 日本
    対象: 医師・専攻医
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9106
  source: 厚生労働省. 令和8年度第1回 医道審議会医師分科会医師専門研修部会 資料1「令和8年度の専攻医採用と令和9年度の専攻医募集について」. 2026年7月15日
  doi: null
  pmid: null
  pmcid: null
  url: https://www.mhlw.go.jp/content/10803000/001723771.pdf
  source_license: 政府公開資料（厚生労働省ウェブサイト掲載。登録時に実際の表示で確認すること）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 日本専門医機構「令和6年度（2024年度）事業報告書」（2025年6月30日定時社員総会承認、https://jmsb.or.jp/wp-content/uploads/2025/10/report_r6.pdf）でも、2026年度シーリング見直し案が2024年12月と2025年1月の専門研修部会で提示され、19基本領域との協議を経てパイロット的に実施することになったと記録されている
uncertainty: 見直しはパイロット的な実施として始まったもので、恒常的な制度として確定したとは言わない。指導医派遣による定員加算には上限がある。動画補強用に2026-12-13作成した仮番号カードで、レポジトリ登録は未実施。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-13'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### ME-134（ME_022 ポートフォリオによる評価／公開済み 2026-12-16 https://youtube.com/shorts/rwyf_kS2NaU）

```yaml
id: ME-134
domain: ME
subdomain: アセスメント
assertion:
  plain_statement_ja: 卒後医学教育におけるポートフォリオ利用の系統的スコーピングレビュー（2023年）では、12,313件の抄録から76件の全文論文が対象となった。ポートフォリオは、時間・学習者・文脈に応じた小さな能力単位であるマイクロコンピテンシーを捉え、知識・技能・態度を評価する助けになるとされた。一方で、内容・質・構造のばらつきが、異なる場面での活用と効果を弱める要因として挙げられた。著者らは開発・実施・改善の3段階からなる6ステップの枠組みを提案した。
  condition:
    region: 国際
    対象: 教育者
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9107
  source: 'Lim AJS, Hong DZ, Pisupati A, Ong YT, Yeo JYH, Chong EJX, Koh YZ, Wang M, Tan R, Koh KK, Ting JJQ, Lam BKY, Chiam M, Lee ASI, Chin AMC, Fong W, Wijaya L, Tan LHS, Krishna LKR. Portfolio use in postgraduate medical education: a systematic scoping review. Postgrad Med J. 2023;99(1174):913-927'
  doi: 10.1093/postmj/qgac007
  pmid: '36961214'
  pmcid: null
  url: https://doi.org/10.1093/postmj/qgac007
  source_license: 出版社サイトで確認。登録時に実際の表示で確認すること
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 既存カード ME-022（Driessen 2007）の卒前中心の知見を、卒後教育の2023年レビューで補う
uncertainty: 対象文献は2000年から2019年までの公表物で、レビュー自体の公表は2023年。動画補強用に2026-12-15作成した仮番号カードで、レポジトリ登録は未実施。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-15'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### ME-135（ME_022／同上）

```yaml
id: ME-135
domain: ME
subdomain: アセスメント
assertion:
  plain_statement_ja: コンピテンシー基盤型医学教育でポートフォリオとメンター制度を統合した2025年の実践報告では、成功の条件として、参加者への研修と支援、導入時期の適切さ、ポートフォリオ内容とメンター面談の進め方の標準化、利用者の使いやすさ、無理のない日程、省察の要素を重視することが挙げられた。内容の標準化、メンターに要する時間の最適化、評価中心の教育の枠組みの中でポートフォリオの価値を保つことが課題とされた。
  condition:
    region: 国際
    対象: 教育者
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9108
  source: 'Shadan M, Shalaby RH, Ziganshina A, Ahmed S. Integrating portfolio and mentorship in competency-based medical education: a Middle East experience. BMC Med Educ. 2025;25(1):36'
  doi: 10.1186/s12909-024-06553-1
  pmid: '39780167'
  pmcid: PMC11715465
  url: https://doi.org/10.1186/s12909-024-06553-1
  source_license: CC BY（BMC Medical Education）。登録時に実際の表示で確認すること
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 既存カード ME-022 のメンター支援という成功要因を、2025年の統合実践で補う
uncertainty: 単一施設の実践報告と文献検討に基づく。動画補強用に2026-12-15作成した仮番号カードで、レポジトリ登録は未実施。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-15'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### ME-136（ME_022／同上）

```yaml
id: ME-136
domain: ME
subdomain: アセスメント
assertion:
  plain_statement_ja: 日本の全国規模の電子ポートフォリオEPOC2は約800の臨床研修病院で使われている。2020年4月から2022年3月に研修した7,671人の初期研修医を対象とした縦断研究（2025年）では、評価項目ごとに成長の軌跡が6つの群に分かれ、項目の内容によって伸び方が異なることが示された。全国で統一した指標により、臨床教育の成果を国全体で分析できることが利点とされた。
  condition:
    region: 日本
    対象: 初期研修医・教育者
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9109
  source: 'Nawa N, Okada E, Akaishi Y, Kashimada A, Okada H, Okuhara T, Kiuchi T, Takahashi M, Ohde S, Fukui T, Tanaka Y, Yamawaki M. Analysis of the growth trajectories of junior residents in Japan: a longitudinal cohort study using data from a nationwide e-portfolio system (EPOC2). BMJ Open. 2025;15(1):e087625'
  doi: 10.1136/bmjopen-2024-087625
  pmid: '39819923'
  pmcid: PMC11751934
  url: https://doi.org/10.1136/bmjopen-2024-087625
  source_license: CC BY（BMJ Open）。登録時に実際の表示で確認すること
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 電子ポートフォリオの国内での大規模運用の現在値を補う
uncertainty: 自己評価と指導医評価に基づく形成的評価の軌跡であり、ポートフォリオ自体の効果を検証した研究ではない。動画補強用に2026-12-15作成した仮番号カードで、レポジトリ登録は未実施。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-15'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### ME-137（ME_022／同上）

```yaml
id: ME-137
domain: ME
subdomain: アセスメント
assertion:
  plain_statement_ja: 生成AIの時代に省察的記述が総括的評価として妥当かを検討した2026年のスコーピングレビューでは、18件の公表物が対象となった。無料の生成AIチャットボットでも高い学術水準の省察文を作成でき、人にもソフトウェアにも検出が難しいことが示された。一方で、生成AIは足場かけや対話相手として省察の過程を支え、評価の再設計にも使える可能性が挙げられた。著者らは、非同期の省察的記述は生成AIの存在下では総括的評価として脆弱だと結論づけた。
  condition:
    region: 国際
    対象: 教育者
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9110
  source: Furzer E, Newton PM. Is reflective writing a valid summative assessment in the era of GenAI? A scoping review. Med Teach. 2026;48(11):1992-2005
  doi: 10.1080/0142159X.2026.2658172
  pmid: '42130240'
  pmcid: null
  url: https://doi.org/10.1080/0142159X.2026.2658172
  source_license: 出版社サイトで確認。登録時に実際の表示で確認すること
  legal_basis: B
  source_class: RESTRICTED
  corroboration: ポートフォリオの省察要素に対する生成AI時代の妥当性の論点を補う
uncertainty: 省察的記述全般のレビューであり、ポートフォリオ評価そのものの検証ではない。動画補強用に2026-12-15作成した仮番号カードで、レポジトリ登録は未実施。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-15'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### EB-030（EB_005 NNT／レビュー待ち（未公開、キュー記録））

```yaml
id: EB-030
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
  source: Wald NJ, Morris JK. Two under-recognized limitations of number needed to treat. Int J Epidemiol. 2020;49(2):359-360
  doi: 10.1093/ije/dyz267
  pmid: null
  pmcid: null
  url: https://doi.org/10.1093/ije/dyz267
  source_license: © The Author(s) 2020; all rights reserved. Published by Oxford University Press（原典の表示、CC表示なし）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: NNTの定義と信頼区間の扱いは既存カード EB-016（Cook & Sackett 1995、裏づけ Altman 1998）で担われており、本カードは期間依存の具体例と「発症を遅らせる利益を数え落とす」限界を補う
uncertainty: 全文は原典（Oxford Academic、2020年1月21日オンライン公開）で確認した。数値例（1年で20、5年で4、相対リスク減少はいずれも50%）は出典の仮定例であり、実在の治療の実測値ではない。代替指標として出典が提案する「生涯で何らかの利益を受ける人の割合」と「その人たちの平均の、イベントなしで得られる生存年数」は、生命表解析による推定を前提とする提案であり、標準的な報告様式として確立したものではないため、主張文では提案として書いていない。PMIDは作成時点で確認できなかったため null とし、登録時に再照合すること。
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

### EB-031（EB_005／同上）

```yaml
id: EB-031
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
  source_license: 未確認（Elsevier、CC表示を確認できず。登録時に実際の表示で確認すること）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 信頼区間が無限大を挟む形になることは既存カード EB-016（Altman 1998 の裏づけ）でも扱われており、本カードはそれを意思決定の場面での使用中止提案として位置づけ直す2025年の議論を補う
uncertainty: 全文は購読制で届かなかったため、主張は抄録（PubMed収載）で確認できる範囲に限った。「1000人あたり何件」という表し方は絶対リスク差の一般的な提示形式であり、出典抄録の文言そのものではない。著者らはGRADEの関係者を含むが、本論文はGRADE Working Groupの公式ガイダンスではなく、著者らの提案（proposal）である。ライセンス表示は未確認のため RESTRICTED とし、登録時に原典の表示で確認すること。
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

### EB-032（EB_006 事前確率と尤度比／公開済み 2026-12-12 https://youtube.com/shorts/LKZ4TRvOUgA）

```yaml
id: EB-032
domain: EB
subdomain: EBMの基礎
assertion:
  plain_statement_ja: 医療者は、病気の確率を検査前も検査後も系統的に過大評価する傾向がある。米国の外来診療に携わる医療者553人（研修医290人、指導医202人、ナースプラクティショナー・医師助手61人）が、肺炎・心臓虚血・乳がん検診・尿路感染症の4つの場面で確率を見積もった調査では、事前確率は4場面すべてで過大評価されていた。陽性結果の後の確率も大きく過大評価されており、たとえばマンモグラフィ陽性後の乳がんの確率は中央値50%と見積もられたが、根拠に基づく範囲は3〜9%だった。運動負荷試験陽性後の心臓虚血は70%（根拠の範囲2〜11%）、尿培養陽性後の尿路感染症は80%（同0〜8.3%）と見積もられていた。陰性結果の後の確率も過大評価されていた。著者らは、こうした広範な過大評価が過剰診断と過剰利用につながっている可能性を指摘している。つまり、事前確率と尤度比の枠組みを知っているだけでは不十分で、確率の見積もり自体がずれることを前提に、数値で確かめる習慣が要る。
  condition:
    region: 国際
    対象: 医療者
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9003
  source: Morgan DJ, Pineles L, Owczarzak J, Magder L, Scherer L, Brown JP, Pfeiffer C, Terndrup C, Leykum L, Feldstein D, Foy A, Stevens D, Koch C, Masnick M, Weisenberg S, Korenstein D. Accuracy of Practitioner Estimates of Probability of Diagnosis Before and After Testing. JAMA Intern Med. 2021;181(6):747-755
  doi: 10.1001/jamainternmed.2021.0269
  pmid: '33818595'
  pmcid: PMC8022260
  url: https://doi.org/10.1001/jamainternmed.2021.0269
  source_license: 未確認（PMC収載あり。登録時に実際の表示で確認すること）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 事前確率と尤度比の枠組みそのものは既存カード EB-017（McGee 2002）で担われており、本カードはその確率見積もりが実地では系統的に過大評価されるという2021年の実証を補う
uncertainty: 書誌と数値はPubMed収載の抄録で確認した（全文はPMC8022260）。調査は2018〜2019年に米国の8州の外来診療施設で行われた仮想場面への回答であり、実際の診療での見積もりを直接測ったものではない。「根拠に基づく範囲」は専門家パネルが文献レビューで定めた正解範囲である。過大評価が過剰診断・過剰利用につながるという部分は著者らの考察（likely contribute）であり、因果を実証したものではない。ライセンス表示は未確認のため RESTRICTED とし、登録時に原典の表示で確認すること。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-12'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### EB-033（EB_006／同上）

```yaml
id: EB-033
domain: EB
subdomain: EBMの基礎
assertion:
  plain_statement_ja: 関節液の白血球数やバイオマーカーのように連続量で出る検査結果は、「陽性か陰性か」の二分で扱うと情報が落ちる。カットオフをいくつか置いてそれぞれで陽性・陰性の尤度比を報告するやり方も、境界のすぐ上と極端な高値を同じ「陽性」として扱ってしまう。代わりに、結果の範囲を複数の区間に分け、区間ごとに尤度比を与える（区間尤度比、interval likelihood ratio）方が、事前確率から事後確率への更新をより正確にできる。たとえば関節液白血球数なら、0〜25,000、25,000超〜50,000、50,000超〜100,000、100,000超といった区間ごとに尤度比を示す形である。これは臨床の常識的な読み方（値が極端なほど意味が強い）とも一致する。つまり「陽性の意味」は、事前確率だけでなく、結果がどの程度の値かによっても変わる。
  condition:
    region: 国際
    対象: 医療者
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9004
  source: 'Kohn MA. Key concepts in clinical epidemiology: reporting on the accuracy of continuous tests. J Clin Epidemiol. 2022;141:157-160'
  doi: 10.1016/j.jclinepi.2021.07.012
  pmid: '34298090'
  pmcid: null
  url: https://doi.org/10.1016/j.jclinepi.2021.07.012
  source_license: Copyright © 2021 Elsevier Inc. All rights reserved（PubMed収載の表示、CC表示なし）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 尤度比の定義と事前確率への掛け算は既存カード EB-017（McGee 2002）で担われており、本カードは連続量の結果を二分せず区間ごとの尤度比で扱うという2022年の方法論の整理を補う
uncertainty: 書誌（著者・誌名・2022年・141巻・157-160頁・DOI・PMID 34298090）はPubMed収載情報と誌の目次・引用情報で照合した。主張は抄録で確認できる範囲に限った（全文は購読制）。区間尤度比の考え方自体は以前からあるもので、本論文はそれを連続検査の報告様式として整理・提案したKey Concepts記事であり、新しい実証研究ではない。関節液白血球数の区間例は出典の例示である。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-12'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### EB-034（EB_007 生存曲線の読み方／公開済み 2026-12-14 https://youtube.com/shorts/gACzosipL24）

```yaml
id: EB-034
domain: EB
subdomain: EBMの基礎
assertion:
  plain_statement_ja: カプラン・マイヤー曲線の表示改善として、関係者1174人の調査で最も支持されたのは、曲線の下に時点ごとの at risk数・打ち切り数・イベント数を示す拡張表と、各曲線の周りの信頼区間の組み合わせだった。著者らは、曲線を作る・載せる側はまずこの2つの組み合わせを検討すべきだと結論している。
  condition:
    region: 国際
    対象: 医療者・研究者
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9005
  source: 'Morris TP, Jarvis CI, Cragg W, Phillips PPJ, Choodari-Oskooei B, Sydes MR. Proposals on Kaplan-Meier plots in medical research and a survey of stakeholder views: KMunicate. BMJ Open. 2019;9:e030215'
  doi: 10.1136/bmjopen-2019-030215
  pmid: '31575572'
  pmcid: PMC6773317
  url: https://doi.org/10.1136/bmjopen-2019-030215
  source_license: CC BY（BMJ Open、登録時に実際の表示で確認すること）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: at risk数併記と不確かさ表示の要点自体は既存カード EB-018（Rich et al. 2010）で担われており、本カードは2019年の具体的な表示形式（拡張表＋信頼区間）の提案を補う
uncertainty: これは関係者調査に基づく提案であり、ガイドライン上の義務ではない。動画では「ほしいところです」程度の言い方にとどめる。動画補強用に2026-12-13作成した仮番号カードで、レポジトリ登録は未実施。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-13'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### EB-035（EB_007／同上）

```yaml
id: EB-035
domain: EB
subdomain: EBMの基礎
assertion:
  plain_statement_ja: 制限付き平均生存時間（RMST）は、あらかじめ決めた時点までの生存曲線下の面積で、その期間内の平均生存時間として解釈でき、群間差は延びた／失われた時間の絶対量として読める。曲線が交差したり効果が遅れて開いたりして、ハザード比が全期間一定という比例ハザード仮定が成り立たない場合、ハザード比1つでは効果をまとめにくく、RMSTの差が併せて推奨される。RMSTは時点の選び方で結果が変わるため、臨床的に意味のある期間を事前に決める必要がある。
  condition:
    region: 国際
    対象: 医療者・研究者
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9006
  source: 'Han K, Jung I. Restricted Mean Survival Time for Survival Analysis: A Quick Guide for Clinical Researchers. Korean Journal of Radiology. 2022;23(5):495-499'
  doi: 10.3348/kjr.2022.0061
  pmid: null
  pmcid: PMC9081686
  url: https://doi.org/10.3348/kjr.2022.0061
  source_license: 未確認（登録時に実際の表示で確認すること）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: Liao JJZ, Liu GF, Wu W-C. Dynamic RMST curves for survival analysis in clinical trials. BMC Medical Research Methodology. 2020;20:218（DOI 10.1186/s12874-020-01098-5、PMID 32854619）でも、免疫療法試験では効果の遅れや曲線の交差で比例ハザード仮定が破れやすく、RMSTが推奨されてきたと述べられている
uncertainty: PMIDは作成時点で未確認のため null とした（PMCID PMC9081686 で全文確認）。主張は全文で確認できる範囲に限った。動画補強用に2026-12-13作成した仮番号カードで、レポジトリ登録は未実施。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-13'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```

### EB-036（EB_007／同上）

```yaml
id: EB-036
domain: EB
subdomain: EBMの基礎
assertion:
  plain_statement_ja: 治療開始後に起きる治療中止や代替薬・救済薬の使用（中間事象）をどう扱うかで、推定したい治療効果の定義そのものが変わり、唯一の真の効果は存在しない。扱い方には、中止後もそのまま追跡する治療方針（treatment policy）など複数の戦略があり、臨床的な問いに合わせて選ぶ。したがって生存曲線を読むときは、中止の扱い方が明記されているかを確認することが大切である。
  condition:
    region: 国際
    対象: 医療者・研究者
  differential: null
  common_misconception: null
provenance:
  source_ref: SRC-9007
  source: Keene ON, Lynggaard H, Englert S, Lanius V, Wright D. Why estimands are needed to define treatment effects in clinical trials. BMC Medicine. 2023;21:276
  doi: 10.1186/s12916-023-02969-6
  pmid: null
  pmcid: PMC10375689
  url: https://doi.org/10.1186/s12916-023-02969-6
  source_license: CC BY（BMC Medicine、登録時に実際の表示で確認すること）
  legal_basis: B
  source_class: RESTRICTED
  corroboration: 背景の指針は ICH E9(R1) estimand に関する補遺（2019年最終版）で、本論文内で引用・解説されている。打ち切りの基本説明は既存カード EB-018 で担われており、本カードは中止の扱いが問いの定義の問題であるという観点を補う
uncertainty: PMIDは作成時点で未確認のため null とした（PMCID PMC10375689 で全文確認）。動画補強用に2026-12-13作成した仮番号カードで、レポジトリ登録は未実施。
curriculum:
  kokushi: null
  core_curriculum: null
publication_info:
  created: '2026-12-13'
  verifier: null
  verified_at: null
  status: draft
  superseded_by: null
```
