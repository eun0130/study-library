"""MLOps 그림 장: 생성 그림 + 개수·비율·모양이 뜻인 칸은 직접 그린다."""
import random
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY


def hundred(blue, light):  # 10 x 10 사람 점: 앞에서부터 진한 색, 옅은 색, 흰색
    def f(d, k):
        for i in range(100): dot(d, k, 30 + i % 10 * 20, 30 + i // 10 * 20, 7, DEEP if i < blue else BLUE if i < blue + light else "white")
    return f


def hbars(vals, top, fills=None):  # 왼쪽 맞춤 막대
    def f(d, k):
        h = 200 / len(vals)
        for i, v in enumerate(vals): rect(d, k, 24, 24 + i * h, 24 + 192 * v / top, 24 + i * h + h * .62, (fills or [BLUE] * 9)[i])
        line(d, k, 24, 14, 24, 226)
    return f


def vbars(vals, top, fills, w=26):
    def f(d, k):
        line(d, k, 24, 208, 216, 208); s = 192 / len(vals)
        for i, (v, c) in enumerate(zip(vals, fills)): rect(d, k, 24 + s * (i + .5) - w, 208 - 180 * v / top, 24 + s * (i + .5) + w, 208, c)
    return f


def funnel(d, k):  # 100 -> 60 -> 48 -> 24 -> 12
    for i, v in enumerate((100, 60, 48, 24, 12)):
        rect(d, k, 120 - v, 22 + i * 41, 120 + v, 50 + i * 41, DEEP if i == 4 else BLUE)
        if i < 4: arrow(d, k, 120, 52 + i * 41, 120, 55 + i * 41)


def cells50(d, k):  # 1000건 중 20건 = 50칸 중 1칸
    for i in range(50):
        x, y = 20 + i % 10 * 20, 70 + i // 10 * 20; rect(d, k, x, y, x + 20, y + 20, "white" if i == 33 else BLUE)
    d.rectangle((78 * k, 128 * k, 102 * k, 152 * k), None, DEEP, 4 * k)


def shape(d, k, x, y, a):
    if a: dot(d, k, x, y, 11, BLUE)
    else: rect(d, k, x - 10, y - 10, x + 10, y + 10)


def mapreduce(d, k):  # [a b a] [b a] -> a 3, b 2
    for x0, s in ((20, "aba"), (140, "ba")):
        d.rounded_rectangle((x0 * k, 24 * k, (x0 + 20 + len(s) * 30 - 10) * k, 64 * k), 6 * k, "white", INK, 2 * k)
        for i, c in enumerate(s): shape(d, k, x0 + 20 + i * 30, 44, c == "a")
    arrow(d, k, 70, 74, 70, 104); arrow(d, k, 170, 74, 170, 104); line(d, k, 90, 74, 146, 102, w=2); line(d, k, 150, 74, 94, 102, w=2)
    for x, n, a in ((70, 3, 1), (170, 2, 0)):
        for i in range(n): shape(d, k, x, 200 - i * 28, a)
        line(d, k, x - 26, 216, x + 26, 216)


def column(d, k):  # 열 10개 중 1개
    for c in range(10):
        for r in range(8): rect(d, k, 20 + c * 20, 40 + r * 20, 40 + c * 20, 60 + r * 20, BLUE if c == 3 else "white")
    d.rectangle((78 * k, 36 * k, 102 * k, 204 * k), None, DEEP, 4 * k)


def layers(d, k):  # 위에서부터 데이터·앱·런타임·OS·서버. 파랑 = 사업자가 관리
    for i, n in enumerate((1, 3, 4)):
        for r in range(5): rect(d, k, 20 + i * 70, 40 + r * 32, 76 + i * 70, 72 + r * 32, BLUE if r >= 5 - n else "white")


def cups(d, k):  # 20 과 30
    for x, v in ((66, 20), (174, 30)):
        rect(d, k, x - 34, 200 - v * 4, x + 34, 200, BLUE)
        line(d, k, x - 34, 50, x - 34, 200, x + 34, 200, x + 34, 50, w=4)
        for t in range(1, 4): line(d, k, x + 20, 200 - t * 40, x + 34, 200 - t * 40, w=2)


def best(d, k):  # 실력 80 둘레로 흩어진 실행 20번의 점수
    R = random.Random(3); Y = lambda v: 120 - (v - 80) * 9
    dash(d, k, 14, 120, 228, 120, f=GREY, n=16)
    vs = [min(max(R.gauss(80, 4), 71), 86) for _ in range(20)]; m = vs.index(max(vs))
    for i, v in enumerate(vs): dot(d, k, 22 + i * 10.4, Y(v), 9 if i == m else 5, BLUE if i == m else "white")
    x, y = 22 + m * 10.4, Y(vs[m]) - 16
    d.polygon([(a * k, b * k) for a, b in ((x - 13, y), (x - 15, y - 16), (x - 6, y - 8), (x, y - 20), (x + 6, y - 8), (x + 15, y - 16), (x + 13, y))], DEEP)


def sixty(d, k):  # 식당 안 60명
    d.rounded_rectangle((44 * k, 40 * k, 196 * k, 200 * k), 8 * k, "white", INK, 3 * k)
    for i in range(60): dot(d, k, 62 + i % 6 * 23, 53 + i // 6 * 15, 5, BLUE)
    arrow(d, k, 8, 120, 34, 120, DEEP); arrow(d, k, 202, 120, 228, 120, DEEP)


def racks(d, k):  # 10대 + 여유 5대
    for i in range(15):
        x, y = 22 + i % 5 * 42, 34 + i // 5 * 62; rect(d, k, x, y, x + 30, y + 46, BLUE if i < 10 else "white")
        for t in (12, 23, 34): line(d, k, x + 6, y + t, x + 24, y + t, w=2)


def psi(d, k):
    line(d, k, 14, 204, 226, 204)
    for i, (e, a) in enumerate(((.5, .3), (.3, .3), (.2, .4))):
        x = 24 + i * 70; rect(d, k, x, 204 - e * 330, x + 26, 204); rect(d, k, x + 26, 204 - a * 330, x + 52, 204, BLUE)


def ks(d, k):  # 누적 .5 .8 1 / .3 .6 1
    X, Y = lambda i: 24 + i * 64, lambda v: 208 - v * 170
    line(d, k, 24, 24, 24, 208, 222, 208)
    for vs, c in (((.5, .8, 1), INK), ((.3, .6, 1), DEEP)):
        p = [X(0), Y(0)]
        for i, v in enumerate(vs): p += [X(i), Y(v), X(i + 1), Y(v)]
        line(d, k, *p, w=4, f=c)
    x = X(.5); rect(d, k, x - 7, Y(.5) + 3, x + 7, Y(.3) - 3, BLUE)


def windows(d, k):  # 하루치(회색)는 출렁, 한 달 평균(파랑)은 늦게 내려간다
    R = random.Random(8); v = [(90 if i < 45 else 70) + R.gauss(0, 3) for i in range(80)]
    X, Y = lambda i: 14 + (i - 30) * 4.3, lambda s: 200 - (s - 62) * 5
    dash(d, k, 14, Y(85), 228, Y(85), f="#d98880", n=16)
    line(d, k, *[c for i in range(30, 80) for c in (X(i), Y(v[i]))], w=2, f="#8a8a8a")
    line(d, k, *[c for i in range(30, 80) for c in (X(i), Y(sum(v[i - 29:i + 1]) / 30))], w=5, f=DEEP)


def schools(d, k):
    vbars((86, 84, 88, 52), 100, ("white", "white", "white", BLUE), 17)(d, k)
    dash(d, k, 24, 208 - 180 * .775, 222, 208 - 180 * .775, f=DEEP, n=14)


def picked(groups, cols=10):  # [(전체, 칠할 수)] 위아래 두 묶음
    def f(d, k):
        y = 30
        for n, b in groups:
            r = -(-n // cols); d.rounded_rectangle((10 * k, (y - 16) * k, 230 * k, (y + (r - 1) * 21 + 16) * k), 8 * k, None, INK, 2 * k)
            for i in range(n): dot(d, k, 26 + i % cols * 21, y + i // cols * 21, 7, BLUE if i < b else "white")
            y += r * 21 + 32
    return f


def cross(d, k):  # 점수 1 -> -1
    X = lambda s: 120 + s * 60
    line(d, k, 14, 140, 226, 140); dash(d, k, 120, 60, 120, 200, f=GREY, w=3)
    dot(d, k, X(1), 140, 12, "white"); dot(d, k, X(-1), 140, 12, BLUE)
    d.arc((X(-1) * k, 66 * k, X(1) * k, 194 * k), 200, 340, DEEP, 4 * k)
    d.polygon([(a * k, b * k) for a, b in ((X(-1) + 1, 126), (X(-1) - 5, 106), (X(-1) + 15, 112))], DEEP)


def noise(d, k):  # 왼쪽: 제멋대로 16걸음은 제자리 근처, 오른쪽: 같은 쪽 16걸음
    s = [1, -1, -1, 1, 1, 1, -1, 1, -1, -1, 1, 1, -1, 1, 1, -1]; y = 206; p = [30, y]
    for i, v in enumerate(s): y -= v * 11; p += [30 + (i + 1) * 5, y]
    line(d, k, *p, w=3, f="#8a8a8a"); dot(d, k, p[-2], p[-1], 7, "white")
    line(d, k, 144, 206, 224, 206 - 16 * 11, w=5, f=DEEP); dot(d, k, 224, 30, 9, BLUE); dot(d, k, 30, 206, 5); dot(d, k, 144, 206, 5)
    line(d, k, 14, 226, 118, 226); line(d, k, 130, 226, 232, 226)


def bigger(d, k):  # 고정액과 매출 비율, 큰 쪽(파랑)이 상한: 두 회사
    line(d, k, 14, 208, 226, 208)
    for x, a, b in ((34, 35, 21), (134, 35, 140)):
        rect(d, k, x, 208 - a * 1.25, x + 32, 208, BLUE if a > b else "white"); rect(d, k, x + 36, 208 - b * 1.25, x + 68, 208, BLUE if b > a else "white")


def limit(d, k):  # max(고정액, 7%)
    line(d, k, 24, 20, 24, 212, 224, 212)
    dash(d, k, 24, 212, 110, 140, f=GREY, w=3); dash(d, k, 110, 140, 220, 140, f=GREY, w=3)
    line(d, k, 24, 140, 110, 140, 220, 48, w=5, f=DEEP); dot(d, k, 110, 140, 9, BLUE)


def pair(a, b):
    o = Image.new("RGB", (C, C), "white")
    for t, x in ((a, 2), (b, 122)): o.paste(t.resize((116, 116), Image.LANCZOS), (x, 62))
    ImageDraw.Draw(o).line((120, 50, 120, 190), GREY, 1); return o



def bus(t):
    """버스와 검사관 둘은 위로 올리고, 장난감 차는 줄 아래에 홀로 둔다"""
    toy = t.crop((88, 200, 146, 238)); ImageDraw.Draw(t).rectangle((88, 200, 146, 239), "white")
    o = Image.new("RGB", (C, C), "white"); o.paste(t.crop((0, 49, C, C)), (0, 0)); o.paste(toy, (91, 199))
    ImageDraw.Draw(o).line((0, 192, C, 192), GREY, 2); return o


def plain(t):  # 아래 세 접시의 파란 음식을 흰색으로
    k = 4; o = t.resize((C * k, C * k), Image.LANCZOS); d = ImageDraw.Draw(o)
    for x, y in ((33.5, 199.5), (122.5, 197.5), (206.5, 194.5)):
        d.ellipse([v * k for v in (x - 15, y - 5.5, x + 15, y + 5.5)], "white", "#222", 5)
    return o.resize((C, C), Image.LANCZOS)


def swap(t):  # 세 장면 중 둘째(내 데이터)와 셋째(로봇)를 바꾼다
    o = Image.new("RGB", (C, C), "white"); o.paste(t.crop((0, 0, 76, C)), (0, 0)); o.paste(t.crop((158, 0, C, C)), (76, 0))
    o.paste(t.crop((77, 0, 154, C)), (163, 0)); ImageDraw.Draw(o).line((160, 44, 160, 210), "#222", 2); return o


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"mlops-{n}")) for n in range(1, 5))
    for i, f in ((2, hundred(0, 5)), (4, hundred(20, 20)), (7, funnel), (10, cells50), (18, mapreduce), (21, column)): a[i] = draw(f)
    a[11], a[23] = e[10], e[11]
    for i, f in ((2, layers), (11, cups), (15, best), (17, sixty), (20, racks)): b[i] = draw(f)
    b[5] = pies([(66, 120, 50, 12, 12), (176, 120, 50, 12, 1)])                                 # 24시간 과 2시간
    for i, f in ((2, psi), (3, ks), (6, vbars((1, 2), 2.1, ("white", BLUE))), (7, windows), (8, schools), (9, picked([(20, 10), (20, 6)])),
                 (11, picked([(40, 30), (20, 15)])), (12, vbars((42, 31), 50, ("white", BLUE))), (14, vbars((.8, 34.7), 36, ("white", BLUE))),
                 (19, cross), (23, noise)): c[i] = draw(f)
    c[18] = pair(e[18], e[19])
    e[2], e[7] = draw(bigger), draw(limit)
    e[0], b[16], b[4] = bus(e[0]), plain(b[16]), swap(b[4])
    for n, t in (("mlops-1", a), ("mlops-2", b), ("mlops-3", c), ("mlops-4", e[:8])): save(n, t)
