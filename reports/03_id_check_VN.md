# Phase 3：識別子とライセンスの照合（2026-12-18、対象 VN）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：13 件（retired を除く）
- DOI を Crossref で解決：10 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：2 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| VN-002 | UNKNOWN | RESTRICTED | https://creativecommons.org/licenses/by-nc/4.0 |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| — | | | なし |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| VN-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VN-003 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| VN-004 | True | True | http://doi.wiley.com/10.1002/tdm_license_1.1 |  |
| VN-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VN-006 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| VN-007 | False | True | — |  |
| VN-008 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| VN-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VN-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VN-011 | True | True | http://creativecommons.org/licenses/by/4.0 |  |
| VN-012 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| VN-002 | True | None | https://creativecommons.org/licenses/by-nc/4.0 | PubMed に DOI の登録なし（PMID なし） |
| VN-013 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
