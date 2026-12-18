# Phase 3：識別子とライセンスの照合（2026-12-18、対象 PB）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：18 件（retired を除く）
- DOI を Crossref で解決：14 件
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
| PB-004 | pmcid | PMC9345633 | DOI 10.1097/HS9.0000000000000732 |
| PB-007 | pmcid | PMC12144679 | DOI 10.1111/ped.70075 |
| PB-008 | pmcid | PMC10390339 | DOI 10.1016/S2352-3026(23)00118-7 |
| PB-017 | pmcid | PMC4979194 | DOI 10.1200/JCO.2014.59.5827 |
| PB-018 | pmcid | PMC4979194 | DOI 10.1200/JCO.2014.59.5827 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| PB-001 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| PB-002 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PB-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PB-004 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| PB-005 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PB-006 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| PB-007 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| PB-008 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| PB-009 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PB-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PB-011 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PB-012 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PB-013 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PB-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PB-015 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PB-016 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PB-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PB-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
