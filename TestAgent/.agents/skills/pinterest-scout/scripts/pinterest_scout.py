#!/usr/bin/env python3
"""Scout Pinterest search results and collect candidate pin images.

Uses the Kimi WebBridge daemon (http://127.0.0.1:10086) to drive a real
browser session, scroll the results page, and extract candidate images plus
their pin metadata into a JSON manifest.

Usage:
  pinterest_scout.py "mobile app ui design" --limit 24 --outdir ./pinterest-out
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime

DAEMON = "http://127.0.0.1:10086/command"
SESSION = "pinterest-scout"

JS_EXTRACT = r"""
(() => {
  const out = [];
  const seen = new Set();
  document.querySelectorAll('img').forEach(img => {
    const src = img.src || '';
    if (!src.includes('i.pinimg.com')) return;
    if (!/\/(236x|474x|564x|736x|originals)\//.test(src)) return;
    const a = img.closest('a[href*="/pin/"]');
    const href = a ? a.href : '';
    const m = href.match(/\/pin\/(\d+)/);
    const pinId = m ? m[1] : '';
    if (!pinId) return; // skip promoted/external cards
    const key = src + '|' + pinId;
    if (seen.has(key)) return;
    seen.add(key);
    const alt = (img.alt || '').trim();
    let title = alt.replace(/^M\u1ee5c n\u00e0y c\u00f3 h\u00ecnh \u1ea3nh c\u1ee7a:\s*/,'')
                   .replace(/^Ph\u1ea7n n\u00e0y ch\u1ee9a:\s*/,'').trim();
    if (!title) {
      const card = img.closest('div');
      const h = card ? card.querySelector('h1,h2,h3,h4,[role="heading"]') : null;
      if (h) title = (h.innerText || '').trim();
    }
    out.push({
      src: src,
      pinId: pinId,
      href: href,
      title: title,
      alt: alt,
      w: img.naturalWidth || img.width || 0,
      h: img.naturalHeight || img.height || 0
    });
  });
  return JSON.stringify({count: out.length, items: out});
})()
"""


def call(action, args=None, session=SESSION):
    payload = {"action": action, "args": args or {}}
    if session:
        payload["session"] = session
    data = json.dumps(payload).encode()
    req = urllib.request.Request(DAEMON, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def upgrade_url(src, size="736x"):
    return re.sub(r"/\d+x/", "/" + size + "/", src, count=1)


def search_url(query):
    return "https://www.pinterest.com/search/pins/?q=" + urllib.parse.quote(query)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", help="search query")
    ap.add_argument("--limit", type=int, default=24, help="target number of candidates")
    ap.add_argument("--outdir", default="./pinterest-out", help="output directory")
    ap.add_argument("--rounds", type=int, default=12, help="max scroll rounds")
    ap.add_argument("--sleep", type=float, default=1.5, help="seconds between scrolls")
    args = ap.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    url = search_url(args.query)
    print("Navigating:", url)
    call("navigate", {"url": url, "newTab": True}, session=SESSION)
    time.sleep(4)

    all_items = []
    seen_keys = set()
    stable_rounds = 0
    for r in range(args.rounds):
        res = call("evaluate", {"code": JS_EXTRACT}, session=SESSION)
        raw = res.get("data", {}).get("value", "{}")
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            parsed = {"items": []}
        new_this_round = 0
        for it in parsed.get("items", []):
            key = it.get("src", "") + "|" + it.get("pinId", "")
            if key in seen_keys:
                continue
            seen_keys.add(key)
            idx = len(all_items) + 1
            item = {
                "index": idx,
                "pin_id": it.get("pinId", ""),
                "title": it.get("title", ""),
                "thumb_url": it.get("src", ""),
                "image_url": upgrade_url(it.get("src", ""), "736x"),
                "pin_url": it.get("href", ""),
                "w": it.get("w", 0),
                "h": it.get("h", 0),
            }
            all_items.append(item)
            new_this_round += 1
        print(f"round {r+1}: +{new_this_round} new, total {len(all_items)}")
        if len(all_items) >= args.limit:
            break
        if new_this_round == 0:
            stable_rounds += 1
            if stable_rounds >= 2:
                print("No new items for 2 rounds; stopping.")
                break
        else:
            stable_rounds = 0
        # scroll down
        call("evaluate", {"code": "window.scrollBy(0, 1400)"}, session=SESSION)
        time.sleep(args.sleep)

    all_items = all_items[:args.limit]
    # re-index
    for i, it in enumerate(all_items, 1):
        it["index"] = i

    manifest = {
        "query": args.query,
        "search_url": url,
        "collected_at": datetime.now().isoformat(),
        "count": len(all_items),
        "items": all_items,
    }
    manifest_path = os.path.join(args.outdir, "candidates.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"\nSaved manifest: {manifest_path} ({len(all_items)} candidates)")

    # quick text summary
    for it in all_items:
        print(f"  [{it['index']:>3}] {it['pin_id']}  {it['w']}x{it['h']}  {it['title'][:60]}")


if __name__ == "__main__":
    main()
