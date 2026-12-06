# 受け入れ検査：VT2_orthoptics（2026-12-06）

- 判定：**差し戻し**（必須の修正 1 件、望ましい修正 2 件）
- カード 24 件、出典 70 件（DOI あり 57、PMID あり 55）、対象小項目 0/0、uncertainty の記載 24/24、地域の記載 24/24
- 照合：未実施（PC で --online を付けて実行する）

## 差し戻しの内容（作り手にそのまま渡せる）

次の点を直して、成果物全体をもう一度出してください。ID と SRC 番号は変えないでください。

**必須**

1. SRC 番号が指定の範囲外 ['SRC-6571']、または出典表にない []

**できれば**

1. 欠番（理由の記載あり）：VT-007
2. 論文と思われるのに DOI が空の出典：SRC-7303（文部科学省 中央教育審議会. 今後の特別支援教育の在り方について（最終報告）「2…）、SRC-7329（Jorge J, Queirós A, Almeida JB, Parafita…）、SRC-7332（Pelli DG, Robson JG, Wilkins AJ. The des…）、SRC-7355（Pateras E, Tzamouranis D. Technique for …）、SRC-7369（Behboudi H, Pourhabibi A, Heidarzade A, …）、SRC-7376（McGee S. Evidence-Based Physical Diagnos…）。DOI があれば書く（PMID も）

## 取り込み

合格なら、成果物を `raw/` に置き、`python scripts/ingest_round.py raw/<名前>.md <接頭辞> [--append]` で取り込む。「できれば」の項目は、取り込み後に Claude Code が照合（`scripts/ncbi_crossref.py`）や補完回で対応してもよい。
