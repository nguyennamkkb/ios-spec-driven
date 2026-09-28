#!/bin/bash
# kb-home.sh — thao tác TOÀN BỘ màn hình chính NotebookLM (https://notebook.google.com).
# Dùng (từ gốc dự án):
#   .agents/skills/notebooklm/scripts/kb-home.sh list [file.json]
#       Liệt kê sổ tay: STT | tên | ngày · số nguồn. Kèm file.json -> lưu JSON danh sách.
#   .agents/skills/notebooklm/scripts/kb-home.sh count
#       Chỉ in tổng số sổ tay.
#   .agents/skills/notebooklm/scripts/kb-home.sh open <tên-gần-đúng|STT>
#       Mở sổ tay (click card, cùng tab). Ví dụ: open mood | open 2
#   .agents/skills/notebooklm/scripts/kb-home.sh new
#       Bấm "Tạo sổ ghi chú mới". (TẠO DỮ LIỆU MỚI — chỉ chạy khi user yêu cầu.)
#   .agents/skills/notebooklm/scripts/kb-home.sh tab <tên-gần-đúng>
#       Chuyển tab lọc: Tất cả | Sổ ghi chú của tôi | Khám phá | Tuyển tập.
#   .agents/skills/notebooklm/scripts/kb-home.sh search <từ-khóa>
#       Mở thanh tìm kiếm và lọc danh sách (không đổi dữ liệu).
# Env: KB_SESSION (mặc định notebooklm-task). File tạm req-*.json trong evidence/, tự xóa.
set -u
DAEMON="${KB_DAEMON:-http://127.0.0.1:10086/command}"
SESSION="${KB_SESSION:-notebooklm-task}"
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
EVID="$SKILL_DIR/../evidence"
mkdir -p "$EVID"

post() { # $1 = file body -> stdout đáp daemon
  curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' --data-binary "@$1"
}
mkbody() { # $1 = action, $2 = args-json -> in path file body
  local f="$EVID/req-$RANDOM$RANDOM.json"
  python3 - "$f" "$1" "$2" <<'PYEOF'
import json,sys,os
json.dump({"action":sys.argv[2],"args":json.loads(sys.argv[3]),"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
  printf '%s' "$f"
}
snap() { # $1 = file out -> snapshot tab hiện tại vào file
  local f; f="$(mkbody snapshot '{}')"
  post "$f" > "$1"; rm -f "$f"
}
click_ref() { # $1 = @e ref -> click, in gọn kết quả
  local f out; f="$(mkbody click "{\"selector\":\"$1\"}")"
  out="$(post "$f")"; rm -f "$f"
  printf '%s' "$out" | python3 -c 'import json,sys; d=json.load(sys.stdin); print("OK" if d.get("ok") and d.get("data",{}).get("success") else "FAIL:"+json.dumps(d)[:200])'
}
cards_json() { # $1 = snapshot file -> stdout JSON list sổ tay [{i,name,desc,ref,mine}]
  python3 - "$1" <<'PYEOF'
import json,sys,re,os
d=json.load(open(sys.argv[1])); out=[]; section=''
def walk(n):
    global section
    if isinstance(n,dict):
        if n.get('role')=='heading' and n.get('name'): section=n['name']
        if n.get('role')=='link' and n.get('name') and re.search(r'\d+ nguồn',(n.get('description') or '')):
            desc=n.get('description') or ''
            out.append({'name':n['name'],'desc':desc,'ref':n.get('ref',''),
                        'mine':'công khai' not in desc.casefold(),
                        'section':section})
        for c in n.get('children',[]) or []: walk(c)
    elif isinstance(n,list):
        for x in n: walk(x)
walk(d['data']['tree'])
print(json.dumps([{'i':i+1,**c} for i,c in enumerate(out)], ensure_ascii=False))
PYEOF
}
find_ref() { # $1 = snapshot file, $2 = role, $3 = chuỗi cần khớp (casefold) -> stdout ref đầu tiên
  python3 - "$1" "$2" "$3" <<'PYEOF'
import json,sys,os
d=json.load(open(sys.argv[1])); role=sys.argv[2]; q=sys.argv[3].casefold(); found=''
def walk(n):
    global found
    if found: return
    if isinstance(n,dict):
        if n.get('role')==role and n.get('ref') and q in (n.get('name') or '').casefold(): found=n['ref']
        for c in n.get('children',[]) or []: walk(c)
    elif isinstance(n,list):
        for x in n: walk(x)
walk(d['data']['tree']); print(found)
PYEOF
}

usage() { sed -n '2,17p' "$0"; exit 1; }
cmd="${1:-}"; shift || true
case "$cmd" in
  list)
    S="$EVID/home-$(date +%Y%m%d-%H%M%S).json"; snap "$S"
    CS="$(cards_json "$S")"
    printf '%s' "$CS" | python3 -c '
import json,sys,os
last=None
for c in json.load(sys.stdin):
    tag="CỦA TÔI" if c["mine"] else "KHÁM PHÁ"
    if tag!=last: print("--- "+tag+" ---"); last=tag
    print(str(c["i"]) + ". " + c["name"][:60] + " | " + c["desc"][:40])
'
    if [ $# -ge 1 ]; then printf '%s' "$CS" > "$1"; echo "saved: $1"; fi ;;
  count)
    S="$EVID/home-$(date +%Y%m%d-%H%M%S).json"; snap "$S"
    cards_json "$S" | python3 -c 'import json,sys; cs=json.load(sys.stdin); print("Của tôi:",sum(1 for c in cs if c["mine"]),"| Tổng:",len(cs))' ;;
  open)
    q="${1:?thiếu tên/STT. Ví dụ: open mood | open 2}"
    S="$EVID/home-$(date +%Y%m%d-%H%M%S).json"; snap "$S"
    CS="$(cards_json "$S")"
    if [[ "$q" =~ ^[0-9]+$ ]]; then
      ref="$(python3 - "$q" "$CS" <<'PYEOF'
import json,sys,os
cs=json.loads(sys.argv[2]); n=int(sys.argv[1])
print(next((c["ref"] for c in cs if c["i"]==n),""))
PYEOF
)"
    else
      ref="$(python3 - "$q" "$CS" <<'PYEOF'
import json,sys,os
qq=sys.argv[1].casefold(); cs=json.loads(sys.argv[2])
mine=[c for c in cs if c["mine"]]
print(next((c["ref"] for c in mine if qq in c["name"].casefold()),
      next((c["ref"] for c in cs if qq in c["name"].casefold()),"")))
PYEOF
)"
    fi
    [ -z "$ref" ] && { echo "Không tìm thấy sổ tay khớp '$q'."; exit 1; }
    click_ref "$ref" ;;
  new)
    S="$EVID/home-$(date +%Y%m%d-%H%M%S).json"; snap "$S"
    ref="$(find_ref "$S" button 'tạo sổ ghi chú mới')"
    [ -z "$ref" ] && ref="$(find_ref "$S" button 'tạo mới')"
    [ -z "$ref" ] && { echo "Không thấy nút Tạo mới."; exit 1; }
    click_ref "$ref" ;;
  tab)
    q="${1:?thiếu tên tab. Ví dụ: tab Khám phá}"
    S="$EVID/home-$(date +%Y%m%d-%H%M%S).json"; snap "$S"
    ref="$(find_ref "$S" radio "$q")"
    [ -z "$ref" ] && { echo "Không thấy tab khớp '$q'."; exit 1; }
    click_ref "$ref" ;;
  search)
    q="${1:?thiếu từ khóa. Ví dụ: search mood}"
    S="$EVID/home-$(date +%Y%m%d-%H%M%S).json"; snap "$S"
    ref="$(find_ref "$S" button 'thanh tìm kiếm')"
    [ -z "$ref" ] && { echo "Không thấy nút tìm kiếm."; exit 1; }
    click_ref "$ref" >/dev/null; sleep 2
    f="$EVID/req-$RANDOM$RANDOM.json"
    python3 - "$f" "$q" <<'PYEOF'
import json,sys,os
js = '(()=>{const els=[...document.querySelectorAll("input,textarea")].filter(e=>{const r=e.getBoundingClientRect();return r.width>100&&r.height>0});const norm=s=>(s||"").normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").toLowerCase();const t=els.find(e=>/tim|search/.test(norm(e.placeholder||e.getAttribute("aria-label")||"")))||els[els.length-1];if(!t)return "NO-INPUT";t.focus();t.value=__Q__;t.dispatchEvent(new Event("input",{bubbles:true}));return "FILLED:"+t.tagName})()'
js = js.replace('__Q__', json.dumps(sys.argv[2], ensure_ascii=False))
json.dump({"action":"evaluate","args":{"code":js},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
    post "$f"; echo; rm -f "$f" ;;
  *) usage ;;
esac
