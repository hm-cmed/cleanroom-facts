# Phase 3：識別子とライセンスの照合（2026-12-18、対象 VB）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：12 件（retired を除く）
- DOI を Crossref で解決：10 件
- 識別子を API で補完：2 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：2 件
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
| VB-001 | pmcid | PMC10655158 | DOI 10.1016/j.ophtha.2022.11.002 |
| VB-003 | pmid | 21149145 | DOI 10.3368/aoj.56.1.166 |

## 5. unresolved

- VB-002: https://api.crossref.org/works/10.1186/s12886-025-04416-x: 再試行の上限
- VB-012: https://api.crossref.org/works/10.1007/s10792-006-0004-8: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| VB-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VB-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VB-005 | True | True | http://www.springer.com/tdm |  |
| VB-006 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| VB-007 | True | None | http://creativecommons.org/licenses/by-nc-sa/4.0 | PubMed に DOI の登録なし（PMID なし） |
| VB-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VB-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VB-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VB-011 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| VB-002 | False | None | — | unresolved：https://api.crossref.org/works/10.1186/s12886-025-04416-x: 再試行の上限 |
| VB-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VB-012 | False | None | — | unresolved：https://api.crossref.org/works/10.1007/s10792-006-0004-8: 再試行の上限 |
