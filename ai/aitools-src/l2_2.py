WIN = 1500               # 컨텍스트 창(가상)
SYS, NEW, ANS = 800, 60, 200
turns = [300] * 6        # 지난 6턴, 턴마다 300
budget = WIN - SYS - NEW - ANS
kept = []
for i in range(len(turns) - 1, -1, -1):
    if turns[i] > budget:
        break
    budget -= turns[i]
    kept.append(i + 1)
print("남긴 턴", sorted(kept), "여유", budget)