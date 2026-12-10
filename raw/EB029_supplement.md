# 信頼区間の誤読に関する補強カード（EB-029、新規1件）

動画 EB_004（95%信頼区間は「幅」を見る？ 精確さの読み方）の根拠カード EB-015（Gardner & Altman 1986）は、「95%信頼区間には真値が95%の確率で含まれる」という読み方の是非など解釈の細部を、主出典の範囲を超えるため意図的に扱っていなかった。その解釈の細部を担う補強カードとして、Greenland et al. 2016（信頼区間を含む25項目の誤読の整理）を主出典とする1枚を新規作成した。

番号の根拠は次のとおり。

- カード番号 EB-029：EB 章の登録済みは EB-028 まで（第2陣の登録結果、2026-12-09）で、EB-029 は未使用の次の番号である。
- 出典番号 SRC-5537：第2陣の納品ファイル（EB2_evidence_methods.md）で「SRC-5537〜5599 は未使用」と明記された範囲の先頭。割り当て前に出典マスター（sources.yaml）と第1陣・第2陣の納品分を DOI（10.1007/s10654-016-0149-3）と PMID（27209009）で照合し、既存登録がないことを確認した。
- ライセンスは原典の実際の表示で確かめた。PMC4877414 の Open Access 表示（© The Author(s) 2016、Creative Commons Attribution 4.0 International License）により CC BY 4.0・OPEN とした。
- 主張文の各文は全文（PMC4877414）で確かめた範囲だけを書き、結論文の翻訳転載はしていない。数値は論文の項目番号（第19〜23項目）のみで、主張文には効果量などの数値は入れていない。
- 独立検証の記録は EB_CI_misinterpretation_verification.md に分けて残した。

## 1. 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-5537 | Greenland S, Senn SJ, Rothman KJ, Carlin JB, Poole C, Goodman SN, Altman DG. Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. Eur J Epidemiol. 2016;31(4):337-350 | 10.1007/s10654-016-0149-3 | 27209009 | CC BY 4.0（© The Author(s) 2016、PMC4877414 の Open Access 表示） | B | OPEN | EB-029 |

## 2. 事実カード（YAML）

```yaml
- id: EB-029
  domain: EB
  subdomain: EBMの基礎
  assertion:
    plain_statement_ja: 信頼区間の読み方には、p値・信頼区間・検出力についての25項目の誤読を整理した論文が挙げる、典型的な誤りがある。第一に、「報告された95%信頼区間には、真の効果の大きさが95%の確率で含まれている」という読み方は誤りである。報告された個々の区間は真値を含むか含まないかのどちらかであり、95%とは、計算の前提がすべて正しい場合に、同じ手順で多数の研究から区間を繰り返し計算したときに真値を含む割合を指す。被覆の確率は区間の列についての性質であり、個々の区間についての確率ではない。第二に、区間の内外でデータとの両立の程度がくっきり分かれるわけではない。区間の中の値同士でも両立の程度は大きく異なり、点推定がデータと最も両立する。区間の外にある値が、データによって反証された・除外されたと言い切ることも誤りである。第三に、2つの信頼区間が重なっていても、両者の差の検定では有意になることがあり、区間の重なり具合で差の有無を判断してはならない。第四に、推定の精確さは区間の幅そのもので測るものであり、帰無値（効果なしの値）を含むかどうかで測るものではない。帰無値を外していても幅の広い区間より、帰無値を含んでいても幅の狭い区間の方が精確なことがある。第五に、観察された1つの区間に、将来の研究の推定値の95%が入るという予測も誤りである。
    condition:
      region: 国際
      対象: 医療者・研究者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-5537
    source: 'Greenland S, Senn SJ, Rothman KJ, Carlin JB, Poole C, Goodman SN, Altman DG. Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. Eur J Epidemiol. 2016;31(4):337-350'
    doi: 10.1007/s10654-016-0149-3
    pmid: '27209009'
    pmcid: PMC4877414
    url: https://doi.org/10.1007/s10654-016-0149-3
    source_license: CC BY 4.0（© The Author(s) 2016、PMC4877414 の Open Access 表示：Creative Commons Attribution 4.0 International License）
    legal_basis: B
    source_class: OPEN
    corroboration: Gardner & Altman 1986（SRC-5518、根拠カード EB-015 の主出典）は、信頼区間を標本データと両立する値の範囲として提示し、区間の幅が精確さを表すことを示している。本カードは、その EB-015 が解釈の細部として範囲外に置いていた誤読の整理を担う。
  uncertainty: 全文は PMC4877414 で確認した。本カードは、論文の25項目の誤読リストのうち信頼区間に関する項目（第19〜23項目）と、信頼区間の定義の説明（被覆確率は区間の列の性質であること、区間内の値の両立の程度は一様でないこと）に基づく。p値そのものや検出力の誤読（第1〜18・24・25項目）は本カードの範囲外とした。結論文の翻訳転載はせず、誤読とその否定を自作の文で記載した。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-10'
    verifier: null
    verified_at: null
    status: draft
```

## 3. 引き継ぎ

- 本カードは動画 EB_004 v2（誤読の場面を追加した作り直し版）の根拠として作成した。動画原稿は EB_004_v2.json、根拠カードは EB-015 と EB-029 の2枚である。
- 未解決事項：なし。ライセンス（CC BY 4.0）は原典の表示で確認済み。
