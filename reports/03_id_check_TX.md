# Phase 3：識別子とライセンスの照合（2026-12-18、対象 TX）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：20 件（retired を除く）
- DOI を Crossref で解決：14 件
- 識別子を API で補完：1 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：3 件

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
| TX-006 | pmcid | PMC11231944 | DOI 10.1093/eurheartj/ehae362 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| TX-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TX-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| TX-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TX-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TX-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TX-006 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TX-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| TX-008 | True | True | http://www.springer.com/tdm |  |
| TX-009 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| TX-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TX-011 | True | True | http://www.springer.com/tdm |  |
| TX-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TX-013 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TX-014 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| TX-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TX-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TX-017 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TX-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| TX-019 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| TX-020 | True | True | https://creativecommons.org/publicdomain/zero/1.0/ |  |
