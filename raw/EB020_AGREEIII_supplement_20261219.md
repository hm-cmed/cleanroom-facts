# EB_020 v2 補強カード納品文書（EB-057）

作成：2026-12-19。対象動画：EB_020「ガイドラインの質は「AGREE II」で測れる？ 6領域の評価」v2（補強版、レビュー待ち・未公開）。

## 経緯

EB_020 v1 の最新文献確認では「AGREE II 手引き2017年12月更新版が現行、後継版なし」として補強カードを作らなかった。しかし再確認で、後継道具そのものは未公表でも、**AGREE III の開発開始が2025年に国際コンソーシアムから公式に宣言されていた**ことが分かった（AGREE Enterprise 公式発表 2025-09-08、Journal of Clinical Epidemiology の論説 2025年11月）。これは AGREE II の枠組みの「その後」を伝える最新情報として補強に値すると判断し、補強カード EB-057（仮番号）を新規作成して v2 に2場面を追加した。

## カード本体（YAML全文、作業コピー data/facts/EB.yaml から逐語転記）

```yaml
- id: EB-057
  domain: EB
  subdomain: 診療ガイドラインの作成
  assertion:
    plain_statement_ja: AGREE IIの後継となるAGREE IIIの開発が、国際コンソーシアム（AGREE III Consortium）によって2025年に開始された。2010年公表のAGREE IIは診療ガイドラインの質の評価の国際標準として使われてきたが、その後の変化、すなわち随時更新されるガイドライン（living guideline）の広がり、公平性への明示的な配慮、利害関係者の関与の拡大、ガイドライン作成への人工知能の統合などを反映し、信頼でき、包摂的で、実装可能なガイドラインを支える現代化した評価道具を作ることが宣言された。資金はカナダ保健研究機構（CIHR）が担い、道具の更新にとどまらず研修資料や補助ツールの開発も目指すとされる。AGREE IIIは開発段階にあり、現行の評価道具は引き続きAGREE IIである。
    condition:
      region: 国際
      対象: 診療ガイドライン作成者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9008
    source: 'AGREE III Consortium. It''s time for an update: AGREE III, the next iteration of guideline appraisal. J Clin Epidemiol. 2025;187:111935'
    doi: 10.1016/j.jclinepi.2025.111935
    pmid: '40845928'
    pmcid: null
    url: https://doi.org/10.1016/j.jclinepi.2025.111935
    source_license: '© 2025 Elsevier（Journal of Clinical Epidemiology。Crossrefのライセンス表示はElsevierのテキスト・データマイニング用ライセンスのみで、CC表示なし）'
    legal_basis: B
    source_class: RESTRICTED
    corroboration: '開発開始の公式発表は AGREE Enterprise 公式サイト「AGREE III: A New Era for Guideline Appraisal」（2025-09-08、https://www.agreetrust.org/2025/09/agree-iii-a-new-era-for-guideline-appraisal/ ）でも確認できる。AGREE II自体の構成と使い方は既存カード EB-023（AGREE II手引き2017年12月更新版）で担われており、本カードは後継道具の開発開始という2025年の動向を補う'
  uncertainty: '主出典は論説（commentary）で、PubMedに抄録はない。主張は論説の書誌情報と AGREE Enterprise 公式発表で確認できる範囲（開発開始の宣言、反映を目指す変化の例、CIHRの資金、開発段階であること）に限った。AGREE IIIの項目・領域構成や公表時期は未定であり、主張には含めていない。動画補強用に2026-12-19作成した仮番号カード（EB-057・SRC-9008はいずれも仮）で、レポジトリ登録は未実施。EB第3弾の新規作成分（EB-037〜056）との番号衝突がないことを作業コピーで確認済み。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-19'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## 出典表

| SRC-9008 | AGREE III Consortium. It's time for an update: AGREE III, the next iteration of guideline appraisal. J Clin Epidemiol. 2025;187:111935 | DOI 10.1016/j.jclinepi.2025.111935、PMID 40845928（Crossref・PubMedで照合済み、2026-12-19）。CC表示なし（Crossrefのライセンス表示はElsevierのTDMライセンスのみ）→ RESTRICTED、legal_basis B |

裏づけ：AGREE Enterprise 公式サイト「AGREE III: A New Era for Guideline Appraisal」（2025-09-08、https://www.agreetrust.org/2025/09/agree-iii-a-new-era-for-guideline-appraisal/ ）で開発開始・対象となる変化（living guideline、公平性、利害関係者の関与の拡大、AIの統合）・CIHRの資金・開発段階であることを確認した。

## 番号について

- カード番号 EB-057・出典番号 SRC-9008 はいずれも**仮番号**（未登録）。
- EB-037〜056 は EB 第3弾の新規作成で使用中のため、その次の EB-057 を使った。作業コピーの既存カード（〜EB-036、補強分 EB-029〜036）との衝突はない。
- SRC-9008 は補強カード用の連番（SRC-9001〜9007 使用済み）の続き。ME第7弾・EB第3弾の予約範囲（SRC-9320〜9439）とは重ならない。

## 未解決事項

- AGREE III の項目・領域構成と公表時期は未定（開発段階）。カードの主張は開発開始の宣言と公式発表で確認できる範囲に限った。
- 主出典は論説（commentary）で PubMed に抄録はない。本文の詳細な論点は公式発表の範囲で補った。
- ライセンスは Crossref の表示と PubMed の書誌で確認した範囲であり、誌面そのものの © 表示は未確認（登録時の実物確認事項）。
- 本カードは作成者による独立検証を受けていない。ダブルチェック→受け入れ検査→登録はレポジトリ側でお願いしたい。登録時に正式なカード番号・SRC番号が付け替えられた場合は、動画説明文と出典行の番号も合わせること。

## 動画への反映

- EB_020 v2（原稿 video/scripts/EB_020_v2.json、動画 EB_020_v2.mp4、68.8秒、13場面）：場面11「後継のAGREE IIIが開発中（2025年〜）」、場面12「随時更新・公平性、AIの活用が論点に」を追加。出典行は「AGREE Next Steps Consortium 2017／AGREE III Consortium 2025、根拠カード EB-023・EB-057」に更新。
- 照合は長さ30〜60秒のみ超過（68.8秒。補強をすべて含める方針による許容）で、他は監修状態 draft のソフト項目のみ。静止画全13場面目視確認済み。
