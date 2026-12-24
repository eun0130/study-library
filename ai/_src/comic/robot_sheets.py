"""AI 로봇 그림 장: 생성 그림 + 개수·각도·비율이 뜻인 칸은 직접 그린다."""
import math, random
from PIL import ImageOps
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY

RED = "#d98880"


def poly(d, k, pts, f="white", w=2):
    d.polygon([(x * k, y * k) for x, y in pts], f, INK, w * k)


def tori(d, k, x, y, deg, r=16, f=BLUE):  # 위에서 본 토리: 몸통, 양옆 바퀴, 앞쪽 표시(각도는 반시계)
    a = math.radians(deg); c, s = math.cos(a), -math.sin(a)
    P = lambda u, v: (x + u * c + v * s, y + u * s - v * c)
    for v in (-r - 3, r + 3): poly(d, k, [P(p * r, v + q) for p, q in ((-.6, -3), (.6, -3), (.6, 3), (-.6, 3))], INK, 1)
    dot(d, k, x, y, r, f); line(d, k, *P(r * .2, 0), *P(r, 0), w=3)


def arm(d, k, x, y, q1, q2, L, w=9, f="white", grey=False):  # 2링크 팔
    a, b = math.radians(q1), math.radians(q1 + q2); e = (x + L * math.cos(a), y - L * math.sin(a)); h = (e[0] + L * math.cos(b), e[1] - L * math.sin(b))
    ink = GREY if grey else INK
    line(d, k, x, y, *e, *h, w=w, f=ink); line(d, k, x, y, *e, *h, w=w - 5, f=f)
    for p in ((x, y), e, h): dot(d, k, *p, w * .62, DEEP if p == e and not grey else "white")
    return e, h


def arc(d, k, x, y, r, a0, a1, f=DEEP, w=3, head=True):  # 반시계 a0 -> a1 (도)
    n = 24; p = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n); p += [x + r * math.cos(a), y - r * math.sin(a)]
    line(d, k, *p, w=w, f=f)
    if head:
        t = math.radians(a1 + (90 if a1 > a0 else -90)); X, Y = p[-2:]
        d.polygon([((X + 8 * math.cos(t + u)) * k, (Y - 8 * math.sin(t + u)) * k) for u in (0, 2.3, -2.3)], f)


def six(d, k):  # 위치 화살표 3 + 회전 화살표 3
    for a in (90, 210, 330):
        x, y = 120 + 82 * math.cos(math.radians(a)), 124 - 82 * math.sin(math.radians(a))
        arrow(d, k, 120, 124, x, y)
        u, v = math.cos(math.radians(a)), -math.sin(math.radians(a)); cx, cy = 120 + 62 * u, 124 + 62 * v; p = []
        for i in range(21):  # 축을 감싸는 납작한 고리
            t = math.radians(-60 + 300 * i / 20); p += [cx + 18 * math.cos(t) * -v + 6 * math.sin(t) * u, cy + 18 * math.cos(t) * u + 6 * math.sin(t) * v]
        line(d, k, *p, w=3, f=DEEP); arrow(d, k, p[-6], p[-5], p[-2], p[-1], DEEP)
    c = [(120 + 30 * math.cos(math.radians(30 + 60 * i)), 124 - 30 * math.sin(math.radians(30 + 60 * i))) for i in range(6)]
    poly(d, k, c, BLUE, 3)
    for i in (1, 3, 5): line(d, k, 120, 124, *c[i - 1 if i else 5], w=2)


def nine(d, k):  # 직원 9명에 로봇 1대
    for i in range(9): person(d, k, 34 + i % 3 * 44, 36 + i // 3 * 68)
    rect(d, k, 164, 196, 214, 212, BLUE); arm(d, k, 189, 194, 105, -100, 58, w=13, f=BLUE)
    line(d, k, 8, 214, 232, 214, w=2)


def sidestep(d, k):  # 45도 돌고, 가고, 되돌리기: 옆으로 1, 앞으로 1
    for x in (62, 178): dash(d, k, x, 14, x, 228, f=GREY, n=14)
    tori(d, k, 62, 188, 90, f="white"); tori(d, k, 178, 72, 90)
    arrow(d, k, 82, 168, 156, 94, DEEP)
    arrow(d, k, 92, 200, 146, 200, RED); line(d, k, 108, 186, 128, 214, w=4, f=RED); line(d, k, 128, 186, 108, 214, w=4, f=RED)


def targets(d, k):  # A: 모였지만 빗나감, B: 평균은 가운데지만 흩어짐
    for x in (62, 178):
        for r, f in ((52, "white"), (34, "white"), (16, BLUE)): dot(d, k, x, 120, r, f)
    for a, b in ((90, 94), (96, 90), (95, 99)): dot(d, k, a, b, 4)
    for a, b in ((178, 80), (143, 142), (213, 138)): dot(d, k, a, b, 4)


def roll(d, k):  # 바퀴 두 바퀴 반
    r = 12; c = 2 * math.pi * r; line(d, k, 14, 150, 230, 150)
    for n in (0, 1, 2, 2.5):
        x = 26 + c * n; last = n == 2.5; dot(d, k, x, 150 - r, r, BLUE if last else "white")
        line(d, k, x, 150 - r, x, 150 - r + (r if n % 1 == 0 else -r), w=3)
    for n in (0, 1, 2):
        w = c if n < 2 else c / 2; x = 26 + c * n
        d.arc(((x + 3) * k, 92 * k, (x + w - 3) * k, 132 * k), 180, 360, DEEP, 3 * k)
    line(d, k, 26, 168, 26 + 2.5 * c, 168, w=3, f=DEEP)
    for x in (26, 26 + 2.5 * c): line(d, k, x, 160, x, 176, w=3, f=DEEP)


def thirty(d, k):  # 30도
    dash(d, k, 40, 182, 226, 182, f=INK, n=14); a = math.radians(30)
    arrow(d, k, 40, 182, 40 + 190 * math.cos(a), 182 - 190 * math.sin(a), DEEP); arc(d, k, 40, 182, 104, 0, 29)
    tori(d, k, 40, 182, 30)


def calib(d, k):  # 진짜 선, 한 점만 맞춘 선(기울기를 과장)
    line(d, k, 24, 20, 24, 214, 224, 214)
    line(d, k, 24, 214, 214, 74, w=4, f=DEEP); dash(d, k, 24, 214, 214, 26, w=4, f=RED, n=12)
    dot(d, k, 24, 214, 8, BLUE); dot(d, k, 160, 214 - 136 * 140 / 190, 8, BLUE)


def axes(d, k, x=50, y=190, u=100):
    line(d, k, x, y - u - 34, x, y, x + u + 34, y, w=2)
    for t in (x + u,): line(d, k, t, y - 4, t, y + 4, w=2)
    line(d, k, x - 4, y - u, x + 4, y - u, w=2)


def ruler(d, k):
    axes(d, k); arm(d, k, 50, 190, 0, 90, 100, 12, BLUE); dot(d, k, 150, 90, 8, DEEP)


def quarter(d, k):
    axes(d, k); arc(d, k, 50, 190, 100, 4, 84); dot(d, k, 150, 190, 9, "white"); dot(d, k, 50, 90, 9, BLUE)


def twosol(d, k):
    axes(d, k); arm(d, k, 50, 190, 90, -90, 100, 12); arm(d, k, 50, 190, 0, 90, 100, 12, BLUE); dot(d, k, 150, 90, 9, DEEP)


def reach(d, k):  # 반지름 2인 원판, 점 (2, 1)
    u = 54; x, y = 114, 128
    d.ellipse(((x - 2 * u) * k, (y - 2 * u) * k, (x + 2 * u) * k, (y + 2 * u) * k), "#e6eef9", DEEP, 3 * k)
    arm(d, k, x, y, 26.6, 0, u, 8); px, py = x + 2 * u, y - u
    dot(d, k, px, py, 6, RED)


def diff(d, k):  # 오른쪽 바퀴가 더 빠르면 왼쪽으로 호
    tori(d, k, 150, 186, 90, 26)
    arrow(d, k, 121, 172, 121, 140); arrow(d, k, 179, 172, 179, 104)
    arc(d, k, 68, 150, 82, 8, 88)


def elbow(d, k):  # 손끝 1 cm 마다 팔꿈치가 돈 각도
    line(d, k, 14, 208, 226, 208)
    for i, (r, v) in enumerate(((1.0, .66), (1.5, .87), (1.9, 1.88), (1.99, 11.46))):
        x = 22 + i * 52; h = v * 9.5; rect(d, k, x + 6, 208 - h, x + 36, 208, DEEP if i == 3 else BLUE)
        q = math.acos(r / 2); L = 21; y = 208 - h - 14
        line(d, k, x + 21 - r * L / 2, y, x + 21, y - L * math.sin(q), x + 21 + r * L / 2, y, w=4); dot(d, k, x + 21, y - L * math.sin(q), 4, BLUE)


def errs(d, k):  # e_ss = 1/(1+2Kp), Kp = 1, 4, 19
    line(d, k, 24, 208, 216, 208)
    for i, kp in enumerate((1, 4, 19)): rect(d, k, 38 + i * 62, 208 - 540 / (1 + 2 * kp), 76 + i * 62, 208, BLUE)


def sim(kp, ki, T=1.5, dt=.01):
    y = i = 0; o = [0]
    for _ in range(int(T / dt)):
        e = 1 - y; u = kp * e + ki * i; i += e * dt; y += dt * (-y + 2 * u) / .5; o.append(y)
    return o


def pi_curve(d, k):  # 점선 목표, 회색 P만(0.889), 파랑 PI
    X, Y = lambda i: 24 + i * 1.32, lambda v: 208 - v * 150
    line(d, k, 24, 24, 24, 208, 226, 208); dash(d, k, 24, Y(1), 226, Y(1), n=16)
    for (a, b), c in (((4, 0), "#8a8a8a"), ((4, 8), DEEP)): line(d, k, *[q for i, v in enumerate(sim(a, b)) for q in (X(i), Y(v))], w=5, f=c)


def jitter(d, k):  # 위: 넓은 간격으로 잰 속도, 아래: 촘촘히 잰 속도. 점선이 진짜 속도
    R = random.Random(5)
    for y0, n, amp in ((52, 6, 5), (162, 40, 50)):
        dash(d, k, 14, y0, 228, y0, f=INK, n=16); p = []
        for i in range(n): p += [18 + i * 204 / (n - 1), y0 + R.uniform(-amp, amp)]
        line(d, k, *p, w=3, f=DEEP)
        if n < 10:
            for i in range(n): dot(d, k, p[2 * i], p[2 * i + 1], 4, BLUE)
    line(d, k, 10, 98, 230, 98, w=1, f=GREY)


def onedeg(d, k):  # 방향이 조금 틀어져 옆으로 벗어남(과장)
    dash(d, k, 44, 176, 218, 176, n=14); arrow(d, k, 44, 176, 208, 128, DEEP); tori(d, k, 34, 178, 16, 14)
    line(d, k, 220, 128, 220, 176, w=3, f=RED); line(d, k, 212, 128, 228, 128, w=3, f=RED); line(d, k, 212, 176, 228, 176, w=3, f=RED)


def bells(d, k):  # 분산 1.5 와 0.375: 폭은 절반, 높이는 두 배
    for s, c, f, m in ((44, "#8a8a8a", None, 96), (22, DEEP, BLUE, 136)):
        p = [q for x in range(10, 231, 3) for q in (x, 206 - 3700 / s * math.exp(-((x - m) / s) ** 2 / 2))]
        if f: d.polygon([v * k for v in p], f)
        line(d, k, *p, w=4, f=c)
        g = g if f else p
    line(d, k, *g, w=3, f="#8a8a8a"); line(d, k, 10, 206, 230, 206)


def loop(d, k):  # 왼쪽: 어긋나 안 닫힌 지도, 오른쪽: 닫힌 지도
    P = [(18, 84), (18, 168), (98, 168), (98, 84)]
    line(d, k, 20, 92, 24, 170, 100, 160, 92, 70, 34, 72, w=4, f="#8a8a8a"); dot(d, k, 20, 92, 7, "white"); dot(d, k, 34, 72, 7, RED)
    arrow(d, k, 110, 122, 126, 122)
    line(d, k, 142, 82, 142, 164, 222, 164, 222, 82, 142, 82, w=5, f=DEEP); dot(d, k, 142, 82, 8, BLUE)


def bowl(d, k):  # (1-k)^2*1.5 + k^2*0.5
    X, Y = lambda v: 28 + v * 184, lambda s: 212 - s * 118
    line(d, k, 28, 24, 28, 212, 222, 212)
    line(d, k, *[q for i in range(51) for q in (X(i / 50), Y((1 - i / 50) ** 2 * 1.5 + (i / 50) ** 2 * .5))], w=5, f=DEEP)
    dash(d, k, X(.75), Y(.375) + 10, X(.75), 212, f=GREY, n=5); dot(d, k, X(.75), Y(.375), 9, BLUE)


def door(d, k):  # 문 0.8, 부풀린 0.3씩, 토리 지름 0.6 (1 m = 190칸)
    m = 190; a, b = 120 - .4 * m, 120 + .4 * m
    rect(d, k, 0, 84, a, 104, "#666666"); rect(d, k, b, 84, 240, 104, "#666666")
    for x, s in ((a, 1), (b, -1)):
        rect(d, k, min(x, x + s * .3 * m), 84, max(x, x + s * .3 * m), 104, "#d5e2f3", 1)
    dash(d, k, 120 - .1 * m, 58, 120 - .1 * m, 128, f=DEEP, w=3); dash(d, k, 120 + .1 * m, 58, 120 + .1 * m, 128, f=DEEP, w=3)
    dot(d, k, 120, 174, .3 * m, "white"); dot(d, k, 120, 174, 6, DEEP); arrow(d, k, 120, 164, 120, 60, DEEP)


def flood(d, k):  # 같은 출발·목표: Dijkstra(왼쪽)와 A*(오른쪽)가 펼친 칸
    n, s = 9, (4, 3); g = (4, 7)
    for j in (0, 1):
        for r in range(n):
            for c in range(n):
                D = abs(r - s[0]) + abs(c - s[1]); h = abs(r - g[0]) + abs(c - g[1])
                on = D < 4 if j == 0 else D + h == 4
                x, y = 7 + j * 118 + c * 12, 66 + r * 12
                rect(d, k, x, y, x + 12, y + 12, BLUE if on else "white", 1)
        for p, f in ((s, INK), (g, RED)): dot(d, k, 13 + j * 118 + p[1] * 12, 72 + p[0] * 12, 5, f)


def fgh(d, k):  # 출발 (0,0), 지금 (1,3), 목표 (4,7)
    S = 26; X, Y = lambda c: 29 + c * S, lambda r: 68 + r * S
    for r in range(5):
        for c in range(8): rect(d, k, X(c) - 13, Y(r) - 13, X(c) + 13, Y(r) + 13, "white", 1)
    line(d, k, X(0), Y(0), X(3), Y(0), X(3), Y(1), w=6, f=DEEP); dash(d, k, X(3), Y(1), X(7), Y(1), w=4, f=DEEP, n=8); dash(d, k, X(7), Y(1), X(7), Y(4), w=4, f=DEEP, n=6)
    dot(d, k, X(0), Y(0), 7); dot(d, k, X(3), Y(1), 9, BLUE); dot(d, k, X(7), Y(4), 8, RED)


def rrt(d, k):
    R = random.Random(11); N = [(24, 212)]; par = [None]; g = (212, 32); obs = [(84, 92, 124, 240), (150, 0, 180, 122)]
    hit = lambda x, y: any(a - 5 < x < c + 5 and b - 5 < y < e + 5 for a, b, c, e in obs) or not (8 < x < 232 and 8 < y < 232)
    while True:
        q = (R.uniform(8, 232), R.uniform(8, 232)); i = min(range(len(N)), key=lambda j: math.dist(N[j], q)); a = N[i]; t = math.atan2(q[1] - a[1], q[0] - a[0])
        p = (a[0] + 17 * math.cos(t), a[1] + 17 * math.sin(t))
        if hit(*p) or hit((a[0] + p[0]) / 2, (a[1] + p[1]) / 2): continue
        N.append(p); par.append(i)
        if math.dist(p, g) < 17: break
    for a, b, c, e in obs: rect(d, k, a, max(b, 4), c, min(e, 236), "#d8d8d8", 2)
    for p, i in zip(N[1:], par[1:]): line(d, k, *p, *N[i], w=2, f="#8a8a8a")
    j = len(N) - 1; line(d, k, *N[j], *g, w=5, f=DEEP)
    while par[j] is not None: line(d, k, *N[j], *N[par[j]], w=5, f=DEEP); j = par[j]
    dot(d, k, *N[0], 8); dot(d, k, *g, 8, RED)


def hug(d, k):  # 짧은 길 10칸 중 8칸이 벽 옆, 돌아가는 길 14칸
    S = 20; X, Y = lambda c: 20 + c * S, lambda r: 80 + r * S
    rect(d, k, X(1) - 10, Y(3) + 10, X(8) + 10, Y(5) + 10, "#666666")
    dash(d, k, X(0), Y(3), X(10), Y(3), w=4, f=RED, n=16)
    line(d, k, X(0), Y(3), X(0), Y(1), X(10), Y(1), X(10), Y(3), w=6, f=DEEP)
    dot(d, k, X(0), Y(3), 8); dot(d, k, X(10), Y(3), 8, BLUE)


def tf(d, k):  # 몸체 (2,1) 위쪽을 봄, 점 (2, 2.2)
    u = 66; X, Y = lambda v: 28 + v * u, lambda v: 212 - v * u
    arrow(d, k, X(0), Y(0), 228, Y(0)); arrow(d, k, X(0), Y(0), X(0), 18)
    for v in (1, 2): line(d, k, X(v), 207, X(v), 217, w=2); line(d, k, 23, Y(v), 33, Y(v), w=2)
    dash(d, k, X(0), Y(2.2), X(2), Y(2.2), f=GREY, n=10); dash(d, k, X(2), Y(0), X(2), Y(1) + 20, f=GREY, n=4)
    tori(d, k, X(2), Y(1), 90, 18); dot(d, k, X(2), Y(1.2), 5, "white"); dash(d, k, X(2), Y(1.2) - 6, X(2), Y(2.2) + 10, w=3, f=DEEP, n=5); dot(d, k, X(2), Y(2.2), 9, RED)


def pinhole(d, k):  # 닮은 삼각형: 60/600 = 5/50
    dot(d, k, 26, 90, 6); a = lambda x: 90 + (x - 26) * .42
    line(d, k, 26, 90, 222, 90, w=2); line(d, k, 26, 90, 206, a(206), w=2)
    line(d, k, 84, 60, 84, 136, w=3); line(d, k, 84, 90, 84, a(84), w=7, f=DEEP)
    rect(d, k, 192, a(206) - 14, 220, a(206) + 14, BLUE); line(d, k, 206, 90, 206, a(206) - 15, w=7, f=DEEP)


def offset(d, k):  # 벌림 8, 물건 6, 여유 1씩, 0.87 빗나감 (1 cm = 22칸)
    u = 22; c = 120
    dash(d, k, c, 26, c, 214, f=GREY, n=12); x = c + .87 * u
    rect(d, k, x - 3 * u, 132, x + 3 * u, 200, BLUE); dash(d, k, x, 118, x, 214, f=DEEP, w=3, n=7)
    rect(d, k, c - 4 * u - 14, 40, c + 4 * u + 14, 58)
    for a, b in ((c - 4 * u - 14, c - 4 * u), (c + 4 * u, c + 4 * u + 14)): rect(d, k, a, 58, b, 170)


def corridor(d, k):
    for y in (22, 218): line(d, k, 8, y, 232, y, w=4)
    dash(d, k, 8, 120, 232, 120, f=GREY, n=16)


def demos(d, k):  # 1 cm = 1칸: 시범은 중앙 ±10, 토리는 80 벗어남
    corridor(d, k); R = random.Random(2)
    d.rectangle((8 * k, 110 * k, 232 * k, 130 * k), "#d5e2f3")
    for _ in range(4): line(d, k, *[q for x in range(10, 232, 18) for q in (x, 120 + R.uniform(-9, 9))], w=2, f=DEEP)
    tori(d, k, 160, 200, 0, 12, RED); dash(d, k, 160, 134, 160, 180, f=RED, n=5, w=3)


def labels(d, k):  # 밀려난 자리마다 중앙으로 돌아오는 정답 화살표
    corridor(d, k)
    for x, y in ((40, 192), (92, 48), (140, 186)):
        s = 1 if y < 120 else -1; tori(d, k, x, y, 0, 12, "white"); arrow(d, k, x + 14, y + s * 18, x + 34, 120 - s * 8, DEEP)
    person(d, k, 206, 164, BLUE); line(d, k, 194, 180, 172, 172, w=3)


def slow(d, k):  # 멀면 빠르게, 가까우면 느리게, 더 가까우면 멈춤
    for i, (x, v) in enumerate(((206, 76), (150, 26), (92, 0))):
        y = 20 + i * 76; person(d, k, 26, y + 6); tori(d, k, x, y + 26, 180, 15)
        if v: arrow(d, k, x - 24, y + 26, x - 24 - v, y + 26, DEEP)
        else: line(d, k, x - 28, y + 6, x - 28, y + 46, w=6, f=RED)
        if i < 2: line(d, k, 8, y + 62, 232, y + 62, w=1, f=GREY)


def gap(d, k):  # 0.48 + 0.05 + 0.05 + 0.10 = 0.68
    x = 22; m = 196 / .68
    for v, f in ((.48, BLUE), (.05, DEEP), (.05, "white"), (.10, "#d8d8d8")): rect(d, k, x, 164, x + v * m, 190, f); x += v * m
    person(d, k, 24, 98); line(d, k, 24, 118, 24, 134, w=3); arrow(d, k, 46, 122, 100, 122)
    rect(d, k, 196, 138, 230, 152, BLUE); arm(d, k, 213, 136, 115, 50, 38, 11, BLUE)
    line(d, k, 8, 153, 232, 153, w=2); line(d, k, 22, 204, 218, 204, w=2)
    for a in (22, 218): line(d, k, a, 198, a, 210, w=2)


def shrink(d, k):  # S: 0.68, 로봇 속도 절반 0.655, 반응 0.575, 정지 0.52
    for i, v in enumerate((.68, .655, .575, .52)):
        y = 30 + i * 48; rect(d, k, 22, y, 22 + v * 290, y + 30, ("white", BLUE, BLUE, DEEP)[i])
        if i: line(d, k, 22 + v * 290 + 2, y + 15, 219, y + 15, w=2, f=GREY)
    dash(d, k, 22 + .68 * 290, 18, 22 + .68 * 290, 214, f=INK, n=14); line(d, k, 22, 14, 22, 216)


def over(tile, fn):  # 생성 그림 위에 덧그리기
    im = tile.resize((C * 4, C * 4), Image.LANCZOS); fn(ImageDraw.Draw(im), 4)
    return im.resize((C, C), Image.LANCZOS)


def ownwheel(d, k):  # 화살표를 자기 바퀴 축으로
    d.polygon([(x * k, y * k) for x, y in ((50, 144), (80, 144), (84, 196), (76, 222), (46, 222), (49, 186), (45, 168))], "white")
    dash(d, k, 63, 146, 58, 172, w=2, f=DEEP, n=5); arrow(d, k, 58, 172, 27, 186, DEEP); dot(d, k, 23.5, 187, 4, BLUE)


def cube(d, k):  # 손에 든 3 x 3 x 3 큐브
    A, F, R, B = (91.5, 79), (144, 100), (205, 69), (150, 42.5); a, f, r = (91.5, 139), (144, 163.5), (204, 131.5)
    for n, (p, q, s, t) in enumerate(((A, F, f, a), (F, R, r, f), (B, R, F, A))):
        P = lambda u, v: tuple((p[i] * (1 - u) + q[i] * u) * (1 - v) + (t[i] * (1 - u) + s[i] * u) * v for i in (0, 1))
        for i in range(3):
            for j in range(3):
                poly(d, k, [P(i / 3, j / 3), P((i + 1) / 3, j / 3), P((i + 1) / 3, (j + 1) / 3), P(i / 3, (j + 1) / 3)],
                     BLUE if (i, j) in (((0, 0), (2, 1)), ((1, 2), (2, 0)), ((1, 1), (0, 2)))[n] else "white", 2)


def nodes(d, k):  # 로봇 한 대 안의 프로그램(창) 다섯 개. 가운데 없이 서로 잇는다
    for x in (62, 178): dot(d, k, x, 208, 19, "white"); dot(d, k, x, 208, 5)
    line(d, k, 120, 34, 120, 16); dot(d, k, 120, 13, 6, BLUE)
    d.rounded_rectangle((18 * k, 32 * k, 222 * k, 196 * k), 24 * k, "white", INK, 3 * k)
    N = [(120 + 70 * math.cos(math.radians(90 + 72 * i)), 118 - 56 * math.sin(math.radians(90 + 72 * i))) for i in range(5)]
    for i in range(5):
        for j in range(i): line(d, k, *N[i], *N[j], w=2, f=DEEP)
    for x, y in N: rect(d, k, x - 18, y - 14, x + 18, y + 14); rect(d, k, x - 18, y - 14, x + 18, y - 6, BLUE)


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"robot-{n}")) for n in range(1, 5))
    a[3], a[4], a[9], a[14] = e[20], e[21], e[19], e[18]
    a[10] = over(a[10], ownwheel); c[17] = ImageOps.mirror(c[17]); c[22] = over(c[22], cube)  # c[17]: 정면에서 본 좌핸들
    b[0], b[9], b[16] = e[14], e[16], e[22]
    c[7], c[15] = e[10], e[11]
    for i, f in ((5, six), (6, nine), (7, sidestep), (11, targets), (12, roll), (13, thirty), (15, calib), (18, ruler), (19, quarter), (20, twosol),
                 (21, reach), (22, diff), (23, elbow)): a[i] = draw(f)
    for i, f in ((4, errs), (5, pi_curve), (7, jitter), (11, onedeg), (12, bells), (13, loop), (15, bowl), (18, door), (19, flood), (20, fgh), (21, rrt), (23, hug)): b[i] = draw(f)
    for i, f in ((4, nodes), (5, tf), (10, pinhole), (11, offset), (18, demos), (19, labels)): c[i] = draw(f)
    for i, f in ((3, slow), (4, gap), (7, shrink)): e[i] = draw(f)
    for n, t in (("robot-1", a), ("robot-2", b), ("robot-3", c), ("robot-4", e[:8])): save(n, t)
