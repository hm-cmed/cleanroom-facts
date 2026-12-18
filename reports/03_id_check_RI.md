# Phase 3：識別子とライセンスの照合（2026-12-18、対象 RI）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：59 件（retired を除く）
- DOI を Crossref で解決：13 件
- 識別子を API で補完：13 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：16 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| RI-010 | OPEN | RESTRICTED | http://www.springer.com/tdm |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| RI-004 | pmid | 37616235 | DOI 10.15585/mmwr.mm7234a4 |
| RI-004 | pmcid | PMC10468217 | DOI 10.15585/mmwr.mm7234a4 |
| RI-009 | pmid | 26956147 | DOI 10.1186/s12890-016-0199-z |
| RI-009 | pmcid | PMC4784337 | DOI 10.1186/s12890-016-0199-z |
| RI-010 | pmid | 25244961 | DOI 10.1186/1471-2466-14-149 |
| RI-010 | pmcid | PMC4189199 | DOI 10.1186/1471-2466-14-149 |
| RI-047 | pmid | 27191735 | DOI 10.3201/eid2206.151086 |
| RI-047 | pmcid | PMC4880076 | DOI 10.3201/eid2206.151086 |
| RI-048 | pmid | 27191735 | DOI 10.3201/eid2206.151086 |
| RI-048 | pmcid | PMC4880076 | DOI 10.3201/eid2206.151086 |
| RI-052 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| RI-053 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| RI-059 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| RI-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RI-005 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| RI-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-007 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-008 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RI-010 | True | True | http://www.springer.com/tdm |  |
| RI-011 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-012 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-013 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-014 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-015 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-016 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| RI-017 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-018 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-019 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-020 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-021 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-022 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| RI-023 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-025 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-026 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RI-027 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-028 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-029 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-030 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-031 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-032 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-033 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-034 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-035 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-036 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-037 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-038 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-039 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-040 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-041 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-042 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-043 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-044 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-045 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-046 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-047 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RI-048 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RI-049 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-050 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-051 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-052 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RI-053 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RI-054 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RI-055 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RI-056 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-057 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-058 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RI-059 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
