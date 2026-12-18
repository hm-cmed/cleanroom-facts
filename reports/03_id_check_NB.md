# Phase 3：識別子とライセンスの照合（2026-12-18、対象 NB）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：31 件（retired を除く）
- DOI を Crossref で解決：27 件
- 識別子を API で補完：2 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：0 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| NB-027 | OPEN | RESTRICTED | http://www.springer.com/tdm |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| NB-028 | pmcid | PMC9887297 | DOI 10.1297/cpe.2022-0063 |
| NB-031 | pmcid | PMC1396409 | DOI 10.1097/00000658-197801000-00001 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| NB-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-003 | True | True | http://creativecommons.org/licenses/by/3.0/igo/ |  |
| NB-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NB-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-007 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| NB-008 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NB-009 | True | True | http://creativecommons.org/licenses/by-nc-sa/4.0/ http://creativecommons.org/licenses/by-nc-sa/4.0/ |  |
| NB-010 | True | True | https://www.springer.com/tdm |  |
| NB-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-012 | False | True | — |  |
| NB-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-015 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| NB-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-018 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NB-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-021 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NB-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-024 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| NB-025 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| NB-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-027 | True | True | http://www.springer.com/tdm |  |
| NB-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NB-029 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NB-030 | False | True | — |  |
| NB-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
