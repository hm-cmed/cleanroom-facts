# Phase 3：識別子とライセンスの照合（2026-12-18、対象 HS）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：35 件（retired を除く）
- DOI を Crossref で解決：30 件
- 識別子を API で補完：5 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：0 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| HS-009 | OPEN | RESTRICTED | http://www.springer.com/tdm |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| HS-003 | pmcid | PMC13696133 | DOI 10.1182/bloodadvances.2026021269 |
| HS-005 | pmcid | PMC10615956 | DOI 10.1007/s12185-023-03657-0 |
| HS-025 | pmcid | PMC7805326 | DOI 10.1182/bloodadvances.2020003264 |
| HS-026 | pmcid | PMC7327664 | DOI 10.3324/haematol.2019.230771 |
| HS-027 | pmcid | PMC7327664 | DOI 10.3324/haematol.2019.230771 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| HS-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HS-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HS-005 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| HS-006 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| HS-007 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| HS-008 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| HS-009 | True | True | http://www.springer.com/tdm |  |
| HS-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-011 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| HS-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HS-015 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| HS-016 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| HS-017 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| HS-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HS-019 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| HS-020 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HS-021 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| HS-022 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| HS-023 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| HS-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-028 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| HS-029 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| HS-030 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| HS-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-033 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HS-034 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| HS-035 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
