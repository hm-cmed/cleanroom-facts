# Phase 3：識別子とライセンスの照合（2026-12-18、対象 PV）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：32 件（retired を除く）
- DOI を Crossref で解決：29 件
- 識別子を API で補完：16 件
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
| PV-001 | doi | 10.1183/13993003.02426-2016 | PMID 28860265 の esummary |
| PV-002 | pmid | 41712677 | DOI 10.1161/CIR.0000000000001415 |
| PV-003 | pmid | 41712677 | DOI 10.1161/CIR.0000000000001415 |
| PV-004 | pmid | 41712677 | DOI 10.1161/CIR.0000000000001415 |
| PV-005 | pmid | 41712677 | DOI 10.1161/CIR.0000000000001415 |
| PV-006 | pmid | 41712677 | DOI 10.1161/CIR.0000000000001415 |
| PV-007 | pmid | 41712677 | DOI 10.1161/CIR.0000000000001415 |
| PV-008 | pmid | 41712677 | DOI 10.1161/CIR.0000000000001415 |
| PV-009 | pmid | 41712677 | DOI 10.1161/CIR.0000000000001415 |
| PV-010 | pmid | 41712677 | DOI 10.1161/CIR.0000000000001415 |
| PV-011 | pmid | 24716681 | DOI 10.1056/NEJMoa1302097 |
| PV-012 | pmid | 24716681 | DOI 10.1056/NEJMoa1302097 |
| PV-015 | pmid | 41712677 | DOI 10.1161/CIR.0000000000001415 |
| PV-029 | pmid | 32894695 | DOI 10.7326/M20-1443 |
| PV-030 | pmid | 32894695 | DOI 10.7326/M20-1443 |
| PV-031 | pmid | 32894695 | DOI 10.7326/M20-1443 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| PV-001 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-002 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-005 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-006 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-010 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-012 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-013 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-014 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-015 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-016 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| PV-017 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| PV-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PV-019 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| PV-020 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| PV-021 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PV-022 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| PV-023 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| PV-024 | True | True | https://www.ersjournals.com/user-licence |  |
| PV-025 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| PV-026 | True | True | https://www.ersjournals.com/user-licence |  |
| PV-027 | True | None | https://www.elsevier.com/tdm/userlicense/1.0/ | PubMed に DOI の登録なし（PMID なし） |
| PV-028 | True | None | https://www.elsevier.com/tdm/userlicense/1.0/ | PubMed に DOI の登録なし（PMID なし） |
| PV-029 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-030 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-031 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PV-032 | True | True | https://www.ersjournals.com/user-licence |  |
