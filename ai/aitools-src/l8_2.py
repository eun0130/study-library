import re

# PDF에서 복사한 표 텍스트(가상). 칸 사이 공백이 들쭉날쭉
raw = """지점   1분기   2분기
서울   1,200   1,350
부산     980   1,020
대구   7 40      810
합계   2,920   3,180"""

rows = []
for line in raw.splitlines()[1:]:
    cells = re.split(r"\s{2,}", line.strip())
    rows.append(cells)
    print(cells)

body = [r for r in rows if r[0] != "합계"]
try:
    q1 = sum(int(r[1].replace(",", "")) for r in body)
    print("1분기 합 =", q1)
except ValueError as e:
    print("숫자 아님:", e)