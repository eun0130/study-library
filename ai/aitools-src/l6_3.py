import json

# 서버가 stdout 으로 낸 줄들(가상, 짧게 줄임). 둘째 줄이 print 디버그
stdout_lines = [
    '{"jsonrpc":"2.0","id":1,"result":{"tools":[]}}',
    '디버그: add 호출됨',
    '{"jsonrpc":"2.0","id":2,"result":{"content":[]}}',
]

for line in stdout_lines:
    try:
        msg = json.loads(line)
        print("OK  id =", msg["id"])
    except json.JSONDecodeError as e:
        print("깨짐:", line[:12], "->", e.msg)