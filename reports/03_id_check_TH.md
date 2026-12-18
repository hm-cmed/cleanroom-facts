# Phase 3：識別子とライセンスの照合（2026-12-18、対象 TH）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：37 件（retired を除く）
- DOI を Crossref で解決：33 件
- 識別子を API で補完：1 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：4 件
- 識別子なしで候補を出したもの：0 件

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
| TH-030 | pmcid | PMC2413335 | DOI 10.1136/bmj.39582.589433.BE |

## 5. unresolved

- TH-012: https://api.crossref.org/works/10.1634/theoncologist.2010-0405: 再試行の上限
- TH-015: https://api.crossref.org/works/10.1634/theoncologist.2010-0405: 再試行の上限
- TH-016: https://api.crossref.org/works/10.1093/annonc/mdz400: 再試行の上限
- TH-031: https://api.crossref.org/works/10.5114/reum/170705: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| TH-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-003 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TH-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-005 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TH-006 | True | True | http://creativecommons.org/licenses/by/3.0/ |  |
| TH-007 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TH-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-010 | True | True | http://www.springer.com/tdm |  |
| TH-011 | True | True | http://www.springer.com/tdm |  |
| TH-012 | False | None | — | unresolved：https://api.crossref.org/works/10.1634/theoncologist.2010-0405: 再試行の上限 |
| TH-013 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| TH-014 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| TH-015 | False | None | — | unresolved：https://api.crossref.org/works/10.1634/theoncologist.2010-0405: 再試行の上限 |
| TH-016 | False | None | — | unresolved：https://api.crossref.org/works/10.1093/annonc/mdz400: 再試行の上限 |
| TH-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TH-019 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| TH-020 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| TH-021 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TH-022 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| TH-023 | True | True | http://www.springer.com/tdm |  |
| TH-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-027 | True | True | http://www.springer.com/tdm |  |
| TH-028 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| TH-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-030 | True | True | http://www.bmj.org/licenses/tdm/1.0/terms-and-conditions.html |  |
| TH-031 | False | None | — | unresolved：https://api.crossref.org/works/10.5114/reum/170705: 再試行の上限 |
| TH-032 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-033 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TH-034 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| TH-035 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| TH-036 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| TH-037 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
