# Phase 3：識別子とライセンスの照合（2026-12-18、対象 SD）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：61 件（retired を除く）
- DOI を Crossref で解決：53 件
- 識別子を API で補完：1 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：3 件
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
| SD-022 | pmcid | PMC5424392 | DOI 10.1186/s13023-017-0639-8 |

## 5. unresolved

- SD-023: https://api.crossref.org/works/10.1016/j.arr.2016.03.002: 再試行の上限
- SD-060: https://doi.org/ra/10.14924: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.14924 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))
- SD-061: https://doi.org/ra/10.14924: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.14924 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| SD-001 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| SD-002 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| SD-003 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SD-004 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SD-005 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-006 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-007 | True | None | http://creativecommons.org/licenses/by/4.0/ | PubMed に DOI の登録なし（PMID なし） |
| SD-008 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-009 | True | None | http://creativecommons.org/licenses/by/4.0/ | PubMed に DOI の登録なし（PMID なし） |
| SD-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-014 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| SD-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-016 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| SD-017 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-018 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-020 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SD-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-023 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/j.arr.2016.03.002: 再試行の上限 |
| SD-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-027 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SD-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-029 | False | True | — |  |
| SD-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-032 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-033 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-034 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-035 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| SD-036 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| SD-037 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| SD-038 | False | True | — |  |
| SD-039 | False | True | — |  |
| SD-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-041 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| SD-042 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-043 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-044 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SD-045 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SD-046 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-047 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SD-048 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SD-049 | True | True | http://www.springer.com/tdm |  |
| SD-050 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-051 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-052 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-053 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SD-054 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-055 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-056 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SD-057 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SD-058 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| SD-059 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SD-060 | False | None | — | unresolved：https://doi.org/ra/10.14924: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.14924 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| SD-061 | False | None | — | unresolved：https://doi.org/ra/10.14924: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.14924 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
