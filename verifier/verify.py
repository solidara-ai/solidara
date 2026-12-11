#!/usr/bin/env python3
"""Solidara record verifier — dependency free.

Checks that each birth record's `doc` still hashes to its published `digest`.
No network, no third-party libraries, no trust in the issuer required.

    python3 verify.py examples/records.sample.json

Exit codes: 0 = every record verified, 1 = at least one mismatch, 2 = bad input.
"""

import hashlib
import json
import sys


def verify_file(path):
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    records = data if isinstance(data, list) else data.get("records", [])
    if not records:
        print(f"{path}: no records found")
        return 2

    ok = bad = 0
    for rec in records:
        no = rec.get("no", "?")
        doc = rec.get("doc")
        digest = rec.get("digest", "")
        if not isinstance(doc, str) or not digest:
            print(f"  #{no}: SKIP (missing doc or digest)")
            bad += 1
            continue
        actual = hashlib.sha256(doc.encode("utf-8")).hexdigest()
        if actual == digest:
            ok += 1
            print(f"  #{no}: OK   {digest[:16]}…  {rec.get('anchor', 'unanchored')}")
        else:
            bad += 1
            print(f"  #{no}: FAIL expected {digest[:16]}… got {actual[:16]}…")

    print(f"\n{ok} verified, {bad} failed")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(verify_file(sys.argv[1]))
