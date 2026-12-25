import fnmatch

# 가상 규칙: 거부 -> 확인 -> 허용 순서로 검사
RULES = {
    "deny":  ["rm -rf *", "git push --force*", "cat .env*"],
    "ask":   ["git push*", "pip install *"],
    "allow": ["pytest -q", "git status", "git diff"],
}

def decide(cmd):
    for level in ("deny", "ask", "allow"):
        for pat in RULES[level]:
            if fnmatch.fnmatch(cmd, pat):
                return level
    return "ask"   # 규칙에 없으면 사람에게 묻는다

for cmd in ["pytest -q", "git push origin main",
            "git push --force origin main",
            "cat .env", "curl http://x.example"]:
    print(f"{decide(cmd):5} | {cmd}")