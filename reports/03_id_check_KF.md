# Phase 3：識別子とライセンスの照合（2026-12-18、対象 KF）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：41 件（retired を除く）
- DOI を Crossref で解決：40 件
- 識別子を API で補完：2 件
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
| KF-027 | doi | 10.12659/msm.881937 | PMID 21873947 の esummary |
| KF-040 | pmcid | PMC10947768 | DOI 10.1053/j.ajkd.2021.12.016 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| KF-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-004 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| KF-005 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| KF-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-007 | True | True | http://creativecommons.org/licenses/by/2.0/ |  |
| KF-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| KF-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-013 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KF-014 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| KF-015 | True | True | http://www.springer.com/tdm |  |
| KF-016 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KF-017 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| KF-018 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| KF-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-020 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| KF-021 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| KF-022 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| KF-023 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| KF-024 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KF-025 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KF-026 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| KF-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-030 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| KF-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-032 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KF-033 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| KF-034 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-035 | True | True | http://www.bmj.org/licenses/tdm/1.0/terms-and-conditions.html |  |
| KF-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-037 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KF-038 | True | True | http://www.springer.com/tdm |  |
| KF-039 | True | True | http://www.springer.com/tdm |  |
| KF-040 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KF-041 | False | True | — |  |
