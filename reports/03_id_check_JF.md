# Phase 3：識別子とライセンスの照合（2026-12-18、対象 JF）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：19 件（retired を除く）
- DOI を Crossref で解決：15 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：1 件
- 識別子なしで候補を出したもの：1 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| JF-007 | RESTRICTED | OPEN | http://creativecommons.org/licenses/by/2.5/ |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| — | | | なし |

## 5. unresolved

- JF-018: https://doi.org/ra/10.3205: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3205 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| JF-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JF-007 | True | True | http://creativecommons.org/licenses/by/2.5/ |  |
| JF-008 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| JF-009 | False | True | — |  |
| JF-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JF-011 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| JF-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JF-013 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| JF-014 | False | True | — |  |
| JF-015 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| JF-016 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| JF-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JF-018 | False | None | — | unresolved：https://doi.org/ra/10.3205: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3205 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| JF-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JF-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JF-002 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| JF-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JF-004 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| JF-005 | True | True | https://creativecommons.org/licenses/by/4.0/legalcode |  |
