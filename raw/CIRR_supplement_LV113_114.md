# CIRR_001 補強カード（LV-113・LV-114）

独立検証済み（検証表：CIRR_supplement_cards_verification.md）。検証で、当初の作り手番号 LV-111・LV-112 が既存カード（LV-111＝肝囊胞、LV-112＝アルコール性肝障害）と重複していたため、LV-113・LV-114 に振り直した。内容面は全て原典と一致（条件付き合格の条件はこの番号のみ）。最終採番はレポジトリ側。

## 目的

動画 CIRR_001（肝硬変「寝る前の軽食が治療になる？」）の根拠カード LV-001〜005・LV-021 は、主出典がすべて肝硬変診療ガイドライン2020（Yoshiji 2020）の英語版である。国内では肝硬変診療ガイドライン2026（改訂第4版）が2026年10月に南江堂から書籍として刊行されており、2020年版だけを根拠とする構成は時期的に弱い。そこで、より新しい国際ガイドラインを主出典とする補強カードを2枚作り、夜間補食（late evening snack, LES）の推奨が国際的にも現在の標準であることを裏づける。

## 2枚の概要

- **LV-113（SRC-8900）**：ACG Clinical Guideline: Malnutrition and Nutritional Recommendations in Liver Disease（Am J Gastroenterol 2025）を主出典。安定した外来肝硬変患者への少量頻回の食事と午後7〜10時の夜間補食のカウンセリング、および推奨9（夜間補食の取り入れ：強い推奨、根拠の質は中程度）を中心に書いた。
- **LV-114（SRC-8901）**：ESPEN practical guideline: Clinical nutrition in liver disease を主出典。肝硬変で絶食時間を短くするための1日3〜5回の食事と夜間補食の推奨（推奨58、グレードB、強いコンセンサス100%）を中心に書いた。

## ESPEN 文書の年の扱い（重要）

依頼時の想定は「ESPEN 2023」だったが、**肝疾患の臨床栄養に関する ESPEN 実践ガイドラインに2023年版は存在しない**。PubMed と ESPEN 公式サイトのガイドライン一覧で同定した実在の文書は次のとおりで、本カードはこちらを使った（年は偽っていない）。

- Bischoff SC, Bernal W, Dasarathy S, Merli M, Plank LD, Schütz T, Plauth M. ESPEN practical guideline: Clinical nutrition in liver disease. Clin Nutr. 2020 Dec;39(12):3533-3562. DOI: 10.1016/j.clnu.2020.09.001. PMID: 33213977.
- この実践ガイドラインは、科学ガイドライン（Plauth M, et al. ESPEN guideline on clinical nutrition in liver disease. Clin Nutr. 2019;38:485-521）の実践版であり、本文の方法論の節に「推奨は元のガイドラインから変更されていない」と明記されている。
- なお2023年の ESPEN/UEG 共同ガイドラインは「消化器・肝疾患患者の肥満ケア」に関する別文書であり、肝硬変の夜間補食を扱う本カードの主出典には適さないため採用しなかった。

## カード本体

```yaml
- id: LV-113
  domain: LV
  subdomain: 肝硬変とその合併症
  assertion:
    plain_statement_ja: 米国のACGガイドライン（2025年）は、安定した外来の肝硬変患者への栄養カウンセリングとして、少量頻回の食事と午後7時から10時の間の夜間補食を挙げている。同ガイドラインは、肝硬変患者に夜間補食を取り入れることを、BMIと除脂肪筋肉量を改善し、腹水と肝性脳症のリスクを減らすために推奨している（強い推奨、根拠の質は中程度）。また、起きている間は3〜4時間ごとの少量の食事や間食が栄養の維持に役立つとしている。一方で、就寝直前の補食は血糖に影響し、胃食道逆流を悪化させる可能性があるとも述べている。
    condition:
      region: 米国
      guideline: ACG Clinical Guideline 2025 Recommendation 9
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8900
    source: 'Singal AK, Wong RJ, Dasarathy S, et al. ACG Clinical Guideline: Malnutrition and Nutritional Recommendations in Liver Disease. Am J Gastroenterol 2025;120(5):950-972'
    doi: 10.14309/ajg.0000000000003379
    pmid: '40314389'
    pmcid: PMC12191863
    url: https://journals.lww.com/ajg/fulltext/2025/05000/acg_clinical_guideline__malnutrition_and.13.aspx
    source_license: 'Copyright © 2025 by The American College of Gastroenterology（PubMed の当該論文ページの表示。CC 表示なし）'
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
    id_check:
      checked_at: '2026-12-10'
      doi_resolved: true
      pmid_matched: true
      license_from_crossref: null
      notes: 全文は LWW の fulltext ページで確認（無料で全文閲覧可だが CC ライセンスではない）。Crossref にライセンス情報の登録なし。
  uncertainty: 国内では肝硬変診療ガイドライン2026（改訂第4版）が2026年10月に刊行済みだが、本カードは国際ガイドライン（ACG 2025）に基づく。夜間補食の時刻（午後7〜10時）は同ガイドライン抄録の記載による。同ガイドライン本文では、夜間補食の移植なし生存への効果は報告されていないとされている。
  curriculum:
    core_curriculum: null
    kokushi: null
  publication_info:
    created: '2026-12-10'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-10'
    by: muse
    change: 新規作成：CIRR_001 の補強。ACG 2025 の全文（LWW）で推奨9と抄録の記載を確認した。
- id: LV-114
  domain: LV
  subdomain: 肝硬変とその合併症
  assertion:
    plain_statement_ja: ESPENの肝疾患の臨床栄養に関する実践ガイドラインは、肝硬変患者では絶食の時間帯を短くするため、1日3〜5回の食事と夜間補食をとることを推奨し、これにより全身の蛋白状態の改善が期待できるとしている（推奨58、グレードB、強いコンセンサス100%）。解説では、夜間の経口栄養補助食品の摂取が日中の摂取より全身の蛋白状態の改善に効果的だったとする前向き試験と、夜間補食がその組成によらず窒素バランスを改善したとする系統的レビューが引かれている。同ガイドラインは2019年のESPEN科学ガイドラインに基づいており、推奨の内容は元のガイドラインから変更されていない。
    condition:
      region: 欧州
      guideline: ESPEN practical guideline 2020 Recommendation 58
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-8901
    source: 'Bischoff SC, Bernal W, Dasarathy S, et al. ESPEN practical guideline: Clinical nutrition in liver disease. Clin Nutr 2020;39(12):3533-3562'
    doi: 10.1016/j.clnu.2020.09.001
    pmid: '33213977'
    pmcid: null
    url: https://www.espen.org/files/ESPEN-Guidelines/ESPEN_practical_guideline_Clinical_nutrition_in_liver_disease.pdf
    source_license: '© 2020 European Society for Clinical Nutrition and Metabolism. Published by Elsevier Ltd. All rights reserved.（本文1ページ目の表示）'
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
    id_check:
      checked_at: '2026-12-10'
      doi_resolved: true
      pmid_matched: true
      license_from_crossref: null
      notes: 全文は ESPEN 公式サイトの無料公開 PDF で確認。Crossref のライセンス登録は TDM（テキスト・データマイニング）用ライセンスのみで、CC ではない。
  uncertainty: 本ガイドラインは2020年刊行（2019年の科学ガイドラインに基づく実践版）であり、2023年版は存在しない。国内では肝硬変診療ガイドライン2026（改訂第4版）が2026年10月に刊行済みだが、本カードは国際ガイドラインに基づく。
  curriculum:
    core_curriculum: null
    kokushi: null
  publication_info:
    created: '2026-12-10'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-10'
    by: muse
    change: 新規作成：CIRR_001 の補強。ESPEN 公式 PDF の全文で推奨58とその解説を確認した。
```

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-8900 | Singal AK, Wong RJ, Dasarathy S, et al. ACG Clinical Guideline: Malnutrition and Nutritional Recommendations in Liver Disease. Am J Gastroenterol 2025;120(5):950-972 | 10.14309/ajg.0000000000003379 | 40314389 | Copyright © 2025 by The American College of Gastroenterology | B | RESTRICTED | LV-113 |
| SRC-8901 | Bischoff SC, Bernal W, Dasarathy S, et al. ESPEN practical guideline: Clinical nutrition in liver disease. Clin Nutr 2020;39(12):3533-3562 | 10.1016/j.clnu.2020.09.001 | 33213977 | © 2020 European Society for Clinical Nutrition and Metabolism. Published by Elsevier Ltd. All rights reserved. | B | RESTRICTED | LV-114 |

## 全文の確認方法（引き継ぎ）

- **ACG 2025（SRC-8900）**：LWW の fulltext ページ（上記 URL）で全文を読み、推奨9の文面「We recommend incorporating late evening snacks in patients with cirrhosis to improve BMI, lean muscle tissue, and reduce the risk of ascites and HE (strong recommendation, moderate quality of evidence)」と、その解説（3〜4時間ごとの少量の食事・間食、就寝直前の補食による血糖と胃食道逆流への注意、移植なし生存への効果なし）を確認した。午後7〜10時の夜間補食は抄録の記載（Guideline Central のガイドライン概要ページでも同文を確認）。書誌とライセンス表示は PubMed の当該論文ページ（PMID: 40314389、PMCID: PMC12191863、「Copyright © 2025 by The American College of Gastroenterology」）で確認した。PMC 版は著者原稿のため、主張の確認は出版者版（LWW）で行った。
- **ESPEN 実践ガイドライン（SRC-8901）**：ESPEN 公式サイトのガイドライン一覧ページからリンクされる公式 PDF（上記 URL）で全文を読み、肝硬変の節の推奨58「Periods of starvation should be kept short by consuming three to five meals a day and a late evening snack should be recommended to improve total body protein status. (Recommendation 58, grade B, strong consensus 100%)」と解説（夜間 ONS の前向き試験、Tsien らの系統的レビュー）を確認した。書誌は PubMed（PMID: 33213977）で照合。ライセンスは PDF 1ページ目の「All rights reserved」表示による。
- **重複確認**：出典マスター（~/workspace/cleanroom-facts/data/sources/sources.yaml）を DOI で検索し、10.14309/ajg.0000000000003379 と 10.1016/j.clnu.2020.09.001 のいずれも未登録であることを確認した。SRC-8900・SRC-8901 は作り手番号であり、登録時にレポジトリ側が振り直す前提。

## 未解決事項・引き継ぎ

1. **ESPEN の年**：依頼時の「ESPEN 2023」は実在しない。実在する実践ガイドラインは2020年版（2019年科学ガイドラインの実践版）であり、本成果物はそちらで作成した。レポジトリ側・ユーザーへの説明でも年を取り違えないこと。
2. **ライセンス**：両出典とも CC ではなく権利留保のため RESTRICTED とした（事実・数値を出典明示で自分の言葉で述べる使い方は可）。ACG については Crossref にライセンス登録がなく、判定は PubMed ページの著作権表示に基づく。登録時にレポジトリ側の照合結果が優先される。
3. **カード番号**：LV-113・LV-114 は作り手番号。登録時に既存の LV 番号との重複がないかレポジトリ側で確認し、必要なら振り直すこと。
4. **CIRR_001 への反映**：本カード2枚は補強の下ごしらえであり、動画原稿（CIRR_001 v2）への引用・説明文の差し替えは未実施。原稿側で「2025年の米国のガイドラインでも」「欧州の実践ガイドラインでも」という形で1場面を足す想定。
5. **国内2026年版**：肝硬変診療ガイドライン2026（改訂第4版）は書籍のみで全文を Web で読めないため、現行ルールでは出典にしていない。英語版が J Gastroenterol 等に出れば、その時点で LV-001〜022 の差し替えを含めて再検討する。
