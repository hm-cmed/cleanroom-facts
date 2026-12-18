# Phase 3：識別子とライセンスの照合（2026-12-18、対象 VA）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：19 件（retired を除く）
- DOI を Crossref で解決：15 件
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
| VA-006 | pmcid | PMC3137658 | DOI 10.1056/NEJMoa0909905 |
| VA-009 | pmcid | PMC3298664 | DOI 10.1136/annrheumdis-2011-200329 |
| VA-013 | pmcid | PMC12323812 | DOI 10.1002/art.41776 |

## 5. unresolved

- VA-019: https://doi.org/ra/10.24509: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.24509 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| VA-001 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| VA-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VA-003 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| VA-004 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| VA-005 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| VA-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VA-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VA-008 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| VA-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VA-010 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| VA-011 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| VA-012 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VA-013 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| VA-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VA-015 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| VA-016 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| VA-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VA-018 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| VA-019 | False | None | — | unresolved：https://doi.org/ra/10.24509: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.24509 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
