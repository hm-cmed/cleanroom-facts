# Phase 3：識別子とライセンスの照合（2026-12-18、対象 LC）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：56 件（retired を除く）
- DOI を Crossref で解決：36 件
- 識別子を API で補完：23 件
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
| LC-007 | doi | 10.1056/NEJMoa1102873 | PMID 21714641 の esummary |
| LC-007 | pmcid | PMC4356534 | DOI 10.1056/NEJMoa1102873 |
| LC-008 | doi | 10.1056/NEJMoa1102873 | PMID 21714641 の esummary |
| LC-008 | pmcid | PMC4356534 | DOI 10.1056/NEJMoa1102873 |
| LC-015 | pmid | 31751012 | DOI 10.1056/NEJMoa1913662 |
| LC-016 | pmcid | PMC3476611 | DOI 10.3238/arztebl.2012.0645 |
| LC-017 | pmcid | PMC3476611 | DOI 10.3238/arztebl.2012.0645 |
| LC-018 | pmcid | PMC3476611 | DOI 10.3238/arztebl.2012.0645 |
| LC-019 | pmid | 25085985 | DOI 10.3949/ccjm.81a.13150 |
| LC-020 | pmid | 25085985 | DOI 10.3949/ccjm.81a.13150 |
| LC-021 | pmid | 35118246 | DOI 10.21037/med.2018.12.03 |
| LC-021 | pmcid | PMC8794420 | DOI 10.21037/med.2018.12.03 |
| LC-022 | pmid | 35118246 | DOI 10.21037/med.2018.12.03 |
| LC-022 | pmcid | PMC8794420 | DOI 10.21037/med.2018.12.03 |
| LC-023 | pmid | 35118246 | DOI 10.21037/med.2018.12.03 |
| LC-023 | pmcid | PMC8794420 | DOI 10.21037/med.2018.12.03 |
| LC-024 | pmid | 35118246 | DOI 10.21037/med.2018.12.03 |
| LC-024 | pmcid | PMC8794420 | DOI 10.21037/med.2018.12.03 |
| LC-035 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| LC-036 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| LC-052 | pmid | 29707502 | DOI 10.21037/acs.2018.03.04 |
| LC-052 | pmcid | PMC5900094 | DOI 10.21037/acs.2018.03.04 |
| LC-054 | pmid | 39268857 | DOI 10.1056/NEJMoa2404873 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| LC-001 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| LC-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-009 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| LC-010 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| LC-011 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| LC-012 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| LC-013 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| LC-014 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| LC-015 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| LC-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-025 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-026 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-027 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-028 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-029 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-030 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-031 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-032 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-033 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-034 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-035 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-037 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| LC-038 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| LC-039 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| LC-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-041 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-042 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-043 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-044 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| LC-045 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| LC-046 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-047 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| LC-048 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| LC-049 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| LC-050 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| LC-051 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| LC-052 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-053 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LC-054 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| LC-055 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LC-056 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
