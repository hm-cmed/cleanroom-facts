# Phase 3：識別子とライセンスの照合（2026-12-18、対象 RP）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：62 件（retired を除く）
- DOI を Crossref で解決：57 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：2 件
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

- RP-063: https://api.crossref.org/works/10.1093/humupd/dmae027: 再試行の上限
- RP-067: https://api.crossref.org/works/10.1001/jama.241.25.2731: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| RP-001 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| RP-002 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| RP-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-008 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| RP-009 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| RP-010 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| RP-011 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RP-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-013 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RP-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RP-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-017 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| RP-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RP-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-022 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| RP-023 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| RP-024 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| RP-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-026 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| RP-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-028 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| RP-029 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| RP-030 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| RP-031 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| RP-032 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| RP-033 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-034 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| RP-035 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-036 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RP-037 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-038 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| RP-039 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| RP-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-041 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RP-042 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| RP-043 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-044 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-045 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RP-046 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-047 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-048 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RP-049 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-050 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-051 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-052 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-054 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-055 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-056 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-058 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-059 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-060 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| RP-061 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| RP-062 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-063 | False | None | — | unresolved：https://api.crossref.org/works/10.1093/humupd/dmae027: 再試行の上限 |
| RP-064 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-065 | False | True | — |  |
| RP-066 | False | True | — |  |
| RP-067 | False | None | — | unresolved：https://api.crossref.org/works/10.1001/jama.241.25.2731: 再試行の上限 |
| RP-068 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| RP-069 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
