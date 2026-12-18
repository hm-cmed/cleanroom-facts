# Phase 3：識別子とライセンスの照合（2026-12-18、対象 AC）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：15 件（retired を除く）
- DOI を Crossref で解決：11 件
- 識別子を API で補完：0 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：2 件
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

- AC-009: https://api.crossref.org/works/10.1007/s00520-023-07926-w: 再試行の上限
- AC-016: https://api.crossref.org/works/10.3390/ijerph18094424: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| AC-001 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| AC-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AC-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AC-004 | True | True | http://creativecommons.org/licenses/by/4.0 |  |
| AC-005 | True | True | https://karger.com/pages/terms-and-conditions |  |
| AC-006 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| AC-007 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AC-008 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| AC-009 | False | None | — | unresolved：https://api.crossref.org/works/10.1007/s00520-023-07926-w: 再試行の上限 |
| AC-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AC-012 | True | True | http://creativecommons.org/licenses/by/4.0/ |  |
| AC-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| AC-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AC-015 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| AC-016 | False | None | — | unresolved：https://api.crossref.org/works/10.3390/ijerph18094424: 再試行の上限 |
