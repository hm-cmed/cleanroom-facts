# Phase 3：識別子とライセンスの照合（2026-12-18、対象 KX）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：32 件（retired を除く）
- DOI を Crossref で解決：31 件
- 識別子を API で補完：0 件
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
| — | | | なし |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| KX-001 | False | True | — |  |
| KX-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KX-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KX-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KX-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KX-006 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KX-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KX-008 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| KX-009 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KX-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KX-011 | True | True | http://www.springer.com/tdm |  |
| KX-012 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| KX-013 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| KX-014 | True | None | https://creativecommons.org/licenses/by/4.0 | PubMed に DOI の登録なし（PMID なし） |
| KX-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KX-016 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| KX-017 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| KX-018 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| KX-019 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| KX-020 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| KX-021 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| KX-022 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KX-023 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KX-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KX-025 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| KX-026 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| KX-027 | True | True | http://creativecommons.org/licenses/by/3.0/ |  |
| KX-028 | True | True | https://www.springernature.com/gp/researchers/text-and-data-mining |  |
| KX-029 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| KX-030 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KX-031 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| KX-032 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
