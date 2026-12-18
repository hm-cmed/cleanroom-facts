# Phase 3：識別子とライセンスの照合（2026-12-18、対象 MY）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：7 件（retired を除く）
- DOI を Crossref で解決：4 件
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
| MY-002 | pmcid | PMC5079585 | DOI 10.1371/journal.pmed.1002152 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| MY-001 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| MY-002 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| MY-003 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| MY-004 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| MY-005 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| MY-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| MY-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
