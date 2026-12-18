# Phase 3：識別子とライセンスの照合（2026-12-18、対象 CX）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：21 件（retired を除く）
- DOI を Crossref で解決：14 件
- 識別子を API で補完：14 件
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
| CX-003 | pmid | 28286246 | DOI 10.1016/j.hrthm.2017.03.005 |
| CX-004 | pmid | 28286246 | DOI 10.1016/j.hrthm.2017.03.005 |
| CX-005 | pmid | 28286246 | DOI 10.1016/j.hrthm.2017.03.005 |
| CX-006 | pmid | 28286246 | DOI 10.1016/j.hrthm.2017.03.005 |
| CX-007 | pmid | 19228821 | DOI 10.1161/CIRCULATIONAHA.108.191096 |
| CX-008 | pmid | 19228821 | DOI 10.1161/CIRCULATIONAHA.108.191096 |
| CX-009 | pmid | 19228821 | DOI 10.1161/CIRCULATIONAHA.108.191096 |
| CX-010 | pmid | 19228822 | DOI 10.1161/CIRCULATIONAHA.108.191095 |
| CX-011 | pmid | 19228822 | DOI 10.1161/CIRCULATIONAHA.108.191095 |
| CX-012 | pmid | 19228822 | DOI 10.1161/CIRCULATIONAHA.108.191095 |
| CX-013 | pmid | 25559473 | DOI 10.1016/j.echo.2014.10.003 |
| CX-014 | pmid | 25559473 | DOI 10.1016/j.echo.2014.10.003 |
| CX-015 | pmid | 25559473 | DOI 10.1016/j.echo.2014.10.003 |
| CX-016 | pmid | 25559473 | DOI 10.1016/j.echo.2014.10.003 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| CX-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| CX-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| CX-003 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CX-004 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CX-005 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CX-006 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CX-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| CX-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| CX-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| CX-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| CX-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| CX-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| CX-013 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CX-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CX-015 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CX-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CX-017 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| CX-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| CX-019 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| CX-020 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| CX-021 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
