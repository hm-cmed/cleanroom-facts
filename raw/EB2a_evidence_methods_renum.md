# 根拠に基づく医療・研究方法（EB）第2陣：EB-015〜027（カード14件）

第1陣（EB-001〜013）に続く第2陣として、EBM_VIDEO_QUEUE.md の候補テーマ全28本のうち第1陣で扱わなかった残り16テーマに対応する14枚を作成した。決定事項の適用は次のとおり。

- 内訳：分野A（EBMの基礎）EB-015〜018の5枚（動画テーマ EB_004〜008）、分野B（レビュー論文の作成）EB-020〜021の3枚（EB_013〜015）、分野C（診療ガイドラインの作成）EB-023〜025の4枚（EB_020〜023）、分野D（患者市民参画）EB-027・027の2枚（EB_026・EB_028）。
- **新規カードを作らなかったテーマが2つある。** EB_016「AIでスクリーニングしてよい条件は？」は、既存カード EB-013（主出典 Laignelot et al. 2026）で充足すると判断した。EB-013 は LLM を「検証と人間の監視のもとで使う補助」と位置づけ、二重スクリーニングの置き換えにはならないこと、採用すべき文献の約8%を取りこぼしうること、モデル世代で性能が大きく違うこと、出力の再現性が保証されないことを既に含んでおり、テーマの核（使ってよい条件と、検証なき自動化の落とし穴）を過不足なくカバーしているためである（詳細は §3-1）。EB_027「参画の報告には様式がある？ GRIPP2チェックリスト」は、既存カード EB-011 で充足すると判断した。EB-011 の assertion が GRIPP2 の報告区分（目的・方法・影響や変化・振り返り）と「どう変わったかまで書く」という要点を既に含み、同じ主題の動画 EB_024 も EB-011 のみで公開済みのためである。EB-011 に無いのは項目数などの数値のみで、必要なら動画の監修時に現行版で再確認する扱いとする（詳細は §3-2）。
- **番号の振り直しを行った。** パートファイル（分野別に作成）ではカード番号・SRC 番号とも暫定番号を使っていたため、本ファイルの組み立て時に最終番号へ機械的に振り直した。カードは EB-015〜027 の14枚・欠番なしにそろえ、新規出典は SRC-5518〜5536 の19件を連番とした。パート側の下書き番号は本ファイルには残していない。
- 新規出典は、割り当て前に出典マスター（最新版 sources.yaml）と DOI・PMID で照合し、いずれも未登録であることを確認した。既存出典の再利用は SRC-5500（Cochrane Handbook、EB-015 の裏づけ・EB-020 の主出典・EB-021 の裏づけ）と SRC-5510（GRADE Handbook、EB-027 の裏づけ）の2件で、番号は変更していない。
- カリキュラム欄（kokushi・core_curriculum）は第1陣と同じく全件 null とし、`condition.対象` には研究者・医療者・ガイドライン作成者などを書いた。
- ライセンスは原典の実際の表示で1件ずつ確かめた。CC BY 4.0 の明記があるもの（STARD 2015・PRISMA-P・Zhang 2017）のみ OPEN とし、CC BY-NC-ND（CONSORT Harms 2022・GRADE-ADOLOPMENT）は第1陣の基準にそろえて RESTRICTED とした。PROSPERO 公式サイトと NIHR 支払いガイダンスはライセンス表示を確認できず UNKNOWN とした（§4）。
- キューの出典候補にあった Users' Guides to the Medical Literature（JAMA 連載・書籍）は、連載論文の全文を確認できなかったため本陣では出典に使わず、全文が読める一次の方法論文に置き換えた。書籍の現行版は第3版（2015年）であることを確認した（§4）。
- 定義文・結論文の翻訳転載、チェックリスト・原則の項目文の転写はしていない。項目数と概念名のみを書いた。数値は一次資料の本文（全文）で確かめたものだけを書いた。

## 1. 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-5500 | Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, Welch VA, eds. Cochrane Handbook for Systematic Reviews of Interventions. Cochrane（オンライン版、training.cochrane.org/handbook）。既存登録は version 6.5（2024）。本ファイルで使う章：Chapter 10（Deeks JJ, Higgins JPT, Altman DG, McKenzie JE, Veroniki AA, Simmonds M. Analysing data and undertaking meta-analyses）、Chapter 13（Page MJ, Higgins JPT, Sterne JAC. Assessing risk of bias due to missing evidence in a meta-analysis） | なし | なし | © The Cochrane Collaboration（章ごとに CC 表示がないことを確認） | B | RESTRICTED | EB-020（主出典、Ch.10）, EB-015（裏づけ）, EB-021（裏づけ、Ch.13） |
| SRC-5510 | Schünemann H, Brożek J, Guyatt G, Oxman A, eds. GRADE Handbook. GRADE Working Group（オンライン版、gdt.gradepro.org/app/handbook） | なし | なし | GRADE Working Group（オンライン版、版は更新年月で特定。CC表示なし） | B | RESTRICTED | EB-027（裏づけ） |
| SRC-5518 | Gardner MJ, Altman DG. Confidence intervals rather than P values: estimation rather than hypothesis testing. Br Med J (Clin Res Ed). 1986;292(6522):746-750 | 10.1136/bmj.292.6522.746 | 3082422 | © British Medical Journal（PMC1339793 の copyright 表示、CC表示なし） | B | RESTRICTED | EB-015 |
| SRC-5519 | Cook RJ, Sackett DL. The number needed to treat: a clinically useful measure of treatment effect. BMJ. 1995;310(6977):452-454 | 10.1136/bmj.310.6977.452 | 7873954 | © BMJ Publishing Group（PMC2548824 の copyright 表示、CC表示なし） | B | RESTRICTED | EB-016 |
| SRC-5520 | Altman DG. Confidence intervals for the number needed to treat. BMJ. 1998;317(7168):1309-1312 | 10.1136/bmj.317.7168.1309 | 9804726 | © 1998 British Medical Journal（PMC1114210 の copyright 表示） | B | RESTRICTED | EB-016（裏づけ） |
| SRC-5521 | McGee S. Simplifying likelihood ratios. Journal of General Internal Medicine. 2002;17(8):647-650 | 10.1046/j.1525-1497.2002.10750.x | 12213147 | © 2002 Society of General Internal Medicine（PMC1495095 の copyright 表示、CC表示なし） | B | RESTRICTED | EB-017 |
| SRC-5522 | Bossuyt PM, Reitsma JB, Bruns DE, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. BMJ. 2015;351:h5527 | 10.1136/bmj.h5527 | 26511519 | CC BY 4.0（BMJ 論文ページの CC BY Open access 表示） | B | OPEN | EB-017（裏づけ） |
| SRC-5523 | Rich JT, Neely JG, Paniello RC, Voelker CCJ, Nussenbaum B, Wang EW. A practical guide to understanding Kaplan-Meier curves. Otolaryngology–Head and Neck Surgery. 2010;143(3):331-336 | 10.1016/j.otohns.2010.05.007 | 20723767 | © 2010 American Academy of Otolaryngology–Head and Neck Surgery Foundation（PMC3932959 は著者原稿、CC表示なし） | B | RESTRICTED | EB-018 |
| SRC-5524 | Pocock SJ, Clayton TC, Altman DG. Survival plots of time-to-event outcomes in clinical trials: good practice and pitfalls. The Lancet. 2002;359(9318):1686-1689 | 10.1016/S0140-6736(02)08594-X | 12020548 | © 2002 Elsevier（Lancet、CC表示なし） | B | RESTRICTED | EB-018（裏づけ） |
| SRC-5525 | Junqueira DR, Zorzela L, Golder S, et al. CONSORT Harms 2022 statement, explanation, and elaboration: updated guideline for the reporting of harms in randomized trials. Journal of Clinical Epidemiology. 2023;158:149-165 | 10.1016/j.jclinepi.2023.04.005 | 37100738 | CC BY-NC-ND 4.0（© 2023 The Authors. Published by Elsevier Inc.、論文の表示） | B | RESTRICTED | EB-019 |
| SRC-5526 | Sterne JAC, Sutton AJ, Ioannidis JPA, et al. Recommendations for examining and interpreting funnel plot asymmetry in meta-analyses of randomised controlled trials. BMJ. 2011;343:d4002 | 10.1136/bmj.d4002 | 21784880 | CC表示なし（BMJ。PMC 未収載。Crossref の license は TDM のみ） | B | RESTRICTED | EB-021 |
| SRC-5527 | Moher D, Shamseer L, Clarke M, Ghersi D, Liberati A, Petticrew M, Shekelle P, Stewart LA; PRISMA-P Group. Preferred reporting items for systematic review and meta-analysis protocols (PRISMA-P) 2015 statement. Systematic Reviews. 2015;4:1 | 10.1186/2046-4053-4-1 | 25554246 | CC BY 4.0（PMC4320440 の license 表示：Creative Commons Attribution License 4.0） | B | OPEN | EB-022 |
| SRC-5528 | Centre for Reviews and Dissemination, University of York. PROSPERO: International prospective register of systematic reviews（公式サイト、crd.york.ac.uk/prospero） | なし | なし | 確認できていないため UNKNOWN とし、RESTRICTED と同じ扱い（公式ページの本文・ライセンス表示を本作成時に取得できなかった） | B | UNKNOWN | EB-022（裏づけ） |
| SRC-5529 | AGREE Next Steps Consortium. The AGREE II Instrument: User Manual and 23-item Instrument. AGREE Research Trust; 2009（2017年12月更新版、agreetrust.org で公開） | なし | なし | © AGREE Enterprise（2017年12月更新版。教育目的・品質保証プログラム・ガイドラインの批判的評価のための使用と複製は認められるが、商業目的・製品マーケティングには使用できない。CC表示なし） | B | RESTRICTED | EB-023 |
| SRC-5530 | Schünemann HJ, Al-Ansary LA, Forland F, et al; Board of Trustees of the Guidelines International Network. Guidelines International Network: Principles for Disclosure of Interests and Management of Conflicts in Guidelines. Annals of Internal Medicine. 2015;163(7):548-553 | 10.7326/M14-1885 | 26436619 | © American College of Physicians（CC表示なし） | B | RESTRICTED | EB-024 |
| SRC-5531 | Akl EA, Meerpohl JJ, Elliott J, Kahale LA, Schünemann HJ; Living Systematic Review Network. Living systematic reviews: 4. Living guideline recommendations. Journal of Clinical Epidemiology. 2017;91:47-53 | 10.1016/j.jclinepi.2017.08.009 | 28911999 | © 2017 Elsevier Inc.（出版社サイトで Free article として全文が読めるが、CC表示なし。同シリーズ第1論文の PDF 脚注で確認） | B | RESTRICTED | EB-025 |
| SRC-5532 | Elliott JH, Synnot A, Turner T, Simmonds M, Akl EA, McDonald S, Salanti G, Meerpohl J, MacLehose H, Hilton J, Tovey D, Shemilt I, Thomas J; Living Systematic Review Network. Living systematic review: 1. Introduction—the why, what, when, and how. Journal of Clinical Epidemiology. 2017;91:23-30 | 10.1016/j.jclinepi.2017.08.010 | 28912002 | © 2017 Elsevier Inc.（PDF脚注に All rights reserved とあり、CC表示なし） | B | RESTRICTED | EB-025（裏づけ） |
| SRC-5533 | Schünemann HJ, Wiercioch W, Brozek J, Etxeandia-Ikobaltzeta I, Mustafa RA, Manja V, Brignardello-Petersen R, Neumann I, Falavigna M, Alhazzani W, Santesso N, Zhang Y, Meerpohl JJ, Morgan RL, Rochwerg B, Darzi A, Rojas MX, Carrasco-Labra A, Adi Y, AlRayees Z, Riva J, Bollig C, Moore A, Yepes-Nuñez JJ, Cuello C, Waziry R, Akl EA. GRADE Evidence to Decision (EtD) frameworks for adoption, adaptation, and de novo development of trustworthy recommendations: GRADE-ADOLOPMENT. Journal of Clinical Epidemiology. 2017;81:101-110 | 10.1016/j.jclinepi.2016.09.009 | 27713072 | CC BY-NC-ND（論文内に「© 2016 The Author(s). Published by Elsevier Inc. This is an open access article under the CC BY-NC-ND license」と表示） | B | RESTRICTED | EB-026 |
| SRC-5534 | Zhang Y, Alonso-Coello P, Brożek J, et al. Using patient values and preferences to inform the importance of health outcomes in practice guideline development following the GRADE approach. Health and Quality of Life Outcomes. 2017;15:52 | 10.1186/s12955-017-0621-0 | 28460638 | CC BY 4.0（論文自体に「© The Author(s). 2017 Open Access This article is distributed under the terms of the Creative Commons Attribution 4.0 International License」と表示、PMC5412036 の license 表示と一致） | B | OPEN | EB-027 |
| SRC-5535 | Guidelines International Network (G-I-N). The G-I-N PUBLIC Toolkit: Patient and Public Involvement in Guidelines. G-I-N; 2021（統合版PDF、g-i-n.net） | なし | なし | © GIN 2021（各章に「© GIN [2021]. All rights reserved」と表示、CC表示なし） | B | RESTRICTED | EB-027（裏づけ） |
| SRC-5536 | National Institute for Health and Care Research (NIHR). Payment guidance for researchers and professionals. NIHR; 2021（文書番号 27392、nihr.ac.uk。現行版は2024年12月更新、支払い率は2025年12月に改定） | なし | なし | 文書・ページにライセンス表示なし（確認できていないため UNKNOWN とし、RESTRICTED と同じ扱い） | B | UNKNOWN | EB-028 |

## 2. 事実カード（YAML）

```yaml
- id: EB-015
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: 信頼区間は、点推定ひとつではなく、標本データと両立する値の範囲を示すものである。区間の幅がそのまま推定の精確さを表し、幅が広い区間は情報が少なく、狭い区間は精確な推定であることを意味する。幅は標準誤差によって決まり、標準誤差はデータのばらつき（標準偏差）と標本サイズの両方に左右される。p値が有意かどうかだけでは、効果の大きさも精確さも分からない。差の信頼区間を見れば、効果がないという値（差がゼロ）を含むかどうかや、臨床的に意味のある大きさの効果を含むかどうかを読み取れる。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5518
    source: 'Gardner MJ, Altman DG. Confidence intervals rather than P values: estimation rather than hypothesis testing. Br Med J (Clin Res Ed). 1986;292(6522):746-750'
    doi: 10.1136/bmj.292.6522.746
    pmid: '3082422'
    pmcid: PMC1339793
    url: https://doi.org/10.1136/bmj.292.6522.746
    source_license: © British Medical Journal（PMC1339793 の copyright 表示、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: Cochrane Handbook（SRC-5500、結果の解釈に関する章）も、結果の解釈では信頼区間を用いることを標準的な扱いとしている
  uncertainty: '主出典は1986年の論文で、誌名は当時の Br Med J (Clin Res Ed) とした。全文は PMC1339793 で確認した。「95%信頼区間には真値が95%の確率で含まれる」という読み方の是非など、解釈の細部は本論文の範囲を超えるため本カードでは扱っていない。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-016
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: NNT（治療必要数）は、絶対リスク減少（対照群と治療群のイベント割合の差）の逆数であり、追加で1件の利益が得られるまでに治療が必要と推定される患者数を示す、群レベルの平均的な指標である。「NNTが20」は、20人のうち1人だけに効いて19人には効かないという個人の内訳を示すものではない。治療しなくてもイベントを避けられた人や、治療してもイベントが起きる人が混ざったうえで、群と群の差として平均1件分の差が生じる、という意味である。NNTはもとのリスク（ベースラインリスク）に依存し、相対リスク減少が同じでも、もとのリスクが低い集団では絶対差が小さくなってNNTは大きくなる。また、その試験の追跡期間における差から計算されるため、期間の違う試験のNNTはそのまま比べられない。信頼区間にも注意が要り、絶対リスク減少の区間がゼロを含む場合、NNTの区間は無限大を挟んで利益側と害側（NNH）に分かれる特殊な形になる。
    condition:
      region: 国際
      対象: 医療者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5519
    source: 'Cook RJ, Sackett DL. The number needed to treat: a clinically useful measure of treatment effect. BMJ. 1995;310(6977):452-454'
    doi: 10.1136/bmj.310.6977.452
    pmid: '7873954'
    pmcid: PMC2548824
    url: https://doi.org/10.1136/bmj.310.6977.452
    source_license: © BMJ Publishing Group（PMC2548824 の copyright 表示、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: 'NNTの定義（絶対リスク差の逆数であること、追加で1人が利益を得るために必要な治療人数の推定値であること）と、信頼区間が無限大を挟む形になることは Altman DG. Confidence intervals for the number needed to treat. BMJ. 1998（SRC-5520、全文）で裏づけられる'
  uncertainty: '主出典の PMC 版（PMC2548824）は本文がスキャン画像形式のため、本カードの主張は抄録で確認できる範囲と、裏づけ出典（SRC-5520）の全文で確認した範囲に限った。NNTのもとになった指標は Laupacis ら（1988年）が提案したものだが、その論文は全文を確認できなかったため出典には含めていない。追跡期間への依存は、絶対リスク減少が試験の追跡期間内の差であることからの帰結として書いた。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-017
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: 検査の結果が示す意味は、感度や特異度だけでは決まらず、検査前にその病気がありそうだと見積もる確率（事前確率）と組み合わせて決まる。尤度比は、ある検査結果が、病気のある人では病気のない人に比べてどれくらい起きやすいかを示す比である。事前確率をオッズに換算し、尤度比を掛けて、再び確率に戻すことで、検査後の確率（事後確率）が得られる。尤度比が1より大きければ病気の方向へ、0から1の間であれば病気でない方向へ確率は動き、1では確率は変わらない。そのため、感度の高い検査で陽性でも、事前確率が低ければ事後確率は依然として低いことがある。目安として、尤度比2、5、10では事後確率はおおよそ15、30、45ポイント上がり、その逆数である0.5、0.2、0.1では同程度下がる（事前確率が10%から90%の範囲での近似）。
    condition:
      region: 国際
      対象: 医療者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5521
    source: 'McGee S. Simplifying likelihood ratios. Journal of General Internal Medicine. 2002;17(8):647-650'
    doi: 10.1046/j.1525-1497.2002.10750.x
    pmid: '12213147'
    pmcid: PMC1495095
    url: https://doi.org/10.1046/j.1525-1497.2002.10750.x
    source_license: © 2002 Society of General Internal Medicine（PMC1495095 の copyright 表示、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: '診断精度研究の報告指針 STARD 2015（Bossuyt PM et al. BMJ. 2015、SRC-5522、CC BY 4.0）は30項目からなり、精度の推定値とその精確さ（95%信頼区間など）を報告対象に含めている'
  uncertainty: '目安の数値（尤度比2・5・10で約15・30・45ポイントの変化）は主出典の本文と表で確認した近似で、事前確率が10%未満または90%を超える場合は当てはまらないと主出典自身が述べている。キューの出典候補にあった Users Guides の診断の章（JAMA 1994年の連載）は全文を確認できなかったため出典に含めず、全文が読める McGee 2002 を主出典とした。STARD 2015 は報告の指針であり、尤度比の解釈法そのものを定めたものではない。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-018
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: 生存曲線（カプラン・マイヤー曲線）は、各時点でまだイベントが起きていない人の割合の推定を、時間の経過に沿って示したものである。予後は、生存期間の中央値のような一点の要約だけで表されるものではなく、時間とともに変わるリスクの推移として曲線全体で読むもので、群の比較も曲線全体で行う。観察の途中で打ち切られた人（イベント前に追跡が終わった人）は、その時点までの情報だけが使われ、曲線の上では目印で示される。追跡が進むほど残っている人数（at risk）は減るため、曲線の右端の推定ほど不確かになる。曲線の下に各時点の at risk 数を併記すること、十分な割合の人が追跡された期間の範囲で曲線を読むこと、標準誤差や信頼区間など不確かさの表示があるかを確認することが、読み方の要点である。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5523
    source: 'Rich JT, Neely JG, Paniello RC, Voelker CCJ, Nussenbaum B, Wang EW. A practical guide to understanding Kaplan-Meier curves. Otolaryngology–Head and Neck Surgery. 2010;143(3):331-336'
    doi: 10.1016/j.otohns.2010.05.007
    pmid: '20723767'
    pmcid: PMC3932959
    url: https://doi.org/10.1016/j.otohns.2010.05.007
    source_license: © 2010 American Academy of Otolaryngology–Head and Neck Surgery Foundation（PMC3932959 は著者原稿、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: '生存曲線の表示と解釈の注意点（at risk 数の併記、曲線を延ばす範囲、不確かさの表示、曲線の形の解釈への慎重さ）は Pocock SJ, Clayton TC, Altman DG. Survival plots of time-to-event outcomes in clinical trials: good practice and pitfalls. The Lancet. 2002（SRC-5524）でも裏づけられる'
  uncertainty: '主出典の PMC 版は著者原稿（最終編集版は Otolaryngology–Head and Neck Surgery 誌掲載版）で、全文を確認した。裏づけの Pocock 2002 は Lancet の購読制のため、全文のうち要約と本文の抜粋範囲で主張を確認し、数値は使っていない。キューの出典候補にあった Users Guides の予後の章（JAMA 1994年の連載）は全文を確認できなかったため出典に含めていない。中央値が曲線の50%の水準で読み取る要約であることは主出典の説明に基づく。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-019
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: 介入の害は、利益と対比して評価される、好ましくない結果の総体である。害の頻度は、どう集めたかによって姿が変わる。全員に標準化された方法で系統的に集めた害と、参加者からの自発的な報告など非系統的に集めた害では、拾える範囲も頻度も異なる。症例定義、集める方法と時期、介入との関係の判断（帰属）の方法、集める強さが試験ごとに違えば、報告された頻度の単純な比較はできない。そもそも試験は害の評価に限界があり、介入と追跡の期間が短いこと、併存疾患のある人などを除いた限られた対象であること、まれなイベントには検出力が不足すること、が理由として挙げられる。また、観察されなかった害は、起きなかったことを示すために0件として報告することが求められる。報告がないことと、害が起きなかったことは同じではない。害の報告の指針である CONSORT Harms 2022 は2004年版を置き換えるもので、本体のチェックリストの13項目を害の報告のために修正し、3項目を追加した統合版として示されている。
    condition:
      region: 国際
      対象: 研究者・医療者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5525
    source: 'Junqueira DR, Zorzela L, Golder S, et al. CONSORT Harms 2022 statement, explanation, and elaboration: updated guideline for the reporting of harms in randomized trials. Journal of Clinical Epidemiology. 2023;158:149-165'
    doi: 10.1016/j.jclinepi.2023.04.005
    pmid: '37100738'
    pmcid: null
    url: https://doi.org/10.1016/j.jclinepi.2023.04.005
    source_license: CC BY-NC-ND 4.0（© 2023 The Authors. Published by Elsevier Inc.、論文の表示）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 'CONSORT Harms 2022 は BMJ 版（BMJ. 2023;381:e073725、PMID 37094878）と Journal of Clinical Epidemiology 版が同時掲載された。本カードでは、ライセンス表示（CC BY-NC-ND 4.0）を論文の表示文で確認できた JCE 版を主出典として登録し、主張は BMJ 版の全文（出版社ページ）でも照合した。BMJ 版のライセンス表示はページの抽出範囲では確認できなかった。チェックリストの項目文そのものは転記しておらず、「0件の報告」は統合チェックリストの項目番号（17c）の趣旨として書いた。キューの出典候補にあった Cochrane Handbook の有害作用の章は、本陣では章の現行版を確認できなかったため裏づけに使っていない。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-020
  domain: EB
  subdomain: レビュー論文の作成
  assertion:
    plain_statement_ja: フォレストプロットは、各研究の効果推定値と信頼区間（横線）を並べ、統合した推定値を下部のひし形で示す図である。四角の大きさはメタ解析での重みを表す。読むときは、ひし形（統合値）だけではなく、個々の研究の効果の向きと大きさ、信頼区間どうしの重なりの程度を見る。研究間の結果のばらつき（異質性）の評価にはカイ二乗検定とI²が使われる。I²は、効果推定値のばらつきのうち偶然ではなく異質性によるものの割合を示す指標で、おおまかな目安として、0〜40%は重要でない可能性、30〜60%は中等度、50〜90%はかなりの異質性、75〜100%は大きな異質性とされる（目安の範囲は重なり合う）。ただしI²の解釈は効果の大きさと向き、異質性の証拠の強さにも依存し、目安だけで判断することは勧められない。カイ二乗検定は研究数が少ないと検出力が低く、有意でなくても異質性がないことにはならない。ランダム効果モデルの統合値は「効果の分布の平均」であり、研究間のばらつきの広がりは予測区間で表せる。効果の向きが研究によって逆になるような場合は、平均値を引用すること自体が誤解を招くことがあり、まずデータの誤りを確認し、原因を探る（サブグループ解析やメタ回帰は事前に決めた場合に限る）ことが先になる。
    condition:
      region: 国際
      対象: 研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5500
    source: 'Deeks JJ, Higgins JPT, Altman DG, McKenzie JE, Veroniki AA, Simmonds M. Chapter 10: Analysing data and undertaking meta-analyses. In: Cochrane Handbook for Systematic Reviews of Interventions. Cochrane（オンライン版）'
    doi: null
    pmid: null
    pmcid: null
    url: https://training.cochrane.org/handbook/current/chapter-10
    source_license: © The Cochrane Collaboration（章ごとに CC 表示がないことを確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '主出典はオンライン版 Handbook の Chapter 10 で、2026-12-09 に参照した。参照時点で章の表記は version 6.5.1（最終更新2026年11月）となっていたが、出典マスターの SRC-5500 は version 6.5（2024）として登録されている。版表記の更新は取り込み側の確認事項として引き継ぐ。I²の目安帯は章の本文（10.10.2）の記述に基づく概数で、範囲どうしが重なること、閾値による診断は避けるべきことが同じ章に明記されている。予測区間は効果が正規分布に従うという仮定に強く依存し、研究数が少ない場合は問題が大きいことも同じ章に書かれている。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-021
  domain: EB
  subdomain: レビュー論文の作成
  assertion:
    plain_statement_ja: ファンネルプロットは、各研究の効果推定値を、その研究の精確さ（標準誤差を逆向きにした軸など）に対して並べた散布図である。バイアスも異質性もなければ、点は統合値の周りに対称な逆漏斗の形に散らばる。非対称が見られても、それは出版バイアス（非報告バイアス）の証拠とは限らない。ファンネルプロットは本来、小さい研究と大きい研究で効果が系統的に違う現象（小規模研究効果）を描く汎用の道具で、非対称の原因には、結果によって研究や結果の一部が報告されないことのほか、小さい研究ほど方法上の限界が大きく効果が膨らむこと、対象者の違いなどによる本当の異質性、オッズ比のように効果の指標とその標準誤差が数学的に結びつくことによる見かけの非対称、偶然、がある。非対称の検定（Eggerの検定など）は検出力が低く、目安として、採用研究が10件未満のメタ解析では使うべきでないとされる。研究の標準誤差がどれも似ている場合も検定は使わない。等高線を加えたファンネルプロット（contour-enhanced funnel plot）は、欠けている研究が統計的に有意でない領域にあるかを見ることで、非報告バイアスによる非対称かどうかを切り分ける助けになる。逆に、対称に見えても検出力の低さゆえにバイアスを否定はできない。
    condition:
      region: 国際
      対象: 研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5526
    source: 'Sterne JAC, Sutton AJ, Ioannidis JPA, Terrin N, Jones DR, Lau J, et al. Recommendations for examining and interpreting funnel plot asymmetry in meta-analyses of randomised controlled trials. BMJ. 2011;343:d4002'
    doi: 10.1136/bmj.d4002
    pmid: '21784880'
    pmcid: null
    url: https://doi.org/10.1136/bmj.d4002
    source_license: CC表示なし（BMJ。PMC 未収載。Crossref の license は TDM のみ）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: Cochrane Handbook Chapter 13（Page MJ, Higgins JPT, Sterne JAC. Assessing risk of bias due to missing evidence in a meta-analysis、SRC-5500）も同じ枠組みを示している。非対称は非報告バイアスの診断にはならず、検定は10件以上の場合に限る目安と、等高線付きプロットによる解釈の補助が再掲されている
  uncertainty: '主出典の対象はランダム化試験のメタ解析である。非対称の原因の分類（報告バイアス、研究内のバイアス、本当の異質性、見かけの非対称、偶然）と検定の推奨（10件未満では使わない、検定法は事前に決める、標準誤差が似ている場合は使わない）は論文の Box 1・Box 2 と本文で確認した。アウトカムの型ごとに推奨される検定法が違う（連続量では Egger、二値のオッズ比では Harbord や Peters など）という細部は本カードでは扱っていない。書誌の巻は PubMed の表記（BMJ 2011;343:d4002）に従った（公開コピー側に 342 と出るものがある）。目視によるファンネルプロットの判定は主観的になりやすいことも Handbook Ch.13 に書かれている。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-022
  domain: EB
  subdomain: レビュー論文の作成
  assertion:
    plain_statement_ja: システマティックレビューのプロトコルは、レビューの根拠、適格基準、方法、アウトカム、解析の計画を、レビューを始める前に文書に固定したものである。計画を事前に残すことで、完成したレビューが計画からどう変わったか（方法の変更やアウトカムの選択的な報告）を、後から検証できるようになる。PROSPEROは、健康関連アウトカムを持つシステマティックレビューのプロトコルを事前に登録する国際的な登録簿で、英国ヨーク大学の Centre for Reviews and Dissemination が運営し、2011年2月に始まった。登録の目的は、計画した方法・アウトカム・解析を恒常的な記録として残し、完了後に計画と実施を比べて変更の影響を判断できるようにすることと、計画されていないレビューの重複を減らすことにある。プロトコルの書き方については PRISMA-P 2015 があり、プロトコルに含めるべき項目を17項目のチェックリストとして示している。事前登録は実施の質を保証する仕組みではなく、計画を固定して変更を検証可能にするための仕組みである。
    condition:
      region: 国際
      対象: 研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5527
    source: 'Moher D, Shamseer L, Clarke M, Ghersi D, Liberati A, Petticrew M, Shekelle P, Stewart LA; PRISMA-P Group. Preferred reporting items for systematic review and meta-analysis protocols (PRISMA-P) 2015 statement. Systematic Reviews. 2015;4:1'
    doi: 10.1186/2046-4053-4-1
    pmid: '25554246'
    pmcid: PMC4320440
    url: https://doi.org/10.1186/2046-4053-4-1
    source_license: CC BY 4.0（PMC4320440 の license 表示：Creative Commons Attribution License 4.0）
    legal_basis: B
    source_class: OPEN
    corroboration: PROSPERO の設立経緯と目的（2011年2月開始、CRD が運営、計画と実施の比較によって変更の影響を判断できるようにすること、重複の回避）は、主出典の Table 1 と本文にも記載されており、登録簿そのものは PROSPERO 公式サイト（SRC-5528）で受け付けられている
  uncertainty: 'PROSPERO の登録項目数（必須22項目・任意18項目）は、主出典（2015年）の時点の記述であり、現在の登録フォームの項目数とは異なりうるため主張文には入れていない。PRISMA-P には同時公表の BMJ 版（Shamseer L et al. BMJ. 2015;349:g7647）もあるが、本カードは CC BY 4.0 で全文が読める Systematic Reviews 版を主出典とした。PRISMA-P のチェックリストは方法の適切さを評価する道具ではないことが論文に明記されている。「事前登録は質の保証ではない」は、登録簿の目的として論文に書かれた範囲（計画の記録と比較可能性）からの整理である。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-023
  domain: EB
  subdomain: 診療ガイドラインの作成
  assertion:
    plain_statement_ja: AGREE IIは、診療ガイドラインがどのように作られたかという方法論的な厳密さと透明性を評価するための道具で、6つの領域に整理された23項目と、その後に置かれた全体評価2項目からなる。6領域は、対象と目的（3項目）、利害関係者の関与（3項目）、作成の厳密さ（8項目）、提示の明確さ（3項目）、適用可能性（4項目）、編集の独立性（2項目）である。各項目は1点（全く同意しない）から7点（強く同意する）の7段階で評価し、領域ごとに、評価者全員の点数の合計をその領域で取りうる最高点に対する割合（パーセント）に換算した領域スコアを出す。6領域のスコアは互いに独立したもので、1つの合計点にまとめることはしない。全体評価では、ガイドライン全体の質の評定と、そのガイドラインの使用を推奨するかどうかを答える。評価は少なくとも2人、できれば4人の評価者で行うことが勧められている。なお、評価の対象は推奨内容の臨床的な正しさそのものではなく、作成と報告の過程である。また、質が高いとみなすスコアの線引き（閾値）は道具の側では定められておらず、使う側が文脈に応じて評価の前に決めるものとされている。
    condition:
      region: 国際
      対象: 診療ガイドライン作成者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5529
    source: 'AGREE Next Steps Consortium. The AGREE II Instrument: User Manual and 23-item Instrument. AGREE Research Trust; 2009（2017年12月更新版）'
    doi: null
    pmid: null
    pmcid: null
    url: https://www.agreetrust.org/wp-content/uploads/2017/12/AGREE-II-Users-Manual-and-23-item-Instrument-2009-Update-2017.pdf
    source_license: © AGREE Enterprise（2017年12月更新版。教育目的・品質保証プログラム・ガイドラインの批判的評価のための使用と複製は認められるが、商業目的・製品マーケティングには使用できない。CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '版の経緯は、2009年公表、2013年9月更新、2017年12月更新で、2017年12月更新は主に序文と手引き部分の改訂であり、評価道具自体の内容は2009年から変更されておらず、全ての版が有効であると手引きに明記されている。2026-12-09 に公式サイト（agreetrust.org）で配布されているのはこの2017年12月更新版であり、これを現行版として参照した。道具の原著論文は Brouwers MC et al. AGREE II: advancing guideline development, reporting and evaluation in health care. CMAJ. 2010;182(18):E839-E842（DOI: 10.1503/cmaj.090449）で、手引きが引用先として示している。項目文そのものは転記していない（領域ごとの項目数は手引きの公表値）。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-024
  domain: EB
  subdomain: 診療ガイドラインの作成
  assertion:
    plain_statement_ja: ガイドライン作成における利益相反（COI）は、申告すれば済むものではなく、管理まで含めて扱う対象である。ガイドライン作成者の国際ネットワークである Guidelines International Network（GIN）の理事会は2015年、利害の開示とCOIの管理について、合意に基づく9つの原則を示した。その骨格は、直接の金銭的COIや関連する間接的COIのあるメンバーを入れないよう最大限努力すること、COIの定義と管理は職種や利害関係者の立場を問わずパネルを構成する前に全メンバーに適用すること、標準化された様式で開示すること、金額を含めて利用者がアクセスしやすい形で公開すること、会議のたびに、また定期的に申告を更新すること、座長は直接の金銭的COIや関連する間接的COIを持たないこと（避けられない場合は、COIのない共同座長がパネルを主導すること）、関連するCOIのある専門家は議論への参加は認めても意見のバランスを取ること、推奨の向きと強さを決めるメンバーは直接の金銭的COIを持たないこと、COIに関するルールの策定と実施は監督委員会が担うこと、である。ここでいうCOIには、ガイドラインの主題に直接関係する金銭的関係だけでなく、学術的な出世、診療による収入、社会的な立場、特定の見解への愛着といった知的COIを含む間接的なものも含まれる。COIを完全になくすことはできない場面もあるため、原則の眼目は排除そのものではなく、公平で賢明で透明な管理にある。
    condition:
      region: 国際
      対象: 診療ガイドライン作成者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5530
    source: 'Schünemann HJ, Al-Ansary LA, Forland F, et al; Board of Trustees of the Guidelines International Network. Guidelines International Network: Principles for Disclosure of Interests and Management of Conflicts in Guidelines. Annals of Internal Medicine. 2015;163(7):548-553'
    doi: 10.7326/M14-1885
    pmid: '26436619'
    pmcid: null
    url: https://doi.org/10.7326/M14-1885
    source_license: © American College of Physicians（CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 原則は、細部の実施方法が法域や組織で異なりうることを前提に、標準（standards）ではなく原則（principles）として提示されたものである、と論文は述べている。9原則の文そのものは転記せず、概念の要約のみを書いた（原則の数は論文の公表値）。本文は出版社のページで全文を確認した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-025
  domain: EB
  subdomain: 診療ガイドラインの作成
  assertion:
    plain_statement_ja: 'Living guideline（リビングガイドライン）は、新しい関連エビデンスが利用可能になったら、その都度、個別の推奨を更新できるようにガイドライン作成の過程を最適化したものである。更新の単位はガイドライン全体ではなく個々の推奨であり、推奨ごとに更新の時期が異なりうる。土台には、標準的な過程で作られた質の高い既存のガイドラインがあり、その基盤として、文献を継続的に監視して新しいエビデンスを取り込み続ける living systematic review が欠かせない。すべての推奨を living にするのではなく、利用者にとって優先度が高いこと、新しいエビデンスによって既存の推奨が変わる合理的な見込みがあること（確実性が低く条件付きになっている推奨など）、関連する研究が進行中で living の期間内に結果が公表される見込みがあること、を目安に、living に移す推奨を優先づけする。これらの目安が当てはまらなくなれば、その推奨は通常の更新過程に戻すことができる。運用には、エビデンスプロファイルや Evidence to Decision 表を更新し続ける仕組み（living summary tables）、短い通知で招集に応じられるパネル（living guideline panel）、迅速な査読の仕組みが必要で、living systematic review のチームとガイドラインのチームの緊密な連携が前提になる。推奨を変えるかどうかの線引き（閾値）の設定は課題であり、頻繁な更新に伴う繰り返しメタ解析では、偽陽性の結果によって推奨の向きや強さが不適切に変わる危険への注意も必要とされる。'
    condition:
      region: 国際
      対象: 診療ガイドライン作成者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5531
    source: 'Akl EA, Meerpohl JJ, Elliott J, Kahale LA, Schünemann HJ; Living Systematic Review Network. Living systematic reviews: 4. Living guideline recommendations. Journal of Clinical Epidemiology. 2017;91:47-53'
    doi: 10.1016/j.jclinepi.2017.08.009
    pmid: '28911999'
    pmcid: null
    url: https://doi.org/10.1016/j.jclinepi.2017.08.009
    source_license: © 2017 Elsevier Inc.（出版社サイトで Free article として全文が読めるが、CC表示なし。同シリーズ第1論文の PDF 脚注で確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: '土台となる living systematic review の定義（継続的な文献監視により新しいエビデンスを取り込み続けるレビュー）と優先づけの考え方は、同シリーズ第1論文 Elliott JH et al. Living systematic review: 1. Introduction—the why, what, when, and how. J Clin Epidemiol. 2017（SRC-5532）で裏づけられる。主出典の優先づけの目安は、この第1論文の living systematic review の優先づけに倣ったものと主出典の本文に明記されている'
  uncertainty: '主出典は Living Systematic Review Network の方法論文シリーズ（全4論文）の第4論文。本文の確認は、著者受理原稿（UCL Discovery 経由で公開されているもの）の全文で行い、定義・優先づけの目安・運用要素が公表版の抄録と一致することを確認した。出版社サイトでは Free article として全文が読める。2022年以降の Methods for living guidelines シリーズなど、後続の方法論の展開は本カードでは扱っていない。特定のガイドライン（個別の living guideline の実践）には触れていない。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-026
  domain: EB
  subdomain: 診療ガイドラインの作成
  assertion:
    plain_statement_ja: 既存の推奨を自分たちの文脈で使うときの方法は、大きく3つに分かれる。元の推奨を変更せずそのまま使う採用（adoption）、自国の文脈に合わせて修正して取り入れる適応（adaptation）、新しい推奨を作る新規作成（de novo development）である。採用は、信頼できる既存の推奨を変更せずに使い、対象集団・介入・比較とエビデンスの確実性の評価は元のままになる。最も速く費用もかからない方法だが、使える推奨は既存のものの範囲に限られる。適応は、関連する臨床疑問を特定し、既存のガイドラインを探して批判的に評価したうえで、推奨を受け入れるか修正するかを決める方法で、推奨が信頼できるか、最新か、受け入れ可能か、適用可能か、文化的・組織的な文脈の中で実行可能かを検討する。適応した推奨では、対象集団や介入、確実性の評価が元の推奨と変わることがある。新規作成は、新しい疑問を立て、既存のエビデンス統合も使いながら、元のガイドラインにはない推奨を作る方法である。GRADE-ADOLOPMENT は、この3つを組み合わせ、判断の内訳を GRADE の Evidence to Decision（EtD）の枠組みで表に残しながら進める方法で、サウジアラビアの国のガイドライン事業（22のガイドライン）で実際に使って検証された。どの方法を選ぶかは、金銭面とそれ以外の資源、信頼性、取り入れられやすさ（uptake）の最大化、重複作業の回避といった観点で決める。
    condition:
      region: 国際
      対象: 診療ガイドライン作成者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5533
    source: 'Schünemann HJ, Wiercioch W, Brozek J, et al. GRADE Evidence to Decision (EtD) frameworks for adoption, adaptation, and de novo development of trustworthy recommendations: GRADE-ADOLOPMENT. Journal of Clinical Epidemiology. 2017;81:101-110'
    doi: 10.1016/j.jclinepi.2016.09.009
    pmid: '27713072'
    pmcid: null
    url: https://doi.org/10.1016/j.jclinepi.2016.09.009
    source_license: CC BY-NC-ND（論文内に「© 2016 The Author(s). Published by Elsevier Inc. This is an open access article under the CC BY-NC-ND license」と表示）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '検証の規模（22のガイドラインで適用し、EtD を2波で作成したこと）は主出典の本文で確認した。ADAPTE など先行する適応の枠組みとの関係の詳細は、主出典が言及する範囲を超えるため本カードでは扱っていない。EtD の判断項目そのものは EB-010（第1陣）の範囲である。地域適応の対象は国レベルの文脈に限らず、地域や組織の文脈でもありうるが、主出典の検証事例は国の事業である。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-027
  domain: EB
  subdomain: 患者市民参画
  assertion:
    plain_statement_ja: GRADEでは、価値観と選好とは、人々が健康アウトカムに置く相対的な重要性のことであり、ガイドラインの推奨を決める際の判断材料の一つとして扱われる。パネルはアウトカムの重要性を評価し、価値観と選好に基づくアウトカムの相対的な重要性を使って、選択肢ごとの望ましい結果と望ましくない結果のバランスを量る。価値観と選好を取り込む方法として、関連する研究の系統的レビュー、パネルの構成員からの聞き取り、患者代表への相談が用いられる。EtDの枠組みでは、主要なアウトカムを人々がどれくらい重視するかの不確かさやばらつきが判断項目になっており、価値観と選好に重要なばらつきがあることは、推奨が条件付きになる方向に働く要素である。患者・市民がガイドライン作成グループの構成員として意思決定に加わることは、参画の方法の一つとして位置づけられている。
    condition:
      region: 国際
      対象: 診療ガイドライン作成者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5534
    source: 'Zhang Y, Alonso-Coello P, Brożek J, et al. Using patient values and preferences to inform the importance of health outcomes in practice guideline development following the GRADE approach. Health and Quality of Life Outcomes. 2017;15:52'
    doi: 10.1186/s12955-017-0621-0
    pmid: '28460638'
    pmcid: PMC5412036
    url: https://doi.org/10.1186/s12955-017-0621-0
    source_license: CC BY 4.0（論文自体の license 表示）
    legal_basis: B
    source_class: OPEN
    corroboration: 'GRADE Handbook（SRC-5510、オンライン版）でも価値観と選好は推奨の判断要素として示され、EtD の判断項目にも「価値観」が含まれる（EB-010、SRC-5512）。また G-I-N PUBLIC Toolkit（SRC-5535）では、患者・市民から情報を集める「相談」、ガイドライン作成グループの構成員として意思決定に加わる「参加」、患者・市民へ情報を伝える「情報提供」の3つが参画の戦略として示されている'
  uncertainty: '患者・市民が加われば推奨が実際に変わるかどうかは、ガイドラインや状況によって異なり、出典が一律の効果として示しているわけではない。本カードは、価値観と選好が推奨判断の仕組みの中でどう扱われるかを示したものである。GRADE Handbook はオンライン版で内容が更新されるため、主出典は版の固定された論文（Zhang 2017）とし、Handbook は裏づけにとどめた（第1陣 EB-008・EB-009 と同じ扱い）。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
- id: EB-028
  domain: EB
  subdomain: 患者市民参画
  assertion:
    plain_statement_ja: 英国の NIHR（国立保健医療研究所）のガイダンスでは、患者市民参画への支払いと費用は、参画の進め方の一部として計画に組み込むものとされている。参画を始める前に、支払い・費用・謝意の示し方についての方針を定め、何が提供され、どう支払われるかを、分かりやすい言葉で最初に参画者へ示す。予算には、参画者への支払いのほか、交通費、保育や介護にかかる費用、通訳や翻訳の費用、参画を調整する担当者の費用まで含めて見積もる。支払いは参画者の時間・技能・経験への謝意として位置づけられ、参画によって参画者が経済的に不利にならないよう、給付や税への影響にも配慮する。費用は可能な限り前払いとし、精算は速やかに行うとされる。
    condition:
      region: 国際
      対象: 研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5536
    source: 'National Institute for Health and Care Research (NIHR). Payment guidance for researchers and professionals. NIHR; 2021（文書番号 27392、現行版は2024年12月更新）'
    doi: null
    pmid: null
    pmcid: null
    url: https://www.nihr.ac.uk/documents/payment-guidance-for-researchers-and-professionals/27392
    source_license: 文書・ページにライセンス表示なし（確認できていないため UNKNOWN とし、RESTRICTED と同じ扱い）
    legal_basis: B
    source_class: UNKNOWN
    corroboration: null
  uncertainty: '本カードの内容は英国の NIHR の制度文脈に基づくもので、日本の制度や金額の目安を示すものではない。ガイダンスには活動の区分ごとの支払い率が示されているが、金額は英国の制度に固有のため本カードには記載していない（支払い率は2025年12月に改定された）。本ガイダンスは SRC-5514（Briefing notes for researchers、文書番号 27371）とは別の文書である。ライセンスは文書・ページのどちらにも表示を確認できなかったため UNKNOWN とした（第1陣 SRC-5514 と同じ扱い）。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-09'
    verifier: null
    verified_at: null
    status: draft
```

## 3. 新規カードを作らなかったテーマの判断

### 3-1. EB_016「AIでスクリーニングしてよい条件は？ 検証なき自動化の落とし穴」→ 既存カード EB-013 で充足

**判断：新規カードは作らない。EB_016 の動画は EB-013 を根拠カードとして作成できる。**

1. **テーマの核（使ってよい条件）は EB-013 の主張文に既にある。** EB-013（主出典 Laignelot et al. J Clin Epidemiol. 2026、SRC-5516）は、LLM を「人間のレビュアーのうち1人の代わりにはなりうるが、検証と人間の監視のもとで使う補助」として位置づけ、「二重スクリーニングをそのまま置き換える段階にはない」と明記している。これは「AIでスクリーニングしてよい条件は？」への直接の答えになっている。
2. **「検証なき自動化の落とし穴」も EB-013 が具体的に押さえている。** 人間が採用とした文献を LLM も採用とする割合（陽性一致率）の中央値は 0.92 で、裏を返せば採用すべき文献の約8%を取りこぼしうること、モデルの世代で性能が大きく違うこと（陰性一致率の中央値が旧世代 0.58 に対し新世代 0.91）、同じ指示でも出力の再現性が保証されないこと、が主張文に書かれている。さらに uncertainty には「人との一致は正解との一致ではない」ことが明記されており、検証なしに一致率だけを見る落とし穴までカバーしている。
3. **数値は全文で確認済みで、動画での使用実績もある。** EB-013 は EB_011 v2〜v4（AIスクリーニング入り、公開済み）の根拠として既に使われている。新規カードを作ると、性能数値も結論も EB-013 とほぼ重複する。
4. **PRISMA-trAIce の公開状況（2026-12-09 に確認）。** Holst D らによる PRISMA-trAIce チェックリストは JMIR AI に 2025年12月10日付で公表されている（JMIR AI. 2025;4:e80247、DOI 10.2196/80247、PMID 41370833、14項目）。ただし著者自身が「foundational proposal（基礎的な提案）」と位置づけ、科学コミュニティによる合意形成はこれからという段階であり、PRISMA グループ公式の拡張指針ではない。また、その内容は AI 利用の「報告」の透明性の規範であって、本テーマの主軸である「使う条件・検証」とは論点がずれる。報告の透明性を独立テーマにする場合は、将来 PRISMA-trAIce を主出典に別途カードを作る余地はあるが、今回の EB_016 テーマには不要と判断した。

### 3-2. EB_027「参画の報告には様式がある？ GRIPP2チェックリスト」→ 既存カード EB-011 で充足

**判断：新規カードは作らない。既存カード EB-011 で足りる。**

1. EB_027 の切り口は「目的・方法・影響・反省を書く欄があり、『やりました』だけでは報告にならない」というものである。EB-011 の assertion は、GRIPP2 の存在、長い版と短い版があること、報告の区分（参画の目的、参画の方法、参画が研究に与えた影響や変化、うまくいかなかった点を含む振り返り）、そして「参画したかどうかだけでなく、参画によって研究の進め方や判断がどう変わったかまで書くことが報告の対象に含まれている」ことまでを既に含んでおり、この切り口の内容を過不足なくカバーしている。
2. 実際に、同じ GRIPP2 を主題とする動画 EB_024（「参画は『やりました』だけでは報告にならない？ GRIPP2チェックリスト」、2026-12-07 公開）は EB-011 のみを根拠カードとして作成・公開されており、このテーマ範囲が EB-011 で動画化可能であることは実績上も確かめられている。
3. EB-011 に含まれていないのは、チェックリストの項目数（短い版・長い版それぞれの項目数）などの数値情報のみである。項目数を動画で大きく打ち出す場合は監修時に現行版で再確認する扱いであり、そのために今カードを追加する必要はない。

なお、テーマとしての EB_027 は EB_024 と主題がほぼ重なる。EB_027 の動画化自体が必要かどうかは、カードではなくキューの側の判断事項として残す。

## 4. 未解決事項

1. **SRC-5528（PROSPERO 公式サイト）のライセンス**：公式ページ（crd.york.ac.uk/prospero）は本作成時に本文を取得できず、ライセンス表示を確認できなかったため UNKNOWN とした。PROSPERO に関する事実（2011年2月開始、CRD 運営、登録の目的）は主出典 PRISMA-P（SRC-5527）の本文・Table 1 で確認済み。登録時に公式ページでの再確認をお願いしたい。
2. **SRC-5536（NIHR 支払いガイダンス）のライセンスと版**：文書・ページに表示がなく、Open Government Licence の適用も確認できなかったため UNKNOWN とした（第1陣 SRC-5514 と同じ扱い）。登録時に NIHR 側の利用条件ページでの再確認をお願いしたい。版は初出2021年（文書番号 27392）、現行版は2024年12月更新で、支払い率は2025年12月に改定されている。本カードの記述は現行版の本文で確認したが、金額は記載していないため、率の改定はカードの主張に影響しない。なお本ガイダンスは SRC-5514（Briefing notes for researchers、文書番号 27371）とは別の文書である。
3. **SRC-5500（Cochrane Handbook）の版表記**：出典マスターは version 6.5（2024）登録だが、2026-12-09 の参照時点で Chapter 10 のページ表記は version 6.5.1・最終更新2026年11月に進んでいた（Chapter 13 は version 6.5・2024年8月更新のまま）。マスターへの「使う章（Ch.10・Ch.13）」の追記と版表記の扱いは取り込み側で確認をお願いしたい。
4. **SRC-5525（CONSORT Harms 2022）の版の扱い**：BMJ 版（BMJ. 2023;381:e073725、PMID 37094878）と Journal of Clinical Epidemiology 版の同時掲載で、内容は同一。本文照合は BMJ 版全文で行い、登録はライセンス表示（CC BY-NC-ND 4.0）を論文の表示文で確認できた JCE 版とした。取り込み側で BMJ 版を正としたい場合は、出典表の書誌を BMJ. 2023;381:e073725（DOI 10.1136/bmj-2022-073725、PMID 37094878）に差し替えること。その場合ライセンスは未確認として扱うのが安全である。
5. **SRC-5519（Cook & Sackett 1995）の本文確認範囲**：PMC 版（PMC2548824）はスキャン画像形式で機械的に本文を読めなかったため、主張は抄録と裏づけ（SRC-5520 の全文）で確認できる範囲に限定した。登録時に画像 PDF で本文を目視確認できれば、NNT の個別患者への当てはめ（ベースラインリスクに応じた換算）の記述を厚くできる。
6. **SRC-5524（Pocock 2002）の全文**：Lancet 購読制のため、確認は要約と出版社ページの本文抜粋の範囲にとどまる。裏づけ専用とし、主張の主根拠は全文確認済みの Rich 2010（SRC-5523）に置いた。
7. **Laupacis 1988（NNT の原提案）**：NEJM 購読制で全文を確認できず、出典に含めていない。NNT の起源に触れる場合は登録時の確認事項とする。
8. **Users' Guides to the Medical Literature の版**：キューの出典候補は分野Aの5テーマ中4テーマで Users' Guides（JAMA 連載・書籍）を挙げていたが、連載論文（Jaeschke 1994・Laupacis 1994 など）はいずれも購読制で全文を確認できなかったため、本陣では出典に使わず、全文が読める一次の方法論文に置き換えた。書籍の現行版は第3版（2015年、Editors: Gordon Guyatt, Drummond Rennie, Maureen O. Meade, Deborah J. Cook、McGraw-Hill Education／The JAMA Network、ISBN 9780071790710）で、第4版の刊行は確認できなかった。今後 Users' Guides の章を出典にする場合は、この第3版の該当章を uncertainty に記録すること。
9. **SRC-5526（Sterne 2011）の巻号**：PubMed の表記（BMJ 2011;343:d4002）を採用した。公開されている全文コピーのヘッダーに 342 と出るものがあるが、原典側の登録（PubMed）にそろえた。
10. **EB-025（Living guideline）の本文確認経路**：採用出典は Akl et al. 2017（Living Systematic Review Network の方法論文シリーズ第4論文）に確定した。本文の確認は著者受理原稿（UCL Discovery 経由で公開されているもの）の全文で行い、定義・優先づけの目安・運用要素が公表版の抄録と一致することを確認した。登録時に公表版 PDF で最終照合できればなお確実である。2022年以降の Methods for living guidelines シリーズなど、後続の方法論の展開は本カードでは扱っていない。
11. **EB-023（AGREE II）の現行性と原著論文**：公式文書（User Manual and 23-item Instrument）は2009年公表・2013年9月更新・2017年12月更新が現行で、2017年12月更新は主に序文と手引き部分の改訂であり、評価道具自体の内容は2009年から変更されておらず、全ての版が有効であると手引きに明記されている。原著論文（Brouwers MC et al. CMAJ. 2010）は別 SRC にせず、EB-023 の uncertainty に引用先として記録した。取り込み側で原著論文も出典登録したい場合は DOI: 10.1503/cmaj.090449 / PMID: 20603348（PMCID: PMC3001530）で登録されたい（識別子は PubMed・PMC で照合済みだが、本ファイルの出典表には入れていない）。
12. **SRC-5535（G-I-N PUBLIC Toolkit）の版**：統合版PDF（2021年、g-i-n.net のツールキットページで公開）で確認した。各章ごとに著者と「© GIN [2021]. All rights reserved」の表示がある。章単位での引用ではなくツールキット全体を出典とした。
13. **EB-024（GIN 9原則）の原則4の「金額を含めて開示」の確認範囲**（独立検証で追加）：9原則の存在と各原則の骨子は、Annals 論文の抄録および ACP・報道機関による原則一覧の要約で確認できたが、原則4の開示内容に「金額」が含まれるかは、アクセス可能な原典テキスト（抄録・要約）では確認できなかった（Annals 本文は購読制、著者原稿の公開コピーは取得不可）。§6-2 のとおり作成側は Annals 全文で確認したと記録しているため主張文は変更しないが、登録時に公表版全文で「金額」の文言を再確認されたい。

## 5. 引き継ぎメモ

- 動画との対応：EB-015〜018 は動画テーマ EB_004〜008、EB-020〜021 は EB_013〜015、EB-023〜025 は EB_020〜023、EB-027 は EB_026、EB-028 は EB_028 にそれぞれ対応する。EB_016 は既存カード EB-013、EB_027 は既存カード EB-011 を根拠カードとする（§3）。
- 監修は動画化時点で行う既定方針（第1陣の依頼文 §1-5）。カードは draft のまま渡す。
- 番号の振り直し：パートファイルの暫定番号は本ファイルで全て最終番号に振り直した。カードは、分野Cの4枚を EB-023〜025、分野Dの2枚を EB-027・027 に集約し（分野A・Bの EB-015〜021 は変更なし）、全体で EB-015〜027 の連番とした。新規出典は、パート順（A→B→C→D）・各パート内の昇順に SRC-5518 から連番で対応づけ、SRC-5518〜5536 とした。
- 本ファイルで使わなかった SRC 番号：SRC-5537〜5599 は未使用。
- ライセンスの判断まとめ：CC BY-NC-ND の SRC-5525（CONSORT Harms 2022）と SRC-5533（GRADE-ADOLOPMENT）は、第1陣の基準（CC BY のみ OPEN、CC BY-NC 系は RESTRICTED）にそろえて RESTRICTED とした。SRC-5529（AGREE II 手引き）は CC ではなく独自の利用条件（教育目的等は可、商業目的は不可）のため RESTRICTED。SRC-5531・5532（Living 系2論文）は Free article として全文が読めるが CC 表示がないため RESTRICTED とした。
- GRADE 関連の既存出典との関係：GRADE Handbook（SRC-5510）は EB-027 の裏づけとして再利用した。GRADE guidelines 15（SRC-5511）は本陣では使っていない。EB-026 は EtD の枠組みを使う方法だが、主出典は ADOLOPMENT 論文自体であり、EtD 論文（SRC-5512）とは重複しない。EB-027 の主出典は版の固定された論文（Zhang 2017、SRC-5534）とし、Handbook はオンライン版で更新されるため裏づけにとどめた（第1陣 EB-008・EB-009 と同じ扱い）。
- EB_027 テーマの動画化要否：§3-2 のとおり EB_024 と主題がほぼ重なる。動画を作るかどうかはキュー側の判断に委ねる（カードの追加は不要）。

### 検証での修正（独立検証 2026-12-09、作成者と別の担当が実施）

検証表は EB2_verification.md に残した。修正・追記は次の2件のみで、カードの主張文・出典表の書誌には誤りは見つからなかった。

1. **§3-1 項目4（PRISMA-trAIce の項目数）**：before「（JMIR AI. 2025;4:e80247、DOI 10.2196/80247、PMID 41370833、17項目）」→ after「（JMIR AI. 2025;4:e80247、DOI 10.2196/80247、PMID 41370833、14項目）」。原典（Holst et al., JMIR AI 2025、PMC12694947）には "It comprises 14 items" と明記されており、17項目は誤記だった（17項目は PRISMA-P の項目数で、EB-022 の記述は正しい）。なお §3-1 の判断自体（EB_016 は EB-013 で充足）は、EB-013 の実物を確認のうえ妥当と検証した。
2. **§4 に項目13を追加**：EB-024 の GIN 原則4「金額を含めて開示」は、独立検証の側ではアクセス可能な原典（抄録・ACP 等の要約）で確認できなかったため、主張文は変更せず、登録時の全文再確認事項として未解決事項に追記した。

## 6. 納品前検証の記録

### 6-1. 機械検証（最終ファイルに対して実施）

- YAML 検証：単一の ```yaml ブロックとしてパースでき、カードは EB-015〜027 の14件で欠番なし。全カードで condition.region が設定され（全件「国際」）、curriculum は kokushi・core_curriculum とも null、publication_info は created 2026-12-09・status draft であることを確認した。YAML のアンカー・アライアスは含まれていない。
- 出典表：全21行（新規出典19件＝SRC-5518〜5536、既存出典の再利用2件＝SRC-5500・SRC-5510）。全カードの source_ref が出典表に存在し、カード側の DOI は全て出典表の DOI と一致する。出典表内の DOI 重複はない（DOI あり15件、いずれも相異なる）。
- 番号の残存チェック：パート側の暫定カード番号（最終番号と重ならないもの）と旧 SRC 番号は最終ファイルに残っていないことを検索で確認した。未使用番号の記載は最終範囲（SRC-5537〜5599 は未使用）にそろえた。
- 「 #」を含むプレーン値がないことは、各パートの組み立て時に確認済み。

### 6-2. 内容検証（パートごとに作成と分けて実施した確認の集約）

- **ライセンス確認**：新規出典19件は原典の表示文（PMC の copyright／license 表示、出版社ページ、論文内の表示）で1件ずつ確かめた。CC BY 4.0 の明記がある SRC-5522（STARD 2015）・SRC-5527（PRISMA-P）・SRC-5534（Zhang 2017）のみ OPEN。CC BY-NC-ND の SRC-5525・SRC-5533 は RESTRICTED。表示を確認できなかった SRC-5528（PROSPERO 公式）・SRC-5536（NIHR 支払いガイダンス）は UNKNOWN とし、未解決事項に残した。
- **数値の確認経路**：EB-017 の尤度比の目安（2・5・10で約15・30・45ポイント）は主出典 McGee 2002 の本文と表で確認。EB-020 の I² の目安帯（0〜40／30〜60／50〜90／75〜100%）は Cochrane Handbook Ch.10 §10.10.2 の本文で確認。EB-021 の「10件未満では検定を使わない」目安は Sterne 2011 の Box 2 と Handbook Ch.13 の両方で確認。EB-022 の PRISMA-P 17項目と PROSPERO の2011年2月開始は PRISMA-P の抄録・本文・Table 1 で確認。EB-023 の AGREE II 領域別項目数（3・3・8・3・4・2＝23）と7段階評価・領域スコアの扱いは公式手引きの本文で確認。EB-024 の GIN 9原則は Annals の全文で確認。EB-026 の ADOLOPMENT 適用規模（22ガイドライン）は論文本文で確認。抄録のみに頼った数値は書いていない（例外的に確認範囲が限られるものは §4-5・§4-6 に明記）。
- **書誌の表記ゆれ**：SRC-5526（Sterne 2011）の巻は PubMed 表記（343）を採用し、コピー側の 342 表記は採らなかった（§4-9）。SRC-5525（CONSORT Harms 2022）は同時掲載のうちライセンス表示を確認できた JCE 版を登録した（§4-4）。
- **主張の範囲**：定義文・結論文の翻訳転載と、チェックリスト・原則の項目文の転写はしていない（項目数と概念名のみ）。EB-028（NIHR 支払い）は英国の制度文脈である旨を assertion と uncertainty の両方に明記し、金額は記載していない。
