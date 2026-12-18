# Phase 3：識別子とライセンスの照合（2026-12-18、対象 VF）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：9 件（retired を除く）
- DOI を Crossref で解決：5 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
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
| — | | | なし |

## 5. unresolved

- VF-003: https://api.crossref.org/works: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| VF-001 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| VF-002 | True | True | https://doi.org/10.1080/policies-text-data-mining |  |
| VF-003 | False | None | — | unresolved：https://api.crossref.org/works: 再試行の上限 |
| VF-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VF-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VF-006 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VF-008 | False | True | — |  |
| VF-009 | False | True | — |  |
| VF-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
