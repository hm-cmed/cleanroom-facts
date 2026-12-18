# Phase 3：識別子とライセンスの照合（2026-12-18、対象 GN）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：41 件（retired を除く）
- DOI を Crossref で解決：40 件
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

- GN-035: https://api.crossref.org/works/10.1007/s10157-021-02160-2: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| GN-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-002 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GN-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-004 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GN-005 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GN-006 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GN-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-009 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| GN-010 | True | True | http://creativecommons.org/licenses/by/4.0 |  |
| GN-011 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GN-012 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GN-013 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| GN-014 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GN-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-016 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GN-017 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| GN-018 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| GN-019 | True | True | http://creativecommons.org/licenses/by-nc-nd/3.0/ |  |
| GN-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-021 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GN-022 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GN-023 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GN-024 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GN-025 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GN-026 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GN-027 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| GN-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-033 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| GN-034 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GN-035 | False | None | — | unresolved：https://api.crossref.org/works/10.1007/s10157-021-02160-2: 再試行の上限 |
| GN-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-037 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-038 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-039 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GN-041 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
