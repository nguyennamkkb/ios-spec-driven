import os
import time
import re
import json
import urllib.request
import urllib.error

BASE_URL = "https://api-production.streamlinehq.com/v5/icons/grouped/core-pop-free"
OUTPUT_DIR = "core-pop-free-icons"
PER_PAGE = 50
TOTAL_ESTIMATED = 1000  # sẽ dừng khi hết data
REQUEST_DELAY = 0.3


def sanitize_filename(name):
    name = name.lower().replace(" ", "-")
    return re.sub(r"[^a-z0-9_-]", "", name)


def download_page(skip):
    url = f"{BASE_URL}?skip={skip}"
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/json",
    })
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode())


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    downloaded = 0
    skipped_categories = set()
    page = 0

    while downloaded < TOTAL_ESTIMATED:
        skip = page * PER_PAGE
        print(f"Fetching skip={skip}...")
        data = download_page(skip)
        icons_grouped = data.get("iconsGrouped", {})

        if not icons_grouped:
            print(f"No more icons at skip={skip}. Done!")
            break

        for subcat_hash, icons in icons_grouped.items():
            for icon in icons:
                name = icon["slug"]
                svg = icon.get("svg", "")
                if not svg:
                    skipped_categories.add(name)
                    continue

                fname = sanitize_filename(name) + ".svg"
                fpath = os.path.join(OUTPUT_DIR, fname)
                with open(fpath, "w") as f:
                    f.write(svg)
                downloaded += 1

        print(f"  Downloaded: {downloaded} icons so far")
        page += 1
        time.sleep(REQUEST_DELAY)

    print(f"\nComplete! Downloaded {downloaded} icons to {OUTPUT_DIR}/")
    if skipped_categories:
        print(f"Skipped (no SVG): {skipped_categories}")


if __name__ == "__main__":
    main()