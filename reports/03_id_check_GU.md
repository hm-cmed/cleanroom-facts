# Phase 3：識別子とライセンスの照合（2026-12-29、対象 GU）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：48 件（retired を除く）
- DOI を Crossref で解決：38 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
- 識別子なしで候補を出したもの：2 件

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

- GU-046: https://api.crossref.org/works: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| GU-001 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| GU-002 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GU-003 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| GU-004 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GU-005 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GU-006 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GU-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-008 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GU-009 | False | True | — |  |
| GU-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-011 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| GU-012 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| GU-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-014 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| GU-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-017 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| GU-018 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GU-019 | False | True | — |  |
| GU-020 | False | True | — |  |
| GU-021 | False | True | — |  |
| GU-022 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| GU-023 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| GU-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-025 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| GU-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-029 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| GU-030 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GU-031 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| GU-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-033 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-034 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| GU-035 | False | True | — |  |
| GU-036 | False | True | — |  |
| GU-037 | True | True | http://creativecommons.org/licenses/by/2.0 |  |
| GU-038 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| GU-039 | True | True | http://creativecommons.org/licenses/by/2.0 |  |
| GU-040 | False | True | — |  |
| GU-041 | True | True | https://www.karger.com/Services/SiteLicenses |  |
| GU-042 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-043 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| GU-044 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GU-045 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GU-046 | False | None | — | unresolved：https://api.crossref.org/works: 再試行の上限 |
| GU-047 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GU-048 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
