# Phase 3：識別子とライセンスの照合（2026-12-18、対象 DL）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：25 件（retired を除く）
- DOI を Crossref で解決：24 件
- 識別子を API で補完：1 件
- 食い違い：0 件
- source_class の判定差：1 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：0 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| — | | | | なし |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| DL-018 | OPEN | RESTRICTED | https://creativecommons.org/licenses/by-nc-nd/4.0 |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| DL-020 | pmcid | PMC3109493 | DOI 10.1089/jwh.2006.15.352 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| DL-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-006 | True | True | http://creativecommons.org/licenses/by/4.0/ http://creativecommons.org/licenses/by/4.0/ |  |
| DL-007 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| DL-008 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| DL-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-013 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| DL-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-015 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| DL-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| DL-017 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| DL-018 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0 |  |
| DL-019 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| DL-020 | True | True | http://www.liebertpub.com/nv/resources-tools/text-and-data-mining-policy/121/ |  |
| DL-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| DL-023 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| DL-024 | True | True | https://www.liebertpub.com/nv/resources-tools/text-and-data-mining-policy/121/ |  |
| DL-025 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
