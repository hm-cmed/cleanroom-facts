# Phase 3：識別子とライセンスの照合（2026-12-18、対象 TJ）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：79 件（retired を除く）
- DOI を Crossref で解決：71 件
- 識別子を API で補完：9 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：5 件
- 識別子なしで候補を出したもの：1 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| TJ-044 | OPEN | RESTRICTED | http://creativecommons.org/licenses/by-nc-nd/4.0/ |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| TJ-026 | pmcid | PMC8152171 | DOI 10.46292/sci2702-1 |
| TJ-029 | pmcid | PMC5686915 | DOI 10.1177/2192568217703085 |
| TJ-034 | pmcid | PMC5241998 | DOI 10.1186/s13017-017-0117-6 |
| TJ-035 | pmcid | PMC4464690 | DOI 10.1038/nrrheum.2014.164 |
| TJ-036 | pmcid | PMC11665253 | DOI 10.7759/cureus.76250 |
| TJ-041 | pmcid | PMC3082940 | DOI 10.1002/jor.21359 |
| TJ-042 | pmcid | PMC4117866 | DOI 10.1007/s11999-014-3511-3 |
| TJ-044 | pmcid | PMC11557004 | DOI 10.1097/GOX.0000000000006017 |
| TJ-048 | pmcid | PMC4071472 | DOI 10.1007/s11420-014-9386-8 |

## 5. unresolved

- TJ-021: https://api.crossref.org/works/10.1227/01.NEU.0000210365.36914.E3: 再試行の上限
- TJ-023: https://api.crossref.org/works/10.1097/JTN.0000000000000392: 再試行の上限
- TJ-031: https://api.crossref.org/works/10.1371/journal.pone.0032037: 再試行の上限
- TJ-037: https://api.crossref.org/works/10.1097/00005373-198408000-00009: 再試行の上限
- TJ-050: https://api.crossref.org/works/10.1093/ndt/gfs156: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| TJ-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| TJ-005 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| TJ-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TJ-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-012 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TJ-013 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| TJ-014 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| TJ-015 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| TJ-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TJ-017 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TJ-018 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| TJ-019 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| TJ-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-021 | False | None | — | unresolved：https://api.crossref.org/works/10.1227/01.NEU.0000210365.36914.E3: 再試行の上限 |
| TJ-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-023 | False | None | — | unresolved：https://api.crossref.org/works/10.1097/JTN.0000000000000392: 再試行の上限 |
| TJ-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-025 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| TJ-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-027 | True | True | http://www.springer.com/tdm |  |
| TJ-028 | True | True | http://www.springer.com/tdm |  |
| TJ-029 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| TJ-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-031 | False | None | — | unresolved：https://api.crossref.org/works/10.1371/journal.pone.0032037: 再試行の上限 |
| TJ-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-033 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TJ-034 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-035 | True | True | http://www.springer.com/tdm |  |
| TJ-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-037 | False | None | — | unresolved：https://api.crossref.org/works/10.1097/00005373-198408000-00009: 再試行の上限 |
| TJ-038 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| TJ-039 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| TJ-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-041 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| TJ-042 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-043 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TJ-044 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| TJ-045 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-046 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| TJ-047 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| TJ-048 | True | True | https://creativecommons.org/licenses/by-nc/2.0/ |  |
| TJ-049 | True | None | https://online.boneandjoint.org.uk/TDM | PubMed に DOI の登録なし（PMID なし） |
| TJ-050 | False | None | — | unresolved：https://api.crossref.org/works/10.1093/ndt/gfs156: 再試行の上限 |
| TJ-051 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-052 | True | True | https://www.springer.com/tdm |  |
| TJ-053 | True | True | https://www.springer.com/tdm |  |
| TJ-054 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-055 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TJ-056 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TJ-057 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TJ-058 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TJ-059 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TJ-060 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-061 | True | True | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |  |
| TJ-062 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-063 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| TJ-064 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-065 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-066 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-067 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| TJ-068 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-069 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| TJ-070 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-071 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| TJ-072 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| TJ-073 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| TJ-074 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| TJ-075 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-076 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-077 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TJ-078 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-079 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TJ-080 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
