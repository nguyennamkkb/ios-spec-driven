#!/usr/bin/env python3
"""Apply KEEP/MAYBE/DROP verdicts to downloaded Pinterest images.

- KEEP/MAYBE files are renamed with a `_keep` / `_maybe` suffix (idempotent).
- DROP files are deleted. `--drop-rest` deletes every indexed file not listed
  in --keep/--maybe (useful after reviewing a contact sheet).
- `contact_sheet.png` and `downloads.json` are regenerated from survivors,
  with a `verdict` field per file.

Usage:
  pinterest_finalize.py candidates.json --images ./images \
      --keep 2,3,4,6 --maybe 5,7 --drop-rest
  pinterest_finalize.py candidates.json --images ./images \
      --keep 2,3 --maybe 5 --drop 1,16
"""
import argparse
import glob
import importlib.util
import json
import os
import re
from datetime import datetime


def load_contact_sheet_fn(scripts_dir):
    spec = importlib.util.spec_from_file_location(
        "pinterest_download", os.path.join(scripts_dir, "pinterest_download.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.contact_sheet


def parse_idx(s):
    return [int(x) for x in (s or "").split(",") if x.strip()]


def strip_verdict(stem):
    return re.sub(r"_(keep|maybe)$", "", stem)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest", help="candidates.json path")
    ap.add_argument("--images", required=True, help="images directory")
    ap.add_argument("--keep", default="", help="comma-separated 1-based indices")
    ap.add_argument("--maybe", default="", help="comma-separated 1-based indices")
    ap.add_argument("--drop", default="", help="comma-separated 1-based indices")
    ap.add_argument("--drop-rest", action="store_true",
                    help="delete every indexed file not in --keep/--maybe")
    args = ap.parse_args()

    keep, maybe, drop = set(parse_idx(args.keep)), set(parse_idx(args.maybe)), set(parse_idx(args.drop))
    if keep & maybe:
        print(f"Overlap in keep/maybe: {sorted(keep & maybe)}; maybe wins.")
        keep -= maybe

    with open(args.manifest, encoding="utf-8") as f:
        manifest = json.load(f)
    by_idx = {it["index"]: it for it in manifest.get("items", [])}

    def files_of(idx):
        return [p for p in glob.glob(os.path.join(args.images, f"*_{idx:02d}_*"))
                if os.path.splitext(p)[1].lower() in (".jpg", ".jpeg", ".png", ".webp")]

    # warn about unknown indices, but continue
    for idx in sorted(keep | maybe | drop):
        if idx not in by_idx:
            print(f"WARN index {idx} not in manifest; skipped.")
    keep &= set(by_idx); maybe &= set(by_idx); drop &= set(by_idx)

    renamed, deleted = [], []
    for idx in sorted(keep | maybe):
        verdict = "keep" if idx in keep else "maybe"
        for p in files_of(idx):
            d, base = os.path.split(p)
            stem, ext = os.path.splitext(base)
            new = os.path.join(d, strip_verdict(stem) + f"_{verdict}" + ext)
            if new != p:
                os.rename(p, new)
                renamed.append((p, new))

    drop_set = set(drop)
    if args.drop_rest:
        drop_set |= set(by_idx) - keep - maybe
    for idx in sorted(drop_set):
        for p in files_of(idx):
            os.remove(p)
            deleted.append(p)

    # regenerate contact sheet + downloads.json from survivors
    contact_fn = load_contact_sheet_fn(os.path.dirname(os.path.abspath(__file__)))
    survivors = sorted(
        p for p in glob.glob(os.path.join(args.images, "*"))
        if os.path.splitext(p)[1].lower() in (".jpg", ".jpeg", ".png", ".webp")
        and os.path.basename(p) != "contact_sheet.png")
    if survivors:
        contact_fn(survivors, os.path.join(args.images, "contact_sheet.png"))
    records = []
    for p in survivors:
        m = re.search(r"_(\d{2})_", os.path.basename(p))
        idx = int(m.group(1)) if m else -1
        it = by_idx.get(idx, {})
        stem = os.path.splitext(os.path.basename(p))[0]
        verdict = "keep" if stem.endswith("_keep") else (
            "maybe" if stem.endswith("_maybe") else "ungraded")
        records.append({"index": idx, "pin_id": it.get("pin_id", ""),
                        "verdict": verdict, "file": os.path.abspath(p),
                        "bytes": os.path.getsize(p), "url": it.get("image_url", "")})
    with open(os.path.join(args.images, "downloads.json"), "w", encoding="utf-8") as f:
        json.dump({"created_at": datetime.now().isoformat(),
                   "source_manifest": os.path.abspath(args.manifest),
                   "count": len(records), "files": records},
                  f, ensure_ascii=False, indent=2)

    print(f"Renamed: {len(renamed)} | Deleted: {len(deleted)} | Survivors: {len(survivors)}")
    for p in deleted:
        print(f"  DEL {os.path.basename(p)}")


if __name__ == "__main__":
    main()
