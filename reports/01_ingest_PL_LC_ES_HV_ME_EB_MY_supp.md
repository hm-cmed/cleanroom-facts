# Phase 1：取り込みレポート（PL,LC,ES,HV,ME,EB,MY、2026-12-08）

生成：`scripts/ingest_round.py raw/KQ1Ma_physician_ingest.md PL,LC,ES,HV,ME,EB,MY`。主張文と数値は変更していない。

- 結果：書き込み済み
- カード：8件（PL-034〜PL-034、LC-056〜LC-056、ES-096〜ES-096、HV-027〜HV-027、ME-125〜ME-126、EB-014〜EB-014、MY-007〜MY-007）、欠番：なし
- スキーマ違反：0件
- 出典マスター：新規 6件（SRC-8700, SRC-8701, SRC-8702, SRC-8704, SRC-8705, SRC-8706）、既存の再利用 4件（SRC-495, SRC-5201, SRC-5865, SRC-364）
- uncertainty に記載のあるカード：8件

## 形式の検査

問題なし（脚注マーカー・アンカー・basis_tag・仮ID・verifier の設定はない）

## subdomain 別

| subdomain | 件数 |
|---|---|
| 睡眠時無呼吸症候群の関連疾患 | 1 |
| EGFR阻害薬の皮膚障害 | 1 |
| 胃食道逆流症の食道外症状 | 1 |
| HIV感染症の診断（検査の進め方） | 1 |
| 診療所の開設手続 | 1 |
| 死亡診断書と死因の種類 | 1 |
| 疫学指標（相対危険度） | 1 |
| 結核の標準治療 | 1 |

## source_class 別（原本の値。Phase 3 で Crossref により確定）

| source_class | 件数 |
|---|---|
| RESTRICTED | 3 |
| GOV_JP | 3 |
| OPEN | 1 |
| GOV_US | 1 |

## SRC 別の使用件数

| SRC | 件数 |
|---|---|
| SRC-364 | 1 |
| SRC-495 | 1 |
| SRC-5201 | 1 |
| SRC-5865 | 1 |
| SRC-8701 | 1 |
| SRC-8702 | 1 |
| SRC-8704 | 1 |
| SRC-8705 | 1 |
