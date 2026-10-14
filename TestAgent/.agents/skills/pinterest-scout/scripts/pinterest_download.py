#!/usr/bin/env python3
"""Download selected Pinterest candidate images and rename them.

Usage:
  pinterest_download.py candidates.json --indices 1,5,9 --outdir ./selected
  pinterest_download.py candidates.json --all --outdir ./all --prefix ui
  pinterest_download.py candidates.json --indices 1,2 --thumbs --contact-sheet
"""
import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")


def sanitize(name, maxlen=40):
    name = re.sub(r"[^\w\-]+", "_", name, flags=re.UNICODE).strip("_")
    return name[:maxlen] if name else "untitled"


def fetch(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        with open(dest, "wb") as f:
            f.write(r.read())
    return os.path.getsize(dest)


def contact_sheet(thumb_paths, out_path, cols=5, cell=220):
    from PIL import Image
    imgs = []
    for p in thumb_paths:
        try:
            imgs.append(Image.open(p).convert("RGB"))
        except Exception:
            pass
    if not imgs:
        return None
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell, rows * cell), (245, 245, 245))
    for i, im in enumerate(imgs):
        im.thumbnail((cell - 8, cell - 8))
        x = (i % cols) * cell + 4
        y = (i // cols) * cell + 4
        sheet.paste(im, (x, y))
    sheet.save(out_path)
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest", help="candidates.json path")
    ap.add_argument("--indices", help="comma-separated 1-based indices")
    ap.add_argument("--all", action="store_true", help="download all candidates")
    ap.add_argument("--outdir", default="./pinterest-selected", help="destination dir")
    ap.add_argument("--prefix", default="", help="filename prefix")
    ap.add_argument("--thumbs", action="store_true", help="download thumbnails instead of 736x")
    ap.add_argument("--contact-sheet", action="store_true", help="build contact_sheet.png from thumbs")
    ap.add_argument("--ids", help="comma-separated pin ids instead of indices")
    args = ap.parse_args()

    with open(args.manifest, encoding="utf-8") as f:
        data = json.load(f)
    items = data.get("items", [])

    if args.all:
        selected = items
    elif args.ids:
        wanted = set(args.ids.split(","))
        selected = [it for it in items if it.get("pin_id") in wanted]
    elif args.indices:
        idxs = [int(x) for x in args.indices.split(",") if x.strip()]
        selected = [it for it in items if it.get("index") in idxs]
    else:
        print("Specify --indices, --ids, or --all", file=sys.stderr)
        sys.exit(1)

    os.makedirs(args.outdir, exist_ok=True)
    saved = []
    for it in selected:
        url = it["thumb_url"] if args.thumbs else it.get("image_url", "")
        ext = os.path.splitext(urllib.parse.urlsplit(url).path)[1] or ".jpg"
        slug = sanitize(it.get("title") or it.get("pin_id", "pin"))
        prefix = sanitize(args.prefix) + "_" if args.prefix else ""
        name = f"{prefix}{it['index']:02d}_{slug}{ext}"
        dest = os.path.join(args.outdir, name)
        try:
            size = fetch(url, dest)
            saved.append({"index": it["index"], "pin_id": it["pin_id"], "file": dest, "bytes": size, "url": url})
            print(f"OK  [{it['index']:>3}] {name} ({size} bytes)")
        except Exception as e:
            print(f"ERR [{it['index']:>3}] {name}: {e}", file=sys.stderr)

    if args.contact_sheet and saved:
        all_paths = sorted(
            os.path.join(args.outdir, p) for p in os.listdir(args.outdir)
            if os.path.splitext(p)[1].lower() in (".jpg", ".jpeg", ".png", ".webp")
            and p != "contact_sheet.png")
        sheet_path = os.path.join(args.outdir, "contact_sheet.png")
        if contact_sheet(all_paths, sheet_path):
            print(f"Contact sheet ({len(all_paths)} images):", sheet_path)

    manifest_path = os.path.join(args.outdir, "downloads.json")
    merged, order = {}, []
    if os.path.exists(manifest_path):
        try:
            for f in json.load(open(manifest_path, encoding="utf-8")).get("files", []):
                merged[f["file"]] = f
                order.append(f["file"])
        except (json.JSONDecodeError, KeyError):
            pass
    for s in saved:
        if s["file"] not in merged:
            order.append(s["file"])
        merged[s["file"]] = s
    record = {
        "created_at": datetime.now().isoformat(),
        "source_manifest": os.path.abspath(args.manifest),
        "count": len(order),
        "files": [merged[f] for f in order],
    }
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
    print(f"\nSaved {len(saved)} files to {args.outdir} ({len(order)} tracked)")


if __name__ == "__main__":
    main()
