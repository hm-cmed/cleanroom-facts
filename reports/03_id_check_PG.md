# Phase 3：識別子とライセンスの照合（2026-12-18、対象 PG）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：47 件（retired を除く）
- DOI を Crossref で解決：34 件
- 識別子を API で補完：1 件
- 食い違い：1 件
- source_class の判定差：1 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：2 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| PG-020 | pmid→書誌 | 31513365 | None; ;  2024 | 著者 None・雑誌 ・巻  のいずれも source にない |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| PG-011 | OPEN | RESTRICTED | http://www.springer.com/tdm |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| PG-042 | pmcid | PMC5446003 | DOI 10.1136/annrheumdis-2016-209770 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| PG-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PG-002 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PG-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PG-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PG-006 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| PG-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PG-008 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PG-009 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| PG-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PG-011 | True | True | http://www.springer.com/tdm |  |
| PG-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-013 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PG-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-015 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PG-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PG-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-018 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PG-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-020 | False | False | — | PubMed の書誌と source が合わない：著者 None・雑誌 ・巻  のいずれも source にない |
| PG-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PG-025 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PG-026 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PG-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-029 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PG-030 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PG-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-034 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PG-035 | True | True | https://www.diabetesjournals.org/content/license |  |
| PG-036 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PG-037 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| PG-038 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| PG-039 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PG-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PG-041 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| PG-042 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| PG-043 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PG-044 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PG-045 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PG-046 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PG-047 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PG-048 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
