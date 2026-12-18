"""照合が終わったカードを draft から verified_sources に上げる（CLAUDE.md §3、2026-12-18 三原の決定）。

使い方（リポジトリ直下で）:
    python scripts/promote_verified.py            # 一覧だけ作る（書き込まない）
    python scripts/promote_verified.py --apply    # 書き込む

上げる条件（すべて満たすもの）:
1. 識別子（DOI・PMID・PMCID）があり、verify_ids.py の照合（id_check）がある。
   DOI があれば doi_resolved が True、DOI がなければ pmid_matched が True。
2. その領域の reports/03_id_check_<領域>.md で、食い違い・unresolved に挙がっていない。
3. Crossref のライセンス判定が、カードの source_class より厳しくない
   （カードが OPEN なのに Crossref の判定が RESTRICTED、のような差は上げずに一覧に出す）。
4. uncertainty に「要確認」がない。
主張文の数値の照合は、納品時の作り手の独立検証と登録側の受け入れ検査で済んでいる前提とする。
識別子のないカードは上げない（扱いは三原の判断待ち）。
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FACTS = ROOT / "data" / "facts"
REPORTS = ROOT / "reports"
TODAY = dt.date.today().isoformat()
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
STRICT = {"OPEN": 0, "GOV_US": 0, "GOV_JP": 0, "RESTRICTED": 1, "UNKNOWN": 1}


def report_flags(domain: str) -> tuple[set[str], set[str], dict[str, str]]:
    """領域の照合レポートから、食い違い・unresolved のカードと、ライセンス判定差を読む。"""
    path = REPORTS / f"03_id_check_{domain}.md"
    if not path.exists():
        return set(), set(), {}
    text = path.read_text(encoding="utf-8")

    def section(title: str) -> str:
        m = re.search(rf"## \d+\. {title}.*?\n(.*?)(?=\n## |\Z)", text, re.S)
        return m.group(1) if m else ""

    ids = lambda s: set(re.findall(r"\b[A-Z]{2}-\d{3}\b", s))  # noqa: E731
    conflicts = ids(section("食い違い"))
    unresolved = ids(section("unresolved"))
    diffs = {}
    for row in re.findall(r"^\| ([A-Z]{2}-\d{3}) \| (\w+) \| (\w+) \|", section("source_class の判定差"), re.M):
        diffs[row[0]] = row[2]
    return conflicts, unresolved, diffs


def judge(card: dict, conflicts, unresolved, diffs) -> str | None:
    """上げてよければ None、だめなら理由を返す。"""
    p = card["provenance"]
    if not (p.get("doi") or p.get("pmid") or p.get("pmcid")):
        return "識別子なし（三原の判断待ち）"
    idc = p.get("id_check") or {}
    if not idc.get("checked_at"):
        return "API 照合が未実施"
    if p.get("doi"):
        if not idc.get("doi_resolved"):
            return "DOI を API で解決できない"
    elif not idc.get("pmid_matched"):
        return "PMID を API で照合できない"
    cid = card["id"]
    if cid in conflicts:
        return "照合で食い違い"
    if cid in unresolved:
        return "API 失敗（unresolved）"
    api_cls = diffs.get(cid)
    if api_cls and STRICT.get(api_cls, 1) > STRICT.get(p.get("source_class"), 1):
        return f"ライセンス判定差（カード {p.get('source_class')}／Crossref {api_cls}）"
    if "要確認" in (card.get("uncertainty") or ""):
        return "uncertainty に「要確認」"
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("domains", nargs="*")
    args = ap.parse_args()

    promoted: dict[str, list[str]] = collections.defaultdict(list)
    held: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    held_ids: dict[str, list[tuple[str, str]]] = collections.defaultdict(list)
    for f in sorted(FACTS.glob("*.yaml")):
        d = f.stem
        if d.startswith("_") or (args.domains and d not in args.domains):
            continue
        cards = yaml.load(f.read_text(encoding="utf-8"), Loader=LOADER) or []
        conflicts, unresolved, diffs = report_flags(d)
        changed = False
        for c in cards:
            if c["publication_info"]["status"] != "draft":
                continue
            why = judge(c, conflicts, unresolved, diffs)
            if why:
                held[d][why] += 1
                if not why.startswith("識別子なし"):
                    held_ids[d].append((c["id"], why))
                continue
            promoted[d].append(c["id"])
            if args.apply:
                c["publication_info"]["status"] = "verified_sources"
                c.setdefault("history", []).append({
                    "date": TODAY, "by": "claude-code",
                    "change": "status draft → verified_sources（識別子とライセンスを API で照合済み〔verify_ids.py〕、"
                              "主張文の数値は納品時の独立検証と受け入れ検査で確認済み。CLAUDE.md §3、2026-12-18 三原の決定）"})
                changed = True
        if changed:
            f.write_text(yaml.safe_dump(cards, allow_unicode=True, sort_keys=False, width=10_000), encoding="utf-8", newline="\n")

    n_p = sum(len(v) for v in promoted.values())
    reasons = collections.Counter()
    for c in held.values():
        reasons.update(c)
    L = [f"# verified_sources への昇格（{TODAY}）\n",
         "生成：`scripts/promote_verified.py`" + ("（書き込み済み）" if args.apply else "（一覧のみ、未書き込み）") + "。条件は CLAUDE.md §3。\n",
         "## 1. 概要\n",
         f"- 昇格：{n_p} 件（{len(promoted)} 領域）",
         f"- draft のまま：{sum(reasons.values())} 件\n",
         "| draft のままの理由 | 件数 |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in reasons.most_common()]
    L += ["\n## 2. 領域ごと\n", "| 領域 | 昇格 | draft のまま（内訳） |", "|---|---|---|"]
    for d in sorted(set(promoted) | set(held)):
        L.append(f"| {d} | {len(promoted.get(d, []))} | {'、'.join(f'{k} {v}' for k, v in held[d].most_common()) or '—'} |")
    L += ["\n## 3. 識別子はあるが上げなかったカード\n", "| ID | 理由 |", "|---|---|"]
    for d in sorted(held_ids):
        L += [f"| {i} | {w} |" for i, w in held_ids[d]]
    L += ["\n## 4. 昇格したカード\n"]
    L += [f"- {d}：{'、'.join(ids)}" for d, ids in sorted(promoted.items())]
    out = REPORTS / f"03_promotions_{TODAY.replace('-', '')}.md"
    n = 2
    while out.exists():  # 同じ日の既存レポートを上書きしない
        out = REPORTS / f"03_promotions_{TODAY.replace('-', '')}_{n}.md"
        n += 1
    out.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print(f"昇格 {n_p} 件、draft のまま {sum(reasons.values())} 件 → {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
