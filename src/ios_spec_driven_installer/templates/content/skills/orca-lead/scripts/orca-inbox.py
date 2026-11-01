#!/usr/bin/env python3
"""Wait for or acknowledge the coordinator's Orca inbox, printing a compact view.

  orca-inbox.py wait [--timeout-ms N] [--types worker_done,escalation,question]   (default: every type)
  orca-inbox.py ack <delivery_id>
"""
import json
import subprocess
import sys


def run(args):
    out = subprocess.run(["orca", "orchestration", "check", *args, "--json"], capture_output=True, text=True).stdout
    body = "\n".join(line for line in out.splitlines() if not line.startswith('{"_keepalive"'))
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        print(out.strip()[-2000:])
        sys.exit(1)
    if data.get("ok") is False:
        print(f"[ERROR] {data['error'].get('code')}: {data['error'].get('message')}")
        sys.exit(1)
    return data.get("result", data)


def show(result):
    print(f"[DELIVERY] {result.get('deliveryId')}  timedOut={result.get('timedOut')}  count={result.get('count')}")
    for m in result.get("messages", []):
        payload = json.loads(m.get("payload") or "{}")
        extra = ""
        if m["type"] == "worker_done":
            extra = f" outcome={payload.get('outcome')} files={payload.get('filesModified')}"
        print(f"- {m['created_at']} {m['type']} id={m['id']} dispatch={payload.get('dispatchId')}{extra}")
        print(f"  {m['subject']}: {m['body']}")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("wait", "ack"):
        print(__doc__)
        sys.exit(1)
    if sys.argv[1] == "ack":
        show(run(["--ack", sys.argv[2]]))
        return
    timeout, types = "600000", ""
    rest = sys.argv[2:]
    for flag, value in zip(rest[::2], rest[1::2]):
        if flag == "--timeout-ms":
            timeout = value
        elif flag == "--types":
            types = value
    show(run(["--wait", *(["--types", types] if types else []), "--timeout-ms", timeout]))


if __name__ == "__main__":
    main()
