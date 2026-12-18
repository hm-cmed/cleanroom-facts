# Phase 3：識別子とライセンスの照合（2026-12-18、対象 JM）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：5 件（retired を除く）
- DOI を Crossref で解決：3 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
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
| — | | | なし |

## 5. unresolved

- JM-003: https://api.crossref.org/works/10.1007/s00508-016-1096-4: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| JM-003 | False | None | — | unresolved：https://api.crossref.org/works/10.1007/s00508-016-1096-4: 再試行の上限 |
| JM-004 | True | True | http://creativecommons.org/licenses/by/2.0 |  |
| JM-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| JM-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JM-006 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
