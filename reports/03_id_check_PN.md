# Phase 3：識別子とライセンスの照合（2026-12-18、対象 PN）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：25 件（retired を除く）
- DOI を Crossref で解決：25 件
- 識別子を API で補完：13 件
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
| PN-001 | pmcid | PMC7650053 | DOI 10.1186/s42466-020-00064-2 |
| PN-002 | pmcid | PMC7650053 | DOI 10.1186/s42466-020-00064-2 |
| PN-004 | pmcid | PMC6821638 | DOI 10.1038/s41582-019-0250-9 |
| PN-005 | pmcid | PMC6821638 | DOI 10.1038/s41582-019-0250-9 |
| PN-007 | pmcid | PMC6464149 | DOI 10.1002/14651858.CD001446.pub5 |
| PN-009 | pmcid | PMC8237398 | DOI 10.1212/NXI.0000000000001014 |
| PN-013 | pmcid | PMC7650053 | DOI 10.1186/s42466-020-00064-2 |
| PN-014 | pmcid | PMC8179912 | DOI 10.1007/s00415-019-09688-0 |
| PN-018 | pmcid | PMC11928260 | DOI 10.5435/JAAOS-D-24-01179 |
| PN-019 | pmcid | PMC4896870 | DOI 10.1007/s12178-016-9327-x |
| PN-020 | pmcid | PMC4685754 | DOI 10.1097/j.pain.0000000000000307 |
| PN-021 | pmcid | PMC4685754 | DOI 10.1097/j.pain.0000000000000307 |
| PN-022 | pmcid | PMC4493167 | DOI 10.1016/S1474-4422(14)70251-0 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| PN-001 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| PN-002 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| PN-003 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PN-004 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| PN-005 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| PN-006 | True | None | https://www.elsevier.com/tdm/userlicense/1.0/ | PubMed に DOI の登録なし（PMID なし） |
| PN-007 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PN-008 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PN-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PN-010 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PN-011 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
| PN-012 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PN-013 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| PN-014 | True | True | https://creativecommons.org/licenses/by/4.0 |  |
| PN-015 | True | True | http://www.nejmgroup.org/legal/terms-of-use.htm |  |
| PN-016 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PN-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PN-018 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PN-019 | True | True | http://www.springer.com/tdm |  |
| PN-020 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PN-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PN-022 | True | True | https://www.elsevier.com/tdm/userlicense/1.0/ |  |
| PN-023 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| PN-024 | True | True | https://journals.sagepub.com/page/policies/text-and-data-mining-license |  |
| PN-025 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor |  |
