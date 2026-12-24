"""파이썬 그림 장: 생성 그림 + 개수·비율·모양이 뜻인 칸은 직접 그린다."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY


def cells_row(d, k, x0, y0, n, s, on=(), w=2):
    for i in range(n): rect(d, k, x0 + i * s, y0, x0 + (i + 1) * s, y0 + s, BLUE if i in on else "white", w)


def candies(d, k):  # 17 = 5명 x 3개 + 2개(파랑)
    for p in range(5):
        x = 30 + p * 45; person(d, k, x, 34)
        for c in range(3): dot(d, k, x, 96 + c * 24, 9, "white")
    for x in (102, 138): dot(d, k, x, 206, 11, BLUE)
    line(d, k, 14, 176, 226, 176, w=2, f=GREY)


def stones(d, k):  # range(1, 6): 1~5 를 밟고 6(깃발) 앞에서 멈춘다
    for i in range(6):
        x = 28 + i * 37; box = ((x - 15) * k, 168 * k, (x + 15) * k, 186 * k)
        d.ellipse(box, BLUE if i < 5 else "white", INK, 2 * k)
    person(d, k, 176, 126); line(d, k, 213, 176, 213, 96)
    d.polygon([(213 * k, 96 * k), (235 * k, 107 * k), (213 * k, 118 * k)], "white", INK, 2 * k)


def shrinkbars(d, k):  # 위 //: 10 3 1 0 / 아래 /: 10 3.33 1.11 … 0 에 닿지 않고 이어짐
    for y, vs in ((104, (10, 3, 1, 0)), (216, [10 / 3 ** i for i in range(8)])):
        line(d, k, 16, y, 226, y)
        for i, v in enumerate(vs):
            x = 24 + i * 25
            if v: rect(d, k, x, y - max(v * 7.6, 2.5), x + 17, y, BLUE)
    x = 24 + 3 * 25; line(d, k, x + 2, 82, x + 8, 92, x + 19, 72, w=4, f=DEEP)
    arrow(d, k, 176, 190, 216, 190)


def sliced(d, k):  # a[1:4]: 0번과 4번은 빼고 세 칸
    cells_row(d, k, 20, 110, 5, 40, (1, 2, 3), 3)
    for x in (60, 180): line(d, k, x, 84, x, 176, w=4, f=DEEP)


def gate(d, k):  # 성공 길과 실패 길이 한 문으로
    dot(d, k, 24, 120, 9, INK)
    line(d, k, 24, 120, 64, 62, 120, 62, 156, 108); line(d, k, 24, 120, 64, 178, 120, 178, 156, 132)
    dot(d, k, 92, 62, 17, "white"); line(d, k, 84, 62, 90, 69, 101, 54, w=4, f=DEEP)
    dot(d, k, 92, 178, 17, "white"); line(d, k, 85, 171, 99, 185, w=4); line(d, k, 99, 171, 85, 185, w=4)
    rect(d, k, 160, 72, 172, 168, BLUE, 3); rect(d, k, 196, 72, 208, 168, BLUE, 3); rect(d, k, 154, 58, 214, 74, BLUE, 3)
    arrow(d, k, 158, 120, 228, 120)


def score32(d, k):  # 3행 2열
    for r in range(3):
        person(d, k, 42, 48 + r * 62)
        for c in range(2): rect(d, k, 84 + c * 66, 36 + r * 62, 150 + c * 66, 98 + r * 62, BLUE if c else "white", 3)


def fold(d, k):  # 3x2 를 아래로 접어 1x2
    for r in range(3): cells_row(d, k, 76, 14 + r * 36, 2, 36, (), 2)
    rect(d, k, 76, 14, 148, 122, None, 3)
    for x in (94, 130): arrow(d, k, x, 130, x, 168, DEEP)
    cells_row(d, k, 76, 182, 2, 36, (0, 1), 3)


def broadcast(d, k):  # (2,3) + (3,) 를 두 줄로 늘림
    for r in range(2): cells_row(d, k, 14, 86 + r * 28, 3, 28, ())
    line(d, k, 110, 114, 128, 114, w=4); line(d, k, 119, 105, 119, 123, w=4)
    cells_row(d, k, 140, 86, 3, 28, (0, 1, 2), 3)
    for i in range(4): dash(d, k, 140 + i * 28, 114, 140 + i * 28, 142, f=DEEP, n=4)
    dash(d, k, 140, 142, 224, 142, f=DEEP); arrow(d, k, 182, 118, 182, 136, DEEP)


def flat(d, k):  # 한 줄 12칸(6번 칸이 파랑) -> 3x4 와 4x3
    cells_row(d, k, 12, 24, 12, 18, (6,))
    arrow(d, k, 92, 54, 66, 88); arrow(d, k, 148, 54, 174, 88)
    for r in range(3): cells_row(d, k, 18, 104 + r * 24, 4, 24, (2,) if r == 1 else ())
    for r in range(4): cells_row(d, k, 142, 104 + r * 24, 3, 24, (0,) if r == 2 else ())


def venns(d, k):  # 위 inner(겹친 곳만) / 아래 left(왼쪽 전부)
    im = Image.new("L", (C * k, C * k), 0); m = ImageDraw.Draw(im); r = 44
    for y, left in ((62, False), (178, True)):
        a, b = [((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k) for x in (94, 146)]
        if left: d.ellipse(a, BLUE)
        else:
            m.ellipse(a, 255); n = Image.new("L", im.size, 0); ImageDraw.Draw(n).ellipse(b, 255)
            d.bitmap((0, 0), Image.composite(im, Image.new("L", im.size, 0), n), BLUE)
        d.ellipse(a, None, INK, 3 * k); d.ellipse(b, None, INK, 3 * k)


def two_charts(d, k):  # 위: 붙은 막대(히스토그램) / 아래: 산점도
    line(d, k, 40, 104, 206, 104)
    for i, h in enumerate((14, 34, 62, 74, 50, 26, 10)): rect(d, k, 50 + i * 21, 104 - h, 71 + i * 21, 104, BLUE)
    line(d, k, 44, 134, 44, 222, 206, 222)
    for x, y in ((60, 208), (76, 196), (92, 202), (104, 184), (122, 186), (136, 168), (152, 172), (166, 154), (184, 150), (196, 142)): dot(d, k, x, y, 5, DEEP)


def boxplot(d, k):  # 2 3 3 4 5 6 30: Q1 3, 중앙값 4, Q3 5.5, 수염 2~6, 울타리 9.25
    X = lambda v: 14 + v * 7
    line(d, k, X(2), 120, X(3), 120); line(d, k, X(5.5), 120, X(6), 120)
    for v in (2, 6): line(d, k, X(v), 104, X(v), 136)
    rect(d, k, X(3), 86, X(5.5), 154, BLUE, 3); line(d, k, X(4), 86, X(4), 154, w=3)
    dash(d, k, X(9.25), 56, X(9.25), 184, f=DEEP, w=3); dot(d, k, X(30), 120, 9, "white")


def tail(d, k):  # 오른쪽 꼬리: 중앙값(점선)보다 평균(굵은 선)이 꼬리 쪽
    f = lambda x: (x / 26) ** 1.6 * math.exp(-x / 26) * 210
    P = [(24 + x, 196 - f(x)) for x in range(0, 197, 4)]
    d.polygon([(a * k, b * k) for a, b in [(24, 196), *P, (220, 196)]], BLUE)
    line(d, k, *[v for p in P for v in p]); line(d, k, 18, 196, 226, 196)
    dash(d, k, 24 + 59, 60, 24 + 59, 196, w=3); line(d, k, 24 + 68, 60, 24 + 68, 196, w=4, f=DEEP)
    arrow(d, k, 104, 76, 150, 76, DEEP)


def axiscut(d, k):  # 같은 두 값 90, 100: 왼쪽은 0부터, 오른쪽은 85부터
    line(d, k, 14, 34, 14, 200, 108, 200); line(d, k, 134, 34, 134, 200, 228, 200)
    for x, h, f in ((26, 135, "white"), (66, 150, BLUE), (146, 50, "white"), (186, 150, BLUE)): rect(d, k, x, 200 - h, x + 28, 200, f)
    line(d, k, 126, 190, 142, 182); line(d, k, 126, 182, 142, 174)


ANS = (((10, 8.04), (8, 6.95), (13, 7.58), (9, 8.81), (11, 8.33), (14, 9.96), (6, 7.24), (4, 4.26), (12, 10.84), (7, 4.82), (5, 5.68)),
       ((10, 9.14), (8, 8.14), (13, 8.74), (9, 8.77), (11, 9.26), (14, 8.10), (6, 6.13), (4, 3.10), (12, 9.13), (7, 7.26), (5, 4.74)),
       ((10, 7.46), (8, 6.77), (13, 12.74), (9, 7.11), (11, 7.81), (14, 8.84), (6, 6.08), (4, 5.39), (12, 8.15), (7, 6.42), (5, 5.73)),
       ((8, 6.58), (8, 5.76), (8, 7.71), (8, 8.84), (8, 8.47), (8, 7.04), (8, 5.25), (19, 12.50), (8, 5.56), (8, 7.91), (8, 6.89)))


def anscombe(d, k):
    for i, pts in enumerate(ANS):
        x0, y0 = 12 + i % 2 * 112, 12 + i // 2 * 112
        rect(d, k, x0, y0, x0 + 104, y0 + 104)
        X, Y = lambda x: x0 + 4 + (x - 3) * 5.6, lambda y: y0 + 102 - (y - 2) * 8.6
        line(d, k, X(4), Y(5), X(20), Y(13), w=2, f=GREY)
        for x, y in pts: dot(d, k, X(x), Y(y), 3.5, BLUE)


def ushape(d, k):  # y = (x-3)^2 다섯 점과 납작한 직선(평균 2)
    X, Y = lambda x: 120 + (x - 3) * 42, lambda y: 196 - y * 36
    line(d, k, *[v for i in range(-22, 23) for v in (X(3 + i / 10), Y((i / 10) ** 2))], w=2)
    dash(d, k, 22, Y(2), 218, Y(2), f=DEEP, w=3, n=12)
    for x in range(1, 6): dot(d, k, X(x), Y((x - 3) ** 2), 9, BLUE)


def zscore(d, k):  # 60~100 의 평균 80, 표준편차 14.14, 95점은 1.06칸
    X = lambda v: 120 + (v - 80) * 4.4
    line(d, k, 14, 160, 226, 160)
    for v in (60, 70, 80, 90, 100): dot(d, k, X(v), 160, 7, "white")
    line(d, k, X(80), 84, X(80), 184, w=4); dash(d, k, X(94.14), 104, X(94.14), 184, w=2)
    arrow(d, k, X(80) + 4, 118, X(94.14) - 7, 118, DEEP); dot(d, k, X(95), 160, 10, BLUE)


def squash(d, k):  # Min-Max: 1 2 3 4 5 는 고르게, 1 2 3 4 20 은 한쪽에
    X = lambda t: 20 + t * 200
    for y, vs in ((82, (1, 2, 3, 4, 5)), (172, (1, 2, 3, 4, 20))):
        line(d, k, 20, y, 220, y); line(d, k, 20, y - 14, 20, y + 14); line(d, k, 220, y - 14, 220, y + 14)
        for i, v in enumerate(vs): dot(d, k, X((v - 1) / (vs[-1] - 1)), y, 10 if i == 4 else 7, BLUE if i == 4 else "white")


def stages(d, k):  # 5행 -> 4행 -> 2묶음(3+1) -> 1묶음(3)
    s = 22
    for y, g in ((20, (5,)), (76, (4,)), (132, (3, 1)), (188, (3,))):
        w = sum(g) * s + (len(g) - 1) * 26; x = 120 - w / 2
        for n in g:
            for i in range(n): rect(d, k, x + i * s, y, x + (i + 1) * s, y + s, BLUE if y == 188 else "white")
            if y > 100: rect(d, k, x - 5, y - 5, x + n * s + 5, y + s + 5, None, 2)
            x += n * s + 26
    for y in (46, 102, 160): arrow(d, k, 120, y, 120, y + 17, DEEP)


def cycle(d, k):  # 다섯 단계, 마지막(고치기)만 파랑
    P = [(120 + 78 * math.sin(math.radians(72 * i)), 122 - 78 * math.cos(math.radians(72 * i))) for i in range(5)]
    for i, (x, y) in enumerate(P):
        X, Y = P[(i + 1) % 5]; dx, dy = (X - x) / 91.7, (Y - y) / 91.7
        arrow(d, k, x + dx * 28, y + dy * 28, X - dx * 34, Y - dy * 34); dot(d, k, x, y, 22, BLUE if i == 4 else "white")


def overshoot(d, k):  # 본문 손계산(w=1, x=2, 정답 5): 비우면(파랑) 정답에 붙고, 안 비우면(회색) 출렁인다
    X, Y = lambda i: 24 + i * 19.5, lambda w: 214 - w * 19
    dash(d, k, 20, Y(5), 224, Y(5), n=14)
    for clear, c, w in ((0, "#8a8a8a", 3), (1, DEEP, 5)):
        v, g, p = 1, 0, []
        for i in range(11): p += [X(i), Y(v)]; g = 4 * (2 * v - 10) + (0 if clear else g); v -= .1 * g
        line(d, k, *p, w=w, f=c)
        for i in range(0, 22, 2): dot(d, k, p[i], p[i + 1], 4, BLUE if clear else "white")



def two_docs(d, k):  # 같은 코드 줄, 다른 결과 막대
    for x, hs in ((16, (18, 34, 52)), (130, (50, 14, 30))):
        rect(d, k, x, 24, x + 94, 216, "white", 3)
        for y, w in ((44, 58), (60, 72), (76, 44), (92, 64)): line(d, k, x + 11, y, x + 11 + w, y, w=3)
        line(d, k, x + 10, 116, x + 84, 116, w=1, f=GREY); line(d, k, x + 10, 198, x + 84, 198)
        for i, h in enumerate(hs): rect(d, k, x + 15 + i * 23, 198 - h, x + 33 + i * 23, 198, BLUE)


def archer(d, k):  # 화살이 가운데가 아니라 바깥 고리에
    for r in (62, 41, 20): dot(d, k, 166, 112, r, BLUE if r == 20 else "white")
    line(d, k, 142, 170, 128, 222); line(d, k, 190, 170, 204, 222)
    line(d, k, 82, 34, 150, 62, w=4); arrow(d, k, 138, 57, 152, 63)
    for x, y in ((82, 34), (91, 38)): line(d, k, x, y, x - 12, y - 11); line(d, k, x, y, x - 15, y + 2)
    person(d, k, 34, 122); line(d, k, 34, 144, 34, 184); line(d, k, 34, 184, 22, 220); line(d, k, 34, 184, 46, 220); line(d, k, 34, 152, 72, 142)
    d.arc((44 * k, 98 * k, 84 * k, 186 * k), -80, 80, INK, 4 * k); line(d, k, 67, 99, 67, 185, w=2)


def tags(d, k):  # 왼쪽 loc: 이름표 하나 / 오른쪽 iloc: 앞에서 세 번째 칸
    for i in range(5):
        y = 20 + i * 40
        rect(d, k, 16, y, 98, y + 40, "white", 3); rect(d, k, 28, y + 11, 70, y + 29, BLUE if i == 3 else "white"); dot(d, k, 85, y + 20, 3, INK)
        rect(d, k, 158, y, 226, y + 40, BLUE if i == 2 else "white", 3)
        if i < 3: dot(d, k, 138, y + 20, 5, DEEP if i == 2 else "white")
    line(d, k, 118, 14, 118, 226, w=1, f=GREY)


def retrace(t):  # 생성 그림에 발자국을 되짚는 화살표를 얹는다
    d = ImageDraw.Draw(t); arrow(d, 1, 122, 122, 30, 160, DEEP); return t


if __name__ == "__main__":
    for n, new in ((1, {1: candies, 5: stones, 7: shrinkbars, 13: sliced, 23: gate}),
                   (2, {1: score32, 3: fold, 4: broadcast, 7: flat, 10: tags, 13: venns, 14: table, 18: two_charts, 19: boxplot, 20: tail, 21: axiscut, 22: anscombe, 23: ushape}),
                   (3, {2: zscore, 7: squash, 15: stages, 16: archer, 18: cycle, 23: overshoot}), (4, {6: two_docs})):
        t = list(cut(f"python-{n}"))
        for i, f in new.items(): t[i] = draw(f)
        if n == 3: t[19] = retrace(t[19])
        save(f"python-{n}", t if n < 4 else t[:8])
