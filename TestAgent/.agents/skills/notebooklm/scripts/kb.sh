#!/bin/bash
# kb.sh — thao tác NHANH kimi-webbridge với NotebookLM.
# Mọi file (snapshot, screenshot, request body) lưu TRONG DỰ ÁN, không dùng /tmp.
# Session mặc định: notebooklm-task. Đổi qua env KB_SESSION.
set -u
DAEMON="${KB_DAEMON:-http://127.0.0.1:10086/command}"
SESSION="${KB_SESSION:-notebooklm-task}"
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
EVID="$SKILL_DIR/../evidence"
mkdir -p "$EVID"

~/.kimi-webbridge/bin/kimi-webbridge start >/dev/null 2>&1

post_inline() { # $1 = json body
  curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' -d "$1"
}
post_file() { # $1 = file body (dùng khi value có UTF-8)
  curl -s -X POST "$DAEMON" -H 'Content-Type: application/json' --data-binary "@$1"
}
mkbody() { # $1.. = nội dung json -> in ra path file body trong evidence, tự xóa sau khi dùng
  local f="$EVID/req-$RANDOM$RANDOM.json"
  printf '%s' "$1" > "$f"
  printf '%s' "$f"
}

usage() {
  echo "Dùng: $0 navigate <url> [group_title] | snapshot [file] | click <@e|css> | fill <@e|css> <text...> | shot <tên> | eval <js...> | tabs | conv [file.json]"
}

cmd="${1:-}"; shift || true
case "$cmd" in
  navigate)
    url="${1:?thiếu url}"; title="${2:-NotebookLM}"
    post_inline "{\"action\":\"navigate\",\"args\":{\"url\":\"$url\",\"newTab\":true,\"group_title\":\"$title\"},\"session\":\"$SESSION\"}"; echo ;;
  snapshot)
    out="${1:-$EVID/snap-$(date +%Y%m%d-%H%M%S).json}"
    post_inline "{\"action\":\"snapshot\",\"args\":{},\"session\":\"$SESSION\"}" > "$out"
    python3 - "$out" <<'EOF'
import json,sys,os
d=json.load(open(sys.argv[1])); print('url:',d['data']['url']); print('title:',d['data']['title'])
n=0
def walk(x):
    global n
    if isinstance(x,dict):
        if x.get('ref'): n+=1
        for c in x.get('children',[]) or []: walk(c)
    elif isinstance(x,list):
        for i in x: walk(i)
walk(d['data']['tree']); print('refs:',n)
EOF
    echo "saved: $out" ;;
  click)
    sel="${1:?thiếu selector}"; f="$(mkbody "{\"action\":\"click\",\"args\":{\"selector\":\"$sel\"},\"session\":\"$SESSION\"}")"
    post_file "$f"; echo; rm -f "$f" ;;
  fill)
    sel="${1:?thiếu selector}"; shift; val="$*"
    esc_val=$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1]))' "$val")
    f="$(mkbody "{\"action\":\"fill\",\"args\":{\"selector\":\"$sel\",\"value\":$esc_val},\"session\":\"$SESSION\"}")"
    post_file "$f"; echo; rm -f "$f" ;;
  shot)
    name="${1:?thiếu tên}"; path="$EVID/${name}.jpg"
    f="$(mkbody "{\"action\":\"screenshot\",\"args\":{\"format\":\"jpeg\",\"quality\":50,\"path\":\"$path\"},\"session\":\"$SESSION\"}")"
    post_file "$f"; echo; rm -f "$f" ;;
  eval)
    code="$*"
    esc=$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1]))' "$code")
    f="$(mkbody "{\"action\":\"evaluate\",\"args\":{\"code\":$esc},\"session\":\"$SESSION\"}")"
    post_file "$f" | head -c 2000; echo; rm -f "$f" ;;
  tabs)
    post_inline "{\"action\":\"list_tabs\",\"args\":{},\"session\":\"$SESSION\"}"; echo ;;
  conv)
    # Xuất toàn bộ hội thoại (queries + answers + citations) ra JSON, không dùng ảnh.
    out="${1:-$EVID/conversation-$(date +%Y%m%d-%H%M%S).json}"
    f="$EVID/req-$RANDOM$RANDOM.json"
    python3 - "$f" <<'PYEOF'
import json,sys,os
js = "(()=>{const ps=[...document.querySelectorAll('.chat-message-pair')];return JSON.stringify(ps.map((p,i)=>{const ms=[...p.querySelectorAll('chat-message.individual-message')];return{q:ms[0]?ms[0].innerText.replace(/\\s+/g,' '):'',a:ms[1]?ms[1].innerText.replace(/\\s+/g,' '):'',cites:[...p.querySelectorAll('button')].map(b=>(b.innerText||'').trim()).filter(t=>/^\\d+$/.test(t))};}))})()"
json.dump({"action":"evaluate","args":{"code":js},"session":os.environ.get("KB_SESSION","notebooklm-task")}, open(sys.argv[1],'w'))
PYEOF
    post_file "$f" > "$out.tmp"; rm -f "$f"
    python3 - "$out.tmp" "$out" <<'PYEOF'
import json,sys,os
d=json.load(open(sys.argv[1])); arr=json.loads(d['data']['value'])
json.dump({'turns':[{'i':i,'query':t['q'],'answer':t['a'],'citations':t['cites']} for i,t in enumerate(arr)]}, open(sys.argv[2],'w'), ensure_ascii=False)
PYEOF
    rm -f "$out.tmp"
    python3 -c "import json; d=json.load(open('$out')); print('turns:',len(d['turns']),'saved: $out')" ;;
  *) usage; exit 1 ;;
esac
