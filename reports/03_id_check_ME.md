# Phase 3：識別子とライセンスの照合（2027-01-02、対象 ME）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：201 件（retired を除く）
- DOI を Crossref で解決：121 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：1 件
- 識別子なしで候補を出したもの：10 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| ME-134 | RESTRICTED | OPEN | https://creativecommons.org/licenses/by/4.0/ |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| — | | | なし |

## 5. unresolved

- ME-206: https://doi.org/ra/10.24744: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.24744 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| ME-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-002 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-003 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-007 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-008 | False | True | — |  |
| ME-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-010 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| ME-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-014 | True | True | https://academic.oup.com/pages/standard-publication-reuse-rights |  |
| ME-015 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| ME-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-019 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ME-020 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-021 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-022 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-024 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ME-025 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ME-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-027 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-028 | False | True | — |  |
| ME-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-030 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| ME-031 | True | True | http://www.springer.com/tdm |  |
| ME-032 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-033 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-034 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-035 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ME-036 | True | True | http://www.springer.com/tdm |  |
| ME-037 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-038 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-039 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| ME-040 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-041 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-042 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-043 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-044 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-045 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ME-046 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| ME-047 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-048 | True | None | http://www.springer.com/tdm | PubMed に DOI の登録なし（PMID なし） |
| ME-049 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ME-050 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-051 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-052 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-053 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-054 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ME-055 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ME-056 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-057 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-058 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-059 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-060 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-061 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-062 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-063 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| ME-064 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ME-065 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| ME-066 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-067 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-068 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-069 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-070 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-071 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-072 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-073 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-074 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-075 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-076 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-077 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-078 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-079 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-080 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-081 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-082 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-083 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-084 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-085 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-086 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-087 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-088 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-089 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-090 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-091 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-092 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-093 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-094 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-095 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-096 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-097 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-098 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-099 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-100 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-101 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-102 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-103 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-104 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-105 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-106 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-107 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-108 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-109 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-110 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-111 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-112 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-124 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-125 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-126 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-127 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-128 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ME-129 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ME-131 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-133 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-134 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| ME-135 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0 |  |
| ME-136 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| ME-137 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ME-138 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0 |  |
| ME-139 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ME-140 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| ME-141 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ME-142 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ME-143 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-144 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-145 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-146 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-147 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-148 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-149 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-150 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-151 | True | True | https://www.cambridge.org/core/terms |  |
| ME-152 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-153 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-154 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-155 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-156 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-157 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-158 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-159 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-160 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-161 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-162 | True | None | https://creativecommons.org/licenses/by/4.0/ | PubMed に DOI の登録なし（PMID なし） |
| ME-163 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-165 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-166 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ME-167 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-168 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-169 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-171 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| ME-172 | True | True | https://doi.org/10.1080/policies-text-data-mining |  |
| ME-173 | True | True | https://creativecommons.org/licenses/by-nc/3.0/ |  |
| ME-174 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| ME-175 | True | True | http://www.apa.org/pubs/journals/resources/open-access.aspx |  |
| ME-176 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-177 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-178 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| ME-179 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| ME-180 | True | True | http://www.springer.com/tdm |  |
| ME-181 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| ME-182 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ME-183 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| ME-184 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| ME-185 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ME-186 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-187 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| ME-188 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-189 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-190 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-191 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-192 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0 |  |
| ME-193 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-194 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| ME-195 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-196 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ME-197 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0 |  |
| ME-198 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0 |  |
| ME-199 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0 |  |
| ME-200 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-201 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-202 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| ME-203 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| ME-204 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| ME-205 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ME-206 | False | None | — | unresolved：https://doi.org/ra/10.24744: HTTPSConnectionPool(host='doi.org', port=443): Max retries exceeded with url: /ra/10.24744 (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)'))) |
| ME-207 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| ME-209 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ME-210 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| ME-211 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ME-212 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| ME-213 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-214 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-215 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| ME-218 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ME-219 | True | True | https://creativecommons.org/licenses/by-nc/3.0/ |  |
