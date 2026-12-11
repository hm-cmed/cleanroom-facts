# Phase 1：取り込みレポート（EB、2026-12-11）

生成：`scripts/ingest_round.py raw/EB030_031_NNT_supplement.md EB`。主張文と数値は変更していない。

- 結果：**書き込みを中止**（下の問題を解消してから再実行）
- カード：2件（EB-030〜EB-031）、欠番：なし
- スキーマ違反：0件
- 出典マスター：新規 0件（）、既存の再利用 0件（）
- uncertainty に記載のあるカード：2件

## 形式の検査

- カードが参照しているが出典マスターにない SRC：['SRC-9001', 'SRC-9002']

## subdomain 別

| subdomain | 件数 |
|---|---|
| EBMの基礎 | 2 |

## source_class 別（原本の値。Phase 3 で Crossref により確定）

| source_class | 件数 |
|---|---|
| RESTRICTED | 2 |

## SRC 別の使用件数

| SRC | 件数 |
|---|---|
| SRC-9001 | 1 |
| SRC-9002 | 1 |
