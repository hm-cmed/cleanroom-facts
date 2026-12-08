# 受け入れ検査：HOLD1a_judo_ingest（2026-12-08）

- 判定：**差し戻し**（必須の修正 2 件、望ましい修正 2 件）
- カード 17 件、出典 52 件（DOI あり 34、PMID あり 35）、対象小項目 0/0、uncertainty の記載 17/17、地域の記載 17/17
- 照合：未実施（PC で --online を付けて実行する）

## 差し戻しの内容（作り手にそのまま渡せる）

次の点を直して、成果物全体をもう一度出してください。ID と SRC 番号は変えないでください。

**必須**

1. ID が指定と違う（範囲外 []、重複 []、理由のない欠番 ['JS-002']）。欠番は理由を一覧にする
2. SRC 番号が指定の範囲外 ['SRC-6206']、または出典表にない []

**できれば**

1. 欠番（理由の記載あり）：JM-001、JL-001、JH-001、JH-002
2. 論文と思われるのに DOI が空の出典：SRC-5902（日本整形外科学会・日本リハビリテーション医学会・日本足の外科学会. 関節可動域表…）、SRC-7030（Patel DS, Statuta SM, Ahmed N. Common Fr…）、SRC-7071（Boyd AS, Benjamin HJ, Asplund C. Splints…）、SRC-8410（Dent JA (validator: Tibrewal S). Fractur…）。DOI があれば書く（PMID も）

## 取り込み

合格なら、成果物を `raw/` に置き、`python scripts/ingest_round.py raw/<名前>.md <接頭辞> [--append]` で取り込む。「できれば」の項目は、取り込み後に Claude Code が照合（`scripts/ncbi_crossref.py`）や補完回で対応してもよい。
