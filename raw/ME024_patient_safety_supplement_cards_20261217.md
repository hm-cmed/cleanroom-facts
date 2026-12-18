# ME_024（WHO患者安全カリキュラムガイド）補強カード納品文書（2026-12-17）

夕方枠 ME_024「患者安全は全職種で同じ教材で学ぶ？ WHO患者安全カリキュラムガイド」の根拠カード ME-024（WHO 2011）が古いため、本人の指示で最新情報を確認し、補強カードを2枚作成した。Claude のダブルチェック（独立検証）・受け入れ検査・レポジトリ登録をお願いする。作成側では検証していない。

## 最新情報の確認結果

- WHO サイトでは現行のカリキュラムガイドとして 2011年多職種版が案内されている（2026-12-17確認）。
- ただし WHO の2025年進捗報告（第78回世界保健総会 A78/34 Rev.1 第58項）で、患者安全を学部・卒後教育カリキュラムに組み込んだ国は約20%にとどまること、WHO事務局が WHOアカデミーの患者安全基礎課程を開発中であり、患者安全カリキュラムガイドの改訂を進めていることが示された。改訂版の公表時期は示されていない。
- 2026年の比較レビュー（Eloranta et al.）では、WHOガイドと高所得地域の4モデルに共通する核（安全文化、システム思考、チームワーク、コミュニケーション、リスク管理、ヒューマンファクターズ、継続的な学習）が確認された一方、WHOガイドは現在の医療環境に合わせた更新が必要と指摘された。

## 補強カード1（仮番号 ME-139、仮出典 SRC-9112）

- 作業コピー `~/workspace/video_studio/data/facts/ME.yaml` に仮番号で取り込み済み。登録時に正式カード番号・SRC番号へ振り直しが必要。
- 主出典：World Health Organization. Progress reports: Report by the Director-General. Seventy-eighth World Health Assembly, A78/34 Rev.1. 2025（https://apps.who.int/gb/ebwha/pdf_files/WHA78/A78_34Rev1-en.pdf）
- ライセンス：未確認（仮）。legal_basis B、source_class RESTRICTED（仮）。登録時に WHO文書の権利表示を実際の表示で確認すること。
- 主張の要点：組み込みは約20%の国にとどまる。WHOはアカデミー基礎課程を開発中、カリキュラムガイドを改訂中。

## 補強カード2（仮番号 ME-140、仮出典 SRC-9113）

- 作業コピーに仮番号で取り込み済み。登録時に正式番号へ振り直しが必要。
- 主出典：Eloranta S, Ketola S, Ikonen T. Integration of patient safety into educational curricula and continuing professional training - comparison of patient safety competency models. Front Health Serv. 2026;6:1757601（DOI 10.3389/frhs.2026.1757601）
- ライセンス：CC BY（Frontiers 記事ページのライセンス表示文で確認、2026-12-17）。legal_basis B、source_class OPEN。
- 主張の要点：共通の核は安全文化・システム思考・チームワーク・コミュニケーション・リスク管理・ヒューマンファクターズ・継続的な学習。WHOガイドは概念的には堅固だが現在の医療環境に合わせた更新が必要。比較対象は高所得地域のモデルである点に注意。

## 動画との対応

- ME_024 v2（レビュー待ち、未公開）：場面11・12が ME-139（仮）、場面13・14が ME-140（仮）に基づく。説明文と出典行に仮番号である旨を明記済み。
- 登録で番号が変わったら、動画説明文・出典行のカード番号を正式番号に合わせること。

## 未登録バックログの確認

- ME-128〜138、EB-032〜036 等の仮番号カードは依然レポジトリ登録前（各キュー・納品文書v2と追補に記録済み）。本カード ME-139・ME-140 も同じく未登録として扱い、未登録は18枚になる。

## カード本体（YAML全文）

以下は作業コピー `~/workspace/video_studio/data/facts/ME.yaml` にある該当カードのYAMLブロック全文を、そのまま（要約・抜粋・改変なし）で埋め込んだものです。Claude側はこの納品文書だけでダブルチェック→受け入れ検査→登録に進めます。

### ME-139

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
    source_ref: SRC-9112
    source: 'World Health Organization. Progress reports: Report by the Director-General. Seventy-eighth World Health Assembly, A78/34 Rev.1. 2025'
    doi: null
    pmid: null
    pmcid: null
    url: https://apps.who.int/gb/ebwha/pdf_files/WHA78/A78_34Rev1-en.pdf
    source_license: 未確認（仮。WHO文書の権利表示を登録時に実際の表示で確認すること）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '仮番号 ME-139・仮出典 SRC-9112（レポジトリ登録時に正式番号へ振り直し）。約20%と改訂中であることは同報告の患者安全の節（第58項）で確認した。ライセンスは未確認のため仮に RESTRICTED とした。改訂版の公表時期は同報告に示されていない。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-17'
    verifier: null
    verified_at: null
    status: draft
```

### ME-140

```yaml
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
    source_ref: SRC-9113
    source: 'Eloranta S, Ketola S, Ikonen T. Integration of patient safety into educational curricula and continuing professional training - comparison of patient safety competency models. Front Health Serv. 2026;6:1757601'
    doi: 10.3389/frhs.2026.1757601
    pmid: null
    pmcid: null
    url: https://doi.org/10.3389/frhs.2026.1757601
    source_license: CC BY（Frontiers の記事ページのライセンス表示文で確認、2026-12-17）
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: '仮番号 ME-140・仮出典 SRC-9113（レポジトリ登録時に正式番号へ振り直し）。比較対象は高所得地域のモデルであり、低・中所得国への一般化には注意が要る。共通領域は抄録、更新の必要性は本文の比較分析で確認した。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-17'
    verifier: null
    verified_at: null
    status: draft
```
