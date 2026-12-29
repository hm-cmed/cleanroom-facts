# MO1 P3 上肢の筋（肩）：HB-005〜HB-014（登録担当の照合済み版）

- 元の成果物：P3（肩）の作成担当の作成稿「MO1 P3 上肢の筋（肩）事実票ドラフト（HB-005〜HB-014／SRC-9140〜SRC-9143）」（2026-12-11、無修正で受領）。
- 本ファイルは、登録担当（Claude Code）が原典の本文を独立に読み直し、3点で支持される範囲に主張文を絞った版である。Dot の先行照合（P5）は参考として読んだが、判定は登録担当の照合結果による。
- **これは AI による照合であり、人間（専門医）の監修ではない。** 全件 `status: draft`、`verifier: null`。
- 割り当て区間：カード HB-005〜HB-016、出典 SRC-9140〜SRC-9179。使ったのは HB-005〜HB-014 と SRC-9140〜SRC-9145。HB-015・HB-016 は依頼の10筋を超えるため使わず欠番とする。SRC-9146〜SRC-9179 は未使用。

## 1. 出典表

| SRC | 出典 | DOI | PMID | ライセンス表示 | source_class | legal_basis | 使うカード |
|---|---|---|---|---|---|---|---|
| SRC-9140 | Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Philadelphia: Lea & Febiger; 1918. Section IV Myology, 7. The Fascia and Muscles of the Upper Extremity（7a 脊柱と上肢を結ぶ筋、7b 胸壁の前外側と上肢を結ぶ筋、7c 肩の筋と筋膜）。Internet Archive: https://archive.org/details/anatomyofhumanbo1918gray | — | — | パブリックドメイン（米国1918年刊。Internet Archive のメタデータに権利の記載なし） | OPEN | B | HB-005〜HB-014（主出典） |
| SRC-9141 | Muscle Atlas（Upper Extremity の各筋のページ）. Department of Radiology, University of Washington. https://rad.uw.edu/muscle-atlas/ | — | — | 図は © 1997 University of Washington（書面の許可なく複製不可）、サイトは © University of Washington。CC 表示なし | RESTRICTED | B | HB-005〜HB-014（裏づけ） |
| SRC-9142 | Anatomy Tables: Muscles of the Upper Limb. Department of Neurobiology and Developmental Sciences, University of Arkansas for Medical Sciences（Tank PW 編。一部は Gest TR, Schlesinger J. MedCharts Anatomy. ILOC; 1995 に基づく）. https://medicine.uams.edu/neuroscience/education/medical-school-courses/human-structure-module/anatomy-tables/muscle-tables/muscles-of-the-upper-limb/ | — | — | Copyright Department of Neurobiology and Developmental Sciences, UAMS。Unauthorized use is prohibited。CC 表示なし | RESTRICTED | B | HB-005〜HB-014（裏づけ） |
| SRC-9143 | Betts JG, Young KA, Wise JA, et al. Anatomy and Physiology 2e. Section 11.5 Muscles of the Pectoral Girdle and Upper Limbs. Houston (TX): OpenStax, Rice University; 2022. https://openstax.org/books/anatomy-and-physiology-2e/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs | — | — | CC BY-NC-SA 4.0（同書の Preface の表示で確認） | RESTRICTED | B | HB-005、HB-008〜HB-014（裏づけ） |
| SRC-9144 | La Rose J, Madrazo-Ibarra A, Varacallo MA. Anatomy, Rotator Cuff. StatPearls. Treasure Island (FL): StatPearls Publishing; 2026年6月18日更新. NBK441844. https://www.ncbi.nlm.nih.gov/books/NBK441844/ | — | 28722874 | CC BY-NC-ND 4.0 | RESTRICTED | B | HB-010、HB-011、HB-012（裏づけ） |
| SRC-9145 | Lung K, St Lucia K, Lui F. Anatomy, Thorax, Serratus Anterior Muscles. StatPearls. Treasure Island (FL): StatPearls Publishing; 2024年9月10日更新. NBK531457. https://www.ncbi.nlm.nih.gov/books/NBK531457/ | — | 30285352 | CC BY-NC-ND 4.0 | RESTRICTED | B | HB-014（裏づけ） |

- 既存の出典マスターとの照合（2026-12-12、main e6f9b6f）：Gray 1918、UW Muscle Atlas、UAMS Anatomy Tables、StatPearls の NBK441844・NBK531457 の登録はない。OpenStax Anatomy and Physiology 2e は SRC-7404（第26章 26.2）として登録済みだが、章と URL が異なるため、SRC-7404 の書き方（章ごとの登録）に合わせて第11章 11.5 を SRC-9143 として別に登録する。
- SRC-7404 の license_note は「CC BY 4.0」、source_class は OPEN だが、今回の照合では同書の Preface に CC BY-NC-SA 4.0 と表示されていた。SRC-7404 の訂正は本作業の範囲外のため行わず、未解決事項に記録する。MO1 依頼文の「OpenStax は CC BY 4.0、OPEN」という記載も同じ点で食い違う。
- DOI・PMID は API の応答で確認できたものだけを書いた（SRC-9144・SRC-9145 の PMID は NCBI esummary で書名・著者・NBK 番号の一致を確認。DOI はなし）。
- StatPearls（二次資料）は裏づけ（corroboration）にだけ使い、主出典にはしていない。

## 2. カード

```yaml
- id: HB-005
  domain: HB
  subdomain: 肩の筋（三角筋）
  assertion:
    plain_statement_ja: 三角筋（deltoid muscle）は、鎖骨の外側1/3、肩峰、および肩甲棘から起こり、上腕骨の三角筋粗面に停止する。主な作用は肩関節の外転であり、前部線維は肩関節の屈曲に、後部線維は肩関節の伸展に働く。支配神経は腋窩神経（C5・C6）である。
    condition:
      解剖学的基準: 成人の標準的な骨格筋構造（付着範囲や神経分枝には個体差がある）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9140
    source: Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Lea & Febiger; 1918. Section IV Myology, 7c The Muscles and Fasciae of the Shoulder（Deltoideus）
    doi: null
    pmid: null
    pmcid: null
    url: https://archive.org/details/anatomyofhumanbo1918gray
    source_license: パブリックドメイン（米国1918年刊）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9141（UW Muscle Atlas、Deltoid）、SRC-9142（UAMS Muscles of the Upper Limb、deltoid の行）、SRC-9143（OpenStax A&P 2e 11.5、作用のみ）
  uncertainty: 登録担当（Claude Code）が2026-12-12に本文を読んで照合した（AI による照合で、人間の監修ではない）。起始（鎖骨外側1/3・肩峰・肩甲棘）、停止（三角筋粗面）、外転、前部線維の屈曲、後部線維の伸展、腋窩神経 C5・C6 は、(1) SRC-9140 Gray 1918 の 7c 肩の筋（Deltoideus の項。前部線維は腕を前方へ、後部線維は後方へ引くと記載）、(2) SRC-9141 https://rad.uw.edu/muscle-atlas/deltoid の Origin・Insertion・Action・Innervation、(3) SRC-9142 UAMS 表の deltoid の行、の3点で一致した。SRC-9143 は本文で外転・屈曲・伸展を裏づけるが、支配神経の記載はなく、図11.24の表の起始の記載は使っていない。前部線維の内旋・後部線維の外旋は SRC-9141・SRC-9142・SRC-9143 に記載があるが SRC-9140 に記載がないため、主張文に入れていない（監修判断へ）。Gray 1918 の本文は Internet Archive の書誌を確認したうえで、公開の翻刻（anatomie.cosminpopa.ro の 7c、パブリックドメインと表示）で読んだ。印刷頁は確認できなかったため書いていない。カリキュラム：看護師国試R5 の出題基準 PDF（https://www.mhlw.go.jp/content/10803000/000919502.pdf）の本文を登録担当の環境で読めず、項目番号を確認できなかったため kokushi は null とした（作成稿の「大項目4 運動器系」は未確認）。看護コアカリR6 も未照合のため core_curriculum は null。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-12'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null

- id: HB-006
  domain: HB
  subdomain: 肩の筋（大胸筋）
  assertion:
    plain_statement_ja: 大胸筋（pectoralis major muscle）は、鎖骨の内側半分、胸骨、および上位の肋軟骨から起こり、上腕骨の大結節稜（結節間溝の外側唇）に停止する。主な作用は肩関節の内転と内旋であり、鎖骨部は肩関節の屈曲にも働く。支配神経は外側胸筋神経および内側胸筋神経である。
    condition:
      解剖学的基準: 成人の標準的な骨格筋構造（付着範囲や神経分枝には個体差がある）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9140
    source: Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Lea & Febiger; 1918. Section IV Myology, 7b The Muscles Connecting the Upper Extremity to the Anterior and Lateral Thoracic Walls（Pectoralis major、目次で p. 436）
    doi: null
    pmid: null
    pmcid: null
    url: https://archive.org/details/anatomyofhumanbo1918gray
    source_license: パブリックドメイン（米国1918年刊）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9141（UW Muscle Atlas、Pectoralis Major）、SRC-9142（UAMS Muscles of the Upper Limb、pectoralis major の行）
  uncertainty: 登録担当（Claude Code）が2026-12-12に本文を読んで照合した（AI による照合で、人間の監修ではない）。起始（鎖骨内側半分・胸骨・上位の肋軟骨）、停止（大結節稜。SRC-9141 は結節間溝の外側唇と表記し、同じ部位）、内転・内旋、外側・内側胸筋神経（Gray 1918 は旧称の anterior thoracic nerves）は、(1) SRC-9140 Gray 1918 の 7b（Pectoralis major の項）、(2) SRC-9141 https://rad.uw.edu/muscle-atlas/pectoralis-major 、(3) SRC-9142 UAMS 表の pectoralis major の行、の3点で一致した。屈曲は、SRC-9141 が鎖骨部の作用に限り（胸肋部は伸展と記載）、SRC-9140 は筋全体で腕を前方へ引くとし、SRC-9142 は屈曲と記載する。3点が共通して支持する範囲として「鎖骨部は屈曲にも働く」とし、作成稿の「主な作用は内転、内旋、および屈曲」から絞った。肋軟骨の番号（SRC-9140 真肋、SRC-9141 上位6、SRC-9142 第2〜6）、腹部からの起始、胸肋部の伸展、髄節（SRC-9140 は番号なし、SRC-9141 は部ごとに C5・C6 と C7〜T1、SRC-9142 は C5〜T1）は資料で異なるため書いていない。SRC-9143 は停止・作用の本文記載が乏しいため点に数えていない。Gray 1918 は公開の翻刻（anatomie.cosminpopa.ro の 7b）で読み、目次の頁は Internet Archive の OCR で確認した。カリキュラム：看護師国試R5 の出題基準 PDF の本文を読めず項目番号を確認できなかったため kokushi は null。core_curriculum も未照合のため null。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-12'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null

- id: HB-007
  domain: HB
  subdomain: 肩の筋（広背筋）
  assertion:
    plain_statement_ja: 広背筋（latissimus dorsi muscle）は、下位6胸椎（第7〜12胸椎）の棘突起、腸骨稜、および下位3〜4肋骨から起こり、上腕骨の結節間溝底に停止する。主な作用は肩関節の伸展および内旋である。支配神経は胸背神経である。
    condition:
      解剖学的基準: 成人の標準的な骨格筋構造（付着範囲や神経分枝には個体差がある）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9140
    source: Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Lea & Febiger; 1918. Section IV Myology, 7a The Muscles Connecting the Upper Extremity to the Vertebral Column（Latissimus dorsi、目次で p. 432）
    doi: null
    pmid: null
    pmcid: null
    url: https://archive.org/details/anatomyofhumanbo1918gray
    source_license: パブリックドメイン（米国1918年刊）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9141（UW Muscle Atlas、Latissimus Dorsi）、SRC-9142（UAMS Muscles of the Upper Limb、latissimus dorsi の行）
  uncertainty: 登録担当（Claude Code）が2026-12-12に本文を読んで照合した（AI による照合で、人間の監修ではない）。起始（下位6胸椎の棘突起・腸骨稜・下位3〜4肋骨。SRC-9142 は T7 から仙骨までの棘突起と記載し、下位6胸椎を含む）、停止（結節間溝底）、伸展（SRC-9140 は上腕を後方へ引くと記載）、内旋、胸背神経は、(1) SRC-9140 Gray 1918 の 7a（Latissimus dorsi の項）、(2) SRC-9141 https://rad.uw.edu/muscle-atlas/latissimus-dorsi 、(3) SRC-9142 UAMS 表の latissimus dorsi の行、の3点で一致した。肩関節の内転は SRC-9141 に記載があり、SRC-9140 は上腕を引き下げると記載するが、SRC-9142 には記載がないため主張文に入れていない（監修判断へ。主張文は内転を否定しない）。胸腰筋膜・腰仙部の棘突起・肩甲骨下角からの起始、髄節（SRC-9140・SRC-9141 は C6〜C8、SRC-9142 は C7・C8）は資料で異なるため書いていない。SRC-9143 は停止・作用の本文記載が乏しいため点に数えていない。カリキュラム：看護師国試R5 の出題基準 PDF の本文を読めず項目番号を確認できなかったため kokushi は null。core_curriculum も未照合のため null。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-12'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null

- id: HB-008
  domain: HB
  subdomain: 肩の筋（大円筋）
  assertion:
    plain_statement_ja: 大円筋（teres major muscle）は、肩甲骨下角の後面（背面）から起こり、上腕骨の小結節稜（結節間溝の内側唇）に停止する。主な作用は肩関節の内転および内旋である。支配神経は下肩甲下神経である。
    condition:
      解剖学的基準: 成人の標準的な骨格筋構造（付着範囲や神経分枝には個体差がある）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9140
    source: Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Lea & Febiger; 1918. Section IV Myology, 7c The Muscles and Fasciae of the Shoulder（Teres major）
    doi: null
    pmid: null
    pmcid: null
    url: https://archive.org/details/anatomyofhumanbo1918gray
    source_license: パブリックドメイン（米国1918年刊）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9141（UW Muscle Atlas、Teres Major）、SRC-9142（UAMS Muscles of the Upper Limb、teres major の行）、SRC-9143（OpenStax A&P 2e 11.5、作用のみ）
  uncertainty: 登録担当（Claude Code）が2026-12-12に本文を読んで照合した（AI による照合で、人間の監修ではない）。起始（肩甲骨下角の背面）、停止（小結節稜。SRC-9141 は結節間溝の内側唇と表記）、内転（SRC-9140 は挙げた上腕を下方へ引くと記載）・内旋、下肩甲下神経（Gray 1918 は lowest subscapular nerve）は、(1) SRC-9140 Gray 1918 の 7c（Teres major の項）、(2) SRC-9141 https://rad.uw.edu/muscle-atlas/teres-major 、(3) SRC-9142 UAMS 表の teres major の行、の3点で一致した。SRC-9143 の本文も内転・内旋を挙げる。伸展（伸展の補助）は SRC-9140・SRC-9142・SRC-9143 に記載があるが SRC-9141 に記載がないため書いていない（監修判断へ）。髄節は SRC-9140・SRC-9142 が C5・C6、SRC-9141 が C6・C7 で異なるため書いていない。カリキュラム：看護師国試R5 の出題基準 PDF の本文を読めず項目番号を確認できなかったため kokushi は null。core_curriculum も未照合のため null。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-12'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null

- id: HB-009
  domain: HB
  subdomain: 肩の筋（棘上筋）
  assertion:
    plain_statement_ja: 棘上筋（supraspinatus muscle）は、肩甲骨の棘上窩から起こり、上腕骨の大結節の上部の面に停止する。主な作用は肩関節の外転である。回旋筋腱板を構成する筋の一つである。支配神経は肩甲上神経である。
    condition:
      解剖学的基準: 成人の標準的な骨格筋構造（付着範囲や神経分枝には個体差がある）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9140
    source: Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Lea & Febiger; 1918. Section IV Myology, 7c The Muscles and Fasciae of the Shoulder（Supraspinatus）
    doi: null
    pmid: null
    pmcid: null
    url: https://archive.org/details/anatomyofhumanbo1918gray
    source_license: パブリックドメイン（米国1918年刊）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9141（UW Muscle Atlas、Supraspinatus）、SRC-9142（UAMS Muscles of the Upper Limb、supraspinatus の行）、SRC-9143（OpenStax A&P 2e 11.5、外転と回旋筋腱板）、SRC-9144（StatPearls Rotator Cuff、回旋筋腱板）
  uncertainty: 登録担当（Claude Code）が2026-12-12に本文を読んで照合した（AI による照合で、人間の監修ではない）。起始（棘上窩）、停止（大結節の最も上の面）、外転（SRC-9140 は三角筋とともに腕を挙げると記載）、肩甲上神経は、(1) SRC-9140 Gray 1918 の 7c（Supraspinatus の項）、(2) SRC-9141 https://rad.uw.edu/muscle-atlas/supraspinatus 、(3) SRC-9142 UAMS 表の supraspinatus の行、の3点で一致した。回旋筋腱板を構成することは SRC-9142（表の注）、SRC-9143（本文）、SRC-9144（NBK441844 の Structure and Function）の3点で一致した（SRC-9141 は他の回旋筋腱板の筋と協働すると書く）。作成稿の「肩関節の安定化にも関与する」は、SRC-9140（上腕骨頭を関節窩に固定すると記載）と SRC-9144 には記載があるが、SRC-9141・SRC-9142・SRC-9143 には棘上筋の安定化の明記がなく3点に届かないため主張文から外した（保留）。「外転を開始する」は SRC-9141・SRC-9142 のみで書いていない。髄節は SRC-9140・SRC-9142 が C5・C6、SRC-9141 が C4〜C6 で異なるため書いていない。付着部（フットプリント）の詳しい範囲は本カードの対象外で、作成稿の「最上面／上部小面」は「上部の面」と書き、面の排他的な割り付けを示さない。SRC-9144 は二次資料（StatPearls）で、裏づけにだけ使った。カリキュラム：看護師国試R5 の出題基準 PDF の本文を読めず項目番号を確認できなかったため kokushi は null。core_curriculum も未照合のため null。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-12'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null

- id: HB-010
  domain: HB
  subdomain: 肩の筋（棘下筋）
  assertion:
    plain_statement_ja: 棘下筋（infraspinatus muscle）は、肩甲骨の棘下窩から起こり、上腕骨の大結節の中部の面に停止する。主な作用は肩関節の外旋であり、回旋筋腱板を構成する筋の一つとして肩関節の安定化にも関与する。支配神経は肩甲上神経である。
    condition:
      解剖学的基準: 成人の標準的な骨格筋構造（付着範囲や神経分枝には個体差がある）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9140
    source: Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Lea & Febiger; 1918. Section IV Myology, 7c The Muscles and Fasciae of the Shoulder（Infraspinatus）
    doi: null
    pmid: null
    pmcid: null
    url: https://archive.org/details/anatomyofhumanbo1918gray
    source_license: パブリックドメイン（米国1918年刊）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9141（UW Muscle Atlas、Infraspinatus）、SRC-9142（UAMS Muscles of the Upper Limb、infraspinatus の行）、SRC-9143（OpenStax A&P 2e 11.5、外旋と回旋筋腱板）、SRC-9144（StatPearls Rotator Cuff、回旋筋腱板と安定化）
  uncertainty: 登録担当（Claude Code）が2026-12-12に本文を読んで照合した（AI による照合で、人間の監修ではない）。起始（棘下窩）、停止（大結節の中部の面）、外旋、肩甲上神経は、(1) SRC-9140 Gray 1918 の 7c（Infraspinatus の項）、(2) SRC-9141 https://rad.uw.edu/muscle-atlas/infraspinatus 、(3) SRC-9142 UAMS 表の infraspinatus の行、の3点で一致した（SRC-9143 の本文も外旋）。回旋筋腱板を構成することは SRC-9142（表の注）、SRC-9143（本文）、SRC-9144（NBK441844）の3点で一致した（SRC-9141 のページに回旋筋腱板の語はない）。肩関節の安定化は SRC-9140（4筋が肩関節を保護し、棘下筋は後方から支えると記載）、SRC-9141（上腕骨頭を関節窩に保つと記載）、SRC-9144（回旋筋腱板が肩甲上腕関節を安定させると記載）の3点で一致した。SRC-9144 は二次資料（StatPearls）で、裏づけにだけ使った。髄節は SRC-9142 の行に記載がないため書いていない（SRC-9140・SRC-9141 は C5・C6）。棘下窩の内側2/3・棘下筋膜からの起始、上腕を後方へ引く補助は SRC-9140 のみで書いていない。カリキュラム：看護師国試R5 の出題基準 PDF の本文を読めず項目番号を確認できなかったため kokushi は null。core_curriculum も未照合のため null。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-12'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null

- id: HB-011
  domain: HB
  subdomain: 肩の筋（小円筋）
  assertion:
    plain_statement_ja: 小円筋（teres minor muscle）は、肩甲骨の外側縁の上部から起こり、上腕骨の大結節の下部の面に停止する。主な作用は肩関節の外旋であり、回旋筋腱板を構成する筋の一つとして肩関節の安定化にも関与する。支配神経は腋窩神経である。
    condition:
      解剖学的基準: 成人の標準的な骨格筋構造（付着範囲や神経分枝には個体差がある）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9140
    source: Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Lea & Febiger; 1918. Section IV Myology, 7c The Muscles and Fasciae of the Shoulder（Teres minor）
    doi: null
    pmid: null
    pmcid: null
    url: https://archive.org/details/anatomyofhumanbo1918gray
    source_license: パブリックドメイン（米国1918年刊）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9141（UW Muscle Atlas、Teres Minor）、SRC-9142（UAMS Muscles of the Upper Limb、teres minor の行）、SRC-9143（OpenStax A&P 2e 11.5、外旋と回旋筋腱板）、SRC-9144（StatPearls Rotator Cuff、回旋筋腱板と安定化）
  uncertainty: 登録担当（Claude Code）が2026-12-12に本文を読んで照合した（AI による照合で、人間の監修ではない）。起始（肩甲骨外側縁の上部。SRC-9140・SRC-9142 は上2/3、SRC-9141 は上部とだけ記載）、停止（大結節の最も下の面。SRC-9140 はその下方の上腕骨にも付くと記載）、外旋、腋窩神経は、(1) SRC-9140 Gray 1918 の 7c（Teres minor の項）、(2) SRC-9141 https://rad.uw.edu/muscle-atlas/teres-minor 、(3) SRC-9142 UAMS 表の teres minor の行、の3点で一致した（SRC-9143 の本文も外旋）。回旋筋腱板を構成することは SRC-9142・SRC-9143・SRC-9144 の3点、肩関節の安定化は SRC-9140（4筋による肩関節の保護）、SRC-9141（上腕骨頭を関節窩に保つ）、SRC-9142（外転・屈曲のとき上腕骨頭を関節窩に固定すると注記）、SRC-9144 で一致した。SRC-9144 は二次資料（StatPearls）で、裏づけにだけ使った。伸展・後方へ引く補助（SRC-9140・SRC-9143 のみ）、髄節（SRC-9140 は C5、SRC-9141・SRC-9142 は C5・C6）は資料で異なるため書いていない。カリキュラム：看護師国試R5 の出題基準 PDF の本文を読めず項目番号を確認できなかったため kokushi は null。core_curriculum も未照合のため null。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-12'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null

- id: HB-012
  domain: HB
  subdomain: 肩の筋（肩甲下筋）
  assertion:
    plain_statement_ja: 肩甲下筋（subscapularis muscle）は、肩甲骨の肩甲下窩から起こり、上腕骨の小結節に停止する。主な作用は肩関節の内旋であり、回旋筋腱板を構成する筋の一つとして肩関節の安定化にも関与する。支配神経は上肩甲下神経および下肩甲下神経である。
    condition:
      解剖学的基準: 成人の標準的な骨格筋構造（付着範囲や神経分枝には個体差がある）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9140
    source: Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Lea & Febiger; 1918. Section IV Myology, 7c The Muscles and Fasciae of the Shoulder（Subscapularis）
    doi: null
    pmid: null
    pmcid: null
    url: https://archive.org/details/anatomyofhumanbo1918gray
    source_license: パブリックドメイン（米国1918年刊）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9141（UW Muscle Atlas、Subscapularis）、SRC-9142（UAMS Muscles of the Upper Limb、subscapularis の行）、SRC-9143（OpenStax A&P 2e 11.5、内旋と回旋筋腱板）、SRC-9144（StatPearls Rotator Cuff、回旋筋腱板と安定化）
  uncertainty: 登録担当（Claude Code）が2026-12-12に本文を読んで照合した（AI による照合で、人間の監修ではない）。起始（肩甲下窩）、停止（小結節）、内旋、上・下肩甲下神経は、(1) SRC-9140 Gray 1918 の 7c（Subscapularis の項）、(2) SRC-9141 https://rad.uw.edu/muscle-atlas/subscapularis 、(3) SRC-9142 UAMS 表の subscapularis の行、の3点で一致した（SRC-9143 の本文も内旋）。回旋筋腱板を構成することは SRC-9142・SRC-9143・SRC-9144 の3点、肩関節の安定化は SRC-9140（4筋による肩関節の保護。肩甲下筋は前方）、SRC-9141（上腕骨頭を関節窩に保つ）、SRC-9144 の3点で一致した（SRC-9142 の行は回旋筋腱板の一員とするだけで安定化の明記はない）。SRC-9144 は二次資料（StatPearls）で、裏づけにだけ使った。補助的な作用（SRC-9141 の内転、SRC-9142 の伸展の補助、SRC-9140 の挙上時に前下方へ引く作用）、起始・停止の細部（内側2/3、関節包前面）、髄節（SRC-9140・SRC-9142 は C5・C6、SRC-9141 は C5〜C7）は資料で異なるため書いていない。カリキュラム：看護師国試R5 の出題基準 PDF の本文を読めず項目番号を確認できなかったため kokushi は null。core_curriculum も未照合のため null。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-12'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null

- id: HB-013
  domain: HB
  subdomain: 肩の筋（僧帽筋）
  assertion:
    plain_statement_ja: 僧帽筋（trapezius muscle）は、後頭骨の外後頭隆起および上項線の内側1/3、項靱帯、ならびに第7頸椎から第12胸椎（C7〜T12）の棘突起から起こり、鎖骨の外側1/3、肩峰、および肩甲棘に停止する。主な作用は肩甲骨（肩甲帯）の挙上、内転（後退）、下制、および上方回旋であり、上部線維は挙上、下部線維は下制に働く。支配神経は副神経（第11脳神経）であり、第3・第4頸神経（C3・C4）の枝も分布する。
    condition:
      解剖学的基準: 成人の標準的な骨格筋構造（付着範囲や神経分枝には個体差がある）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9140
    source: Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Lea & Febiger; 1918. Section IV Myology, 7a The Muscles Connecting the Upper Extremity to the Vertebral Column（Trapezius、目次で p. 432）
    doi: null
    pmid: null
    pmcid: null
    url: https://archive.org/details/anatomyofhumanbo1918gray
    source_license: パブリックドメイン（米国1918年刊）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9141（UW Muscle Atlas、Trapezius）、SRC-9142（UAMS Muscles of the Upper Limb、trapezius の行）、SRC-9143（OpenStax A&P 2e 11.5 表11.8、停止と挙上・内転・下制のみ）
  uncertainty: 登録担当（Claude Code）が2026-12-12に本文を読んで照合した（AI による照合で、人間の監修ではない）。起始（外後頭隆起・上項線内側1/3・項靱帯・C7〜T12 の棘突起。SRC-9140 は第7頸椎とすべての胸椎の棘突起と記載）、停止（鎖骨外側1/3・肩峰・肩甲棘）、挙上（上部線維）・内転（後退）・下制（下部線維）・上方回旋（SRC-9140 は肩峰を挙げる向きの回旋と記載）、副神経と C3・C4 の枝は、(1) SRC-9140 Gray 1918 の 7a（Trapezius の項）、(2) SRC-9141 https://rad.uw.edu/muscle-atlas/trapezius 、(3) SRC-9142 UAMS 表の trapezius の行、の3点で一致した。支配神経の文は、作成稿の「副神経および C3・C4 の枝」が両者を同列の運動支配と読めるため、「支配神経は副神経であり、C3・C4 の枝も分布する」と書き分けた。SRC-9141・SRC-9142 は副神経を運動、C3・C4 を感覚（痛覚・固有感覚）とするが、SRC-9140 は区別していないため、機能の分担は主張文に書いていない。上方回旋を担う線維（SRC-9140 は中部・下部、SRC-9141 は上部・下部）、頭頸部の伸展（SRC-9140・SRC-9143 のみ）は書いていない。SRC-9143 表11.8 は回旋を下方と記載し、他の3点と食い違うため回旋の根拠に使っていない。Gray 1918 は公開の翻刻（anatomie.cosminpopa.ro の 7a）で読み、目次の頁は Internet Archive の OCR で確認した。カリキュラム：看護師国試R5 の出題基準 PDF の本文を読めず項目番号を確認できなかったため kokushi は null。core_curriculum も未照合のため null。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-12'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null

- id: HB-014
  domain: HB
  subdomain: 肩の筋（前鋸筋）
  assertion:
    plain_statement_ja: 前鋸筋（serratus anterior muscle）は、第1肋骨から第8または第9肋骨にかけて起こり、肩甲骨内側縁（椎骨縁）の前面（肋骨面）に停止する。主な作用は肩甲骨（肩甲帯）の前方突出（外転）と上方回旋であり、肩甲骨を胸壁に保持する。支配神経は長胸神経（C5・C6・C7）である。
    condition:
      解剖学的基準: 成人の標準的な骨格筋構造（付着範囲や神経分枝には個体差がある）
    differential: null
    common_misconception: null
  provenance:
    source_ref: SRC-9140
    source: Gray H (Lewis WH, ed.). Anatomy of the Human Body. 20th ed. Lea & Febiger; 1918. Section IV Myology, 7b The Muscles Connecting the Upper Extremity to the Anterior and Lateral Thoracic Walls（Serratus anterior）
    doi: null
    pmid: null
    pmcid: null
    url: https://archive.org/details/anatomyofhumanbo1918gray
    source_license: パブリックドメイン（米国1918年刊）
    legal_basis: B
    source_class: OPEN
    corroboration: SRC-9141（UW Muscle Atlas、Serratus Anterior）、SRC-9142（UAMS Muscles of the Upper Limb、serratus anterior の行）、SRC-9143（OpenStax A&P 2e 11.5 表11.8、起始・停止の面・前方突出）、SRC-9145（StatPearls Serratus Anterior、上方回旋・胸壁への保持・神経）
  uncertainty: 登録担当（Claude Code）が2026-12-12に本文を読んで照合した（AI による照合で、人間の監修ではない）。項目ごとの3点は次のとおり。起始（上位8または9肋骨）：SRC-9140 Gray 1918 の 7b（Serratus anterior の項）、SRC-9141 https://rad.uw.edu/muscle-atlas/serratus-anterior 、SRC-9142 UAMS 表の serratus anterior の行、SRC-9143 表11.8。停止の面（内側縁の前面・肋骨面）：SRC-9140（腹側面）、SRC-9142（肋骨面）、SRC-9143（前面）。SRC-9141 は内側縁とだけ記載。前方突出：SRC-9140・SRC-9141・SRC-9142・SRC-9143。上方回旋：SRC-9140（下部線維が僧帽筋を助け肩峰を挙げる向きに回旋）、SRC-9142（下部線維が上方回旋）、SRC-9145（NBK531457）。SRC-9141 は回旋の向きを書かず、SRC-9143 には記載がないため、この2点は上方回旋の根拠にしていない。胸壁への保持：SRC-9141（内側縁を安定させる）、SRC-9142（麻痺で内側縁が胸壁から離れ翼状肩甲になるとの注記）、SRC-9145（菱形筋とともに肩甲骨を胸郭に押し付け、障害で翼状肩甲になる）。SRC-9140 には胸壁への保持の明記がない。長胸神経 C5〜C7：SRC-9140・SRC-9141・SRC-9142（SRC-9145 も同じ。上部に C4〜C6 からの別枝がありうるとの注記あり）。SRC-9145 は二次資料（StatPearls）で、裏づけにだけ使った。作成稿の「固定・安定化」は「胸壁に保持する」に言い換えた。SRC-9143 は肋骨の挙上（吸気の補助）を挙げるが、SRC-9140 は重要な吸気筋ではないと記載するため書いていない。カリキュラム：看護師国試R5 の出題基準 PDF の本文を読めず項目番号を確認できなかったため kokushi は null。core_curriculum も未照合のため null。
  curriculum:
    kokushi: null
    core_curriculum: null
  publication_info:
    created: '2026-12-12'
    verifier: null
    verified_at: null
    status: draft
    superseded_by: null
```

## 3. 作らなかった筋と理由

| 筋・番号 | 状態 | 理由 |
|---|---|---|
| 依頼の肩の10筋 | 全件作成 | 10筋とも、起始・停止・主な作用・支配神経の範囲を3点で支持される内容に絞って作成した |
| HB-015、HB-016 | 欠番 | 割り当て区間の残り。依頼の10筋を超える筋は作らないため使わない |

## 4. 資料どうしで食い違った点（監修判断用。主張文には入れていない）

| カード | 筋 | 項目 | 各資料の記載（要約） | 扱い |
|---|---|---|---|---|
| HB-005 | 三角筋 | 前部の内旋・後部の外旋 | SRC-9141・9142・9143 にあり、SRC-9140 になし | 保留 |
| HB-006 | 大胸筋 | 屈曲 | SRC-9141 は鎖骨部のみ（胸肋部は伸展）、SRC-9140 は筋全体で前方へ、SRC-9142 は屈曲 | 鎖骨部の屈曲として記載 |
| HB-006 | 大胸筋 | 肋軟骨の番号・髄節 | 資料ごとに異なる | 書かない |
| HB-007 | 広背筋 | 内転 | SRC-9141 にあり、SRC-9140 は引き下げ、SRC-9142 になし | 保留（監修判断） |
| HB-007 | 広背筋 | 髄節 | C6〜C8（SRC-9140・9141）、C7・C8（SRC-9142） | 書かない |
| HB-008 | 大円筋 | 伸展 | SRC-9140・9142・9143 にあり、SRC-9141 になし | 保留 |
| HB-008 | 大円筋 | 髄節 | C5・C6（SRC-9140・9142）、C6・C7（SRC-9141） | 書かない |
| HB-009 | 棘上筋 | 肩関節の安定化 | SRC-9140・9144 にあり、SRC-9141・9142・9143 に明記なし | 保留（作成稿から削除） |
| HB-009 | 棘上筋 | 外転の開始・髄節 | 開始は SRC-9141・9142 のみ。髄節 C5・C6 と C4〜C6 | 書かない |
| HB-010 | 棘下筋 | 髄節 | SRC-9142 に記載なし | 書かない |
| HB-011 | 小円筋 | 伸展・髄節 | 伸展は SRC-9140・9143 のみ。髄節 C5 と C5・C6 | 書かない |
| HB-012 | 肩甲下筋 | 補助作用・髄節 | 内転（SRC-9141）、伸展補助（SRC-9142）。髄節 C5・C6 と C5〜C7 | 書かない |
| HB-013 | 僧帽筋 | 神経の機能分担 | SRC-9141・9142 は副神経＝運動、C3・C4＝感覚。SRC-9140 は区別なし | 神経名のみ書き分け |
| HB-013 | 僧帽筋 | 上方回旋の担当線維・回旋の向き | SRC-9140 中部・下部、SRC-9141 上部・下部。SRC-9143 表11.8 は下方回旋と記載 | 書かない |
| HB-014 | 前鋸筋 | 吸気の補助 | SRC-9143 にあり、SRC-9140 は否定的 | 書かない |

## 5. 未解決事項

1. 看護師国試R5 の出題基準の項目（全10件の kokushi）：作成稿は「大項目4 運動器系」としたが、登録担当の環境では PDF 本文を読めず確認できなかったため null にした。人間または PDF を読める環境での照合が必要。
2. SRC-7404（OpenStax A&P 2e 第26章）の license_note「CC BY 4.0」・source_class OPEN は、同書の Preface の表示（CC BY-NC-SA 4.0）と食い違う。MO1 依頼文の記載も同じ。訂正は人間の判断を待つ（本作業では変更していない）。
3. Gray 1918 の印刷頁は、目次で確認できた3筋（僧帽筋・広背筋 p. 432、大胸筋 p. 436）だけ書いた。他の筋の頁は未確認。
4. 監修判断が必要な保留作用：広背筋の内転、三角筋の前部内旋・後部外旋、大円筋の伸展、棘上筋の安定化（§4）。
5. 監修ページ（review/github/）の再生成は、make_github_review.py が要求する Python のバージョンが登録担当の環境と合わない場合は行わない。

## 6. 検証の記録（作成と検証を分ける）

- 作成：P3（肩）の作成担当（2026-12-11）。作成稿の自己点検は独立検証ではない。
- 参考：Dot の先行照合（P5）を読んだ。判定の根拠にはしていない。
- 登録担当の照合（Claude Code、2026-12-12、AI による照合で人間の監修ではない）：Gray 1918（Internet Archive の書誌、公開の翻刻 7a・7b・7c、OCR の目次）、UW Muscle Atlas の10ページ、UAMS の上肢の筋の表と Anatomy Tables の権利表示のページ、OpenStax A&P 2e の Preface と 11.5、StatPearls NBK441844・NBK531457（/sites/books/ の形式で本文を読めた。/books/ の形式は reCAPTCHA で止まり、回避はしていない）、NCBI esummary（PMID 28722874・30285352）を読んだ。
- 作成稿からの主な変更：HB-006 の屈曲を鎖骨部に限定、HB-009 の安定化を削除し停止の面の表現を緩和、HB-010・HB-011 の停止の面の表現を整理、HB-013 の支配神経の文を書き分け、HB-014 の起始の表現と「固定・安定化」を「胸壁に保持する」に変更、全件の kokushi を null に変更、Gray の頁番号を確認できた分だけに変更、SRC-9141 の著者名（作成稿の Richardson ML）はページで確認できなかったため削除、出典 SRC-9144・SRC-9145 を追加。
- 原典の文・表・図は写していない。主張文と uncertainty は日本語の自作文で、英語は解剖学用語と資料内の項目名に限った。
