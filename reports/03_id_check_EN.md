# Phase 3：識別子とライセンスの照合（2026-12-18、対象 EN）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：40 件（retired を除く）
- DOI を Crossref で解決：40 件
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
| EN-035 | pmcid | PMC4490627 | DOI 10.1089/thy.2014.0335 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| EN-001 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| EN-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-003 | True | True | https://creativecommons.org/licenses/by-nc-sa/4.0 |  |
| EN-004 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| EN-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EN-015 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| EN-016 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| EN-017 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| EN-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-020 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| EN-021 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EN-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-023 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EN-024 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EN-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-027 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| EN-028 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| EN-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-030 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EN-031 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EN-032 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| EN-033 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| EN-034 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EN-035 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| EN-036 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EN-037 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| EN-038 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| EN-039 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| EN-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
