# Phase 3：識別子とライセンスの照合（2026-12-18、対象 EY）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：58 件（retired を除く）
- DOI を Crossref で解決：50 件
- 識別子を API で補完：3 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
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
| EY-057 | pmcid | PMC5784757 | DOI 10.1016/j.ajo.2017.10.019 |
| EY-058 | pmcid | PMC10109461 | DOI 10.1097/HC9.0000000000000136 |
| EY-059 | pmcid | PMC1039895 | DOI 10.1136/bjo.66.10.676 |

## 5. unresolved

- EY-037: https://api.crossref.org/works/10.1016/S1474-4422(22)00200-9: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| EY-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EY-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-004 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-005 | False | True | — |  |
| EY-006 | False | True | — |  |
| EY-007 | False | True | — |  |
| EY-008 | False | True | — |  |
| EY-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-011 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-012 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-013 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-015 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-016 | True | True | http://www.springer.com/tdm |  |
| EY-017 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-018 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| EY-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-020 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EY-021 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-022 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-023 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| EY-024 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| EY-025 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| EY-026 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-028 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-030 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| EY-031 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EY-035 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-036 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| EY-037 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/S1474-4422(22)00200-9: 再試行の上限 |
| EY-038 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-039 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| EY-042 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-043 | True | True | http://www.springer.com/tdm |  |
| EY-044 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| EY-045 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-046 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-047 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-048 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-049 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-050 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| EY-051 | True | True | http://www.springer.com/tdm |  |
| EY-052 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-053 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-054 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-055 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EY-056 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-057 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-058 | True | True | http://creativecommons.org/licenses/by/4.0/ http://creativecommons.org/licenses/by/4.0/ |  |
| EY-059 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EY-060 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| EY-061 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EY-062 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EY-063 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
