"""알고리즘 그림 장: 구조·순서·개수가 뜻인 칸은 본문 예와 똑같이 직접 그린다."""
import math
from sheets import *
from ml_sheets import DEEP, GREY, RED, arrow, dash, dot, line, rect
GREEN = "#a9cfa0"


def poly(d, k, pts, f=INK, w=3): line(d, k, *[v for p in pts for v in p], w=w, f=f)


def cross(d, k, x, y, r=8, f=RED, w=4): line(d, k, x - r, y - r, x + r, y + r, w=w, f=f); line(d, k, x + r, y - r, x - r, y + r, w=w, f=f)


def edge(d, k, a, b, r=11, w=3, f=INK, head=False, dashed=False):  # 점 a 와 b 를 동그라미 바깥에서 잇는다
    t = math.atan2(b[1] - a[1], b[0] - a[0]); c, s = math.cos(t), math.sin(t); g = r + (7 if head else 0)
    p = (a[0] + r * c, a[1] + r * s, b[0] - g * c, b[1] - g * s)
    if head: arrow(d, k, *p, f=f)
    elif dashed: dash(d, k, *p, w=w, f=f, n=6)
    else: line(d, k, *p, w=w, f=f)


def hop(d, k, x0, x1, y, h=26, f=DEEP):  # x0 에서 x1 로 넘어가는 활
    pts = [(x0 + (x1 - x0) * i / 20, y - h * math.sin(math.pi * i / 20)) for i in range(20)]
    poly(d, k, pts, f=f); arrow(d, k, *pts[-3], x1, y - 5, f=f)


def bars(d, k, vs, x0, base, w, u, blue=(), gap=4, f0="white"):
    for i, v in enumerate(vs): rect(d, k, x0 + i * (w + gap), base - v * u, x0 + i * (w + gap) + w, base, BLUE if i in blue else f0)


def row(d, k, n, x0, y, s, blue=(), empty=None, h=None):  # 칸 n개
    for i in range(n): rect(d, k, x0 + i * s, y, x0 + (i + 1) * s, y + (h or s), BLUE if i in blue else "white")


# ---------- 레슨 1
def shake(d, k):  # 선생님에서 여섯 명으로 6번 / 여섯 명이 서로 15번
    dot(d, k, 34, 120, 10, BLUE)
    for i in range(6): y = 45 + i * 30; edge(d, k, (34, 120), (96, y), 9, 2); dot(d, k, 96, y, 7, "white")
    P = [(176 + 48 * math.cos(math.pi * i / 3), 120 + 48 * math.sin(math.pi * i / 3)) for i in range(6)]
    for i in range(6):
        for j in range(i): line(d, k, *P[i], *P[j], w=2, f=DEEP)
    for p in P: dot(d, k, *p, 9, BLUE)


def terms(d, k):  # n = 10: 300, 50, 7
    line(d, k, 24, 214, 216, 214); bars(d, k, (300, 50, 7), 40, 214, 44, .6, (0,), 14)


def growth(d, k):  # n = 1..16: log n, n, n log n, n²
    X, Y = lambda n: 26 + n * 12, lambda v: 208 - v * 2.8
    line(d, k, 26, 20, 26, 210); line(d, k, 24, 210, 224, 210)
    for f, c in ((lambda n: math.log2(n), GREY), (lambda n: n, INK), (lambda n: n * math.log2(n), DEEP), (lambda n: n * n, RED)):
        poly(d, k, [(X(n / 8), Y(f(n / 8))) for n in range(8, 129) if f(n / 8) <= 66], f=c, w=4)


def linear(d, k):  # 앞, 가운데, 맨 끝에서 찾음
    for y, t in ((40, 0), (108, 3), (176, 7)):
        for i in range(8): rect(d, k, 16 + i * 26, y, 42 + i * 26, y + 26, BLUE if i == t else "#e8e8e8" if i < t else "white")
        if t: arrow(d, k, 28, y + 38, 22 + t * 26, y + 38, f=DEEP)
        else: dot(d, k, 29, y + 38, 4, DEEP)


def nest(d, k):  # 5 + 5 와 5 x 5
    row(d, k, 5, 10, 90, 17, range(5)); row(d, k, 5, 10, 130, 17); line(d, k, 112, 58, 112, 186, w=1, f=GREY)
    for r in range(5): row(d, k, 5, 128, 70 + r * 20, 20, range(5))


def crossing(d, k):  # 100n 과 n², n = 0..150
    X, Y = lambda n: 24 + n * 1.3, lambda v: 210 - v / 120
    line(d, k, 24, 20, 24, 212); line(d, k, 22, 212, 224, 212)
    line(d, k, X(0), Y(0), X(150), Y(15000), w=4); poly(d, k, [(X(n), Y(n * n)) for n in range(0, 151, 5)], f=DEEP, w=4)
    dash(d, k, X(100), Y(10000), X(100), 212, f=GREY); dot(d, k, X(100), Y(10000), 8, BLUE)


# ---------- 레슨 2
def jump(d, k):  # 셋째 값에 한 번 / 세 번
    row(d, k, 5, 25, 66, 38, (2,)); arrow(d, k, 120, 24, 120, 56, f=DEEP)
    for i in range(3):
        x = 22 + i * 72; rect(d, k, x, 164, x + 38, 202, BLUE if i == 2 else "white")
        if i < 2: arrow(d, k, x + 40, 183, x + 64, 183, f=DEEP)


def pull(d, k):  # 맨 앞이 빠지고 뒤의 다섯이 한 칸씩
    dash(d, k, 12, 70, 48, 70); dash(d, k, 12, 106, 48, 106); dash(d, k, 12, 70, 12, 106)
    arrow(d, k, 30, 64, 30, 46); rect(d, k, 14, 6, 46, 38, "white")
    for i in range(5): x = 48 + i * 36; rect(d, k, x, 70, x + 36, 106, BLUE); arrow(d, k, x + 24, 124, x - 6, 124, f=DEEP)
    row(d, k, 5, 12, 160, 36, range(5))


def stack(d, k):  # 쌓인 셋, 맨 위에서 넣고 뺀다
    line(d, k, 62, 92, 62, 212, 178, 212, 178, 92, w=4)
    for i in range(3): rect(d, k, 70, 178 - i * 36, 170, 206 - i * 36, BLUE if i == 2 else "white")
    arrow(d, k, 96, 34, 96, 86); arrow(d, k, 144, 90, 144, 38, f=DEEP)


def pairs(d, k):  # ( [ { } ] )
    X = (30, 66, 102, 138, 174, 210); t, b, m = 118, 182, 150
    for i, (a, z) in enumerate(((0, 5), (1, 4), (2, 3))):
        h = (78, 50, 24)[i]; pts = [(X[a] + (X[z] - X[a]) * j / 30, 106 - h * math.sin(math.pi * j / 30)) for j in range(31)]
        poly(d, k, pts, f=DEEP if i == 2 else GREY, w=3)
    for x, s in ((X[0], 1), (X[5], -1)): poly(d, k, [(x + s * (7 - 13 * math.cos(math.pi * (j / 20 - .5))), m - 32 + j * 3.2) for j in range(21)], w=5)
    for x, s in ((X[1], 1), (X[4], -1)): line(d, k, x + 7 * s, t, x - 5 * s, t, x - 5 * s, b, x + 7 * s, b, w=5)
    for x, s in ((X[2], 1), (X[3], -1)): line(d, k, x + 8 * s, t, x, t + 5, x, m - 7, x - 8 * s, m, x, m + 7, x, b - 5, x + 8 * s, b, w=5, f=DEEP)


def ring(d, k):  # 8칸 원형 큐: 뒤쪽 끝(12시)을 지나 앞의 빈칸으로
    for i in range(8):
        a0, a1 = -90 + i * 45, -45 + i * 45
        d.pieslice([v * k for v in (30, 30, 210, 210)], a0, a1, BLUE if i in (5, 6, 7) else "white", INK, 3 * k)
    d.ellipse([v * k for v in (76, 76, 164, 164)], "white", INK, 3 * k)
    P = lambda a: (120 + 100 * math.cos(math.radians(a)), 120 + 100 * math.sin(math.radians(a)))
    pts = [P(a) for a in range(-118, -66, 4)]; poly(d, k, pts, f=DEEP, w=4); arrow(d, k, *pts[-2], *P(-62), f=DEEP)


def doubling_arrays(d, k):  # 칸 1, 2, 4, 8 에 넣은 뒤: 옮긴 것(흰 바탕 점) 과 새로 넣은 것(파랑)
    for r, c in enumerate((1, 2, 4, 8)):
        y = 24 + r * 52
        for i in range(c): rect(d, k, 16 + i * 26, y, 42 + i * 26, y + 26, BLUE if i == c // 2 or c == 1 else "#dddddd" if i < c // 2 else "white")
        if r: arrow(d, k, 29, y - 24, 29, y - 7, f=DEEP)


# ---------- 레슨 3
def lockers(d, k):  # 칸 0~4, 둘이 2번 칸으로
    for i in range(5):
        x = 20 + i * 40; rect(d, k, x, 30, x + 40, 108, BLUE if i == 2 else "white"); dot(d, k, x + 32, 70, 2, INK)
    person(d, k, 62, 180); person(d, k, 178, 180); arrow(d, k, 74, 162, 104, 122, f=DEEP); arrow(d, k, 166, 162, 136, 122, f=DEEP)


def chain(d, k):  # 칸1 = 22, 15 / 칸3 = 10, 31 / 칸4 = 4
    row(d, k, 7, 15, 30, 30)
    for c, n in ((1, 2), (3, 2), (4, 1)):
        x = 30 + c * 30; y = 46
        for i in range(n): arrow(d, k, x, y, x, 92 + i * 60 - 10); dot(d, k, x, 104 + i * 60, 12, BLUE); y = 116 + i * 60


def probe(d, k):  # 31: 3→4, 4: 4→5, 15: 1→2
    row(d, k, 7, 15, 120, 30, (1, 2, 3, 4, 5))
    for a in (1, 3, 4): hop(d, k, 30 + a * 30 + (4 if a != 1 else 0), 60 + a * 30 - 5, 116)


TREE = {"A": (128, 34), "B": (74, 86), "C": (174, 86), "D": (36, 138), "E": (104, 138), "F": (212, 138)}


def inorder(d, k):  # 가로 위치 그대로 떨어뜨리면 D B E A C F
    for a, b in ("AB", "AC", "BD", "BE", "CF"): edge(d, k, TREE[a], TREE[b], 12)
    for n, (x, y) in TREE.items(): dash(d, k, x, y + 14, x, 196, w=1, f=GREY); dot(d, k, x, y, 12, BLUE if n == "A" else "white"); dot(d, k, x, 206, 8, BLUE if n == "A" else "white")
    arrow(d, k, 24, 228, 220, 228, f=DEEP)


def bst(d, k):  # 8 3 10 1 6 14 4, 찾는 길 8-3-6-4
    P = {8: (132, 30), 3: (76, 84), 10: (180, 84), 1: (36, 140), 6: (114, 140), 14: (214, 140), 4: (84, 200)}
    for a, b in ((8, 3), (8, 10), (3, 1), (3, 6), (10, 14), (6, 4)):
        on = {a, b} <= {8, 3, 6, 4}; edge(d, k, P[a], P[b], 14, head=on, f=DEEP if on else INK)
    for v, p in P.items(): dot(d, k, *p, 14, BLUE if v in (8, 3, 6, 4) else "white")


def siftup(d, k):  # [3, 5, 8] 의 끝(3번 칸)에 1
    P = [(120, 44), (66, 116), (174, 116), (30, 190)]
    for a, b in ((0, 1), (0, 2), (1, 3)): edge(d, k, P[a], P[b], 17)
    for i, p in enumerate(P): dot(d, k, *p, 17, BLUE if i == 3 else "white")
    for a, b in ((3, 1), (1, 0)):
        (x0, y0), (x1, y1) = P[a], P[b]; arrow(d, k, x0 - 18, y0 - 24, x1 - 24, y1 + 4, f=DEEP)


def lost(d, k):  # 칸4 를 비우면 칸5 의 4 를 못 찾음
    row(d, k, 7, 15, 116, 30, (5,))
    for i in (1, 2, 3): rect(d, k, 15 + i * 30, 116, 45 + i * 30, 146, "#dddddd")
    arrow(d, k, 150, 56, 150, 104, f=DEEP); cross(d, k, 150, 131, 8)


# ---------- 레슨 4
def updown(d, k):  # 1~100 -> 1~49 -> 26~49 에서 50, 25, 37
    X = lambda v: 16 + v * 2.08
    for y, a, b, m in ((36, 1, 100, 50), (104, 1, 49, 25), (172, 26, 49, 37)):
        rect(d, k, X(1), y, X(100), y + 24, "#eeeeee", 1); rect(d, k, X(a), y, X(b), y + 24, BLUE)
        line(d, k, X(m), y - 8, X(m), y + 32, w=4)


def stable(d, k):  # 민2 수1 진2 호1 -> 수1 호1 민2 진2 (같은 값끼리 선이 엇갈리지 않음)
    X = lambda i: 42 + i * 52; V = (2, 1, 2, 1); to = (2, 0, 3, 1)
    for i, v in enumerate(V):
        f = BLUE if v == 1 else "white"
        line(d, k, X(i), 92, X(to[i]), (212 - v * 26) - 4, w=3, f=DEEP if v == 1 else GREY)
        rect(d, k, X(i) - 15, 86 - v * 26, X(i) + 15, 86, f); rect(d, k, X(to[i]) - 15, 212 - v * 26, X(to[i]) + 15, 212, f)


def runs(d, k):  # 줄 선 구간 둘 -> 하나
    bars(d, k, (2, 4, 7, 9), 14, 100, 20, 7, range(4)); bars(d, k, (1, 3, 5, 8), 132, 100, 20, 7)
    arrow(d, k, 70, 108, 96, 130); arrow(d, k, 172, 108, 146, 130)
    bars(d, k, (1, 2, 3, 4, 5, 7, 8, 9), 26, 216, 20, 7, (1, 3, 5, 7))


def insert3(d, k):  # [1,2,4,5,3] -> [1,2,3,4,5]
    line(d, k, 20, 100, 220, 100); line(d, k, 20, 218, 220, 218)
    bars(d, k, (1, 2, 4, 5, 3), 26, 100, 30, 14, (4,), 10); bars(d, k, (1, 2, 3, 4, 5), 26, 218, 30, 14, (2,), 10)
    for i in (2, 3): x = 41 + i * 40; arrow(d, k, x, 108, x + 34, 134, f=GREY)
    arrow(d, k, 196, 108, 130, 160, f=DEEP)


def pivot(d, k):  # [2,4,3,6,9,7]
    line(d, k, 14, 200, 226, 200); bars(d, k, (2, 4, 3, 6, 9, 7), 20, 200, 28, 16, (3,), 6)
    dash(d, k, 14, 104, 226, 104, w=2, f=DEEP, n=14)


def bsearch(d, k):  # 0~9 -> 5~9 -> 5~6, 가운데 4, 7, 5
    for y, a, b, m in ((40, 0, 9, 4), (106, 5, 9, 7), (172, 5, 6, 5)):
        for i in range(10): rect(d, k, 15 + i * 21, y, 36 + i * 21, y + 24, BLUE if i == m else "white" if a <= i <= b else "#d8d8d8")
        arrow(d, k, 25.5 + m * 21, y - 22, 25.5 + m * 21, y - 9, f=DEEP)


def leaves4(d, k):  # 비교 2번 = 잎 4, 순서는 6가지라 둘이 남음
    R, M, L = (92, 34), [(52, 90), (132, 90)], [(30, 194), (72, 194), (112, 194), (154, 194)]
    for i, m in enumerate(M):
        edge(d, k, R, m, 10)
        for l in L[2 * i:2 * i + 2]: edge(d, k, m, l, 10, head=True)
    for p in [R] + M: dot(d, k, *p, 10, "white")
    for i in range(6):
        x = (30, 72, 112, 154, 194, 220)[i]
        rect(d, k, x - 11, 194, x + 11, 216, "white" if i < 4 else BLUE)


# ---------- 레슨 5
def askfront(d, k):  # 넷이 줄 섬: 질문 3번 앞으로, 답 3번 뒤로
    for i in range(4): person(d, k, 36 + i * 56, 116, BLUE if i == 0 else "white")
    for i in range(3):
        x = 36 + i * 56; p = [(x + 56 * j / 12, 98 - 22 * math.sin(math.pi * j / 12)) for j in range(12, -1, -1)]; poly(d, k, p[:-1], f=GREY); arrow(d, k, *p[-2], x + 2, 97, f=GREY)
        q = [(x + 56 * j / 12, 164 + 22 * math.sin(math.pi * j / 12)) for j in range(13)]; poly(d, k, q[:-1], f=DEEP); arrow(d, k, *q[-2], x + 54, 163, f=DEEP)


def nested4(d, k):
    for i in range(4): m = 20 + i * 25; rect(d, k, m, m, 240 - m, 240 - m, BLUE if i == 3 else "white", 3)


def layers(d, k):  # 8 / 4 4 / 2 x4 / 1 x8
    for r in range(4):
        n = 2 ** r; w = 200 / n
        for i in range(n): rect(d, k, 20 + i * w + 1, 32 + r * 48, 20 + (i + 1) * w - 1, 64 + r * 48, BLUE)


def merge4(d, k):  # [27, 38] + [3, 43] -> [3, 27, 38, 43]
    bars(d, k, (27, 38), 26, 92, 30, 1.6, (0, 1)); bars(d, k, (3, 43), 150, 92, 30, 1.6)
    arrow(d, k, 72, 102, 96, 126); arrow(d, k, 168, 102, 144, 126)
    bars(d, k, (3, 27, 38, 43), 48, 216, 30, 1.6, (1, 2), 8)


def queens4(d, k):  # 0행 0열, 1행 2열이면 2행이 모두 막힘
    for r in range(4):
        for c in range(4): rect(d, k, 48 + c * 40, 40 + r * 40, 88 + c * 40, 80 + r * 40, "#eeeeee" if (r + c) % 2 else "white")
    for r, c in ((0, 0), (1, 2)):
        x, y = 68 + c * 40, 60 + r * 40
        d.polygon([(a * k, b * k) for a, b in ((x - 12, y + 12), (x - 14, y - 10), (x - 6, y), (x, y - 14), (x + 6, y), (x + 14, y - 10), (x + 12, y + 12))], BLUE, INK, 2 * k)
    for c in range(4): cross(d, k, 68 + c * 40, 140, 9)
    line(d, k, 216, 140, 230, 140, 230, 100, w=4, f=DEEP); arrow(d, k, 230, 100, 217, 100, f=DEEP)


def evenodd(d, k):  # 8개를 번갈아 두 줄로
    for i in range(8):
        x = 22 + i * 28; e = i % 2; y = 206 if e else 140; X = 34 + i // 2 * 56
        line(d, k, x, 56, X, y - 12, w=2, f=GREY if e else DEEP); dot(d, k, x, 44, 11, "white" if e else BLUE); dot(d, k, X, y, 11, "white" if e else BLUE)


def fourway(d, k):  # 8, 16, 32, 64
    for r, v in enumerate((8, 16, 32, 64)): rect(d, k, 120 - v * 1.6, 34 + r * 46, 120 + v * 1.6, 68 + r * 46, BLUE if r == 3 else "white")


# ---------- 레슨 6
def konig(d, k):  # 땅 4, 다리 7
    N, S, I, E = (84, 34), (84, 206), (84, 120), (204, 120)
    for a in (N, S):
        for b in (-24, 24):
            p = [(84 + b * math.sin(math.pi * j / 16), 120 + (a[1] - 120) * j / 16) for j in range(17)]; poly(d, k, p, f=DEEP, w=4)
        line(d, k, *a, *E, w=4, f=DEEP)
    line(d, k, *I, *E, w=4, f=DEEP)
    for p in (N, S, I, E): dot(d, k, *p, 15, "white")


def detour(d, k):  # A-B 4, A-C 2, C-B 1 (눈금 수 = 분)
    A, B, C_ = (34, 170), (206, 170), (128, 60)
    for a, b, n, on in ((A, B, 4, 0), (A, C_, 2, 1), (C_, B, 1, 1)):
        edge(d, k, a, b, 16, w=5 if on else 3, f=DEEP if on else INK)
        t = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(t) * 8, math.cos(t) * 8
        for i in range(n):
            u = .5 + (i - (n - 1) / 2) * .13; x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; line(d, k, x - nx, y - ny, x + nx, y + ny, w=4, f=DEEP if on else INK)
    for p in (A, B): dot(d, k, *p, 16, BLUE)
    dot(d, k, *C_, 16, "white")


G6 = {"A": (120, 34), "B": (72, 112), "C": (178, 112), "D": (28, 196), "E": (112, 196), "F": (196, 196)}
E6 = ("AB", "AC", "BD", "BE", "CF", "EF")


def bfs(d, k):
    for y0, y1, f in ((12, 58, "#dce8f6"), (88, 136, "#eef4fb")): d.rounded_rectangle([v * k for v in (8, y0, 232, y1)], 10 * k, f)
    for a, b in E6: edge(d, k, G6[a], G6[b], 15)
    for n, p in G6.items(): dot(d, k, *p, 15, DEEP if n == "A" else BLUE if n in "BC" else "white")
    for y in (60, 142): arrow(d, k, 222, y, 222, y + 22, f=DEEP)


def dfs(d, k):  # A B D (되돌아 B) E F C
    edge(d, k, G6["A"], G6["C"], 15, w=2, f=GREY)
    for a, b in ("AB", "BD", "BE", "EF", "FC"): edge(d, k, G6[a], G6[b], 15, head=True, f=DEEP)
    x0, y0, x1, y1 = 20, 172, 52, 112; pts = [(x0 + (x1 - x0) * j / 12 - 14 * math.sin(math.pi * j / 12), y0 + (y1 - y0) * j / 12) for j in range(13)]
    for j in range(0, 10, 2): line(d, k, *pts[j], *pts[j + 1], w=3, f=RED)
    arrow(d, k, *pts[10], *pts[12], f=RED)
    for n, p in G6.items(): dot(d, k, *p, 15, BLUE if n == "A" else "white")


def topo(d, k):  # A B C E D F 로 줄 세우면 모든 선이 오른쪽으로
    X = {n: 24 + i * 38 for i, n in enumerate("ABCEDF")}
    for a, b, s in (("A", "C", 1), ("B", "C", 1), ("C", "D", 1), ("B", "E", -1), ("D", "F", 1), ("E", "F", -1)):
        x0, x1 = X[a], X[b]; h = s * (18 + (x1 - x0) * .55); y = 120 - s * 14
        pts = [(x0 + 3 + (x1 - x0 - 6) * j / 20, y - h * math.sin(math.pi * j / 20)) for j in range(21)]; poly(d, k, pts[:-1], f=DEEP); arrow(d, k, *pts[-3], *pts[-1], f=DEEP)
    for n, x in X.items(): dot(d, k, x, 120, 13, BLUE if n in "AB" else "white")


def mst(d, k):  # 본문 그래프: 고른 5개는 굵게, A-B 는 건너뜀
    P = {"A": (28, 120), "B": (86, 52), "C": (86, 188), "D": (156, 52), "E": (156, 188), "F": (214, 120)}
    for a, b in ("DF", "CD", "CE"): edge(d, k, P[a], P[b], 14, w=1, f=GREY)
    for a, b in ("BC", "AC", "DE", "EF", "BD"): edge(d, k, P[a], P[b], 14, w=6, f=DEEP)
    edge(d, k, P["A"], P["B"], 14, w=3, f=RED, dashed=True); cross(d, k, 57, 86, 9)
    for p in P.values(): dot(d, k, *p, 14, "white")


def stale(d, k):  # 힙: B 3, B 4(낡음), D 10, E 12 를 막대 길이로
    for i, (v, f) in enumerate(((3, BLUE), (4, "#dddddd"), (10, "white"), (12, "white"))):
        y = 34 + i * 48; dot(d, k, 28, y + 14, 12, BLUE if i < 2 else "white"); rect(d, k, 52, y, 52 + v * 14, y + 28, f)
    cross(d, k, 80, 96, 12, w=5)


# ---------- 레슨 7
def coins(d, k):  # 5+1+1+1 / 4+4 (넓이가 아니라 지름이 값 순서)
    for x, r in ((46, 32), (106, 14), (142, 14), (178, 14)): dot(d, k, x, 70, r, "white")
    for x in (56, 126): dot(d, k, x, 172, 28, BLUE)
    line(d, k, 20, 121, 220, 121, w=1, f=GREY); line(d, k, 182, 172, 194, 184, 214, 158, w=5, f=DEEP)


def fibtree(d, k):  # fib(5) 호출 15개, 처음 나온 값 6개만 파랑
    N, seen, leaf = [], set(), [0]

    def go(n, dep):
        i = len(N); N.append([0, dep, n not in seen]); seen.add(n); kids = []
        if n > 1: kids = [go(n - 1, dep + 1), go(n - 2, dep + 1)]
        if kids: N[i][0] = sum(N[c][0] for c in kids) / 2
        else: N[i][0] = 20 + leaf[0] * 28.5; leaf[0] += 1
        for c in kids: edge(d, k, (N[i][0], 28 + dep * 46), (N[c][0], 28 + (dep + 1) * 46), 9, 2)
        return i
    go(5, 0); assert len(N) == 15 and sum(n[2] for n in N) == 6
    for x, dep, new in N: dot(d, k, x, 28 + dep * 46, 10, BLUE if new else "white")


def grid7(d, k, blue):
    for r in range(5):
        for c in range(8): rect(d, k, 20 + c * 25, 45 + r * 30, 45 + c * 25, 75 + r * 30, blue.get((r, c), "white"))
    return lambda r, c: (32.5 + c * 25, 60 + r * 30)


def fillcell(d, k):  # dp[2][4] <- dp[1][4], dp[1][1]
    P = grid7(d, k, {(2, 4): BLUE, (1, 4): "#e4e4e4", (1, 1): "#e4e4e4"})
    x, y = P(2, 4); a = P(1, 1); b = P(1, 4)
    arrow(d, k, a[0] + 6, a[1] + 4, x - 12, y - 4, f=DEEP); arrow(d, k, b[0], b[1], x, y - 10, f=DEEP)


def lcs(d, k):  # A B C B / B D C B : B-B, C-C, B-B
    x = lambda i: 24 + i * 50; col = {"A": "white", "D": "white", "B": BLUE, "C": GREEN}
    for i, j in ((1, 0), (2, 2), (3, 3)): line(d, k, x(i) + 20, 86, x(j) + 20, 158, w=4, f=DEEP)
    for y, s in ((46, "ABCB"), (158, "BDCB")):
        for i, ch in enumerate(s): rect(d, k, x(i), y, x(i) + 40, y + 40, col[ch])


def divide(d, k):  # 100 = 50 x 2, 50 = 10 x 5
    dot(d, k, 50, 70, 36, BLUE); arrow(d, k, 92, 70, 112, 70); dot(d, k, 146, 70, 23, "white"); dot(d, k, 198, 70, 23, "white")
    dot(d, k, 50, 176, 23, BLUE); arrow(d, k, 80, 176, 100, 176)
    for i in range(5): dot(d, k, 122 + i * 23, 176, 10, "white")


def diff(d, k):  # 셋째 줄만 다름
    for x, w3 in ((22, 40), (130, 64)):
        rect(d, k, x, 36, x + 88, 204)
        for i, w in enumerate((62, 50, w3, 66, 44)):
            y = 62 + i * 28
            if i == 2: d.rectangle([v * k for v in (x + 6, y - 9, x + 82, y + 9)], BLUE)
            line(d, k, x + 12, y, x + 12 + w, y, w=4)


def trace(d, k):  # (4,7) (3,7) -> (2,3) -> (1,0) (0,0)
    path = [(4, 7), (3, 7), (2, 3), (1, 0), (0, 0)]; P = grid7(d, k, {p: BLUE for p in path})
    for a, b in zip(path, path[1:]):
        (x0, y0), (x1, y1) = P(*a), P(*b); arrow(d, k, x0, y0, x1 + (9 if x1 != x0 else 0), y1 + (3 if x1 != x0 else 6), f=DEEP)


# ---------- 레슨 8
def threebox(d, k):  # [3, 9] [5, 7] [2, 8], 작은 카드가 파랑, 상자 2 를 고름
    for i, (a, b) in enumerate(((3, 9), (5, 7), (2, 8))):
        x = 14 + i * 74; rect(d, k, x + 10, 186 - a * 13, x + 30, 186, BLUE); rect(d, k, x + 36, 186 - b * 13, x + 56, 186)
        line(d, k, x, 150, x, 192, x + 66, 192, x + 66, 150, w=4)
    d.rounded_rectangle([v * k for v in (80, 54, 162, 208)], 10 * k, None, DEEP, 5 * k)


def fgh(d, k):  # 온 길(실선)과 남은 길 어림(점선)
    poly(d, k, [(28, 190), (64, 190), (64, 140), (112, 140)], f=INK, w=5); dash(d, k, 126, 134, 200, 72, w=4, f=DEEP, n=7)
    dot(d, k, 28, 190, 10, "white"); dot(d, k, 116, 140, 13, BLUE); line(d, k, 206, 72, 206, 28); d.polygon([(206 * k, 28 * k), (206 * k, 50 * k), (178 * k, 39 * k)], DEEP)


def wall(d, k):  # S.#. / ..#G / .... : 벽 뚫은 어림 4 와 돌아간 길 6
    P = lambda r, c: (40 + c * 53, 66 + r * 53)
    for r in range(3):
        for c in range(4): x, y = P(r, c); rect(d, k, x - 26, y - 26, x + 27, y + 27, "#555555" if (r, c) in ((0, 2), (1, 2)) else BLUE if (r, c) in ((0, 0), (1, 3)) else "white")
    pts = [P(*p) for p in ((0, 0), (0, 1), (1, 1), (2, 1), (2, 2), (2, 3))]; poly(d, k, pts, f=DEEP, w=5); arrow(d, k, *pts[-1], P(1, 3)[0], P(1, 3)[1] + 10, f=DEEP)


def gametree(d, k, cuts):
    R = (120, 32); M = [(42, 100), (120, 100), (198, 100)]
    for i, m in enumerate(M):
        edge(d, k, R, m, 12)
        for j in range(3):
            p = (m[0] + (j - 1) * 25, 178); c = (i, j) in cuts; edge(d, k, m, p, 11, w=2, f=GREY if c else INK, dashed=c)
            dot(d, k, *p, 9, "white" if c else BLUE)
            if c: cross(d, k, p[0], 206, 7)
    for p in [R] + M: dot(d, k, *p, 12, "white")


def ucb(d, k):  # A 는 8번 중 6승, B 는 2번 중 1승 -> B
    dot(d, k, 120, 34, 14, "white"); A, B = (66, 110), (178, 110); edge(d, k, (120, 34), A, 15); edge(d, k, (120, 34), B, 15, w=5, f=DEEP, head=True)
    dot(d, k, *A, 15, "white"); dot(d, k, *B, 15, BLUE)
    for i in range(8): dot(d, k, 33 + i % 4 * 22, 158 + i // 4 * 24, 8, "#777777" if i < 6 else "white")
    for i in range(2): dot(d, k, 167 + i * 22, 158, 8, "#777777" if i < 1 else "white")


# ---------- 레슨 9
def hills(d, k, vs, ball, goal, x0, w, u=17):
    line(d, k, 10, 210, 230, 210); bars(d, k, vs, x0, 210, w, u, (goal,), 0); return lambda i: (x0 + i * w + w / 2, 210 - vs[i] * u - 11)


def lunch(d, k): P = hills(d, k, (2, 5, 7, 4, 3, 6, 9), 2, 6, 15, 30); dot(d, k, *P(2), 10, RED); hop(d, k, P(1)[0], P(2)[0] - 12, P(1)[1], 12)


def valley(d, k):
    P = hills(d, k, (7, 4, 3, 6, 9), 0, 4, 20, 40, 16); dot(d, k, *P(0), 10, RED)
    for i in range(4): (x0, y0), (x1, y1) = P(i), P(i + 1); arrow(d, k, x0 + (14 if i == 0 else 4), y0 + (4 if i == 0 else 0), x1 - 4, y1 - 2, f=DEEP)


def heat(d, k):  # e^-0.2 = 82%, e^-2 = 14%
    for x, p, lv, c in ((62, math.exp(-.2), .85, RED), (178, math.exp(-2), .2, BLUE)):
        d.ellipse([v * k for v in (x - 42, 24, x + 42, 108)], "white", INK, 3 * k); d.pieslice([v * k for v in (x - 42, 24, x + 42, 108)], -90, -90 + 360 * p, BLUE, INK, 3 * k)
        d.rounded_rectangle([v * k for v in (x - 8, 126, x + 8, 206)], 8 * k, "white", INK, 3 * k); top = 200 - 70 * lv
        d.rectangle([v * k for v in (x - 4, top, x + 4, 208)], c); dot(d, k, x, 212, 13, c)


def crossover(d, k):  # 11|000 + 00|111 -> 11|111, 00|000
    for y, s in ((26, "11000"), (66, "00111"), (150, "11111"), (190, "00000")): row(d, k, 5, 45, y, 30, [i for i, c in enumerate(s) if c == "1"], h=26)
    dash(d, k, 105, 14, 105, 102, w=3, f=RED); arrow(d, k, 120, 108, 120, 136, f=DEEP)


def colormap(d, k):  # P-Q-R 이 서로 이웃, S 는 Q·R 과만 이웃
    q = lambda f, *p: d.polygon([(a * k, b * k) for a, b in p], f, INK, 3 * k)
    q(RED, (20, 24), (220, 24), (220, 84), (20, 84)); q(GREEN, (20, 84), (120, 84), (120, 156), (20, 156)); q(BLUE, (120, 84), (220, 84), (220, 156), (120, 156)); q(RED, (20, 156), (220, 156), (220, 216), (20, 216))


def rules(d, k):  # 열 + 기침 -> 의심, 의심 + 콧물 -> 감기
    a, b, c, m, z = (34, 50), (34, 118), (34, 196), (124, 84), (204, 140)
    for p, q in ((a, m), (b, m), (m, z), (c, z)): edge(d, k, p, q, 17, head=True, f=DEEP)
    for p in (a, b, c): dot(d, k, *p, 16, "white")
    dot(d, k, *m, 17, "#d3e2f4"); dot(d, k, *z, 20, BLUE)


# ---------- 레슨 10
def cells_ivf(d, k):  # 질문(+)에 가까운 두 셀만 뒤진다. 진짜 가장 가까운 점(빨강)은 옆 셀에
    S = [(48, 52), (128, 40), (204, 60), (52, 128), (130, 122), (206, 140), (54, 204), (134, 206), (206, 212)]; q = (122, 82)
    near = lambda x, y: min(range(9), key=lambda i: (S[i][0] - x) ** 2 + (S[i][1] - y) ** 2)
    pick = sorted(range(9), key=lambda i: (S[i][0] - q[0]) ** 2 + (S[i][1] - q[1]) ** 2)[:2]
    for y in range(8, 232):
        for x in range(8, 232):
            i = near(x, y); e = near(x + 1.5, y) != i or near(x, y + 1.5) != i
            if e or i in pick: d.rectangle([v * k for v in (x, y, x + 1, y + 1)], "#777777" if e else "#d6e4f5")
    pts = [(30, 40), (60, 70), (112, 22), (152, 38), (200, 36), (222, 84), (30, 110), (56, 150), (150, 150), (112, 138), (196, 168), (222, 128), (36, 196), (74, 216), (120, 196), (152, 220), (190, 200), (220, 222)]
    miss = (87, 84); assert near(*miss) not in pick and all(math.dist(q, miss) < math.dist(q, p) for p in pts)
    for p in pts: dot(d, k, *p, 5, BLUE if near(*p) in pick else "white")
    dot(d, k, *miss, 7, RED); line(d, k, q[0] - 9, q[1], q[0] + 9, q[1], w=4); line(d, k, q[0], q[1] - 9, q[0], q[1] + 9, w=4)


def bloomfp(d, k):  # 켜진 칸 1, 4, 7. c 는 1 과 7
    row(d, k, 10, 15, 150, 21, (1, 4, 7), h=32); X = lambda i: 25.5 + i * 21
    dot(d, k, 109, 50, 18, "white"); arrow(d, k, 98, 66, X(1) + 3, 140, f=DEEP); arrow(d, k, 120, 66, X(7) - 3, 140, f=DEEP)


def thirds(d, k):
    for i in range(3):
        x = 44 + i * 76; person(d, k, x, 44)
        for j in range(3): d.pieslice([v * k for v in (x - 30, 122, x + 30, 182)], -90 + j * 120, 30 + j * 120, BLUE if j == 0 else "white", INK, 2 * k)


def beam(d, k):  # A .5 -> .20 .15 / B .4 -> .36 .04 (막대 길이 = 점수)
    R, A, B = (24, 120), (84, 66), (84, 176)
    for p, q, w, f in ((R, A, 3, INK), (R, B, 5, DEEP)): edge(d, k, p, q, 12, w=w, f=f)
    for (n, y, v) in ((A, 40, .20), (A, 88, .15), (B, 150, .36), (B, 200, .04)):
        on = v == .36; line(d, k, n[0] + 12, n[1], 122, y, w=5 if on else 2, f=DEEP if on else INK); rect(d, k, 126, y - 12, 126 + v * 280, y + 12, BLUE if on else "white")
    dot(d, k, *R, 9, "white"); dot(d, k, *A, 14, "white"); dot(d, k, *B, 12, BLUE)


def fpcurve(d, k):  # (1 - e^(-k/10))^k, k = 1..20
    X, Y = lambda n: 20 + n * 10, lambda n: 206 - (1 - math.exp(-n / 10)) ** n * 1900
    line(d, k, 24, 16, 24, 208); line(d, k, 22, 208, 226, 208); poly(d, k, [(X(n / 5), Y(n / 5)) for n in range(5, 101)], w=4); dot(d, k, X(7), Y(7), 8, BLUE)


if __name__ == "__main__":
    a, b, c, z = (list(cut(f"algo-{n}")) for n in (1, 2, 3, 4))
    for t, w in [(a[0], 9), (a[8], 9)] + [(t, 3) for t in z]: ImageDraw.Draw(t).rectangle((0, 0, C - 1, C - 1), outline="white", width=w)  # 덜 잘린 칸막이 지우기
    D = lambda sheet, fns: [sheet.__setitem__(i, draw(f)) for i, f in fns.items()]
    D(a, {1: shake, 2: terms, 3: growth, 4: linear, 5: nest, 7: crossing, 9: jump, 11: pull, 12: stack, 13: pairs, 14: ring, 15: doubling_arrays,
          17: lockers, 18: chain, 19: probe, 20: inorder, 21: bst, 22: siftup, 23: lost})
    a[6], a[16] = z[9], z[14]
    D(b, {1: updown, 2: stable, 3: runs, 4: insert3, 5: pivot, 6: bsearch, 7: leaves4, 9: askfront, 10: nested4, 11: layers, 12: merge4, 13: queens4, 14: evenodd, 15: fourway,
          16: konig, 18: detour, 19: bfs, 20: dfs, 21: topo, 22: mst, 23: stale})
    D(c, {1: coins, 2: fibtree, 3: fillcell, 4: lcs, 5: divide, 6: diff, 7: trace, 9: threebox, 10: fgh, 11: wall, 12: lambda d, k: gametree(d, k, {(1, 1), (1, 2)}), 13: ucb,
          15: lambda d, k: gametree(d, k, {(1, 1), (1, 2), (2, 1), (2, 2)}), 17: lunch, 18: heat, 19: crossover, 20: colormap, 21: rules, 23: valley})
    e = z[:8]; D(e, {2: cells_ivf, 3: bloomfp, 4: thirds, 6: beam, 7: fpcurve})
    for n, t in (("algo-1", a), ("algo-2", b), ("algo-3", c), ("algo-4", e)): save(n, t)
