# Phase 1：取り込みレポート（AZ,AA,MG,SU,RL、2026-12-08）

生成：`scripts/ingest_round.py raw/HOLD1b_anma_ingest.md AZ,AA,MG,SU,RL`。主張文と数値は変更していない。

- 結果：書き込み済み
- カード：8件（AZ-010〜AZ-002、AA-008〜AA-004、MG-007〜MG-004、SU-007〜SU-003、RL-007〜RL-003）、欠番：なし
- スキーマ違反：0件
- 出典マスター：新規 31件（SRC-6304, SRC-6306, SRC-6307, SRC-6308, SRC-6310, SRC-6349, SRC-8430, SRC-8431, SRC-8432, SRC-8433, SRC-8434, SRC-8435, SRC-8436, SRC-8437, SRC-8438, SRC-8439, SRC-8440, SRC-8441, SRC-8442, SRC-8443, SRC-8444, SRC-8445, SRC-8446, SRC-8447, SRC-8448, SRC-8449, SRC-8450, SRC-8451, SRC-8452, SRC-8453, SRC-8454）、既存の再利用 3件（SRC-5457, SRC-7146, SRC-7923）
- uncertainty に記載のあるカード：8件

## 形式の検査

問題なし（脚注マーカー・アンカー・basis_tag・仮ID・verifier の設定はない）

## subdomain 別

| subdomain | 件数 |
|---|---|
| あん摩・マッサージ・指圧の区別 | 1 |
| 治効の基礎：刺激の受容と伝導 | 1 |
| あん摩の生理的作用 | 1 |
| 刺激量と感受性 | 1 |
| 運動法 | 1 |
| 結合織マッサージ | 1 |
| 歴史 | 1 |
| その他の関連手技療法 | 1 |

## source_class 別（原本の値。Phase 3 で Crossref により確定）

| source_class | 件数 |
|---|---|
| RESTRICTED | 5 |
| GOV_JP | 2 |
| OPEN | 1 |

## SRC 別の使用件数

| SRC | 件数 |
|---|---|
| SRC-5457 | 1 |
| SRC-8433 | 1 |
| SRC-8435 | 1 |
| SRC-8437 | 1 |
| SRC-8440 | 1 |
| SRC-8442 | 1 |
| SRC-8444 | 1 |
| SRC-8449 | 1 |
