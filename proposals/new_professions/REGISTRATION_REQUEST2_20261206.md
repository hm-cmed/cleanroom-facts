# 区分登録の依頼（第2次：柔道整復・あん摩マッサージ指圧・鍼灸・視能訓練）

cleanroom-facts の data/domains.yaml に、次の38区分の登録をお願いします。設計の根拠は DIVISION_PROPOSAL2.md と職種別の調査（research2_*.md）にあります。

## 登録する区分

```
- {prefix: JU, name: "総論・理念", field: 柔道整復}
- {prefix: JM, name: "運動器の基礎医学", field: 柔道整復}
- {prefix: JD, name: "損傷の評価と診察", field: 柔道整復}
- {prefix: JF, name: "骨折", field: 柔道整復}
- {prefix: JL, name: "脱臼", field: 柔道整復}
- {prefix: JS, name: "軟部組織損傷", field: 柔道整復}
- {prefix: JB, name: "固定と包帯法", field: 柔道整復}
- {prefix: JH, name: "後療法と外傷予防", field: 柔道整復}
- {prefix: JG, name: "判別のための臨床医学", field: 柔道整復}
- {prefix: JK, name: "関係法規・制度と施術所運営", field: 柔道整復}
- {prefix: AZ, name: "総論・治効の基礎", field: あん摩マッサージ指圧}
- {prefix: AA, name: "あん摩の手技", field: あん摩マッサージ指圧}
- {prefix: MG, name: "マッサージ", field: あん摩マッサージ指圧}
- {prefix: SU, name: "指圧", field: あん摩マッサージ指圧}
- {prefix: RL, name: "関連手技療法", field: あん摩マッサージ指圧}
- {prefix: AC, name: "臨床I（頻度の高い症候）", field: あん摩マッサージ指圧}
- {prefix: AE, name: "臨床II（症候の展開・スポーツ）", field: あん摩マッサージ指圧}
- {prefix: SC, name: "社会・健康増進", field: あん摩マッサージ指圧}
- {prefix: HO, name: "法規・制度・実務", field: あん摩マッサージ指圧}
- {prefix: AK, name: "鍼灸総論・基礎", field: 鍼灸}
- {prefix: TU, name: "経穴各論", field: 鍼灸}
- {prefix: HA, name: "はり理論", field: 鍼灸}
- {prefix: KY, name: "きゅう理論", field: 鍼灸}
- {prefix: EL, name: "東洋医学臨床論（鍼灸）", field: 鍼灸}
- {prefix: SF, name: "安全管理と適応・禁忌", field: 鍼灸}
- {prefix: LG, name: "法規・制度・倫理", field: 鍼灸}
- {prefix: TY, name: "東洋医学概論", field: あはき共通}
- {prefix: KK, name: "経絡経穴概論", field: あはき共通}
- {prefix: SI, name: "四診と弁証", field: あはき共通}
- {prefix: KB, name: "専門基礎の不足分", field: あはき共通}
- {prefix: VO, name: "視能矯正の基礎・総論", field: 視能訓練}
- {prefix: VF, name: "視機能の基礎", field: 視能訓練}
- {prefix: VN, name: "視機能検査", field: 視能訓練}
- {prefix: VB, name: "両眼視・眼位・眼球運動の検査", field: 視能訓練}
- {prefix: VG, name: "眼科検査", field: 視能訓練}
- {prefix: VW, name: "斜視・弱視の評価", field: 視能訓練}
- {prefix: VT, name: "視能訓練・視能矯正", field: 視能訓練}
- {prefix: LW, name: "ロービジョンケアと地域連携", field: 視能訓練}
```

## 照合済みの事項

- 全38接頭辞は、既存143区分と重複せず、転置ペア（読み違えの元になる組み合わせ）も既存・新規同士ともゼロであることを機械的に確認した。
- ON・NO は YAML 1.1 系パーサで真理値に化けるため使用していない。なお既存の ON（神経・高次脳機能障害の作業療法）は無引用のため実際に真理値化するので、あわせて "ON" への引用符付与をご検討ください（第1陣分割案でも申し送り済みの件）。

## あわせて判断をお願いしたい事項

1. **curriculum 欄の運用（4職種共通）**: 公式モデル・コア・カリキュラムが存在しないため、core_curriculum は null とし、kokushi に「（職種名）国家試験出題基準（版）」を基準名つきで書く運用でよいか。看護・PT・OT の登録時に CLAUDE.md へ追加された約束（core_curriculum はその職種のコアカリ）の拡張として整理したい。
2. **視能訓練の対応づけの正**: 出題基準は現行が平成31年版、令和9年版が2027年2月の第57回から適用。カードの対応づけは令和9年版を正とする案でよいか。
3. **あはき共通という field の新設可否**: あん摩・鍼灸の共通科目（東洋医学概論・経絡経穴概論・四診と弁証・専門基礎の不足分）の置き場として新設する案。RB・RM（PT/OT共通）の前例に倣った。
4. **field 名**: 柔道整復／あん摩マッサージ指圧／鍼灸／あはき共通／視能訓練、でよいか。
