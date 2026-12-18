# Phase 3：識別子とライセンスの照合（2026-12-18、対象 ST）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：51 件（retired を除く）
- DOI を Crossref で解決：43 件
- 識別子を API で補完：11 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：3 件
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
| ST-004 | pmcid | PMC5345109 | DOI 10.1056/NEJMoa1603460 |
| ST-006 | pmcid | PMC3906609 | DOI 10.1016/S0140-6736(13)60986-1 |
| ST-008 | pmcid | PMC9389452 | DOI 10.1016/S1474-4422(22)00208-3 |
| ST-009 | pmcid | PMC9389452 | DOI 10.1016/S1474-4422(22)00208-3 |
| ST-033 | pmcid | PMC3714437 | DOI 10.1016/S1474-4422(13)70124-8 |
| ST-034 | pmcid | PMC4067036 | DOI 10.1056/NEJMoa1204133 |
| ST-038 | pmcid | PMC2932446 | DOI 10.1056/NEJMoa0912321 |
| ST-039 | pmcid | PMC3552515 | DOI 10.1056/NEJMoa1105335 |
| ST-043 | pmcid | PMC4119885 | DOI 10.1016/S0140-6736(13)62302-8 |
| ST-045 | pmcid | PMC6724157 | DOI 10.1001/jamaneurol.2019.2764 |
| ST-046 | pmcid | PMC9357455 | DOI 10.2176/jns-nmc.2022-0072 |

## 5. unresolved

- ST-017: https://api.crossref.org/works/10.1136/bmj.298.6674.636: 再試行の上限
- ST-020: https://api.crossref.org/works/10.1056/NEJMoa1113260: 再試行の上限
- ST-021: https://api.crossref.org/works/10.1056/NEJMoa1113260: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| ST-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-002 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ST-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-005 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ST-006 | True | True | http://creativecommons.org/licenses/by-nc-nd/3.0/ |  |
| ST-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-008 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ST-009 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ST-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-015 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ST-016 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ST-017 | False | None | — | unresolved：https://api.crossref.org/works/10.1136/bmj.298.6674.636: 再試行の上限 |
| ST-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-019 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ST-020 | False | None | — | unresolved：https://api.crossref.org/works/10.1056/NEJMoa1113260: 再試行の上限 |
| ST-021 | False | None | — | unresolved：https://api.crossref.org/works/10.1056/NEJMoa1113260: 再試行の上限 |
| ST-022 | True | True | http://www.springer.com/tdm |  |
| ST-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-024 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| ST-025 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ST-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-029 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ST-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-032 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| ST-033 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ST-034 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-035 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-036 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ST-037 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-038 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-039 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-040 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ST-041 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| ST-042 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-043 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ST-044 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-045 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-046 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-047 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-048 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ST-049 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ST-050 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ST-051 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
