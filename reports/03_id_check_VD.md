# Phase 3：識別子とライセンスの照合（2026-12-18、対象 VD）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：34 件（retired を除く）
- DOI を Crossref で解決：18 件
- 識別子を API で補完：22 件
- 食い違い：0 件
- source_class の判定差：2 件
- unresolved（API 失敗）：1 件
- 識別子なしで候補を出したもの：0 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| VD-022 | RESTRICTED | OPEN | https://creativecommons.org/licenses/by/4.0 |
| VD-023 | RESTRICTED | OPEN | https://creativecommons.org/licenses/by/4.0 |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| VD-007 | pmid | 33332150 | DOI 10.1161/CIR.0000000000000923 |
| VD-008 | pmid | 33332150 | DOI 10.1161/CIR.0000000000000923 |
| VD-009 | pmid | 33332150 | DOI 10.1161/CIR.0000000000000923 |
| VD-010 | pmid | 33332150 | DOI 10.1161/CIR.0000000000000923 |
| VD-011 | pmid | 33332150 | DOI 10.1161/CIR.0000000000000923 |
| VD-012 | pmid | 33332150 | DOI 10.1161/CIR.0000000000000923 |
| VD-013 | pmid | 33332150 | DOI 10.1161/CIR.0000000000000923 |
| VD-014 | pmid | 33332150 | DOI 10.1161/CIR.0000000000000923 |
| VD-017 | pmid | 38421591 | DOI 10.1007/s11748-023-01997-6 |
| VD-017 | pmcid | PMC10955033 | DOI 10.1007/s11748-023-01997-6 |
| VD-018 | pmid | 39871328 | DOI 10.1186/s44156-024-00067-8 |
| VD-018 | pmcid | PMC11773781 | DOI 10.1186/s44156-024-00067-8 |
| VD-019 | pmid | 39871328 | DOI 10.1186/s44156-024-00067-8 |
| VD-019 | pmcid | PMC11773781 | DOI 10.1186/s44156-024-00067-8 |
| VD-020 | pmid | 39871328 | DOI 10.1186/s44156-024-00067-8 |
| VD-020 | pmcid | PMC11773781 | DOI 10.1186/s44156-024-00067-8 |
| VD-021 | pmid | 34061768 | DOI 10.1530/ERP-20-0034 |
| VD-021 | pmcid | PMC8495880 | DOI 10.1530/ERP-20-0034 |
| VD-022 | pmid | 33339003 | DOI 10.1530/ERP-20-0033 |
| VD-022 | pmcid | PMC8052586 | DOI 10.1530/ERP-20-0033 |
| VD-023 | pmid | 33339003 | DOI 10.1530/ERP-20-0033 |
| VD-023 | pmcid | PMC8052586 | DOI 10.1530/ERP-20-0033 |

## 5. unresolved

- VD-016: https://api.crossref.org/works/10.1056/NEJMoa2209051: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| VD-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VD-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VD-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VD-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VD-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VD-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VD-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VD-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VD-015 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| VD-016 | False | None | — | unresolved：https://api.crossref.org/works/10.1056/NEJMoa2209051: 再試行の上限 |
| VD-017 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| VD-018 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| VD-019 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| VD-020 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| VD-021 | True | True | https://www.springer.com/tdm |  |
| VD-022 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| VD-023 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| VD-024 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-025 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-026 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-027 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-028 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-029 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-030 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-031 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-032 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VD-033 | True | True | http://www.springer.com/tdm |  |
| VD-034 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
