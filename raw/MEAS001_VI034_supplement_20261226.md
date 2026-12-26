# 補強カード納品文書（MEAS_001 v3 のコプリック斑追加）

- 作成：2026-12-26（Muse）
- 対象動画：MEAS_001 v3「日本は麻疹を排除したのに、なぜ届出がある？」（コプリック斑の場面を追加した改訂版）
- カードは仮番号・仮出典番号で、レポジトリ登録は未実施です。ダブルチェック→受け入れ検査→登録をお願いします。
- ライセンス確認状況：
  - VI-034（国立健康危機管理研究機構「麻しん（詳細版）」2024年8月23日改訂）：出典ページ自体にCC等の明示ライセンス表示は確認できなかった。日本の公的資料として legal_basis B・source_class GOV_JP で扱った（既存カード VI-011 と同じ扱い）。実表示でのライセンス確認は登録時にお願いします。
- 作業コピー：~/workspace/video_studio/data/facts/VI.yaml に追記済み（status: draft、verifier: null）
- 以下のYAMLブロックは作業コピーの該当箇所をそのまま抜き出したものです。

---

## VI-034

```yaml
- id: VI-034
  domain: VI
  subdomain: 麻疹
  assertion:
    plain_statement_ja: 麻疹では、発疹出現の1～2日前頃に、頬粘膜の臼歯対面に、やや隆起し紅暈に囲まれた約1mm径の白色小斑点（コプリック斑）が出現する。コプリック斑は麻疹の診断的価値がある所見だが、届出基準には含まれない。発疹出現後2日目を過ぎる頃までに急速に消失する。
    condition:
      region: 日本
      対象: 小児・成人
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9454
    source: 国立健康危機管理研究機構 感染症情報提供サイト. 麻しん（詳細版）. 2024年8月23日改訂.
    doi: null
    pmid: null
    pmcid: null
    url: https://id-info.jihs.go.jp/infectious-diseases/measles/detail/index.html
    source_license: 日本の公的資料（ページ自体にCC等の明示ライセンス表示は確認できなかった）
    legal_basis: B
    source_class: GOV_JP
    corroboration: null
  uncertainty: 本カードは仮番号VI-034・仮出典SRC-9454で、レポジトリ登録は未実施（2026-12-26作成、MEAS_001 v3のコプリック斑追加に伴う補強）。主張は出典（国立健康危機管理研究機構「麻しん（詳細版）」2024年8月23日改訂）の臨床症状の記載で確認した範囲に限る。出典ページ自体にCC等の明示ライセンス表示はなく、source_license は公的資料としての扱いを記したもので、実表示でのライセンス確認は登録時に必要である。コプリック斑がみられる頻度（割合）は出典に記載がなく、主張に入れていない。
  curriculum:
    kokushi: 医学各論 Ⅻ-1-A-④（麻疹、a）
    core_curriculum: 'PS-03-03-16 (id: JkxnuVc)；TBL-01-00-610 (id: JlvnmZI)'
  publication_info:
    created: '2026-12-26'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
  history:
  - date: '2026-12-26'
    by: muse
    change: 新規作成（MEAS_001 v3のコプリック斑追加に伴う補強、仮番号）
```
