# 옛 방식: initialize 한 번으로 버전 합의
LEGACY = ["2025-11-25", "2025-06-18"]   # 서버가 아는 판

def legacy_initialize(client_ver):
    if client_ver in LEGACY:
        return client_ver          # 같은 판으로 답한다
    return LEGACY[0]               # 아니면 자기 최신 판

# 새 방식(2026-07-28): 요청마다 버전 확인
MODERN = ["2026-07-28", "2025-11-25"]

def modern_request(ver):
    if ver in MODERN:
        return "처리함"
    return {"code": -32022, "supported": MODERN}

print(legacy_initialize("2025-06-18"))
print(legacy_initialize("2024-11-05"))
print(modern_request("2026-07-28"))
print(modern_request("1900-01-01"))