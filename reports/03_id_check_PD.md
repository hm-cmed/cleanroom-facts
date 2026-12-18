# Phase 3：識別子とライセンスの照合（2026-12-18、対象 PD）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：11 件（retired を除く）
- DOI を Crossref で解決：6 件
- 識別子を API で補完：1 件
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
| PD-010 | pmcid | PMC5034743 | DOI 10.1111/1471-0528.13526 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| PD-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PD-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PD-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PD-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PD-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PD-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PD-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PD-008 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PD-009 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PD-010 | True | True | https://creativecommons.org/licenses/by/3.0/igo/legalcode |  |
| PD-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
