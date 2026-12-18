# Phase 3：識別子とライセンスの照合（2026-12-18、対象 NG）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：240 件（retired を除く）
- DOI を Crossref で解決：173 件
- 識別子を API で補完：196 件
- 食い違い：2 件
- source_class の判定差：1 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：18 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| NG-052 | pmcid | PMC7497505 | PMC6923590 | DOI 10.1111/nmo.13679 から得た値と既存値が異なる。書き換えていない |
| NG-053 | pmcid | PMC7497505 | PMC6923590 | DOI 10.1111/nmo.13679 から得た値と既存値が異なる。書き換えていない |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| NG-124 | OPEN | RESTRICTED | https://www.med-sovet.pro/jour/about/editorialPolicies#openAccessPolicy |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| NG-001 | pmid | 27147121 | DOI 10.1053/j.gastro.2016.03.035 |
| NG-002 | pmid | 27147121 | DOI 10.1053/j.gastro.2016.03.035 |
| NG-003 | pmid | 27147121 | DOI 10.1053/j.gastro.2016.03.035 |
| NG-006 | pmid | 32294476 | DOI 10.1053/j.gastro.2020.04.014 |
| NG-007 | pmid | 32294476 | DOI 10.1053/j.gastro.2020.04.014 |
| NG-008 | pmid | 32294476 | DOI 10.1053/j.gastro.2020.04.014 |
| NG-009 | pmid | 32294476 | DOI 10.1053/j.gastro.2020.04.014 |
| NG-010 | pmid | 32294476 | DOI 10.1053/j.gastro.2020.04.014 |
| NG-048 | pmid | 37844547 | DOI 10.1159/000534092 |
| NG-049 | pmid | 37844547 | DOI 10.1159/000534092 |
| NG-050 | pmid | 37844547 | DOI 10.1159/000534092 |
| NG-051 | pmid | 37844547 | DOI 10.1159/000534092 |
| NG-052 | pmid | 31407463 | DOI 10.1111/nmo.13679 |
| NG-053 | pmid | 31407463 | DOI 10.1111/nmo.13679 |
| NG-056 | pmid | 31275225 | DOI 10.3389/fneur.2019.00621 |
| NG-057 | pmid | 31275225 | DOI 10.3389/fneur.2019.00621 |
| NG-058 | pmid | 27144625 | DOI 10.1053/j.gastro.2016.02.012 |
| NG-059 | pmid | 27144625 | DOI 10.1053/j.gastro.2016.02.012 |
| NG-060 | pmid | 27144625 | DOI 10.1053/j.gastro.2016.02.012 |
| NG-061 | pmid | 27144625 | DOI 10.1053/j.gastro.2016.02.012 |
| NG-062 | pmid | 27144625 | DOI 10.1053/j.gastro.2016.02.012 |
| NG-063 | pmid | 27144625 | DOI 10.1053/j.gastro.2016.02.012 |
| NG-064 | pmid | 27147122 | DOI 10.1053/j.gastro.2016.02.011 |
| NG-065 | pmid | 27147122 | DOI 10.1053/j.gastro.2016.02.011 |
| NG-066 | pmid | 27147122 | DOI 10.1053/j.gastro.2016.02.011 |
| NG-067 | pmid | 27147122 | DOI 10.1053/j.gastro.2016.02.011 |
| NG-068 | pmid | 27147122 | DOI 10.1053/j.gastro.2016.02.011 |
| NG-069 | pmid | 27144627 | DOI 10.1053/j.gastro.2016.02.031 |
| NG-070 | pmid | 27144627 | DOI 10.1053/j.gastro.2016.02.031 |
| NG-071 | pmid | 27144627 | DOI 10.1053/j.gastro.2016.02.031 |
| NG-072 | pmid | 27144627 | DOI 10.1053/j.gastro.2016.02.031 |
| NG-073 | pmid | 27144627 | DOI 10.1053/j.gastro.2016.02.031 |
| NG-074 | pmid | 27144628 | DOI 10.1053/j.gastro.2016.02.034 |
| NG-075 | pmid | 27144628 | DOI 10.1053/j.gastro.2016.02.034 |
| NG-076 | pmid | 27144628 | DOI 10.1053/j.gastro.2016.02.034 |
| NG-077 | pmid | 27144630 | DOI 10.1053/j.gastro.2016.02.009 |
| NG-077 | pmcid | PMC5035713 | DOI 10.1053/j.gastro.2016.02.009 |
| NG-078 | pmid | 27144630 | DOI 10.1053/j.gastro.2016.02.009 |
| NG-078 | pmcid | PMC5035713 | DOI 10.1053/j.gastro.2016.02.009 |
| NG-079 | pmid | 27144630 | DOI 10.1053/j.gastro.2016.02.009 |
| NG-079 | pmcid | PMC5035713 | DOI 10.1053/j.gastro.2016.02.009 |
| NG-080 | pmid | 27144631 | DOI 10.1053/j.gastro.2016.02.016 |
| NG-081 | pmid | 27144631 | DOI 10.1053/j.gastro.2016.02.016 |
| NG-082 | pmid | 27144631 | DOI 10.1053/j.gastro.2016.02.016 |
| NG-083 | pmid | 27144632 | DOI 10.1053/j.gastro.2016.02.015 |
| NG-084 | pmid | 27144632 | DOI 10.1053/j.gastro.2016.02.015 |
| NG-085 | pmid | 27144632 | DOI 10.1053/j.gastro.2016.02.015 |
| NG-087 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-087 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-088 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-088 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-089 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-089 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-090 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-090 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-091 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-091 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-092 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-092 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-093 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-093 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-094 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-094 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-096 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-096 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-097 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-097 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-098 | pmid | 33538894 | DOI 10.1007/s00535-020-01746-z |
| NG-098 | pmcid | PMC7932982 | DOI 10.1007/s00535-020-01746-z |
| NG-109 | pmcid | PMC5323454 | DOI 10.3748/wjg.v23.i7.1289 |
| NG-115 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-118 | pmid | 41713704 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-118 | pmcid | PMC13202739 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-119 | pmid | 41713704 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-119 | pmcid | PMC13202739 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-120 | pmid | 41713704 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-120 | pmcid | PMC13202739 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-121 | pmid | 41713704 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-121 | pmcid | PMC13202739 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-122 | pmid | 41713704 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-122 | pmcid | PMC13202739 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-123 | pmid | 42532244 | DOI 10.1016/j.cgh.2026.07.022 |
| NG-125 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-126 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-127 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-128 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-129 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-130 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-131 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-132 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-133 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-134 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-135 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-136 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-137 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-138 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-139 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-140 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-141 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-142 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-143 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-144 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-145 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-146 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-147 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-148 | pmid | 41713703 | DOI 10.1053/j.gastro.2026.02.003 |
| NG-149 | pmid | 41692277 | DOI 10.1053/j.gastro.2025.12.038 |
| NG-150 | pmid | 41692277 | DOI 10.1053/j.gastro.2025.12.038 |
| NG-151 | pmid | 41692277 | DOI 10.1053/j.gastro.2025.12.038 |
| NG-152 | pmid | 41692277 | DOI 10.1053/j.gastro.2025.12.038 |
| NG-153 | pmid | 41692277 | DOI 10.1053/j.gastro.2025.12.038 |
| NG-154 | pmid | 41692277 | DOI 10.1053/j.gastro.2025.12.038 |
| NG-155 | pmid | 41692277 | DOI 10.1053/j.gastro.2025.12.038 |
| NG-156 | pmid | 41692277 | DOI 10.1053/j.gastro.2025.12.038 |
| NG-157 | pmid | 41692277 | DOI 10.1053/j.gastro.2025.12.038 |
| NG-158 | pmid | 41713710 | DOI 10.1053/j.gastro.2026.01.037 |
| NG-159 | pmid | 41713710 | DOI 10.1053/j.gastro.2026.01.037 |
| NG-160 | pmid | 41713710 | DOI 10.1053/j.gastro.2026.01.037 |
| NG-161 | pmid | 41713710 | DOI 10.1053/j.gastro.2026.01.037 |
| NG-162 | pmid | 41713710 | DOI 10.1053/j.gastro.2026.01.037 |
| NG-163 | pmid | 41713710 | DOI 10.1053/j.gastro.2026.01.037 |
| NG-164 | pmid | 41713710 | DOI 10.1053/j.gastro.2026.01.037 |
| NG-165 | pmid | 41713710 | DOI 10.1053/j.gastro.2026.01.037 |
| NG-166 | pmid | 42031440 | DOI 10.1053/j.gastro.2026.02.009 |
| NG-167 | pmid | 42031440 | DOI 10.1053/j.gastro.2026.02.009 |
| NG-168 | pmid | 42031440 | DOI 10.1053/j.gastro.2026.02.009 |
| NG-169 | pmid | 42031440 | DOI 10.1053/j.gastro.2026.02.009 |
| NG-170 | pmid | 41713709 | DOI 10.1053/j.gastro.2026.01.041 |
| NG-171 | pmid | 41713709 | DOI 10.1053/j.gastro.2026.01.041 |
| NG-172 | pmid | 41713709 | DOI 10.1053/j.gastro.2026.01.041 |
| NG-173 | pmid | 41713709 | DOI 10.1053/j.gastro.2026.01.041 |
| NG-174 | pmid | 41713709 | DOI 10.1053/j.gastro.2026.01.041 |
| NG-175 | pmid | 41713709 | DOI 10.1053/j.gastro.2026.01.041 |
| NG-176 | pmid | 41713709 | DOI 10.1053/j.gastro.2026.01.041 |
| NG-177 | pmid | 41713704 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-177 | pmcid | PMC13202739 | DOI 10.1053/j.gastro.2026.01.039 |
| NG-186 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-187 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-188 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-189 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-190 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-191 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-192 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-193 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-194 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-195 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-196 | pmid | 42031441 | DOI 10.1053/j.gastro.2026.02.005 |
| NG-197 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-198 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-199 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-200 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-201 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-202 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-203 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-204 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-205 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-206 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-207 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-208 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-209 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-210 | pmid | 41713705 | DOI 10.1053/j.gastro.2026.01.038 |
| NG-211 | pmid | 42031436 | DOI 10.1053/j.gastro.2026.01.040 |
| NG-211 | pmcid | PMC13549701 | DOI 10.1053/j.gastro.2026.01.040 |
| NG-212 | pmid | 42031436 | DOI 10.1053/j.gastro.2026.01.040 |
| NG-212 | pmcid | PMC13549701 | DOI 10.1053/j.gastro.2026.01.040 |
| NG-213 | pmid | 42031436 | DOI 10.1053/j.gastro.2026.01.040 |
| NG-213 | pmcid | PMC13549701 | DOI 10.1053/j.gastro.2026.01.040 |
| NG-214 | pmid | 42031436 | DOI 10.1053/j.gastro.2026.01.040 |
| NG-214 | pmcid | PMC13549701 | DOI 10.1053/j.gastro.2026.01.040 |
| NG-215 | pmid | 42031436 | DOI 10.1053/j.gastro.2026.01.040 |
| NG-215 | pmcid | PMC13549701 | DOI 10.1053/j.gastro.2026.01.040 |
| NG-216 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-217 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-218 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-219 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-220 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-221 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-222 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-223 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-224 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-225 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-226 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-227 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-228 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-229 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-230 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-231 | pmid | 41713707 | DOI 10.1053/j.gastro.2026.01.036 |
| NG-232 | pmid | 42031435 | DOI 10.1053/j.gastro.2026.02.014 |
| NG-233 | pmid | 42031435 | DOI 10.1053/j.gastro.2026.02.014 |
| NG-234 | pmid | 42031435 | DOI 10.1053/j.gastro.2026.02.014 |
| NG-235 | pmid | 42031435 | DOI 10.1053/j.gastro.2026.02.014 |
| NG-236 | pmid | 42031435 | DOI 10.1053/j.gastro.2026.02.014 |
| NG-237 | pmid | 42031435 | DOI 10.1053/j.gastro.2026.02.014 |
| NG-238 | pmid | 42031435 | DOI 10.1053/j.gastro.2026.02.014 |
| NG-239 | pmid | 42031435 | DOI 10.1053/j.gastro.2026.02.014 |
| NG-240 | pmid | 42031435 | DOI 10.1053/j.gastro.2026.02.014 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| NG-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-002 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-003 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-004 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-006 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-007 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-008 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-009 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-010 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-012 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-014 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-015 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-016 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-017 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-019 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-020 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-021 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-022 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-023 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-024 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-025 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-026 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-027 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-028 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-029 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-030 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-031 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-032 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-033 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-034 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-035 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-036 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-037 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-038 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／PubMed に DOI の登録なし（PMID なし） |
| NG-039 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-040 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-041 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-042 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-043 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-044 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-045 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-046 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-047 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-048 | True | True | https://karger.com/pages/terms-and-conditions |  |
| NG-049 | True | True | https://karger.com/pages/terms-and-conditions |  |
| NG-050 | True | True | https://karger.com/pages/terms-and-conditions |  |
| NG-051 | True | True | https://karger.com/pages/terms-and-conditions |  |
| NG-052 | True | True | http://creativecommons.org/licenses/by/4.0/ | pmcid 食い違い：既存 PMC7497505／API PMC6923590 |
| NG-053 | True | True | http://creativecommons.org/licenses/by/4.0/ | pmcid 食い違い：既存 PMC7497505／API PMC6923590 |
| NG-054 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-055 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-056 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| NG-057 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| NG-058 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-059 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-060 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-061 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-062 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-063 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-064 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-065 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-066 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-067 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-068 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-069 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-070 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-071 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-072 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-073 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-074 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-075 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-076 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-077 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-078 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-079 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-080 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-081 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-082 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-083 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-084 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-085 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| NG-086 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-087 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-088 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-089 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-090 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-091 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-092 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-093 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-094 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-095 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-096 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-097 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-098 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| NG-099 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-100 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-101 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-102 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-103 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-104 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-105 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-106 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-107 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-108 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| NG-109 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| NG-110 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-111 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-112 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-113 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-114 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-115 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-116 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-117 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-118 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-119 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-120 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-121 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-122 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-123 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-124 | True | None | https://www.med-sovet.pro/jour/about/editorialPolicies#openAccessPolicy | PubMed に DOI の登録なし（PMID なし） |
| NG-125 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-126 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-127 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-128 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-129 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-130 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-131 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-132 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-133 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-134 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-135 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-136 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-137 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-138 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-139 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-140 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-141 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-142 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-143 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-144 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-145 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-146 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-147 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-148 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-149 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-150 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-151 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-152 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-153 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-154 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-155 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-156 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-157 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-158 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-159 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-160 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-161 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-162 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-163 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-164 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-165 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-166 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-167 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-168 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-169 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-170 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-171 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-172 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-173 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-174 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-175 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-176 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-177 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-178 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-179 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-180 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-181 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-182 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-183 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-184 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-185 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| NG-186 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-187 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-188 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-189 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-190 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-191 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-192 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-193 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-194 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-195 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-196 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-197 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-198 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-199 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-200 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-201 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-202 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-203 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-204 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-205 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-206 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-207 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-208 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-209 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-210 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| NG-211 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-212 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-213 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-214 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-215 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-216 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-217 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-218 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-219 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-220 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-221 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-222 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-223 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-224 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-225 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-226 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-227 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-228 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-229 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-230 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-231 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-232 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-233 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-234 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-235 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-236 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-237 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-238 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-239 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| NG-240 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
