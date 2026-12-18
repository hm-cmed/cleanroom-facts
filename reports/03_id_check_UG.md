# Phase 3：識別子とライセンスの照合（2026-12-18、対象 UG）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：18 件（retired を除く）
- DOI を Crossref で解決：16 件
- 識別子を API で補完：11 件
- 食い違い：9 件
- source_class の判定差：0 件
- unresolved（API 失敗）：2 件
- 識別子なしで候補を出したもの：1 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| UG-006 | doi→書誌 | 10.1111/den.15019 | Fujishiro; Guidelines for endoscopic management of nonvariceal upper gastrointestinal bleed; Digestive Endoscopy 2025 | 年 2025 が source にない；著者 Fujishiro・雑誌 Digestive Endoscopy・巻 37 のいずれも source にない |
| UG-007 | doi→書誌 | 10.1111/den.15019 | Fujishiro; Guidelines for endoscopic management of nonvariceal upper gastrointestinal bleed; Digestive Endoscopy 2025 | 年 2025 が source にない；著者 Fujishiro・雑誌 Digestive Endoscopy・巻 37 のいずれも source にない |
| UG-008 | doi→書誌 | 10.1055/s-0034-1393172 | Gralnek; Diagnosis and management of nonvariceal upper gastrointestinal hemorrhage: Europ; Endoscopy 2015 | 著者 Gralnek・雑誌 Endoscopy・巻 47 のいずれも source にない |
| UG-010 | doi→書誌 | 10.1055/a-2863-8314 | Gralnek; Endoscopic diagnosis and management of peptic ulcer bleeding: European Society o; Endoscopy 2026 | 著者 Gralnek・雑誌 Endoscopy・巻 58 のいずれも source にない |
| UG-012 | doi→書誌 | 10.1007/s00535-026-02504-3 | Sugimoto; Evidence-based clinical practice guidelines for peptic ulcer disease 2026; Journal of Gastroenterology 2026 | 著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |
| UG-015 | doi→書誌 | 10.1055/a-2863-8314 | Gralnek; Endoscopic diagnosis and management of peptic ulcer bleeding: European Society o; Endoscopy 2026 | 著者 Gralnek・雑誌 Endoscopy・巻 58 のいずれも source にない |
| UG-016 | doi→書誌 | 10.1055/s-0034-1393172 | Gralnek; Diagnosis and management of nonvariceal upper gastrointestinal hemorrhage: Europ; Endoscopy 2015 | 著者 Gralnek・雑誌 Endoscopy・巻 47 のいずれも source にない |
| UG-017 | doi→書誌 | 10.1055/a-2863-8314 | Gralnek; Endoscopic diagnosis and management of peptic ulcer bleeding: European Society o; Endoscopy 2026 | 著者 Gralnek・雑誌 Endoscopy・巻 58 のいずれも source にない |
| UG-018 | doi→書誌 | 10.1055/a-2863-8314 | Gralnek; Endoscopic diagnosis and management of peptic ulcer bleeding: European Society o; Endoscopy 2026 | 著者 Gralnek・雑誌 Endoscopy・巻 58 のいずれも source にない |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| — | | | なし |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| UG-002 | pmid | 33929377 | DOI 10.14309/ajg.0000000000001245 |
| UG-003 | pmid | 33929377 | DOI 10.14309/ajg.0000000000001245 |
| UG-004 | doi | 10.1056/NEJMoa1211801 | PMID 23281973 の esummary |
| UG-005 | pmid | 33929377 | DOI 10.14309/ajg.0000000000001245 |
| UG-006 | pmid | 40114631 | DOI 10.1111/den.15019 |
| UG-007 | pmid | 40114631 | DOI 10.1111/den.15019 |
| UG-008 | pmid | 26417980 | DOI 10.1055/s-0034-1393172 |
| UG-012 | pmid | 42635735 | DOI 10.1007/s00535-026-02504-3 |
| UG-012 | pmcid | PMC13615929 | DOI 10.1007/s00535-026-02504-3 |
| UG-014 | pmid | 33929377 | DOI 10.14309/ajg.0000000000001245 |
| UG-016 | pmid | 26417980 | DOI 10.1055/s-0034-1393172 |

## 5. unresolved

- UG-001: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限
- UG-013: https://api.crossref.org/works/10.1007/s00535-026-02504-3（引用元）: 403 Client Error: Forbidden for url: https://api.crossref.org/works/10.1007/s00535-026-02504-3%EF%BC%88%E5%BC%95%E7%94%A8%E5%85%83%EF%BC%89

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| UG-001 | True | None | — | Crossrefに license の記載なし（source_class は現状維持）／unresolved：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi: 再試行の上限 |
| UG-002 | True | True | — | source は略記。同じ DOI を UG-001 で書誌照合済み／Crossrefに license の記載なし（source_class は現状維持） |
| UG-003 | True | True | — | source は略記。同じ DOI を UG-001 で書誌照合済み／Crossrefに license の記載なし（source_class は現状維持） |
| UG-004 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UG-005 | True | True | — | source は略記。同じ DOI を UG-001 で書誌照合済み／Crossrefに license の記載なし（source_class は現状維持） |
| UG-006 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor | DOI が複数（10.1111/den.15019, 10.1055/a-1369-5274）。先頭を主たる DOI として照合／Crossref の書誌と source が合わない：年 2025 が source にない；著者 Fujishiro・雑誌 Digestive Endoscopy・巻 37 のいずれも source にない（Fujishiro, Digestive Endoscopy 2025） |
| UG-007 | True | True | http://onlinelibrary.wiley.com/termsAndConditions#vor | Crossref の書誌と source が合わない：年 2025 が source にない；著者 Fujishiro・雑誌 Digestive Endoscopy・巻 37 のいずれも source にない（Fujishiro, Digestive Endoscopy 2025） |
| UG-008 | True | True | — | DOI が複数（10.1055/s-0034-1393172, 10.1055/a-2863-8314）。先頭を主たる DOI として照合／Crossref の書誌と source が合わない：著者 Gralnek・雑誌 Endoscopy・巻 47 のいずれも source にない（Gralnek, Endoscopy 2015）／Crossrefに license の記載なし（source_class は現状維持） |
| UG-009 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| UG-010 | True | True | — | Crossref の書誌と source が合わない：著者 Gralnek・雑誌 Endoscopy・巻 58 のいずれも source にない（Gralnek, Endoscopy 2026）／Crossrefに license の記載なし（source_class は現状維持） |
| UG-011 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| UG-012 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Sugimoto, Journal of Gastroenterology 2026） |
| UG-013 | False | None | — | unresolved：https://api.crossref.org/works/10.1007/s00535-026-02504-3（引用元）: 403 Client Error: Forbidden for url: https://api.crossref.org/works/10.1007/s00535-026-02504-3%EF%BC%88%E5%BC%95%E7%94%A8%E5%85%83%EF%BC%89 |
| UG-014 | True | True | — | source は略記。同じ DOI を UG-001 で書誌照合済み／Crossrefに license の記載なし（source_class は現状維持） |
| UG-015 | True | True | — | Crossref の書誌と source が合わない：著者 Gralnek・雑誌 Endoscopy・巻 58 のいずれも source にない（Gralnek, Endoscopy 2026）／Crossrefに license の記載なし（source_class は現状維持） |
| UG-016 | True | True | — | Crossref の書誌と source が合わない：著者 Gralnek・雑誌 Endoscopy・巻 47 のいずれも source にない（Gralnek, Endoscopy 2015）／Crossrefに license の記載なし（source_class は現状維持） |
| UG-017 | True | True | — | Crossref の書誌と source が合わない：著者 Gralnek・雑誌 Endoscopy・巻 58 のいずれも source にない（Gralnek, Endoscopy 2026）／Crossrefに license の記載なし（source_class は現状維持） |
| UG-018 | True | True | — | Crossref の書誌と source が合わない：著者 Gralnek・雑誌 Endoscopy・巻 58 のいずれも source にない（Gralnek, Endoscopy 2026）／Crossrefに license の記載なし（source_class は現状維持） |
