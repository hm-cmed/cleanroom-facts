# Phase 3：識別子とライセンスの照合（2026-12-18、対象 RO）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：44 件（retired を除く）
- DOI を Crossref で解決：18 件
- 識別子を API で補完：13 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：2 件
- 識別子なしで候補を出したもの：19 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| RO-036 | OPEN | RESTRICTED | http://www.springer.com/tdm |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| RO-016 | pmid | 36959028 | DOI 10.1016/j.alit.2023.02.006 |
| RO-028 | pmid | 41016738 | DOI 10.1183/13993003.01126-2025 |
| RO-029 | pmid | 25618845 | DOI 10.1002/14651858.CD007716.pub4 |
| RO-029 | pmcid | PMC6464977 | DOI 10.1002/14651858.CD007716.pub4 |
| RO-032 | pmid | 41859138 | DOI 10.3389/fmed.2026.1779715 |
| RO-032 | pmcid | PMC12996173 | DOI 10.3389/fmed.2026.1779715 |
| RO-033 | pmid | 41859138 | DOI 10.3389/fmed.2026.1779715 |
| RO-033 | pmcid | PMC12996173 | DOI 10.3389/fmed.2026.1779715 |
| RO-036 | pmid | 24980209 | DOI 10.1186/1749-8090-9-117 |
| RO-036 | pmcid | PMC4104740 | DOI 10.1186/1749-8090-9-117 |
| RO-040 | pmid | 35183132 | DOI 10.1186/s12890-022-01862-x |
| RO-040 | pmcid | PMC8858525 | DOI 10.1186/s12890-022-01862-x |
| RO-042 | pmid | 41016738 | DOI 10.1183/13993003.01126-2025 |

## 5. unresolved

- RO-026: https://doi.org/ra/10.3978: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3978 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))
- RO-027: https://doi.org/ra/10.3978: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3978 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| RO-001 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| RO-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RO-003 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| RO-004 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| RO-005 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-006 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-007 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-008 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-009 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-010 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-011 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-012 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-013 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-014 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-015 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| RO-016 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| RO-017 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RO-018 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-019 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-020 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-021 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-022 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-023 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-025 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RO-026 | False | None | — | unresolved：https://doi.org/ra/10.3978: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3978 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| RO-027 | False | None | — | unresolved：https://doi.org/ra/10.3978: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.3978 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| RO-028 | True | True | https://publications.ersnet.org/user-licence |  |
| RO-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RO-030 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-031 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RO-032 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| RO-033 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| RO-034 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| RO-035 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| RO-036 | True | True | http://www.springer.com/tdm |  |
| RO-037 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| RO-038 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| RO-039 | False | True | — |  |
| RO-040 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| RO-041 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| RO-042 | True | True | https://publications.ersnet.org/user-licence |  |
| RO-043 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| RO-044 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
