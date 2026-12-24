"""RAG 그림 장: 생성 그림 + 개수·비율·순서가 뜻인 칸은 직접 그린다."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY, RED
SOFT = "#dbe7f6"


def poly(d, k, pts, f="white", w=2): d.polygon([(x * k, y * k) for x, y in pts], f, INK, w * k)


def x_(d, k, x, y, r=9): line(d, k, x - r, y - r, x + r, y + r, w=5, f=RED); line(d, k, x + r, y - r, x - r, y + r, w=5, f=RED)


def frame(d, k, x0, y0, x1, y1, f=DEEP, w=4): d.rounded_rectangle((x0 * k, y0 * k, x1 * k, y1 * k), 6 * k, None, f, w * k)


def page(d, k, x, y, w=36, h=46, f="white", n=4):  # 줄만 있는 종이
    rect(d, k, x, y, x + w, y + h, f)
    for i in range(n): line(d, k, x + 6, y + (i + 1) * h / (n + 1), x + w - 6, y + (i + 1) * h / (n + 1), w=1, f="#777777")


def mark(d, k, s, x, y, r=11, f="white"):  # o 원, q 네모, t 세모, z 마름모
    if s == "o": dot(d, k, x, y, r, f)
    elif s == "q": rect(d, k, x - r, y - r, x + r, y + r, f)
    elif s == "t": poly(d, k, ((x, y - r), (x + r, y + r), (x - r, y + r)), f)
    else: poly(d, k, ((x, y - r - 2), (x + r + 2, y), (x, y + r + 2), (x - r - 2, y)), f)


def bot(d, k, x, y, f=BLUE):  # 로봇 얼굴
    line(d, k, x, y - 27, x, y - 18, w=3); dot(d, k, x, y - 29, 3, f)
    d.rounded_rectangle(((x - 23) * k, (y - 18) * k, (x + 23) * k, (y + 18) * k), 7 * k, f, INK, 3 * k)
    dot(d, k, x - 9, y - 3, 3); dot(d, k, x + 9, y - 3, 3); line(d, k, x - 7, y + 9, x + 7, y + 9)


def lens(d, k, x, y, r=13): line(d, k, x + r * .7, y + r * .7, x + r * 1.7, y + r * 1.7, w=5); dot(d, k, x, y, r, "white")


def drum(d, k, x, y, w=44, h=46, f=BLUE):  # 저장소
    rect(d, k, x - w / 2, y, x + w / 2, y + h, f); d.ellipse(((x - w / 2) * k, (y + h - 8) * k, (x + w / 2) * k, (y + h + 8) * k), f, INK, 2 * k)
    d.rectangle(((x - w / 2 + 2) * k, (y + h - 9) * k, (x + w / 2 - 2) * k, (y + h) * k), f)
    d.ellipse(((x - w / 2) * k, (y - 8) * k, (x + w / 2) * k, (y + 8) * k), "white", INK, 2 * k)


def photo(d, k, x, y, s=52, other=False, f=BLUE):  # 산 그림 / 동그라미 그림
    rect(d, k, x, y, x + s, y + s * .8)
    if other: dot(d, k, x + s / 2, y + s * .4, s * .22, f)
    else: poly(d, k, ((x + 6, y + s * .7), (x + s * .4, y + s * .22), (x + s * .62, y + s * .5), (x + s * .75, y + s * .36), (x + s - 6, y + s * .7)), f)


def base(d, k, y=208): line(d, k, 18, y, 222, y)


# 레슨 1~3
def sevens(d, k):  # 7칸은 같고 시작만 3칸 다르다
    for y, s, f in ((66, 0, "white"), (150, 3, BLUE)):
        for i in range(7): rect(d, k, 24 + (s + i) * 19, y, 43 + (s + i) * 19, y + 28, f)
        x = 24 + s * 19; line(d, k, x, y, x, y - 24); poly(d, k, ((x, y - 24), (x + 16, y - 17), (x, y - 10)), f)
        dash(d, k, x + 133, y - 16, x + 133, 212, f=DEEP, w=3)
    line(d, k, 14, 212, 228, 212)


def pagesread(d, k):  # 1, 2, 3번 질문: 200q 와 200 + 3q
    base(d, k)
    for i in range(3):
        q, x = i + 1, 28 + i * 66
        rect(d, k, x, 208 - q * 200 * .29, x + 24, 208); rect(d, k, x + 27, 208 - (200 + 3 * q) * .29, x + 51, 208, BLUE)


def fourcards(d, k):
    for x in (62, 178):
        page(d, k, x - 24, 22, 48, 62, n=6); dash(d, k, x - 34, 53, x + 34, 53, f=RED, w=3)
        for s in (-1, 1): arrow(d, k, x + s * 8, 96, x + s * 26, 134); page(d, k, x + s * 27 - 22, 148, 44, 34, BLUE, 2)


def leftover(d, k):  # 새 카드 3장이 1~3번 자리를 덮고 4, 5번 옛 카드가 남는다
    for i in range(5):
        y = 16 + i * 43
        if i < 3: page(d, k, 26, y, 62, 32, BLUE, 2); arrow(d, k, 96, y + 16, 132, y + 16); page(d, k, 148, y, 62, 32, BLUE, 2)
        else:
            page(d, k, 148, y, 62, 32, "#e6e6e6", 2); frame(d, k, 143, y - 5, 215, y + 37, RED)


def tablerow(d, k):  # 머리글 줄 + 고른 줄 하나를 함께
    for r in range(5):
        for c in (0, 1): rect(d, k, 18 + c * 48, 40 + r * 32, 66 + c * 48, 72 + r * 32, BLUE if r == 0 else SOFT if r == 3 else "white")
    arrow(d, k, 124, 56, 146, 96); arrow(d, k, 124, 152, 146, 122)
    for r in (0, 1):
        for c in (0, 1): rect(d, k, 156 + c * 36, 78 + r * 32, 192 + c * 36, 110 + r * 32, SOFT if r else BLUE)
    frame(d, k, 151, 73, 233, 147)


def cutstrips(d, k):  # 12문장을 2개씩(다섯 번 자름) / 6개씩(한 번 자름). 파란 두 문장이 규칙과 예외
    for y, n in ((62, 2), (158, 6)):
        x = 14
        for i in range(12):
            if i and i % n == 0: line(d, k, x + 3, y - 14, x + 3, y + 44, w=3, f=RED); x += 6
            rect(d, k, x, y, x + 15, y + 30, BLUE if i in (3, 4) else "white"); x += 15


# 레슨 4~6
def embed(d, k):
    d.rounded_rectangle((22 * k, 40 * k, 82 * k, 82 * k), 12 * k, "white", INK, 3 * k); poly(d, k, ((38, 80), (54, 80), (34, 98)), "white"); line(d, k, 40, 80, 52, 80, w=4, f="white")
    page(d, k, 32, 136, 42, 56)
    for y, v in ((60, (1, 0, 2, 3, 1)), (164, (1, 0, 3, 3, 1))):
        arrow(d, k, 90, y, 106, y)
        for i, c in enumerate(v): rect(d, k, 122 + i * 21, y - 15, 143 + i * 21, y + 15, ("white", SOFT, BLUE, DEEP)[c])


def directions(d, k):  # 질문과 같은 방향, 직각, 반대
    arrow(d, k, 120, 156, 212, 156, DEEP); line(d, k, 120, 156, 210, 156, w=9, f=DEEP); arrow(d, k, 120, 156, 210, 156, DEEP)
    line(d, k, 120, 172, 206, 172, w=4); arrow(d, k, 120, 172, 212, 172)
    line(d, k, 120, 156, 120, 60, w=4); arrow(d, k, 120, 156, 120, 58); line(d, k, 120, 156, 30, 156, w=4); arrow(d, k, 120, 156, 28, 156)
    dot(d, k, 120, 156, 7, "white"); line(d, k, 136, 140, 136, 156, w=2); line(d, k, 120, 140, 136, 140, w=2)


def gates(d, k):  # 같은 기준선: 왼쪽 모델은 셋이 통과, 오른쪽은 하나도 없음
    for x, ys in ((66, ((-16, 30, 1), (14, 44, 1), (-10, 60, 1), (12, 104, 0), (-14, 120, 0))), (176, ((-14, 118, 1), (14, 132, 1), (-10, 148, 1), (12, 186, 0), (-14, 202, 0)))):
        line(d, k, x - 38, 20, x - 38, 216); line(d, k, x - 38, 216, x + 38, 216)
        for dx, y, b in ys: dot(d, k, x + dx, y, 8, BLUE if b else "white")
    dash(d, k, 16, 80, 226, 80, f=RED, w=4, n=13)


def rareword(d, k):  # 드문 파란 단어가 든 문서의 막대가 길다
    for i, f in enumerate((GREY, GREY, BLUE)): rect(d, k, 24 + i * 32, 24, 50 + i * 32, 42, f)
    line(d, k, 14, 60, 226, 60, w=1, f=GREY)
    for y, row, v in ((92, (0, 2, 0, 1), 78), (166, (1, 0, 1, 0), 22)):
        for i, c in enumerate(row): rect(d, k, 16 + i * 29, y, 40 + i * 29, y + 18, ("white", GREY, BLUE)[c])
        rect(d, k, 142, y - 2, 142 + v, y + 20, DEEP if v > 50 else "white")


def merge(d, k):  # A B C / B C D -> B C A D
    F = dict(o=BLUE)
    for x, s in ((38, "qot"), (112, "otz"), (204, "otqz")):
        frame(d, k, x - 22, 28, x + 22, 38 + len(s) * 44, INK, 2)
        for i, c in enumerate(s): mark(d, k, c, x, 54 + i * 44, 12, F.get(c, "white"))
    line(d, k, 52, 98, 96, 62, w=4, f=DEEP); line(d, k, 128, 54, 180, 54, w=4, f=DEEP); arrow(d, k, 150, 54, 176, 54, DEEP)


def stems(d, k):  # 같은 줄기에 다른 꼬리 -> 꼬리를 떼면 같다
    for y, t in ((46, "o"), (100, "t")):
        rect(d, k, 36, y - 16, 136, y + 16, BLUE); mark(d, k, t, 166, y, 13)
        dash(d, k, 145, y - 24, 145, y + 24, f=RED, w=4, n=5)
    arrow(d, k, 86, 128, 86, 152)
    for y in (176, 212): rect(d, k, 36, y - 14, 136, y + 14, BLUE)
    line(d, k, 162, 188, 186, 188, w=5); line(d, k, 162, 200, 186, 200, w=5)


def constant(d, k):  # c=1: 0.500 대 0.333 / c=60: 0.0164 대 0.0308. 점 = 나온 목록 수
    for x, a, b in ((66, 1, .667), (176, .533, 1)):
        line(d, k, x - 44, 190, x + 44, 190)
        rect(d, k, x - 34, 190 - 150 * a, x - 6, 190); rect(d, k, x + 6, 190 - 150 * b, x + 34, 190, BLUE)
        dot(d, k, x - 20, 206, 5, "white"); dot(d, k, x + 13, 206, 5, BLUE); dot(d, k, x + 27, 206, 5, BLUE)
    line(d, k, 121, 30, 121, 214, w=1, f=GREY)


def twelfth(d, k):  # 20개 중 앞 3개만 읽음, 정답은 12번째
    for i in range(20):
        x, y = 16 + i % 10 * 21, 64 + i // 10 * 68; page(d, k, x, y, 17, 40, BLUE if i == 11 else "white", 3)
    frame(d, k, 11, 56, 80, 112)


def narrow(d, k):  # 20 -> 3
    for i in range(20): page(d, k, 20 + i % 10 * 20, 24 + i // 10 * 42, 17, 32, n=3)
    poly(d, k, ((52, 112), (188, 112), (140, 150), (100, 150)), SOFT)
    for i in range(3): page(d, k, 58 + i * 44, 168, 36, 48, BLUE)


def flatten(d, k):  # 순위 1 1 2 3 4 7 12 18 35: 후보 수마다 건진 질문 수
    X, Y = lambda v: 24 + v * 3.8, lambda n: 208 - n * 18
    line(d, k, 24, 24, 24, 208, 222, 208); p, n = [X(0), Y(0)], 0
    for r in (1, 1, 2, 3, 4, 7, 12, 18, 35): p += [X(r), Y(n)]; n += 1; p += [X(r), Y(n)]
    line(d, k, *p, X(52), Y(9), w=5, f=DEEP); dash(d, k, 24, Y(10), 222, Y(10), f=GREY, w=2, n=14)


# 레슨 7~9
def cited(d, k):  # 답의 두 줄 중 하나만 근거가 있다
    rect(d, k, 16, 52, 96, 188); rect(d, k, 150, 52, 226, 188)
    rect(d, k, 26, 78, 86, 96, BLUE); rect(d, k, 26, 140, 86, 158, "#f3d9d6"); rect(d, k, 160, 78, 216, 96, BLUE)
    line(d, k, 88, 87, 158, 87, w=4, f=DEEP); dash(d, k, 88, 149, 146, 149, f=RED, w=4, n=5); x_(d, k, 188, 149, 12)


def policies(d, k):  # 가로 = 때. 막대 = 효력 기간, 점 = 저장한 날. 묻는 때에는 둘째가 효력이 있다
    for y, a, b, s, f in ((56, 18, 92, 150, "white"), (112, 92, 184, 86, BLUE), (168, 184, 226, 174, "white")):
        rect(d, k, a, y - 13, b, y + 13, f); dot(d, k, s, y, 6, RED)
    line(d, k, 14, 208, 228, 208); line(d, k, 160, 24, 160, 208, w=4, f=DEEP); poly(d, k, ((152, 14), (168, 14), (160, 28)), DEEP)


def halfrecall(d, k):  # 가져온 B A D 중 A 만 관련, C 는 놓침
    frame(d, k, 18, 28, 222, 118, INK, 2)
    for i in range(3): page(d, k, 34 + i * 62, 42, 46, 60, BLUE if i == 1 else "white")
    page(d, k, 97, 146, 46, 60, SOFT); frame(d, k, 90, 139, 150, 213, RED)


def firsthit(d, k):  # 첫 정답 2위 = 1/2, 1위 = 1
    for y, h, v in ((62, 1, .5), (156, 0, 1)):
        for i in range(3): page(d, k, 14 + i * 38, y - 22, 32, 44, BLUE if i == h else "white", 3)
        rect(d, k, 140, y - 12, 226, y + 12); rect(d, k, 140, y - 12, 140 + 86 * v, y + 12, DEEP)


def flip(d, k):  # 늘 답함 90 -> 0, 유보함 75 -> 90
    X, Y = lambda n: 28 + n * 1.9, lambda s: 208 - s * 1.9
    line(d, k, 28, 22, 28, 208, 222, 208); line(d, k, X(0), Y(90), X(100), Y(0), w=5); line(d, k, X(0), Y(75), X(100), Y(90), w=5, f=DEEP)
    n = 15 / 1.05; dot(d, k, X(n), Y(.9 * (100 - n)), 8, "white")


def fence(d, k):  # A사 문서 둘은 울타리 안, B사 문서 하나는 밖
    person(d, k, 40, 88); frame(d, k, 78, 48, 180, 176); lens(d, k, 66, 146, 11)
    page(d, k, 88, 80, 38, 52, BLUE); page(d, k, 134, 80, 38, 52, BLUE); page(d, k, 192, 80, 38, 52)
    d.arc((203 * k, 138 * k, 219 * k, 160 * k), 180, 360, INK, 3 * k); rect(d, k, 199, 149, 223, 167, GREY)


def staletime(d, k):  # 24 + 24 와 1 + 24 (시간)
    for y, t in ((72, 24), (154, 1)):
        rect(d, k, 22, y - 20, 22 + t * 4.1, y + 20); rect(d, k, 22 + t * 4.1, y - 20, 22 + (t + 24) * 4.1, y + 20, BLUE)
    line(d, k, 22, 30, 22, 200)


# 레슨 10~12
def chain(d, k):  # 민수 -> P1 -> X <- P2
    person(d, k, 34, 62, BLUE); arrow(d, k, 54, 76, 84, 76); rect(d, k, 94, 58, 130, 94)
    arrow(d, k, 134, 94, 160, 126); mark(d, k, "z", 178, 144, 22, BLUE); arrow(d, k, 134, 194, 160, 162); rect(d, k, 94, 178, 130, 214)


def localglobal(d, k):  # 위: 한 사람 둘레만, 아래: 무리마다 요약 카드
    P = ((120, 62), (84, 36), (156, 36), (84, 90), (156, 90))
    for p in P[1:]: line(d, k, *P[0], *p, w=3)
    d.ellipse((66 * k, 10 * k, 174 * k, 114 * k), None, DEEP, 4 * k)
    for i, p in enumerate(P): dot(d, k, *p, 9, "white" if i else BLUE)
    line(d, k, 12, 124, 228, 124, w=1, f=GREY)
    for x in (44, 120, 196):
        T = ((x, 206), (x - 20, 222), (x + 20, 222), (x, 184))
        for t in T[1:]: line(d, k, *T[0], *t, w=2)
        for t in T: dot(d, k, *t, 6, "white")
        page(d, k, x - 18, 138, 36, 28, BLUE, 2)


def merged(d, k):  # 위: 3개와 4개, 아래: 합치면 생기는 틀린 짝 12
    for px, xs, f in ((52, (22, 52, 82), "white"), (174, (129, 159, 189, 219), BLUE)):
        for x in xs: line(d, k, px, 50, x, 78, w=2)
        for x in xs: rect(d, k, x - 9, 78, x + 9, 94, f)
        person(d, k, px, 20, f)
    line(d, k, 12, 112, 228, 112, w=1, f=GREY)
    A, B = (60, 120, 180), (36, 92, 148, 204)
    for a in A:
        for b in B: line(d, k, a, 142, b, 206, w=2, f=RED)
    for a in A: rect(d, k, a - 10, 128, a + 10, 146)
    for b in B: rect(d, k, b - 10, 202, b + 10, 220, BLUE)


def rounds(d, k):  # 검색 때마다 남은 질문: 답 있는 것 80 32 12.8 5.1 2, 답 없는 것 늘 20
    base(d, k)
    for i in range(5):
        x, v = 28 + i * 39, 80 * .4 ** i; rect(d, k, x, 208 - 20 * 1.8, x + 28, 208, "#d5d5d5"); rect(d, k, x, 208 - (20 + v) * 1.8, x + 28, 208 - 20 * 1.8, BLUE)


def onesheet(d, k):  # 큰 종이 한 장에 이어진 결정들
    rect(d, k, 14, 24, 226, 216, "#f4f8fd"); P = [(56, 62), (120, 62), (184, 62), (184, 120), (120, 120), (56, 120), (56, 178), (120, 178), (184, 178)]
    line(d, k, *[v for q in P for v in q], w=4, f=DEEP)
    for i, (x, y) in enumerate(P):
        if i == 0: rect(d, k, x - 20, y - 24, x + 20, y + 20, "white"); person(d, k, x, y - 11, BLUE)
        elif i == 8: dot(d, k, x, y, 17, BLUE); dot(d, k, x, y, 11, "white")
        else: page(d, k, x - 18, y - 16, 36, 32, "white", 2)


def stairs(d, k):  # 하나씩 더한다
    base(d, k)
    for i in range(3):
        for j in range(i + 1): rect(d, k, 26 + i * 66, 208 - (j + 1) * 52, 82 + i * 66, 208 - j * 52 - 4, BLUE if j == i and i else "white")


def seqtoken(d, k):  # 위: 문서 하나로 토큰 다섯 / 아래: 토큰마다 다른 문서
    T = [34 + i * 43 for i in range(5)]
    page(d, k, 104, 12, 32, 38, BLUE, 3)
    for x in T: line(d, k, 120, 50, x, 82, w=2); rect(d, k, x - 14, 82, x + 14, 102)
    line(d, k, 12, 118, 228, 118, w=1, f=GREY); C_ = (BLUE, "white", GREY); Px = (56, 120, 184)
    for x, i in zip(T, (0, 1, 0, 2, 1)): line(d, k, Px[i], 168, x, 202, w=2); rect(d, k, x - 14, 202, x + 14, 222, C_[i])
    for x, f in zip(Px, C_): page(d, k, x - 16, 130, 32, 38, f, 3)


def sixeight(d, k):
    for i in range(8): rect(d, k, 24 + i % 4 * 50, 66 + i // 4 * 56, 66 + i % 4 * 50, 108 + i // 4 * 56, BLUE if i < 6 else "white")


def masked(d, k):  # 둘 다 7, 하나 빼도 7, 7, 둘 다 빼면 4
    line(d, k, 14, 182, 226, 182)
    for i, (v, a, b) in enumerate(((7, 1, 1), (7, 0, 1), (7, 1, 0), (4, 0, 0))):
        x = 22 + i * 52; rect(d, k, x, 182 - v * 21, x + 38, 182, BLUE if v == 7 else "#f3d9d6")
        for on, s, dx in ((a, "o", 9), (b, "q", 29)):
            if on: mark(d, k, s, x + dx, 202, 8, DEEP)
            else: line(d, k, x + dx - 7, 202, x + dx + 7, 202, w=3, f=GREY)


def samename(d, k):  # 표지는 같고 속 순서는 다르다
    for x, seq in ((62, "oqt"), (178, "oto")):
        rect(d, k, x - 34, 18, x + 34, 78, BLUE); rect(d, k, x - 22, 32, x + 22, 46); arrow(d, k, x, 84, x, 104)
        rect(d, k, x - 34, 112, x + 34, 224)
        for i, c in enumerate(seq):
            mark(d, k, c, x, 130 + i * 38, 10)
            if i < 2: line(d, k, x, 141 + i * 38, x, 157 + i * 38, w=2)
    lens(d, k, 112, 170, 14)


# 레슨 13~15
def shelf(d, k):  # 20권 중 5권
    for i in range(20):
        x, y = 20 + i % 10 * 20, 36 + i // 10 * 94; h = (0, 6, 2, 9, 4)[i * 3 % 5]; rect(d, k, x, y + h, x + 17, y + 66, BLUE if i in (1, 6, 9, 13, 17) else "white")
    line(d, k, 12, 103, 228, 103, w=4); line(d, k, 12, 197, 228, 197, w=4)


def beyond(d, k):  # 후보 15개 밖의 18번째
    for i in range(20): x = 15 + i * 10.2 + (i > 14) * 9; rect(d, k, x, 88, x + 8.5, 150, BLUE if i == 17 else "white")
    frame(d, k, 9, 78, 172, 160); arrow(d, k, 201.6, 192, 201.6, 164, RED)


def always(d, k):  # 한 주제 글의 이웃 닮음 11개(본문 순서). 낮은 셋에서 자른다
    V = (90, 88, 86, 93, 89, 87, 92, 85, 94, 84, 91); base(d, k)
    for i, v in enumerate(V): rect(d, k, 24 + i * 18, 208 - (v - 70) * 7, 38 + i * 18, 208, RED if v <= 86 else BLUE)


def toolbox(d, k, x, y):
    d.arc(((x - 11) * k, (y - 13) * k, (x + 11) * k, (y + 11) * k), 180, 360, INK, 4 * k); rect(d, k, x - 28, y, x + 28, y + 36, BLUE); line(d, k, x - 28, y + 14, x + 28, y + 14)


def saylock(d, k):  # 위: 말로만 막아 손이 닿는다, 아래: 자물쇠와 벽
    bot(d, k, 42, 76); d.rounded_rectangle((74 * k, 14 * k, 122 * k, 44 * k), 10 * k, "white", INK, 3 * k); x_(d, k, 98, 29, 8)
    arrow(d, k, 74, 76, 152, 76); toolbox(d, k, 192, 60); line(d, k, 12, 118, 228, 118, w=1, f=GREY)
    bot(d, k, 42, 182); arrow(d, k, 74, 182, 116, 182); line(d, k, 134, 134, 134, 222, w=8, f=DEEP); toolbox(d, k, 192, 164)
    d.arc((183 * k, 174 * k, 201 * k, 198 * k), 180, 360, INK, 4 * k); rect(d, k, 180, 186, 204, 206, GREY)


def twice(d, k):  # 모델 -> 도구 -> 모델 -> 답
    bot(d, k, 52, 62); arrow(d, k, 86, 62, 134, 62); rect(d, k, 150, 34, 206, 90); lens(d, k, 173, 57, 13)
    arrow(d, k, 150, 98, 84, 142); bot(d, k, 52, 176); arrow(d, k, 86, 176, 142, 176); page(d, k, 156, 146, 46, 60, SOFT)


def gauge(d, k):  # 앞 요청 80(흐림)과 마지막 요청 100 + 20
    base(d, k); rect(d, k, 44, 208 - 80 * 1.35, 92, 208, "#e6e6e6")
    rect(d, k, 146, 208 - 100 * 1.35, 194, 208, BLUE); rect(d, k, 146, 208 - 120 * 1.35, 194, 208 - 100 * 1.35, DEEP); frame(d, k, 134, 34, 206, 216, INK)


def stopline(d, k):  # 모델 8 도구 4 모델 8 | 도구 4 모델 8. 13초에 누르고 20초에 멈춤
    X = lambda s: 24 + s * 6
    for a, b, f in ((0, 8, BLUE), (8, 12, "white"), (12, 20, BLUE)): rect(d, k, X(a), 120, X(b), 156, f)
    for a, b in ((20, 24), (24, 32)):
        for p in ((X(a) + 3, 120, X(b), 120), (X(b), 120, X(b), 156), (X(a) + 3, 156, X(b), 156)): dash(d, k, *p, f=GREY, n=5)
    dot(d, k, X(13), 62, 15, RED); arrow(d, k, X(13), 80, X(13), 108, RED); line(d, k, X(20), 96, X(20), 180, w=6, f=RED)


def twostores(d, k):  # 왼쪽 쪽 전체 -> 저장소 하나 / 오른쪽 글과 그림 -> 저장소 둘
    def sheet(x):
        rect(d, k, x, 24, x + 64, 104)
        for y in (34, 44, 54): line(d, k, x + 8, y, x + 56, y, w=2, f="#777777")
        photo(d, k, x + 12, 66, 40)
    sheet(24); arrow(d, k, 56, 112, 56, 146); drum(d, k, 56, 166); frame(d, k, 18, 18, 94, 110)
    line(d, k, 112, 20, 112, 224, w=1, f=GREY)
    sheet(140); arrow(d, k, 158, 112, 146, 146); arrow(d, k, 186, 112, 200, 146); drum(d, k, 146, 166, f="white"); drum(d, k, 202, 166)
    frame(d, k, 144, 28, 200, 60, INK, 2); frame(d, k, 148, 62, 196, 102, DEEP, 3)


def fuse(d, k):  # 위: 두 순위 -> 하나, 아래: 비슷한 셋 중 하나와 다른 하나만
    for x, s in ((34, "oqt"), (88, "qot"), (186, "oqt")):
        for i, c in enumerate(s): mark(d, k, c, x, 26 + i * 32, 10, dict(o=BLUE).get(c, "white"))
    arrow(d, k, 114, 58, 152, 58); line(d, k, 12, 116, 228, 116, w=1, f=GREY)
    for i in range(4): photo(d, k, 12 + i * 56, 142, 48, i == 3)
    x_(d, k, 92, 161, 14); x_(d, k, 148, 161, 14)
    for x in (36, 204): line(d, k, x - 8, 204, x - 1, 212, x + 11, 196, w=5, f=DEEP)


def backtrace(d, k):  # 꼬리표 -> 쪽 -> 그림 영역
    rect(d, k, 112, 18, 216, 222)
    for y in (36, 50, 64, 78, 188, 202): line(d, k, 124, y, 204, y, w=2, f="#777777")
    photo(d, k, 130, 104, 68); frame(d, k, 122, 95, 206, 168)
    poly(d, k, ((18, 131), (32, 113), (70, 113), (70, 149), (32, 149)), BLUE); dot(d, k, 33, 131, 4, "white"); arrow(d, k, 74, 131, 116, 131)


def needed(d, k):  # 필요한 둘(테두리) 가운데 닮은 하나가 빠지고 다른 그림이 뽑힘
    frame(d, k, 12, 30, 160, 112); photo(d, k, 22, 44, 60); photo(d, k, 92, 44, 60); photo(d, k, 172, 44, 58, True, "white"); x_(d, k, 122, 68, 18)
    arrow(d, k, 52, 118, 74, 148); arrow(d, k, 200, 118, 176, 148); photo(d, k, 50, 160, 60); photo(d, k, 132, 160, 60, True, "white")


# 레슨 16~17
def smallbig(d, k):  # 한 줄로 찾고 문단을 건넨다
    rect(d, k, 16, 18, 118, 222)
    for i in range(11): line(d, k, 28, 36 + i * 17, 106, 36 + i * 17, w=7 if i == 5 else 3, f=DEEP if i == 5 else "#9a9a9a")
    frame(d, k, 22, 78, 112, 163); arrow(d, k, 122, 121, 144, 121); rect(d, k, 158, 76, 230, 166, SOFT)
    for i in range(5): line(d, k, 168, 87 + i * 17, 220, 87 + i * 17, w=6 if i == 2 else 3, f=DEEP if i == 2 else "#777777")
    lens(d, k, 34, 121, 11)


def labels3(d, k):  # 질문 낱말 셋: 조각에 하나 -> 이름표를 붙이면 셋
    for i, s in enumerate("oqt"): mark(d, k, s, 80 + i * 40, 30, 12, BLUE)
    line(d, k, 14, 56, 226, 56, w=1, f=GREY)
    rect(d, k, 52, 74, 188, 116); mark(d, k, "t", 80, 95, 11, BLUE); line(d, k, 104, 89, 174, 89, w=2, f="#777777"); line(d, k, 104, 101, 160, 101, w=2, f="#777777")
    arrow(d, k, 120, 124, 120, 140)
    rect(d, k, 52, 154, 188, 184, SOFT); mark(d, k, "o", 80, 169, 10, BLUE); mark(d, k, "q", 118, 169, 10, BLUE)
    rect(d, k, 52, 184, 188, 226); mark(d, k, "t", 80, 205, 11, BLUE); line(d, k, 104, 199, 174, 199, w=2, f="#777777"); line(d, k, 104, 211, 160, 211, w=2, f="#777777")


def window(d, k):  # 맞은 줄과 앞뒤 한 줄은 창 안, 예외(빨강)는 창 밖
    for i in range(6): y = 14 + i * 36 + (i > 3) * 8; rect(d, k, 46, y, 194, y + 20, DEEP if i == 2 else RED if i == 4 else "white")
    frame(d, k, 36, 41, 204, 151)


def failrate(d, k):
    base(d, k)
    for i, v in enumerate((5.7, 3.7, 2.9, 1.9)): rect(d, k, 28 + i * 50, 208 - v * 30, 64 + i * 50, 208, DEEP if i == 3 else BLUE)


def headers(d, k):  # 800 + 75 와 (200 + 75) x 4, 같은 축척
    u = .19; y = 66; rect(d, k, 18, y, 18 + 75 * u, y + 40, DEEP); rect(d, k, 18 + 75 * u, y, 18 + 875 * u, y + 40)
    for i in range(4):
        x = 14 + i * 54.5; rect(d, k, x, 150, x + 75 * u, 190, DEEP); rect(d, k, x + 75 * u, 150, x + 275 * u, 190)


def maxsim(d, k):  # 0.9 + 0.9 = 1.8 / 0.6 + 0.9 = 1.5
    line(d, k, 24, 34, 24, 206)
    for y, a in ((78, .9), (162, .6)): rect(d, k, 24, y - 20, 24 + a * 106, y + 20, BLUE); rect(d, k, 24 + a * 106, y - 20, 24 + (a + .9) * 106, y + 20)


def ends(d, k):  # E1 E3 E5 E4 E2
    base(d, k)
    for i, v in enumerate((.9, .5, .3, .4, .8)): rect(d, k, 26 + i * 40, 208 - v * 190, 56 + i * 40, 208, BLUE if i in (0, 4) else "white")


def indexsize(d, k):  # 같은 조각: 1 대 12.5
    for x in (58, 172): page(d, k, x - 20, 14, 40, 48); arrow(d, k, x, 68, x, 88)
    rect(d, k, 46, 104, 70, 128, BLUE)
    for i in range(13): x, y = 134 + i % 3 * 26, 104 + i // 3 * 24; rect(d, k, x, y, x + (26 if i < 12 else 13), y + 24, BLUE)


DRAWN = {1: {5: sevens, 7: pagesread, 12: fourcards, 15: leftover, 21: tablerow, 23: cutstrips},
         2: {2: embed, 3: directions, 7: gates, 10: rareword, 13: merge, 14: stems, 15: constant, 16: twelfth, 19: narrow, 23: flatten},
         3: {4: cited, 7: policies, 10: halfrecall, 11: firsthit, 15: flip, 21: fence, 23: staletime},
         4: {2: chain, 3: localglobal, 7: merged, 15: rounds, 18: onesheet, 19: stairs, 20: seqtoken, 21: sixeight, 22: samename, 23: masked},
         5: {1: shelf, 3: beyond, 7: always, 11: saylock, 12: twice, 13: gauge, 15: stopline, 18: twostores, 19: fuse, 20: backtrace, 23: needed},
         6: {2: smallbig, 4: labels3, 5: window, 6: failrate, 7: headers, 10: maxsim, 14: ends, 15: indexsize}}

if __name__ == "__main__":
    S = {n: list(cut(f"rag-{n}")) for n in DRAWN}; more = list(cut("rag-7"))  # rag-7: 다시 만든 칸 후보
    for to, i in ((9, 1), (18, 6), (21, 3)): S[2][to] = more[i]
    for t in (t for ts in S.values() for t in ts):  # 칸 끝에 남은 칸막이 선(가로로 절반 넘게 이어진 회색)만 지운다
        g = t.convert("L")
        for y in [*range(16), *range(C - 16, C)]:
            if sum(150 < g.getpixel((x, y)) < 246 for x in range(C)) > C * .5: t.paste("white", (0, max(0, y - 1), C, min(C, y + 2)))
    for n, fs in DRAWN.items():
        for i, f in fs.items(): S[n][i] = draw(f)
    for n, t in S.items(): save(f"rag-{n}", t[:16] if n == 6 else t)
