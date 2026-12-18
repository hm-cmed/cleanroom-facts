# Phase 3：識別子とライセンスの照合（2026-12-18、対象 IG）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：19 件（retired を除く）
- DOI を Crossref で解決：14 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：2 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：2 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| IG-014 | GOV_US | RESTRICTED | https://www.elsevier.com/tdm/userlicense/1.0/ |
| IG-015 | GOV_US | RESTRICTED | https://www.elsevier.com/tdm/userlicense/1.0/ |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| — | | | なし |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| IG-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IG-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IG-003 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| IG-004 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IG-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IG-006 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| IG-007 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| IG-008 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IG-009 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IG-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IG-011 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| IG-012 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IG-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IG-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| IG-015 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| IG-016 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| IG-017 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| IG-018 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| IG-019 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
