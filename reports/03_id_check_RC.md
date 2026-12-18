# Phase 3：識別子とライセンスの照合（2026-12-18、対象 RC）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：33 件（retired を除く）
- DOI を Crossref で解決：23 件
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
| RC-021 | pmid | 35070975 | PMCID PMC8770277 |
| RC-021 | doi | 10.3389/fonc.2021.771614 | PMCID PMC8770277 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| RC-001 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| RC-002 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| RC-003 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| RC-004 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| RC-005 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RC-006 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| RC-007 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| RC-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RC-009 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| RC-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RC-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RC-012 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RC-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RC-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RC-015 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| RC-016 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| RC-017 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RC-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RC-019 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| RC-020 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RC-021 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| RC-022 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RC-023 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RC-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RC-025 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RC-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RC-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RC-028 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| RC-029 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| RC-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RC-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RC-032 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| RC-033 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
