# Phase 3：識別子とライセンスの照合（2026-12-18、対象 AR）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：42 件（retired を除く）
- DOI を Crossref で解決：42 件
- 識別子を API で補完：0 件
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
| — | | | なし |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| AR-001 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-002 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AR-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AR-004 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-005 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-006 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AR-007 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AR-008 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-009 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AR-011 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| AR-012 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-013 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AR-015 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| AR-016 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-017 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-018 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-019 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| AR-020 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AR-021 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-022 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AR-023 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-024 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AR-026 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AR-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AR-029 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AR-030 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AR-031 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AR-032 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AR-033 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-034 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AR-035 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AR-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AR-037 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| AR-038 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-039 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-040 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AR-041 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| AR-042 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
