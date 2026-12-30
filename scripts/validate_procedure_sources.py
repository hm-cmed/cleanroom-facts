"""Validate separate procedure-source records; only public bibliographic metadata. No network calls."""
import argparse
from pathlib import Path
import json
import re
from collections import Counter
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {"CC BY 4.0", "CC BY 3.0", "CC BY 2.5", "CC BY 2.0", "CC BY 1.0", "CC0 1.0", "Public Domain", "GOV_JP PDL 1.0", "GOV_JP 2.0", "GOV_JP 1.0"}
READY = {"licence_verified", "step_checked", "registered"}

def validate(records, sources):
    schema = json.loads((ROOT / "schema/procedure_source.schema.json").read_text(encoding="utf-8"))
    v = Draft202012Validator(schema, format_checker=FormatChecker())
    by_src = {s["id"]: s for s in sources}
    errors = []
    ids = Counter()
    used_src = Counter()
    doi_records = Counter()
    for card in records:
        cid = card.get("id", "?") if isinstance(card, dict) else "?"
        valid = list(v.iter_errors(card))
        if valid:
            errors.extend(f"{cid}: {'/'.join(map(str, e.path))} {e.message}" for e in valid)
            continue
        ids[cid] += 1
        for alias in card.get("alias_ids", []):
            ids[alias] += 1
        sid = card["src_id"]
        used_src[sid] += 1
        s = by_src.get(sid)
        if not s:
            errors.append(f"{cid}: missing source {sid}")
        else:
            for i in ("doi", "pmid", "pmcid"):
                if card[i] and str(card[i]).casefold() != str(s.get(i) or "").casefold():
                    errors.append(f"{cid}: {i} differs from {sid}")
        if card["doi"]:
            doi_records[card["doi"].casefold()] += 1
        lic = card["license"]
        pub = card["publication_info"]
        state = pub["status"]
        if state in READY:
            lc = lic["link_check"]
            if lc["status"] in ("conflict", "not_checked"):
                errors.append(f"{cid}: unresolved license link")
            if lc["status"] == "matched":
                observed = (lc["observed_url"] or "").replace("http://", "https://", 1).rstrip("/")
                expected_link = (lic.get("license_url") or "").rstrip("/")
                if not observed or observed != expected_link:
                    errors.append(f"{cid}: observed license link mismatch")
            if lc["status"] == "no_link_found" and lic["license"].startswith("CC BY"):
                version = lic["license"].split()[-1]
                if version not in lic["statement"]:
                    errors.append(f"{cid}: no link and no explicit license version")
            if lic["license"] not in ALLOWED or re.search(r"\b(NC|ND|SA)\b", lic["license"], re.I):
                errors.append(f"{cid}: non-permitted or unversioned license")
            if lic["license"].startswith(("CC BY", "CC0", "Public Domain")) and (not s or s.get("source_class") != "OPEN"):
                errors.append(f"{cid}: source classification must be OPEN")
            if lic["license"].startswith("GOV_JP") and (not s or s.get("source_class") != "GOV_JP"):
                errors.append(f"{cid}: government reuse requires GOV_JP source")
            if not lic["verified_by"] or not lic["verified_at"]:
                errors.append(f"{cid}: missing license reviewer/date")
            if lic["third_party_material"] == "not_checked" or lic["reuse_scope"] == "not_authorized":
                errors.append(f"{cid}: third-party rights/reuse scope unresolved")
            if lic["third_party_material"] == "present" and not lic.get("third_party_note"):
                errors.append(f"{cid}: excluded third-party material scope not recorded")
            if lic["license"].startswith(("CC BY", "CC0")) and not lic.get("license_url"):
                errors.append(f"{cid}: missing license URL")
            if re.fullmatch(r"CC BY [0-9.]+", lic["license"]):
                expected = "https://creativecommons.org/licenses/by/" + lic["license"].split()[-1] + "/"
                if lic.get("license_url", "").rstrip("/") + "/" != expected:
                    errors.append(f"{cid}: license URL does not match CC BY version (check NC/ND/SA link conflict)")
            if lic["license"] == "CC0 1.0" and lic.get("license_url", "").rstrip("/") + "/" != "https://creativecommons.org/publicdomain/zero/1.0/":
                errors.append(f"{cid}: CC0 URL mismatch")
        if state in {"step_checked", "registered"}:
            if not card["step_coverage"]["main_steps"] or card["step_completeness"] == "partial":
                errors.append(f"{cid}: incomplete main-step coverage")
            if not pub["reviewed_by"] or not pub["reviewed_at"]:
                errors.append(f"{cid}: missing independent original review")
        if state == "registered" and not pub["registered_at"]:
            errors.append(f"{cid}: missing registration date")
        if state == "suspended" and not pub.get("suspension_reason"):
            errors.append(f"{cid}: missing suspension reason")
        if state != "registered" and card["derivatives"] and state != "suspended":
            errors.append(f"{cid}: derivatives recorded before registration")
        for ref in card["corroboration_sources"]:
            if ref["src_id"] == sid or ref["src_id"] not in by_src:
                errors.append(f"{cid}: invalid corroboration source {ref['src_id']}")
    for label, counts in [("PS ID", ids), ("SRC", used_src), ("DOI", doi_records)]:
        for key, n in counts.items():
            if n > 1:
                errors.append(f"duplicate {label}: {key}")
    return errors

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--records", type=Path, default=ROOT/"data/procedure_sources/PROC.yaml")
    ap.add_argument("--sources", type=Path, default=ROOT/"data/sources/sources.yaml")
    args = ap.parse_args()
    records = yaml.safe_load(args.records.read_text(encoding="utf-8")) or []
    sources = yaml.safe_load(args.sources.read_text(encoding="utf-8")) or []
    if not isinstance(records, list) or not isinstance(sources, list):
        raise SystemExit("Record and source files must be arrays.")
    errors = validate(records, sources)
    print(f"Procedure records: {len(records)}; errors: {len(errors)}")
    for e in errors:
        print(e)
    raise SystemExit(bool(errors))

if __name__ == "__main__":
    main()
