# Phase 3：識別子とライセンスの照合（2026-12-18、対象 CT）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：21 件（retired を除く）
- DOI を Crossref で解決：18 件
- 識別子を API で補完：1 件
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
| CT-014 | pmcid | PMC5736307 | DOI 10.1136/annrheumdis-2017-211468 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| CT-001 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| CT-002 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| CT-003 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| CT-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| CT-005 | False | True | — |  |
| CT-006 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CT-007 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| CT-008 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| CT-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| CT-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CT-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| CT-012 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CT-013 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| CT-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| CT-015 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| CT-016 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| CT-017 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| CT-018 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| CT-019 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| CT-020 | False | True | — |  |
| CT-021 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
