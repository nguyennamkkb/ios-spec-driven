#!/bin/bash
# kb-note.sh — tạo + điền GHI CHÚ (note) trong notebook đang mở. 1 lệnh duy nhất.
# Dùng (từ gốc dự án):
#   .agents/skills/notebooklm/scripts/kb-note.sh "Tiêu đề" "Nội dung..." [file-out.json]
#   .agents/skills/notebooklm/scripts/kb-note.sh "Tiêu đề" @body.txt [file-out.json]
# Tab hiện tại phải đang mở 1 notebook. File tạm req-*.json trong evidence/, tự xóa.
set -u
DAEMON="${KB_DAEMON:-http://127.0.0.1:10086/command}"
SESSION="${KB_SESSION:-notebooklm-task}"
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
EVID="$SKILL_DIR/../evidence"
mkdir -p "$EVID"
T="${1:?Thiếu tiêu đề}"; B="${2:?Thiếu nội dung (text hoặc @file)}"
OUT="${3:-$EVID/note-$(date +%Y%m%d-%H%M%S).json}"
case "$B" in @*) B="$(cat "${B#@}")";; esac

mkreq() { # $1 = js -> in path file body
  local f="$EVID/req-$RANDOM$RANDOM.json"
  python3 - "$f" "$1" <<'PYEOF'
import json,sys,os
json.dump({"action":"evaluate","args":{"code":sys.argv[2]},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
  printf '%s' "$f"
}
call() { # $1 = js -> stdout value (retry khi đáp sai)
  local f out i ok
  f="$(mkreq "$1")"
  for i in 1 2 3 4 5; do
    out="$(curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' --data-binary "@$f")"
    ok="$(printf '%s' "$out" | python3 -c 'import json,sys; d=json.load(sys.stdin); print("1" if d.get("ok") and "value" in d.get("data",{}) else "0")' 2>/dev/null || echo 0)"
    [ "$ok" = "1" ] && break
    out=""; sleep 3
  done
  rm -f "$f"
  printf '%s' "$out" | python3 -c 'import json,sys; print(json.load(sys.stdin)["data"]["value"])'
}
# NOTE: body text nhúng qua argv + ensure_ascii=False (bash ăn backslash \uXXXX).
# Editor mục tiêu = editor MỚI NHẤT theo index (đếm trước/sau click) vì NotebookLM
# auto-đặt tiêu đề "Ghi chú mới" ngay khi mở — không có trạng thái "ô trống".
FILL_JS_TPL='(()=>{const ts=[...document.querySelectorAll(".note-header__editable-title")];const t=ts[__I__];if(!t)return "NO-EDITOR-IDX";const scope=t.closest("section")||t.parentElement.parentElement;t.focus();t.select();document.execCommand("insertText",false,__T__);const ed=scope.querySelector(".ProseMirror[contenteditable=true]");if(!ed)return "TITLE-OK-NO-ED";ed.focus();document.execCommand("selectAll",false,null);document.execCommand("insertText",false,__B__);return "WROTE"})()'
mkfill() { # $1 = index -> stdout JS đã nhúng T, B
  local js="$FILL_JS_TPL"
  js="${js//__I__/$1}"
  js="${js//__T__/$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1], ensure_ascii=False))' "$T")}"
  js="${js//__B__/$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1], ensure_ascii=False))' "$B")}"
  printf '%s' "$js"
}
VERIFY_TPL='(()=>{const ts=[...document.querySelectorAll(".note-header__editable-title")];const t=ts[__I__];const scope=t?t.closest("section"):null;const ed=scope?scope.querySelector(".ProseMirror[contenteditable=true]"):null;return JSON.stringify({title:t?t.value:null,bodyLen:ed?ed.innerText.length:0,body:ed?ed.innerText.slice(0,300):null})})()'
CNT='(()=>{return document.querySelectorAll(".note-header__editable-title").length})()'
STATE='(()=>{const sp=document.querySelector(".studio-panel");const btns=sp?[...sp.querySelectorAll("button")].filter(b=>b.getBoundingClientRect().width>0):[];const ts=[...document.querySelectorAll(".note-header__editable-title")];return JSON.stringify({tb:btns.some(b=>(b.innerText||"").includes("format_bold"))?1:0,add:btns.some(b=>(b.innerText||"").includes("Thêm ghi chú"))?1:0,n:ts.length})})()'
state() { call "$STATE"; }
st() { printf '%s' "$1" | python3 -c 'import json,sys; print(json.load(sys.stdin)["'"$2"'"])'; }

N="$(call "$CNT")"
LAST="$(call '(()=>{const ts=[...document.querySelectorAll(".note-header__editable-title")];return ts.length?ts[ts.length-1].value:""})')"
ADD_JS='(()=>{const bs=[...document.querySelectorAll("button")].filter(x=>(x.innerText||"").includes("Thêm ghi chú")&&x.getBoundingClientRect().width>0);if(!bs.length)return "NO-BTN";bs[bs.length-1].click();return "CLICKED"})()'
click_add() { # retry vì click giữa lúc panel re-render có thể trả {} lạ
  local r i
  for i in 1 2 3; do
    r="$(call "$ADD_JS")"
    [ "$r" = "CLICKED" ] && { printf '%s' "$r"; return 0; }
    sleep 3
  done
  printf '%s' "$r"; return 1
}
if [ "$N" != "0" ] && [ -n "$LAST" ]; then
  echo "collapse editor cũ..."
  call '(()=>{const b=[...document.querySelectorAll(".studio-panel button")].find(x=>(x.innerText||"").includes("collapse_content"));if(!b)return "NO-COLLAPSE";b.click();return "COLLAPSED"})' >/dev/null
  for i in $(seq 1 10); do
    [ "$(st "$(state)" tb)" = "0" ] && break
    sleep 3
  done
  C0="$(call "$CNT")"
  ADDED=0
  for i in $(seq 1 10); do
    if [ "$(st "$(state)" add)" = "1" ]; then
      echo "bấm Thêm ghi chú: $(click_add)" || { echo "KHÔNG bấm được nút tạo ghi chú."; exit 1; }
      ADDED=1; break
    fi
    sleep 3
  done
  [ "$ADDED" = "0" ] && { echo "Nút Thêm ghi chú không xuất hiện."; exit 1; }
  IDX="$C0"
  for i in $(seq 1 10); do
    N="$(call "$CNT")"
    [ "$N" -gt "$C0" ] && break
    sleep 2
  done
  [ "$N" -le "$C0" ] && { echo "Không thấy editor mới (đếm $C0 -> $N)."; exit 1; }
elif [ "$N" = "0" ]; then
  for i in $(seq 1 10); do
    [ "$(st "$(state)" add)" = "1" ] && break
    sleep 3
  done
  echo "bấm Thêm ghi chú: $(click_add)" || { echo "KHÔNG bấm được nút tạo ghi chú."; exit 1; }
  IDX="0"
  for i in $(seq 1 10); do
    N="$(call "$CNT")"
    [ "$N" != "0" ] && break
    sleep 2
  done
  [ "$N" = "0" ] && { echo "Không mở được editor ghi chú."; exit 1; }
else
  echo "dùng lại editor trống đang mở"
  IDX="$((N-1))"
fi
sleep 3
echo "điền nội dung: $(call "$(mkfill "$IDX")")"
sleep 2
call "${VERIFY_TPL//__I__/$IDX}" > "$OUT.tmp"
python3 - "$OUT" "$OUT.tmp" <<'PYEOF'
import json,sys,os
raw=open(sys.argv[2]).read().strip()
try: t=json.loads(raw)
except Exception: t=json.loads(json.loads(raw))
if isinstance(t,str): t=json.loads(t)
json.dump(t, open(sys.argv[1],'w'), ensure_ascii=False)
print('saved:', sys.argv[1], '| title:', t.get('title'), '| bodyLen:', t.get('bodyLen'))
PYEOF
rm -f "$OUT.tmp"
