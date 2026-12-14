SYS, USER, BOT = 800, 60, 240  # 토큰 수(가상)
hist, total = 0, 0
for turn in range(1, 6):
    inp = SYS + hist + USER
    total += inp
    print(f"턴{turn} 입력 {inp}")
    hist += USER + BOT
print("입력 합계", total)