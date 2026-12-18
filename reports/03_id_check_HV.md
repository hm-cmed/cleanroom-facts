# Phase 3：識別子とライセンスの照合（2026-12-18、対象 HV）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：27 件（retired を除く）
- DOI を Crossref で解決：18 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
- 識別子なしで候補を出したもの：1 件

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
| — | | | なし |

## 5. unresolved

- HV-002: https://api.crossref.org/works/10.1056/NEJMoa035144: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| HV-001 | True | True | https://creativecommons.org/publicdomain/zero/1.0/ |  |
| HV-002 | False | None | — | unresolved：https://api.crossref.org/works/10.1056/NEJMoa035144: 再試行の上限 |
| HV-003 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| HV-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HV-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HV-006 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| HV-007 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| HV-008 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| HV-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HV-010 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HV-011 | True | True | https://www.cambridge.org/core/terms |  |
| HV-012 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HV-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HV-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HV-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HV-016 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HV-017 | True | True | https://www.springer.com/tdm |  |
| HV-018 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| HV-019 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| HV-020 | True | True | http://www.springer.com/tdm |  |
| HV-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HV-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HV-023 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HV-024 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| HV-025 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| HV-026 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HV-027 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
