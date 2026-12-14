w = {"정확": 3, "출처": 2, "속도": 1}
cases = {
    "A": {"정확": 4, "출처": 2, "속도": 5},
    "B": {"정확": 5, "출처": 4, "속도": 2},
    "C": {"정확": 3, "출처": 5, "속도": 4},
}
tot = sum(w.values())
for n, s in cases.items():
    v = sum(w[k] * s[k] for k in w) / tot
    print(n, round(v, 2))
w["속도"] = 4
tot = sum(w.values())
best = max(cases, key=lambda n: sum(w[k] * cases[n][k] for k in w))
print("속도 가중 4 ->", best)