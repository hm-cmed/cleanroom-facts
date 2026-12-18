# Phase 3：識別子とライセンスの照合（2026-12-18、対象 VI）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：33 件（retired を除く）
- DOI を Crossref で解決：25 件
- 識別子を API で補完：7 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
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
| VI-001 | pmcid | PMC9411419 | DOI 10.1016/S0140-6736(22)00982-5 |
| VI-003 | pmcid | PMC11369965 | DOI 10.1016/S0140-6736(24)01307-2 |
| VI-004 | pmcid | PMC7613574 | DOI 10.1016/S0140-6736(22)00478-0 |
| VI-005 | pmcid | PMC9940918 | DOI 10.1016/S2352-4642(22)00321-2 |
| VI-008 | pmcid | PMC8013702 | DOI 10.3389/fimmu.2021.582946 |
| VI-012 | pmcid | PMC4514442 | DOI 10.1016/S0140-6736(14)60539-0 |
| VI-016 | pmcid | PMC9951172 | DOI 10.1186/s12929-023-00908-4 |

## 5. unresolved

- VI-019: https://api.crossref.org/works/10.1016/j.survophthal.2015.04.001: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| VI-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VI-002 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VI-003 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| VI-004 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| VI-005 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VI-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VI-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VI-008 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| VI-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VI-010 | False | True | — |  |
| VI-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VI-012 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VI-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VI-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VI-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VI-016 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| VI-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VI-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VI-019 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/j.survophthal.2015.04.001: 再試行の上限 |
| VI-020 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VI-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VI-022 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VI-023 | False | True | — |  |
| VI-024 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| VI-025 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| VI-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VI-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VI-028 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| VI-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VI-030 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| VI-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| VI-032 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| VI-033 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
