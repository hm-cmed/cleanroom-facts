# Phase 3：識別子とライセンスの照合（2026-12-18、対象 NI）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：30 件（retired を除く）
- DOI を Crossref で解決：22 件
- 識別子を API で補完：7 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：0 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| — | | | なし |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| NI-005 | pmcid | PMC2759336 | DOI 10.1093/brain/awp191 |
| NI-014 | pmcid | PMC11526416 | DOI 10.1016/S1473-3099(23)00731-4 |
| NI-015 | pmcid | PMC11526416 | DOI 10.1016/S1473-3099(23)00731-4 |
| NI-022 | pmcid | PMC10251269 | DOI 10.5312/wjo.v14.i5.275 |
| NI-027 | pmcid | PMC5066574 | DOI 10.1016/S1474-4422(15)00401-9 |
| NI-028 | pmcid | PMC5066574 | DOI 10.1016/S1474-4422(15)00401-9 |
| NI-029 | pmcid | PMC3563251 | DOI 10.1016/S1474-4422(12)70310-1 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| NI-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NI-002 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| NI-003 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NI-004 | True | True | https://www.liebertpub.com/nv/resources-tools/text-and-data-mining-policy/121/ |  |
| NI-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NI-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NI-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NI-008 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NI-009 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NI-010 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NI-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NI-012 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NI-013 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NI-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NI-015 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NI-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NI-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NI-018 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| NI-019 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| NI-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NI-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NI-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NI-023 | False | True | — |  |
| NI-024 | False | True | — |  |
| NI-025 | False | True | — |  |
| NI-026 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| NI-027 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NI-028 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NI-029 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NI-030 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
