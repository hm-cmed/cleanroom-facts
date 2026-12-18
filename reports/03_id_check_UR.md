# Phase 3：識別子とライセンスの照合（2026-12-18、対象 UR）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：43 件（retired を除く）
- DOI を Crossref で解決：36 件
- 識別子を API で補完：1 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：2 件
- 識別子なしで候補を出したもの：5 件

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
| UR-002 | pmcid | PMC5131734 | DOI 10.1136/bmj.i6112 |

## 5. unresolved

- UR-013: https://api.crossref.org/works/10.1186/s12916-017-0835-3: 再試行の上限
- UR-014: https://api.crossref.org/works/10.1093/cid/ciq257: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| UR-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| UR-002 | True | True | http://www.bmj.org/licenses/tdm/1.0/terms-and-conditions.html |  |
| UR-003 | True | None | http://www.elsevier.com/tdm/userlicense/1.0/ | PubMed に DOI の登録なし（PMID なし） |
| UR-004 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| UR-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-008 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| UR-009 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| UR-010 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| UR-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-012 | True | True | http://creativecommons.org/licenses/by-nc/3.0 |  |
| UR-013 | False | None | — | unresolved：https://api.crossref.org/works/10.1186/s12916-017-0835-3: 再試行の上限 |
| UR-014 | False | None | — | unresolved：https://api.crossref.org/works/10.1093/cid/ciq257: 再試行の上限 |
| UR-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-017 | True | True | http://creativecommons.org/licenses/by-nc/3.0 |  |
| UR-018 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| UR-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-024 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| UR-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-026 | True | None | http://www.elsevier.com/tdm/userlicense/1.0/ | PubMed に DOI の登録なし（PMID なし） |
| UR-027 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| UR-028 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| UR-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-030 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| UR-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-032 | True | True | http://onlinelibrary.wiley.com/termsAndConditions |  |
| UR-033 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| UR-034 | True | True | http://creativecommons.org/licenses/by-nc-nd/3.0/ |  |
| UR-035 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| UR-036 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| UR-037 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| UR-038 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| UR-039 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| UR-040 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| UR-041 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-042 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UR-043 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
