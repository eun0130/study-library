"""온톨로지 그림 장: 생성 그림 + 점·화살표·개수가 뜻인 칸은 직접 그린다. 검정 = 적은 사실, 파란 점선 = 추론으로 생긴 사실."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, RED, DEEP, GREY


def dog(d, k, x, y, r=16, f="white"):
    d.ellipse([v * k for v in (x - r, y - r, x + r, y + r)], f, INK, 2 * k)
    for s in (-1, 1): d.ellipse([v * k for v in (min(x + s * r * .72, x + s * r * 1.3), y - r * .9, max(x + s * r * .72, x + s * r * 1.3), y + r * .45)], INK)
    face(d, k, x, y, r)


def cat(d, k, x, y, r=16, f="white"):
    for s in (-1, 1): d.polygon([(a * k, b * k) for a, b in ((x + s * r * .95, y - r * 1.35), (x + s * r * .98, y - r * .1), (x + s * r * .2, y - r * .9))], f, INK, 2 * k)
    d.ellipse([v * k for v in (x - r, y - r, x + r, y + r)], f, INK, 2 * k); face(d, k, x, y, r)
    for s in (-1, 1): line(d, k, x + s * r * .45, y + r * .35, x + s * r * 1.3, y + r * .25, w=1)


def face(d, k, x, y, r):
    for s in (-1, 1): dot(d, k, x + s * r * .36, y - r * .15, r * .07, INK)
    dot(d, k, x, y + r * .3, r * .12, INK)


def hoop(d, k, x, y, rx, ry, f=None, c=INK, w=2): d.ellipse([v * k for v in (x - rx, y - ry, x + rx, y + ry)], f, c, w * k)
def cross(d, k, x, y, r=9, f=RED): line(d, k, x - r, y - r, x + r, y + r, w=4, f=f); line(d, k, x - r, y + r, x + r, y - r, w=4, f=f)


def link(d, k, a, b, ra=12, rb=12, new=False):
    """점 a 에서 b 로 가는 화살표. new = 추론으로 생긴 파란 점선"""
    t = math.atan2(b[1] - a[1], b[0] - a[0]); c, s = math.cos(t), math.sin(t)
    x0, y0, x1, y1 = a[0] + c * (ra + 2), a[1] + s * (ra + 2), b[0] - c * (rb + 9), b[1] - s * (rb + 9)
    if not new: return arrow(d, k, x0, y0, x1, y1)
    dash(d, k, x0, y0, x1, y1, w=4, f=DEEP, n=max(4, round(math.hypot(x1 - x0, y1 - y0) / 12)))
    d.polygon([((x1 + 8 * math.cos(t + u)) * k, (y1 + 8 * math.sin(t + u)) * k) for u in (0, 2.3, -2.3)], DEEP)


def nested(d, k):  # 동물 ⊃ 개 ∋ 초코
    hoop(d, k, 120, 120, 106, 98); hoop(d, k, 104, 134, 64, 56, None, DEEP, 3); dog(d, k, 104, 136, 25, BLUE); cat(d, k, 192, 98, 17)


def spectrum(d, k):  # 목록 -> 나무 -> 동의어 -> 규칙
    T = ((0, -26), (-26, 24), (26, 24))
    for i, (x, y) in enumerate(((60, 60), (180, 60), (60, 180), (180, 180))):
        p = [(x + a, y + b) for a, b in T]
        if i: line(d, k, *p[0], *p[1]); line(d, k, *p[0], *p[2])
        if i > 1: dash(d, k, *p[1], *p[2], w=3, f=INK, n=4)
        for q in p: dot(d, k, *q, 8, BLUE if i == 3 else "white")
        if i == 3:
            d.rounded_rectangle([v * k for v in (x - 46, y - 44, x + 46, y + 44)], 8 * k, None, DEEP, 3 * k)
    arrow(d, k, 104, 60, 132, 60, GREY); arrow(d, k, 146, 104, 96, 138, GREY); arrow(d, k, 104, 180, 124, 180, GREY)


def ten(d, k):  # 클래스 5줄, 속성 1줄, 개체 4줄
    for i in range(10):
        y = 20 + i * 19 + (6 if i > 4 else 0) + (6 if i > 5 else 0)
        for j in range(3): rect(d, k, 34 + j * 58, y, 34 + j * 58 + 54, y + 14, "white" if i < 5 else GREY if i == 5 else BLUE)


def pairs(d, k):  # 10곳: 둘씩 45줄, 공통 약속 10줄
    ring = lambda cx, r: [(cx + r * math.sin(i * math.pi / 5), 120 - r * math.cos(i * math.pi / 5)) for i in range(10)]
    p = ring(60, 48)
    for i in range(10):
        for j in range(i): line(d, k, *p[i], *p[j], w=1)
    for q in p: dot(d, k, *q, 5)
    q = ring(180, 48)
    for a in q: line(d, k, 180, 120, *a, w=2, f=DEEP); dot(d, k, *a, 5)
    rect(d, k, 170, 110, 190, 130, BLUE); line(d, k, 120, 60, 120, 180, w=1, f=GREY)


def triple(d, k):  # 주어 -> 서술어 -> 목적어
    for i in range(3): rect(d, k, 12 + i * 74, 80, 80 + i * 74, 160)
    dog(d, k, 46, 122, 20, BLUE); arrow(d, k, 96, 120, 138, 120); person(d, k, 194, 108)


def row3(d, k):  # 표 한 줄 -> 문장 세 개
    for i in range(4): rect(d, k, 30 + i * 45, 22, 75 + i * 45, 56, BLUE if i == 0 else "white")
    arrow(d, k, 120, 64, 120, 84)
    for i in range(3):
        y = 116 + i * 42; dot(d, k, 52, y, 12, BLUE); link(d, k, (52, y), (166, y), 12, 16); rect(d, k, 150, y - 13, 206, y + 13)


def slots(d, k):  # 값(네모)은 목적어 자리에만
    for y, bad in ((74, 0), (172, 1)):
        for x in (46, 194): rect(d, k, x - 34, y - 30, x + 34, y + 30, "white")
        arrow(d, k, 88, y, 144, y)
        for x, box in ((46, bad), (194, not bad)):
            if box: rect(d, k, x - 18, y - 12, x + 18, y + 12, BLUE)
            else: dot(d, k, x, y, 14)
        if bad: cross(d, k, 46, y, 24)


def six(d, k):  # choco 하나에서 선 6개: 이름표 4, 값 2
    c = (120, 120)
    for i in range(6):
        a = math.radians(i * 60 - 90); p = (120 + 86 * math.cos(a), 120 + 86 * math.sin(a)); link(d, k, c, p, 22, 15)
        if i in (1, 2): rect(d, k, p[0] - 17, p[1] - 11, p[0] + 17, p[1] + 11)
        else: dot(d, k, *p, 14)
    dog(d, k, 120, 120, 19, BLUE)


def venn(d, k):  # 3줄 + 4줄, 겹치는 2줄 -> 5줄
    hoop(d, k, 88, 120, 66, 74); hoop(d, k, 152, 120, 66, 74)
    for x, y, f in ((50, 120, "white"), (120, 94, BLUE), (120, 146, BLUE), (190, 94, "white"), (190, 146, "white")): rect(d, k, x - 17, y - 9, x + 17, y + 9, f)


def newedge(d, k):  # 초코 -> 개 -> 동물, 새 선 초코 -> 동물
    a, b, c = (44, 194), (120, 52), (196, 194)
    link(d, k, a, b, 24, 16); link(d, k, b, c, 16, 22); link(d, k, a, c, 26, 22, True)
    dog(d, k, *a, 20, BLUE); dot(d, k, *b, 16); dot(d, k, *c, 22)


def domran(d, k):  # 왼쪽 = 동물, 오른쪽 = 사람
    hoop(d, k, 58, 120, 46, 58, None, DEEP, 3); hoop(d, k, 182, 120, 46, 58, None, DEEP, 3)
    dog(d, k, 58, 120, 22); person(d, k, 182, 106); arrow(d, k, 90, 120, 146, 120)


def infer(d, k):  # 적힌 선 4개, 새 선 3개
    ch, D, A, m, P, kim = (92, 120), (48, 40), (162, 40), (190, 120), (190, 206), (56, 204)
    link(d, k, ch, D, 20, 12); link(d, k, D, A, 12, 15); link(d, k, ch, m, 22, 14)
    link(d, k, (ch[0] - 7, ch[1]), (kim[0] - 7, kim[1]), 20, 14); link(d, k, (ch[0] + 8, ch[1]), (kim[0] + 8, kim[1]), 20, 14, True)
    link(d, k, ch, A, 20, 15, True); link(d, k, m, P, 14, 14, True)
    dog(d, k, *ch, 17, BLUE)
    for p, r in ((D, 12), (A, 15), (m, 13), (P, 13), (kim, 13)): dot(d, k, *p, r, "white")


def chain(d, k):  # 점 5개, 적은 선 4 + 새 선 6
    X = [24 + i * 48 for i in range(5)]
    for i in range(5):
        for j in range(i + 2, 5):
            r = (X[j] - X[i]) / 2; m = (X[i] + X[j]) / 2; up = (j - i) != 2
            d.arc([v * k for v in (m - r, 120 - r * .95, m + r, 120 + r * .95)], 180 if up else 0, 360 if up else 180, DEEP, 3 * k)
    for i in range(4): link(d, k, (X[i], 120), (X[i + 1], 120), 9, 9)
    for x in X: dot(d, k, x, 120, 9)


def match(d, k):  # 개인 초코의 이름만 읽는다
    for y, f, on in ((70, dog, 1), (172, cat, 0)):
        if on: d.rounded_rectangle([v * k for v in (10, y - 46, 230, y + 46)], 12 * k, "#e8f0fa", DEEP, 3 * k)
        link(d, k, (120, y), (44, y), 20, 14); link(d, k, (120, y), (198, y), 20, 20)
        dot(d, k, 44, y, 14); f(d, k, 120, y, 17, BLUE if on else "white"); rect(d, k, 180, y - 13, 218, y + 13, BLUE if on else "white")


def optional(d, k):  # 세 줄 중 나비의 수의사 칸만 비었다
    for i, f in enumerate((dog, cat, dog)):
        y = 58 + i * 62; rect(d, k, 30, y - 31, 120, y + 31); rect(d, k, 120, y - 31, 210, y + 31)
        f(d, k, 75, y + 2, 15)
        if i != 1: person(d, k, 165, y - 8, BLUE)
    d.rectangle([v * k for v in (120, 89, 210, 151)], None, DEEP, 4 * k)


def path(d, k):  # 타입 한 번, 상위 한 번
    A, D, C = (120, 36), (72, 116), (178, 116)
    link(d, k, D, A, 13, 18); link(d, k, C, A, 13, 18)
    for f, x, t in ((dog, 40, D), (dog, 110, D), (cat, 186, C)): link(d, k, (x, 200), t, 18, 13); f(d, k, x, 202, 15)
    dot(d, k, *D, 13); dot(d, k, *C, 13); dot(d, k, *A, 18, BLUE)


def inverse(d, k):
    dog(d, k, 46, 120, 24); person(d, k, 194, 104); arrow(d, k, 84, 100, 160, 100)
    dash(d, k, 168, 140, 94, 140, w=4, f=DEEP, n=6); d.polygon([(x * k, y * k) for x, y in ((82, 140), (95, 132), (95, 148))], DEEP)


def ways(d, k):  # 위: 한 방향, 아래: 양방향
    for y, two in ((72, 0), (168, 1)):
        for x in (44, 196): dot(d, k, x, y, 24, BLUE if two else "white")
        arrow(d, k, 76, y, 156, y, DEEP if two else INK)
        if two: arrow(d, k, 164, y, 84, y, DEEP)


def boxes(d, k):  # Lite, DL, Full: 뒤로 갈수록 크다
    for s, f in ((104, "white"), (70, "#d5e3f4"), (36, BLUE)): d.rounded_rectangle([v * k for v in (120 - s, 222 - 2 * s, 120 + s, 222)], 8 * k, f, INK, 3 * k)


def same49(d, k):  # 7 x 7: 맞는 4 + 25, 틀린 20
    for r in range(7):
        for c in range(7): rect(d, k, 22 + c * 28, 22 + r * 28, 50 + c * 28, 50 + r * 28, BLUE if (r < 2) == (c < 2) else "#eec4be")
    for a, b in ((22, 78), (78, 218)): d.rectangle([v * k for v in (a, a, b, b)], None, INK, 4 * k)


def clue(d, k):  # 발자국을 돋보기로 살피지만 끝은 아직 모른다
    for x, y in ((40, 196), (84, 158)):
        hoop(d, k, x, y, 11, 9, INK)
        for a, b in ((-13, -11), (-5, -17), (5, -17), (13, -11)): dot(d, k, x + a, y + b, 4, INK)
    line(d, k, 164, 140, 206, 190, w=11); hoop(d, k, 134, 104, 45, 45, "#dce8f6"); hoop(d, k, 134, 104, 45, 45, None, INK, 5)
    d.arc([v * k for v in (118, 78, 150, 110)], 180, 90, DEEP, 6 * k); line(d, k, 134, 110, 134, 120, w=6, f=DEEP); dot(d, k, 134, 131, 4, DEEP)


def nodog(d, k):  # 동물 밖의 개는 없다
    hoop(d, k, 88, 120, 74, 84); hoop(d, k, 88, 136, 44, 44, None, DEEP, 3); dog(d, k, 88, 138, 20, BLUE)
    for i in range(12): d.arc([v * k for v in (174, 96, 222, 144)], i * 30, i * 30 + 16, GREY, 3 * k)
    cross(d, k, 198, 120, 18)


def tree(d, k):  # 1 -> 2 -> 4 -> 8 -> 16
    P = [[(120 + 216 * ((i + .5) / 2 ** n - .5), 22 + n * 48) for i in range(2 ** n)] for n in range(5)]
    for a, b in zip(P, P[1:]):
        for i, q in enumerate(b): line(d, k, *a[i // 2], *q, w=2)
    for n, r in enumerate(P):
        for q in r: dot(d, k, *q, 7 if n < 4 else 5, BLUE if n == 4 else "white")


def stairs(d, k):  # 7단계, 앞의 둘
    for i in range(7): rect(d, k, 15 + i * 30, 192 - i * 24, 45 + i * 30, 216, BLUE if i < 2 else "white")
    line(d, k, 8, 216, 232, 216)


def fake4(d, k):  # 수의사 2 x 날짜 2: 진짜 2, 가짜 2
    L, R = [(54, 70), (54, 174)], [(188, 70), (188, 174)]
    for i in (0, 1): dash(d, k, 76, L[i][1], 160, R[1 - i][1], w=3, f=RED, n=8)
    for i in (0, 1): line(d, k, 76, L[i][1], 160, R[i][1], w=5, f=DEEP)
    for x, y in L: person(d, k, x, y - 12)
    for x, y in R: rect(d, k, x - 24, y - 22, x + 24, y + 22); rect(d, k, x - 24, y - 22, x + 24, y - 10, BLUE)


def form3(d, k):  # 칸 셋이 다 틀렸다
    d.rounded_rectangle([v * k for v in (34, 18, 206, 222)], 8 * k, "white", INK, 3 * k)
    for i in range(3): rect(d, k, 52, 38 + i * 60, 146, 82 + i * 60); cross(d, k, 176, 60 + i * 60, 11)
    for y in (112, 120, 128): line(d, k, 68, y, 130, y, w=2)
    dog(d, k, 99, 180, 14)


def report(d, k):  # 누가, 어느 속성, 어떤 규칙
    for i in range(3): rect(d, k, 10 + i * 77, 84, 76 + i * 77, 156, "white" if i < 2 else BLUE)
    cat(d, k, 43, 124, 17)
    for i in range(3): rect(d, k, 98, 98 + i * 16, 142, 110 + i * 16, DEEP if i == 0 else "white")
    line(d, k, 178, 108, 216, 108, 216, 132, 178, 132, 178, 108, w=2); line(d, k, 178, 108, 216, 132, w=2, f=RED); line(d, k, 178, 132, 216, 108, w=2, f=RED)


def three(d, k):  # 이름표 둘에 하나씩 + 둘을 묶은 것에 하나
    d.rounded_rectangle([v * k for v in (18, 66, 222, 190)], 10 * k, None, RED, 3 * k); cross(d, k, 120, 40, 13)
    for x in (70, 170):
        d.rounded_rectangle([v * k for v in (x - 40, 84, x + 40, 122)], 5 * k, BLUE, INK, 2 * k); dot(d, k, x - 28, 103, 4); line(d, k, x - 14, 103, x + 28, 103, w=2); cross(d, k, x, 154, 12)


def grid12(d, k):  # 3줄 x 4칸
    for r, f in enumerate((dog, cat, dog)):
        y = 62 + r * 60; f(d, k, 30, y, 14)
        for c in range(4): rect(d, k, 60 + c * 43, y - 22, 99 + c * 43, y + 22, BLUE)


def owners(d, k):  # 초코·나비 -> 미나, 보리 -> 준
    for f, y, t in ((dog, 44, 82), (cat, 120, 82), (dog, 200, 200)): link(d, k, (48, y), (188, t), 22, 24); f(d, k, 48, y, 18)
    hoop(d, k, 188, 82, 25, 25, BLUE); person(d, k, 188, 74); hoop(d, k, 188, 200, 25, 25); person(d, k, 188, 192)


def edges(d, k):  # 위: 사건 노드, 아래: 선에 직접
    for x in (34, 206): dot(d, k, x, 46, 15); dot(d, k, x, 186, 15)
    link(d, k, (120, 46), (34, 46), 14, 15); link(d, k, (120, 46), (206, 46), 14, 15); link(d, k, (120, 46), (120, 104), 14, 12)
    dot(d, k, 120, 46, 14, BLUE); rect(d, k, 96, 94, 144, 116); line(d, k, 14, 138, 226, 138, w=1, f=GREY)
    link(d, k, (34, 186), (206, 186), 15, 15); rect(d, k, 92, 172, 140, 200, BLUE)


def plane(d, k, u, ox, oy, xs, ys):
    for x in range(xs): line(d, k, ox + x * u, oy - (ys - 1) * u, ox + x * u, oy, w=1, f=GREY)
    for y in range(ys): line(d, k, ox, oy - y * u, ox + (xs - 1) * u, oy - y * u, w=1, f=GREY)


def transe(d, k):  # h(1,0) + r(0,1) = (1,1), 거짓 꼬리 (2,0)
    P = lambda x, y: (30 + x * 85, 196 - y * 85); plane(d, k, 85, 30, 196, 3, 3)
    dash(d, k, *P(1, 1), *P(2, 0), w=3, f=RED, n=8); link(d, k, P(1, 0), P(1, 1), 9, 13)
    dot(d, k, *P(1, 0), 9); dot(d, k, *P(1, 1), 13, BLUE); dot(d, k, *P(2, 0), 11, "#eec4be")


def tails(d, k):  # 가운데 자리: 초코·나비까지 1, 거짓 꼬리까지 0.5
    y = 150; line(d, k, 74, y, 166, y, w=4, f=DEEP); line(d, k, 120, y, 120, 124, w=4, f=RED)
    dog(d, k, 40, y, 22); cat(d, k, 200, y, 22); dot(d, k, 120, y, 9, BLUE)
    dot(d, k, 120, 110, 13, "#eec4be"); d.polygon([(a * k, b * k) for a, b in ((132, 106), (145, 111), (132, 115))], RED); dot(d, k, 124, 106, 1.5)
    d.pieslice([v * k for v in (104, 102, 126, 122)], 60, 200, "white", INK, 2 * k)


def cqs(d, k):  # 질문 넷 중 하나만 답이 없다
    for i in range(4):
        y = 40 + i * 53; d.ellipse([v * k for v in (22, y - 16, 74, y + 16)], "white", INK, 2 * k); d.polygon([(a * k, b * k) for a, b in ((36, y + 12), (30, y + 25), (50, y + 14))], INK)
        arrow(d, k, 86, y, 128, y)
        if i < 3: rect(d, k, 148, y - 17, 214, y + 17, BLUE); continue
        for a in (y - 17, y + 17): dash(d, k, 148, a, 214, a, w=3, f=RED, n=6)
        for a in (148, 214): dash(d, k, a, y - 17, a, y + 17, w=3, f=RED, n=3)


def two_ticks(t):  # 점검표의 빈 셋째 칸을 지워 "둘 다 맞음"으로
    ImageDraw.Draw(t).rectangle((84, 104, 107, 134), "white"); return t


def red_lamp(t):  # 신호등 맨 위(위반)만 붉게
    ImageDraw.floodfill(t, (170, 41), (217, 136, 128), thresh=60); return t


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"ontology-{n}")) for n in range(1, 5))
    a[0], a[22], b[7], c[21] = a[4], e[21], e[10], e[17]
    b[2], c[13] = two_ticks(b[2]), red_lamp(c[13])
    for i, f in ((3, nested), (4, spectrum), (5, ten), (7, pairs), (9, triple), (10, row3), (11, slots), (12, six), (15, venn),
                 (17, domran), (18, newedge), (19, infer), (20, chain)): a[i] = draw(f)
    for i, f in ((1, match), (3, optional), (4, path), (9, clue), (11, inverse), (12, ways), (14, boxes), (15, same49), (19, nodog), (23, tree)): b[i] = draw(f)
    for i, f in ((2, stairs), (5, cqs), (7, fake4), (9, form3), (12, report), (15, three), (17, grid12), (18, owners), (19, edges)): c[i] = draw(f)
    e[4], e[7] = draw(transe), draw(tails)
    for n, t in (("ontology-1", a), ("ontology-2", b), ("ontology-3", c), ("ontology-4", e[:8])): save(n, t)
