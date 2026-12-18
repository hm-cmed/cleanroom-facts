# Phase 3：識別子とライセンスの照合（2026-12-18、対象 ND）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：63 件（retired を除く）
- DOI を Crossref で解決：55 件
- 識別子を API で補完：28 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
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
| ND-001 | pmcid | PMC11350039 | DOI 10.1002/alz.13859 |
| ND-005 | pmcid | PMC10352931 | DOI 10.1001/jama.2023.13239 |
| ND-008 | pmcid | PMC10313141 | DOI 10.14283/jpad.2023.30 |
| ND-010 | pmcid | PMC3714437 | DOI 10.1016/S1474-4422(13)70124-8 |
| ND-011 | pmcid | PMC5769994 | DOI 10.1590/1980-57642016dn11-040005 |
| ND-012 | pmcid | PMC5496518 | DOI 10.1212/WNL.0000000000004058 |
| ND-013 | pmcid | PMC5496518 | DOI 10.1212/WNL.0000000000004058 |
| ND-014 | pmcid | PMC3170532 | DOI 10.1093/brain/awr179 |
| ND-015 | pmcid | PMC3059138 | DOI 10.1212/WNL.0b013e31821103e6 |
| ND-017 | pmid | 31275225 | DOI 10.3389/fneur.2019.00621 |
| ND-017 | pmcid | PMC6591373 | DOI 10.3389/fneur.2019.00621 |
| ND-018 | pmcid | PMC4643396 | DOI 10.1016/S1474-4422(13)70293-X |
| ND-021 | pmcid | PMC4643396 | DOI 10.1016/S1474-4422(13)70293-X |
| ND-022 | pmcid | PMC3325428 | DOI 10.3988/jcn.2012.8.1.15 |
| ND-024 | pmcid | PMC7905302 | DOI 10.2176/nmc.st.2020-0292 |
| ND-025 | pmcid | PMC5516529 | DOI 10.1002/mds.26987 |
| ND-026 | pmcid | PMC3590050 | DOI 10.1212/WNL.0b013e31827f0fd1 |
| ND-027 | pmcid | PMC6530552 | DOI 10.1002/mds.27121 |
| ND-030 | pmcid | PMC3729880 | DOI 10.1002/mds.25475 |
| ND-032 | pmcid | PMC8106615 | DOI 10.1002/14651858.CD003633.pub4 |
| ND-033 | pmcid | PMC5502053 | DOI 10.1007/s00415-016-8373-z |
| ND-034 | pmcid | PMC12468238 | DOI 10.3390/brainsci15090972 |
| ND-040 | pmcid | PMC3503704 | DOI 10.1186/1750-1172-7-51 |
| ND-042 | pmcid | PMC9321158 | DOI 10.1002/mds.29005 |
| ND-043 | pmcid | PMC8835766 | DOI 10.3390/ijms23031697 |
| ND-052 | pmcid | PMC4515040 | DOI 10.1212/WNL.0000000000001729 |
| ND-054 | pmcid | PMC5363978 | DOI 10.1164/rccm.201606-1275CI |
| ND-063 | pmcid | PMC5363978 | DOI 10.1164/rccm.201606-1275CI |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| ND-001 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ND-002 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ND-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ND-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ND-008 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| ND-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-016 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ND-017 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| ND-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-019 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ND-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-021 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-022 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| ND-023 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ND-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-025 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ND-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-027 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ND-028 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ND-029 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| ND-030 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ND-031 | True | True | http://www.springer.com/tdm |  |
| ND-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-033 | True | True | http://creativecommons.org/licenses/by/4.0 |  |
| ND-034 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| ND-035 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-036 | True | True | http://doi.wiley.com/10.1002/tdm_license_1.1 |  |
| ND-037 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ND-038 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-039 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-041 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ND-042 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| ND-043 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| ND-044 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ND-045 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ND-046 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-047 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| ND-048 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ND-049 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ND-051 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ND-052 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ND-053 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ND-054 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| ND-055 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| ND-056 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| ND-057 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-058 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-059 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-060 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-061 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-062 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ND-063 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| ND-064 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
