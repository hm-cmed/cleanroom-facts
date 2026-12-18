# Phase 3：識別子とライセンスの照合（2026-12-18、対象 NX）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：18 件（retired を除く）
- DOI を Crossref で解決：13 件
- 識別子を API で補完：2 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：2 件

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
| NX-006 | pmcid | PMC3232636 | DOI 10.1179/204577211X13207446293695 |
| NX-011 | pmcid | PMC6340385 | DOI 10.1212/WNL.0000000000006697 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| NX-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NX-002 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NX-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NX-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NX-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NX-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NX-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NX-008 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NX-009 | True | True | https://academic.oup.com/journals/pages/about_us/legal/notices |  |
| NX-010 | True | True | https://academic.oup.com/journals/pages/about_us/legal/notices |  |
| NX-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NX-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NX-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NX-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NX-015 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| NX-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NX-017 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NX-018 | False | True | — |  |
