# Phase 3：識別子とライセンスの照合（2026-12-18、対象 XS）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：37 件（retired を除く）
- DOI を Crossref で解決：33 件
- 識別子を API で補完：54 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：4 件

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
| XS-001 | pmid | 30792244 | DOI 10.1136/gutjnl-2018-317807 |
| XS-002 | pmid | 30792244 | DOI 10.1136/gutjnl-2018-317807 |
| XS-003 | pmid | 30792244 | DOI 10.1136/gutjnl-2018-317807 |
| XS-004 | pmid | 30792244 | DOI 10.1136/gutjnl-2018-317807 |
| XS-005 | pmid | 30792244 | DOI 10.1136/gutjnl-2018-317807 |
| XS-006 | pmid | 30792244 | DOI 10.1136/gutjnl-2018-317807 |
| XS-007 | pmid | 30792244 | DOI 10.1136/gutjnl-2018-317807 |
| XS-008 | pmid | 30792244 | DOI 10.1136/gutjnl-2018-317807 |
| XS-009 | pmid | 34497146 | DOI 10.1136/gutjnl-2021-325210 |
| XS-009 | pmcid | PMC8515119 | DOI 10.1136/gutjnl-2021-325210 |
| XS-010 | pmid | 34497146 | DOI 10.1136/gutjnl-2021-325210 |
| XS-010 | pmcid | PMC8515119 | DOI 10.1136/gutjnl-2021-325210 |
| XS-011 | pmid | 34497146 | DOI 10.1136/gutjnl-2021-325210 |
| XS-011 | pmcid | PMC8515119 | DOI 10.1136/gutjnl-2021-325210 |
| XS-012 | pmid | 34497146 | DOI 10.1136/gutjnl-2021-325210 |
| XS-012 | pmcid | PMC8515119 | DOI 10.1136/gutjnl-2021-325210 |
| XS-013 | pmid | 34497146 | DOI 10.1136/gutjnl-2021-325210 |
| XS-013 | pmcid | PMC8515119 | DOI 10.1136/gutjnl-2021-325210 |
| XS-014 | pmid | 34497146 | DOI 10.1136/gutjnl-2021-325210 |
| XS-014 | pmcid | PMC8515119 | DOI 10.1136/gutjnl-2021-325210 |
| XS-015 | pmid | 34497146 | DOI 10.1136/gutjnl-2021-325210 |
| XS-015 | pmcid | PMC8515119 | DOI 10.1136/gutjnl-2021-325210 |
| XS-016 | pmid | 34362780 | DOI 10.1136/gutjnl-2021-325184 |
| XS-016 | pmcid | PMC8355884 | DOI 10.1136/gutjnl-2021-325184 |
| XS-017 | pmid | 34362780 | DOI 10.1136/gutjnl-2021-325184 |
| XS-017 | pmcid | PMC8355884 | DOI 10.1136/gutjnl-2021-325184 |
| XS-018 | pmid | 34362780 | DOI 10.1136/gutjnl-2021-325184 |
| XS-018 | pmcid | PMC8355884 | DOI 10.1136/gutjnl-2021-325184 |
| XS-019 | pmid | 34362780 | DOI 10.1136/gutjnl-2021-325184 |
| XS-019 | pmcid | PMC8355884 | DOI 10.1136/gutjnl-2021-325184 |
| XS-020 | pmid | 34362780 | DOI 10.1136/gutjnl-2021-325184 |
| XS-020 | pmcid | PMC8355884 | DOI 10.1136/gutjnl-2021-325184 |
| XS-021 | pmid | 34362780 | DOI 10.1136/gutjnl-2021-325184 |
| XS-021 | pmcid | PMC8355884 | DOI 10.1136/gutjnl-2021-325184 |
| XS-022 | pmid | 28507745 | DOI 10.1177/2050640617700014 |
| XS-022 | pmcid | PMC5415221 | DOI 10.1177/2050640617700014 |
| XS-023 | pmid | 28507745 | DOI 10.1177/2050640617700014 |
| XS-023 | pmcid | PMC5415221 | DOI 10.1177/2050640617700014 |
| XS-024 | pmid | 29122851 | DOI 10.1136/gutjnl-2017-314924 |
| XS-024 | pmcid | PMC5754852 | DOI 10.1136/gutjnl-2017-314924 |
| XS-025 | pmid | 29122851 | DOI 10.1136/gutjnl-2017-314924 |
| XS-025 | pmcid | PMC5754852 | DOI 10.1136/gutjnl-2017-314924 |
| XS-026 | pmid | 29122851 | DOI 10.1136/gutjnl-2017-314924 |
| XS-026 | pmcid | PMC5754852 | DOI 10.1136/gutjnl-2017-314924 |
| XS-027 | pmid | 29122851 | DOI 10.1136/gutjnl-2017-314924 |
| XS-027 | pmcid | PMC5754852 | DOI 10.1136/gutjnl-2017-314924 |
| XS-028 | pmid | 29122851 | DOI 10.1136/gutjnl-2017-314924 |
| XS-028 | pmcid | PMC5754852 | DOI 10.1136/gutjnl-2017-314924 |
| XS-029 | pmid | 29122851 | DOI 10.1136/gutjnl-2017-314924 |
| XS-029 | pmcid | PMC5754852 | DOI 10.1136/gutjnl-2017-314924 |
| XS-030 | pmid | 29122851 | DOI 10.1136/gutjnl-2017-314924 |
| XS-030 | pmcid | PMC5754852 | DOI 10.1136/gutjnl-2017-314924 |
| XS-032 | pmid | 30181091 | DOI 10.1016/j.clnu.2018.08.002 |
| XS-033 | pmid | 30181091 | DOI 10.1016/j.clnu.2018.08.002 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| XS-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-009 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-010 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-011 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-012 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-013 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-014 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-015 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-016 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-017 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-018 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-019 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-020 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-021 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| XS-022 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| XS-023 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| XS-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| XS-031 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| XS-032 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| XS-033 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| XS-034 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| XS-035 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| XS-036 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| XS-037 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
