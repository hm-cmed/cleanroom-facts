# 受け入れ検査：KQ1_physician_exam_facts（2026-12-08）

- 判定：**合格**（必須の修正 0 件、望ましい修正 1 件）
- カード 9 件、出典 11 件（DOI あり 3、PMID あり 4）、対象小項目 0/0、uncertainty の記載 9/9、地域の記載 9/9
- 照合：未実施（PC で --online を付けて実行する）

## 差し戻しの内容（作り手にそのまま渡せる）

次の点を直して、成果物全体をもう一度出してください。ID と SRC 番号は変えないでください。

**できれば**

1. 論文と思われるのに DOI が空の出典：SRC-495（日本呼吸器学会・厚生労働科学研究費補助金難治性疾患政策研究事業「難治性呼吸器疾患…）、SRC-8701（日本エイズ学会・日本臨床検査医学会. 診療におけるHIV-1/2感染症の診断ガイ…）、SRC-8703（Doherty CM, Forbes RB. Diagnostic Lumbar…）。DOI があれば書く（PMID も）

## 取り込み

合格なら、成果物を `raw/` に置き、`python scripts/ingest_round.py raw/<名前>.md <接頭辞> [--append]` で取り込む。「できれば」の項目は、取り込み後に Claude Code が照合（`scripts/ncbi_crossref.py`）や補完回で対応してもよい。
