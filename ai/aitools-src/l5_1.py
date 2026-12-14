import json

msgs = [
    '{"jsonrpc":"2.0","id":1,"method":"tools/list"}',
    '{"jsonrpc":"2.0","id":1,"result":{"tools":[]}}',
    '{"jsonrpc":"2.0","method":"notifications/cancelled"}',
    '{"jsonrpc":"2.0","id":2,"error":{"code":-32601,'
    '"message":"Method not found"}}',
]

def kind(m):
    if "method" in m:
        return "요청" if "id" in m else "알림"
    if "result" in m:
        return "성공 응답"
    if "error" in m:
        return "오류 응답"
    return "알 수 없음"

for line in msgs:
    m = json.loads(line)
    print(m.get("id", "-"), kind(m))