# Phase 3：識別子とライセンスの照合（2026-12-18、対象 MP）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：44 件（retired を除く）
- DOI を Crossref で解決：21 件
- 識別子を API で補完：12 件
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
| MP-022 | pmid | 11999637 | DOI 10.1253/circj.66.133 |
| MP-027 | pmid | 26332547 | DOI 10.1056/NEJMoa1406761 |
| MP-028 | pmid | 26332547 | DOI 10.1056/NEJMoa1406761 |
| MP-029 | pmid | 37382827 | DOI 10.1007/s40279-023-01873-6 |
| MP-029 | pmcid | PMC10356869 | DOI 10.1007/s40279-023-01873-6 |
| MP-030 | pmid | 37382827 | DOI 10.1007/s40279-023-01873-6 |
| MP-030 | pmcid | PMC10356869 | DOI 10.1007/s40279-023-01873-6 |
| MP-031 | pmid | 37151857 | DOI 10.3389/fsurg.2023.1084447 |
| MP-031 | pmcid | PMC10154567 | DOI 10.3389/fsurg.2023.1084447 |
| MP-033 | pmid | 34305070 | DOI 10.1253/circj.CJ-20-0910 |
| MP-036 | pmcid | PMC1860601 | DOI 10.1136/jcp.2005.035105 |
| MP-037 | pmcid | PMC11857090 | DOI 10.3390/life15020291 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| MP-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-008 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-009 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-010 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-012 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-015 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-016 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-017 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-019 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-020 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-021 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MP-023 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| MP-024 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| MP-025 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| MP-026 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| MP-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MP-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MP-029 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| MP-030 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| MP-031 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| MP-032 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-033 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MP-034 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MP-035 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| MP-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MP-037 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| MP-038 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MP-039 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MP-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MP-041 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MP-042 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| MP-043 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| MP-044 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
