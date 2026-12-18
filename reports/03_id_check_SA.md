# Phase 3：識別子とライセンスの照合（2026-12-18、対象 SA）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：24 件（retired を除く）
- DOI を Crossref で解決：16 件
- 識別子を API で補完：1 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：4 件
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
| SA-010 | pmcid | PMC7159433 | DOI 10.1164/rccm.202002-0251ST |

## 5. unresolved

- SA-002: https://api.crossref.org/works/10.1136/ard-2022-223296: 再試行の上限
- SA-003: https://api.crossref.org/works/10.1136/ard.2010.133645: 再試行の上限
- SA-006: https://api.crossref.org/works/10.1093/mr/roab103: 再試行の上限
- SA-009: https://api.crossref.org/works/10.1016/j.ard.2025.01.028: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| SA-001 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SA-002 | False | None | — | unresolved：https://api.crossref.org/works/10.1136/ard-2022-223296: 再試行の上限 |
| SA-003 | False | None | — | unresolved：https://api.crossref.org/works/10.1136/ard.2010.133645: 再試行の上限 |
| SA-004 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| SA-005 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
| SA-006 | False | None | — | unresolved：https://api.crossref.org/works/10.1093/mr/roab103: 再試行の上限 |
| SA-007 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SA-008 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SA-009 | False | None | — | unresolved：https://api.crossref.org/works/10.1016/j.ard.2025.01.028: 再試行の上限 |
| SA-010 | True | True | https://creativecommons.org/licenses/by-nc/4.0/ |  |
| SA-011 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SA-012 | True | True | https://www.ersjournals.com/user-licence |  |
| SA-013 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SA-014 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SA-015 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SA-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SA-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SA-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| SA-019 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| SA-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SA-021 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SA-022 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| SA-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| SA-024 | True | True | http://www.elsevier.com/open-access/userlicense/1.0/ |  |
