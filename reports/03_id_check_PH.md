# Phase 3：識別子とライセンスの照合（2026-12-18、対象 PH）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：24 件（retired を除く）
- DOI を Crossref で解決：13 件
- 識別子を API で補完：3 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：1 件
- 識別子なしで候補を出したもの：7 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| PH-019 | RESTRICTED | OPEN | https://creativecommons.org/licenses/by/4.0/ |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| PH-014 | pmcid | PMC10071384 | DOI 10.5664/jcsm.10424 |
| PH-015 | pmcid | PMC8636351 | DOI 10.5664/jcsm.9328 |
| PH-016 | pmcid | PMC4582061 | DOI 10.5664/jcsm.5100 |

## 5. unresolved

- PH-010: https://api.crossref.org/works/10.1253/circj.CJ-23-0489: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| PH-001 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PH-002 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PH-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PH-004 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PH-005 | False | True | — |  |
| PH-006 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| PH-007 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| PH-008 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PH-009 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PH-010 | False | None | — | unresolved：https://api.crossref.org/works/10.1253/circj.CJ-23-0489: 再試行の上限 |
| PH-011 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| PH-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PH-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PH-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PH-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PH-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PH-017 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PH-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PH-019 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| PH-020 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PH-021 | True | True | https://karger.com/pages/terms-and-conditions |  |
| PH-022 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PH-023 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PH-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
