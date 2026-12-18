# Phase 3：識別子とライセンスの照合（2026-12-18、対象 OT）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：51 件（retired を除く）
- DOI を Crossref で解決：47 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：3 件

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
| OT-001 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| OT-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OT-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OT-004 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-005 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-006 | True | True | https://creativecommons.org/licenses/by/4.0/deed.de |  |
| OT-007 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OT-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OT-009 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| OT-010 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| OT-011 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-012 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| OT-013 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| OT-014 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| OT-015 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| OT-016 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| OT-017 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| OT-018 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| OT-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OT-020 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-021 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-022 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| OT-023 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| OT-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OT-025 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| OT-026 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| OT-027 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| OT-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OT-029 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-030 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-031 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OT-033 | True | True | https://www.karger.com/Services/SiteLicenses |  |
| OT-034 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-035 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-036 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-037 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-038 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| OT-039 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| OT-040 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OT-041 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| OT-042 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| OT-043 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| OT-044 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| OT-045 | False | True | — |  |
| OT-046 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-047 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-048 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| OT-049 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| OT-050 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| OT-051 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
