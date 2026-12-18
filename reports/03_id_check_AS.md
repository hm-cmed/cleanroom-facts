# Phase 3：識別子とライセンスの照合（2026-12-18、対象 AS）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：10 件（retired を除く）
- DOI を Crossref で解決：5 件
- 識別子を API で補完：2 件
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
| AS-011 | pmid | 23757183 | DOI 10.2340/16501977-1171 |
| AS-012 | pmcid | PMC9523684 | DOI 10.1093/ageing/afac205 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| AS-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| AS-002 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| AS-003 | False | True | — |  |
| AS-004 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| AS-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| AS-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| AS-009 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| AS-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AS-012 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| AS-013 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
