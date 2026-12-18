# Phase 3：識別子とライセンスの照合（2026-12-18、対象 HP）

生成：`scripts/verify_ids.py`。API 応答は `.cache/`（git 管理外）。

## 1. 概要

- 照合したカード：21 件（retired を除く）
- DOI を Crossref で解決：19 件
- 識別子を API で補完：26 件
- 食い違い：10 件
- source_class の判定差：0 件
- unresolved（API 失敗）：0 件
- 識別子なしで候補を出したもの：1 件

## 2. 食い違い（書き換えていない）

| ID | 項目 | 既存値 | API の値 | 内容 |
|---|---|---|---|---|
| HP-004 | doi→書誌 | 10.1007/s00535-026-02504-3 | Sugimoto; Evidence-based clinical practice guidelines for peptic ulcer disease 2026; Journal of Gastroenterology 2026 | 著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |
| HP-005 | doi→書誌 | 10.1007/s00535-026-02504-3 | Sugimoto; Evidence-based clinical practice guidelines for peptic ulcer disease 2026; Journal of Gastroenterology 2026 | 著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |
| HP-006 | doi→書誌 | 10.1007/s00535-026-02504-3 | Sugimoto; Evidence-based clinical practice guidelines for peptic ulcer disease 2026; Journal of Gastroenterology 2026 | 著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |
| HP-007 | doi→書誌 | 10.1007/s00535-026-02504-3 | Sugimoto; Evidence-based clinical practice guidelines for peptic ulcer disease 2026; Journal of Gastroenterology 2026 | 著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |
| HP-011 | doi→書誌 | 10.1007/s00535-026-02379-4 | Isomoto; Guidelines for the management of Helicobacter pylori infection in Japan: 2024 re; Journal of Gastroenterology 2026 | 年 2026 が source にない；著者 Isomoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |
| HP-013 | doi→書誌 | 10.1007/s00535-026-02379-4 | Isomoto; Guidelines for the management of Helicobacter pylori infection in Japan: 2024 re; Journal of Gastroenterology 2026 | 年 2026 が source にない；著者 Isomoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |
| HP-014 | doi→書誌 | 10.1007/s00535-026-02379-4 | Isomoto; Guidelines for the management of Helicobacter pylori infection in Japan: 2024 re; Journal of Gastroenterology 2026 | 年 2026 が source にない；著者 Isomoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |
| HP-015 | doi→書誌 | 10.1007/s00535-026-02379-4 | Isomoto; Guidelines for the management of Helicobacter pylori infection in Japan: 2024 re; Journal of Gastroenterology 2026 | 年 2026 が source にない；著者 Isomoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |
| HP-016 | doi→書誌 | 10.1007/s00535-026-02379-4 | Isomoto; Guidelines for the management of Helicobacter pylori infection in Japan: 2024 re; Journal of Gastroenterology 2026 | 年 2026 が source にない；著者 Isomoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |
| HP-019 | doi→書誌 | 10.1007/s00535-026-02504-3 | Sugimoto; Evidence-based clinical practice guidelines for peptic ulcer disease 2026; Journal of Gastroenterology 2026 | 著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない |

## 3. source_class の判定差

| ID | 既存 | Crossref の判定 | license URL |
|---|---|---|---|
| — | | | なし |

ES・GD・IN・LV は人間の委任により判定値を反映済み。HP・UG はレポートのみ。

## 4. API で補完した識別子

| ID | 項目 | 値 | 経路 |
|---|---|---|---|
| HP-001 | pmid | 37823466 | DOI 10.1111/hel.13028 |
| HP-004 | pmid | 42635735 | DOI 10.1007/s00535-026-02504-3 |
| HP-004 | pmcid | PMC13615929 | DOI 10.1007/s00535-026-02504-3 |
| HP-005 | pmid | 42635735 | DOI 10.1007/s00535-026-02504-3 |
| HP-005 | pmcid | PMC13615929 | DOI 10.1007/s00535-026-02504-3 |
| HP-006 | pmid | 42635735 | DOI 10.1007/s00535-026-02504-3 |
| HP-006 | pmcid | PMC13615929 | DOI 10.1007/s00535-026-02504-3 |
| HP-007 | pmid | 42635735 | DOI 10.1007/s00535-026-02504-3 |
| HP-007 | pmcid | PMC13615929 | DOI 10.1007/s00535-026-02504-3 |
| HP-009 | pmid | 39626064 | DOI 10.14309/ajg.0000000000002968 |
| HP-011 | pmid | 41902905 | DOI 10.1007/s00535-026-02379-4 |
| HP-011 | pmcid | PMC13283202 | DOI 10.1007/s00535-026-02379-4 |
| HP-012 | pmid | 39626064 | DOI 10.14309/ajg.0000000000002968 |
| HP-013 | pmid | 41902905 | DOI 10.1007/s00535-026-02379-4 |
| HP-013 | pmcid | PMC13283202 | DOI 10.1007/s00535-026-02379-4 |
| HP-014 | pmid | 41902905 | DOI 10.1007/s00535-026-02379-4 |
| HP-014 | pmcid | PMC13283202 | DOI 10.1007/s00535-026-02379-4 |
| HP-015 | pmid | 41902905 | DOI 10.1007/s00535-026-02379-4 |
| HP-015 | pmcid | PMC13283202 | DOI 10.1007/s00535-026-02379-4 |
| HP-016 | pmid | 41902905 | DOI 10.1007/s00535-026-02379-4 |
| HP-016 | pmcid | PMC13283202 | DOI 10.1007/s00535-026-02379-4 |
| HP-017 | pmcid | PMC4552923 | DOI 10.1136/gutjnl-2015-309252 |
| HP-019 | pmid | 42635735 | DOI 10.1007/s00535-026-02504-3 |
| HP-019 | pmcid | PMC13615929 | DOI 10.1007/s00535-026-02504-3 |
| HP-020 | pmid | 36614921 | DOI 10.3390/jcm12010120 |
| HP-020 | pmcid | PMC9820981 | DOI 10.3390/jcm12010120 |

## 5. unresolved

なし

## 6. カードごとの結果

| ID | DOI解決 | PMID一致 | license | notes |
|---|---|---|---|---|
| HP-001 | True | True | http://creativecommons.org/licenses/by-nc-nd/4.0/ |  |
| HP-002 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| HP-003 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| HP-004 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Sugimoto, Journal of Gastroenterology 2026） |
| HP-005 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Sugimoto, Journal of Gastroenterology 2026） |
| HP-006 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Sugimoto, Journal of Gastroenterology 2026） |
| HP-007 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Sugimoto, Journal of Gastroenterology 2026） |
| HP-008 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HP-009 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HP-010 | False | None | — | 識別子なし。Crossref の候補 3 件を proposals/id_candidates.csv に出力 |
| HP-011 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：年 2026 が source にない；著者 Isomoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Isomoto, Journal of Gastroenterology 2026） |
| HP-012 | True | True | — | source は略記。同じ DOI を HP-009 で書誌照合済み／Crossrefに license の記載なし（source_class は現状維持） |
| HP-013 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：年 2026 が source にない；著者 Isomoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Isomoto, Journal of Gastroenterology 2026） |
| HP-014 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：年 2026 が source にない；著者 Isomoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Isomoto, Journal of Gastroenterology 2026） |
| HP-015 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：年 2026 が source にない；著者 Isomoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Isomoto, Journal of Gastroenterology 2026） |
| HP-016 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：年 2026 が source にない；著者 Isomoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Isomoto, Journal of Gastroenterology 2026） |
| HP-017 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
| HP-018 | False | None | — | 識別子なし（公的資料・企業資料・和文資料、または出典未取得）。Crossref 検索の対象外 |
| HP-019 | True | True | https://creativecommons.org/licenses/by/4.0 | Crossref の書誌と source が合わない：著者 Sugimoto・雑誌 Journal of Gastroenterology・巻 61 のいずれも source にない（Sugimoto, Journal of Gastroenterology 2026） |
| HP-020 | True | True | https://creativecommons.org/licenses/by/4.0/ |  |
| HP-021 | True | True | — | Crossrefに license の記載なし（source_class は現状維持） |
