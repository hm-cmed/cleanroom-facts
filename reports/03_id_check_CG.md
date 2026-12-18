# Phase 3：識別子とライセンスの照合（2026-12-18、対象 CG）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：10 件（retired を除く）
- DOI を Crossref で解決：10 件
- 識別子を API で補完：1 件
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
| CG-010 | pmcid | PMC6456929 | DOI 10.1210/jc.2018-01865 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| CG-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| CG-002 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| CG-003 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| CG-004 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| CG-005 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| CG-006 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| CG-007 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| CG-008 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| CG-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| CG-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
