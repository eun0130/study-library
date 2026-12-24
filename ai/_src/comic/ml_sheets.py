"""머신러닝 그림 장: 생성 그림 + 개수·비율·모양이 뜻인 칸은 직접 그린다."""
import math, random
from sheets import *
RED, DEEP, GREY = "#d98880", "#3b6fb5", "#b8b8b8"
EVEN = [0, 256, 512, 768, 1024]


def grid(name, xs=EVEN, ys=[0, 256, 512, 768, 1024, 1280, 1536]):
    """칸 줄이 고르지 않은 장: 줄 위치를 직접 주고, 모양이 눌리지 않게 흰 여백으로 정사각형을 맞춘다"""
    im = Image.open(RAW / f"{name}.png").convert("RGB"); out = []
    for y0, y1 in zip(ys, ys[1:]):
        for x0, x1 in zip(xs, xs[1:]):
            t = im.crop((x0 + 5, y0 + 5, x1 - 5, y1 - 5)); s = max(t.size)
            q = Image.new("RGB", (s, s), "white"); q.paste(t, ((s - t.width) // 2, (s - t.height) // 2))
            out.append(q.resize((C, C), Image.LANCZOS))
    return out


def dot(d, k, x, y, r=8, f=INK):
    d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), f, INK, 2 * k)


def line(d, k, *p, w=3, f=INK):
    d.line([v * k for v in p], f, w * k, joint="curve")


def dash(d, k, x0, y0, x1, y1, w=2, f=INK, n=9):
    for i in range(n):
        a, b = i / n, (i + .55) / n
        line(d, k, x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b, w=w, f=f)


def arrow(d, k, x0, y0, x1, y1, f=INK):
    line(d, k, x0, y0, x1, y1, f=f); a = math.atan2(y1 - y0, x1 - x0)
    d.polygon([((x1 + 7 * math.cos(a + t)) * k, (y1 + 7 * math.sin(a + t)) * k) for t in (0, 2.3, -2.3)], f)


def rect(d, k, x0, y0, x1, y1, f="white", w=2):
    d.rectangle((x0 * k, y0 * k, x1 * k, y1 * k), f, INK, w * k)


def cups(d, k):  # 1도마다 6잔씩: 6, 12, 18 (새로 는 6잔이 파랑)
    line(d, k, 12, 212, 228, 212)
    for g in range(3):
        for i in range(6 * (g + 1)):
            x, y = 24 + g * 74 + i % 3 * 21, 208 - i // 3 * 31
            line(d, k, x + 1, y - 18, x + 5, y - 27, w=2)
            d.polygon([(a * k, b * k) for a, b in ((x - 8, y - 18), (x + 8, y - 18), (x + 5, y), (x - 5, y))], BLUE if i >= 6 * g else "white", INK, 2 * k)


def firstcut(d, k):  # 1 2 3 4 20 과 4~20 빈틈에 떨어진 칼
    X = lambda v: 12 + v * 10.6
    line(d, k, 12, 170, 230, 170)
    for v in (1, 2, 3, 4, 20): dot(d, k, X(v), 170, 5 if v < 20 else 9, BLUE if v == 20 else "white")
    x = X(12); dash(d, k, x, 136, x, 206, f=DEEP, w=3)
    d.polygon([(a * k, b * k) for a, b in ((x, 134), (x, 62), (x + 22, 62), (x + 22, 112))], "white", INK, 3 * k)
    d.rounded_rectangle(((x + 2) * k, 18 * k, (x + 20) * k, 62 * k), 5 * k, BLUE, INK, 3 * k)


def threshold(d, k):  # 정상 0 1 2 5(흰), 스팸 3 4 6 8(파랑), 기준 3
    X = lambda v: 28 + v * 23
    line(d, k, 14, 140, 226, 140)
    for v in range(9):
        if v != 7: dot(d, k, X(v), 140, 9, BLUE if v in (3, 4, 6, 8) else "white")
    line(d, k, X(2.5), 78, X(2.5), 170, w=4, f=DEEP); arrow(d, k, X(2.5) + 12, 92, X(2.5) + 44, 92, DEEP); arrow(d, k, X(2.5) - 12, 92, X(2.5) - 44, 92, DEEP)


def gap(d, k):  # 외운 학생 100 / 50, 이해한 학생 90 / 85
    line(d, k, 20, 200, 220, 200)
    for x, v, f in ((48, 100, "white"), (84, 50, BLUE), (156, 90, "white"), (192, 85, BLUE)):
        rect(d, k, x - 15, 200 - v * 1.5, x + 15, 200, f)


def folds(d, k):  # 5겹
    for r in range(5):
        for c in range(5): rect(d, k, 30 + c * 36, 34 + r * 36, 62 + c * 36, 60 + r * 36, BLUE if r == c else "white")


def targets(d, k):
    for x, ps in ((62, [(-22, -24), (-14, -30), (-28, -32), (-19, -37)]), (178, [(-34, 8), (26, -28), (12, 34), (-8, -36), (33, 16)])):
        for r in (50, 33, 16): d.ellipse(((x - r) * k, (120 - r) * k, (x + r) * k, (120 + r) * k), "white", INK, 2 * k)
        for a, b in ps: dot(d, k, x + a, 120 + b, 5, DEEP)


def ucurve(d, k):  # 편향² 9(1-w)², 분산 8w², 합
    X, Y = lambda w: 30 + w * 180, lambda e: 200 - e * 17
    line(d, k, 24, 26, 24, 204); line(d, k, 22, 204, 220, 204)
    P = [i / 40 for i in range(41)]
    for f, w, c in ((lambda w: 9 * (1 - w) ** 2, 2, GREY), (lambda w: 8 * w * w, 2, GREY), (lambda w: 9 * (1 - w) ** 2 + 8 * w * w, 4, INK)):
        line(d, k, *[v for w_ in P for v in (X(w_), Y(f(w_)))], w=w, f=c)
    dot(d, k, X(9 / 17), Y(72 / 17), 8, BLUE)


def residuals(d, k):  # 본문 손계산 자료: y = 2.2 + 0.6x
    X, Y = lambda x: 20 + x * 34, lambda y: 226 - y * 34
    line(d, k, X(.3), Y(2.38), X(5.7), Y(5.62))
    for x, y in ((1, 2), (2, 4), (3, 5), (4, 4), (5, 5)):
        line(d, k, X(x), Y(2.2 + .6 * x), X(x), Y(y), w=3, f=DEEP); dot(d, k, X(x), Y(y), 7, BLUE)


def sixty(d, k):  # 10칸 중 6칸
    for i in range(10): rect(d, k, 20 + i * 20, 96, 40 + i * 20, 146, BLUE if i < 6 else "white")


def shrink(d, k):  # 3, 0.4 -> 릿지 1.5, 0.2 / 라쏘 2.5, 0
    for x, a, b in ((44, 3, .4), (120, 1.5, .2), (196, 2.5, 0)):
        line(d, k, x - 30, 200, x + 30, 200)
        rect(d, k, x - 22, 200 - a * 50, x - 4, 200)
        if b: rect(d, k, x + 4, 200 - b * 50, x + 22, 200, BLUE)
        else: line(d, k, x + 7, 180, x + 19, 192, f=DEEP); line(d, k, x + 19, 180, x + 7, 192, f=DEEP)
    line(d, k, 82, 60, 82, 206, w=1, f=GREY)


def patients(d, k):  # 환자 4(파랑), 지목 5(테두리 안) 중 3명 적중
    d.rounded_rectangle((8 * k, 36 * k, 232 * k, 116 * k), 10 * k, None, DEEP, 4 * k)
    for i, f in enumerate("BBBWW" "BWWWW"): person(d, k, 32 + i % 5 * 44, 62 if i < 5 else 150, BLUE if f == "B" else "white")


def panes(d, k):
    for r in (0, 1):
        for c in (0, 1):
            x, y = 40 + c * 82, 40 + r * 82; rect(d, k, x, y, x + 78, y + 78, BLUE if r == c else "white", 3)
            if r == c: line(d, k, x + 24, y + 40, x + 36, y + 53, x + 56, y + 26, w=5)
            else: line(d, k, x + 26, y + 26, x + 52, y + 52, w=5); line(d, k, x + 52, y + 26, x + 26, y + 52, w=5)


def macro(d, k):  # 표본 10, 10, 2 -> 같은 무게
    for i, n in enumerate((10, 10, 2)):
        y, r = 50 + i * 70, 9.5 * math.sqrt(n); f = BLUE if i == 2 else "white"
        dot(d, k, 60, y, r, f); arrow(d, k, 104, y, 136, y); dot(d, k, 186, y, 26, f)


def knn(d, k):  # 본문: R(1,1)(2,1) B(4,4)(5,4)(4,5) Q(3,2). 원은 k=3, k=5 가 닿는 거리
    X, Y = lambda x: 120 + (x - 3) * 30, lambda y: 126 - (y - 2) * 30
    for r in (2.45, 3.4):
        for i in range(0, 360, 12): d.arc(((X(3) - r * 30) * k, (Y(2) - r * 30) * k, (X(3) + r * 30) * k, (Y(2) + r * 30) * k), i, i + 7, GREY, 2 * k)
    for x, y, f in ((1, 1, RED), (2, 1, RED), (4, 4, BLUE), (5, 4, BLUE), (4, 5, BLUE)): dot(d, k, X(x), Y(y), 9, f)
    line(d, k, X(3) - 9, Y(2), X(3) + 9, Y(2), w=4); line(d, k, X(3), Y(2) - 9, X(3), Y(2) + 9, w=4)


def road(d, k):
    line(d, k, 40, 212, 170, 22); line(d, k, 82, 222, 212, 32); dash(d, k, 61, 217, 191, 27, w=2, f=DEEP)
    for x, y in ((94, 133), (40, 120), (70, 70), (36, 60), (110, 44), (28, 170)): dot(d, k, x, y, 8, "white")
    for x, y in ((148, 126), (200, 120), (170, 180), (208, 196), (128, 212), (218, 78)): dot(d, k, x, y, 8, BLUE)


def gini(d, k):  # 6:4 -> 4:0 과 2:4
    def pile(cx, y, n, fs, c):
        d.rounded_rectangle(((cx - c * 12 - 5) * k, (y - 16) * k, (cx + c * 12 + 5) * k, (y + (n - 1) // c * 24 + 16) * k), 8 * k, None, INK, 2 * k)
        for i in range(n): dot(d, k, cx - c * 12 + 12 + i % c * 24, y + i // c * 24, 8, fs[i])
    pile(120, 42, 10, [BLUE, "white", BLUE, BLUE, "white", "white", BLUE, BLUE, "white", BLUE], 5)
    arrow(d, k, 100, 90, 70, 132); arrow(d, k, 140, 90, 170, 132)
    pile(62, 158, 4, [BLUE] * 4, 2); pile(172, 158, 6, [BLUE, "white", "white", "white", BLUE, "white"], 3)


def weights(d, k):  # 0.2 x5 -> 0.5, 0.125 x4
    for y, vs in ((104, [.2] * 5), (214, [.5] + [.125] * 4)):
        line(d, k, 24, y, 216, y)
        for i, v in enumerate(vs): rect(d, k, 32 + i * 37, y - v * 160, 58 + i * 37, y, BLUE if i == 0 else "white")


def forest(d, k):  # 11그루 가운데 8그루가 맞힘(파랑)
    for i in range(11):
        r = 0 if i < 4 else 1 if i < 7 else 2; c = i - (0, 4, 7)[r]; x = (33 if r != 1 else 62) + c * 58; y = 40 + r * 72
        rect(d, k, x - 3, y + 14, x + 3, y + 34); dot(d, k, x, y, 19, "white" if i in (2, 5, 8) else BLUE)


def elbow(d, k):  # SSE 모양: k=3 에서 꺾임
    line(d, k, 26, 24, 26, 208); line(d, k, 24, 208, 222, 208)
    P = [(44, 40), (80, 108), (116, 166), (152, 178), (188, 187), (216, 193)]
    line(d, k, *[v for p in P for v in p])
    for i, (x, y) in enumerate(P): dot(d, k, x, y, 9 if i == 2 else 4, BLUE if i == 2 else INK)


def dbscan(d, k):  # 초승달 둘 + 외톨이 셋
    R = random.Random(2)
    for i in range(17):
        a = math.pi * i / 16
        dot(d, k, 96 - 58 * math.cos(a) + R.uniform(-3, 3), 118 - 58 * math.sin(a) + R.uniform(-3, 3), 6, BLUE)
        dot(d, k, 150 - 58 * math.cos(a) + R.uniform(-3, 3), 126 + 58 * math.sin(a) + R.uniform(-3, 3), 6, "white")
    for x, y in ((212, 40), (28, 206), (214, 92)):
        line(d, k, x - 6, y - 6, x + 6, y + 6); line(d, k, x + 6, y - 6, x - 6, y + 6)


def split(d, k):  # 1 2 6 7 12: 처음 중심(깃발) 1·7 과 1·12
    X = lambda v: 14 + v * 17
    for y, cut, f in ((90, 2, (1, 7)), (196, 3, (1, 12))):
        line(d, k, 14, y, 230, y, w=2)
        for i, v in enumerate((1, 2, 6, 7, 12)): dot(d, k, X(v), y, 8, BLUE if i < cut else "white")
        for v in f:
            line(d, k, X(v), y - 12, X(v), y - 48); d.polygon([(X(v) * k, (y - 48) * k), ((X(v) + 18) * k, (y - 40) * k), (X(v) * k, (y - 32) * k)], DEEP)


def smote(d, k):
    R = random.Random(5)
    for _ in range(300):
        x, y = R.uniform(14, 226), R.uniform(14, 226)
        if y < 82 or (y > 206 and _ % 2): dot(d, k, x, y, 4, "white") if _ % 6 == 0 else None
    A, B = (62, 184), (178, 122); dash(d, k, *A, *B, f=DEEP)
    for p in (A, B): dot(d, k, *p, 11, BLUE)
    x, y = 120, 153; d.ellipse(((x - 12) * k, (y - 12) * k, (x + 12) * k, (y + 12) * k), "white", DEEP, 4 * k)
    line(d, k, x - 5, y, x + 5, y, w=2, f=DEEP); line(d, k, x, y - 5, x, y + 5, w=2, f=DEEP)


def combos(d, k):  # 4 x 5 판 3장 = 60
    for p in range(3):
        for r in range(5):
            for c in range(4): rect(d, k, 12 + p * 76 + c * 16, 78 + r * 16, 28 + p * 76 + c * 16, 94 + r * 16, BLUE if (p, r, c) == (1, 2, 1) else "white")


def lucky(d, k):  # 무작위 60점, 파란 자리는 넓이 5%
    rect(d, k, 20, 20, 220, 220, "white", 3); rect(d, k, 140, 60, 140 + 44.7, 60 + 44.7, BLUE)
    for x, y in LUCKY: dot(d, k, x, y, 3)


R_ = random.Random(1); LUCKY = [(R_.uniform(26, 214), R_.uniform(26, 214)) for _ in range(60)]


def diffs(d, k):  # 10 12 15 19 24 -> 2 3 4 5 -> 1 1 1
    for y, vs, u in ((106, (10, 12, 15, 19, 24), 3.6), (170, (2, 3, 4, 5), 8), (222, (1, 1, 1), 14)):
        x0 = 120 - len(vs) * 17
        for i, v in enumerate(vs): rect(d, k, x0 + i * 34 + 4, y - v * u, x0 + i * 34 + 30, y, BLUE if len(vs) == 3 else "white")


def smooth(d, k):  # y 10 12 15, s 10 11 13
    Y = lambda v: 200 - (v - 9) * 26; xs = (44, 120, 196)
    line(d, k, 24, 216, 220, 216)
    line(d, k, *[v for x, s in zip(xs, (10, 11, 13)) for v in (x, Y(s))], w=4, f=DEEP)
    for x, y, s in zip(xs, (10, 12, 15), (10, 11, 13)):
        dash(d, k, x, Y(y), x, Y(s), n=5); dot(d, k, x, Y(y), 7, "white"); dot(d, k, x, Y(s), 7, BLUE)


def windows(d, k):  # [1~3 -> 4], [1~4 -> 5], [1~5 -> 6]
    for r in range(3):
        for c in range(4 + r): rect(d, k, 18 + c * 34, 48 + r * 50, 48 + c * 34, 78 + r * 50, BLUE if c == 3 + r else "white")
    arrow(d, k, 18, 206, 216, 206)


def isolate(d, k):
    R = random.Random(4)
    for _ in range(26): dot(d, k, R.gauss(76, 22), R.gauss(156, 20), 5, "white")
    rect(d, k, 14, 14, 226, 226, None)
    line(d, k, 146, 14, 146, 226, f=DEEP); line(d, k, 146, 112, 226, 112, f=DEEP); dot(d, k, 190, 60, 10, BLUE)


def eight(d, k):  # 10 중 8
    for i in range(10): dot(d, k, 36 + i % 5 * 42, 96 + i // 5 * 48, 16, BLUE if i < 8 else "white")


def mix(d, k):  # 어려운 환자(파랑) 75% 와 약 23%
    for y, n, up in ((44, 3, 0), (150, 1, 1)):
        for i in range(4): person(d, k, 28 + i * 40, y, BLUE if i < n else "white")
        arrow(d, k, 204, y + (34 if up else -12), 204, y + (-12 if up else 34), DEEP)


if __name__ == "__main__":
    alt = grid("ml-4")
    a = grid("ml-1", ys=[0, 277, 530, 783, 1036, 1273, 1536])
    for i, f in ((7, threshold), (9, gap), (11, folds), (12, targets), (15, ucurve), (17, cups), (18, residuals), (19, sixty), (23, shrink)): a[i] = draw(f)
    a[13], a[22] = alt[9], alt[23]
    b = grid("ml-2")
    for i, f in ((1, patients), (2, panes), (5, macro), (10, knn), (12, road), (20, gini), (21, weights), (23, forest)): b[i] = draw(f)
    b[7] = pies([(62, 120, 48, 6, 3), (178, 120, 48, 6, 4)])                                   # 50% -> 66.7%
    c = grid("ml-3", [5, 258, 511, 764, 1018], [7, 263, 516, 768, 1021, 1274, 1529])
    for i, f in ((2, elbow), (3, dbscan), (7, split), (11, smote), (13, combos), (15, lucky), (17, diffs), (18, smooth), (19, windows), (21, isolate), (23, firstcut)): c[i] = draw(f)
    e = [alt[6], alt[0], alt[1], draw(eight), alt[2], alt[4], alt[5], draw(mix)]
    for n, t in (("ml-1", a), ("ml-2", b), ("ml-3", c), ("ml-4", e)): save(n, t)
