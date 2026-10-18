#!/usr/bin/env bash
#
# iconscout.sh — search IconScout and download webp preview assets via Kimi WebBridge.
#
# Requires the kimi-webbridge daemon running with a connected browser extension.
#
# Commands:
#   search  <query> [--type illustrations|icons|3d-icons|lottie-animations|all-assets]
#                   [--free] [--out FILE]         # scrape results -> JSON
#   download <cards.json> <outdir> [id ...]        # webp -> <outdir>/<id>-<slug>.webp
#   sheet   <dir> [out.png]                        # checkerboard contact sheet + alpha-%/cell
#   alpha-check <file.webp|dir>                    # % transparent/semi pixels + verdict
#   open    <url>                                  # just navigate the session tab
#
set -euo pipefail

DAEMON="${KIMI_DAEMON:-http://127.0.0.1:10086}"
SESSION="${ICONSCOUT_SESSION:-iconscout}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
EXTRACT_JS="${HERE}/extract-cards.js"

die() { echo "error: $*" >&2; exit 1; }

api() { # api <action> <json-args>
  jq -n --arg a "$1" --argjson args "$2" --arg s "$SESSION" \
    '{action:$a,args:$args,session:$s}' \
    | curl -s -X POST "${DAEMON}/command" -H 'Content-Type: application/json' -d @-
}

need_daemon() {
  local st
  st="$("${HOME}/.kimi-webbridge/bin/kimi-webbridge" status 2>/dev/null || true)"
  echo "$st" | grep -q '"running":true'      || die "kimi-webbridge daemon not running (run: kimi-webbridge start)"
  echo "$st" | grep -q '"extension_connected":true' || die "browser extension not connected — open your browser and retry"
}

# Navigate reusing an existing iconscout tab when possible.
goto() { # goto <url>
  local url="$1" found
  found="$(api find_tab "$(jq -n --arg u "$url" '{url:$u}')")" || true
  if echo "$found" | jq -e '(.ok == true) or (.success == true)' >/dev/null 2>&1; then
    api navigate "$(jq -n --arg u "$url" '{url:$u,newTab:false}')" >/dev/null
  else
    api navigate "$(jq -n --arg u "$url" '{url:$u,newTab:true,group_title:"IconScout"}')" >/dev/null
  fi
}

cmd_search() {
  local query="" type="illustrations" free=0 out="cards.json"
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --type) type="$2"; shift 2 ;;
      --free) free=1; shift ;;
      --out)  out="$2"; shift 2 ;;
      *) query="$1"; shift ;;
    esac
  done
  [[ -n "$query" ]] || die "usage: iconscout.sh search <query> [--type TYPE] [--free] [--out FILE]"
  need_daemon

  # slug: lowercase, spaces/punct -> hyphen
  local slug
  slug="$(printf '%s' "$query" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-+|-+$//g')"

  local base
  if [[ "$free" == "1" ]]; then
    case "$type" in
      all-assets|all) base="free-illustrations" ;;  # free "all" falls back to illustrations
      *) base="free-${type}" ;;
    esac
  else
    base="$type"
  fi
  local url="https://iconscout.com/${base}/${slug}"

  echo "→ ${url}" >&2
  goto "$url"
  sleep 5

  local js resp
  js="$(cat "$EXTRACT_JS")"
  resp="$(api evaluate "$(jq -n --arg c "$js" '{code:$c}')")"
  echo "$resp" | jq -e '((.ok == true) or (.success == true)) and (.data.value != null)' >/dev/null || die "extract failed: $resp"
  mkdir -p "$(dirname "$out")"
  echo "$resp" | jq -r '.data.value' > "$out"
  local n
  n="$(jq -r '.count' "$out")"
  echo "✓ ${n} cards -> ${out}  (${url})" >&2
}

cmd_download() {
  local cards="$1" outdir="$2"; shift 2
  [[ -f "$cards" ]] || die "no such cards file: $cards"
  mkdir -p "$outdir"
  local ids=("$@")
  local rows
  if [[ ${#ids[@]} -eq 0 ]]; then
    rows="$(jq -r '.cards[] | select(.webp != "") | "\(.id)\t\(.webp)\t\(.title)"' "$cards")"
  else
    rows="$(jq -r --argjson ids "$(printf '%s\n' "${ids[@]}" | jq -R . | jq -sc .)" \
      '.cards[] | select(.webp != "") | select(.id as $i | $ids | index($i)) | "\(.id)\t\(.webp)\t\(.title)"' "$cards")"
  fi
  [[ -n "$rows" ]] || die "no matching cards"
  while IFS=$'\t' read -r id url title; do
    [[ -n "$id" ]] || continue
    local slug
    slug="$(printf '%s' "$title" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-+|-+$//g' | cut -c1-60)"
    [[ -n "$slug" ]] || slug="asset"
    local file="${outdir}/${id}-${slug}.webp"
    local code
    code="$(curl -s -o "$file" -w '%{http_code}' "$url")"
    if [[ "$code" == "200" ]]; then
      echo "✓ ${file}"
    else
      echo "✗ ${id} (http ${code})" >&2
      rm -f "$file"
    fi
  done <<< "$rows"
}

# alpha_stats(path) -> (size, transp%, semi%, opaque%, clear%) where clear% = transp+semi.
PYSTATS='def alpha_stats(f):
    im = Image.open(f).convert("RGBA")
    a = im.getchannel("A"); n = a.width * a.height; h = a.histogram()
    transp = 100.0 * h[0] / n
    opaque = 100.0 * h[255] / n
    semi = 100.0 - transp - opaque
    return im.size, transp, semi, opaque, transp + semi

def alpha_verdict(clear):
    if clear >= 50: return "TRANSPARENT"
    if clear < 10:  return "NOT-TRANSPARENT"
    return "MIXED"'

cmd_alpha_check() {
  local target="${1:-}"
  [[ -n "$target" ]] || die "usage: iconscout.sh alpha-check <file.webp|dir>"
  [[ -e "$target" ]] || die "no such file or dir: $target"
  python3 - "$target" <<PY
import sys, os, glob
from PIL import Image
$PYSTATS
target = sys.argv[1]
if os.path.isdir(target):
    files = sorted(glob.glob(os.path.join(target, "**", "*.webp"), recursive=True))
else:
    files = [target]
if not files:
    print("no .webp files under", target); sys.exit(1)
print(f"{'file':46} {'size':9} {'transp%':>7} {'semi%':>6} {'opaque%':>7} {'clear%':>6}  verdict")
verdicts = []
for f in files:
    size, t, s, o, c = alpha_stats(f)
    v = alpha_verdict(c); verdicts.append(v)
    print(f"{os.path.basename(f)[:46]:46} {size[0]}x{size[1]:<6} {t:7.1f} {s:6.2f} {o:7.1f} {c:6.1f}  {v}")
n = len(verdicts); nt = verdicts.count("TRANSPARENT"); no = verdicts.count("NOT-TRANSPARENT")
print(f"\n{n} file(s): {nt} TRANSPARENT, {no} NOT-TRANSPARENT, {n-nt-no} MIXED  "
      f"(clear% >50 transparent, <10 opaque background)")
PY
}

cmd_sheet() {
  local dir="$1" outp="${2:-${1%/}/_contact_sheet.png}"
  python3 - "$dir" "$outp" <<PY
import sys, glob, os
from PIL import Image, ImageDraw
$PYSTATS
d, outp = sys.argv[1], sys.argv[2]
files = sorted(glob.glob(os.path.join(d, "*.webp")))
if not files:
    print("no webp files in", d); sys.exit(1)
cell, cols, pad, labelh = 300, 3, 10, 34
rows = (len(files)+cols-1)//cols
W = cols*cell+(cols+1)*pad
H = rows*(cell+labelh)+(rows+1)*pad
sheet = Image.new("RGB", (W, H), (245,245,247)); dr = ImageDraw.Draw(sheet)

def checkerboard(size, chk=12):
    w, h = size
    tile = Image.new("RGB", (chk*2, chk*2))
    tp = tile.load()
    for y in range(chk*2):
        for x in range(chk*2):
            c = 200 if ((x//chk + y//chk) % 2 == 0) else 160
            tp[x, y] = (c, c, c)
    bg = Image.new("RGB", (w, h))
    for yy in range(0, h, chk*2):
        for xx in range(0, w, chk*2):
            bg.paste(tile, (xx, yy))
    return bg.convert("RGBA")

for i, f in enumerate(files):
    size, t, s, o, c = alpha_stats(f)
    v = alpha_verdict(c)
    im = checkerboard(size)
    im.alpha_composite(Image.open(f).convert("RGBA"))
    im = im.convert("RGB"); im.thumbnail((cell, cell))
    r, cidx = divmod(i, cols)
    x = pad+cidx*(cell+pad); y = pad+r*(cell+labelh+pad)
    sheet.paste(im, (x+(cell-im.width)//2, y+labelh+(cell-im.height)//2))
    dr.text((x+2, y+3), f"[{i}] {os.path.basename(f)}"[:44], fill=(20,20,20))
    col = (20,90,40) if v == "TRANSPARENT" else (150,40,40)
    dr.text((x+2, y+18), f"transp {t:.0f}% | semi {s:.0f}% | {v}", fill=col)
sheet.save(outp); print("saved", outp, sheet.size)
PY
}

cmd_open() { need_daemon; goto "$1"; }

cmd="${1:-}"; shift || true
case "$cmd" in
  search)      cmd_search "$@" ;;
  download)    cmd_download "$@" ;;
  sheet)       cmd_sheet "$@" ;;
  alpha-check) cmd_alpha_check "$@" ;;
  open)        cmd_open "$@" ;;
  *) sed -n '3,13p' "$0" | sed -n 's/^# \{0,1\}//p' ; exit 1 ;;
esac
