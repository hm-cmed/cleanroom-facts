# Phase 3：識別子とライセンスの照合（2026-12-18、対象 FG）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：22 件（retired を除く）
- DOI を Crossref で解決：17 件
- 識別子を API で補完：7 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：1 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| FG-005 | OPEN | RESTRICTED | https://www.elsevier.com/tdm/userlicense/1.0/ |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| FG-001 | pmcid | PMC4725385 | DOI 10.1093/cid/civ933 |
| FG-003 | pmcid | PMC6860006 | DOI 10.1128/CMR.00140-18 |
| FG-005 | pmcid | PMC9701154 | DOI 10.1016/S1473-3099(22)00499-6 |
| FG-006 | pmcid | PMC5283515 | DOI 10.1007/s11046-016-0073-9 |
| FG-009 | pmcid | PMC9696632 | DOI 10.3390/jof8111167 |
| FG-012 | pmcid | PMC3255962 | DOI 10.1128/CMR.00021-11 |
| FG-013 | pmcid | PMC3194828 | DOI 10.1128/CMR.00007-11 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| FG-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| FG-002 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| FG-003 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| FG-004 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| FG-005 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| FG-006 | True | True | http://creativecommons.org/licenses/by/4.0 |  |
| FG-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| FG-008 | True | True | http://www.springer.com/tdm |  |
| FG-009 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| FG-010 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| FG-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| FG-012 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| FG-013 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| FG-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| FG-015 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| FG-016 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| FG-017 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| FG-018 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| FG-019 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| FG-020 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| FG-021 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| FG-022 | True | True | https://doi.org/10.1128/ASMCopyrightv2 |  |
