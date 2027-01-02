# Phase 3：識別子とライセンスの照合（2027-01-02、対象 EB）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：64 件（retired を除く）
- DOI を Crossref で解決：55 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：2 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：7 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| EB-022 | OPEN | RESTRICTED | http://www.springer.com/tdm |
| EB-036 | RESTRICTED | OPEN | https://creativecommons.org/licenses/by/4.0 |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| — | | | なし |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| EB-001 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| EB-002 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| EB-003 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| EB-004 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EB-005 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| EB-006 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EB-007 | True | True | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |  |
| EB-008 | True | True | http://www.bmj.org/licenses/tdm/1.0/terms-and-conditions.html |  |
| EB-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EB-010 | True | True | http://www.bmj.org/licenses/tdm/1.0/terms-and-conditions.html |  |
| EB-011 | True | True | http://www.bmj.org/licenses/tdm/1.0/terms-and-conditions.html |  |
| EB-012 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| EB-013 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EB-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EB-015 | True | True | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |  |
| EB-016 | True | True | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |  |
| EB-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-018 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EB-019 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EB-020 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| EB-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-022 | True | True | http://www.springer.com/tdm |  |
| EB-023 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| EB-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-025 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EB-026 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EB-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-028 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| EB-029 | True | True | http://creativecommons.org/licenses/by/4.0 |  |
| EB-030 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| EB-031 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EB-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-033 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EB-034 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-035 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| EB-036 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| EB-037 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-038 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-039 | True | True | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |  |
| EB-040 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| EB-041 | True | True | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |  |
| EB-042 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-043 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-044 | True | None | https://www.elsevier.com/tdm/userlicense/1.0/ | PubMed に DOI の登録なし（PMID なし） |
| EB-045 | True | True | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |  |
| EB-046 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EB-047 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-048 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EB-049 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-050 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-051 | True | True | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |  |
| EB-052 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-053 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EB-054 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| EB-055 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EB-056 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| EB-057 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EB-058 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| EB-059 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| EB-061 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EB-062 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| EB-063 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EB-066 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| EB-067 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
