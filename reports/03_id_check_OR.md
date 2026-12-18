# Phase 3：識別子とライセンスの照合（2026-12-18、対象 OR）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：44 件（retired を除く）
- DOI を Crossref で解決：38 件
- 識別子を API で補完：2 件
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
| OR-020 | pmcid | PMC7944998 | DOI 10.1038/s41572-020-00224-3 |
| OR-021 | pmcid | PMC7944998 | DOI 10.1038/s41572-020-00224-3 |

## 5. unresolved

- OR-042: https://doi.org/ra/10.3205: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3205 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| OR-001 | True | True | http://doi.wiley.com/10.1002/tdm_license_1.1 |  |
| OR-002 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OR-003 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| OR-004 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0 |  |
| OR-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-006 | True | True | http://doi.wiley.com/10.1002/tdm_license_1.1 |  |
| OR-007 | True | True | http://doi.wiley.com/10.1002/tdm_license_1.1 |  |
| OR-008 | True | True | http://doi.wiley.com/10.1002/tdm_license_1.1 |  |
| OR-009 | True | True | http://doi.wiley.com/10.1002/tdm_license_1.1 |  |
| OR-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-011 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OR-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-015 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| OR-016 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| OR-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-018 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| OR-019 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OR-020 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| OR-021 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| OR-022 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OR-023 | True | True | http://doi.wiley.com/10.1002/tdm_license_1.1 |  |
| OR-024 | False | True | — |  |
| OR-025 | False | True | — |  |
| OR-026 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OR-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-028 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| OR-029 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| OR-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-031 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OR-032 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OR-033 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| OR-034 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OR-035 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| OR-036 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| OR-037 | False | True | — |  |
| OR-038 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-039 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OR-041 | False | True | — |  |
| OR-042 | False | None | — | unresolved：https://doi.org/ra/10.3205: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3205 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| OR-043 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| OR-044 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
