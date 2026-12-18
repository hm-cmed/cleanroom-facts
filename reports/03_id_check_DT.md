# Phase 3：識別子とライセンスの照合（2026-12-18、対象 DT）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：38 件（retired を除く）
- DOI を Crossref で解決：34 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：6 件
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

- DT-006: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限
- DT-007: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi: 再試行の上限
- DT-036: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限
- DT-037: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限
- DT-038: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限
- DT-039: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| DT-003 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| DT-004 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DT-006 | True | None | https://creativecommons.org/licenses/by-nc/4.0 | unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限 |
| DT-007 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi: 再試行の上限 |
| DT-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DT-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DT-013 | False | True | — |  |
| DT-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DT-015 | False | True | — |  |
| DT-016 | False | True | — |  |
| DT-017 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| DT-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| DT-019 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| DT-020 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| DT-021 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| DT-022 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| DT-023 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| DT-024 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| DT-025 | True | True | http://www.springer.com/tdm |  |
| DT-026 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| DT-027 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| DT-028 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| DT-029 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| DT-030 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| DT-031 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| DT-032 | True | True | http://doi.wiley.com/10.1002/tdm_license_1.1 |  |
| DT-034 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DT-035 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DT-036 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限 |
| DT-037 | True | None | https://www.elsevier.com/tdm/userlicense/1.0/ | unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限 |
| DT-038 | True | None | https://creativecommons.org/licenses/by/4.0 | unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限 |
| DT-039 | True | None | https://www.elsevier.com/tdm/userlicense/1.0/ | unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi: 再試行の上限 |
| DT-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DT-041 | True | True | http://creativecommons.org/licenses/by-nc/4.0 |  |
| DT-042 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| DT-043 | True | True | http://creativecommons.org/licenses/by-nc/4.0 |  |
| DT-044 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DT-045 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
