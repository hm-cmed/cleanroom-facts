# Phase 3：識別子とライセンスの照合（2026-12-18、対象 NL）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：22 件（retired を除く）
- DOI を Crossref で解決：17 件
- 識別子を API で補完：0 件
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
| — | | | なし |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| NL-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NL-002 | False | True | — |  |
| NL-003 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NL-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NL-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NL-007 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NL-008 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| NL-009 | True | True | http://www.springer.com/tdm |  |
| NL-010 | True | True | http://www.springer.com/tdm |  |
| NL-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NL-012 | False | True | — |  |
| NL-013 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NL-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NL-015 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| NL-016 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| NL-017 | False | True | — |  |
| NL-018 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NL-019 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NL-020 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| NL-021 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NL-022 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NL-023 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
