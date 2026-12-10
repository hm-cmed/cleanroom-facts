# フラッシング反応（ALDH2不活性型）に関する補強カード（TX-020、新規1件）

動画 ALC_001（急性アルコール中毒）に「少し飲んで顔が赤くなる体質」の場面を足すための根拠カード。既存の根拠カード TX-001（Mirijello 2023、血中濃度と症状の段階）と TX-002（厚生労働省 e-ヘルスネット「急性アルコール中毒」、周囲の対応）はフラッシング反応の機序・頻度を含まないため、Brooks et al. 2009（PLoS Medicine）を主出典とする1枚を新規作成した。昏睡・呼吸抑制がエタノール自体の血中濃度で決まる点は TX-001 の範囲であり、本カードでは主張していない。

番号の根拠は次のとおり。いずれも作成側の仮番号であり、登録時に振り直される可能性がある。

- カード番号 TX-020：作業コピー（video_studio/data/facts/TX.yaml）の TX は TX-019 までで、TX-020 は未使用の次の番号である。
- 出典番号 SRC-012（既存の再利用、新規番号は使っていない）：Brooks et al. 2009 は DOI（10.1371/journal.pmed.1000050）と PMID（19320537）で出典マスター（cleanroom-facts/data/sources/sources.yaml）と照合したところ、既に SRC-012 として登録済み（食道癌の根拠カード ES-092 の主出典）であったため、新規 SRC 番号（SRC-9001 以降）は割り当てず既存番号を再利用した。
- ライセンスは原典の実際の表示で確かめた。原典 PLoS Medicine の表示は「Creative Commons Public Domain declaration」（CC0）であり、出典マスター SRC-012 の license_note「CC BY」と食い違う。source_class はどちらでも OPEN で変わらない。マスター側の記載の訂正要否は未解決事項として引き継ぐ（一方的に直していない）。
- 主張文の各文は原典全文で確かめた範囲だけを書いた。アルコール依存のリスクが低いことの定量と、無理な飲酒で嘔吐・窒息の危険が上乗せされる点は、本出典では確認できないため主張に含めず、uncertainty に明記した。
- curriculum（kokushi・core_curriculum）は同じ subdomain の TX-001・TX-002 の値をそのまま写した。登録表との照合は登録時に確認すること。
- 独立検証の記録は ALC_ALDH2_supplement_verification.md に分けて残した。

## 1. 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | legal_basis | source_class | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-012 | Brooks PJ, Enoch M-A, Goldman D, Li T-K, Yokoyama A. The alcohol flushing response: an unrecognized risk factor for esophageal cancer from alcohol consumption. PLoS Med. 2009;6(3):e1000050 | 10.1371/journal.pmed.1000050 | 19320537 | CC0（Creative Commons Public Domain declaration、原典の表示。マスター記載は CC BY で食い違いあり） | B | OPEN | TX-020 |

## 2. 事実カード（YAML）

```yaml
- id: TX-020
  domain: TX
  subdomain: 急性アルコール中毒
  assertion:
    plain_statement_ja: お酒のエタノールは、まずアセトアルデヒドに変わり、次に主にALDH2（アルデヒド脱水素酵素2）によって酢酸に分解される。ALDH2の働きが遺伝的に弱い人（不活性型のALDH2*2を持つ人）ではアセトアルデヒドが体内にたまり、飲酒により顔の紅潮・吐き気・動悸が起こる。これがフラッシング反応で、東アジア人（日本人・中国人・韓国人）の約36%にみられる。不快な反応のため、ALDH2*2のホモ型の人は多量の飲酒ができず、ヘテロ型でも飲酒を抑える方向に働くが、ヘテロ型では慣れて飲み続けられるようになることもある。
    condition:
      region: 東アジア
      対象: ALDH2不活性型（ALDH2*2保有者）の飲酒者
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-012
    source: 'Brooks PJ, Enoch M-A, Goldman D, Li T-K, Yokoyama A. The alcohol flushing response: an unrecognized risk factor for esophageal cancer from alcohol consumption. PLoS Med. 2009;6(3):e1000050'
    doi: 10.1371/journal.pmed.1000050
    pmid: '19320537'
    pmcid: PMC2659709
    url: https://doi.org/10.1371/journal.pmed.1000050
    source_license: CC0（Creative Commons Public Domain declaration、原典 PLoS Medicine の表示）
    legal_basis: B
    source_class: OPEN
    corroboration: 同じ出典 SRC-012 は食道癌の根拠カード ES-092 の主出典でもある。本カードは、急性アルコール中毒の根拠カード TX-001・TX-002 が扱っていないフラッシング反応の機序と頻度を担う。
  uncertainty: 全文は原典（PLoS Medicine、PMC2659709）で確認した。約36%は出典が示す東アジア人の概数である。反応が起こる飲酒量の下限（少量で起こることの定量）は出典に明記がないため、主張文では量を特定していない。無理な飲酒で嘔吐や窒息の危険が上乗せされる点と、アルコール依存のリスクが低いことの定量は、本出典では確認できないため主張に含めていない。ライセンスは原典表示が CC0（Public Domain declaration）である一方、出典マスター SRC-012 の license_note は「CC BY」と記載されており食い違う。source_class はどちらでも OPEN で変わらないが、マスター側の記載の訂正要否は登録時に確認すること。
  curriculum:
    kokushi: 医学各論 ⅩⅢ-2-A-①（急性アルコール中毒、a）
    core_curriculum: 'PS-03-05-08 (id: Jkxnubw)；GE-04-01-06 (id: JkxpswA)'
  publication_info:
    created: '2026-12-11'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## 3. 引き継ぎ

- 本カードは動画 ALC_001 にフラッシング反応の場面を足すための根拠として作成した。動画側の根拠カードは TX-001・TX-002・TX-020 の3枚になる。
- 未解決事項1：出典マスター SRC-012 の license_note「CC BY」と原典表示 CC0 の食い違い。カードの source_license には原典表示を書いた。マスター側を直すかどうかは登録側の判断。
- 未解決事項2：出典マスター SRC-012 の pmid・pmcid は null のままである（カード ES-092 には PMID 19320537・PMCID PMC2659709 が入っており、本カードも同じ値を原典で確認して入れた）。マスターへの補完要否は登録時に確認すること。
- 未解決事項3：curriculum は TX-001・TX-002 の値の写しであり、登録表との機械照合は未実施。登録時に確認すること。
- カード番号 TX-020 は作成側の仮番号であり、登録時に振り直される可能性がある。その場合は動画原稿側のカード参照も合わせて直すこと。
