# Phase 3：識別子とライセンスの照合（2026-12-18、対象 BO）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：27 件（retired を除く）
- DOI を Crossref で解決：26 件
- 識別子を API で補完：14 件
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
| BO-001 | pmcid | PMC8045119 | DOI 10.21873/invivo.12308 |
| BO-002 | pmcid | PMC10509006 | DOI 10.7759/cureus.43815 |
| BO-003 | pmcid | PMC7940467 | DOI 10.1186/s13244-021-00978-8 |
| BO-004 | pmcid | PMC4733230 | PMID 26894211 の esummary |
| BO-007 | pmcid | PMC4979196 | DOI 10.1200/JCO.2014.59.4895 |
| BO-012 | pmcid | PMC5444408 | DOI 10.4081/oncol.2017.321 |
| BO-013 | pmcid | PMC5444408 | DOI 10.4081/oncol.2017.321 |
| BO-016 | pmcid | PMC6567644 | DOI 10.1186/s13023-019-1102-9 |
| BO-019 | pmcid | PMC3777180 | DOI 10.1155/2013/167196 |
| BO-020 | pmcid | PMC5106475 | DOI 10.1016/j.jcot.2016.04.006 |
| BO-022 | pmcid | PMC11225596 | DOI 10.1056/NEJMoa2210140 |
| BO-024 | pmcid | PMC8161765 | DOI 10.3390/curroncol28030177 |
| BO-025 | pmcid | PMC3926794 | DOI 10.1634/theoncologist.2013-0328 |
| BO-026 | pmcid | PMC13459221 | DOI 10.1016/j.hoc.2025.04.007 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| BO-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BO-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BO-003 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BO-004 | False | True | — |  |
| BO-005 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| BO-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BO-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BO-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BO-009 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| BO-010 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| BO-011 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| BO-012 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| BO-013 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| BO-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BO-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BO-016 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| BO-017 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| BO-018 | True | True | http://www.springer.com/tdm |  |
| BO-019 | True | True | http://creativecommons.org/licenses/by/3.0/ |  |
| BO-020 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| BO-021 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| BO-022 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| BO-023 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| BO-024 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| BO-025 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| BO-026 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| BO-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
