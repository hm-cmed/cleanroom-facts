# 受け入れ検査：VI034_ingest（2026-12-26）

- 判定：**合格**（必須の修正 0 件、望ましい修正 0 件）
- カード 1 件、出典 2 件（DOI あり 0、PMID あり 0）、対象小項目 0/0、uncertainty の記載 1/1、地域の記載 1/1
- 照合：未実施（PC で --online を付けて実行する）

## 差し戻しの内容（作り手にそのまま渡せる）

なし。

## 取り込み

合格なら、成果物を `raw/` に置き、`python scripts/ingest_round.py raw/<名前>.md <接頭辞> [--append]` で取り込む。「できれば」の項目は、取り込み後に Claude Code が照合（`scripts/ncbi_crossref.py`）や補完回で対応してもよい。
