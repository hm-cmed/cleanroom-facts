# 受け入れ検査：JT2_judo_therapy（2026-12-06）

- 判定：**差し戻し**（必須の修正 1 件、望ましい修正 1 件）
- カード 28 件、出典 87 件（DOI あり 52、PMID あり 59）、対象小項目 0/0、uncertainty の記載 28/28、地域の記載 28/28
- 照合：未実施（PC で --online を付けて実行する）

## 差し戻しの内容（作り手にそのまま渡せる）

次の点を直して、成果物全体をもう一度出してください。ID と SRC 番号は変えないでください。

**必須**

1. SRC 番号が指定の範囲外 ['SRC-6209', 'SRC-6210', 'SRC-6211', 'SRC-6212', 'SRC-6213', 'SRC-6214', 'SRC-6215', 'SRC-6216']、または出典表にない []

**できれば**

1. 論文と思われるのに DOI が空の出典：SRC-5902（日本整形外科学会・日本リハビリテーション医学会・日本足の外科学会. 関節可動域表…）、SRC-6200（柔道整復研修試験財団 編. 柔道整復師国家試験出題基準 2022年版. 医歯薬出…）、SRC-1789（日本整形外科学会・日本腰痛学会 監修、日本整形外科学会診療ガイドライン委員会・腰…）、SRC-1921（日本脳神経外科学会・日本脳神経外傷学会（監）. 頭部外傷治療・管理のガイドライン…）、SRC-7004（National Institute for Health and Care E…）、SRC-7010（日本老年医学会. 高齢者災害時医療ガイドライン2011（試作版）の頭部外傷の節…）、SRC-7030（Patel DS, Statuta SM, Ahmed N. Common Fr…）、SRC-7036（Cheung K, Hatchell A, Thoma A. Approach …）、SRC-7048（Madeley NJ, Srinivasan CM, Crandall JR. …）、SRC-7049（Dunoski B. Imaging the Pediatric Athlete…）、SRC-7054（Okoje VN, Aladelusi TO, Abimbola TA. Man…）、SRC-7058（Shenouda S, Means O, Fahrenkopf M, et al…）、SRC-7071（Boyd AS, Benjamin HJ, Asplund C. Splints…）、SRC-7073（富士市. FIRST AID HANDBOOK いざというときの 〜簡易版 応急…）、SRC-7078（Salzman B. Gait and balance disorders in…）、SRC-7081（公益社団法人栃木県柔道整復師会. 会報 Vol.344（令和3年5月1日発行、栃…）。DOI があれば書く（PMID も）

## 取り込み

合格なら、成果物を `raw/` に置き、`python scripts/ingest_round.py raw/<名前>.md <接頭辞> [--append]` で取り込む。「できれば」の項目は、取り込み後に Claude Code が照合（`scripts/ncbi_crossref.py`）や補完回で対応してもよい。
