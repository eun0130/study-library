"""업무 예측 실전 그림 장: 생성 그림 + 개수·비율·모양이 뜻인 칸은 직접 그린다."""
import random
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY

RED, PALE = "#d98880", "#e6eef9"


def base(d, k, y=204): line(d, k, 14, y, 226, y)


def col(d, k, x, v, w=40, f=BLUE, y=204): rect(d, k, x, y - v, x + w, y, f)


def two(a, b, top=170):  # 막대 둘: 왼쪽 흰색, 오른쪽 파랑
    def fn(d, k): m = top / max(a, b); base(d, k); col(d, k, 46, a * m, 56, "white"); col(d, k, 138, b * m, 56)
    return fn


def many(v, on, top=170):
    def fn(d, k):
        m = top / max(v); w = 200 / len(v); base(d, k)
        for i, a in enumerate(v): col(d, k, 20 + i * w + w * .12, a * m, w * .76, BLUE if i in on else "white")
    return fn


def fortnight(d, k):  # 14일 중 9일
    lose = {2, 5, 8, 9, 12}
    for i in range(14): x, y = 15 + i % 7 * 30, 76 + i // 7 * 46; rect(d, k, x, y, x + 30, y + 46, "white" if i in lose else BLUE)
    rect(d, k, 15, 52, 225, 76, GREY)


def errors(d, k):  # 실제 10, 12, 8 / 예측 11, 10, 9
    base(d, k)
    for i, (y, f) in enumerate(((10, 11), (12, 10), (8, 9))):
        x = 30 + i * 66
        for j in range(y): rect(d, k, x, 204 - (j + 1) * 14, x + 28, 204 - j * 14, BLUE)
        line(d, k, x - 8, 204 - f * 14, x + 46, 204 - f * 14, w=4, f=RED); line(d, k, x + 40, 204 - f * 14, x + 40, 204 - y * 14, w=4, f=RED)


def naive3(d, k):  # 마지막 값, 최근 평균, 지난 주기
    P = (14, 26, 18, 38, 20, 30, 22, 44)
    for r in range(3):
        y0 = 74 + r * 72; pts = [(18 + i * 16, y0 - p) for i, p in enumerate(P)]
        line(d, k, *[c for p in pts for c in p], w=3); line(d, k, 138, y0 - 56, 138, y0, w=1, f=GREY)
        if r == 0: dash(d, k, 146, y0 - 44, 222, y0 - 44, w=5, f=DEEP); dot(d, k, 130, y0 - 44, 5, BLUE)
        elif r == 1:
            m = sum(P[4:]) / 4; line(d, k, 82, y0 - m, 130, y0 - m, w=2, f=DEEP); dash(d, k, 146, y0 - m, 222, y0 - m, w=5, f=DEEP)
        else:
            q = [(150 + i * 23, y0 - p) for i, p in enumerate(P[4:])]
            for a, b in zip(q, q[1:]): dash(d, k, *a, *b, w=5, f=DEEP, n=4)


def squares(d, k):  # 한 변 1 -> 넓이 1, 한 변 2 -> 넓이 4
    rect(d, k, 24, 142, 80, 198, BLUE, 3)
    for i in range(4): x, y = 112 + i % 2 * 56, 86 + i // 2 * 56; rect(d, k, x, y, x + 56, y + 56, BLUE, 3)


def twotwelve(d, k):  # 실제 2개, 예측 12개
    base(d, k)
    for j in range(2): rect(d, k, 46, 204 - (j + 1) * 15, 96, 204 - j * 15, BLUE)
    for j in range(12): rect(d, k, 144, 204 - (j + 1) * 15, 194, 204 - j * 15, "white")


def smooth(d, k):  # 값 10, 12, 11 / 수준 10, 11, 11
    Y = lambda v: 190 - (v - 9.5) * 56
    base(d, k); X = (44, 120, 196)
    line(d, k, *[c for x, v in zip(X, (10, 11, 11)) for c in (x, Y(v))], w=6, f=DEEP)
    for x, v in zip(X, (10, 12, 11)): dot(d, k, x, Y(v), 9, "white")


def rolling(d, k):  # 학습 구간이 한 칸씩 늘고 다음 한 칸을 시험
    for r in range(4):
        for i in range(8): x, y = 16 + i * 26, 34 + r * 46; rect(d, k, x, y, x + 26, y + 30, PALE if i < 4 + r else DEEP if i == 4 + r else "white")


def step(d, k):  # 수준이 오를 때: 느리고 매끈 / 빠르고 출렁
    r = random.Random(3); y = [100 + (20 if i >= 16 else 0) + r.gauss(0, 5) for i in range(40)]; Y = lambda v: 176 - (v - 100) * 4.4
    base(d, k, 220); line(d, k, 16, Y(100), 16 + 16 * 5.2, Y(100), 16 + 16 * 5.2, Y(120), 224, Y(120), w=2, f=GREY)
    for a, f, w in ((.85, BLUE, 3), (.12, DEEP, 5)):
        l = 100; p = []
        for i, v in enumerate(y): l = a * v + (1 - a) * l; p += [16 + i * 5.2, Y(l)]
        line(d, k, *p, w=w, f=f)


def quantile(d, k):  # 넓이의 3/4 까지 칠한 종 모양
    f = lambda x: 150 * math.exp(-((x - 120) / 42) ** 2 / 2); cut_x = 120 + .674 * 42
    d.polygon([(14 * k, 200 * k)] + [(x * k, (200 - f(x)) * k) for x in range(14, int(cut_x) + 1)] + [(int(cut_x) * k, 200 * k)], BLUE)
    line(d, k, *[c for x in range(14, 227, 2) for c in (x, 200 - f(x))]); base(d, k, 200); line(d, k, cut_x, 30, cut_x, 212, w=4, f=DEEP)


def band(d, k):  # 열둘 중 여덟(약 66%)만 띠 안에
    d.rectangle((14 * k, 82 * k, 226 * k, 158 * k), PALE); line(d, k, 14, 82, 226, 82, f=DEEP); line(d, k, 14, 158, 226, 158, f=DEEP)
    for i, y in enumerate((120, 98, 52, 134, 106, 40, 144, 60, 112, 186, 128, 100)): dot(d, k, 26 + i * 17, y, 6, BLUE if 82 < y < 158 else RED)


def seven(d, k):  # 상자 1개와 7개
    base(d, k); rect(d, k, 40, 180, 92, 204, "white")
    for j in range(7): rect(d, k, 142, 204 - (j + 1) * 24, 194, 204 - j * 24, BLUE)


def cycles(d, k):  # 열 번의 수요, 채운 양 100. 두 번만 넘는다
    m = 1.45; base(d, k)
    for i, v in enumerate((95, 80, 105, 90, 100, 85, 120, 95, 90, 100)):
        x = 18 + i * 20.5; col(d, k, x, min(v, 100) * m, 16)
        if v > 100: rect(d, k, x, 204 - v * m, x + 16, 204 - 100 * m, RED)
    line(d, k, 12, 204 - 100 * m, 228, 204 - 100 * m, w=4, f=DEEP)


def tens(d, k):  # 고른 10명 중 6, 아무나 10명 중 2
    line(d, k, 14, 120, 226, 120, w=1, f=GREY)
    for g, n in enumerate((6, 2)):
        for i in range(10): person(d, k, 32 + i % 5 * 44, 22 + g * 118 + i // 5 * 48, BLUE if (i < n if g == 0 else i in (3, 7)) else "white")


def threshold(d, k):  # 확률 순 막대, 25% 선을 넘는 것만 파랑
    base(d, k)
    for i, v in enumerate((80, 62, 47, 36, 28, 19, 12, 7)): col(d, k, 20 + i * 26, v * 2.1, 20, BLUE if v > 25 else "white")
    line(d, k, 12, 204 - 52.5, 228, 204 - 52.5, w=4, f=RED)


def vib(d, k):  # 1.0 1.1 0.9 1.2 1.6 2.0
    base(d, k); P = [(30 + i * 36, 204 - v * 82) for i, v in enumerate((1.0, 1.1, .9, 1.2, 1.6, 2.0))]
    line(d, k, *[c for p in P for c in p]); arrow(d, k, 104, 148, 186, 62, DEEP)
    for i, p in enumerate(P): dot(d, k, *p, 7, BLUE if i > 1 else "white")


def mean_sd_slope(d, k):  # 평균선, 흔들림 폭, 기울기
    r = random.Random(5); Z = [r.uniform(-1, 1) for _ in range(12)]
    for g in range(3):
        y0 = 46 + g * 74; line(d, k, 14, y0 + 32, 226, y0 + 32, w=1, f=GREY)
        if g == 1: d.rectangle((20 * k, (y0 - 22) * k, 220 * k, (y0 + 22) * k), PALE); arrow(d, k, 120, y0, 120, y0 - 16, DEEP); arrow(d, k, 120, y0, 120, y0 + 16, DEEP)
        line(d, k, *[c for i, z in enumerate(Z) for c in (24 + i * 17.5, y0 + z * (14 if g == 0 else 20 if g == 1 else 5) - (i * 4 - 22 if g == 2 else 0))], w=2)
        if g == 0: line(d, k, 20, y0, 220, y0, w=5, f=DEEP)
        if g == 2: arrow(d, k, 24, y0 + 22, 216, y0 - 22, DEEP)


def eightdays(d, k):  # 15일 중 마지막 8일
    for i in range(15): x, y = 20 + i % 5 * 40, 54 + i // 5 * 44; rect(d, k, x, y, x + 40, y + 44, BLUE if i > 6 else "white")
    x, y = 200, 164; line(d, k, x - 11, y - 11, x + 11, y + 11, w=5, f=RED); line(d, k, x + 11, y - 11, x - 11, y + 11, w=5, f=RED)


def sevenof8(d, k):
    for i in range(8):
        x, y = 22 + i % 4 * 50, 70 + i // 4 * 54
        if i: rect(d, k, x, y, x + 44, y + 44, BLUE, 3)
        else:
            for a in ((x, y, x + 44, y), (x + 44, y, x + 44, y + 44), (x + 44, y + 44, x, y + 44), (x, y + 44, x, y)): dash(d, k, *a, n=5)


def censored(d, k):  # 끝난 일은 막대, 진행 중인 일은 화살표로 이어진다
    line(d, k, 20, 24, 20, 216); dash(d, k, 168, 24, 168, 216, f=GREY, n=12)
    for i, (n, live) in enumerate(((60, 0), (100, 0), (148, 1), (124, 0), (148, 1))):
        y = 36 + i * 36; rect(d, k, 20, y, 20 + n, y + 22, "white" if live else BLUE)
        if live: arrow(d, k, 170, y + 11, 214, y + 11, DEEP)


def ucurve(d, k):  # 50, 80, 90, 95 분위수: 804, 517, 518, 607
    base(d, k); P = [(30 + (q - 50) * 4, 204 - (c - 440) * .42) for q, c in ((50, 804), (80, 517), (90, 518), (95, 607))]
    line(d, k, *[c for p in P for c in p], w=4, f=DEEP)
    for i, p in enumerate(P): dot(d, k, *p, 8, BLUE if i in (1, 2) else "white")


def cups(d, k):  # 판매 100 -> 120 (위), 이익 200 -> 192 (아래)
    line(d, k, 14, 120, 226, 120, w=1, f=GREY)
    for r, (a, b) in enumerate(((100, 120), (200, 192))):
        m = 190 / (120 if r == 0 else 200); y = 26 + r * 116
        for i, v in enumerate((a, b)): rect(d, k, 22, y + i * 40, 22 + v * m, y + i * 40 + 28, BLUE if i else "white")


def quarter_off(d, k):  # 넷 중 하나가 빈 쇼핑백
    for i in range(4):
        x, y = 48 + i % 2 * 86, 42 + i // 2 * 98
        if i < 3: d.arc(((x + 14) * k, (y - 14) * k, (x + 44) * k, (y + 26) * k), 180, 360, INK, 3 * k); rect(d, k, x, y + 6, x + 58, y + 68, BLUE, 3)
        else:
            for a in ((x, y + 6, x + 58, y + 6), (x + 58, y + 6, x + 58, y + 68), (x + 58, y + 68, x, y + 68), (x, y + 68, x, y + 6)): dash(d, k, *a, n=5)


def weeks(d, k):  # 100 100 / 행사 180 / 80 90 / 100
    base(d, k)
    for i, v in enumerate((100, 100, 180, 80, 90, 100)): col(d, k, 20 + i * 35, v * .95, 28, BLUE if i == 2 else "white" if i in (0, 1, 5) else "#f3d3ce")
    dash(d, k, 14, 204 - 95, 228, 204 - 95, w=3, f=DEEP, n=16)


def target80(d, k):  # 45, 71, 86 과 80 선
    base(d, k)
    for i, v in enumerate((45, 71, 86)): col(d, k, 30 + i * 66, v * 1.9, 46, BLUE if v > 80 else "white")
    line(d, k, 14, 52, 228, 52, w=4, f=RED)


def wobble(d, k):  # 가운데 선 둘레로 흔들리는 점. 띠는 +-10
    d.rectangle((14 * k, 92 * k, 226 * k, 148 * k), PALE); line(d, k, 14, 120, 226, 120, w=4, f=DEEP)
    for i, z in enumerate((.3, -.8, .6, 1.5, -.4, -1.2, .9, .1, -.6, .7, -1.7, .4)): dot(d, k, 26 + i * 17, 120 - z * 28, 6, BLUE)


def seat(d, k):  # 의자 하나, 여섯 사람
    rect(d, k, 88, 128, 98, 184, BLUE, 3); rect(d, k, 88, 170, 148, 184, BLUE, 3)
    for x in (93, 143): line(d, k, x, 184, x, 218, w=5)
    for i in range(6): person(d, k, 25 + i * 38, 34, BLUE if i == 0 else "white")
    arrow(d, k, 120, 84, 120, 116, DEEP)


def rareone(d, k):  # 24 x 24 = 576칸 중 하나 (0.17%)
    for i in range(576):
        x, y = 13 + i % 24 * 9, 13 + i // 24 * 9; on = i == 350
        d.ellipse(((x - (4 if on else 2)) * k, (y - (4 if on else 2)) * k, (x + (6 if on else 4)) * k, (y + (6 if on else 4)) * k), RED if on else "#c9d6e8")


def psi(d, k):  # 60 30 10 -> 40 30 30
    base(d, k, 196); arrow(d, k, 112, 60, 130, 60)
    for g, v in enumerate(((60, 30, 10), (40, 30, 30))):
        for i, a in enumerate(v): col(d, k, 14 + g * 116 + i * 33, a * 2.5, 28, DEEP if g and i == 2 else BLUE, 196)


def interval(d, k):  # 지난 값 뒤에 점 하나 대신 구간
    base(d, k); P = [(24, 150), (50, 128), (76, 140), (102, 112), (128, 122)]
    line(d, k, *[c for p in P for c in p])
    for p in P: dot(d, k, *p, 5, "white")
    rect(d, k, 172, 70, 204, 154, BLUE, 3); line(d, k, 168, 112, 208, 112, w=4, f=DEEP); dash(d, k, 134, 121, 170, 112, n=4)


def twopairs(d, k):  # 오차 85.1 / 99.8, 비용 2811 / 2198 (흰색 평균 모델, 파랑 분위수 모델)
    base(d, k); line(d, k, 120, 30, 120, 214, w=1, f=GREY)
    for g, v in enumerate(((85.1 / 99.8, 1), (1, 2198 / 2811))):
        for i, a in enumerate(v): col(d, k, 22 + g * 112 + i * 44, a * 160, 36, BLUE if i else "white")


def white(im, *boxes):  # 생성 그림에서 필요 없는 표시를 지운다
    g = ImageDraw.Draw(im)
    for b in boxes: g.rectangle(b, "white")
    return im


def no_bag(im):  # 손님의 가방을 지우고, 가려졌던 뒷다리를 잇는다
    k = 4; g = im.resize((C * k, C * k), Image.LANCZOS); d = ImageDraw.Draw(g)
    P = lambda *q: [(((x / 4 - 7) * .92 + 8.6) * k, (y / 4 - 7) * .92 * k) for x, y in q]
    d.polygon(P((236, 712), (252, 728), (318, 700), (365, 720), (365, 850), (282, 866), (244, 862), (216, 850), (206, 725)), "white"); d.polygon(P((292, 702), (330, 702), (330, 730), (292, 730)), "white")
    for q in (((246, 700), (256, 770), (280, 850), (292, 878)), ((203, 822), (222, 856), (250, 892))): d.line(P(*q), INK, 10, joint="curve")
    return g.resize((C, C), Image.LANCZOS)


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"forecast-{n}")) for n in range(1, 5))
    white(a[14], (55, 5, 95, 54)); b[0] = no_bag(b[0])  # 물음표
    for i, f in ((6, two(1, 2.1)), (7, fortnight), (10, errors), (11, naive3), (12, squares), (13, twotwelve), (18, smooth), (19, rolling), (23, step)): a[i] = draw(f)
    for i, f in ((2, two(5333, 4000)), (3, quantile), (5, band), (6, seven), (7, cycles), (10, tens), (12, threshold), (18, vib), (19, mean_sd_slope), (20, eightdays)): b[i] = draw(f)
    for i, f in ((2, sevenof8), (4, censored), (5, ucurve), (6, two(33.9, 55.5)), (10, cups), (13, many((180000, 173795, 165257, 138117), (3,))), (14, quarter_off), (15, weeks), (18, target80), (19, wobble), (21, two(61.2, 81.8)), (23, seat)): c[i] = draw(f)
    for i, f in ((2, many((12000, 4000, 1280), (2,))), (6, rareone), (11, psi), (12, interval), (13, two(36.4, 13.8)), (20, twopairs)): e[i] = draw(f)
    for n, t in (("forecast-1", a), ("forecast-2", b), ("forecast-3", c), ("forecast-4", e)): save(n, t)
