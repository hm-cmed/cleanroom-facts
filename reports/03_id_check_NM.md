# Phase 3：識別子とライセンスの照合（2026-12-18、対象 NM）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：27 件（retired を除く）
- DOI を Crossref で解決：18 件
- 識別子を API で補完：10 件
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
| NM-003 | pmcid | PMC7884987 | DOI 10.1212/WNL.0000000000011124 |
| NM-004 | pmcid | PMC7884987 | DOI 10.1212/WNL.0000000000011124 |
| NM-005 | pmcid | PMC5189669 | DOI 10.1056/NEJMoa1602489 |
| NM-010 | pmcid | PMC5736307 | DOI 10.1136/annrheumdis-2017-211468 |
| NM-014 | pmcid | PMC7003613 | DOI 10.1002/14651858.CD003279.pub3 |
| NM-016 | pmcid | PMC5869704 | DOI 10.1016/S1474-4422(18)30024-3 |
| NM-018 | pmcid | PMC7251505 | DOI 10.1001/jamaneurol.2020.1264 |
| NM-019 | pmcid | PMC6294540 | DOI 10.1212/CPJ.0000000000000531 |
| NM-020 | pmcid | PMC6814415 | DOI 10.1212/CPJ.0000000000000646 |
| NM-021 | pmcid | PMC5867231 | DOI 10.1002/mus.26009 |

## 5. unresolved

- NM-022: https://doi.org/ra/10.36185: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.36185 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| NM-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NM-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NM-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NM-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NM-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NM-006 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NM-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NM-008 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NM-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NM-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NM-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NM-012 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NM-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NM-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NM-015 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NM-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NM-017 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NM-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NM-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NM-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NM-021 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NM-022 | False | None | — | unresolved：https://doi.org/ra/10.36185: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.36185 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| NM-023 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NM-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NM-025 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| NM-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NM-027 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
