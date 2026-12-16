# 動画補強カード納品文書・追補（ME-138、2026-12-16）

本日夕方枠 ME_023「授業なのにテストから始まる？ TBL」（公開済み 2026-12-16 https://youtube.com/shorts/IgjK8o85uQ0）の制作で、根拠カード ME-023（Fatmi 2013）が古いため最新文献で補強し、補強カードを1枚作成しました。先にお渡しした納品文書v2（未登録15枚：ME-128〜137、EB-032〜036）への追補で、これを加えると未登録は16枚になります。v2をまだClaudeへ渡していなければ一緒に、渡し済みであれば追加分として渡してください。Claudeのダブルチェック（独立検証）・受け入れ検査・レポジトリ登録をお願いします。作成側では検証していません。

## 補強カード（仮番号 ME-138、仮出典 SRC-9111）

- 作業コピー `~/workspace/video_studio/data/facts/ME.yaml` に仮番号で取り込み済み。登録時に正式カード番号・SRC番号へ振り直しが必要です（仮出典SRC-9110はME-137と重なっていたためSRC-9111に振り直し済み）。
- 主出典：Xie ZB, Cheng XY, Li XY, Zhang YF. Team based learning pedagogy enhances the education quality: a systematic review and meta-analysis. BMC Med Educ. 2025;25:580（DOI 10.1186/s12909-025-07175-x、PMID 40259292、PMCID PMC12010525）
- ライセンス：CC BY-NC-ND 4.0（PMC12010525のライセンス表示文で確認、2026-12-16）。legal_basis B、source_class RESTRICTED。
- 主張の要点：2022年7月までの検索で33件。事後テストはTBL群で高い（標準化平均差0.96、95%信頼区間0.70〜1.22）、保持・関与・満足度も高い。一方で事前準備の独力の時間が増えます。ランダム化9件・非ランダム化24件。著者の限界：非ランダム化・小規模研究によるバイアスの可能性、英語文献のみによる出版バイアスの可能性。
- 注意：事前テストでもTBL群が高かった（標準化平均差0.51）ため、カードのuncertaintyと動画説明文に「効果の大きさは割り引いて読む」旨を明記しました。この解釈は作り手の注意喚起であり原著の結論ではありません。
- 検索は2022年7月までであり、2025年公表でも対象文献はそれ以前です。Roossien 2025（Med Teach、2016〜2023年の179件の系統的レビュー）も見つけましたが、全文のライセンス確認ができていないためカード化していません。登録時に採否を判断してください。
- 動画ME_023の場面9・10がME-138（仮）に基づきます。説明文と出典行に仮番号である旨を明記済みです。登録で番号が変わったら、動画説明文・出典行のカード番号を正式番号に合わせるため、新旧対応表を返してください。

## カード本文（raw YAML、作業コピーからそのまま抜き出し）

```yaml
- id: ME-138
  domain: ME
  subdomain: ティーチング＆ラーニング
  assertion:
    plain_statement_ja: 医学教育でチーム基盤型学習（TBL）と講義型学習を比べた2025年の系統的レビュー・メタ解析では、2022年7月までの検索で33件の研究が解析された。事後テストのスコアはTBL群で高く（標準化平均差0.96、95%信頼区間0.70〜1.22）、保持・関与・満足度もTBL群で高かった。一方、学習者は読み物と事前課題に独力で取り組む時間をより多く要した。対象研究のうちランダム化研究は9件で残り24件は非ランダム化であり、著者らは非ランダム化研究や小規模研究によるバイアスの可能性、英語文献のみに限ったことによる出版バイアスの可能性を限界として挙げた。事前テストでもTBL群が高かった（標準化平均差0.51）点も、群間のもともとの差の可能性として注意が要る。
    condition:
      region: 国際
      対象: 医学教育の学習者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9111
    source: 'Xie ZB, Cheng XY, Li XY, Zhang YF. Team based learning pedagogy enhances the education quality: a systematic review and meta-analysis. BMC Med Educ. 2025;25:580'
    doi: 10.1186/s12909-025-07175-x
    pmid: '40259292'
    pmcid: PMC12010525
    url: https://doi.org/10.1186/s12909-025-07175-x
    source_license: CC BY-NC-ND 4.0（PMC12010525 のライセンス表示文で確認、2026-12-16）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: '仮番号 ME-138・仮出典 SRC-9111（レポジトリ登録時に正式番号へ振り直し）。数値は PMC 全文の抄録・本文・限界の記述で確認した。事前テストの群間差は本文の数値そのもので、その解釈（もともとの差の可能性）は作り手の注意喚起であり原著の結論ではない。検索は2022年7月までで、2025年公表でも対象文献はそれ以前のもの。'
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-16'
    verifier: null
    verified_at: null
    status: draft
```
