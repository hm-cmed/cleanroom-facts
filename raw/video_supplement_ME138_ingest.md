# ME-138 取り込み用（元：raw/video_supplement_card_ME138_addendum_20261216.md）

登録側で PMC 全文と照合。主張文は変更していない。仮出典 SRC-9111 は MO1 の予約区間と重なるため SRC-9307 に振り直した。

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9307 | Xie ZB, Cheng XY, Li XY, Zhang YF. Team based learning pedagogy enhances the education quality: a systematic review and meta-analysis. BMC Med Educ. 2025;25:580 | 10.1186/s12909-025-07175-x | 40259292 | © 2025. The Author(s).（PubMed の表示。作り手は PMC の表示で CC BY-NC-ND 4.0 と確認。PubMed の API では CC の種別が返らなかった、2026-12-16 登録時） | B | RESTRICTED | ME-138 |

## カード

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
    source_ref: SRC-9307
    source: 'Xie ZB, Cheng XY, Li XY, Zhang YF. Team based learning pedagogy enhances the education quality: a systematic review and meta-analysis. BMC Med Educ. 2025;25:580'
    doi: 10.1186/s12909-025-07175-x
    pmid: '40259292'
    pmcid: PMC12010525
    url: https://doi.org/10.1186/s12909-025-07175-x
    source_license: © 2025. The Author(s).（PubMed の表示。作り手は PMC の表示で CC BY-NC-ND 4.0 と確認。PubMed の API では CC の種別が返らなかった、2026-12-16 登録時）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 数値は PMC 全文の抄録・本文・限界の記述で確認した。事前テストの群間差は本文の数値そのもので、その解釈（もともとの差の可能性）は作り手の注意喚起であり原著の結論ではない。検索は2022年7月までで、2025年公表でも対象文献はそれ以前のもの。 登録時（2026-12-16）に PMC 全文で数値を照合した（33件、ランダム化9件、事後テスト SMD 0.96〔0.70〜1.22〕、事前テスト SMD 0.51〔0.11〜0.92〕、検索は2022年7月まで）。なお原著は、事前テストの差を「チームでの事前準備を経た後の成績の差」と解釈しており（TBL では事前の読み物の後に準備確認テストを行う）、主張文の最後の文（もともとの差の可能性）は原著と異なる読み方である。扱いは proposals/ME138_pretest_sentence_20261216.md で判断を求めている。仮出典番号 SRC-9111 は SRC-9307 に振り直した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-16'
    verifier: null
    verified_at: null
    status: draft
```
