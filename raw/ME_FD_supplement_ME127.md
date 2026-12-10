# ME_017 補強カード（ME-127）

> 登録側の注記（2026-12-10）：作り手の番号は ME-125。ME-125・ME-126 は KQ1 試行（医師国家試験、2026-12-08）で使用済みのため、ME-127 に振り直した（本文中の番号の言及も置き換え）。

独立検証済み（検証記録：ME_FD_supplement_verification.md）。内容は原典の抄録と全項目一致。

## 目的

動画 ME_017「教える側の研修は効くのか？ FDの効果」の根拠カード ME-017 は BEME Guide No. 8（Steinert et al., Med Teach 2006）を主出典とし、対象文献が2002年までで止まっている。同じ著者らによる10年アップデート版 BEME Guide No. 40（2016年、対象2002〜2012年の111研究）が存在するため、その内容を裏づける補強カードを1枚作り、動画 ME_017 v2 にアップデートの場面を足す。

## 番号について

- **カード番号 ME-127**：レポジトリ data/facts/ME.yaml の使用済みは ME-001〜112 と ME-124（ME-113〜123 は医療安全サブドメイン用に予約済み）。次の未使用番号として ME-127 を使った。最終採番はレポジトリ側。
- **出典番号 SRC-9000**：出典マスター（data/sources/sources.yaml、登録済みの最大は SRC-8491）を DOI 10.1080/0142159X.2016.1181851 で照合し、未登録を確認したうえで、未使用の9000番台から作り手番号として付けた。登録時にレポジトリ側が振り直す前提。

## カードの概要

- **ME-127（SRC-9000）**：BEME Guide No. 40（2016）を主出典。ME-017 と重複させず、「アップデートで何が加わったか」が分かる内容にした：対象が111研究（2002〜2012年）に広がったこと、観察された行動変化の具体化（新しい教育上の取り組み、リーダーシップの役職、学術的成果の増加）、効果と関連する特徴への追加（教育プロジェクト、意図的なコミュニティ形成、縦断的なプログラム設計、組織からの支援）、組織レベルの変化はなお検討が少ないこと、今後の方向（職場での学習、コミュニティの育成など）。

## カード本体

```yaml
- id: ME-127
  domain: ME
  subdomain: 教育管理
  assertion:
    plain_statement_ja: 医学教育における教員育成（FD）の取り組みについて、BEME Guide No. 8（2006年、対象は2002年までの文献）の10年アップデートにあたる系統的レビュー（BEME Guide No. 40、2016年）では、2002年から2012年に発表された111件の研究が選ばれた。参加者の満足度は引き続き高く、効果的な教育実践への自信・意欲・気づきの高まりが報告された。知識とスキルの獲得、自己申告による教育行動の変化も頻繁に報告された。観察で確かめられた行動の変化としては、教育実践の向上に加えて、新しい教育上の取り組みの開始、リーダーシップの役職への就任、学術的な成果の増加が具体的に挙げられた。組織レベルの変化は、このアップデートでもなお検討されることが少なかった。効果と関連する取り組みの特徴には、根拠に基づく教育設計、関連性の高い内容、体験型の学習、フィードバックと省察に加えて、新たに教育プロジェクト、意図的なコミュニティ形成、縦断的なプログラム設計、組織からの支援が挙げられた。著者らは今後の方向として、個人の教育力の向上を超えて対象を広げること、時間をかけて続くプログラム、職場での学習、コミュニティの育成、組織的支援の確保を挙げている。
    condition:
      region: 国際
      対象: 教育者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9000
    source: 'Steinert Y, Mann K, Anderson B, Barnett BM, Centeno A, Naismith L, Prideaux D, Spencer J, Tullo E, Viggiano T, Ward H, Dolmans D. A systematic review of faculty development initiatives designed to enhance teaching effectiveness: A 10-year update: BEME Guide No. 40. Med Teach. 2016;38(8):769-786'
    doi: 10.1080/0142159X.2016.1181851
    pmid: '27420193'
    pmcid: null
    url: https://doi.org/10.1080/0142159X.2016.1181851
    source_license: © Taylor & Francis（Medical Teacher、CC表示なし）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
    id_check:
      checked_at: '2026-12-10'
      doi_resolved: true
      pmid_matched: true
      license_from_crossref: null
      notes: '書誌と抄録は出版社ページ（Taylor & Francis）と PubMed（PMID: 27420193）で確認。全文は未入手のため、主張の確認範囲は抄録まで（既存 ME-017 と同じ扱い）。出版社ページに CC・オープンアクセスの表示はなく、SRC-5121（同じ誌の No. 8）と同じく権利留保として扱った。'
  uncertainty: 数値（対象111件、対象期間2002〜2012年）は原著の抄録で確認した（全文は未確認で、本文の詳細な内訳は含んでいない）。既存の ME-017（BEME Guide No. 8、対象2002年まで）との違いは両論文の抄録の範囲で記載した。結論の文章の翻訳は転載せず、報告された効果と特徴の範囲を自作の文で記載した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-10'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-10'
    by: muse
    change: 新規作成：ME-017（BEME Guide No. 8）の補強。BEME Guide No. 40（2016）の抄録（出版社ページ・PubMed）で書誌と内容を確認した。
```

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9000 | Steinert Y, Mann K, Anderson B, Barnett BM, Centeno A, Naismith L, Prideaux D, Spencer J, Tullo E, Viggiano T, Ward H, Dolmans D. A systematic review of faculty development initiatives designed to enhance teaching effectiveness: A 10-year update: BEME Guide No. 40. Med Teach. 2016;38(8):769-786 | 10.1080/0142159X.2016.1181851 | 27420193 | © Taylor & Francis（Medical Teacher、CC表示なし） | B | RESTRICTED | ME-127 |

## 全文の確認方法（引き継ぎ）

- **BEME Guide No. 40（SRC-9000）**：出版社ページ（Taylor & Francis、https://www.tandfonline.com/doi/abs/10.1080/0142159X.2016.1181851 ）で抄録全文（Background・Methods・Findings・Conclusion）を読み、対象111件（2002〜2012年）、報告された効果、観察された行動変化、効果と関連する特徴、今後の方向を確認した。書誌（著者12名・誌名・年・巻号・ページ・オンライン公開2016-07-15）は PubMed（PMID: 27420193）でも照合した。全文（本文）は未入手のため、主張の確認範囲は抄録までとし、uncertainty にその旨を書いた（既存 ME-017 と同じ扱い）。
- **ライセンス**：出版社ページに CC・オープンアクセスの表示はなく、同じ誌の BEME Guide No. 8（SRC-5121）と同じく © Taylor & Francis の権利留保として RESTRICTED とした（事実・数値を出典明示で自分の言葉で述べる使い方は可）。登録時にレポジトリ側の照合結果が優先される。
- **重複確認**：出典マスターを DOI で検索し、本出典は未登録であることを確認した。既存の SRC-5121（BEME Guide No. 8）とは別論文のため再利用はしていない。

## 未解決事項・引き継ぎ

1. **全文の未確認**：本カードの主張は抄録の範囲に限っている。本文の詳細（研究デザインの内訳、介入の種類別の結果など）を確認したい場合は、機関アクセスで全文を取得してから追記すること。
2. **番号**：ME-127・SRC-9000 はいずれも作り手番号。登録時にレポジトリ側で重複を確認し、必要なら振り直すこと。引き継ぎ文中の番号も最終番号に合わせて直すこと。
3. **動画への反映**：本カードは動画 ME_017 v2 の根拠として作成し、原稿 ME_017_v2.json から引用済み（アップデートの場面2場面を追加）。動画の公開は本体の会話でユーザーの承認後に行う。
4. **さらに新しい文献**：FD のスコーピングレビュー（Van Schalkwyk et al., Med Teach 2024、概念整理が主題）など2016年以降の文献も存在するが、BEME 系列の直接の後継は No. 40 であり、本補強では No. 40 を採用した。2024年のスコーピングレビューは効果の系統的レビューではないため主出典にしていない。
