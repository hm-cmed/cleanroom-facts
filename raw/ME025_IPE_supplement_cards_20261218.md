# ME_025（多職種連携教育 IPE）補強カード納品文書（2026-12-18）

夕方枠 ME_025「チーム医療は、学生のうちから一緒に学ぶ？ 多職種連携教育（IPE）」の根拠カード ME-025（WHO 2010）が古いため、本人の依頼（2026-12-18「ME古いため補強できますか」）で最新文献を確認し、補強カードを2枚作成した。Claude のダブルチェック（独立検証）・受け入れ検査・レポジトリ登録をお願いする。作成側では検証していない。

## 最新文献の確認結果

- WHO 2010年枠組みについては、後継のWHO枠組みは確認されなかった（v1作成時の確認どおり）。ただし、その後に参照すべき新しい動きが2件確認できた。
- 米国の多職種連携教育コンソーシアム（IPEC）は2023-11-20、多職種連携実践のコア・コンピテンシーを第3版に改訂した（初版2011年、第2版2016年）。第3版は4領域（価値観と倫理、役割と責任、コミュニケーション、チームとチームワーク）と33のサブコンピテンシーで構成される（IPECプレスリリースと第3版本文で確認）。
- IPEの効果については、医療専門職学生を対象とする2014〜2024年のレビュー29件を統合したアンブレラレビュー（Wuら、Nurse Education Today 2026年1月号、2025-10-30オンライン先行公表）が公表された。態度・認識と知識・技能の改善を報告したレビューは86%（25件）。行動の変化（11件・38%）、組織の実践の変化（5件・17%）、患者の利益（7件・24%）を評価したレビューは少数だが、いずれも肯定的な効果を報告した（抄録で確認）。

## 補強カード1（仮番号 ME-141、仮出典 SRC-9114）

- 作業コピー `~/workspace/video_studio/data/facts/ME.yaml` に仮番号で取り込み済み。登録時に正式カード番号・SRC番号へ振り直しが必要。
- 主出典：Interprofessional Education Collaborative. IPEC Core Competencies for Interprofessional Collaborative Practice: Version 3. Washington, DC: Interprofessional Education Collaborative; 2023（https://www.ipecollaborative.org/ipec-core-competencies）
- ライセンス：未確認（仮）。legal_basis B、source_class RESTRICTED（仮）。登録時にIPEC文書の権利表示を実際の表示で確認すること。
- 主張の要点：2023年の第3版改訂。4領域・33サブコンピテンシー。米国の枠組みであり日本への直接適用ではない。

## 補強カード2（仮番号 ME-142、仮出典 SRC-9115）

- 作業コピーに仮番号で取り込み済み。登録時に正式番号へ振り直しが必要。
- 主出典：Wu A, Hong Y, Li M, et al. Evaluation of the effectiveness of interprofessional education among health professions students: An umbrella review. Nurse Educ Today. 2026;156:106909（DOI 10.1016/j.nedt.2025.106909、PMID 41192144）
- ライセンス：未確認（仮）。legal_basis B、source_class RESTRICTED（仮）。登録時に掲載誌の記事ページの権利表示を実際の表示で確認すること。
- 主張の要点：レビュー29件の統合。態度・知識技能の改善は86%のレビューが報告。行動・組織・患者の段階まで評価したレビューは少数で、いずれも肯定的。

## 動画との対応

- ME_025 v2（レビュー待ち、未公開）：場面10・11が ME-141（仮）、場面12・13が ME-142（仮）に基づく。説明文と出典行に仮番号である旨を明記済み。
- 登録で番号が変わったら、動画説明文・出典行のカード番号を正式番号に合わせること。

## 未登録バックログの確認

- ME-128〜140、EB-032〜036 等の仮番号カードは依然レポジトリ登録前。本カード ME-141・ME-142 も同じく未登録として扱い、未登録は20枚になる。

## カード本体（YAML全文）

以下は作業コピー `~/workspace/video_studio/data/facts/ME.yaml` にある該当カードのYAMLブロック全文を、そのまま（要約・抜粋・改変なし）で埋め込んだものです。Claude側はこの納品文書だけでダブルチェック→受け入れ検査→登録に進めます。

### ME-141

```yaml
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
    source_ref: SRC-9114
    source: 'Interprofessional Education Collaborative. IPEC Core Competencies for Interprofessional Collaborative Practice: Version 3. Washington, DC: Interprofessional Education Collaborative; 2023'
    doi: null
    pmid: null
    pmcid: null
    url: https://www.ipecollaborative.org/ipec-core-competencies
    source_license: 未確認（仮。IPEC文書の権利表示を登録時に実際の表示で確認すること）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '仮番号 ME-141・仮出典 SRC-9114（レポジトリ登録時に正式番号へ振り直し）。第3版の公表（2023-11-20）と4領域・33のサブコンピテンシーは、IPECのプレスリリースと第3版の本文で確認した。ライセンスは未確認のため仮に RESTRICTED とした。米国の枠組みであり、日本の制度や教育課程へそのまま当てはまるものではない。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-18'
    verifier: null
    verified_at: null
    status: draft
```

### ME-142

```yaml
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
    source_ref: SRC-9115
    source: 'Wu A, Hong Y, Li M, Yang J, Lin G, Ou W, Ruan Y, Chen Z, Lin Q, Lin C, Liang Y. Evaluation of the effectiveness of interprofessional education among health professions students: An umbrella review. Nurse Educ Today. 2026;156:106909'
    doi: 10.1016/j.nedt.2025.106909
    pmid: '41192144'
    pmcid: null
    url: https://doi.org/10.1016/j.nedt.2025.106909
    source_license: 未確認（仮。掲載誌の記事ページの権利表示を登録時に実際の表示で確認すること）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '仮番号 ME-142・仮出典 SRC-9115（レポジトリ登録時に正式番号へ振り直し）。数値（29件、86%・25件、11件・38%、5件・17%、7件・24%）は抄録で確認した。同論文は2025-10-30にオンライン先行公表され、誌面は2026年1月号に収載。効果の評価は参加者の反応や自己報告を含む段階が中心で、行動や組織・患者への効果を評価したレビューは少数である点に注意が要る。ライセンスは未確認のため仮に RESTRICTED とした。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-18'
    verifier: null
    verified_at: null
    status: draft
```
