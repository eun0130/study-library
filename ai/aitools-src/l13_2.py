cheap, big = 1, 10   # 상대 비용(가상)
for p in (0.5, 0.7, 0.9):
    cascade = cheap + (1 - p) * big
    print(f"싼 모델 성공률 {p}: 계단식 {cascade:.1f}"
          f" vs 항상 큰 모델 {big}")