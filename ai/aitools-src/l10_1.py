evalset = [("1,200원", 1200), ("3만원", 30000),
           ("500", 500), ("2,500 원", 2500),
           ("1.5만원", 15000), ("무료", 0)]

def v1(s):
    d = "".join(ch for ch in s if ch.isdigit())
    return int(d) if d else 0

def v2(s):
    s = s.replace(",", "").replace(" ", "")
    s = s.replace("원", "")
    if s.endswith("만"):
        return int(float(s[:-1]) * 10000)
    return int(s) if s.isdigit() else 0

for f in (v1, v2):
    bad = [x for x, y in evalset if f(x) != y]
    ok = len(evalset) - len(bad)
    print(f.__name__, f"{ok}/{len(evalset)}", bad)