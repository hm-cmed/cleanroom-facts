# Phase 3：識別子とライセンスの照合（2026-12-18、対象 LY）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：31 件（retired を除く）
- DOI を Crossref で解決：29 件
- 識別子を API で補完：5 件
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
| LY-011 | pmcid | PMC11702892 | DOI 10.1056/NEJMoa2115304 |
| LY-012 | pmcid | PMC11702892 | DOI 10.1056/NEJMoa2115304 |
| LY-017 | pmcid | PMC3901044 | DOI 10.1056/NEJMoa1308392 |
| LY-020 | pmcid | PMC4846284 | DOI 10.1200/JCO.2015.61.2267 |
| LY-028 | pmcid | PMC6436818 | DOI 10.1016/S0140-6736(18)32984-2 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| LY-001 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| LY-002 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| LY-003 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| LY-004 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| LY-005 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| LY-006 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| LY-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LY-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LY-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LY-010 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| LY-011 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| LY-012 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| LY-013 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| LY-014 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| LY-015 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| LY-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LY-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LY-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| LY-019 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LY-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LY-022 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| LY-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LY-024 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| LY-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| LY-026 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| LY-027 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| LY-028 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| LY-029 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| LY-030 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| LY-031 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| LY-032 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
