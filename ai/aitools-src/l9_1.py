import re
pat = re.compile(r"\d{3}-\d{4}-\d{4}")
cases = ["010-1234-5678", "01012345678",
         "010-123-4567", "010-1234-56789"]
for c in cases:
    print(c, "OK" if pat.search(c) else "NO")