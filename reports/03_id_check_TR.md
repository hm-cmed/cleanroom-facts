# Phase 3：識別子とライセンスの照合（2026-12-18、対象 TR）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：31 件（retired を除く）
- DOI を Crossref で解決：29 件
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
| TR-030 | pmid | 42147553 | DOI 10.7759/cureus.107162 |
| TR-030 | pmcid | PMC13179728 | DOI 10.7759/cureus.107162 |

## 5. unresolved

- TR-014: https://api.crossref.org/works/10.1016/j.otc.2008.01.006: 再試行の上限
- TR-027: https://api.crossref.org/works/10.1016/j.ccc.2016.06.008: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| TR-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-002 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| TR-003 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| TR-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-006 | True | True | http://www.springer.com/tdm |  |
| TR-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-009 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TR-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TR-011 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TR-012 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| TR-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-014 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/j.otc.2008.01.006: 再試行の上限 |
| TR-015 | True | True | http://doi.wiley.com/10.1002/tdm_license_1.1 |  |
| TR-016 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| TR-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TR-019 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| TR-020 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| TR-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-023 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| TR-024 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| TR-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-026 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TR-027 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/j.ccc.2016.06.008: 再試行の上限 |
| TR-028 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TR-029 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| TR-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TR-031 | True | True | http://www.springer.com/tdm |  |
