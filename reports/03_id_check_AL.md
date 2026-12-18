# Phase 3：識別子とライセンスの照合（2026-12-18、対象 AL）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：23 件（retired を除く）
- DOI を Crossref で解決：18 件
- 識別子を API で補完：1 件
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
| AL-019 | pmcid | PMC10239928 | DOI 10.3389/fmed.2023.1184289 |

## 5. unresolved

- AL-001: https://api.crossref.org/works/10.1016/j.waojou.2020.100472: 再試行の上限
- AL-005: https://api.crossref.org/works/10.1001/jama.2018.19283: 再試行の上限
- AL-013: https://api.crossref.org/works/10.1016/j.alit.2020.03.005: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| AL-001 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/j.waojou.2020.100472: 再試行の上限 |
| AL-002 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| AL-003 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AL-004 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| AL-005 | False | None | — | unresolved：https://api.crossref.org/works/10.1001/jama.2018.19283: 再試行の上限 |
| AL-006 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AL-007 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| AL-008 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AL-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AL-010 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AL-011 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| AL-012 | True | True | http://creativecommons.org/licenses/by/2.0 |  |
| AL-013 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/j.alit.2020.03.005: 再試行の上限 |
| AL-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AL-015 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| AL-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AL-017 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| AL-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| AL-019 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| AL-020 | True | True | https://creativecommons.org/licenses/by-nc/4.0 |  |
| AL-021 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AL-022 | True | True | http://creativecommons.org/licenses/by-nc/4.0/ |  |
| AL-023 | True | True | https://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
