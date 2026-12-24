"""AI 응용 그림 장: 생성 그림 + 겹침·격자·Q표처럼 위치와 개수가 뜻인 칸은 직접 그린다."""
import math, random
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, RED, DEEP, GREY
SOFT = "#e4ebf4"


def poly(d, k, pts, f="white", w=2):
    d.polygon([(x * k, y * k) for x, y in pts], f, INK, w * k)


def cat(d, k, x, y, s=1, f="white"):  # 앉은 고양이 (x 가운데, y 바닥)
    d.ellipse(((x - 15 * s) * k, (y - 34 * s) * k, (x + 15 * s) * k, y * k), f, INK, 2 * k)
    for m in (-1, 1): poly(d, k, [(x + m * 11 * s, y - 44 * s), (x + m * 12 * s, y - 60 * s), (x + m * 2 * s, y - 50 * s)], f)
    d.ellipse(((x - 13 * s) * k, (y - 53 * s) * k, (x + 13 * s) * k, (y - 28 * s) * k), f, INK, 2 * k)
    for m in (-1, 1): dot(d, k, x + m * 5 * s, y - 42 * s, 1, INK)


def car(d, k, x, y, f="white", s=1):  # 옆모습 (x 가운데, y 바닥)
    poly(d, k, [(x + a * s, y + b * s) for a, b in ((-26, -7), (-26, -17), (-14, -19), (-7, -29), (10, -29), (17, -19), (26, -16), (26, -7))], f)
    for m in (-14, 14): dot(d, k, x + m * s, y - 6 * s, 5.5 * s, INK)


def flag(d, k, x, y, f=DEEP):
    line(d, k, x, y, x, y - 34); poly(d, k, [(x, y - 34), (x + 20, y - 27), (x, y - 20)], f, 1)


# ── 레슨 1
def answers(d, k):  # 한 줄 요약 / 네모 / 색칠
    for y, m in ((14, 0), (90, 1), (166, 2)):
        rect(d, k, 72, y, 168, y + 66); cat(d, k, 120, y + 62, 1, BLUE if m == 2 else "white")
        if m == 0: rect(d, k, 180, y + 24, 230, y + 42, BLUE)
        if m == 1:
            for p in ((100, y + 1, 140, y + 1), (140, y + 1, 140, y + 64), (140, y + 64, 100, y + 64), (100, y + 64, 100, y + 1)): line(d, k, *p, w=4, f=DEEP)


def threegrids(d, k):  # 3칸 x 2칸 세 장
    for i, f in enumerate(("#f0c9c4", "#cfe3c8", BLUE)):
        for r in range(2):
            for c in range(3): rect(d, k, 22 + i * 34 + c * 42, 34 + i * 40 + r * 42, 64 + i * 34 + c * 42, 76 + i * 40 + r * 42, f)


def segment(d, k):  # 위: 둘 다 같은 색, 아래: 한 대씩 다른 색
    for y, a in ((100, BLUE), (206, "#e8b9a0")):
        car(d, k, 88, y, BLUE, 1.7); car(d, k, 156, y, a, 1.7)
    line(d, k, 14, 120, 226, 120, w=1, f=GREY)


def scene(d, k, x, y, m=1, dark=False, z=1):  # 집과 나무 (m=-1 이면 좌우 반전)
    sky, w = ("#9aa3b0", "#c9ced6") if dark else ("white", "white")
    rect(d, k, x, y, x + 96, y + 84, sky); X = lambda v: x + 48 + m * v * z; Y = lambda v: y + 84 - v * z
    line(d, k, X(20), Y(2), X(20), Y(26), w=4); dot(d, k, X(20), Y(36), 13 * z, BLUE)
    poly(d, k, [(X(-34), Y(2)), (X(-34), Y(30)), (X(-4), Y(30)), (X(-4), Y(2))], w); poly(d, k, [(X(-40), Y(30)), (X(-19), Y(50)), (X(2), Y(30))], BLUE)


def augment(d, k):
    scene(d, k, 18, 26); scene(d, k, 126, 26, -1); scene(d, k, 18, 130, z=1.35); scene(d, k, 126, 130, dark=True)
    for b in ((0, 118, 17, 230), (115, 118, 125, 230), (0, 112, 116, 129)): d.rectangle([v * k for v in b], "white")   # 잘라 낸 칸 밖 정리
    rect(d, k, 18, 130, 114, 214, None)


def errors(d, k):  # 26.2 대 15.3
    line(d, k, 40, 206, 200, 206)
    for x, v, f in ((82, 26.2, "white"), (158, 15.3, BLUE)): rect(d, k, x - 24, 206 - v * 6, x + 24, 206, f)


def walker(d, k, x, y, h, f):  # 발이 y, 키 h
    r = h / 9; dot(d, k, x, y - h + r, r, "white")
    d.rounded_rectangle(((x - h * .13) * k, (y - h * .77) * k, (x + h * .13) * k, (y - h * .36) * k), h * .06 * k, f, INK, 2 * k)
    for m in (-1, 1): line(d, k, x + m * h * .06, y - h * .37, x + m * h * .08, y, w=3 if h > 50 else 2)


def far(d, k):  # 거리 1, 2, 4 -> 키 1, 1/2, 1/4. 지평선 y=70, 발은 지평선 아래로 같은 비율
    line(d, k, 10, 70, 230, 70, w=2, f=GREY); line(d, k, 120, 70, 6, 226, w=2, f=GREY); line(d, k, 120, 70, 234, 226, w=2, f=GREY)
    for x, h, f in ((66, 160, BLUE), (140, 80, BLUE), (182, 40, BLUE)): walker(d, k, x, 70 + h * .9, h, f)


# ── 레슨 2
def keepone(d, k):  # 네모 넷 중 굵은 하나
    walker(d, k, 120, 206, 160, "white")
    for x0, y0, x1, y1 in ((66, 26, 158, 200), (84, 50, 186, 226), (60, 54, 150, 224)):
        for p in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)): dash(d, k, *p, f=GREY, n=12)
    d.rectangle((76 * k, 36 * k, 166 * k, 214 * k), None, DEEP, 5 * k)


def iou(d, k):  # (0,0,4,4) 와 (2,2,6,6)
    u, o = 32, 24
    for r in range(6):
        for c in range(6):
            a, b = r < 4 and c < 4, r > 1 and c > 1
            if a or b: d.rectangle(((o + c * u) * k, (o + r * u) * k, (o + c * u + u) * k, (o + r * u + u) * k), BLUE if a and b else SOFT if a else "white", GREY, k)
    for s in (0, 2): d.rectangle(((o + s * u) * k, (o + s * u) * k, (o + (s + 4) * u) * k, (o + (s + 4) * u) * k), None, INK, 4 * k)


def ranks(d, k):  # TP FP TP FP TP
    for i in range(5):
        x, ok = 14 + i * 43, i % 2 == 0; rect(d, k, x, 98, x + 39, 146, BLUE if ok else "white")
        if ok: line(d, k, x + 9, 123, x + 17, 132, x + 30, 112, w=4)
        else: line(d, k, x + 11, 113, x + 28, 131, w=4); line(d, k, x + 28, 113, x + 11, 131, w=4)


def nms(d, k):  # 겹친 두 쌍에서 하나씩만
    for x, y in ((20, 24), (112, 128)):
        for p in ((x + 16, y, x + 108, y), (x + 108, y, x + 108, y + 84), (x + 108, y + 84, x + 16, y + 84), (x + 16, y + 84, x + 16, y)): dash(d, k, *p, f=GREY, n=10)
        d.rectangle((x * k, y * k, (x + 92) * k, (y + 84) * k), None, DEEP, 5 * k)
        cx, cy = x + 100, y + 14; line(d, k, cx - 8, cy - 8, cx + 8, cy + 8, w=4, f=RED); line(d, k, cx + 8, cy - 8, cx - 8, cy + 8, w=4, f=RED)


def fps(d, k):  # 9 x 5 = 45장
    for i in range(45):
        x, y = 12 + i % 9 * 24.4, 46 + i // 9 * 31; rect(d, k, x, y, x + 20, y + 25, BLUE if i == 44 else "white")
        line(d, k, x + 3, y + 21, x + 9, y + 12, x + 13, y + 17, x + 17, y + 13, w=1)


def shifts(d, k):  # 같은 5픽셀: 한 변 20 과 그보다 큰 것 (1픽셀 = 1.8, 아래 상자는 약 88픽셀)
    for x, y, s in ((92, 14, 20), (22, 70, 88)):
        u, g = s * 1.8 if s == 20 else 158, 9
        d.rectangle((x * k, y * k, (x + u + g) * k, (y + u) * k), SOFT); d.rectangle(((x + g) * k, y * k, (x + u) * k, (y + u) * k), BLUE)
        d.rectangle((x * k, y * k, (x + u) * k, (y + u) * k), None, INK, 2 * k); d.rectangle(((x + g) * k, y * k, (x + u + g) * k, (y + u) * k), None, DEEP, 3 * k)


# ── 레슨 3
def pixelroad(d, k):  # 굽은 길을 칸마다 칠한다
    for r in range(10):
        mid = 4.6 + 2.6 * math.sin((r + 1) * .62); half = .55 + r * .16
        for c in range(10): rect(d, k, 20 + c * 20, 20 + r * 20, 40 + c * 20, 40 + r * 20, BLUE if abs(c + .5 - mid) <= half + .3 else "white", 1)
    rect(d, k, 20, 20, 220, 220, None, 3)


def patches(d, k):  # 6x6 -> 3x3 네 조각
    for r in range(6):
        for c in range(6):
            x, y = 14 + c * 32 + (c > 2) * 20, 14 + r * 32 + (r > 2) * 20; rect(d, k, x, y, x + 32, y + 32, BLUE if (r > 2) == (c > 2) else "white")


def unet(d, k):
    for i, (h, y) in enumerate(((84, 20), (54, 112), (30, 178))):
        for m in (-1, 1):
            x = 120 + m * (92 - i * 32); rect(d, k, x - 10, y, x + 10, y + h, "white" if m < 0 else BLUE)
        a = 92 - i * 32; arrow(d, k, 120 - a + 16, y + h / 2, 120 + a - 22, y + h / 2, DEEP if i < 2 else INK)  # 맨 아래는 건네기가 아니라 이어지는 길
    for m in (-1, 1):
        for x0, y0, x1, y1 in ((92, 108, 62, 124), (60, 170, 32, 188)):
            if m < 0: arrow(d, k, 120 - x0, y0, 120 - x1 - 12, y1 - 6)
            else: arrow(d, k, 120 + x1 + 10, y1 - 4, 120 + x0 - 4, y0 + 2)


def masks(d, k):  # 실습의 두 마스크: 예측 6, 정답 8, 겹침 4
    P = {(0, c) for c in range(4)} | {(1, 0), (1, 1)}; G = {(r, c) for r in (0, 2) for c in range(4)}
    for r in range(4):
        for c in range(4):
            q = (r, c); x, y = 28 + c * 46, 28 + r * 46; rect(d, k, x, y, x + 46, y + 46, BLUE if q in P and q in G else "white")
            if q in P ^ G:
                for t in range(8, 46, 12):
                    line(d, k, x + t, y + 2, x + 2, y + t, w=1) if q in P else line(d, k, x + t, y + 2, x + t, y + 44, w=1, f=DEEP)


def clip4(d, k):  # 대각선만 짝
    for i in range(4):
        x = 72 + i * 40; rect(d, k, 20, x, 56, x + 32); line(d, k, 24, x + 27, 34, x + 12, 41, x + 20, 46, x + 15, 53, x + 27, w=2)
        for j in range(3): line(d, k, x + 3, 30 + j * 10, x + (31 if j < 2 else 20), 30 + j * 10, w=2)
        for j in range(4): rect(d, k, 70 + j * 40, 70 + i * 40, 110 + j * 40, 110 + i * 40, BLUE if i == j else "white")


def stripes(d, k):  # k=3, s=2 -> 1 1 2 1 2 1 2 1 1
    line(d, k, 10, 190, 230, 190)
    for i, v in enumerate((1, 1, 2, 1, 2, 1, 2, 1, 1)): rect(d, k, 21 + i * 22, 190 - v * 62, 43 + i * 22, 190, BLUE if v == 2 else "white")


# ── 레슨 4
def fade(d, k):  # 10, 9, 8.1
    line(d, k, 24, 206, 216, 206)
    for x, v in ((62, 10), (120, 9), (178, 8.1)): rect(d, k, x - 20, 206 - v * 16, x + 20, 206, BLUE)
    dash(d, k, 36, 46, 208, 46, f=GREY, n=14)


def average(d, k):  # 너비 7:3, 높이 10:4, 점선 8.2
    b, h, u = 206, 16, 19
    rect(d, k, 25, b - 10 * h, 25 + 7 * u, b, BLUE); rect(d, k, 25 + 7 * u, b - 4 * h, 25 + 10 * u, b)
    line(d, k, 14, b, 226, b); dash(d, k, 12, b - 8.2 * h, 230, b - 8.2 * h, w=4, f=DEEP, n=11)


def frames(d, k):  # 위 한 장, 아래는 조금씩 나아간 석 장
    rect(d, k, 78, 14, 162, 82); line(d, k, 78, 70, 162, 70, w=1); car(d, k, 120, 70, BLUE)
    for i in range(3):
        x, y = 16 + i * 30, 104 + i * 20; rect(d, k, x, y, x + 148, y + 78); line(d, k, x, y + 66, x + 148, y + 66, w=1)
    x, y = 76, 144
    for i in range(2): car(d, k, x + 30 + i * 42, y + 66, "white", .72)
    car(d, k, x + 118, y + 66, BLUE, .9)


# ── 레슨 5
def navi(d, k):  # 차 -> 교차로(파란 구간) -> 깃발
    line(d, k, 36, 150, 100, 150, w=7, f=DEEP); dash(d, k, 112, 150, 206, 150, w=5, n=7)
    line(d, k, 104, 112, 104, 188, w=3); dot(d, k, 104, 150, 11, "white"); car(d, k, 36, 142, BLUE); flag(d, k, 208, 150)


def corridor(d, k):  # 칸 0~4, 막대 0.225 와 0.5, 끝에 간식
    for i in range(5): rect(d, k, 15 + i * 42, 158, 57 + i * 42, 200)
    for i, v in ((2, .225), (3, .5)): rect(d, k, 24 + i * 42, 158 - v * 170, 48 + i * 42, 158, BLUE)
    dot(d, k, 36, 178, 9, "white"); dot(d, k, 204, 179, 12, "#d9a877")
    for a, b in ((-4, -3), (4, 1), (-1, 5)): dot(d, k, 204 + a, 179 + b, 1.5, INK)


def spread(d, k):  # V: 0 0 / 0 1 / 0.9 1, 끝은 깃발
    for r, vs in enumerate(((0, 0), (0, 1), (.9, 1))):
        y = 18 + r * 72
        for c, v in enumerate((*vs, None)):
            x = 24 + c * 66; rect(d, k, x, y, x + 60, y + 58)
            if v: rect(d, k, x, y + 58 - 58 * v, x + 60, y + 58, BLUE)
            if v is None: flag(d, k, x + 24, y + 48)


def mctd(d, k):  # 위: 끝에서 한 번, 아래: 걸음마다
    for y, m in ((78, 0), (182, 1)):
        for i in range(5): dot(d, k, 30 + i * 42, y, 7, "white")
        for i in range(4): line(d, k, 38 + i * 42, y, 64 + i * 42, y)
        flag(d, k, 198, y - 8, GREY)
        for i in (range(1, 5) if m else (4,)):  # 되짚어 고치는 화살표
            x = 30 + i * 42; w = 42 if m else 168
            d.arc(((x - w) * k, (y + 2) * k, x * k, (y + (34 if m else 46)) * k), 15, 165, DEEP, 4 * k)
            t = x - w + 1; d.polygon([(a * k, b * k) for a, b in ((t - 5, y + (21 if m else 27)), (t + 8, y + (22 if m else 28)), (t + 1, y + 9))], DEEP)


def picks(d, k):  # 다음 칸의 Q 2.0 과 1.0: 왼쪽은 큰 것, 오른쪽은 고른 것
    for x, big in ((32, 1), (142, 0)):
        line(d, k, x - 8, 206, x + 80, 206)
        for j, v in enumerate((2, 1)):
            on = big == (j == 0); rect(d, k, x + j * 40, 206 - v * 62, x + 32 + j * 40, 206, BLUE if on else "white")
            if on: arrow(d, k, x + 16 + j * 40, 206 - v * 62 - 44, x + 16 + j * 40, 206 - v * 62 - 14, DEEP)
    line(d, k, 120, 30, 120, 214, w=1, f=GREY)


def cliff(d, k):  # 4 x 12 격자: 옆길 11+2걸음, 맨 윗길 11+6걸음
    u, x0, y0 = 18, 12, 76
    for r in range(4):
        for c in range(12): rect(d, k, x0 + c * u, y0 + r * u, x0 + (c + 1) * u, y0 + (r + 1) * u, "#8c8c8c" if r == 3 and 0 < c < 11 else "white", 1)
    X, Y = lambda c: x0 + (c + .5) * u, lambda r: y0 + (r + .5) * u
    line(d, k, X(0), Y(3), X(0), Y(0), X(11), Y(0), X(11), Y(3) - 4, w=3, f=GREY)
    line(d, k, X(0) + 4, Y(3), X(0) + 4, Y(2), X(11) - 4, Y(2), X(11) - 4, Y(3) - 4, w=5, f=DEEP)
    dot(d, k, X(0), Y(3), 6, BLUE); flag(d, k, X(11) - 2, Y(3) + 7)


# ── 레슨 6
def advantage(d, k):  # 평균 6, 8 은 +2, 3 은 -3
    m = 110; rect(d, k, 60, m - 2 * 28, 104, m, BLUE); rect(d, k, 136, m, 180, m + 3 * 28); dash(d, k, 18, m, 222, m, w=4, n=12)


def ppoclip(d, k):  # A > 0: 비율 1.2 에서 이득이 멈춘다
    X, Y = lambda r: 30 + r * 90, lambda v: 206 - v * 100
    line(d, k, 30, 24, 30, 206); line(d, k, 28, 206, 222, 206); dash(d, k, X(1.2), Y(1.2), X(1.75), Y(1.75), f=GREY, n=6); dash(d, k, X(1.2), Y(1.2), X(1.2), 206, f=GREY)
    line(d, k, X(0), Y(0), X(1.2), Y(1.2), X(2.1), Y(1.2), w=5, f=DEEP); dot(d, k, X(1.2), Y(1.2), 8, BLUE)


def overest(d, k):  # 진짜는 모두 0, 어림은 위아래로. 가장 큰 것을 집는다
    z = 132; line(d, k, 14, z, 226, z)
    for x, v in ((44, 28), (94, -52), (144, 66), (194, -20)):
        line(d, k, x, z, x, z - v, w=2, f=GREY); dot(d, k, x, z - v, 9, BLUE if v == 66 else "white")
    d.ellipse((126 * k, 48 * k, 162 * k, 84 * k), None, DEEP, 4 * k); arrow(d, k, 144, 14, 144, 38, DEEP)


# ── 레슨 7
def spectro(d, k):  # 파형 -> 시간 x 주파수 그림
    P = [(16 + i, 56 + 30 * math.sin(i / (4 + i / 40)) * math.sin(math.pi * i / 208)) for i in range(209)]; line(d, k, *[v for p in P for v in p], w=2)
    arrow(d, k, 120, 96, 120, 116)
    for r in range(6):
        for c in range(13):
            v = math.exp(-((r - 1 - 3.2 * c / 12) ** 2) / 1.6) * math.sin(math.pi * (c + 1) / 14)
            f = "#%02x%02x%02x" % tuple(round(255 - (255 - q) * v) for q in (59, 111, 181)); rect(d, k, 16 + c * 16, 130 + r * 16, 32 + c * 16, 146 + r * 16, f, 1)


def windows(d, k):  # 폭 25, 간격 10
    line(d, k, *[v for i in range(213) for v in (14 + i, 44 + 16 * math.sin(i / 5) * math.sin(math.pi * i / 212))], w=2)
    for i in range(5): rect(d, k, 24 + i * 24, 82 + i * 28, 84 + i * 24, 102 + i * 28, BLUE if i % 2 == 0 else "white")


def ctc(d, k):  # 같은 것 합치고 빈칸 지우기: AA-BCC-CDD -> ABCCD
    def shape(c, x, y, r=8):
        if c == "A": dot(d, k, x, y, r, BLUE)
        if c == "B": rect(d, k, x - r + 1, y - r + 1, x + r - 1, y + r - 1)
        if c == "C": poly(d, k, [(x, y - r), (x + r, y + r - 1), (x - r, y + r - 1)], BLUE)
        if c == "D": poly(d, k, [(x, y - r - 1), (x + r, y), (x, y + r + 1), (x - r, y)])
    for s, y, u in (("AA-BCC-CDD", 60, 22), ("A-BC-CD", 128, 26), ("ABCCD", 196, 34)):
        x0 = 120 - len(s) * u / 2
        for i, c in enumerate(s): rect(d, k, x0 + i * u, y - 17, x0 + i * u + u, y + 17, "#dcdcdc" if c == "-" else "white"); shape(c, x0 + i * u + u / 2, y)
    for y in (82, 150): arrow(d, k, 120, y, 120, y + 18)


def ap(d, k):  # 1위와 3위 적중
    for i in range(5):
        y = 20 + i * 42; ok = i in (0, 2); rect(d, k, 50, y, 176, y + 34, BLUE if ok else "white")
        if ok: line(d, k, 190, y + 18, 199, y + 27, 214, y + 7, w=5, f=DEEP)


def paths(d, k):  # 0.36 | 0.24 0.24 0.16 -> 0.36 대 0.64
    b, u = 204, 250; line(d, k, 10, b, 230, b)
    for i, v in enumerate((.36, .24, .24, .16)): rect(d, k, 14 + i * 25, b - v * u, 35 + i * 25, b, "white" if i == 0 else BLUE)
    arrow(d, k, 120, 130, 142, 130); rect(d, k, 158, b - .36 * u, 186, b); y = b
    for v in (.24, .24, .16): rect(d, k, 196, y - v * u, 224, y, BLUE); y -= v * u


# ── 레슨 8
def budget(d, k):  # 12 6 22 6 5 = 51, 한도 50. 넘친 1은 빨강
    y, top = 224, 224 - 50 * 4
    for i, v in enumerate((12, 6, 22, 6, 5)): rect(d, k, 84, y - v * 4, 156, y, BLUE if i % 2 == 0 else "white"); y -= v * 4
    d.rectangle((84 * k, y * k, 156 * k, top * k), RED)
    for x in (22, 162): dash(d, k, x, top, x + 56, top, w=3, f=RED, n=5)


def bev(d, k):
    for i in range(9): line(d, k, 20 + i * 25, 20, 20 + i * 25, 220, w=1, f=GREY); line(d, k, 20, 20 + i * 25, 220, 20 + i * 25, w=1, f=GREY)
    for a in (-90, 0, 90, 180): d.pieslice((52 * k, 52 * k, 188 * k, 188 * k), a - 34, a + 34, SOFT, DEEP, 2 * k)
    d.rounded_rectangle((106 * k, 94 * k, 134 * k, 146 * k), 8 * k, BLUE, INK, 3 * k)
    for x, y in ((106, 26), (170, 92), (34, 150)): d.rounded_rectangle((x * k, y * k, (x + 24) * k, (y + 44) * k), 6 * k, "white", INK, 2 * k)


def bytes4(d, k):  # 4칸 -> 1칸
    for i in range(4): rect(d, k, 40 + i * 40, 42, 80 + i * 40, 82, BLUE)
    arrow(d, k, 120, 100, 120, 134); rect(d, k, 100, 156, 140, 196, BLUE)


def gantt(d, k):  # 단계 10 5 20 5 3, 새 사진은 33.3 마다. 앞 장이 끝나기(43) 전에 다음 장을 시작한다
    u, st = 1.95, (10, 5, 20, 5, 3)
    for r in range(3):
        x = 14 + r * 33.3 * u; y = 46 + r * 56
        for i, v in enumerate(st): rect(d, k, x, y, x + v * u, y + 32, BLUE if i == 2 else "white"); x += v * u
        if r < 2: dash(d, k, 14 + (r + 1) * 33.3 * u, y - 10, 14 + (r + 1) * 33.3 * u, y + 56, f=GREY, n=7)
    arrow(d, k, 14, 214, 222, 214)


# ── 레슨 9
def weather(d, k):  # 날씨 3 x 시간 2
    for r in range(2):
        for c in range(3):
            x, y = 12 + c * 74, 42 + r * 80; rect(d, k, x, y, x + 68, y + 72, "white" if r == 0 else "#7f8ea6"); cx, cy = x + 34, y + 32
            if c == 0:
                if r == 0:
                    for a in range(0, 360, 45): t = math.radians(a); line(d, k, cx + 17 * math.cos(t), cy + 17 * math.sin(t), cx + 24 * math.cos(t), cy + 24 * math.sin(t), w=2)
                    dot(d, k, cx, cy, 12, "#f0cf7a")
                else: d.ellipse(((cx - 14) * k, (cy - 14) * k, (cx + 14) * k, (cy + 14) * k), "#f0cf7a"); d.ellipse(((cx - 6) * k, (cy - 18) * k, (cx + 20) * k, (cy + 8) * k), "#7f8ea6")
            else:
                for a, b, q in ((-11, 0, 9), (1, -6, 12), (13, 0, 9)): d.ellipse(((cx + a - q) * k, (cy + b - q) * k, (cx + a + q) * k, (cy + b + q) * k), "white", INK, 2 * k)
                d.rectangle(((cx - 12) * k, (cy - 4) * k, (cx + 13) * k, (cy + 7) * k), "white")
                for a in (-12, 1, 14): line(d, k, cx + a, cy + 14, cx + a - 5, cy + 27, w=2) if c == 1 else dot(d, k, cx + a - 2, cy + 20 + abs(a - 1) / 3, 3, "white")


def stops(d, k):  # 정지선: 지나침 / 조금 앞 / 너무 앞
    for y, x in ((66, 206), (142, 128), (218, 40)):
        line(d, k, 8, y, 232, y, w=2); car(d, k, x, y, RED if x == 206 else BLUE if x == 128 else "white", .9)
    dash(d, k, 168, 14, 168, 224, w=5, f=DEEP, n=11)


# ── 레슨 10
def said(d, k):  # 말한 9, 맞은 7
    for y, n, f in ((84, 9, "#d0d0d0"), (156, 7, BLUE)):
        for i in range(10): dot(d, k, 21 + i * 22, y, 9, f if i < n else "white")


def cancel(d, k):  # 90/70, 60/80 -> 75/75
    line(d, k, 8, 204, 232, 204)
    for x, a, b in ((14, 90, 70), (80, 60, 80), (172, 75, 75)):
        rect(d, k, x, 204 - a * 1.7, x + 25, 204, "#d0d0d0"); rect(d, k, x + 25, 204 - b * 1.7, x + 50, 204, BLUE)
    arrow(d, k, 140, 130, 158, 130)


def frame(t):  # 장 바깥 테두리가 남은 줄을 지운다
    g = t.convert("L"); d = ImageDraw.Draw(t)
    for i in [*range(9), *range(C - 9, C)]:
        if sum(g.getpixel((x, i)) < 235 for x in range(C)) > C * .75: d.line((0, i, C, i), "white")
        if sum(g.getpixel((i, y)) < 235 for y in range(C)) > C * .75: d.line((i, 0, i, C), "white")
    return t


def patch(t, *boxes):  # 생성 그림에 섞인 글자 모양을 지운다
    d = ImageDraw.Draw(t)
    for *b, f in boxes: d.rectangle(b, f)
    return t


def dashcam(t):  # 생성 그림의 손 화면과 운전자를 보던 카메라를 지우고: 앞 유리 밖 도로, 도로를 보는 카메라, 도로가 뜬 화면
    k = 4; im = t.resize((C * k, C * k), Image.LANCZOS); d = ImageDraw.Draw(im)
    for b in ((178, 72, 226, 117.5), (179, 126, 230, 160), (90, 108, 136, 128)): d.rectangle([v * k for v in b], "white")
    line(d, k, 82, 82, 232, 82, w=1, f=GREY); line(d, k, 121, 82, 96, 126, w=2); line(d, k, 129, 82, 160, 134, w=2); dash(d, k, 125, 85, 128, 130, w=2, n=5)
    line(d, k, 180, 107, 136, 86, w=1, f=DEEP); line(d, k, 180, 107, 158, 126, w=1, f=DEEP)
    rect(d, k, 201, 113, 207, 119); rect(d, k, 190, 97, 218, 113, BLUE); poly(d, k, [(190, 102), (181, 99), (181, 115), (190, 110)], DEEP)
    line(d, k, 180, 136, 229, 136, w=1, f=GREY); line(d, k, 201, 136, 186, 159, w=2); line(d, k, 208, 136, 223, 159, w=2); dash(d, k, 204.5, 138, 204.5, 159, w=2, n=4)
    return im.resize((C, C), Image.LANCZOS)


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"apps-{n}")) for n in (1, 2, 3, 4))
    a, b, c, e = ([frame(t) for t in q] for q in (a, b, c, e))
    patch(b[17], (48, 95, 60, 106, "white")); patch(c[5], (16, 96, 51, 119, "white"), (96, 96, 131, 119, "white"), (178, 97, 214, 110, "#e3e3e3"))
    c[14] = dashcam(c[14])
    for t, xs in ((a, ((1, answers), (2, threegrids), (4, segment), (5, augment), (6, errors), (7, far), (9, keepone), (10, iou), (11, ranks), (12, nms), (14, fps), (15, shifts),
                       (16, pixelroad), (18, patches), (19, unet), (20, masks), (21, clip4), (23, stripes))),
                  (b, ((1, fade), (4, average), (5, frames), (8, navi), (9, corridor), (11, spread), (12, mctd), (13, picks), (14, cliff), (20, advantage), (21, ppoclip), (23, overest))),
                  (c, ((0, spectro), (1, windows), (2, ctc), (4, ap), (7, paths), (9, budget), (11, bev), (12, bytes4), (15, gantt), (17, weather), (23, stops))),
                  (e, ((1, said), (7, cancel)))):
        for i, f in xs: t[i] = draw(f)
    save("apps-1", a); save("apps-2", b); save("apps-3", c); save("apps-4", e[:8])
