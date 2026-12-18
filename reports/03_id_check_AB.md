# Phase 3：識別子とライセンスの照合（2026-12-18、対象 AB）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：119 件（retired を除く）
- DOI を Crossref で解決：64 件
- 識別子を API で補完：79 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：54 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| AB-115 | OPEN | RESTRICTED | https://creativecommons.org/licenses/by-nc-nd/4.0 |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| AB-055 | pmid | 32295644 | DOI 10.1186/s13017-020-00306-3 |
| AB-055 | pmcid | PMC7386163 | DOI 10.1186/s13017-020-00306-3 |
| AB-056 | pmid | 32295644 | DOI 10.1186/s13017-020-00306-3 |
| AB-056 | pmcid | PMC7386163 | DOI 10.1186/s13017-020-00306-3 |
| AB-057 | pmid | 32295644 | DOI 10.1186/s13017-020-00306-3 |
| AB-057 | pmcid | PMC7386163 | DOI 10.1186/s13017-020-00306-3 |
| AB-058 | pmid | 32295644 | DOI 10.1186/s13017-020-00306-3 |
| AB-058 | pmcid | PMC7386163 | DOI 10.1186/s13017-020-00306-3 |
| AB-059 | pmid | 32295644 | DOI 10.1186/s13017-020-00306-3 |
| AB-059 | pmcid | PMC7386163 | DOI 10.1186/s13017-020-00306-3 |
| AB-060 | pmid | 32295644 | DOI 10.1186/s13017-020-00306-3 |
| AB-060 | pmcid | PMC7386163 | DOI 10.1186/s13017-020-00306-3 |
| AB-061 | pmid | 32295644 | DOI 10.1186/s13017-020-00306-3 |
| AB-061 | pmcid | PMC7386163 | DOI 10.1186/s13017-020-00306-3 |
| AB-062 | pmid | 32295644 | DOI 10.1186/s13017-020-00306-3 |
| AB-062 | pmcid | PMC7386163 | DOI 10.1186/s13017-020-00306-3 |
| AB-063 | pmid | 29946347 | DOI 10.1186/s13017-018-0185-2 |
| AB-063 | pmcid | PMC6006983 | DOI 10.1186/s13017-018-0185-2 |
| AB-064 | pmid | 29946347 | DOI 10.1186/s13017-018-0185-2 |
| AB-064 | pmcid | PMC6006983 | DOI 10.1186/s13017-018-0185-2 |
| AB-065 | pmid | 29946347 | DOI 10.1186/s13017-018-0185-2 |
| AB-065 | pmcid | PMC6006983 | DOI 10.1186/s13017-018-0185-2 |
| AB-066 | pmid | 29946347 | DOI 10.1186/s13017-018-0185-2 |
| AB-066 | pmcid | PMC6006983 | DOI 10.1186/s13017-018-0185-2 |
| AB-067 | pmid | 29946347 | DOI 10.1186/s13017-018-0185-2 |
| AB-067 | pmcid | PMC6006983 | DOI 10.1186/s13017-018-0185-2 |
| AB-068 | pmid | 29946347 | DOI 10.1186/s13017-018-0185-2 |
| AB-068 | pmcid | PMC6006983 | DOI 10.1186/s13017-018-0185-2 |
| AB-069 | pmid | 29330835 | DOI 10.1007/s10029-017-1668-x |
| AB-069 | pmcid | PMC5809582 | DOI 10.1007/s10029-017-1668-x |
| AB-070 | pmid | 29330835 | DOI 10.1007/s10029-017-1668-x |
| AB-070 | pmcid | PMC5809582 | DOI 10.1007/s10029-017-1668-x |
| AB-071 | pmid | 29330835 | DOI 10.1007/s10029-017-1668-x |
| AB-071 | pmcid | PMC5809582 | DOI 10.1007/s10029-017-1668-x |
| AB-072 | pmid | 29330835 | DOI 10.1007/s10029-017-1668-x |
| AB-072 | pmcid | PMC5809582 | DOI 10.1007/s10029-017-1668-x |
| AB-073 | pmid | 29330835 | DOI 10.1007/s10029-017-1668-x |
| AB-073 | pmcid | PMC5809582 | DOI 10.1007/s10029-017-1668-x |
| AB-074 | pmid | 29330835 | DOI 10.1007/s10029-017-1668-x |
| AB-074 | pmcid | PMC5809582 | DOI 10.1007/s10029-017-1668-x |
| AB-075 | pmid | 28702076 | DOI 10.1186/s13017-017-0141-6 |
| AB-075 | pmcid | PMC5504840 | DOI 10.1186/s13017-017-0141-6 |
| AB-076 | pmid | 28702076 | DOI 10.1186/s13017-017-0141-6 |
| AB-076 | pmcid | PMC5504840 | DOI 10.1186/s13017-017-0141-6 |
| AB-077 | pmid | 28702076 | DOI 10.1186/s13017-017-0141-6 |
| AB-077 | pmcid | PMC5504840 | DOI 10.1186/s13017-017-0141-6 |
| AB-078 | pmid | 36261857 | DOI 10.1186/s13017-022-00443-x |
| AB-078 | pmcid | PMC9580452 | DOI 10.1186/s13017-022-00443-x |
| AB-079 | pmid | 36261857 | DOI 10.1186/s13017-022-00443-x |
| AB-079 | pmcid | PMC9580452 | DOI 10.1186/s13017-022-00443-x |
| AB-080 | pmid | 36261857 | DOI 10.1186/s13017-022-00443-x |
| AB-080 | pmcid | PMC9580452 | DOI 10.1186/s13017-022-00443-x |
| AB-081 | pmid | 36261857 | DOI 10.1186/s13017-022-00443-x |
| AB-081 | pmcid | PMC9580452 | DOI 10.1186/s13017-022-00443-x |
| AB-082 | pmid | 23673399 | DOI 10.1007/s00134-013-2906-z |
| AB-082 | pmcid | PMC3680657 | DOI 10.1007/s00134-013-2906-z |
| AB-083 | pmid | 23673399 | DOI 10.1007/s00134-013-2906-z |
| AB-083 | pmcid | PMC3680657 | DOI 10.1007/s00134-013-2906-z |
| AB-084 | pmid | 28828034 | DOI 10.1186/s13017-017-0151-4 |
| AB-084 | pmcid | PMC5562999 | DOI 10.1186/s13017-017-0151-4 |
| AB-085 | pmid | 28828034 | DOI 10.1186/s13017-017-0151-4 |
| AB-085 | pmcid | PMC5562999 | DOI 10.1186/s13017-017-0151-4 |
| AB-086 | pmid | 28828034 | DOI 10.1186/s13017-017-0151-4 |
| AB-086 | pmcid | PMC5562999 | DOI 10.1186/s13017-017-0151-4 |
| AB-087 | pmid | 31407109 | DOI 10.1007/s10029-019-02021-8 |
| AB-088 | pmid | 31407109 | DOI 10.1007/s10029-019-02021-8 |
| AB-089 | pmid | 31407109 | DOI 10.1007/s10029-019-02021-8 |
| AB-090 | pmid | 31407109 | DOI 10.1007/s10029-019-02021-8 |
| AB-091 | pmid | 31407109 | DOI 10.1007/s10029-019-02021-8 |
| AB-092 | pmid | 31407109 | DOI 10.1007/s10029-019-02021-8 |
| AB-093 | pmid | 31407109 | DOI 10.1007/s10029-019-02021-8 |
| AB-109 | pmcid | PMC7106618 | DOI 10.1186/s13017-020-00302-7 |
| AB-110 | pmcid | PMC7106618 | DOI 10.1186/s13017-020-00302-7 |
| AB-112 | pmcid | PMC8190978 | DOI 10.1186/s13017-021-00369-w |
| AB-117 | pmid | 28702076 | DOI 10.1186/s13017-017-0141-6 |
| AB-117 | pmcid | PMC5504840 | DOI 10.1186/s13017-017-0141-6 |
| AB-118 | pmcid | PMC7106618 | DOI 10.1186/s13017-020-00302-7 |
| AB-119 | pmid | 29330835 | DOI 10.1007/s10029-017-1668-x |
| AB-119 | pmcid | PMC5809582 | DOI 10.1007/s10029-017-1668-x |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| AB-001 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-002 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-003 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-004 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-005 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-006 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-007 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-008 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-009 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-010 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-011 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-012 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-013 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-014 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-015 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-016 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-017 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-018 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-019 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-020 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-021 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-022 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-023 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-025 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-026 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-027 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-028 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-029 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-030 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-031 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-032 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-033 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-034 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-035 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-036 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-037 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-038 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-039 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-040 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-041 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-042 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-043 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-044 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-045 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-046 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-047 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-048 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-049 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-050 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-051 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-052 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-053 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-054 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| AB-055 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-056 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-057 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-058 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-059 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-060 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-061 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-062 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-063 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-064 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-065 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-066 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-067 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-068 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-069 | True | True | http://creativecommons.org/licenses/by-nc/4.0 |  |
| AB-070 | True | True | http://creativecommons.org/licenses/by-nc/4.0 |  |
| AB-071 | True | True | http://creativecommons.org/licenses/by-nc/4.0 |  |
| AB-072 | True | True | http://creativecommons.org/licenses/by-nc/4.0 |  |
| AB-073 | True | True | http://creativecommons.org/licenses/by-nc/4.0 |  |
| AB-074 | True | True | http://creativecommons.org/licenses/by-nc/4.0 |  |
| AB-075 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AB-076 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AB-077 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AB-078 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| AB-079 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| AB-080 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| AB-081 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| AB-082 | True | True | http://creativecommons.org/licenses/by-nc/2.5 |  |
| AB-083 | True | True | http://creativecommons.org/licenses/by-nc/2.5 |  |
| AB-084 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AB-085 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AB-086 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AB-087 | True | True | http://www.springer.com/tdm |  |
| AB-088 | True | True | http://www.springer.com/tdm |  |
| AB-089 | True | True | http://www.springer.com/tdm |  |
| AB-090 | True | True | http://www.springer.com/tdm |  |
| AB-091 | True | True | http://www.springer.com/tdm |  |
| AB-092 | True | True | http://www.springer.com/tdm |  |
| AB-093 | True | True | http://www.springer.com/tdm |  |
| AB-094 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| AB-095 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| AB-096 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AB-097 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| AB-098 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| AB-099 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AB-100 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AB-101 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AB-102 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AB-103 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| AB-104 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AB-105 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| AB-106 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AB-107 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| AB-108 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| AB-109 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-110 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-111 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-112 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| AB-113 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-114 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-115 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0 |  |
| AB-116 | True | True | https://www.springer.com/tdm |  |
| AB-117 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AB-118 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AB-119 | True | True | http://creativecommons.org/licenses/by-nc/4.0 |  |
