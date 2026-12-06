"""Minimal client for the local Autodesk Fusion MCP server (streamable HTTP, JSON-RPC).

Usage:
  python fmcp.py list                      -> tools/list (names, descriptions, schemas)
  python fmcp.py call <tool> <args.json>   -> tools/call with arguments read from a JSON file
  python fmcp.py resources                 -> resources/list
  python fmcp.py script <file.py> [ro]     -> runs a Fusion script (def run(_context: str)); "ro" = read-only
  python fmcp.py ping                      -> exit 0 if Fusion's MCP answers: the check before writing code (no lock)
"""
import json
import os
import sys
import urllib.request

URL = os.environ.get("FUSION_MCP_URL", "http://127.0.0.1:27182/mcp")   # Fusion's own MCP, only while Fusion is open
SESSION_FILE = __file__ + ".session"


def post(payload, session=None, timeout=600):
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    if session:
        headers["MCP-Session-Id"] = session
    req = urllib.request.Request(URL, data=json.dumps(payload).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        sid = r.headers.get("MCP-Session-Id")
        body = r.read().decode("utf-8", "replace")
    if body.startswith("event:") or body.startswith("data:"):
        msgs = [json.loads(l[5:]) for l in body.splitlines() if l.startswith("data:")]
        body_obj = msgs[-1] if msgs else None
    else:
        body_obj = json.loads(body) if body.strip() else None
    return sid, body_obj


def session():
    # Fusion is shared with other projects (rule from Matheus): every caller of this client (fmcp.py,
    # shot*.py, cam_shot.py) goes through here, so no call reaches Fusion without our fusion.lock
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fusion_lock
    if not fusion_lock.held():
        sys.exit("REFUSED: fusion.lock not held by this session; run fusion_lock.py acquire first (or wait)")
    sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                   "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                              "clientInfo": {"name": "claude-code", "version": "1.0"}}})
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
    return sid


def main():
    cmd = sys.argv[1]
    if cmd == "ping":   # pre-flight: is Fusion open with its MCP? Only a TCP connect: no MCP call, so no lock needed
        import socket
        from urllib.parse import urlparse
        u = urlparse(URL)
        try:
            socket.create_connection((u.hostname, u.port or 80), timeout=3).close()
        except OSError as e:
            print("Fusion MCP: DOWN at %s (%s). Open Fusion with its MCP add-in." % (URL, e))
            sys.exit(1)
        print("Fusion MCP: up at %s" % URL)
        sys.exit(0)
    sid = session()
    if cmd == "list":
        _, res = post({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}, sid)
        print(json.dumps(res, indent=1, ensure_ascii=False))
    elif cmd == "resources":
        _, res = post({"jsonrpc": "2.0", "id": 2, "method": "resources/list"}, sid)
        print(json.dumps(res, indent=1, ensure_ascii=False))
    elif cmd == "read":
        _, res = post({"jsonrpc": "2.0", "id": 2, "method": "resources/read", "params": {"uri": sys.argv[2]}}, sid)
        print(json.dumps(res, indent=1, ensure_ascii=False))
    elif cmd == "script":
        with open(sys.argv[2], encoding="utf-8") as f:
            code = f.read()
        obj = {"script": code}
        if len(sys.argv) > 3 and sys.argv[3] == "ro":
            obj["readOnly"] = True
        _, res = post({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                       "params": {"name": "fusion_mcp_execute", "arguments": {"featureType": "script", "object": obj}}}, sid)
        for item in (res or {}).get("result", {}).get("content", []):
            if item.get("type") == "text":
                try:
                    j = json.loads(item["text"])
                    print(j.get("message", "") if isinstance(j, dict) else j)
                    if isinstance(j, dict) and not j.get("success", True):
                        print("ERROR:", json.dumps(j, indent=1, ensure_ascii=False))
                except Exception:
                    print(item["text"])
        if res and "error" in res:
            print(json.dumps(res, indent=1, ensure_ascii=False))
    elif cmd == "call":
        with open(sys.argv[3], encoding="utf-8") as f:
            args = json.load(f)
        _, res = post({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                       "params": {"name": sys.argv[2], "arguments": args}}, sid)
        if res and "result" in res:
            for item in res["result"].get("content", []):
                if item.get("type") == "text":
                    print(item["text"])
                else:
                    print("[" + item.get("type", "?") + " content]")
            if res["result"].get("isError"):
                print("(isError = true)")
        else:
            print(json.dumps(res, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
