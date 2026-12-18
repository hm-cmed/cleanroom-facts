# Phase 3：識別子とライセンスの照合（2026-12-18、対象 KT）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：30 件（retired を除く）
- DOI を Crossref で解決：30 件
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
| KT-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| KT-002 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0 |  |
| KT-003 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| KT-004 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| KT-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KT-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KT-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KT-008 | True | True | http://www.springer.com/tdm |  |
| KT-009 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| KT-010 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| KT-011 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| KT-012 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| KT-013 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| KT-014 | True | True | http://www.springer.com/tdm |  |
| KT-015 | True | True | https://www.elsevier.com/open-access/userlicense/1.0/ |  |
| KT-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KT-017 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| KT-018 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| KT-019 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| KT-020 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| KT-021 | True | True | http://www.springer.com/tdm |  |
| KT-022 | True | True | http://www.springer.com/tdm |  |
| KT-023 | True | True | http://www.springer.com/tdm |  |
| KT-024 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| KT-025 | True | True | http://creativecommons.org/licenses/by-nc/3.0/ |  |
| KT-026 | True | True | http://creativecommons.org/licenses/by-nc-sa/4.0/ |  |
| KT-027 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| KT-028 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KT-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| KT-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
