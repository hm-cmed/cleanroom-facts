# Phase 3：識別子とライセンスの照合（2026-12-18、対象 RX）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：24 件（retired を除く）
- DOI を Crossref で解決：15 件
- 識別子を API で補完：18 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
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
| RX-001 | pmid | 38138876 | DOI 10.3390/jpm13121649 |
| RX-001 | pmcid | PMC10744930 | DOI 10.3390/jpm13121649 |
| RX-002 | pmid | 38138876 | DOI 10.3390/jpm13121649 |
| RX-002 | pmcid | PMC10744930 | DOI 10.3390/jpm13121649 |
| RX-003 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| RX-004 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| RX-005 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| RX-006 | pmid | 34949706 | DOI 10.1183/13993003.01499-2021 |
| RX-007 | pmid | 34949706 | DOI 10.1183/13993003.01499-2021 |
| RX-008 | pmid | 34949706 | DOI 10.1183/13993003.01499-2021 |
| RX-009 | pmid | 34949706 | DOI 10.1183/13993003.01499-2021 |
| RX-010 | pmid | 34949706 | DOI 10.1183/13993003.01499-2021 |
| RX-013 | pmid | 20864792 | DOI 10.2332/allergolint.10-OA-0197 |
| RX-014 | pmid | 23663438 | DOI 10.1186/1465-9921-14-50 |
| RX-014 | pmcid | PMC3655828 | DOI 10.1186/1465-9921-14-50 |
| RX-017 | pmid | 28860265 | DOI 10.1183/13993003.02426-2016 |
| RX-018 | pmid | 28860265 | DOI 10.1183/13993003.02426-2016 |
| RX-019 | pmid | 28860265 | DOI 10.1183/13993003.02426-2016 |

## 5. unresolved

- RX-020: https://api.crossref.org/works: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| RX-001 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| RX-002 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| RX-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RX-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RX-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RX-006 | True | True | https://www.ersjournals.com/user-licence |  |
| RX-007 | True | True | https://www.ersjournals.com/user-licence |  |
| RX-008 | True | True | https://www.ersjournals.com/user-licence |  |
| RX-009 | True | True | https://www.ersjournals.com/user-licence |  |
| RX-010 | True | True | https://www.ersjournals.com/user-licence |  |
| RX-011 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RX-012 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RX-013 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| RX-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RX-015 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RX-016 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RX-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RX-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RX-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RX-020 | False | None | — | unresolved：https://api.crossref.org/works: 再試行の上限 |
| RX-021 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RX-022 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RX-023 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RX-025 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
