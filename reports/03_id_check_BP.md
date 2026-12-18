# Phase 3：識別子とライセンスの照合（2026-12-18、対象 BP）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：77 件（retired を除く）
- DOI を Crossref で解決：34 件
- 識別子を API で補完：28 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：18 件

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
| BP-025 | pmid | 35994093 | DOI 10.1007/s00535-022-01911-6 |
| BP-026 | pmid | 35994093 | DOI 10.1007/s00535-022-01911-6 |
| BP-027 | pmid | 35994093 | DOI 10.1007/s00535-022-01911-6 |
| BP-028 | pmid | 35994093 | DOI 10.1007/s00535-022-01911-6 |
| BP-029 | pmid | 35994093 | DOI 10.1007/s00535-022-01911-6 |
| BP-030 | pmid | 35994093 | DOI 10.1007/s00535-022-01911-6 |
| BP-031 | pmid | 35994093 | DOI 10.1007/s00535-022-01911-6 |
| BP-032 | pmid | 35994093 | DOI 10.1007/s00535-022-01911-6 |
| BP-033 | pmid | 35994093 | DOI 10.1007/s00535-022-01911-6 |
| BP-034 | pmid | 35994093 | DOI 10.1007/s00535-022-01911-6 |
| BP-039 | pmid | 36920680 | DOI 10.1007/s10147-023-02317-x |
| BP-040 | pmid | 36920680 | DOI 10.1007/s10147-023-02317-x |
| BP-041 | pmid | 36920680 | DOI 10.1007/s10147-023-02317-x |
| BP-042 | pmid | 36920680 | DOI 10.1007/s10147-023-02317-x |
| BP-043 | pmid | 36920680 | DOI 10.1007/s10147-023-02317-x |
| BP-044 | pmid | 36920680 | DOI 10.1007/s10147-023-02317-x |
| BP-053 | pmid | 37452855 | DOI 10.1007/s00535-023-02014-6 |
| BP-054 | pmid | 37452855 | DOI 10.1007/s00535-023-02014-6 |
| BP-055 | pmid | 37452855 | DOI 10.1007/s00535-023-02014-6 |
| BP-056 | pmid | 37452855 | DOI 10.1007/s00535-023-02014-6 |
| BP-057 | pmid | 37452855 | DOI 10.1007/s00535-023-02014-6 |
| BP-058 | pmid | 37452855 | DOI 10.1007/s00535-023-02014-6 |
| BP-059 | pmid | 37452855 | DOI 10.1007/s00535-023-02014-6 |
| BP-060 | pmid | 37452855 | DOI 10.1007/s00535-023-02014-6 |
| BP-061 | pmid | 37452855 | DOI 10.1007/s00535-023-02014-6 |
| BP-071 | pmcid | PMC9038818 | DOI 10.1007/s00330-021-08384-w |
| BP-072 | pmcid | PMC9038818 | DOI 10.1007/s00330-021-08384-w |
| BP-073 | pmcid | PMC9038818 | DOI 10.1007/s00330-021-08384-w |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| BP-001 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-002 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-003 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-004 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-005 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-006 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-008 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-009 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-010 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-012 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-013 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-014 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-015 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-016 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-017 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-018 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-019 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-020 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-021 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-022 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-023 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| BP-025 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-026 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-027 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-028 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-029 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-030 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-031 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-032 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-033 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-034 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-035 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-036 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-037 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-038 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-039 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-040 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-041 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-042 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-043 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-044 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-045 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-046 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-047 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| BP-048 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-049 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-050 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-051 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-052 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-053 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-054 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-055 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-056 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-057 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-058 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-059 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-060 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-061 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-062 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-063 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-064 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-065 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-066 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-067 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-068 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BP-069 | True | True | http://www.springer.com/tdm |  |
| BP-070 | True | True | http://www.springer.com/tdm |  |
| BP-071 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-072 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-073 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BP-074 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| BP-075 | True | True | http://creativecommons.org/licenses/by/4.0 |  |
| BP-076 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| BP-077 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
