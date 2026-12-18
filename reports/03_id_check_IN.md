# Phase 3：識別子とライセンスの照合（2026-12-18、対象 IN）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：122 件（retired を除く）
- DOI を Crossref で解決：84 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：3 件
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
| — | | | なし |

## 5. unresolved

- IN-084: https://api.crossref.org/works/10.1093/cid/ciab549: 再試行の上限
- IN-121: https://api.crossref.org/works/10.1056/NEJMoa2208375: 再試行の上限
- IN-122: https://api.crossref.org/works/10.1111/j.1572-0241.2008.01875.x: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| IN-001 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-002 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-003 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-004 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-005 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-006 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-007 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-008 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-009 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-010 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-012 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-015 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-016 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-017 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-018 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-019 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-020 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-021 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-022 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-023 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-024 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-025 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-026 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-027 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IN-028 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IN-029 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IN-030 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IN-031 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IN-032 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IN-033 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IN-034 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IN-035 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| IN-036 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-037 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-038 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-039 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-040 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-041 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-042 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-043 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-044 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-045 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-046 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-047 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-048 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-049 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-050 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-051 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-052 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-053 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-054 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-055 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-056 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-057 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-058 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-059 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-060 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-061 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-062 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-063 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-064 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-065 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-066 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-067 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-068 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-069 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-070 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-071 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-072 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-073 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-074 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-075 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-076 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-077 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-078 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-079 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-080 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-081 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-082 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-083 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-084 | False | None | — | unresolved：https://api.crossref.org/works/10.1093/cid/ciab549: 再試行の上限 |
| IN-085 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-086 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-087 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-088 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-089 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| IN-090 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| IN-091 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-092 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-093 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-094 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-095 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-096 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-097 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-098 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-099 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| IN-100 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| IN-101 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-102 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-103 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-104 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-105 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-106 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| IN-107 | True | True | http://www.springer.com/tdm |  |
| IN-108 | True | True | http://www.springer.com/tdm |  |
| IN-109 | True | True | http://www.springer.com/tdm |  |
| IN-110 | True | True | http://www.springer.com/tdm |  |
| IN-111 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| IN-112 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-113 | True | True | http://www.springer.com/tdm |  |
| IN-114 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-115 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-116 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-117 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IN-118 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| IN-119 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-120 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IN-121 | False | None | — | unresolved：https://api.crossref.org/works/10.1056/NEJMoa2208375: 再試行の上限 |
| IN-122 | False | None | — | unresolved：https://api.crossref.org/works/10.1111/j.1572-0241.2008.01875.x: 再試行の上限 |
