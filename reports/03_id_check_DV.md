# Phase 3：識別子とライセンスの照合（2026-12-18、対象 DV）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：22 件（retired を除く）
- DOI を Crossref で解決：15 件
- 識別子を API で補完：5 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：2 件
- 識別子なしで候補を出したもの：6 件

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
| DV-005 | pmcid | PMC6850610 | DOI 10.1111/dmcn.14132 |
| DV-009 | pmcid | PMC10042614 | DOI 10.15585/mmwr.ss7202a1 |
| DV-012 | pmcid | PMC6109107 | DOI 10.1016/S2215-0366(18)30269-4 |
| DV-014 | pmcid | PMC10823694 | DOI 10.1186/s13034-024-00710-6 |
| DV-018 | pmcid | PMC3687212 | DOI 10.1016/j.jfludis.2012.11.002 |

## 5. unresolved

- DV-003: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限
- DV-017: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| DV-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| DV-002 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| DV-003 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限 |
| DV-004 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| DV-005 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DV-006 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| DV-007 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| DV-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DV-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DV-010 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| DV-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DV-012 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| DV-013 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| DV-014 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| DV-015 | True | True | http://www.springer.com/tdm |  |
| DV-016 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| DV-017 | True | None | https://www.elsevier.com/tdm/userlicense/1.0/ | unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限 |
| DV-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| DV-019 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| DV-020 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DV-021 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| DV-022 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
