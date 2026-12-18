# Phase 3：識別子とライセンスの照合（2026-12-18、対象 RE）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：31 件（retired を除く）
- DOI を Crossref で解決：25 件
- 識別子を API で補完：1 件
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
| RE-029 | pmcid | PMC7182575 | DOI 10.1038/s41433-020-0825-0 |

## 5. unresolved

- RE-021: https://api.crossref.org/works/10.1128/CMR.00113-16: 再試行の上限
- RE-030: https://doi.org/ra/10.3980: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3980 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| RE-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RE-002 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RE-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RE-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RE-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RE-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RE-007 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RE-008 | False | True | — |  |
| RE-009 | False | True | — |  |
| RE-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RE-011 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RE-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RE-013 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| RE-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RE-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RE-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RE-017 | True | True | http://creativecommons.org/licenses/by/2.0 |  |
| RE-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RE-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RE-020 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| RE-021 | False | None | — | unresolved：https://api.crossref.org/works/10.1128/CMR.00113-16: 再試行の上限 |
| RE-022 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RE-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RE-024 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| RE-025 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| RE-026 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RE-027 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RE-028 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RE-029 | True | True | https://www.springer.com/tdm |  |
| RE-030 | False | None | — | unresolved：https://doi.org/ra/10.3980: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3980 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| RE-031 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
