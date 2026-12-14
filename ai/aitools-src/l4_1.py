for n, m in [(3, 4), (5, 10), (10, 50)]:
    direct = n * m   # 앱마다 도구마다 따로 연결
    std = n + m      # 각자 표준 한 번씩만 구현
    print(f"앱{n} 도구{m}: 직접 {direct}, 표준 {std}")