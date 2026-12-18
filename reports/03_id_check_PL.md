# Phase 3：識別子とライセンスの照合（2026-12-18、対象 PL）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：34 件（retired を除く）
- DOI を Crossref で解決：9 件
- 識別子を API で補完：5 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
- 識別子なしで候補を出したもの：9 件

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
| PL-001 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| PL-002 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| PL-003 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| PL-004 | pmid | 37553157 | DOI 10.1136/thorax-2023-220304 |
| PL-033 | pmid | 33090900 | DOI 10.1177/0145561320965212 |

## 5. unresolved

- PL-031: https://doi.org/ra/10.3978: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3978 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| PL-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PL-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PL-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PL-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PL-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-006 | False | True | — |  |
| PL-007 | False | True | — |  |
| PL-008 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-009 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-010 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-012 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-015 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PL-016 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PL-017 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-019 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PL-020 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PL-021 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PL-022 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PL-023 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PL-025 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-026 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PL-027 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PL-028 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| PL-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PL-030 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| PL-031 | False | None | — | unresolved：https://doi.org/ra/10.3978: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3978 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| PL-032 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| PL-033 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| PL-034 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
