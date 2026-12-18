# Phase 3：識別子とライセンスの照合（2026-12-18、対象 JS）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：9 件（retired を除く）
- DOI を Crossref で解決：7 件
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

- JS-009: https://doi.org/ra/10.22038: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.22038 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| JS-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JS-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JS-005 | True | True | http://www.springer.com/tdm |  |
| JS-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JS-007 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| JS-008 | False | True | — |  |
| JS-009 | False | None | — | unresolved：https://doi.org/ra/10.22038: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.22038 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| JS-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JS-003 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
