# Phase 3：識別子とライセンスの照合（2026-12-18、対象 BD）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：19 件（retired を除く）
- DOI を Crossref で解決：16 件
- 識別子を API で補完：6 件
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
| BD-004 | pmcid | PMC2267485 | DOI 10.1007/s00198-007-0543-5 |
| BD-009 | pmcid | PMC7872333 | DOI 10.1002/jbm4.10428 |
| BD-011 | pmcid | PMC4880117 | DOI 10.1210/jc.2015-2175 |
| BD-012 | pmcid | PMC7136170 | DOI 10.1038/s41581-019-0152-5 |
| BD-018 | pmcid | PMC6318916 | DOI 10.1186/s13023-018-0972-6 |
| BD-019 | pmcid | PMC6318916 | DOI 10.1186/s13023-018-0972-6 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| BD-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BD-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BD-004 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| BD-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BD-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BD-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BD-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BD-009 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| BD-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BD-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BD-012 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BD-013 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| BD-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BD-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BD-016 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| BD-017 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BD-018 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| BD-019 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| BD-020 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
