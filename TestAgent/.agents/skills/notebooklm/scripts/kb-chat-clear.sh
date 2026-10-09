#!/bin/bash
# kb-chat-clear.sh — XOÁ TOÀN BỘ nhật ký trò chuyện của notebook đang mở. 1 lệnh.
# Dùng (từ gốc dự án):
#   .agents/skills/notebooklm/scripts/kb-chat-clear.sh [--yes]
# KHÔNG HOÀN TÁC ĐƯỢC. Không có --yes thì in cảnh báo và thoát (an toàn mặc định).
# File tạm trong evidence/, tự xóa.
set -u
DAEMON="${KB_DAEMON:-http://127.0.0.1:10086/command}"
SESSION="${KB_SESSION:-notebooklm-task}"
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
EVID="$SKILL_DIR/../evidence"
mkdir -p "$EVID"
[ "${1:-}" = "--yes" ] || { echo "NGUY HIỂM: xóa toàn bộ nhật ký trò chuyện, không hoàn tác. Thêm --yes để chạy."; exit 1; }

mkreq() { # $1 = action, $2 = args-json, $3 = js-nếu-evaluate -> in path file body
  local f="$EVID/req-$RANDOM$RANDOM.json"
  if [ "$1" = "evaluate" ]; then
    python3 - "$f" "$2" <<'PYEOF'
import json,sys,os
json.dump({"action":"evaluate","args":{"code":sys.argv[2]},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
  else
    python3 - "$f" "$1" "$2" <<'PYEOF'
import json,sys,os
json.dump({"action":sys.argv[2],"args":json.loads(sys.argv[3]),"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
  fi
  printf '%s' "$f"
}
post() { curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' --data-binary "@$1"; }
val() { python3 -c 'import json,sys; print(json.load(sys.stdin)["data"]["value"])'; }

# 1. Mở panel "Lựa chọn trò chuyện" (ref lấy fresh từ snapshot mỗi lần chạy)
S="$EVID/cc-$(date +%Y%m%d-%H%M%S).json"
f="$(mkreq snapshot '{}')"; post "$f" > "$S"; rm -f "$f"
ref="$(python3 - "$S" <<'PYEOF'
import json,sys,os
d=json.load(open(sys.argv[1])); found=''
def walk(n):
    global found
    if found: return
    if isinstance(n,dict):
        if n.get('role')=='button' and n.get('ref') and 'lựa chọn' in (n.get('name') or '').casefold(): found=n['ref']
        for c in n.get('children',[]) or []: walk(c)
    elif isinstance(n,list):
        for x in n: walk(x)
walk(d['data']['tree']); print(found)
PYEOF
)"
[ -z "$ref" ] && { echo "Không thấy nút Lựa chọn trò chuyện."; exit 1; }
f="$(mkreq click "{\"selector\":\"$ref\"}")"; post "$f" >/dev/null; rm -f "$f"
echo "đã mở panel chọn trò chuyện"
# 2. Bấm item "Xoá nhật ký trò chuyện" (panel toggle — thử tối đa 3 lần, mở lại nếu cần)
DEL_JS='(()=>{var els=[...document.querySelectorAll("button")].filter(function(e){return (e.innerText||"").indexOf("Xoá nhật ký")>=0&&e.getBoundingClientRect().width>0});if(!els.length)return "NO-DEL";els[0].click();return "DEL-CLICKED"})()'
OPEN_JS='(()=>{var els=[...document.querySelectorAll("button")].filter(function(e){return (e.innerText||"").indexOf("Lựa chọn")>=0&&e.getBoundingClientRect().width>0});if(!els.length)return "NO-OPEN";els[0].click();return "OPENED"})()'
R="NO-DEL"
for i in 1 2 3; do
  f="$(mkreq evaluate "$DEL_JS")"; R="$(post "$f" | val)"; rm -f "$f"
  [ "$R" = "DEL-CLICKED" ] && break
  sleep 2
  f="$(mkreq evaluate "$OPEN_JS")"; post "$f" >/dev/null; rm -f "$f"
  sleep 2
done
[ "$R" != "DEL-CLICKED" ] && { echo "Không bấm được Xoá nhật ký."; exit 1; }
echo "đã bấm xoá, chờ dialog xác nhận..."
# 3. Dialog xác nhận [Huỷ/Xoá] -> bấm Xoá (retry: click giữa re-render có thể hụt)
sleep 2
CONFIRM_JS='(()=>{var ds=[...document.querySelectorAll("[role=dialog]")];if(!ds.length)return "NO-DLG";var d=ds[ds.length-1];var b=[...d.querySelectorAll("button")].filter(function(x){return (x.innerText||"").trim()==="Xoá"&&x.getBoundingClientRect().width>0});if(!b.length)return "NO-CONFIRM";b[0].click();return "CONFIRMED"})()'
R=""; for i in 1 2 3; do
  f="$(mkreq evaluate "$CONFIRM_JS")"; R="$(post "$f" | val)"; rm -f "$f"
  [ "$R" = "CONFIRMED" ] && break
  sleep 3
done
echo "xác nhận: $R"
[ "$R" != "CONFIRMED" ] && exit 1
sleep 3
PAIRS_JS='(()=>{return "pairs:"+document.querySelectorAll(".chat-message-pair").length})()'
for i in $(seq 1 5); do
  f="$(mkreq evaluate "$PAIRS_JS")"; R="$(post "$f" | val 2>/dev/null)"; rm -f "$f"
  case "$R" in pairs:*) echo "verify: $R"; break;; *) sleep 3;; esac
  [ "$i" = "5" ] && echo "verify: $R (kiểm tra lại tay nếu khác pairs:0)"
done
