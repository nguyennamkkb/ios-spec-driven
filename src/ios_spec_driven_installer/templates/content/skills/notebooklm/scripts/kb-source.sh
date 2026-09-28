#!/bin/bash
# kb-source.sh — TÌM + NHẬP sources trong notebook đang mở.
# Dùng (từ gốc dự án):
#   .agents/skills/notebooklm/scripts/kb-source.sh search "truy vấn..." [file-out.json]
#       Chạy Nghiên cứu nhanh, chờ xong, trích JSON {titles:[...], extra:...}.
#   .agents/skills/notebooklm/scripts/kb-source.sh import
#       Bấm Nhập toàn bộ kết quả vừa tìm (THÊM DỮ LIỆU — chỉ chạy khi user đồng ý).
# Env: KB_WAIT (giây chờ tối đa, mặc định 150). File tạm trong evidence/, tự xóa.
set -u
DAEMON="${KB_DAEMON:-http://127.0.0.1:10086/command}"
SESSION="${KB_SESSION:-notebooklm-task}"
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
EVID="$SKILL_DIR/../evidence"
mkdir -p "$EVID"
WAIT="${KB_WAIT:-150}"

mkreq() { # $1 = js -> in path file body
  local f="$EVID/req-$RANDOM$RANDOM.json"
  python3 - "$f" "$1" <<'PYEOF'
import json,sys,os
json.dump({"action":"evaluate","args":{"code":sys.argv[2]},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
  printf '%s' "$f"
}
call() { # $1 = js -> stdout đáp daemon đầy đủ (retry khi đáp sai)
  local f out i ok
  f="$(mkreq "$1")"
  for i in 1 2 3 4 5; do
    out="$(curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' --data-binary "@$f")"
    ok="$(printf '%s' "$out" | python3 -c 'import json,sys; d=json.load(sys.stdin); print("1" if d.get("ok") and "value" in d.get("data",{}) else "0")' 2>/dev/null || echo 0)"
    [ "$ok" = "1" ] && break
    out=""; sleep 3
  done
  rm -f "$f"
  printf '%s' "$out"
}
val() { python3 -c 'import json,sys; print(json.load(sys.stdin)["data"]["value"])'; }

cmd="${1:-}"; shift || true
case "$cmd" in
  search)
    Q="${1:?Thiếu truy vấn}"; OUT="${2:-$EVID/search-$(date +%Y%m%d-%H%M%S).json}"
    # Ô tìm kiếm + nút Gửi chỉ có icon (arrow_forward) → KHÔNG tìm bằng text trong DOM.
    # Cách đã chứng minh (UC-3): snapshot, lấy textbox 'Khám phá...' + nút 'Gửi' đứng SAU nó.
    S="$EVID/src-$(date +%Y%m%d-%H%M%S).json"
    f="$EVID/req-$RANDOM$RANDOM.json"
    python3 - "$f" <<'PYEOF'
import json,sys,os
json.dump({"action":"snapshot","args":{},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
    curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' --data-binary @"$f" > "$S"; rm -f "$f"
    REFS="$(python3 - "$S" <<'PYEOF'
import json,sys,os
d=json.load(open(sys.argv[1])); box=''; send=''
def walk(n):
    global box,send
    if isinstance(n,dict):
        if not box and n.get('role')=='textbox' and 'khám phá' in (n.get('name') or '').casefold(): box=n.get('ref','')
        elif box and not send and n.get('role')=='button' and (n.get('name') or '').strip()=='Gửi': send=n.get('ref','')
        for c in n.get('children',[]) or []:
            walk(c)
            if box and send: return
    elif isinstance(n,list):
        for x in n:
            walk(x)
            if box and send: return
walk(d['data']['tree']); print(box+' '+send)
PYEOF
)"
    BOX="${REFS%% *}"; SEND="${REFS##* }"
    { [ -z "$BOX" ] || [ -z "$SEND" ]; } && { echo "Không thấy ô tìm kiếm/Gửi. Tab hiện tại có phải notebook?"; exit 1; }
    f="$EVID/req-$RANDOM$RANDOM.json"
    python3 - "$f" "$BOX" "$Q" <<'PYEOF'
import json,sys,os
json.dump({"action":"fill","args":{"selector":sys.argv[2],"value":sys.argv[3]},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
    post() { curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' --data-binary @"$1"; }
    post "$f" | python3 -c 'import json,sys; d=json.load(sys.stdin).get("data",{}); print("FILLED:"+str(d.get("mode","?")) if d.get("success") else "FILL-FAIL")'; rm -f "$f"
    f="$EVID/req-$RANDOM$RANDOM.json"
    python3 - "$f" "$SEND" <<'PYEOF'
import json,sys,os
json.dump({"action":"click","args":{"selector":sys.argv[2]},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
    echo "gửi: $(post "$f" | python3 -c 'import json,sys; d=json.load(sys.stdin); print("SENT" if d.get("ok") and d.get("data",{}).get("success") else "FAIL")')"; rm -f "$f"
    ELAPSED=0
    while [ "$ELAPSED" -lt "$WAIT" ]; do
      sleep 5; ELAPSED=$((ELAPSED+5))
      ST="$(call '(()=>{const b=document.body.innerText;return (b.includes("Đã hoàn tất")?1:0)+"|"+(b.includes("Đang")&&b.includes("Nghiên cứu")?1:0)})()' | val)"
      [ "${ST%%|*}" = "1" ] && break
    done
    [ "${ST%%|*}" != "1" ] && { echo "HẾT GIỜ CHỜ (${WAIT}s)."; exit 1; }
    call '(()=>{const b=document.body.innerText;const i=b.indexOf("Đã hoàn tất");const seg=b.slice(i,i+2500);return JSON.stringify({done:true,text:seg})})()' > "$EVID/sr.tmp"
    python3 - "$OUT" "$EVID/sr.tmp" <<'PYEOF'
import json,sys,re,os
d=json.load(open(sys.argv[2])); t=json.loads(d['data']['value'])['text']
lines=[l.strip() for l in t.split('\n') if len(l.strip())>20]
seen=[]
for l in lines:
    if l not in seen: seen.append(l)
json.dump({'results':seen[:24]}, open(sys.argv[1],'w'), ensure_ascii=False)
print('saved:', sys.argv[1])
PYEOF
    rm -f "$EVID/sr.tmp"
    python3 -c 'import json,sys; [print("-",l[:100]) for l in json.load(open(sys.argv[1]))["results"][:10]]' "$OUT" ;;
  import)
    S="$EVID/src-$(date +%Y%m%d-%H%M%S).json"
    f="$EVID/req-$RANDOM$RANDOM.json"
    python3 - "$f" <<'PYEOF'
import json,sys,os
json.dump({"action":"snapshot","args":{},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
    curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' --data-binary @"$f" > "$S"; rm -f "$f"
    ref="$(python3 - "$S" <<'PYEOF'
import json,sys,os
d=json.load(open(sys.argv[1])); found=''
def walk(n):
    global found
    if found: return
    if isinstance(n,dict):
        if n.get('role')=='button' and n.get('ref') and (n.get('name') or '').strip()=='Nhập': found=n['ref']
        for c in n.get('children',[]) or []: walk(c)
    elif isinstance(n,list):
        for x in n: walk(x)
walk(d['data']['tree']); print(found)
PYEOF
)"
    [ -z "$ref" ] && { echo "Không thấy nút Nhập (chưa tìm kiếm? UC-3)."; exit 1; }
    f="$EVID/req-$RANDOM$RANDOM.json"
    python3 - "$f" "$ref" <<'PYEOF'
import json,sys,os
json.dump({"action":"click","args":{"selector":sys.argv[2]},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
    curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' --data-binary @"$f" | python3 -c 'import json,sys; d=json.load(sys.stdin).get("data",{}); print("IMPORT-CLICKED" if d.get("success") else "CLICK-FAIL")'; rm -f "$f"
    sleep 10
    call '(()=>{const cs=[...document.querySelectorAll("*")].filter(e=>e.getAttribute&&/^Chọn .+/.test(e.getAttribute("aria-label")||"")&&e.getAttribute("aria-label")!=="Chọn tất cả các nguồn");return JSON.stringify({n:cs.length,names:cs.map(e=>e.getAttribute("aria-label").slice(5,70))})})()' | val | python3 -c 'import json,sys; d=json.load(sys.stdin); print("sources:",d["n"]); [print("-",n) for n in d["names"][:15]]' ;;
  *) sed -n '2,10p' "$0"; exit 1 ;;
esac
