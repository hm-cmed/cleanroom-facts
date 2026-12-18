# Phase 3：識別子とライセンスの照合（2026-12-18、対象 SK）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：37 件（retired を除く）
- DOI を Crossref で解決：33 件
- 識別子を API で補完：0 件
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
| — | | | なし |

## 5. unresolved

- SK-034: https://doi.org/ra/10.14924: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.14924 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| SK-001 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SK-002 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SK-003 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SK-004 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SK-005 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| SK-006 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| SK-007 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| SK-010 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| SK-011 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| SK-012 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| SK-014 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| SK-015 | True | True | http://www.springer.com/tdm |  |
| SK-016 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SK-017 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SK-018 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SK-019 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SK-020 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| SK-021 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| SK-022 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| SK-023 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| SK-024 | True | True | http://creativecommons.org/licenses/by/2.0 |  |
| SK-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SK-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SK-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SK-028 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SK-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SK-030 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SK-031 | False | True | — |  |
| SK-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SK-033 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| SK-034 | False | None | — | unresolved：https://doi.org/ra/10.14924: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.14924 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| SK-035 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| SK-036 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SK-037 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SK-038 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| SK-039 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| SK-040 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
