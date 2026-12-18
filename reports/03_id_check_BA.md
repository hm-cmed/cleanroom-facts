# Phase 3：識別子とライセンスの照合（2026-12-18、対象 BA）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：52 件（retired を除く）
- DOI を Crossref で解決：39 件
- 識別子を API で補完：4 件
- 食い違い：0 件
- source_class の判定差：2 件
- unresolved（API 失敗）：2 件
- 識別子なしで候補を出したもの：0 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| BA-007 | OPEN | RESTRICTED | http://www.springer.com/tdm |
| BA-039 | OPEN | RESTRICTED | https://www.elsevier.com/tdm/userlicense/1.0/ |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| BA-003 | pmcid | PMC7108032 | DOI 10.1093/cid/cis629 |
| BA-011 | pmcid | PMC10126893 | DOI 10.1017/S0950268823000328 |
| BA-017 | pmcid | PMC6437314 | DOI 10.1016/S1473-3099(18)30685-6 |
| BA-033 | pmcid | PMC8344968 | DOI 10.15585/mmwr.rr7004a1 |

## 5. unresolved

- BA-010: https://api.crossref.org/works/10.1128/CMR.00109-13: 再試行の上限
- BA-046: https://api.crossref.org/works/10.1016/j.jiac.2019.12.001: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| BA-001 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| BA-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-004 | True | True | http://www.springer.com/tdm |  |
| BA-005 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| BA-006 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| BA-007 | True | True | http://www.springer.com/tdm |  |
| BA-008 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| BA-009 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-010 | False | None | — | unresolved：https://api.crossref.org/works/10.1128/CMR.00109-13: 再試行の上限 |
| BA-011 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| BA-012 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-013 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| BA-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-017 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| BA-018 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| BA-019 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-020 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| BA-021 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| BA-022 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| BA-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-024 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| BA-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-026 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-027 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| BA-028 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-032 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| BA-033 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-034 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-035 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-036 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-037 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| BA-038 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| BA-039 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| BA-040 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-041 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-042 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| BA-043 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| BA-044 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| BA-045 | True | True | https://academic.oup.com/journals/pages/open_access/funder_policies/chorus/standard_publication_model |  |
| BA-046 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/j.jiac.2019.12.001: 再試行の上限 |
| BA-047 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-048 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| BA-049 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| BA-050 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BA-051 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| BA-052 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
