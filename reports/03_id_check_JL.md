# Phase 3：識別子とライセンスの照合（2026-12-18、対象 JL）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：12 件（retired を除く）
- DOI を Crossref で解決：12 件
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
| JL-002 | pmcid | PMC4000468 | DOI 10.1177/1941738113499721 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| JL-004 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| JL-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JL-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JL-007 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| JL-008 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| JL-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JL-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JL-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JL-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| JL-002 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| JL-003 | True | True | http://www.springer.com/tdm |  |
| JL-013 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
