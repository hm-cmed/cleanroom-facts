# Phase 3：識別子とライセンスの照合（2026-12-18、対象 EL）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：29 件（retired を除く）
- DOI を Crossref で解決：28 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：1 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| EL-008 | RESTRICTED | OPEN | http://creativecommons.org/licenses/by/3.0/ |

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
| EL-001 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| EL-002 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| EL-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-004 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| EL-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-008 | True | True | http://creativecommons.org/licenses/by/3.0/ |  |
| EL-009 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| EL-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-020 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| EL-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EL-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
