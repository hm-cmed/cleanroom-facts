# 補強カード納品文書（ME_034・EB_032、2026-12-28）

夕方枠で作成した ME_034「医学生の燃え尽きはどれくらい？ バーンアウトの頻度」と EB_032「ハザード比は『確率の比』ではない？ ハザード比の読み方」の最新文献補強で新規作成した補強カード2枚の納品文書です。いずれも仮番号・仮出典で、レポジトリ登録は未実施です。本人経由で Claude へ渡し、ダブルチェック→受け入れ検査→登録が済むまで未了として追跡してください。

- ME-212（仮）／SRC-9497（仮）：Di Vincenzo et al. Medicina. 2024。ライセンスは誌の公表形式（MDPI・CC BY 4.0）からの暫定判定で、登録時に実表示の確認が必要です。ME_034 はレビュー待ち（未公開）。
- EB-063（仮）／SRC-9498（仮）：Latour et al. Pharmacoepidemiol Drug Saf. 2024。著者原稿が PMC 収載、出版社版に CC 表示なしのため RESTRICTED 暫定。登録時に実表示の確認が必要です。EB_032 はレビュー待ち（未公開）。
- **番号の重なり**：仮出典 SRC-9497・SRC-9498 は、同日（2026-12-28）の IPF_001 v2 補強カード納品文書でも IL-063・IL-064 の仮出典として使われています。登録時にどちらか一方を振り直してください。

## ME-212

```yaml
- id: ME-212
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医学生の燃え尽きを扱った2024年の系統的レビュー（Di Vincenzoら）では、妥当性が確認された尺度を用い頻度を示した研究64件が集められた。各研究の対象は51人から2,682人で、報告された燃え尽きの頻度は5.6%から88%まで幅があった。予測に関わる要因として、医学教育をやめたいという考え、つらい出来事、支えの不足、不満、意欲の低さが挙げられた。
    condition:
      region: 国際
      対象: 医学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9497
    source: Di Vincenzo M, Arsenio E, Della Rocca B, Rosa A, Tretola L, Toricco R, Boiano A, Catapano
      P, Cavaliere S, Volpicelli A, Sampogna G, Fiorillo A. Is There a Burnout Epidemic among Medical
      Students? Results from a Systematic Review. Medicina (Kaunas). 2024;60(4):575
    doi: 10.3390/medicina60040575
    pmid: '38674221'
    pmcid: PMC11052230
    url: https://doi.org/10.3390/medicina60040575
    source_license: CC BY 4.0（Medicina誌はMDPIのオープンアクセス誌でCC BY 4.0で公表。実表示の最終確認は登録時）
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: 本カードは仮番号ME-212・仮出典SRC-9497で、レポジトリ登録は未実施（2026-12-28作成、ME_034の最新情報補強）。数値（研究64件、対象51人から2,682人、頻度5.6%から88%）はPubMed収載の抄録で確認した。このレビューは頻度を1つの値に統合しておらず、研究間の幅の大きさを示すものとして使う。ライセンスは誌の公表形式からの暫定判定で、登録時に実表示を確認する。主張文は事実を自分の言葉で書き直した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-28'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-28'
    by: muse
    change: 新規作成（ME_034の最新情報補強、仮番号）
```

## EB-063

```yaml
- id: EB-063
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: ハザード比と他の効果指標を比べた2024年の応用論文（Latourら）では、大腸がんの臨床試験2件のデータを用い、無増悪生存についてハザード比は0.82（95%信頼区間0.71〜0.93）であったのに対し、累積の発生割合の比（リスク比）は0.99（95%信頼区間0.96〜1.02）で、2つの指標は異なる結論を示した。比例ハザードからのずれも大きく、治療でハザードが下がったのは最初の約1.75年で、その後は上がっていた。著者らは、複数の効果指標で効果を示す価値を指摘している。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9498
    source: 'Latour CD, Su IH, Delgado M, Pate V, Poole C, Edwards JK, Stürmer T, Lund JL, Jonsson Funk
      M. Hazard Ratios and Alternative Effect Measures: An Applied Illustration. Pharmacoepidemiol Drug
      Saf. 2024;33(9):e5885'
    doi: 10.1002/pds.5885
    pmid: '39212064'
    pmcid: PMC12955805
    url: https://doi.org/10.1002/pds.5885
    source_license: 著者原稿がPMCに収載（出版社版はWiley、CC表示なし。実表示の最終確認は登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 本カードは仮番号EB-063・仮出典SRC-9498で、レポジトリ登録は未実施（2026-12-28作成、EB_032の最新情報補強）。数値（ハザード比0.82と95%信頼区間0.71〜0.93、リスク比0.99と95%信頼区間0.96〜1.02、約1.75年）はPMC収載の全文で確認した。対象は転移性大腸がんの試験2件の応用例であり、薬剤の効果そのものを一般化するものではない。ライセンスは暫定で、登録時に実表示を確認する。主張文は事実を自分の言葉で書き直した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-28'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-28'
    by: muse
    change: 新規作成（EB_032の最新情報補強、仮番号）
```

## 追記（2026-12-28、ME_034 v2 の対策補強で追加）

本人の指示で ME_034 を v2 に作り直し、具体的なバーンアウト対策の場面を追加したことに伴い、新規の補強カード3枚を追加します。いずれも仮番号・仮出典で、レポジトリ登録は未実施です。ME_034 v2 はレビュー待ち（未公開）です。医師への対策のうち West ら2016年の統合については、既存の登録カード ME-019（SRC-5123）を再利用し、新規作成はしていません。

- ME-213（仮）／SRC-9499（仮）：Panagioti et al. JAMA Intern Med. 2017。医師の対照研究の統合で、組織向け介入の方が個人向け介入より効果が大きい傾向。ライセンスは購読誌でCC表示なしのため RESTRICTED 暫定。登録時に実表示の確認が必要です。
- ME-214（仮）／SRC-9500（仮）：Wasson et al. JAMA. 2016。医学生の学習環境への介入（成績の合否化、心の健康のプログラム、心と体のスキル訓練など）28件。ライセンスは購読誌でCC表示なし（PMCに著者稿収載）のため RESTRICTED 暫定。登録時に実表示の確認が必要です。
- ME-215（仮）／SRC-9501（仮）：Bennett-Weston et al. BMJ Open. 2024。医学生の幸福感への介入についての系統的レビューの概観（13件）。ライセンスは CC BY-NC 4.0 を PMC の実表示で確認済み（source_class は既存カードの前例に合わせ RESTRICTED）。


## ME-213

```yaml
- id: ME-213
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医師の燃え尽きへの介入を、対照を置いた研究で評価したメタ解析（Panagiotiら、2017年）では、研究19件の20の比較（医師1,550人）が統合され、介入した群では燃え尽きの程度が対照より下がっていた（標準化平均差 −0.29、95%信頼区間 −0.42〜−0.16。情緒的消耗感の尺度では約3点の差に相当）。種類別に分けると、組織に向けた介入（勤務の組み替えや仕事量の調整、チームや指導体制を話し合う場づくりなど）の方が、個人に向けた介入（マインドフルネスに基づくストレス低減、教育、運動など）より効果が大きかった（標準化平均差は組織向け −0.45、個人向け −0.18）。燃え尽きは個人だけの問題ではなく、組織全体の問題として扱う見方を支える結果である。
    condition:
      region: 国際
      対象: 医師
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9499
    source: 'Panagioti M, Panagopoulou E, Bower P, Lewith G, Kontopantelis E, Chew-Graham C, Dawson
      S, van Marwijk H, Geraghty K, Esmail A. Controlled Interventions to Reduce Burnout in Physicians:
      A Systematic Review and Meta-analysis. JAMA Intern Med. 2017;177(2):195-205'
    doi: 10.1001/jamainternmed.2016.7674
    pmid: '27918798'
    pmcid: null
    url: https://doi.org/10.1001/jamainternmed.2016.7674
    source_license: © American Medical Association（JAMA Internal Medicine、CC表示なし。実表示の最終確認は登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 本カードは仮番号ME-213・仮出典SRC-9499で、レポジトリ登録は未実施（2026-12-28作成、ME_034 v2の対策補強）。数値（研究19件・20比較、医師1,550人、標準化平均差 −0.29とその信頼区間、組織向け −0.45、個人向け −0.18）はPubMed収載の抄録で確認した。効果の大きさは全体として小さく、組織向け介入の研究自体は多くなかった。対象は医師であり医学生は含まれない。ライセンスは暫定で、登録時に実表示を確認する。主張文は事実を自分の言葉で書き直した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-28'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-28'
    by: muse
    change: 新規作成（ME_034 v2の対策補強、仮番号）
```

## ME-214

```yaml
- id: ME-214
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医学生の気持ちの健康を高めるための学習環境への介入を集めた系統的レビュー（Wassonら、2016年）では、米国の医学部で行われた研究28件（参加者は少なくとも8,224人）が対象となった。扱われた取り組みは、成績評価を段階制から合否制に変えること（3件）、心の健康を支えるプログラム（4件）、心と体のスキルを学ぶ訓練（7件）、カリキュラムの組み立ての変更（3件）、いくつもの要素を組み合わせた改革（5件）、健康づくりのプログラム（4件）、助言や指導教員（メンター）の仕組み（3件）などである。一部の取り組みでは気持ちの健康が良くなったことが報告されたが、裏づけは限られており、集まった研究全体の質は低いとされた。
    condition:
      region: 米国
      対象: 医学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9500
    source: 'Wasson LT, Cusmano A, Meli L, Louh I, Falzon L, Hampsey M, Young G, Shaffer J, Davidson
      KW. Association Between Learning Environment Interventions and Medical Student Well-being:
      A Systematic Review. JAMA. 2016;316(21):2237-2252'
    doi: 10.1001/jama.2016.17573
    pmid: '27923091'
    pmcid: PMC5240821
    url: https://doi.org/10.1001/jama.2016.17573
    source_license: © American Medical Association（JAMA、CC表示なし。PMCには著者稿が収載。実表示の最終確認は登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 本カードは仮番号ME-214・仮出典SRC-9500で、レポジトリ登録は未実施（2026-12-28作成、ME_034 v2の対策補強）。数値（研究28件、参加者8,224人以上、取り組みの種類別の件数）はPMC収載の著者稿で確認した。対象は米国の医学部の学生で、測られたのは気持ちの健康（well-being）全般であり、燃え尽きだけを取り出した結果ではない。この論文には2019年に訂正が出ている。ライセンスは暫定で、登録時に実表示を確認する。主張文は事実を自分の言葉で書き直した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-28'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-28'
    by: muse
    change: 新規作成（ME_034 v2の対策補強、仮番号）
```

## ME-215

```yaml
- id: ME-215
  domain: ME
  subdomain: 横断
  assertion:
    plain_statement_ja: 医学生の幸福感を高める介入を扱った系統的レビューを、さらに集めて概観した研究（Bennett-Westonら、2024年）では、レビュー13件（重なりを除いた研究94件、学生17,616人）が対象となった。個人レベルの介入であるマインドフルネスと心の健康のプログラム、およびカリキュラムレベルの介入である成績評価の合否化は、学生の幸福感を良くしうると結論づけられた。一方で、多くの介入には効果を確かめるだけの根拠がそろっておらず、レビューの質の評価でも13件中11件が非常に低い、2件が低いとされ、結論は割り引いて受け取る必要がある。
    condition:
      region: 国際
      対象: 医学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9501
    source: 'Bennett-Weston A, Keshtkar L, Jones M, Sanders C, Lewis C, Nockels K, Solomon J, Howick
      J. Interventions to promote medical student well-being: an overview of systematic reviews.
      BMJ Open. 2024;14(5):e082910'
    doi: 10.1136/bmjopen-2023-082910
    pmid: '38724055'
    pmcid: PMC11086405
    url: https://doi.org/10.1136/bmjopen-2023-082910
    source_license: CC BY-NC 4.0（BMJ Open、PMCの実表示で確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 本カードは仮番号ME-215・仮出典SRC-9501で、レポジトリ登録は未実施（2026-12-28作成、ME_034 v2の対策補強）。数値（レビュー13件、研究94件、学生17,616人、質の評価が非常に低い11件・低い2件）はPMC収載の全文の抄録で確認した。対象は幸福感（well-being）全般であり、燃え尽きだけの評価ではない。ライセンスはCC BY-NC 4.0をPMCの実表示で確認済み。主張文は事実を自分の言葉で書き直した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-28'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-28'
    by: muse
    change: 新規作成（ME_034 v2の対策補強、仮番号）
```
