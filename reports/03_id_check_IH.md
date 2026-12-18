# Phase 3：識別子とライセンスの照合（2026-12-18、対象 IH）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：31 件（retired を除く）
- DOI を Crossref で解決：28 件
- 識別子を API で補完：1 件
- 食い違い：0 件
- source_class の判定差：0 件
- unresolved（API 失敗）：1 件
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
| IH-031 | pmcid | PMC10886642 | DOI 10.3390/biomedicines12020259 |

## 5. unresolved

- IH-018: https://api.crossref.org/works/10.1001/jama.2019.8145: 再試行の上限

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| IH-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-005 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IH-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-016 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-018 | False | None | — | unresolved：https://api.crossref.org/works/10.1001/jama.2019.8145: 再試行の上限 |
| IH-019 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-021 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| IH-022 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-024 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-025 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| IH-026 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-027 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| IH-028 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| IH-029 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| IH-030 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| IH-031 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
