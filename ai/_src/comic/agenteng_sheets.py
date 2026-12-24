"""에이전트 공학 그림 장: 생성 그림 + 개수·비율·순서가 뜻인 칸은 직접 그린다."""
import math, random
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, RED, DEEP, GREY


def over(tile, fn):  # 생성 그림 위에 덧그리기
    im = tile.resize((C * 4, C * 4), Image.LANCZOS); fn(ImageDraw.Draw(im), 4)
    return im.resize((C, C), Image.LANCZOS)


def parallel(d, k):  # 세 갈래 2초 + 합치기 2초
    for y in (44, 98, 152):
        rect(d, k, 20, y, 112, y + 34, BLUE); line(d, k, 112, y + 17, 134, y + 17, 134, 115, w=2)
    arrow(d, k, 134, 115, 146, 115); rect(d, k, 148, 98, 226, 132)
    line(d, k, 20, 212, 226, 212, w=2)
    for x in (20, 134, 226): line(d, k, x, 206, x, 218, w=2)


def react(d, k):  # 손잡이를 지우고 생각 -> 행동 -> 관찰 세 자리로
    d.rectangle((3 * k, 20 * k, 91 * k, 163 * k), "white")
    p = [q for i in range(13) for q in (118 - 72 * math.cos(math.radians(-62 + i * 10)), 112 - 72 * math.sin(math.radians(-62 + i * 10)))]
    line(d, k, *p[:-2], w=4, f=DEEP); arrow(d, k, *p[-4:], DEEP)


def calls(d, k):  # 부른 횟수 4 와 1
    line(d, k, 120, 172, 120, 226, w=1, f=GREY)
    for i in range(4): dot(d, k, 30 + i * 22, 200, 8, BLUE)
    dot(d, k, 180, 200, 8, BLUE)


def decay(d, k):  # 0.8 의 0~6 제곱
    for i in range(7):
        h = 168 * .8 ** i; rect(d, k, 18 + i * 30, 206 - h, 40 + i * 30, 206, DEEP if i == 6 else BLUE)
    line(d, k, 10, 206, 230, 206)


def graph(d, k):  # 네 칸, 되돌아가는 갈림길
    N = [(38, 130), (100, 130), (162, 130), (214, 130)]
    for i, (x, y) in enumerate(N):
        dot(d, k, x, y, 19, BLUE if i == 1 else "white")
        if i < 3: arrow(d, k, x + 21, y, N[i + 1][0] - 22, y)
    p = [q for i in range(17) for q in (69 + 31 * math.cos(math.radians(i * 11.25)), 108 - 48 * math.sin(math.radians(i * 11.25)))]
    line(d, k, *p, w=3, f=DEEP); arrow(d, k, 39, 92, 38, 109, DEEP)


def adapter(d, k):  # 모양이 다른 셋을 한 틀이 받아 같은 모양으로 내보낸다
    for i, y in enumerate((50, 120, 190)):
        if i == 0: dot(d, k, 34, y, 20, "white")
        elif i == 1: d.polygon([(34 * k, (y - 22) * k), (56 * k, (y + 18) * k), (12 * k, (y + 18) * k)], "white", INK, 3 * k)
        else: rect(d, k, 15, y - 19, 53, y + 19)
        arrow(d, k, 62, y, 90, y); arrow(d, k, 148, y, 176, y)
        d.rounded_rectangle((182 * k, (y - 19) * k, 224 * k, (y + 19) * k), 9 * k, BLUE, INK, 3 * k)
    d.rounded_rectangle((94 * k, 20 * k, 146 * k, 220 * k), 10 * k, DEEP, INK, 3 * k)


def redo(d, k):  # 위: 한 노드 6개, 아래: 하나씩. 6번째에서 죽음. 빨강 테두리 = 다시 하는 일
    for y, one in ((58, 1), (158, 0)):
        if one: d.rounded_rectangle((6 * k, (y - 16) * k, 234 * k, (y + 44) * k), 8 * k, "#f3f3f3", INK, 3 * k)
        for i in range(6):
            x = 15 + i * 36; rect(d, k, x, y, x + 28, y + 28, RED if one or i == 5 else BLUE)
        x = 15 + 5 * 36; line(d, k, x + 6, y + 6, x + 22, y + 22, w=4); line(d, k, x + 22, y + 6, x + 6, y + 22, w=4)
    p = [184, 34, 184, 20, 29, 20]; line(d, k, *p, w=3, f=DEEP); arrow(d, k, 29, 20, 29, 38, DEEP)
    p = [209, 150, 209, 136, 232, 136, 232, 172]; line(d, k, *p, w=3, f=DEEP); arrow(d, k, 232, 172, 225, 172, DEEP)


def six(d, k):  # 문서 3 -> 노드 6
    for i in range(3):
        y = 24 + i * 72; rect(d, k, 24, y, 74, y + 52)
        for q in (14, 38): line(d, k, 33, y + q, 65, y + q, w=3, f=DEEP if q < 20 else GREY)
        for j in (0, 1):
            arrow(d, k, 82, y + 26, 128, y + 12 + j * 28); rect(d, k, 134, y + 2 + j * 28, 204, y + 22 + j * 28, BLUE)
            line(d, k, 144, y + 12 + j * 28, 192, y + 12 + j * 28, w=3, f=DEEP if j == 0 else "#7a7a7a")


def chunks(d, k):  # 600자: 200자씩, 시작 0 150 300 450 (한 칸 = 0.34)
    u = .34; X = lambda v: 18 + v * u
    rect(d, k, X(0), 26, X(600), 50)
    for i in range(4):
        a = i * 150; y = 74 + i * 38; rect(d, k, X(a), y, X(min(a + 200, 600)), y + 26, BLUE)
        if i: rect(d, k, X(a), y, X(a + 50), y + 26, DEEP); rect(d, k, X(a), y - 38, X(a + 50), y - 12, DEEP)


def tree(d, k):  # 노드 10 -> 4,4,2 -> 1
    X = lambda i: 17 + i * 23
    for j, g in enumerate((range(0, 4), range(4, 8), range(8, 10))):
        cx = sum(map(X, g)) / len(g)
        for i in g: line(d, k, X(i), 58, cx, 112, w=2)
        line(d, k, cx, 132, 120, 188, w=2); dot(d, k, cx, 122, 14, BLUE)
    for i in range(10): rect(d, k, X(i) - 9, 34, X(i) + 9, 60)
    dot(d, k, 120, 198, 18, DEEP)


def ivf(d, k):  # 질문(빨강)과 가까운 구역 둘만 파랑
    R = random.Random(4); cs = [(46, 48), (122, 40), (198, 54), (42, 124), (120, 122), (200, 132), (48, 198), (126, 202), (198, 204)]; q = (150, 150)
    near = sorted(cs, key=lambda c: math.dist(c, q))[:2]
    for c in cs:
        on = c in near; d.ellipse([(c[0] - 34) * k, (c[1] - 34) * k, (c[0] + 34) * k, (c[1] + 34) * k], "#d5e2f3" if on else "white", INK if on else GREY, (3 if on else 2) * k)
        for _ in range(7):
            a, r = R.uniform(0, 6.28), R.uniform(3, 26); dot(d, k, c[0] + r * math.cos(a), c[1] + r * math.sin(a), 3, DEEP if on else GREY)
    dot(d, k, *q, 8, RED)


def layers(d, k):  # 위층 4점, 아래층 여러 점. 위에서 크게, 아래에서 촘촘히
    for y in (28, 134): d.polygon([(x * k, z * k) for x, z in ((44, y), (232, y), (196, y + 82), (8, y + 82))], "#f6f8fc", INK, 2 * k)
    U = [(48, 86), (100, 50), (150, 84), (194, 52)]; line(d, k, *[v for p in U for v in p], w=2, f=GREY)
    R = random.Random(9); L = [(40 + c * 24 + R.uniform(-5, 5) - r * 7, 146 + r * 19 + R.uniform(-3, 3)) for r in range(4) for c in range(7)]
    for i, p in enumerate(L):
        for q in sorted(L, key=lambda z: math.dist(z, p))[1:4]: line(d, k, *p, *q, w=1, f=GREY)
    for p in L: dot(d, k, *p, 3, INK)
    for p in U: dot(d, k, *p, 6, "white")
    arrow(d, k, 54, 82, 95, 53, DEEP); arrow(d, k, 105, 53, 145, 80, DEEP)
    g = [L[4], L[11], L[12], L[19]]; dash(d, k, 150, 90, *g[0], w=3, f=DEEP, n=6)
    for a, b in zip(g, g[1:]): line(d, k, *a, *b, w=4, f=DEEP)
    dot(d, k, *g[-1], 7, RED)


def onleft(d, k):  # 10개 중 1개
    for i in range(10): dot(d, k, 32 + i % 5 * 44, 46 + i // 5 * 42, 14, BLUE if i == 7 else "white")
    arrow(d, k, 120, 118, 120, 158); dot(d, k, 120, 194, 18, BLUE)


def unit(d, k):  # 길이 1인 두 화살표 (1,0), (0.6,0.8) 와 거리
    x, y, r = 62, 178, 142
    d.arc(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), -90, 0, GREY, 2 * k)
    arrow(d, k, x, y, x + r, y); arrow(d, k, x, y, x + .6 * r, y - .8 * r); dash(d, k, x + r, y, x + .6 * r, y - .8 * r, f=RED, w=3, n=8)
    dot(d, k, x, y, 5)


def local(d, k):  # 100점 중 10점이 파랑인데 질문 둘레 10점에는 없다
    P = [(24 + i % 10 * 21.3, 24 + i // 10 * 21.3) for i in range(100)]; q = (76, 164)
    on = sorted(P, key=lambda p: math.dist(p, (205, 40)))[:10]; near = sorted(P, key=lambda p: math.dist(p, q))[:10]
    r = max(math.dist(p, q) for p in near) + 7
    d.ellipse([(q[0] - r) * k, (q[1] - r) * k, (q[0] + r) * k, (q[1] + r) * k], "#fbeceb", RED, 3 * k)
    for p in P: dot(d, k, *p, 6, BLUE if p in on else "white")
    dot(d, k, *q, 5, RED)


def quarter(d, k):  # 4바이트 -> 1바이트
    for i in range(4): rect(d, k, 24, 40 + i * 40, 96, 80 + i * 40, BLUE)
    arrow(d, k, 112, 120, 142, 120); rect(d, k, 154, 160, 226, 200, BLUE)


def hundred(d, k):  # 100개 중 1개
    for i in range(100): dot(d, k, 26 + i % 10 * 21, 26 + i // 10 * 21, 7 if i == 63 else 5, DEEP if i == 63 else "white")


def cross(d, k):  # 14+2w, 13+4w, 11+5w (w 0~3)
    X, Y = lambda w: 30 + w * 64, lambda s: 212 - (s - 10) * 11.5
    line(d, k, 30, 20, 30, 212, 226, 212)
    for a, b, f in ((14, 2, "#8a8a8a"), (13, 4, DEEP), (11, 5, RED)): line(d, k, X(0), Y(a), X(3), Y(a + 3 * b), w=5, f=f)
    for w, s in ((.5, 15), (2, 21)): dot(d, k, X(w), Y(s), 7, "white")


def fifteen(d, k):  # 5+5+5 와 5(동시)+2  (1초 = 13.6칸)
    u = 13.6
    for i in range(3): rect(d, k, 18 + i * 5 * u, 40, 18 + (i + 1) * 5 * u, 68, BLUE)
    line(d, k, 8, 96, 232, 96, w=1, f=GREY)
    for i in range(3): rect(d, k, 18, 118 + i * 34, 18 + 5 * u, 144 + i * 34, BLUE)
    rect(d, k, 18 + 5 * u, 118, 18 + 7 * u, 212)


def backoff(d, k):  # 시도 넷, 사이 1 2 4
    x = 26; line(d, k, 14, 150, 230, 150, w=2, f=GREY)
    for i, w in enumerate((1, 2, 4, 0)):
        if w: line(d, k, x, 172, x + w * 26, 172, w=5, f=BLUE); line(d, k, x, 164, x, 180, w=2); line(d, k, x + w * 26, 164, x + w * 26, 180, w=2)
        if i < 3: line(d, k, x - 9, 108, x + 9, 126, w=5, f=RED); line(d, k, x + 9, 108, x - 9, 126, w=5, f=RED)
        else: line(d, k, x - 11, 116, x - 3, 126, x + 12, 104, w=6, f=DEEP)
        line(d, k, x, 134, x, 150, w=3); x += w * 26


def tries(d, k):  # 0.8, 0.96, 0.992
    for i, p in enumerate((.8, .96, .992)):
        x = 34 + i * 64; rect(d, k, x, 30, x + 44, 206); rect(d, k, x, 206 - 176 * p, x + 44, 206, BLUE)
    line(d, k, 18, 206, 222, 206)


def fourof(d, k):  # 8번 중 6번 성공, 그중 4개를 골라 테두리
    for i in range(8):
        x, y = 38 + i % 4 * 55, 82 + i // 4 * 76; ok = i not in (3, 6); dot(d, k, x, y, 20, BLUE if ok else "white")
        if ok: line(d, k, x - 9, y, x - 2, y + 8, x + 10, y - 9, w=4)
        else: line(d, k, x - 8, y - 8, x + 8, y + 8, w=4, f=RED); line(d, k, x + 8, y - 8, x - 8, y + 8, w=4, f=RED)
    for i in (0, 2, 4, 6): x, y = 38 + i % 4 * 55, 82 + i // 4 * 76; d.rounded_rectangle(((x - 26) * k, (y - 26) * k, (x + 26) * k, (y + 26) * k), 6 * k, None, DEEP, 4 * k)


def spend(d, k):  # 단계마다 입력(파랑) 0.006 0.0105 0.015, 출력(흰) 0.0045 0.0045 0.006
    for i, (a, b) in enumerate(((6, 4.5), (10.5, 4.5), (15, 6))):
        x = 30 + i * 66; rect(d, k, x, 206 - a * 8, x + 46, 206, BLUE); rect(d, k, x, 206 - (a + b) * 8, x + 46, 206 - a * 8)
    line(d, k, 16, 206, 226, 206)


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"agenteng-{n}")) for n in range(1, 5))
    a[7], a[15], a[16] = e[11], e[15], e[9]
    a[10] = over(a[10], react); a[12] = over(a[12], calls)
    for i, f in ((4, parallel), (20, decay)): a[i] = draw(f)
    for i, f in ((0, adapter), (10, graph), (15, redo), (19, six), (21, chunks), (23, tree)): b[i] = draw(f)
    for i, f in ((2, ivf), (3, layers), (4, onleft), (5, unit), (7, local), (12, quarter), (13, hundred), (15, cross), (18, fifteen), (19, backoff), (20, tries)): c[i] = draw(f)
    for i, f in ((4, fourof), (5, spend)): e[i] = draw(f)
    for n, t in (("agenteng-1", a), ("agenteng-2", b), ("agenteng-3", c), ("agenteng-4", e[:8])): save(n, t)
