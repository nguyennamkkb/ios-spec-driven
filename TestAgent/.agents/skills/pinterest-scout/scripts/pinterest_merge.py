#!/usr/bin/env python3
"""Merge Pinterest scout pool manifests into one deduped candidates.json.

Each pool comes from one `pinterest_scout.py` run (one synonym query).
Dedupe is by pin_id (keep first occurrence = first query that found it),
because carousel frames of the same pin are near-duplicates for review.

Usage:
  pinterest_merge.py _pool_q1/candidates.json _pool_q2/candidates.json --out candidates.json
"""
import argparse
import json
import os


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifests", nargs="+", help="pool candidates.json files, in priority order")
    ap.add_argument("--out", required=True, help="merged candidates.json path")
    args = ap.parse_args()

    pooled, seen, dups = [], set(), 0
    queries = []
    for m in args.manifests:
        with open(m, encoding="utf-8") as f:
            data = json.load(f)
        queries.append(data.get("query", m))
        for it in data.get("items", []):
            pid = it.get("pin_id", "")
            if pid in seen:
                dups += 1
                continue
            seen.add(pid)
            pooled.append(dict(it))
    for i, it in enumerate(pooled, 1):
        it["index"] = i

    merged = {
        "query": "pooled: " + " | ".join(queries),
        "count": len(pooled),
        "items": pooled,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, indent=2)

    print(f"Merged {len(args.manifests)} pools -> {args.out}")
    print(f"Unique: {len(pooled)} | dups dropped: {dups}")
    for it in pooled:
        print(f"  [{it['index']:>3}] {it['pin_id']}  {(it.get('title') or '')[:60]}")


if __name__ == "__main__":
    main()
