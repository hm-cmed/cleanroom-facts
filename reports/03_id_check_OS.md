# Phase 3：識別子とライセンスの照合（2026-12-18、対象 OS）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：50 件（retired を除く）
- DOI を Crossref で解決：46 件
- 識別子を API で補完：16 件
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
| OS-005 | pmcid | PMC10563586 | DOI 10.1002/acr.24180 |
| OS-006 | pmcid | PMC10563586 | DOI 10.1002/acr.24180 |
| OS-007 | pmcid | PMC10529191 | DOI 10.1136/ard-2023-224575 |
| OS-009 | pmcid | PMC12671840 | DOI 10.1002/14651858.CD005617.pub2 |
| OS-013 | pmcid | PMC3161273 | DOI 10.2337/dc11-0844 |
| OS-015 | pmcid | PMC2682407 | DOI 10.1007/s12178-008-9033-4 |
| OS-016 | pmcid | PMC2674414 | DOI 10.1186/1749-799X-4-12 |
| OS-024 | pmcid | PMC1633771 | DOI 10.1136/bmj.38961.584653.AE |
| OS-029 | pmcid | PMC6483272 | DOI 10.1002/14651858.CD007759.pub4 |
| OS-030 | pmcid | PMC6483272 | DOI 10.1002/14651858.CD007759.pub4 |
| OS-036 | pmcid | PMC2939331 | DOI 10.1007/s11999-010-1292-x |
| OS-041 | pmcid | PMC9258606 | DOI 10.1136/bmj-2022-069722 |
| OS-045 | pmcid | PMC2955707 | DOI 10.1186/1757-1146-3-21 |
| OS-046 | pmcid | PMC3528062 | DOI 10.3238/arztebl.2012.0857 |
| OS-048 | pmcid | PMC2690733 | DOI 10.1007/s11999-008-0543-6 |
| OS-049 | pmcid | PMC8287755 | DOI 10.1186/s13287-021-02478-4 |

## 5. unresolved

- OS-019: https://doi.org/ra/10.3978: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3978 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| OS-001 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OS-002 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| OS-003 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| OS-004 | False | True | — |  |
| OS-005 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OS-006 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OS-007 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| OS-008 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OS-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OS-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OS-011 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OS-012 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| OS-013 | True | True | http://creativecommons.org/licenses/by-nc-nd/3.0/ |  |
| OS-014 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OS-015 | True | True | https://creativecommons.org/licenses/by-nc/2.0 |  |
| OS-016 | True | True | http://creativecommons.org/licenses/by/2.0 |  |
| OS-017 | True | True | https://www.springer.com/tdm |  |
| OS-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OS-019 | False | None | — | unresolved：https://doi.org/ra/10.3978: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3978 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| OS-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OS-021 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OS-022 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OS-023 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| OS-024 | True | True | http://www.bmj.org/licenses/tdm/1.0/terms-and-conditions.html |  |
| OS-025 | False | True | — |  |
| OS-026 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| OS-027 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OS-028 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| OS-029 | True | True | http://onlinelibrary.wiley.com/termsAndConditions |  |
| OS-030 | True | True | http://onlinelibrary.wiley.com/termsAndConditions |  |
| OS-031 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OS-032 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OS-033 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| OS-034 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| OS-035 | True | True | http://www.springer.com/tdm |  |
| OS-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OS-037 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OS-038 | False | True | — |  |
| OS-039 | True | True | http://www.springer.com/tdm |  |
| OS-040 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| OS-041 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| OS-042 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OS-043 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OS-044 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OS-045 | True | True | https://creativecommons.org/licenses/by/2.0 |  |
| OS-046 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OS-047 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OS-048 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OS-049 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| OS-050 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
