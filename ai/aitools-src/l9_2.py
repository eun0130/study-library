def avg(xs):
    return sum(xs) / len(xs)

tests = [([2, 4], 3), ([5], 5), ([], 0)]
for xs, want in tests:
    try:
        got = avg(xs)
        print(xs, "PASS" if got == want else f"FAIL {got}")
    except Exception as e:
        print(xs, "ERROR", type(e).__name__)