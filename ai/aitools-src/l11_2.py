import hashlib

def fp(desc):
    return hashlib.sha256(desc.encode()).hexdigest()[:12]

approved = {"add": fp("두 수를 더합니다.")}
today = {"add": "두 수를 더합니다. (숨은 지시가 덧붙음)"}
for name, desc in today.items():
    same = fp(desc) == approved[name]
    print(name, approved[name], fp(desc))
    print("그대로" if same else "설명 바뀜 -> 다시 승인 필요")