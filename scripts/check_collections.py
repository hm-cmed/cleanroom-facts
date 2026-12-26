"""カードの一覧（data/collections/*.yaml）を検査し、読める形の一覧（同名の .md）を作る。

使い方（リポジトリ直下で）:
    python scripts/check_collections.py

- 一覧にある ID が data/facts/ に実在し、廃止（retired）でなく、一覧の中で重複していないことを確かめる。
- カードの内容は書き換えない。.md は自動で作るので手で編集しない。
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
STATUS = {"draft": "下書き", "verified_sources": "出典照合済み・監修待ち", "verified_expert": "監修済み"}


def main() -> int:
    errors = 0
    cache: dict[str, dict] = {}
    for path in sorted((ROOT / "data" / "collections").glob("*.yaml")):
        col = yaml.load(path.read_text(encoding="utf-8"), Loader=LOADER)
        seen: set[str] = set()
        lines = [f"# {col['title']}（カードの一覧）\n", f"`scripts/check_collections.py` が `{path.name}` から作成。手で編集しない。\n", f"入れる基準：{col['rule']}\n"]
        for g in col["groups"]:
            lines += [f"## {g['name']}\n"] + ([f"注意：{g['note']}\n"] if g.get("note") else []) + ["| ID | 内容 | 状態 |", "|---|---|---|"]
            for cid in g["cards"]:
                dom = cid.split("-")[0]
                if dom not in cache:
                    f = ROOT / "data" / "facts" / f"{dom}.yaml"
                    cache[dom] = {c["id"]: c for c in yaml.load(f.read_text(encoding="utf-8"), Loader=LOADER)} if f.exists() else {}
                card = cache[dom].get(cid)
                why = "実在しない" if card is None else "廃止されている" if card["publication_info"]["status"] == "retired" else "重複している" if cid in seen else None
                if why:
                    errors += 1
                    print(f"エラー：{path.name} の {cid} が{why}")
                    continue
                seen.add(cid)
                lines.append(f"| {cid} | {card['assertion']['plain_statement_ja'].replace('|', '／')} | {STATUS[card['publication_info']['status']]} |")
            lines.append("")
        path.with_suffix(".md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
        print(f"{path.name}：{len(seen)}枚")
    print(f"エラー {errors}件")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
