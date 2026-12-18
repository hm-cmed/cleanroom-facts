# Phase 3：識別子とライセンスの照合（2026-12-18、対象 EP）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：45 件（retired を除く）
- DOI を Crossref で解決：34 件
- 識別子を API で補完：6 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：2 件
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
| EP-005 | pmcid | PMC4409581 | DOI 10.1212/WNL.0000000000001487 |
| EP-007 | pmcid | PMC2924476 | DOI 10.1056/NEJMoa0902014 |
| EP-008 | pmcid | PMC2924476 | DOI 10.1056/NEJMoa0902014 |
| EP-014 | pmcid | PMC4749120 | DOI 10.5698/1535-7597-16.1.48 |
| EP-015 | pmcid | PMC7098487 | DOI 10.1056/NEJMoa1905795 |
| EP-030 | pmcid | PMC6620826 | DOI 10.1093/brain/awz134 |

## 5. unresolved

- EP-043: https://api.crossref.org/works/10.2174/1573396314666181113094047: 再試行の上限
- EP-044: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| EP-001 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EP-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EP-003 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EP-004 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EP-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EP-006 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EP-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EP-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EP-009 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EP-010 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EP-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EP-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EP-013 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EP-014 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| EP-015 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| EP-016 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EP-017 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EP-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EP-019 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EP-020 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EP-021 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EP-022 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EP-023 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EP-024 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EP-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EP-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EP-027 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| EP-028 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| EP-029 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EP-030 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| EP-031 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EP-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EP-033 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EP-034 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EP-035 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| EP-036 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| EP-037 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| EP-038 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EP-039 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| EP-040 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EP-041 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EP-042 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EP-043 | False | None | — | unresolved：https://api.crossref.org/works/10.2174/1573396314666181113094047: 再試行の上限 |
| EP-044 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi: 再試行の上限 |
| EP-045 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
