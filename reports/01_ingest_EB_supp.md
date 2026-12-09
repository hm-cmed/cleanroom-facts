# Phase 1：取り込みレポート（EB、2026-12-09）

生成：`scripts/ingest_round.py raw/EB2a_evidence_methods_renum.md EB`。主張文と数値は変更していない。

- 結果：書き込み済み
- カード：14件（EB-015〜EB-028）、欠番：なし
- スキーマ違反：0件
- 出典マスター：新規 19件（SRC-5518, SRC-5519, SRC-5520, SRC-5521, SRC-5522, SRC-5523, SRC-5524, SRC-5525, SRC-5526, SRC-5527, SRC-5528, SRC-5529, SRC-5530, SRC-5531, SRC-5532, SRC-5533, SRC-5534, SRC-5535, SRC-5536）、既存の再利用 2件（SRC-5500, SRC-5510）
- uncertainty に記載のあるカード：14件

## 形式の検査

問題なし（脚注マーカー・アンカー・basis_tag・仮ID・verifier の設定はない）

## subdomain 別

| subdomain | 件数 |
|---|---|
| EBMの基礎 | 5 |
| 診療ガイドラインの作成 | 4 |
| レビュー論文の作成 | 3 |
| 患者市民参画 | 2 |

## source_class 別（原本の値。Phase 3 で Crossref により確定）

| source_class | 件数 |
|---|---|
| RESTRICTED | 11 |
| OPEN | 2 |
| UNKNOWN | 1 |

## SRC 別の使用件数

| SRC | 件数 |
|---|---|
| SRC-5500 | 1 |
| SRC-5518 | 1 |
| SRC-5519 | 1 |
| SRC-5521 | 1 |
| SRC-5523 | 1 |
| SRC-5525 | 1 |
| SRC-5526 | 1 |
| SRC-5527 | 1 |
| SRC-5529 | 1 |
| SRC-5530 | 1 |
| SRC-5531 | 1 |
| SRC-5533 | 1 |
| SRC-5534 | 1 |
| SRC-5536 | 1 |
