# Phase 1：取り込みレポート（RB,RM、2026-12-06）

生成：`scripts/ingest_round.py raw/RR2_rehabilitation_common.md RB,RM`。主張文と数値は変更していない。

- 結果：書き込み済み
- カード：10件（RB-008〜RB-013、RM-005〜RM-009）、欠番：RM-006
- スキーマ違反：0件
- 出典マスター：新規 15件（SRC-6900, SRC-6901, SRC-6902, SRC-6903, SRC-6904, SRC-6920, SRC-6921, SRC-6922, SRC-6923, SRC-6924, SRC-6960, SRC-6961, SRC-6962, SRC-6963, SRC-6964）、既存の再利用 15件（SRC-312, SRC-5102, SRC-5803, SRC-5816, SRC-5831, SRC-5832, SRC-5865, SRC-5960, SRC-5962, SRC-5963, SRC-5964, SRC-6006, SRC-6067, SRC-6082, SRC-6101）
- uncertainty に記載のあるカード：10件

## 形式の検査

問題なし（脚注マーカー・アンカー・basis_tag・仮ID・verifier の設定はない）

## subdomain 別

| subdomain | 件数 |
|---|---|
| 骨折リエゾンサービス | 1 |
| 医療安全と診療記録 | 1 |
| 就労支援の制度 | 1 |
| 高次脳機能障害への対応の総論 | 1 |
| 介護予防・日常生活支援総合事業 | 1 |
| 認知症の地域支援 | 1 |
| ADL評価の総論 | 1 |
| 福祉用具の選定と適合評価 | 1 |
| 自動車運転の制度 | 1 |
| 運動強度の自覚的評価 | 1 |

## source_class 別（原本の値。Phase 3 で Crossref により確定）

| source_class | 件数 |
|---|---|
| GOV_JP | 7 |
| RESTRICTED | 3 |

## SRC 別の使用件数

| SRC | 件数 |
|---|---|
| SRC-312 | 1 |
| SRC-5816 | 1 |
| SRC-5831 | 1 |
| SRC-5960 | 1 |
| SRC-5963 | 1 |
| SRC-6900 | 1 |
| SRC-6902 | 1 |
| SRC-6920 | 1 |
| SRC-6923 | 1 |
| SRC-6960 | 1 |
