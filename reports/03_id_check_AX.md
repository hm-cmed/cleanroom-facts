# Phase 3：識別子とライセンスの照合（2026-12-18、対象 AX）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：25 件（retired を除く）
- DOI を Crossref で解決：19 件
- 識別子を API で補完：7 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
- 識別子なしで候補を出したもの：5 件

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
| AX-003 | pmcid | PMC8767458 | DOI 10.1136/bmj-2021-066084 |
| AX-004 | pmcid | PMC11102089 | DOI 10.2147/NDT.S456276 |
| AX-006 | pmcid | PMC10496046 | DOI 10.1002/npr2.12365 |
| AX-012 | pmcid | PMC8478440 | DOI 10.1002/14651858.CD007662.pub3 |
| AX-015 | pmcid | PMC8725683 | DOI 10.1080/20008198.2020.1802920 |
| AX-017 | pmcid | PMC12406319 | DOI 10.1080/20008066.2025.2545734 |
| AX-019 | pmcid | PMC6794707 | DOI 10.3238/arztebl.2019.0553 |

## 5. unresolved

- AX-009: https://api.crossref.org/works/10.14389/jsad.17.1_112: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| AX-001 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| AX-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AX-003 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| AX-004 | True | True | https://creativecommons.org/licenses/by-nc/3.0/ |  |
| AX-005 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AX-006 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AX-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AX-008 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AX-009 | False | None | — | unresolved：https://api.crossref.org/works/10.14389/jsad.17.1_112: 再試行の上限 |
| AX-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AX-011 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AX-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AX-013 | True | True | http://www.springer.com/tdm |  |
| AX-014 | True | True | https://www.acpjournals.org/journal/aim/text-and-data-mining |  |
| AX-015 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| AX-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AX-017 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| AX-018 | True | True | http://www.bmj.com/company/legal-information/terms-conditions/legal-information/tdm-licencepolicy |  |
| AX-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AX-020 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| AX-021 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AX-022 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AX-023 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AX-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AX-025 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
