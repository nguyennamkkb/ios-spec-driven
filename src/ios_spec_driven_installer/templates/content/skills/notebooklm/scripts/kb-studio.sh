#!/bin/bash
# kb-studio.sh — GENERATE artifact Studio trong notebook đang mở. 1 lệnh duy nhất.
# Dùng (từ gốc dự án):
#   .agents/skills/notebooklm/scripts/kb-studio.sh gen "<tên-tile>" ["<tên-mẫu>"] [file-out.json]
#   Ví dụ: kb-studio.sh gen "Báo cáo" "Tài liệu tóm tắt"
#          kb-studio.sh gen "Bản đồ tư duy"
# Env: KB_WAIT (giây chờ tối đa, mặc định 600 — video có thể >30 phút, tăng khi cần).
# TỐN QUOTA (report ~10/ngày, audio/video ~3/ngày) — chỉ chạy khi user đồng ý.
# File tạm trong evidence/, tự xóa.
set -u
DAEMON="${KB_DAEMON:-http://127.0.0.1:10086/command}"
SESSION="${KB_SESSION:-notebooklm-task}"
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
EVID="$SKILL_DIR/../evidence"
mkdir -p "$EVID"
WAIT="${KB_WAIT:-600}"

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
click_text() { # $1 = chuỗi trong text (includes) -> CLICKED/NO-BTN
  # Tiles Studio là DIV[role=button] (text kèm prefix icon), KHÔNG phải <button>.
  local f="$EVID/req-$RANDOM$RANDOM.json"
  python3 - "$f" "$1" <<'PYEOF'
import json,sys,os
js='(()=>{const els=[...document.querySelectorAll("button,.studio-panel [role=button]")].filter(b=>b.getBoundingClientRect().width>0&&(b.innerText||"").includes(__Q__));if(!els.length)return "NO-BTN";els[0].click();return "CLICKED:"+els.length})()'
js=js.replace('__Q__', json.dumps(sys.argv[2], ensure_ascii=False))
json.dump({"action":"evaluate","args":{"code":js},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
  post_out="$(curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' --data-binary "@$f")"; rm -f "$f"
  printf '%s' "$post_out" | val
}

cmd="${1:-}"; shift || true
[ "$cmd" = "gen" ] || { sed -n '2,8p' "$0"; exit 1; }
TILE="${1:?Thiếu tên tile. Ví dụ: gen \"Báo cáo\" \"Tài liệu tóm tắt\"}"
TPL=""; OUT="$EVID/studio-$(date +%Y%m%d-%H%M%S).json"
for a in "${2:-}" "${3:-}"; do
  [ -z "$a" ] && continue
  case "$a" in *.json) OUT="$a";; *) TPL="$a";; esac
done

R="$(click_text "$TILE")"; echo "tile: $R"
case "$R" in CLICKED*) ;; *) echo "Không thấy tile '$TILE' (panel Studio có thể đang mở editor ghi chú — collapse trước). Dừng, không poll vô ích."; exit 1;; esac
sleep 4
DLG="$(call '(()=>{const b=document.body.innerText;return ["Tạo sau","Tạo ngay","Đang tải"].filter(t=>b.includes(t)).join(",")})' | val)"
if echo "$DLG" | grep -q "Tạo ngay"; then
  echo "dialog: $(click_text "Tạo ngay")"; sleep 4
fi
if [ -n "$TPL" ]; then
  echo "mẫu: $(click_text "$TPL")"; sleep 4
fi
echo "chờ generate (tối đa ${WAIT}s)..."
ELAPSED=0
while [ "$ELAPSED" -lt "$WAIT" ]; do
  sleep 10; ELAPSED=$((ELAPSED+10))
  ST="$(call '(()=>{const b=document.body.innerText;return (b.includes("Đang tạo")?1:0)})' | val)" || ST=1
  [ "$ST" = "0" ] && break
done
[ "$ST" != "0" ] && { echo "HẾT GIỜ CHỜ. Artifact có thể vẫn đang tạo background."; exit 1; }
sleep 3
call '(()=>{const sp=document.querySelector(".studio-panel");const items=[...sp.querySelectorAll("button")].map(b=>(b.innerText||"").replace(/\s+/g," ").slice(0,90)).filter(t=>t.length>10&&!/Tổng quan|Bản trình bày|Bản đồ|Báo cáo$|Thẻ ghi nhớ|Bài kiểm tra|Bản đồ hoạ|Bảng dữ liệu|Thêm ghi chú/.test(t));return JSON.stringify({artifacts:items.slice(-5)})})()' > "$EVID/st.tmp"
python3 - "$OUT" "$EVID/st.tmp" <<'PYEOF'
import json,sys,os
d=json.load(open(sys.argv[2])); t=json.loads(d['data']['value'])
json.dump(t, open(sys.argv[1],'w'), ensure_ascii=False)
print('saved:', sys.argv[1], '| artifacts:', t.get('artifacts'))
PYEOF
rm -f "$EVID/st.tmp"
