import json

TOOLS = [{
    "name": "add",
    "description": "두 정수를 더한다",
    "inputSchema": {
        "type": "object",
        "properties": {"a": {"type": "integer"},
                       "b": {"type": "integer"}},
        "required": ["a", "b"]}}]

class RpcError(Exception):
    def __init__(self, code, message):
        self.code, self.message = code, message

def text(t, err=False):
    return {"resultType": "complete", "isError": err,
            "content": [{"type": "text", "text": t}]}

def tools_list(params):
    return {"resultType": "complete", "tools": TOOLS,
            "ttlMs": 300000, "cacheScope": "public"}

def tools_call(params):
    if params.get("name") != "add":
        raise RpcError(-32602, "Unknown tool")
    args = params.get("arguments", {})
    a, b = args.get("a"), args.get("b")
    if type(a) is not int or type(b) is not int:
        return text("a, b는 정수여야 합니다", err=True)
    return text(str(a + b))

METHODS = {"tools/list": tools_list,
           "tools/call": tools_call}

def handle(line):
    try:
        msg = json.loads(line)
    except json.JSONDecodeError:
        return {"jsonrpc": "2.0", "id": None,
                "error": {"code": -32700,
                          "message": "Parse error"}}
    if "id" not in msg:          # 알림: 답하지 않는다
        return None
    rid = msg["id"]
    fn = METHODS.get(msg.get("method"))
    if fn is None:
        return {"jsonrpc": "2.0", "id": rid,
                "error": {"code": -32601,
                          "message": "Method not found"}}
    try:
        res = fn(msg.get("params", {}))
    except RpcError as e:
        return {"jsonrpc": "2.0", "id": rid,
                "error": {"code": e.code,
                          "message": e.message}}
    return {"jsonrpc": "2.0", "id": rid, "result": res}

def serve(lines):
    for line in lines:
        out = handle(line)
        if out is not None:
            print(json.dumps(out, ensure_ascii=False,
                             separators=(",", ":")))

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "stdin":
        serve(sys.stdin)
    else:
        serve([
          '{"jsonrpc":"2.0","id":1,"method":"tools/list"}',
          '{"jsonrpc":"2.0","id":2,"method":"tools/call",'
          '"params":{"name":"add",'
          '"arguments":{"a":2,"b":3}}}',
        ])