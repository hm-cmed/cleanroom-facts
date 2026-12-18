# Phase 3：識別子とライセンスの照合（2026-12-18、対象 BR）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：16 件（retired を除く）
- DOI を Crossref で解決：16 件
- 識別子を API で補完：2 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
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
| BR-014 | pmcid | PMC2276281 | DOI 10.1136/bmj.39511.493391.BE |
| BR-015 | pmcid | PMC3784111 | DOI 10.5468/ogs.2013.56.3.143 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| BR-001 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| BR-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BR-003 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BR-004 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BR-005 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| BR-006 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BR-007 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BR-008 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BR-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BR-010 | True | True | https://www.liebertpub.com/nv/resources-tools/text-and-data-mining-policy/121/ |  |
| BR-014 | True | True | http://www.bmj.org/licenses/tdm/1.0/terms-and-conditions.html |  |
| BR-015 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| BR-016 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| BR-017 | True | True | https://www.springer.com/tdm |  |
| BR-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| BR-019 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
