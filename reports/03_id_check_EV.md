# Phase 3：識別子とライセンスの照合（2026-12-18、対象 EV）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：31 件（retired を除く）
- DOI を Crossref で解決：13 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：3 件
- 識別子なしで候補を出したもの：1 件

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

- EV-009: https://doi.org/ra/10.3205: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3205 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))
- EV-017: https://api.crossref.org/works/10.1016/j.burns.2021.10.007: 再試行の上限
- EV-019: https://api.crossref.org/works/10.1542/peds.2014-0057: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| EV-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-004 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| EV-005 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| EV-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EV-008 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-009 | False | None | — | unresolved：https://doi.org/ra/10.3205: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3205 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| EV-010 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| EV-011 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| EV-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EV-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EV-014 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EV-015 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EV-017 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/j.burns.2021.10.007: 再試行の上限 |
| EV-018 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| EV-019 | False | None | — | unresolved：https://api.crossref.org/works/10.1542/peds.2014-0057: 再試行の上限 |
| EV-020 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EV-021 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-022 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-023 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EV-025 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| EV-026 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-027 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| EV-028 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-029 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-030 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EV-031 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
