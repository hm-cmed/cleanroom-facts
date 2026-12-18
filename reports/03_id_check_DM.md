# Phase 3：識別子とライセンスの照合（2026-12-18、対象 DM）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：40 件（retired を除く）
- DOI を Crossref で解決：40 件
- 識別子を API で補完：2 件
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
| DM-003 | pmcid | PMC4020724 | DOI 10.1111/j.2040-1124.2010.00074.x |
| DM-006 | pmcid | PMC11635034 | DOI 10.2337/dc25-S006 |

## 5. unresolved

- DM-014: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限
- DM-017: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| DM-001 | True | True | http://creativecommons.org/licenses/by-nc-nd/3.0/ |  |
| DM-002 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-003 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| DM-004 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| DM-005 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-006 | True | True | https://www.diabetesjournals.org/journals/pages/license |  |
| DM-007 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| DM-008 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| DM-009 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-010 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-011 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-012 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| DM-013 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-014 | True | None | http://creativecommons.org/licenses/by-nc-nd/4.0/ | unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限 |
| DM-015 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DM-017 | True | None | http://www.nejmgroup.org/legal/terms-of-use.htm | unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限 |
| DM-018 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| DM-019 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-020 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-021 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| DM-022 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| DM-023 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| DM-024 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-025 | True | True | https://www.diabetesjournals.org/journals/pages/license |  |
| DM-026 | True | True | http://www.diabetesjournals.org/content/license |  |
| DM-027 | True | True | http://www.diabetesjournals.org/content/license |  |
| DM-028 | True | True | http://www.diabetesjournals.org/content/license |  |
| DM-029 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-030 | True | True | https://www.diabetesjournals.org/journals/pages/license |  |
| DM-031 | True | True | https://www.diabetesjournals.org/journals/pages/license |  |
| DM-032 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-033 | True | True | https://www.diabetesjournals.org/journals/pages/license |  |
| DM-034 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-035 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DM-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DM-037 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DM-038 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DM-039 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DM-040 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
