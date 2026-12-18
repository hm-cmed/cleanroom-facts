# Phase 3：識別子とライセンスの照合（2026-12-18、対象 SM）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：10 件（retired を除く）
- DOI を Crossref で解決：6 件
- 識別子を API で補完：4 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：1 件
- 識別子なしで候補を出したもの：0 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| SM-008 | OPEN | RESTRICTED | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| SM-006 | pmcid | PMC9050565 | DOI 10.1016/S2213-2600(21)00511-7 |
| SM-008 | pmcid | PMC5781309 | DOI 10.1136/bmj.j5855 |
| SM-010 | pmid | 42011820 | DOI 10.1002/14651858.CD001055.pub6 |
| SM-010 | pmcid | PMC13097252 | DOI 10.1002/14651858.CD001055.pub6 |

## 5. unresolved

- SM-005: https://api.crossref.org/works/10.1002/14651858.CD006103.pub8: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| SM-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SM-002 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SM-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SM-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SM-005 | False | None | — | unresolved：https://api.crossref.org/works/10.1002/14651858.CD006103.pub8: 再試行の上限 |
| SM-006 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| SM-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SM-008 | True | True | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |  |
| SM-009 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| SM-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
