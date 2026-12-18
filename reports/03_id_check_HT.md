# Phase 3：識別子とライセンスの照合（2026-12-18、対象 HT）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：25 件（retired を除く）
- DOI を Crossref で解決：18 件
- 識別子を API で補完：12 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：1 件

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
| HT-005 | pmid | 40811497 | DOI 10.1161/CIR.0000000000001356 |
| HT-006 | pmid | 40811497 | DOI 10.1161/CIR.0000000000001356 |
| HT-007 | pmid | 40811497 | DOI 10.1161/CIR.0000000000001356 |
| HT-008 | pmid | 40811497 | DOI 10.1161/CIR.0000000000001356 |
| HT-009 | pmid | 40811497 | DOI 10.1161/CIR.0000000000001356 |
| HT-010 | pmid | 40658480 | DOI 10.1210/clinem/dgaf284 |
| HT-011 | pmid | 40658480 | DOI 10.1210/clinem/dgaf284 |
| HT-012 | pmid | 40658480 | DOI 10.1210/clinem/dgaf284 |
| HT-013 | pmid | 40658480 | DOI 10.1210/clinem/dgaf284 |
| HT-014 | pmid | 40658480 | DOI 10.1210/clinem/dgaf284 |
| HT-015 | pmid | 40658480 | DOI 10.1210/clinem/dgaf284 |
| HT-018 | pmid | 28286246 | DOI 10.1016/j.hrthm.2017.03.005 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| HT-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HT-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HT-003 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| HT-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HT-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HT-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HT-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HT-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HT-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HT-010 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| HT-011 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| HT-012 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| HT-013 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| HT-014 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| HT-015 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| HT-016 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| HT-017 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HT-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| HT-019 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HT-020 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HT-021 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| HT-022 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| HT-023 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| HT-024 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| HT-025 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
