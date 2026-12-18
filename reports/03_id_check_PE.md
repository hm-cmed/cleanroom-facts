# Phase 3：識別子とライセンスの照合（2026-12-18、対象 PE）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：40 件（retired を除く）
- DOI を Crossref で解決：33 件
- 識別子を API で補完：1 件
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
| PE-034 | pmid | 31396739 | DOI 10.1007/s00383-019-04542-w |

## 5. unresolved

- PE-018: https://api.crossref.org/works/10.1097/MPG.0000000000001334: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| PE-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PE-002 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PE-003 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| PE-004 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PE-005 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PE-006 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PE-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PE-008 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PE-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PE-010 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| PE-011 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| PE-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PE-013 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PE-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PE-015 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PE-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PE-017 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PE-018 | False | None | — | unresolved：https://api.crossref.org/works/10.1097/MPG.0000000000001334: 再試行の上限 |
| PE-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PE-020 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PE-021 | True | True | http://www.springer.com/tdm |  |
| PE-022 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| PE-023 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PE-024 | True | True | https://www.springer.com/tdm |  |
| PE-025 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PE-026 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PE-027 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PE-028 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PE-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PE-030 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| PE-031 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PE-032 | True | True | http://creativecommons.org/licenses/by/2.0 |  |
| PE-033 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PE-034 | True | True | http://www.springer.com/tdm |  |
| PE-035 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PE-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PE-037 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| PE-038 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PE-039 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PE-040 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
