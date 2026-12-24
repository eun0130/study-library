"""AI 수학 그림 4장. 개수·그래프 모양이 뜻인 칸은 직접 그린다."""
import math
from sheets import *
DK = "#3b6fb5"


def ln(d, k, pts, c=INK, w=3):
    d.line([(x * k, y * k) for x, y in pts], c, int(w * k), joint="curve")


def dot(d, k, x, y, r=6, f=INK):
    d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), f, INK, 2 * k)


def arrow(d, k, x0, y0, x1, y1, c=INK, w=3, h=11):
    a = math.atan2(y1 - y0, x1 - x0)
    ln(d, k, [(x0, y0), (x1 - h * .7 * math.cos(a), y1 - h * .7 * math.sin(a))], c, w)
    d.polygon([(x1 * k, y1 * k)] + [((x1 - h * math.cos(a + s)) * k, (y1 - h * math.sin(a + s)) * k) for s in (-.45, .45)], c)


def axes(d, k, x=36, y=200):
    arrow(d, k, 22, y, 224, y, w=2, h=9); arrow(d, k, x, 220, x, 20, w=2, h=9)


def dash(d, k, x0, y0, x1, y1, c=INK, w=1.5):
    n = max(1, int(math.hypot(x1 - x0, y1 - y0) // 12))
    for i in range(n):
        ln(d, k, [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n), (x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (i + .5) / n)], c, w)


def curve(f, a, b, n=80):
    return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]


def grid(d, k, x, y, rows, cols, s, fill=lambda r, c: "white"):
    for r in range(rows):
        for c in range(cols):
            d.rectangle(((x + c * s) * k, (y + r * s) * k, (x + c * s + s) * k, (y + r * s + s) * k), fill(r, c), INK, 2 * k)


# --- l1
def line2(d, k):  # 두 점을 지나는 기울기 2, 절편 1. 가로세로 눈금이 같아 세로 변이 가로의 2배
    axes(d, k, 66, 206); X = lambda x: 66 + 19 * x; Y = lambda y: 206 - 19 * y
    ln(d, k, [(X(0), Y(1)), (X(4.6), Y(10.2))], DK, 4)
    dash(d, k, X(1), Y(3), X(4), Y(3)); dash(d, k, X(4), Y(3), X(4), Y(9))
    dot(d, k, X(1), Y(3), 7, BLUE); dot(d, k, X(4), Y(9), 7, BLUE); dot(d, k, X(0), Y(1), 5)


def sigmoid(d, k):
    dash(d, k, 20, 60, 220, 60); arrow(d, k, 20, 180, 226, 180, w=2, h=9); arrow(d, k, 120, 205, 120, 30, w=2, h=9)
    ln(d, k, curve(lambda x: 180 - 120 / (1 + math.exp(-(x - 120) / 17)), 20, 220), DK, 5); dot(d, k, 120, 120, 5)


def relu(d, k):
    arrow(d, k, 20, 170, 226, 170, w=2, h=9); arrow(d, k, 120, 210, 120, 30, w=2, h=9)
    ln(d, k, [(24, 170), (120, 170), (212, 78)], DK, 6)


def tent(d, k):  # 꺾인 선들 -> 봉우리
    r = lambda t: max(0, t); fs = (r, lambda x: -2 * r(x - 1), lambda x: r(x - 2)); xs = (-1, 0, 1, 2, 3)
    for f, x0, y0 in zip(fs, (28, 106, 184), (66, 40, 66)):  # x = -1..3, 가로세로 눈금 같음
        ln(d, k, [(x0 + 13 * x, y0 - 13 * f(x)) for x in xs], INK, 3)
    for x in (80, 157):
        ln(d, k, [(x - 5, 50), (x + 5, 50)], INK, 2); ln(d, k, [(x, 45), (x, 55)], INK, 2)
    arrow(d, k, 120, 104, 120, 134, w=3)
    ln(d, k, [(70 + 50 * x, 214 - 50 * sum(f(x) for f in fs)) for x in xs], DK, 6)


# --- l2
def shapes(d, k):
    grid(d, k, 22, 60, 1, 1, 24, lambda r, c: BLUE)
    grid(d, k, 88, 60, 1, 5, 24)
    grid(d, k, 22, 124, 4, 4, 22)
    for o in (16, 8, 0):
        grid(d, k, 132 + o, 132 - o, 4, 4, 20, lambda r, c: BLUE if o == 0 else "white")


def table32(d, k):
    grid(d, k, 98, 42, 3, 2, 52)
    for r in range(3):
        person(d, k, 54, 52 + r * 52)
    for r in range(3):
        for c in range(2):
            ln(d, k, [(112 + c * 52, 68 + r * 52), (136 + c * 52, 68 + r * 52)], DK, 4)


def rowcol(d, k):
    grid(d, k, 74, 60, 4, 3, 38, lambda r, c: BLUE if r == 1 else "white")
    arrow(d, k, 28, 117, 66, 117, DK, 5, 14); arrow(d, k, 131, 20, 131, 54, INK, 3)


def transpose(d, k):
    f = lambda a, b: BLUE if a == 0 else "white"
    grid(d, k, 18, 92, 2, 3, 27, f); arrow(d, k, 108, 119, 140, 119, w=4, h=13); grid(d, k, 154, 78, 3, 2, 27, lambda r, c: f(c, r))


def flatten(d, k):  # 위아래 이웃 두 칸이 긴 줄에서는 멀어진다
    on = lambda i: i in (5, 9)
    grid(d, k, 72, 16, 4, 4, 24, lambda r, c: BLUE if on(r * 4 + c) else "white")
    arrow(d, k, 120, 120, 120, 150, w=4, h=13)
    grid(d, k, 16, 166, 1, 16, 13, lambda r, c: BLUE if on(c) else "white")
    x, y = 16 + 5.5 * 13, 16 + 9.5 * 13
    ln(d, k, [(x, 184), (x, 200), (y, 200), (y, 184)], DK, 3)


# --- l3
def angles(d, k):
    for y, a, b in ((104, 20, 42), (210, 0, 90)):
        for t, c in ((a, DK), (b, INK)):
            r = math.radians(t); arrow(d, k, 72, y, 72 + 92 * math.cos(r), y - 82 * math.sin(r), c, 4, 13)
        d.arc(((72 - 34) * k, (y - 34) * k, (72 + 34) * k, (y + 34) * k), -b, -a, INK, 2 * k)


def taxi(d, k):  # 가로 3, 세로 4
    s, x, y = 44, 52, 28
    grid(d, k, x, y, 4, 3, s)
    ln(d, k, [(x, y + 4 * s), (x + 3 * s, y + 4 * s), (x + 3 * s, y)], INK, 7); ln(d, k, [(x, y + 4 * s), (x + 3 * s, y)], DK, 6)
    dot(d, k, x, y + 4 * s, 8, BLUE); dot(d, k, x + 3 * s, y, 8, BLUE)


# --- l4
def tangent(d, k):
    f = lambda x: 196 - (x - 40) ** 2 / 140
    X0 = 88; axes(d, k)
    ln(d, k, curve(f, 40, 197), INK, 4)
    for x1 in (190, 146):
        m = (f(x1) - f(X0)) / (x1 - X0); ln(d, k, [(X0 - 22, f(X0) - 22 * m), (x1 + 14, f(x1) + 14 * m)], "#8a8a8a", 2); dot(d, k, x1, f(x1), 4, "white")
    m = -2 * (X0 - 40) / 140; ln(d, k, [(X0 - 48, f(X0) - 48 * m), (X0 + 128, f(X0) + 128 * m)], DK, 5); dot(d, k, X0, f(X0), 7, BLUE)


def vanish(d, k):  # 층마다 0.25배
    ln(d, k, [(16, 200), (226, 200)], INK, 3)
    for i in range(10):
        h = 160 * .25 ** i
        d.rectangle(((22 + i * 20) * k, (200 - max(h, 1)) * k, (36 + i * 20) * k, 200 * k), BLUE, INK, 2 * k)


def compass(d, k):  # 방향마다 오르는 정도: 8cos+7sin
    for t in range(0, 360, 30):
        g = 8 * math.cos(math.radians(t)) + 7 * math.sin(math.radians(t))
        if g > .5:
            arrow(d, k, 80, 164, 80 + 14 * g * math.cos(math.radians(t)), 164 - 14 * g * math.sin(math.radians(t)), INK, 2.5, 9)
    t = math.atan2(7, 8); arrow(d, k, 80, 164, 80 + 149 * math.cos(t), 164 - 149 * math.sin(t), DK, 7, 20)
    dot(d, k, 80, 164, 8, BLUE)


# --- l5
def hops(d, k):  # 0, 1, 1.5, 1.75 -> 2
    X = lambda w: 26 + 92 * w; y = 164
    ln(d, k, [(16, y), (228, y)], INK, 3); p = (0, 1, 1.5, 1.75)
    for a, b in zip(p, p[1:]):
        r = (X(b) - X(a)) / 2; d.arc((X(a) * k, (y - r * 1.5) * k, X(b) * k, (y + r * 1.5) * k), 180, 360, DK, 4 * k)
    for w in p:
        dot(d, k, X(w), y, 6, BLUE)
    ln(d, k, [(X(2), y + 8), (X(2), 60)], INK, 3); d.polygon([(X(2) * k, 60 * k), ((X(2) - 34) * k, 72 * k), (X(2) * k, 84 * k)], BLUE, INK)


def errors(d, k):
    axes(d, k); f = lambda x: 176 - .62 * (x - 40)
    ln(d, k, [(44, f(44)), (214, f(214))], INK, 4)
    for x, e in ((66, -28), (98, 24), (130, -34), (162, 26), (196, -22)):
        ln(d, k, [(x, f(x)), (x, f(x) + e)], DK, 4); dot(d, k, x, f(x) + e, 6, BLUE)


def diverge(d, k):
    f = lambda x: 208 - (x - 120) ** 2 / 52
    ln(d, k, curve(f, 24, 216), INK, 4); xs = [120 + 40 * (-1.3) ** i for i in range(4)]
    for a, b in zip(xs, xs[1:]):
        arrow(d, k, a, f(a), b, f(b), DK, 4, 13)
    dot(d, k, xs[0], f(xs[0]), 7, BLUE)


# --- l6
def glasses(d, k):  # 8명 중 3명
    for i in range(8):
        x, y = 42 + i % 4 * 52, 62 + i // 4 * 92
        d.ellipse(((x - 19) * k, (y - 19) * k, (x + 19) * k, (y + 19) * k), BLUE if i < 3 else "white", INK, 2 * k)
        for s in (-7, 7):
            d.ellipse(((x + s - 6) * k, (y - 8) * k, (x + s + 6) * k, (y + 4) * k), "white", INK, 2 * k)
        d.arc(((x - 22) * k, (y + 22) * k, (x + 22) * k, (y + 58) * k), 180, 360, INK, 2 * k)


def dice(d, k):  # 2, 4, 6
    P = {2: [(-1, -1), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 6: [(a, b) for a in (-1, 1) for b in (-1, 0, 1)]}
    for i, n in enumerate((2, 4, 6)):
        x = 46 + i * 74
        d.rounded_rectangle(((x - 31) * k, 89 * k, (x + 31) * k, 151 * k), 8 * k, BLUE if n == 6 else "white", INK, 3 * k)
        for a, b in P[n]:
            dot(d, k, x + a * 15, 120 + b * 18, 4)


def hundred(d, k):  # 100명 중 17명
    for i in range(100):
        dot(d, k, 30 + i % 10 * 20, 30 + i // 10 * 20, 7, DK if i < 17 else "white")


def bell(d, k):
    f = lambda x: 190 - 150 * math.exp(-((x - 120) / 34) ** 2 / 2)
    d.polygon([(86 * k, 190 * k)] + [(x * k, y * k) for x, y in curve(f, 86, 154)] + [(154 * k, 190 * k)], BLUE)
    ln(d, k, curve(f, 14, 226), INK, 4); ln(d, k, [(14, 190), (226, 190)], INK, 3)
    for x in (86, 154):
        dash(d, k, x, 190, x, f(x), INK, 2)


# --- l7
def spread(d, k):
    for y, ps in ((84, (102, 111, 120, 129, 138)), (176, (28, 74, 120, 166, 212))):
        ln(d, k, [(16, y), (224, y)], INK, 3); d.polygon([(120 * k, (y + 6) * k), (110 * k, (y + 24) * k), (130 * k, (y + 24) * k)], DK)
        for x in ps:
            dot(d, k, x, y - 12, 8 if y > 100 else 7, BLUE)


def scatter(d, k):
    axes(d, k)
    for x, y in ((58, 176), (76, 150), (92, 164), (108, 128), (126, 140), (142, 104), (160, 112), (174, 76), (194, 84), (206, 52)):
        dot(d, k, x, y, 6, BLUE)


def halves(d, k):  # 구간 폭 2:1
    for y, w in ((82, 90), (162, 45)):
        ln(d, k, [(120 - w, y), (120 + w, y)], DK, 7); dot(d, k, 120, y, 7, BLUE)
        for s in (-w, w):
            ln(d, k, [(120 + s, y - 16), (120 + s, y + 16)], INK, 4)
    dash(d, k, 120, 34, 120, 210)


def coins(d, k):  # 10개 중 9개
    for i in range(10):
        x, y = 36 + i % 5 * 42, 90 + i // 5 * 58
        d.ellipse(((x - 18) * k, (y - 18) * k, (x + 18) * k, (y + 18) * k), BLUE if i < 9 else "white", INK, 3 * k)
        d.ellipse(((x - 12) * k, (y - 12) * k, (x + 12) * k, (y + 12) * k), None, INK, k)


# --- l8
def eigen(d, k):
    arrow(d, k, 40, 84, 90, 64, INK, 6, 16); arrow(d, k, 40, 190, 190, 130, DK, 6, 16)
    dot(d, k, 40, 84, 5); dot(d, k, 40, 190, 5)


def svd(d, k):  # 네모 -> 돌림 -> 늘림 -> 돌림
    q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    rot = lambda p, t: [(x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)) for x, y in p]
    st = lambda p: [(x * 1.55, y * .7) for x, y in p]
    a = rot(q, .5); b = st(a); c = rot(b, -.7)
    for (x, y), p in zip(((62, 64), (178, 64), (178, 176), (62, 176)), (q, a, b, c)):
        P = [((x + 24 * u) * k, (y + 24 * v) * k) for u, v in p]; d.polygon(P, BLUE if p is c else "white"); d.line(P + P[:2], INK, 3 * k, joint="curve")
        dot(d, k, P[0][0] / k, P[0][1] / k, 4)
    arrow(d, k, 104, 64, 134, 64); arrow(d, k, 178, 108, 178, 134); arrow(d, k, 128, 176, 106, 176)


def project(d, k):  # 본문의 점 4개와 첫 주성분 축
    X = lambda x: 120 + 42 * x; Y = lambda y: 120 - 42 * y; a, b = .851, .526
    ln(d, k, [(X(-2.7 * a), Y(-2.7 * b)), (X(2.7 * a), Y(2.7 * b))], DK, 5)
    for x, y in ((-2, -1), (0, -1), (0, 1), (2, 1)):
        t = x * a + y * b; dash(d, k, X(x), Y(y), X(t * a), Y(t * b), INK, 2); dot(d, k, X(t * a), Y(t * b), 5, DK); dot(d, k, X(x), Y(y), 7, BLUE)


def share(d, k):
    d.rectangle((20 * k, 94 * k, 220 * k, 146 * k), "white", INK, 3 * k); d.rectangle((20 * k, 94 * k, (20 + 200 * .873) * k, 146 * k), BLUE, INK, 3 * k)


def scree(d, k):
    axes(d, k); p = [(58, 44), (90, 104), (122, 164), (154, 174), (186, 181), (214, 186)]
    ln(d, k, p, INK, 4)
    for i, (x, y) in enumerate(p):
        dot(d, k, x, y, 7, BLUE if i < 3 else "white")
    d.ellipse((104 * k, 146 * k, 140 * k, 182 * k), None, DK, 4 * k)


def widest(d, k):  # 퍼진 폭: 방향마다 표준편차만큼
    pts = [(-2, -1), (0, -1), (0, 1), (2, 1), (-1, -.4), (1, .5), (-.6, .2), (.7, -.2), (1.5, .9), (-1.4, -1)]
    for t in range(0, 180, 30):
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); r = 58 * math.sqrt(2 * c * c + 2 * c * s + s * s)
        ln(d, k, [(120 - r * c, 120 + r * s), (120 + r * c, 120 - r * s)], DK if t == 30 else "#9a9a9a", 6 if t == 30 else 2)
    for x, y in pts:
        dot(d, k, 120 + 42 * x, 120 - 42 * y, 5, BLUE)


# --- l9
def questions(d, k):  # 1 -> 2 -> 4 -> 8
    rows = [(34, [120]), (88, [64, 176]), (142, [36, 92, 148, 204]), (200, [22 + 28 * i for i in range(8)])]
    path = [0, 1, 2, 5]
    for n, ((y0, a), (y1, b)) in enumerate(zip(rows, rows[1:])):
        for i, x in enumerate(b):
            on = i == path[n + 1]
            ln(d, k, [(a[i // 2], y0), (x, y1)], DK if on else INK, 5 if on else 2)
    for n, (y, xs) in enumerate(rows):
        for i, x in enumerate(xs):
            dot(d, k, x, y, 9 if n < 3 else 8, BLUE if i == path[n] else "white")


def likelihood(d, k):  # p^7 (1-p)^3, 꼭대기 0.7
    X = lambda p: 36 + 180 * p; Y = lambda p: 200 - 150 * p ** 7 * (1 - p) ** 3 / (.7 ** 7 * .3 ** 3)
    axes(d, k); ln(d, k, [(X(i / 100), Y(i / 100)) for i in range(101)], INK, 4)
    dash(d, k, X(.7), 200, X(.7), Y(.7), DK, 3); dot(d, k, X(.7), Y(.7), 8, BLUE); dot(d, k, X(.7), 200, 5, DK)


# --- l10
def reverse(d, k):
    m = [(120, 72), (120, 168)]; e = (206, 120)
    for y in (36, 78, 120, 162, 204):
        for x1, y1 in m:
            ln(d, k, [(34, y), (x1, y1)], INK, 1.5)
        for x1, y1 in m[:1] if y < 121 else m[1:]:
            arrow(d, k, x1 - 11, y1 + (y - y1) * .13, 46, y + (y1 - y) * .14, DK, 3, 11)
    for x1, y1 in m:
        arrow(d, k, e[0] - 14, e[1] + (y1 - e[1]) * .16, x1 + 13, y1 + (e[1] - y1) * .15, DK, 4, 13); dot(d, k, x1, y1, 11, "white")
    for y in (36, 78, 120, 162, 204):
        dot(d, k, 34, y, 10, "white")
    dot(d, k, *e, 14, BLUE)


def zigzag(d, k):  # 길쭉한 그릇(휨 비 9)에서 가장 좋은 걸음
    for r in (1, .8, .64, .4, .2):  # 높이가 같은 곳: x² + 9y² = 일정, 가로세로 3:1
        d.ellipse(((120 - 111 * r) * k, (120 - 37 * r) * k, (120 + 111 * r) * k, (120 + 37 * r) * k), None, INK, 2 * k)
    y0 = 27; x0 = math.sqrt(111 ** 2 - 9 * y0 ** 2)  # 맨 바깥 선에서 출발, 한 걸음마다 0.8배·−0.8배
    p = [(120 - x0 * .8 ** i, 120 - y0 * (-.8) ** i) for i in range(11)]
    ln(d, k, p, DK, 4); dot(d, k, *p[0], 7, BLUE); dot(d, k, 120, 120, 4)


if __name__ == "__main__":
    A = [list(cut(f"math-{i}")) for i in (1, 2, 3, 4)]
    MINE = [{2: line2, 3: sigmoid, 4: relu, 7: tent, 8: shapes, 9: table32, 10: rowcol, 11: transpose, 15: flatten, 18: angles, 19: taxi},
            {2: tangent, 5: vanish, 7: compass, 9: hops, 10: errors, 12: diverge, 17: glasses, 18: dice, 19: hundred, 21: bell},
            {2: spread, 3: scatter, 5: halves, 7: coins, 9: eigen, 10: svd, 11: project, 12: share, 13: scree, 15: widest, 16: questions, 23: likelihood},
            {5: reverse, 7: zigzag}]
    # 칸 번호 -> 생성 장 안의 번호 (첫 장 번호, 칸)
    PICK = [{0: 0, 1: 1, 5: 6, 6: 7, 12: 4, 13: 8, 14: 14, 16: 19, 17: 18, 20: 9, 21: 10, 22: 11, 23: 15},
            {0: 0, 1: 1, 3: 3, 4: 4, 6: 6, 8: 8, 11: 10, 13: 13, 14: 14, 15: 18, 16: 16, 20: 20, 22: 22, 23: 23},
            {0: 0, 1: 1, 4: 4, 6: 6, 8: 8, 14: 10, 17: 12, 18: 18, 19: 19, 20: 20, 21: 21, 22: 22},
            {0: 0, 1: 1, 2: 2, 3: 11, 4: 4, 6: 6}]
    for i, (g, mine, pick) in enumerate(zip(A, MINE, PICK), 1):
        n = 24 if i < 4 else 8
        save(f"math-{i}", [draw(mine[c]) if c in mine else g[pick[c]] for c in range(n)])
