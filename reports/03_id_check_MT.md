# Phase 3：識別子とライセンスの照合（2026-12-18、対象 MT）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：36 件（retired を除く）
- DOI を Crossref で解決：32 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
- 識別子なしで候補を出したもの：3 件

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

- MT-019: https://doi.org/ra/10.15167: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.15167 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| MT-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-004 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| MT-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-008 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| MT-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-010 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| MT-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-012 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| MT-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| MT-015 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| MT-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-019 | False | None | — | unresolved：https://doi.org/ra/10.15167: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.15167 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| MT-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-021 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| MT-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| MT-025 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| MT-026 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| MT-027 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| MT-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-031 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| MT-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-033 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| MT-034 | True | True | http://www.springer.com/tdm |  |
| MT-036 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| MT-037 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| MT-038 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-039 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| MT-040 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| MT-041 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MT-042 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
