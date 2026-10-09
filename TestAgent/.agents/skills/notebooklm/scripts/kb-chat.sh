#!/bin/bash
# kb-chat.sh — làm việc với HỘI THOẠI tối ưu: 1 lệnh = điền + gửi + chờ + trích JSON.
# Dùng (từ gốc dự án): .agents/skills/notebooklm/scripts/kb-chat.sh "câu hỏi..." [file-out.json]
# Env: KB_SESSION (mặc định notebooklm-task), KB_WAIT (giây chờ tối đa, mặc định 150).
# Tab hiện tại phải đang mở 1 notebook. Mọi file tạm trong evidence/, tự xóa.
set -u
DAEMON="${KB_DAEMON:-http://127.0.0.1:10086/command}"
SESSION="${KB_SESSION:-notebooklm-task}"
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
EVID="$SKILL_DIR/../evidence"
mkdir -p "$EVID"
Q="${1:?Thiếu câu hỏi. Dùng: $0 \"câu hỏi...\" [file-out.json]}"
OUT="${2:-$EVID/turn-$(date +%Y%m%d-%H%M%S).json}"
WAIT="${KB_WAIT:-150}"

mkreq() { # $1 = js code -> in path file body
  local f="$EVID/req-$RANDOM$RANDOM.json"
  python3 - "$f" "$1" <<'PYEOF'
import json,sys,os
json.dump({"action":"evaluate","args":{"code":sys.argv[2]},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
  printf '%s' "$f"
}
call() { # $1 = js -> stdout đáp daemon (retry khi rỗng/sai định dạng)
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

PAIRS_JS="document.querySelectorAll('.chat-message-pair').length"
BUSY_JS="(/Đang trả lời|Đang suy nghĩ|Đang tải|Reviewing|Thinking/.test(document.body.innerText))?1:0"

BEFORE="$(call "$PAIRS_JS" | val)"
echo "pairs trước khi gửi: $BEFORE"

SEND_JS='(()=>{const ta=[...document.querySelectorAll("textarea")].find(e=>(e.placeholder||"").includes("Đặt câu hỏi"));if(!ta)return "NO-TA";ta.focus();ta.value=__Q__;ta.dispatchEvent(new Event("input",{bubbles:true}));ta.dispatchEvent(new KeyboardEvent("keydown",{key:"Enter",code:"Enter",keyCode:13,bubbles:true}));return "SENT"})()'
SEND_JS="${SEND_JS//__Q__/$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1], ensure_ascii=False))' "$Q")}"
echo "gửi: $(call "$SEND_JS" | val)"
sleep 6

# Gửi lại nếu ô chat vẫn còn chữ (Enter chưa ăn)
STILL="$(call '(()=>{const ta=[...document.querySelectorAll("textarea")].find(e=>(e.placeholder||"").includes("Đặt câu hỏi"));return ta&&ta.value.length>0?1:0})()' | val)"
if [ "$STILL" = "1" ]; then
  echo "ô chat còn chữ, gửi lại..."
  call "$SEND_JS" >/dev/null; sleep 6
fi

# Chờ: pairs tăng + hết "Đang trả lời", ổn định 2 lần liên tiếp
STABLE=0; ELAPSED=6
while [ "$ELAPSED" -lt "$WAIT" ]; do
  sleep 5; ELAPSED=$((ELAPSED+5))
  R="$(call "(()=>{return ($PAIRS_JS)+'|'+($BUSY_JS)})()" | val)"
  N="${R%%|*}"; B="${R##*|}"
  if [ "$N" -gt "$BEFORE" ] && [ "$B" = "0" ]; then
    STABLE=$((STABLE+1)); [ "$STABLE" -ge 2 ] && break
  else STABLE=0; fi
done
if [ "$STABLE" -lt 2 ]; then echo "HẾT GIỜ CHỜ (${WAIT}s). Kiểm tra tay trên trình duyệt."; exit 1; fi

EXTRACT_JS='(()=>{const ps=[...document.querySelectorAll(".chat-message-pair")];const p=ps[ps.length-1];const ms=[...p.querySelectorAll("chat-message.individual-message")];return JSON.stringify({query:ms[0]?ms[0].innerText.replace(/\s+/g," "):"",answer:ms[1]?ms[1].innerText.replace(/\s+/g," "):"",citations:[...p.querySelectorAll("button")].map(b=>(b.innerText||"").trim()).filter(t=>/^\d+$/.test(t))})})()'
# NOTE: không dùng `call ... | python3 - args <<EOF` (heredoc chiếm stdin, pipe mất tác dụng).
# Luôn qua file trung gian.
call "$EXTRACT_JS" > "$EVID/turn.tmp"
python3 - "$OUT" "$EVID/turn.tmp" <<'PYEOF'
import json,sys,os
d=json.load(open(sys.argv[2])); t=json.loads(d['data']['value'])
json.dump(t, open(sys.argv[1],'w'), ensure_ascii=False)
print('turn mới: answer', len(t['answer']), 'ký tự,', len(t['citations']), 'citations')
print('saved:', sys.argv[1])
PYEOF
rm -f "$EVID/turn.tmp"
