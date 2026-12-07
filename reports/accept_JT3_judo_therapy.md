# 受け入れ検査：JT3_judo_therapy（2026-12-07）

- 判定：**合格**（必須の修正 0 件、望ましい修正 1 件）
- カード 29 件、出典 87 件（DOI あり 70、PMID あり 76）、対象小項目 0/0、uncertainty の記載 29/29、地域の記載 29/29
- 照合：未実施（PC で --online を付けて実行する）

## 差し戻しの内容（作り手にそのまま渡せる）

次の点を直して、成果物全体をもう一度出してください。ID と SRC 番号は変えないでください。

**できれば**

1. 論文と思われるのに DOI が空の出典：SRC-5459（柔道整復師学校養成施設指定規則（昭和47年文部省・厚生省令第2号、現行法）…）、SRC-6260（柔道整復師法施行規則（平成2年厚生省令第20号、現行法）…）、SRC-7036（Cheung K, Hatchell A, Thoma A. Approach …）、SRC-7073（富士市. FIRST AID HANDBOOK いざというときの 〜簡易版 応急…）、SRC-7803（Mohanty K, Musso D, Powell JN, Kortbeek …）、SRC-7811（Eldayrie GE, Smith K, Smith MS. Adult fo…）、SRC-7820（Hatch RL, Hacking S. Evaluation and Mana…）、SRC-7861（Wasserman A. Rheumatoid Arthritis: Commo…）、SRC-7866（Syed R. Evaluating the Limping Child: A …）。DOI があれば書く（PMID も）

## 取り込み

合格なら、成果物を `raw/` に置き、`python scripts/ingest_round.py raw/<名前>.md <接頭辞> [--append]` で取り込む。「できれば」の項目は、取り込み後に Claude Code が照合（`scripts/ncbi_crossref.py`）や補完回で対応してもよい。
