reads = [12000, 8000, 15000]  # 파일 3개 읽기(가상)
summary = 1500                # 하위 에이전트 요약(가상)

direct = sum(reads)
via_sub = summary * len(reads)
print("직접 읽기  주 맥락:", direct)
print("하위 위임  주 맥락:", via_sub)
print("하위 위임  전체 사용:", direct + via_sub)