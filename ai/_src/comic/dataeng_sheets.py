"""데이터 엔지니어링 그림 장: 생성 그림 + 개수·비율·순서가 뜻인 칸은 직접 그린다."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY

RED = "#d98880"
PALE = "#e6eef9"


def cross(d, k, x, y, r=9, w=4): line(d, k, x - r, y - r, x + r, y + r, w=w, f=RED); line(d, k, x + r, y - r, x - r, y + r, w=w, f=RED)


def tick(d, k, x, y, r=9): line(d, k, x - r, y, x - r * .2, y + r * .8, x + r, y - r * .8, w=4, f=DEEP)


def paper(d, k, x, y, f="white", w=34, h=42):
    rect(d, k, x - w / 2, y - h / 2, x + w / 2, y + h / 2, f)
    for i in range(3): line(d, k, x - w * .32, y - h * .22 + i * h * .22, x + w * .32, y - h * .22 + i * h * .22, w=1)


def windows(d, k):  # 왼쪽: 20개 한 번에. 오른쪽: 5분 칸 둘에 18개와 2개
    for i in range(20): dot(d, k, 24 + i % 4 * 19, 186 - i // 4 * 19, 7, BLUE)
    line(d, k, 12, 198, 94, 198, w=3); line(d, k, 108, 30, 108, 214, w=1, f=GREY)
    for x0, n in ((120, 18), (184, 2)):
        line(d, k, x0, 60, x0, 198, x0 + 50, 198, x0 + 50, 60, w=3)
        for i in range(n): dot(d, k, x0 + 10 + i % 3 * 15, 188 - i // 3 * 17, 6, BLUE if n == 18 else "white")


def since(d, k):  # 시간 줄 위 주문 셋, 기준선은 첫째 바로 뒤
    line(d, k, 14, 150, 222, 150, w=3); arrow(d, k, 214, 150, 228, 150)
    for x, f in ((44, "white"), (134, BLUE), (196, BLUE)): paper(d, k, x, 104, f, 42, 54); line(d, k, x, 134, x, 158, w=3)
    dash(d, k, 89, 44, 89, 196, w=5, f=DEEP, n=11)


def items(d, k):  # 상품 두 줄은 고르고 광고 한 줄은 뺀다
    for i in range(3):
        y = 34 + i * 64; ad = i == 2
        rect(d, k, 24, y, 172, y + 46, "white" if ad else BLUE); line(d, k, 38, y + 16, 118, y + 16, w=3); line(d, k, 38, y + 31, 90, y + 31, w=3)
        (cross if ad else tick)(d, k, 202, y + 23, 13)


def five(d, k):  # 다섯 줄 중 둘째, 셋째는 틀린 값, 다섯째는 빈칸
    for i in range(5):
        y = 16 + i * 42; bad = i in (1, 2, 4); rect(d, k, 22, y, 88, y + 34); line(d, k, 34, y + 17, 76, y + 17, w=3)
        rect(d, k, 88, y, 172, y + 34, BLUE if i in (0, 3) else "#f3d3ce" if i < 3 else "white")
        if i < 4: line(d, k, 104, y + 17, 156, y + 17, w=3)
        (cross if bad else tick)(d, k, 204, y + 17, 11)


def threequarter(d, k):  # 넷 중 하나가 빈칸
    for i in range(4):
        x = 14 + i * 54
        if i < 3: rect(d, k, x, 92, x + 48, 148, BLUE); line(d, k, x + 12, 120, x + 36, 120, w=4)
        else:
            for a in ((x, 92, x + 48, 92), (x + 48, 92, x + 48, 148), (x + 48, 148, x, 148), (x, 148, x, 92)): dash(d, k, *a, w=3, n=5)


def rare(d, k):  # 6, 3, 1, 1 -> 6, 3, 2
    line(d, k, 8, 190, 108, 190, w=3); line(d, k, 146, 190, 232, 190, w=3); arrow(d, k, 116, 130, 138, 130)
    for x0, v in ((12, (6, 3, 1, 1)), (150, (6, 3, 2))):
        for i, n in enumerate(v):
            for j in range(n): rect(d, k, x0 + i * 25, 188 - (j + 1) * 22, x0 + i * 25 + 20, 188 - j * 22, BLUE if n < 3 else "white")


def jamo(d, k):  # 두 글자 = 여섯 조각
    for x in (62, 134): rect(d, k, x, 28, x + 48, 76, BLUE, 3)
    for i in range(6):
        x = 14 + i * 36; line(d, k, (86 if i < 3 else 158), 80, x + 14, 152, w=2, f=GREY); rect(d, k, x, 154, x + 28, 182, "white", 3)


def shirts(d, k):  # 작은, 중간, 큰 셔츠
    for x, s, f in ((40, .62, "white"), (106, .86, PALE), (188, 1.14, BLUE)):
        P = ((-14, -34), (-34, -22), (-28, -4), (-20, -8), (-20, 34), (20, 34), (20, -8), (28, -4), (34, -22), (14, -34), (0, -26))
        d.polygon([((x + a * s) * k, (164 - (34 - b) * s) * k) for a, b in P], f, INK, 3 * k)
    line(d, k, 14, 170, 228, 170, w=3); arrow(d, k, 24, 200, 214, 200, DEEP)


def twice(d, k):  # 3건 -> 또 넣어 6건
    for i in range(3): paper(d, k, 42, 60 + i * 56, BLUE)
    arrow(d, k, 74, 116, 112, 116)
    for i in range(6): paper(d, k, 148 + i // 3 * 46, 60 + i % 3 * 56, BLUE if i < 3 else "#f3d3ce")


def allornone(d, k):  # 셋 다 들어갔거나, 셋 다 비었거나
    line(d, k, 14, 120, 226, 120, w=1, f=GREY)
    for i in range(3):
        x = 20 + i * 54; rect(d, k, x, 40, x + 44, 84, BLUE, 3)
        for a in ((x, 156, x + 44, 156), (x + 44, 156, x + 44, 200), (x + 44, 200, x, 200), (x, 200, x, 156)): dash(d, k, *a, w=3, n=5)
    tick(d, k, 206, 62, 14); line(d, k, 194, 178, 218, 178, w=5)


def fourrows(d, k):  # 읽은 4 = 적재 3 + 버린 1
    for i in range(4): paper(d, k, 36, 36 + i * 54, PALE)
    arrow(d, k, 66, 96, 122, 80); arrow(d, k, 66, 170, 122, 190)
    for i in range(3): paper(d, k, 148 + i * 34, 76, BLUE, 28, 40)
    paper(d, k, 150, 190, "#f3d3ce"); cross(d, k, 192, 190, 12)


def dag(d, k):  # 읽기, 변환, 적재, 그리고 둘로 갈라짐
    for a in ((40, 120, 66, 120), (98, 120, 124, 120), (154, 110, 184, 72), (154, 130, 184, 168)): arrow(d, k, *a)
    for x, y, f in ((24, 120, "white"), (82, 120, "white"), (140, 120, "white"), (204, 60, BLUE), (204, 180, BLUE)): dot(d, k, x, y, 16, f)


def seven(d, k):  # 고친 하루(위)와 다시 돌릴 7일(아래)
    for i in range(9):
        x = 12 + i * 24.5; rect(d, k, x, 44, x + 20, 72, DEEP if i == 1 else "white")
        rect(d, k, x, 160, x + 20, 188, BLUE if 1 <= i <= 7 else "white")
        if 1 <= i <= 7: line(d, k, 46.5, 74, x + 10, 154, w=2, f=GREY if i > 1 else DEEP)


def star(d, k):  # 가운데 장부, 둘레에 표 셋
    for x, y in ((120, 34), (38, 194), (202, 194)):
        line(d, k, 120, 122, x, y, w=3); rect(d, k, x - 28, y - 20, x + 28, y + 20); rect(d, k, x - 28, y - 20, x + 28, y - 9, GREY); line(d, k, x - 28, y + 6, x + 28, y + 6, w=1)
    rect(d, k, 78, 84, 162, 162, BLUE, 3)
    for y in (100, 116, 131, 146): line(d, k, 78, y, 162, y, w=2)
    line(d, k, 120, 84, 120, 162, w=2)


def sales(d, k):  # 10000, 1500 / 3000
    line(d, k, 18, 204, 224, 204, w=3)
    for x, v, f in ((30, 10000, BLUE), (80, 1500, "white"), (164, 3000, BLUE)): rect(d, k, x, 204 - v * .0168, x + 42, 204, f)
    dash(d, k, 143, 30, 143, 204, f=GREY, n=10)


def tencols(d, k):  # 열 10개 중 2개
    for i in range(10): rect(d, k, 20 + i * 20, 40, 40 + i * 20, 200, BLUE if i in (2, 6) else "white")
    for y in (72, 104, 136, 168): line(d, k, 20, y, 220, y, w=1, f=GREY)


def widths(d, k):  # 100바이트 한 줄: 4, 4, 4, 4, 84
    x = 14; m = 2.12
    for v, f in ((4, "white"), (4, "white"), (4, "white"), (4, DEEP), (84, PALE)): rect(d, k, x, 86, x + v * m, 154, f); x += v * m
    x = 14 + 14 * m; arrow(d, k, x, 40, x, 76, DEEP)
    for y in (104, 120, 136): line(d, k, 66, y, 206, y, w=2, f=GREY)


def boundary(d, k):  # 10, 20, 30 까지만. 오늘 40은 뺀다
    line(d, k, 14, 204, 228, 204, w=3)
    for i, v in enumerate((10, 20, 30, 40)): rect(d, k, 22 + i * 52, 204 - v * 4, 60 + i * 52, 204, BLUE if i < 3 else "white")
    dash(d, k, 171, 24, 171, 214, w=4, f=DEEP, n=12); cross(d, k, 197, 24, 10)


def six(d, k):  # 문서 여섯 중 첫째와 다섯째만 통과
    for i in range(6):
        x, y = 50 + i % 3 * 70, 70 + i // 3 * 100; ok = i in (0, 4); paper(d, k, x, y, BLUE if ok else "white", 48, 62)
        (tick if ok else cross)(d, k, x + 20, y + 36, 9)


def overlap(d, k):  # 20자씩, 5자 겹침
    u = 5.8
    rect(d, k, 20, 36, 20 + 35 * u, 62, PALE)
    for i in range(2): x = 20 + i * 15 * u; rect(d, k, x, 104 + i * 54, x + 20 * u, 134 + i * 54, BLUE); rect(d, k, 20 + 15 * u, 104 + i * 54, 20 + 20 * u, 134 + i * 54, DEEP)
    for x in (20 + 15 * u, 20 + 20 * u): dash(d, k, x, 26, x, 204, f=INK, n=14)


def shrink(d, k):  # 45,000 : 570 (넓이의 비 약 79 : 1)
    rect(d, k, 12, 30, 178, 196, PALE, 3); s = 166 / (45000 / 570) ** .5
    arrow(d, k, 184, 160, 202, 180); rect(d, k, 208, 196 - s, 208 + s, 196, DEEP)


def sign(d, k):  # 64칸 중 56칸이 같다
    off = {5, 14, 19, 28, 34, 47, 53, 58}
    for i in range(64): x, y = 24 + i % 8 * 24, 24 + i // 8 * 24; rect(d, k, x, y, x + 24, y + 24, "white" if i in off else BLUE)


def dice(d, k):  # 1부터 6까지 차례로
    at = {1: (4,), 2: (2, 6), 3: (2, 4, 6), 4: (0, 2, 6, 8), 5: (0, 2, 4, 6, 8), 6: (0, 2, 3, 5, 6, 8)}
    for n in range(1, 7):
        x, y = 14 + (n - 1) % 3 * 80, 40 + (n - 1) // 3 * 104; rect(d, k, x, y, x + 54, y + 54, BLUE if n == 1 else "white", 3)
        for p in at[n]: dot(d, k, x + 13 + p % 3 * 14, y + 13 + p // 3 * 14, 4, INK)
        if n % 3: arrow(d, k, x + 58, y + 27, x + 76, y + 27, DEEP)
    line(d, k, 201, 98, 201, 119, 41, 119, w=3, f=DEEP); arrow(d, k, 41, 119, 41, 140, DEEP)


def court():  # 오른쪽 사람의 몸 선이 칸막이에 붙어 있어 칸막이 바로 앞까지 살린다
    im = Image.open(RAW / "dataeng-1.png").convert("RGB").crop((515, 1287, 766, 1529)); im.thumbnail((C - 8, C - 8), Image.LANCZOS)
    o = Image.new("RGB", (C, C), "white"); o.paste(im, ((C - im.width) // 2, (C - im.height) // 2)); return o


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"dataeng-{n}")) for n in range(1, 5))
    for i, f in ((2, windows), (10, since), (13, dice), (18, items)): a[i] = draw(f)
    a[22] = court()
    for i, f in ((2, five), (5, threequarter), (10, rare), (11, jamo), (13, shirts), (18, twice), (20, allornone), (21, fourrows)): b[i] = draw(f)
    for i, f in ((2, dag), (7, seven), (9, star), (10, sales), (12, tencols), (15, widths), (18, boundary)): c[i] = draw(f)
    for i, f in ((2, six), (4, overlap), (6, shrink), (7, sign)): e[i] = draw(f)
    for n, t in (("dataeng-1", a), ("dataeng-2", b), ("dataeng-3", c), ("dataeng-4", e[:8])): save(n, t)
