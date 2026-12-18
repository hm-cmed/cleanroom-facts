# Phase 3：識別子とライセンスの照合（2026-12-18、対象 VW）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：11 件（retired を除く）
- DOI を Crossref で解決：11 件
- 識別子を API で補完：3 件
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
| VW-006 | pmcid | PMC10701408 | DOI 10.1016/j.ophtha.2022.11.003 |
| VW-009 | pmcid | PMC10655158 | DOI 10.1016/j.ophtha.2022.11.002 |
| VW-010 | pmcid | PMC10655158 | DOI 10.1016/j.ophtha.2022.11.002 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| VW-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VW-002 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VW-003 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| VW-004 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VW-005 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VW-006 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VW-007 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| VW-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VW-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VW-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VW-011 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
