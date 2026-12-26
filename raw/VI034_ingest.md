# VI-034 取り込み用（元：raw/MEAS001_VI034_rev2_20261226.md）

登録側で照合。主張文は作り手の rev2 のまま。登録は三原の指示（2026-12-26）による。

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9454 | 国立健康危機管理研究機構 感染症情報提供サイト. 麻しん（詳細版）. 2024年8月23日改訂 | — | — | Copyright © JIHS. All Rights Reserved.（利用規約の確認まで RESTRICTED、2026-12-26 三原の決定） | B | RESTRICTED | VI-034 |
| SRC-9455 | 厚生労働省. 感染症法に基づく医師の届出のお願い 24 麻しん（届出基準） | — | — | 政府標準利用規約（厚生労働省ホームページ） | B | GOV_JP | VI-034 |

## カード

```yaml
- id: VI-034
  domain: VI
  subdomain: 麻疹
  assertion:
    plain_statement_ja: 麻疹では、皮膚の発疹に先だって、口の中に特徴的な所見が現れる。頬の内側の粘膜のうち奥歯に面した部分に、直径1mmほどの白い小さな点ができ、周囲の粘膜は赤みを帯びる。この所見がコプリック斑である。現れるのは発疹の1～2日前で、発疹が出てから2日を過ぎる頃までには消えてしまう。麻疹に特有の所見として診断の手がかりになるが、感染症法の届出に必要な臨床症状（麻しんに特徴的な発疹、発熱、咳嗽・鼻汁・結膜充血などのカタル症状）には含まれていない。
    condition:
      region: 日本
      対象: 小児・成人
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9454
    source: 国立健康危機管理研究機構 感染症情報提供サイト. 麻しん（詳細版）. 2024年8月23日改訂.
    doi: null
    pmid: null
    pmcid: null
    url: https://id-info.jihs.go.jp/infectious-diseases/measles/detail/index.html
    source_license: Copyright © JIHS. All Rights Reserved.（出典ページの表示。CC等の明示ライセンス表示は確認できなかった）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: 事実項目ごとに複数出典で照合した（事実表は raw/MEAS001_VI034_rev2_20261226.md に記載）。届出に必要な臨床症状が発疹・発熱・カタル症状の3項目でコプリック斑を含まないことは、厚生労働省「感染症法に基づく医師の届出のお願い 24 麻しん」（届出基準、SRC-9455）で確認した。出現時期・場所・色と形・診断上の位置づけは、CDC Pink Book 第13章 Measles、CDC 症状ページと PHIL 画像説明、WHO Measles fact sheet でも照合した。大きさ（約1mm）と消失時期は、東京都の麻しん報道発表資料と国立感染症研究所感染症情報センター「麻疹の現状と今後の麻疹対策について」（厚生労働省審議会資料）でも確認したが、いずれも国内公的資料で主出典と同系統の記述である。
  uncertainty: 初版の主張文は原典の文章をほぼそのまま写している疑いを登録側から指摘され、登録が見送られたため、2026-12-26に事実表（項目ごとの複数出典照合）から主張文を書き直した。主出典（国立健康危機管理研究機構）の source_class は、本人の決定（2026-12-26、選択肢B）により、利用規約を確かめるまで RESTRICTED とした。数値と方向性だけを自作の文で使う扱いであり、利用規約の確認結果によっては登録時に区分の見直しが要る。事実表のうち「大きさ（約1mm）」と「消失時期（発疹後2日を過ぎる頃まで）」は、数値・時期を明記する出典が国内公的資料に限られ、その一部は主出典と同系統の記述である（CDC・WHOは大きさを tiny／punctate と定性的に述べるにとどまる）。コプリック斑がみられる頻度（割合）は照合した出典に一定の記載がなく、主張に入れていない。 登録時（2026-12-26）に、主張文と元の解説文の一致が短い語句（最長8字）にとどまることを確かめた。届出に必要な臨床症状の3項目は、自治体が掲載する厚生労働省の届出基準で照合した。厚生労働省の届出基準（SRC-9455）は裏づけとして登録した。
  curriculum:
    kokushi: 医学各論 Ⅻ-1-A-④（麻疹、a）
    core_curriculum: 'PS-03-03-16 (id: JkxnuVc)；TBL-01-00-610 (id: JlvnmZI)'
  publication_info:
    created: '2026-12-26'
    verifier: null
    verified_at: null
    status: draft
```
