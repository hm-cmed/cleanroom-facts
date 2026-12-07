# Phase 1：取り込みレポート（SW,AD,AG,CD,MA、2026-12-07）

生成：`scripts/ingest_round.py raw/NS4a_nursing_primary.md SW,AD,AG,CD,MA`。主張文と数値は変更していない。

- 結果：書き込み済み
- カード：8件（SW-015〜SW-015、AD-017〜AD-020、AG-012〜AG-012、CD-012〜CD-012、MA-012〜MA-012）、欠番：なし
- スキーマ違反：0件
- 出典マスター：新規 17件（SRC-8200, SRC-8201, SRC-8202, SRC-8220, SRC-8221, SRC-8222, SRC-8223, SRC-8240, SRC-8241, SRC-8242, SRC-8243, SRC-8244, SRC-8245, SRC-8246, SRC-8260, SRC-8261, SRC-8280）、既存の再利用 10件（SRC-5801, SRC-5802, SRC-7407, SRC-7410, SRC-6103, SRC-7402, SRC-5410, SRC-5803, SRC-7477, SRC-3161）
- uncertainty に記載のあるカード：8件

## 形式の検査

問題なし（脚注マーカー・アンカー・basis_tag・仮ID・verifier の設定はない）

## subdomain 別

| subdomain | 件数 |
|---|---|
| 世帯構造と家族介護 | 1 |
| 疾病予防と健康増進への支援 | 1 |
| 慢性疾患のある人への自己管理支援 | 1 |
| リハビリテーション期にある患者への看護 | 1 |
| 慢性腎臓病の療養指導 | 1 |
| 介護施設・居住系サービスで生活する高齢者への看護 | 1 |
| 食物アレルギーのある子どもと家族への支援 | 1 |
| 分娩期の看護 | 1 |

## source_class 別（原本の値。Phase 3 で Crossref により確定）

| source_class | 件数 |
|---|---|
| GOV_JP | 4 |
| RESTRICTED | 3 |
| OPEN | 1 |

## SRC 別の使用件数

| SRC | 件数 |
|---|---|
| SRC-5801 | 1 |
| SRC-6103 | 1 |
| SRC-8200 | 1 |
| SRC-8220 | 1 |
| SRC-8240 | 1 |
| SRC-8244 | 1 |
| SRC-8260 | 1 |
| SRC-8280 | 1 |
