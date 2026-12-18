# ME-139〜142 取り込み用（元：raw/ME024_patient_safety_supplement_cards_20261217.md、raw/ME025_IPE_supplement_cards_20261218.md）

登録側で原典と照合。主張文は変更していない。仮出典 SRC-9112〜9115 は MO1 の予約区間と重なるため SRC-9308〜9311 に振り直した。

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9308 | World Health Organization. Progress reports: Report by the Director-General. Seventy-eighth World Health Assembly, A78/34 Rev.1. 2025 | — | — | CC の表示を確認できず（WHO 総会文書。登録側は Rev.1 の PDF を開けなかった、2026-12-18 登録時） | B | RESTRICTED | ME-139 |
| SRC-9309 | Eloranta S, Ketola S, Ikonen T. Integration of patient safety into educational curricula and continuing professional training - comparison of patient safety competency models. Front Health Serv. 2026;6:1757601 | 10.3389/frhs.2026.1757601 | 41993936 | CC BY 4.0（Crossref の license 欄で確認、2026-12-18 登録時） | B | OPEN | ME-140 |
| SRC-9310 | Interprofessional Education Collaborative. IPEC Core Competencies for Interprofessional Collaborative Practice: Version 3. Washington, DC: Interprofessional Education Collaborative; 2023 | — | — | CC の表示なし（第3版本文で確認、2026-12-18 登録時） | B | RESTRICTED | ME-141 |
| SRC-9311 | Wu A, Hong Y, Li M, Yang J, Lin G, Ou W, Ruan Y, Chen Z, Lin Q, Lin C, Liang Y. Evaluation of the effectiveness of interprofessional education among health professions students: An umbrella review. Nurse Educ Today. 2026;156:106909 | 10.1016/j.nedt.2025.106909 | 41192144 | © 2025 Elsevier Ltd. All rights reserved.（PubMed の表示で確認、2026-12-18 登録時） | B | RESTRICTED | ME-142 |

## カード

```yaml
- id: ME-139
  domain: ME
  subdomain: コースディベロップメント
  assertion:
    plain_statement_ja: 世界保健機関（WHO）の2025年の進捗報告では、患者安全を学部教育と卒後教育のカリキュラムに組み込んでいる国は約20%にとどまり、医療専門職の教育への統合は世界的に限られているとされた。WHO事務局は、WHOアカデミーの患者安全基礎課程を開発中であり、患者安全カリキュラムガイドの改訂も進めている。
    condition:
      region: 国際
      対象: 医療専門職の学生と医療専門職
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9308
    source: 'World Health Organization. Progress reports: Report by the Director-General. Seventy-eighth World Health Assembly, A78/34 Rev.1. 2025'
    doi: null
    pmid: null
    pmcid: null
    url: https://apps.who.int/gb/ebwha/pdf_files/WHA78/A78_34Rev1-en.pdf
    source_license: CC の表示を確認できず（WHO 総会文書。登録側は Rev.1 の PDF を開けなかった、2026-12-18 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '約20%と改訂中であることは同報告の患者安全の節（第58項）で確認した。改訂版の公表時期は同報告に示されていない。登録時（2026-12-18）に、同じ報告書の原版（A78/34、2025-04-15、患者安全の節）と WHO のニュース（2025-05-23）で、約20%・WHOアカデミーの患者安全基礎課程の開発・カリキュラムガイドの改訂を確かめた。作り手の示した Rev.1 第58項は、登録側では PDF を開けず項番号を照合していない。 仮出典番号 SRC-9112 は SRC-9308 に振り直した。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-17'
    verifier: null
    verified_at: null
    status: draft
- id: ME-140
  domain: ME
  subdomain: コースディベロップメント
  assertion:
    plain_statement_ja: 2026年に公表された比較レビューでは、WHOの患者安全カリキュラムガイド（多職種版）と高所得地域の4つの患者安全コンピテンシーモデルが比べられた。共通する核の領域は、安全文化、システム思考、チームワーク、コミュニケーション、リスク管理、ヒューマンファクターズ、継続的な学習であった。一方で、WHOのガイドは概念的には堅固だが、現在の医療環境をよりよく反映するための更新が必要であると指摘された。
    condition:
      region: 国際
      対象: 医療専門職の学生と医療専門職
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9309
    source: 'Eloranta S, Ketola S, Ikonen T. Integration of patient safety into educational curricula and continuing professional training - comparison of patient safety competency models. Front Health Serv. 2026;6:1757601'
    doi: 10.3389/frhs.2026.1757601
    pmid: '41993936'
    pmcid: PMC13079276
    url: https://doi.org/10.3389/frhs.2026.1757601
    source_license: CC BY 4.0（Crossref の license 欄で確認、2026-12-18 登録時）
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: '比較対象は高所得地域のモデルであり、低・中所得国への一般化には注意が要る。共通領域は抄録、更新の必要性は本文の比較分析で確認した。登録時（2026-12-18）に、共通領域を PubMed の抄録で、WHOガイドが概念的には堅固だが更新が必要との指摘を PMC 全文（PMC13079276）の比較分析で確かめた。 仮出典番号 SRC-9113 は SRC-9309 に振り直した。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-17'
    verifier: null
    verified_at: null
    status: draft
- id: ME-141
  domain: ME
  subdomain: ティーチング＆ラーニング
  assertion:
    plain_statement_ja: 米国の多職種連携教育コンソーシアム（IPEC）は2023年、多職種連携実践のコア・コンピテンシーを第3版に改訂した。第3版は、協働という上位のコンピテンシーの下に、価値観と倫理、役割と責任、コミュニケーション、チームとチームワークの4領域を置き、合わせて33のサブコンピテンシーで構成される。初版は2011年、第2版は2016年に公表されており、第3版は現在の研究・政策・教育・実践の状況を反映した改訂とされる。
    condition:
      region: 米国
      対象: 医療系の学生と医療専門職（全職種）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9310
    source: 'Interprofessional Education Collaborative. IPEC Core Competencies for Interprofessional Collaborative Practice: Version 3. Washington, DC: Interprofessional Education Collaborative; 2023'
    doi: null
    pmid: null
    pmcid: null
    url: https://www.ipecollaborative.org/ipec-core-competencies
    source_license: CC の表示なし（第3版本文で確認、2026-12-18 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '第3版の公表（2023-11-20）と4領域・33のサブコンピテンシーは、IPECのプレスリリースと第3版の本文で確認した。米国の枠組みであり、日本の制度や教育課程へそのまま当てはまるものではない。登録時（2026-12-18）に、4領域・33のサブコンピテンシー・公表日（2023-11-20）・初版2011年と第2版2016年を、第3版本文と関係機関の解説で確かめた。 仮出典番号 SRC-9114 は SRC-9310 に振り直した。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-18'
    verifier: null
    verified_at: null
    status: draft
- id: ME-142
  domain: ME
  subdomain: ティーチング＆ラーニング
  assertion:
    plain_statement_ja: 医療専門職の学生を対象とする多職種連携教育（IPE）の効果について、2014年から2024年までのレビュー29件を統合したアンブレラレビュー（Wuら、Nurse Education Today、2026年）では、態度や認識の改善と、知識・技能の改善を報告したレビューが86%（25件）であった。一方、行動の変化を評価したレビューは11件（38%）、組織の実践の変化は5件（17%）、患者の利益は7件（24%）にとどまったが、それらを評価したレビューではいずれも肯定的な効果が報告された。
    condition:
      region: 国際
      対象: 医療専門職の学生
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9311
    source: 'Wu A, Hong Y, Li M, Yang J, Lin G, Ou W, Ruan Y, Chen Z, Lin Q, Lin C, Liang Y. Evaluation of the effectiveness of interprofessional education among health professions students: An umbrella review. Nurse Educ Today. 2026;156:106909'
    doi: 10.1016/j.nedt.2025.106909
    pmid: '41192144'
    pmcid: null
    url: https://doi.org/10.1016/j.nedt.2025.106909
    source_license: © 2025 Elsevier Ltd. All rights reserved.（PubMed の表示で確認、2026-12-18 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '数値（29件、86%・25件、11件・38%、5件・17%、7件・24%）は抄録で確認した。同論文は2025-10-30にオンライン先行公表され、誌面は2026年1月号に収載。効果の評価は参加者の反応や自己報告を含む段階が中心で、行動や組織・患者への効果を評価したレビューは少数である点に注意が要る。登録時（2026-12-18）に、数値を PubMed の抄録で確かめた。 仮出典番号 SRC-9115 は SRC-9311 に振り直した。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-18'
    verifier: null
    verified_at: null
    status: draft
```
