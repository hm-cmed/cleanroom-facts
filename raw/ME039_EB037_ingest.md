# ME_039・EB_037 補強カード 取り込み用（元：raw/ME039_EB037_supplement_20270102.md）

登録側で照合。主張文は変更していない。

## ID と欠番

- ME-219・EB-067・SRC-9540・SRC-9541 は、登録済みの番号と重ならないことを確かめ、そのまま使う。欠番はなし。

## 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9540 | Wei H, Sheng N, Wang X, Zhang Z. Enhancing Practical Skills in Medical Education: Evaluating the Efficacy of Virtual Simulation Teaching Through Kolb's Experiential Learning Model. Adv Med Educ Pract. 2025;16:1129-1139 | 10.2147/AMEP.S532677 | 40612518 | CC BY-NC 4.0（PMC12223266） | B | RESTRICTED | ME-219 |
| SRC-9541 | Linden A. Accounting for Regression to the Mean When Planning Single-Arm Pre-Post Clinical Studies. J Eval Clin Pract. 2026;32(8):e70769 | 10.1111/jep.70769 | 43116837 | CC BY 4.0（PMC13822349・Crossref） | B | OPEN | EB-067 |

## カード

```yaml
- id: ME-219
  domain: ME
  subdomain: ティーチング＆ラーニング
  assertion:
    plain_statement_ja: Kolbの経験学習モデルに基づくバーチャルシミュレーション教育を、従来型の教え方と比べた研究（Weiら、2025年）では、医学部の学部生527人が対象となり、従来群264人とモデルに基づく群263人に無作為に割り付けられた。一次救命処置の訓練で、モデルに基づく群は実技の評価と自己評価のいずれでも従来群より成績が良く、授業への満足も高かったと報告された。
    condition:
      region: 国際
      対象: 教育者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9540
    source: 'Wei H, Sheng N, Wang X, Zhang Z. Enhancing Practical Skills in Medical Education: Evaluating the Efficacy of Virtual Simulation Teaching Through Kolb''s Experiential Learning Model. Adv Med Educ Pract. 2025;16:1129-1139'
    doi: 10.2147/AMEP.S532677
    pmid: '40612518'
    pmcid: PMC12223266
    url: https://doi.org/10.2147/AMEP.S532677
    source_license: CC BY-NC 4.0（PMC12223266 の実表示で確認）
    legal_basis: B
    source_class: RESTRICTED
    corroboration: null
  uncertainty: 単一施設・単一の訓練（一次救命処置）での1件の研究であり、経験学習モデル一般の効果を確立するものではない。登録側の照合（2027-01-02）：対象527人（従来群264人・モデル群263人）、実技と自己評価で有意に優れた（P<0.01）こと、授業への満足が高かったことをPubMed抄録で、訓練が一次救命処置であることをPMC全文で確認。ライセンスはPMC12223266の表示でCC BY-NC 4.0（CrossrefのlicenseはCC BY-NC 3.0と表示が食い違うが、いずれもRESTRICTED）。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2027-01-02'
    verifier: null
    verified_at: null
    status: draft
- id: EB-067
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: 対照群のない前後比較の研究で、開始時の値が極端な人を集めた場合に、平均への回帰で見込まれる改善分を、計画の段階で見積もる方法が提案された（Linden、2026年）。見込まれる変化の総量を、平均への回帰による分と介入による分に分けて考えることで、必要な対象者数を見積もれる。平均への回帰を無視すると、必要な対象者数を大きく少なく見積もるおそれがあるとされた。方法は Stata のコマンドとして無償で提供された。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9541
    source: Linden A. Accounting for Regression to the Mean When Planning Single-Arm Pre-Post Clinical Studies. J Eval Clin Pract. 2026;32(8):e70769
    doi: 10.1111/jep.70769
    pmid: '43116837'
    pmcid: PMC13822349
    url: https://doi.org/10.1111/jep.70769
    source_license: CC BY 4.0（PMC13822349 の実表示で確認）
    legal_basis: B
    source_class: OPEN
    corroboration: null
  uncertainty: 連続量のアウトカムを、開始時の基準値で選んだ単群の前後比較に限る方法であり、対照群のある研究の解析法ではない。登録側の照合（2027-01-02）：変化を平均への回帰の分と介入の分に分ける方法、平均への回帰を無視すると必要な対象者数を大きく少なく見積もりうること、Stata のコマンド power onemean_rtm として無償で提供されることをPubMed抄録とPMC全文で確認。ライセンスはPMC13822349の表示とCrossrefのlicense欄でCC BY 4.0。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2027-01-02'
    verifier: null
    verified_at: null
    status: draft
```
