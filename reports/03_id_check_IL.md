# Phase 3：識別子とライセンスの照合（2026-12-18、対象 IL）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：61 件（retired を除く）
- DOI を Crossref で解決：50 件
- 識別子を API で補完：52 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：5 件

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
| IL-001 | pmid | 40774805 | DOI 10.1183/13993003.00158-2025 |
| IL-003 | pmcid | PMC9851481 | DOI 10.1164/rccm.202202-0399ST |
| IL-004 | pmcid | PMC9851481 | DOI 10.1164/rccm.202202-0399ST |
| IL-005 | pmcid | PMC9851481 | DOI 10.1164/rccm.202202-0399ST |
| IL-006 | pmcid | PMC9851481 | DOI 10.1164/rccm.202202-0399ST |
| IL-007 | pmid | 24836310 | DOI 10.1056/NEJMoa1402584 |
| IL-008 | pmid | 24836312 | DOI 10.1056/NEJMoa1402582 |
| IL-012 | pmid | 31566307 | DOI 10.1056/NEJMoa1908681 |
| IL-013 | pmid | 31112379 | DOI 10.1056/NEJMoa1903076 |
| IL-014 | pmid | 35106964 | DOI 10.1002/art.41986 |
| IL-016 | pmid | 35110334 | DOI 10.1136/annrheumdis-2021-221794 |
| IL-017 | pmid | 32293205 | DOI 10.1164/rccm.202002-0251ST |
| IL-017 | pmcid | PMC7159433 | DOI 10.1164/rccm.202002-0251ST |
| IL-018 | pmid | 32293205 | DOI 10.1164/rccm.202002-0251ST |
| IL-018 | pmcid | PMC7159433 | DOI 10.1164/rccm.202002-0251ST |
| IL-019 | pmid | 32293205 | DOI 10.1164/rccm.202002-0251ST |
| IL-019 | pmcid | PMC7159433 | DOI 10.1164/rccm.202002-0251ST |
| IL-020 | pmid | 32293205 | DOI 10.1164/rccm.202002-0251ST |
| IL-020 | pmcid | PMC7159433 | DOI 10.1164/rccm.202002-0251ST |
| IL-021 | pmid | 32293205 | DOI 10.1164/rccm.202002-0251ST |
| IL-021 | pmcid | PMC7159433 | DOI 10.1164/rccm.202002-0251ST |
| IL-022 | pmid | 32293205 | DOI 10.1164/rccm.202002-0251ST |
| IL-022 | pmcid | PMC7159433 | DOI 10.1164/rccm.202002-0251ST |
| IL-026 | doi | 10.1001/jama.292.24.2997 | PMID 15613668 の esummary |
| IL-027 | pmid | 38423624 | DOI 10.1183/13993003.00061-2024 |
| IL-027 | pmcid | PMC10991853 | DOI 10.1183/13993003.00061-2024 |
| IL-028 | pmid | 38423624 | DOI 10.1183/13993003.00061-2024 |
| IL-028 | pmcid | PMC10991853 | DOI 10.1183/13993003.00061-2024 |
| IL-029 | pmid | 38423624 | DOI 10.1183/13993003.00061-2024 |
| IL-029 | pmcid | PMC10991853 | DOI 10.1183/13993003.00061-2024 |
| IL-030 | pmid | 18337594 | DOI 10.1164/rccm.200710-1501OC |
| IL-031 | pmid | 18337594 | DOI 10.1164/rccm.200710-1501OC |
| IL-032 | pmid | 20171521 | DOI 10.1016/j.ijrobp.2009.06.091 |
| IL-032 | pmcid | PMC3576042 | DOI 10.1016/j.ijrobp.2009.06.091 |
| IL-039 | doi | 10.1056/NEJM200005043421801 | PMID 10793162 の esummary |
| IL-040 | pmid | 23688302 | DOI 10.1056/NEJMoa1214103 |
| IL-041 | pmid | 35799288 | DOI 10.1186/s40560-022-00615-6 |
| IL-041 | pmcid | PMC9263056 | DOI 10.1186/s40560-022-00615-6 |
| IL-042 | pmid | 35799288 | DOI 10.1186/s40560-022-00615-6 |
| IL-042 | pmcid | PMC9263056 | DOI 10.1186/s40560-022-00615-6 |
| IL-043 | pmid | 35799288 | DOI 10.1186/s40560-022-00615-6 |
| IL-043 | pmcid | PMC9263056 | DOI 10.1186/s40560-022-00615-6 |
| IL-044 | pmcid | PMC5803656 | DOI 10.1164/rccm.201607-1384ST |
| IL-045 | pmcid | PMC5803656 | DOI 10.1164/rccm.201607-1384ST |
| IL-046 | pmcid | PMC5803656 | DOI 10.1164/rccm.201607-1384ST |
| IL-047 | pmid | 31483963 | DOI 10.1056/NEJMoa1816216 |
| IL-057 | pmid | 42425779 | DOI 10.21037/cco-2025-1-134 |
| IL-058 | pmid | 33763431 | DOI 10.3389/fmed.2020.582581 |
| IL-059 | pmid | 28877975 | DOI 10.1183/16000617.0046-2017 |
| IL-059 | pmcid | PMC9488920 | DOI 10.1183/16000617.0046-2017 |
| IL-060 | pmid | 30626371 | DOI 10.1186/s12890-018-0764-8 |
| IL-062 | pmid | 31253537 | DOI 10.1016/j.alit.2019.05.006 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| IL-001 | True | True | https://publications.ersnet.org/user-licence |  |
| IL-002 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| IL-003 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IL-004 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IL-005 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IL-006 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IL-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-009 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| IL-010 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IL-011 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| IL-012 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| IL-013 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| IL-014 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| IL-015 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| IL-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| IL-017 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IL-018 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IL-019 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IL-020 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IL-021 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IL-022 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IL-023 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| IL-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| IL-025 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| IL-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-027 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| IL-028 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| IL-029 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| IL-030 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| IL-031 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| IL-032 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| IL-033 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IL-034 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IL-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-037 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-038 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| IL-039 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-041 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IL-042 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IL-043 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IL-044 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| IL-045 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| IL-046 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| IL-047 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| IL-048 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IL-049 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-050 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-051 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| IL-052 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| IL-053 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-054 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IL-055 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| IL-056 | False | True | — |  |
| IL-057 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-058 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| IL-059 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IL-060 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| IL-061 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IL-062 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
