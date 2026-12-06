# 受け入れ検査：VT1_orthoptics（2026-12-06）

- 判定：**合格**（必須の修正 0 件、望ましい修正 1 件）
- カード 35 件、出典 66 件（DOI あり 40、PMID あり 34）、対象小項目 0/0、uncertainty の記載 35/35、地域の記載 35/35
- 照合：未実施（PC で --online を付けて実行する）

## 差し戻しの内容（作り手にそのまま渡せる）

次の点を直して、成果物全体をもう一度出してください。ID と SRC 番号は変えないでください。

**できれば**

1. 論文と思われるのに DOI が空の出典：SRC-6500（視能訓練士法施行規則（昭和46年厚生省令第28号、現行）…）、SRC-6501（Panum PL. Physiologische Untersuchungen …）、SRC-6503（Heckmann T, Schor CM. Panum's fusional a…）、SRC-6506（Phillips RJ. Spectacles and Eyeglasses: …）、SRC-6507（Bhootra AK. Ophthalmic Lenses. Jaypee Br…）、SRC-6508（A new unity for angular measurements in …）、SRC-6522（小林義治、松岡久美子、臼井千惠、岡真由美 編. 視能学 第3版. 文光堂. 20…）、SRC-6523（丸尾敏夫 編. 視能矯正学 改訂第3版. 金原出版. 2012年. ISBN 9…）、SRC-6526（Carl Zeiss Meditec. Guide to Interpretat…）、SRC-6532（Matsumoto C. Quantification of metamorph…）、SRC-6535（Worth C. Squint: Its Causes, Pathology, …）、SRC-6537（Hess WR. Archiv für Augenheilkunde. 1908…）、SRC-6549（ドライアイ研究会 ドライアイの定義および診断基準委員会. 日本のドライアイの定義…）、SRC-6556（Johns Hopkins Wilmer Eye Institute. Tono…）、SRC-6564（公益社団法人日本視能訓練士協会 監修. 視能訓練学（視能学エキスパート）. 医学…）、SRC-6565（園田康平、佐藤美保 編. 弱視・斜視診療エキスパートガイド. 中山書店. 202…）、SRC-6566（佐藤美保、石川均（日本弱視斜視学会・日本神経眼科学会）. 斜視に対するボツリヌス…）、SRC-6569（身体障害者福祉法施行規則（昭和25年厚生省令第15号、現行法）別表第5号（身体障…）、SRC-6570（専門医のための眼科診療クオリファイ26 ロービジョンケアの実際. 中山書店. 2…）。DOI があれば書く（PMID も）

## 取り込み

合格なら、成果物を `raw/` に置き、`python scripts/ingest_round.py raw/<名前>.md <接頭辞> [--append]` で取り込む。「できれば」の項目は、取り込み後に Claude Code が照合（`scripts/ncbi_crossref.py`）や補完回で対応してもよい。
