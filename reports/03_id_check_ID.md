# Phase 3：識別子とライセンスの照合（2026-12-18、対象 ID）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：19 件（retired を除く）
- DOI を Crossref で解決：18 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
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

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| ID-001 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| ID-002 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ID-003 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ID-004 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ID-005 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| ID-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ID-007 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| ID-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ID-009 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| ID-010 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| ID-011 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| ID-012 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| ID-013 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
| ID-014 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| ID-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| ID-016 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| ID-017 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ID-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| ID-019 | True | True | https://journals.asm.org/non-commercial-tdm-license |  |
