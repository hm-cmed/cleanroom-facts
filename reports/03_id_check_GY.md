# Phase 3：識別子とライセンスの照合（2026-12-18、対象 GY）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：63 件（retired を除く）
- DOI を Crossref で解決：62 件
- 識別子を API で補完：1 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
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
| GY-033 | doi | 10.3802/jgo.2023.34.e76 | PMID 37477099 の esummary |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| GY-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-007 | True | True | https://www.karger.com/Services/SiteLicenses |  |
| GY-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-010 | True | True | http://creativecommons.org/licenses/by/3.0/ |  |
| GY-011 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| GY-012 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GY-013 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| GY-014 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| GY-015 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GY-016 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GY-017 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GY-018 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| GY-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-021 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| GY-022 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| GY-023 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GY-024 | True | True | http://academic.oup.com/journals/pages/about_us/legal/notices |  |
| GY-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-026 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GY-027 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GY-028 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| GY-029 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GY-030 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| GY-031 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| GY-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-033 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| GY-034 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| GY-035 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GY-036 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GY-037 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-038 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| GY-039 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GY-040 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| GY-041 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-042 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-043 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-044 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-045 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| GY-046 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-047 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-048 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-049 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| GY-050 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| GY-051 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GY-052 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GY-053 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GY-054 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| GY-055 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-056 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-057 | True | True | https://www.springer.com/tdm |  |
| GY-058 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-059 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-060 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| GY-061 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| GY-062 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| GY-063 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
