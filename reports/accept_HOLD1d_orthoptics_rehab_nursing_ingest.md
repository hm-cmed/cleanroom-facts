# 受け入れ検査：HOLD1d_orthoptics_rehab_nursing_ingest（2026-12-08）

- 判定：**差し戻し**（必須の修正 2 件、望ましい修正 1 件）
- カード 10 件、出典 31 件（DOI あり 19、PMID あり 14）、対象小項目 0/0、uncertainty の記載 10/10、地域の記載 10/10
- 照合：未実施（PC で --online を付けて実行する）

## 差し戻しの内容（作り手にそのまま渡せる）

次の点を直して、成果物全体をもう一度出してください。ID と SRC 番号は変えないでください。

**必須**

1. ID が指定と違う（範囲外 []、重複 []、理由のない欠番 ['VT-004', 'AD-010', 'AD-011', 'AD-012', 'AD-013', 'AD-014', 'AD-015', 'AD-016', 'AD-017', 'AD-018', 'AD-019', 'AD-020']）。欠番は理由を一覧にする
2. SRC 番号が指定の範囲外 ['SRC-6524', 'SRC-6525', 'SRC-6536', 'SRC-6537', 'SRC-6538', 'SRC-6562', 'SRC-6567', 'SRC-8262']、または出典表にない []

**できれば**

1. 論文と思われるのに DOI が空の出典：SRC-5941（日本リハビリテーション医学会診療ガイドライン委員会 がんのリハビリテーション診療…）、SRC-6500（視能訓練士法施行規則（昭和46年厚生省令第28号、現行）…）、SRC-6535（Worth C. Squint: Its Causes, Pathology, …）、SRC-6537（Hess WR. Archiv für Augenheilkunde. 1908…）、SRC-8485（Vaishali KV, Vijayalakshmi P. Understand…）。DOI があれば書く（PMID も）

## 取り込み

合格なら、成果物を `raw/` に置き、`python scripts/ingest_round.py raw/<名前>.md <接頭辞> [--append]` で取り込む。「できれば」の項目は、取り込み後に Claude Code が照合（`scripts/ncbi_crossref.py`）や補完回で対応してもよい。
