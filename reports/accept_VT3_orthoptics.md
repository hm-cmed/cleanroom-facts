# 受け入れ検査：VT3_orthoptics（2026-12-07）

- 判定：**合格**（必須の修正 0 件、望ましい修正 2 件）
- カード 24 件、出典 62 件（DOI あり 46、PMID あり 46）、対象小項目 0/0、uncertainty の記載 24/24、地域の記載 24/24
- 照合：未実施（PC で --online を付けて実行する）

## 差し戻しの内容（作り手にそのまま渡せる）

次の点を直して、成果物全体をもう一度出してください。ID と SRC 番号は変えないでください。

**できれば**

1. 欠番（理由の記載あり）：VF-007
2. 論文と思われるのに DOI が空の出典：SRC-5816（医療法施行規則（昭和23年厚生省令第50号、現行法）…）、SRC-6961（道路交通法施行令（昭和35年政令第270号、e-Gov 法令検索の現行本文）…）、SRC-8100（道路交通法施行規則（昭和35年総理府令第60号、現行法）…）、SRC-8101（学校保健安全法施行規則（昭和33年文部省令第18号、現行法）…）、SRC-8120（日本コンタクトレンズ学会コンタクトレンズ診療ガイドライン編集委員会. コンタクト…）、SRC-8123（Almubrad TM, Ogbuehi KC. Clinical invest…）、SRC-8128（Dersu I, Wiggins MN, Luther A, Harper R,…）、SRC-8131（International Organization for Standardi…）。DOI があれば書く（PMID も）

## 取り込み

合格なら、成果物を `raw/` に置き、`python scripts/ingest_round.py raw/<名前>.md <接頭辞> [--append]` で取り込む。「できれば」の項目は、取り込み後に Claude Code が照合（`scripts/ncbi_crossref.py`）や補完回で対応してもよい。
