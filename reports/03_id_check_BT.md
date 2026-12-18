# Phase 3：識別子とライセンスの照合（2026-12-18、対象 BT）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：21 件（retired を除く）
- DOI を Crossref で解決：21 件
- 識別子を API で補完：12 件
- 食い違い：0 件
- source_class の判定差：2 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：0 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| BT-005 | OPEN | RESTRICTED | http://creativecommons.org/licenses/by-nc-nd/4.0/ |
| BT-006 | OPEN | RESTRICTED | http://creativecommons.org/licenses/by-nc-nd/4.0/ |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| BT-001 | pmcid | PMC8328013 | DOI 10.1093/neuonc/noab106 |
| BT-003 | pmcid | PMC5820703 | DOI 10.1001/jama.2017.18718 |
| BT-004 | pmcid | PMC5170873 | DOI 10.1056/NEJMoa1500925 |
| BT-005 | pmcid | PMC11148853 | DOI 10.1002/hem3.89 |
| BT-006 | pmcid | PMC11148853 | DOI 10.1002/hem3.89 |
| BT-008 | pmcid | PMC8972311 | DOI 10.1093/neuonc/noab252 |
| BT-009 | pmcid | PMC8972311 | DOI 10.1093/neuonc/noab252 |
| BT-010 | pmcid | PMC10113344 | DOI 10.1007/s10014-023-00460-x |
| BT-012 | pmcid | PMC8563316 | DOI 10.1093/neuonc/noab150 |
| BT-015 | pmcid | PMC6954440 | DOI 10.1093/neuonc/noz153 |
| BT-018 | pmcid | PMC10619142 | DOI 10.1016/j.esmoop.2023.101624 |
| BT-019 | pmcid | PMC3151370 | DOI 10.1007/s11060-010-0465-5 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| BT-001 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| BT-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BT-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BT-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BT-005 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| BT-006 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| BT-007 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| BT-008 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| BT-009 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| BT-010 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BT-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BT-012 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| BT-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BT-014 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| BT-015 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| BT-016 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| BT-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BT-018 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| BT-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BT-020 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| BT-021 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
