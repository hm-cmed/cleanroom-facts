# Phase 3：識別子とライセンスの照合（2026-12-18、対象 SP）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：30 件（retired を除く）
- DOI を Crossref で解決：24 件
- 識別子を API で補完：7 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：4 件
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
| SP-010 | pmcid | PMC2576513 | DOI 10.1056/NEJMoa0707136 |
| SP-015 | pmcid | PMC3913566 | DOI 10.1056/NEJMoa1307337 |
| SP-016 | pmcid | PMC5795289 | DOI 10.1186/s13013-017-0145-8 |
| SP-020 | pmcid | PMC12410088 | DOI 10.1097/BRS.0000000000005270 |
| SP-021 | pmcid | PMC12410088 | DOI 10.1097/BRS.0000000000005270 |
| SP-024 | pmcid | PMC9023327 | DOI 10.7759/cureus.23408 |
| SP-026 | pmcid | PMC6440254 | DOI 10.1001/jamaneurol.2018.2734 |

## 5. unresolved

- SP-009: https://api.crossref.org/works/10.1186/1471-2474-8-102: 再試行の上限
- SP-014: https://api.crossref.org/works/10.1097/PEP.0000000000001114: 再試行の上限
- SP-022: https://api.crossref.org/works/10.1007/s11926-025-01206-8: 再試行の上限
- SP-025: https://api.crossref.org/works/10.3389/fmed.2026.1897474: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| SP-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SP-002 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| SP-003 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| SP-004 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| SP-005 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| SP-006 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SP-007 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SP-008 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| SP-009 | False | None | — | unresolved：https://api.crossref.org/works/10.1186/1471-2474-8-102: 再試行の上限 |
| SP-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SP-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SP-012 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SP-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SP-014 | False | None | — | unresolved：https://api.crossref.org/works/10.1097/PEP.0000000000001114: 再試行の上限 |
| SP-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SP-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SP-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SP-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SP-019 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| SP-020 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| SP-021 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| SP-022 | False | None | — | unresolved：https://api.crossref.org/works/10.1007/s11926-025-01206-8: 再試行の上限 |
| SP-023 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| SP-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SP-025 | False | None | — | unresolved：https://api.crossref.org/works/10.3389/fmed.2026.1897474: 再試行の上限 |
| SP-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SP-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SP-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SP-029 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| SP-030 | True | True | http://creativecommons.org/licenses/by-nc/2.0 |  |
