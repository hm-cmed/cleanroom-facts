# Phase 1：取り込みレポート（JU,JK,JS、2026-12-06）

生成：`scripts/ingest_round.py raw/JT1a_judo_therapy_primary.md JU,JK,JS`。主張文と数値は変更していない。

- 結果：書き込み済み
- カード：8件（JU-001〜JU-002、JK-001〜JK-005、JS-001〜JS-002）、欠番：JS-001
- スキーマ違反：0件
- 出典マスター：新規 10件（SRC-6200, SRC-6201, SRC-6202, SRC-6203, SRC-6205, SRC-6221, SRC-6260, SRC-6261, SRC-6262, SRC-6263）、既存の再利用 2件（SRC-1974, SRC-5456）
- uncertainty に記載のあるカード：8件

## 形式の検査

問題なし（脚注マーカー・アンカー・basis_tag・仮ID・verifier の設定はない）

## subdomain 別

| subdomain | 件数 |
|---|---|
| 定義と業務の範囲 | 1 |
| 職業倫理 | 1 |
| 足関節捻挫 | 1 |
| 業務の制限 | 1 |
| 施術の制限 | 1 |
| 施術所 | 1 |
| 療養費 | 1 |
| 施術管理者 | 1 |

## source_class 別（原本の値。Phase 3 で Crossref により確定）

| source_class | 件数 |
|---|---|
| GOV_JP | 6 |
| RESTRICTED | 2 |

## SRC 別の使用件数

| SRC | 件数 |
|---|---|
| SRC-1974 | 1 |
| SRC-5456 | 4 |
| SRC-6202 | 1 |
| SRC-6262 | 1 |
| SRC-6263 | 1 |
