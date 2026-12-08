# Phase 1：取り込みレポート（VN,VB,VT,LW,CP,AD、2026-12-08）

生成：`scripts/ingest_round.py raw/HOLD1d_orthoptics_rehab_nursing_ingest.md VN,VB,VT,LW,CP,AD`。主張文と数値は変更していない。

- 結果：書き込み済み
- カード：10件（VN-013〜VN-002、VB-012〜VB-003、VT-013〜VT-005、LW-010〜LW-001、CP-005〜CP-008、AD-021〜AD-021）、欠番：CP-005, CP-006
- スキーマ違反：0件
- 出典マスター：新規 20件（SRC-6524, SRC-6525, SRC-6536, SRC-6537, SRC-6538, SRC-6562, SRC-6567, SRC-8262, SRC-8480, SRC-8481, SRC-8482, SRC-8483, SRC-8484, SRC-8485, SRC-8486, SRC-8487, SRC-8488, SRC-8489, SRC-8490, SRC-8491）、既存の再利用 11件（SRC-5453, SRC-5940, SRC-5941, SRC-6500, SRC-6535, SRC-6571, SRC-6574, SRC-7356, SRC-7358, SRC-7402, SRC-961）
- uncertainty に記載のあるカード：10件

## 形式の検査

問題なし（脚注マーカー・アンカー・basis_tag・仮ID・verifier の設定はない）

## subdomain 別

| subdomain | 件数 |
|---|---|
| 他覚的屈折検査と自覚的屈折検査の使い分けと調節麻痺下屈折検査の位置づけ | 1 |
| Worth 4灯試験と Bagolini 線条検査による網膜対応の評価 | 1 |
| Hess 赤緑試験の読み方と麻痺筋の同定 | 1 |
| 医師の具体的な指示が必要な矯正訓練と検査 | 1 |
| 後天眼球運動障害（複視）のリハビリテーション | 1 |
| ロービジョン評価と視覚補助具の選定と指導 | 1 |
| 乳がん術後 | 1 |
| 骨転移 | 1 |
| 糖尿病のある人への療養指導 | 1 |
| 乳がん術後のリンパ浮腫の予防とケアの指導 | 1 |

## source_class 別（原本の値。Phase 3 で Crossref により確定）

| source_class | 件数 |
|---|---|
| RESTRICTED | 6 |
| OPEN | 2 |
| UNKNOWN | 1 |
| GOV_JP | 1 |

## SRC 別の使用件数

| SRC | 件数 |
|---|---|
| SRC-5940 | 1 |
| SRC-6500 | 1 |
| SRC-6524 | 1 |
| SRC-6538 | 1 |
| SRC-7358 | 1 |
| SRC-8262 | 1 |
| SRC-8480 | 1 |
| SRC-8486 | 1 |
| SRC-8489 | 1 |
| SRC-8491 | 1 |
