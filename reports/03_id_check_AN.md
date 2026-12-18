# Phase 3：識別子とライセンスの照合（2026-12-18、対象 AN）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：29 件（retired を除く）
- DOI を Crossref で解決：25 件
- 識別子を API で補完：13 件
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
| AN-001 | pmcid | PMC12091269 | DOI 10.1038/s41572-024-00519-9 |
| AN-002 | pmcid | PMC12091269 | DOI 10.1038/s41572-024-00519-9 |
| AN-003 | pmcid | PMC12091269 | DOI 10.1038/s41572-024-00519-9 |
| AN-004 | pmcid | PMC7905302 | DOI 10.2176/nmc.st.2020-0292 |
| AN-007 | pmcid | PMC12091269 | DOI 10.1038/s41572-024-00519-9 |
| AN-010 | pmcid | PMC8193807 | DOI 10.2174/1573396315666191018161535 |
| AN-012 | pmcid | PMC3770179 | DOI 10.1056/NEJMoa1014379 |
| AN-016 | pmcid | PMC8354850 | DOI 10.1038/s41436-021-01170-5 |
| AN-017 | pmcid | PMC8607578 | DOI 10.1186/s13023-021-02121-8 |
| AN-018 | pmcid | PMC1735122 | DOI 10.1136/jmg.39.5.311 |
| AN-022 | pmcid | PMC3749068 | DOI 10.1056/NEJMoa1213507 |
| AN-026 | pmcid | PMC2744281 | DOI 10.1212/WNL.0b013e3181b783f7 |
| AN-029 | pmcid | PMC6779591 | DOI 10.1002/14651858.CD001408.pub2 |

## 5. unresolved

- AN-013: https://api.crossref.org/works/10.7759/cureus.1852: 再試行の上限
- AN-025: https://api.crossref.org/works/10.1212/WNL.0b013e3181b783f7: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| AN-001 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| AN-002 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| AN-003 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| AN-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AN-005 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AN-006 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AN-007 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| AN-008 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AN-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AN-010 | True | True | https://creativecommons.org/licenses/by/4.0/legalcode |  |
| AN-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| AN-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AN-013 | False | None | — | unresolved：https://api.crossref.org/works/10.7759/cureus.1852: 再試行の上限 |
| AN-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AN-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AN-016 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AN-017 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| AN-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AN-019 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AN-020 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AN-021 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AN-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AN-023 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AN-024 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AN-025 | False | None | — | unresolved：https://api.crossref.org/works/10.1212/WNL.0b013e3181b783f7: 再試行の上限 |
| AN-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AN-027 | False | True | — |  |
| AN-028 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| AN-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
