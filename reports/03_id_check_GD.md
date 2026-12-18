# Phase 3：識別子とライセンスの照合（2026-12-18、対象 GD）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：98 件（retired を除く）
- DOI を Crossref で解決：84 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：4 件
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

- GD-055: https://api.crossref.org/works/10.1016/S0140-6736(21)00797-2: 再試行の上限
- GD-089: https://doi.org/ra/10.11280: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.11280 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))
- GD-090: https://doi.org/ra/10.11280: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.11280 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))
- GD-091: https://doi.org/ra/10.11280: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.11280 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| GD-001 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-002 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-003 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-004 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-005 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-006 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-007 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-008 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-009 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-010 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-011 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-012 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-013 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-014 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-015 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-016 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-017 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-018 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-019 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-020 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-021 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-022 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-023 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-024 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-025 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-026 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-027 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-028 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-029 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-030 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-031 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-032 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-033 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| GD-034 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| GD-035 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-036 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-037 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-038 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-039 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-040 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-041 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-042 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-043 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-044 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-045 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-046 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-047 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-048 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-049 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-050 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-051 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-052 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-053 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-054 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-055 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/S0140-6736(21)00797-2: 再試行の上限 |
| GD-056 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GD-057 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| GD-058 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-059 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-060 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-061 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-062 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-063 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-064 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-065 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-066 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-067 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-068 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-069 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GD-070 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-071 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GD-072 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| GD-074 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-075 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-076 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-077 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-078 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-079 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-080 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GD-081 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| GD-082 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| GD-083 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| GD-084 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GD-085 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GD-086 | False | True | — |  |
| GD-087 | False | True | — |  |
| GD-088 | False | True | — |  |
| GD-089 | False | None | — | unresolved：https://doi.org/ra/10.11280: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.11280 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| GD-090 | False | None | — | unresolved：https://doi.org/ra/10.11280: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.11280 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| GD-091 | False | None | — | unresolved：https://doi.org/ra/10.11280: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.11280 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| GD-092 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GD-093 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GD-094 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GD-095 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GD-096 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GD-097 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GD-098 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GD-099 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
