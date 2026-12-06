# Phase 1：取り込みレポート（RB,RM、2026-12-06）

生成：`scripts/ingest_round.py raw/RR1_rehabilitation_common.md RB,RM`。主張文と数値は変更していない。

- 結果：書き込み済み
- カード：11件（RB-001〜RB-007、RM-001〜RM-004）、欠番：なし
- スキーマ違反：0件
- 出典マスター：新規 12件（SRC-6100, SRC-6101, SRC-6102, SRC-6103, SRC-6104, SRC-6150, SRC-6151, SRC-6152, SRC-6153, SRC-6154, SRC-6155, SRC-6156）、既存の再利用 3件（SRC-4807, SRC-5860, SRC-6080）
- uncertainty に記載のあるカード：11件

## 形式の検査

問題なし（脚注マーカー・アンカー・basis_tag・仮ID・verifier の設定はない）

## subdomain 別

| subdomain | 件数 |
|---|---|
| ICF | 1 |
| 障害モデル | 1 |
| 算定日数 | 1 |
| 実施計画書 | 1 |
| 回復期リハビリテーション病棟 | 1 |
| 地域包括ケアとリハビリテーション | 1 |
| チーム医療・多職種連携 | 1 |
| リハビリテーション医学の定義 | 1 |
| 機能回復の過程 | 1 |
| 廃用症候群 | 1 |
| 姿勢制御の基礎 | 1 |

## source_class 別（原本の値。Phase 3 で Crossref により確定）

| source_class | 件数 |
|---|---|
| GOV_JP | 7 |
| RESTRICTED | 4 |

## SRC 別の使用件数

| SRC | 件数 |
|---|---|
| SRC-6080 | 1 |
| SRC-6100 | 2 |
| SRC-6101 | 1 |
| SRC-6102 | 1 |
| SRC-6103 | 1 |
| SRC-6104 | 1 |
| SRC-6150 | 1 |
| SRC-6152 | 1 |
| SRC-6154 | 1 |
| SRC-6155 | 1 |
