"""LLM 책 그림 장: 숫자·비율·방향이 뜻인 칸은 직접 그린다 (python llm_sheets.py)"""
from sheets import *
DEEP = "#3b6fb5"


def arrow(d, k, x0, y0, x1, y1, c=INK, w=3, h=8):
    a = math.atan2(y1 - y0, x1 - x0)
    d.line((x0 * k, y0 * k, (x1 - h * .7 * math.cos(a)) * k, (y1 - h * .7 * math.sin(a)) * k), c, w * k)
    d.polygon([((x1 + r * math.cos(a + t)) * k, (y1 + r * math.sin(a + t)) * k) for r, t in ((0, 0), (h * 1.3, math.pi - .5), (h * 1.3, math.pi + .5))], c)


def box(d, k, x0, y0, x1, y1, f="white", w=2):
    d.rectangle((x0 * k, y0 * k, x1 * k, y1 * k), f, INK, w * k)


def barset(d, k, x0, step, wid, base, hs, blue=()):
    d.line(((x0 - 6) * k, base * k, (x0 + step * (len(hs) - 1) + wid + 6) * k, base * k), INK, 3 * k)
    for i, h in enumerate(hs):
        if h: box(d, k, x0 + i * step, base - h, x0 + i * step + wid, base, BLUE if i in blue else "white")


def idf(d, k):  # 1000·100·10·1 을 로그로 누르면 6.91·4.61·2.30·0
    barset(d, k, 16, 21, 16, 200, [165, 16.5, 1.65, 0], (0,))
    arrow(d, k, 104, 120, 134, 120)
    barset(d, k, 146, 21, 16, 200, [v * 10 for v in (6.91, 4.61, 2.3)] + [0], (0,))


def analogy(d, k):  # king − man + woman = queen, 본문 좌표
    P = lambda x, y: (40 + x * 170, 120 - y * 115)
    k_, q, m, w = P(.9, .6), P(.9, -.6), P(.1, .6), P(.1, -.6)
    arrow(d, k, *m, k_[0] - 14, k_[1]); arrow(d, k, *w, q[0] - 14, q[1], DEEP, 4)
    for (x, y), r in ((m, 0), (w, 0), (k_, 1), (q, 1)):
        d.ellipse(((x - 11) * k, (y - 11) * k, (x + 11) * k, (y + 11) * k), BLUE if (x, y) == q else "white", INK, 2 * k)
        if r:
            d.polygon([((x + a) * k, (y + b) * k) for a, b in ((-12, -14), (-14, -30), (-6, -22), (0, -33), (6, -22), (14, -30), (12, -14))], "white", INK, 2 * k)


def w2v(d, k):  # 위: 주변 -> 가운데, 아래: 가운데 -> 주변
    for y, inward in ((74, True), (176, False)):
        for i in range(5):
            x = 24 + i * 48
            if i != 2:
                a, b = ((x, y - 14), (120 + (i - 2) * 5, y - 14))
                h = 26 + abs(i - 2) * 12
                pts = [(a[0] + (b[0] - a[0]) * t, a[1] - 4 * h * t * (1 - t)) for t in [j / 24 for j in range(25)]]
                if not inward: pts.reverse()
                d.line([(p * k, q * k) for p, q in pts[:-1]], INK, 2 * k)
                arrow(d, k, *pts[-3], *pts[-1], w=2, h=6)
            box(d, k, x - 16, y - 12, x + 16, y + 14, BLUE if (i == 2) == inward else "white")


def cosines(d, k):  # 같은 방향, 직각, 반대
    arrow(d, k, 22, 78, 100, 40, DEEP, 4); arrow(d, k, 22, 100, 72, 76)
    arrow(d, k, 150, 100, 220, 100, DEEP, 4); arrow(d, k, 150, 100, 150, 34)
    d.line((150 * k, 88 * k, 162 * k, 88 * k, 162 * k, 100 * k), INK, 2 * k)
    arrow(d, k, 120, 180, 212, 180, DEEP, 4); arrow(d, k, 120, 180, 28, 180)
    d.ellipse((115 * k, 175 * k, 125 * k, 185 * k), INK)


def temps(d, k):  # T=0.5 와 T=2 의 확률
    barset(d, k, 16, 32, 26, 200, [v * 190 for v in (.867, .117, .016)], (0,))
    barset(d, k, 136, 32, 26, 200, [v * 190 for v in (.506, .307, .186)], (0,))


def cot(d, k):  # 17.7 -> 78.7
    barset(d, k, 40, 100, 56, 210, [17.7 * 2.2, 78.7 * 2.2], (1,))
    d.rounded_rectangle((22 * k, 96 * k, 100 * k, 132 * k), 8 * k, "white", INK, 2 * k)
    d.polygon([(60 * k, 131 * k), (74 * k, 131 * k), (66 * k, 146 * k)], "white"); d.line((60 * k, 131 * k, 66 * k, 146 * k, 74 * k, 131 * k), INK, 2 * k)
    for x in (44, 61, 78): d.ellipse(((x - 4) * k, 110 * k, (x + 4) * k, 118 * k), INK)
    arrow(d, k, 92, 82, 128, 52)


def votes(d, k):  # 다섯 장 중 세 장이 같은 답
    for i, on in enumerate((1, 0, 1, 1, 0)):
        x = 10 + i * 45
        box(d, k, x, 84, x + 38, 140, BLUE if on else "white")
        cx, cy = (x + 19) * k, 112 * k
        if on: d.ellipse((cx - 9 * k, cy - 9 * k, cx + 9 * k, cy + 9 * k), None, INK, 3 * k)
        elif i == 1: d.polygon([(cx, cy - 10 * k), (cx + 10 * k, cy + 8 * k), (cx - 10 * k, cy + 8 * k)], None, INK, 3 * k)
        else: d.rectangle((cx - 8 * k, cy - 8 * k, cx + 8 * k, cy + 8 * k), None, INK, 3 * k)
        if on: d.line((cx, 144 * k, 120 * k, 176 * k), INK, 2 * k)
    d.ellipse((103 * k, 172 * k, 137 * k, 206 * k), BLUE, INK, 3 * k)


def masks(d, k):  # 위: 앞뒤를 보고 가운데, 아래: 앞만 보고 끝
    for y, blank, src in ((84, 2, (0, 1, 3, 4)), (190, 4, (0, 1, 2, 3))):
        for i in range(5):
            x = 10 + i * 45
            box(d, k, x, y - 18, x + 38, y + 18, "white" if i == blank else BLUE)
            if i == blank:
                for a in range(0, 38, 8): d.line(((x + a) * k, (y - 18) * k, (x + a + 3) * k, (y - 18) * k), "white", 3 * k)
        for i in src:
            x, t = 29 + i * 45, 29 + blank * 45
            h = 22 + abs(i - blank) * 7
            pts = [(x + (t - x) * j / 24, y - 21 - 4 * h * j / 24 * (1 - j / 24)) for j in range(25)]
            d.line([(p * k, q * k) for p, q in pts[:-1]], INK, 2 * k); arrow(d, k, *pts[-3], *pts[-1], w=2, h=6)


def merges(d, k):  # 기호 113, 93, 77, 62
    for i, v in enumerate((113, 93, 77, 62)):
        y = 34 + i * 48
        box(d, k, 14, y, 14 + v * 1.8, y + 30, BLUE)


def overlap(d, k):  # 1000 토큰, 청크 250, 이동 200
    s = .2
    box(d, k, 20, 28, 20 + 1000 * s, 50)
    for i in range(5):
        a, b, y = i * 200, min(i * 200 + 250, 1000), 72 + i * 32
        box(d, k, 20 + a * s, y, 20 + b * s, y + 22)
        if i: box(d, k, 20 + a * s, y, 20 + (a + 50) * s, y + 22, BLUE)
        if i < 4: box(d, k, 20 + (b - 50) * s, y, 20 + b * s, y + 22, BLUE)


def lowrank(d, k):  # 세로 3칸 × 가로 3칸 = 3×3
    c = 28
    for i in range(3): box(d, k, 14, 78 + i * c, 14 + c, 78 + (i + 1) * c, BLUE)
    for i in range(3): box(d, k, 56 + i * 20, 110, 76 + i * 20, 130, BLUE)
    for y in (115, 125): d.line((124 * k, y * k, 138 * k, y * k), INK, 3 * k)
    for r in range(3):
        for q in range(3): box(d, k, 146 + q * c, 78 + r * c, 146 + (q + 1) * c, 78 + (r + 1) * c)


def loop(d, k):  # 계획 -> 행동 -> 관찰
    R, pts = 66, [(120 + 66 * math.cos(math.radians(a)), 126 + 66 * math.sin(math.radians(a))) for a in (-90, 30, 150)]
    for a in (-90, 30, 150):
        d.arc(((120 - R) * k, (126 - R) * k, (120 + R) * k, (126 + R) * k), a + 30, a + 84, INK, 3 * k)
        e, f = math.radians(a + 80), math.radians(a + 90)
        arrow(d, k, 120 + R * math.cos(e), 126 + R * math.sin(e), 120 + R * math.cos(f), 126 + R * math.sin(f))
    for i, (x, y) in enumerate(pts):
        d.ellipse(((x - 30) * k, (y - 30) * k, (x + 30) * k, (y + 30) * k), BLUE if i == 1 else "white", INK, 3 * k)
    x, y = pts[0]
    for j in (-10, 0, 10): d.line(((x - 14) * k, (y + j) * k, (x + 14) * k, (y + j) * k), INK, 3 * k)
    x, y = pts[1]
    arrow(d, k, x - 16, y, x + 17, y, w=5, h=13)
    x, y = pts[2]
    d.ellipse(((x - 19) * k, (y - 11) * k, (x + 19) * k, (y + 11) * k), "white", INK, 3 * k); d.ellipse(((x - 6) * k, (y - 6) * k, (x + 6) * k, (y + 6) * k), INK)


def history(d, k):  # 입력 1000, 1500, 2000, 2500, 3000
    d.line((14 * k, 212 * k, 226 * k, 212 * k), INK, 3 * k)
    for i in range(5):
        x = 20 + i * 42
        box(d, k, x, 152, x + 32, 212)
        for j in range(i): box(d, k, x, 152 - 30 * (j + 1), x + 32, 152 - 30 * j, BLUE)


def error(d, k):  # 0~100 눈금, 80점, 구간 72~88
    X = lambda v: 20 + v * 2
    d.line((X(0) * k, 150 * k, X(100) * k, 150 * k), INK, 3 * k)
    for v in range(0, 101, 10): d.line((X(v) * k, 143 * k, X(v) * k, 157 * k), INK, 2 * k)
    d.rectangle((X(72) * k, 112 * k, X(88) * k, 150 * k), BLUE, INK, 2 * k)
    d.ellipse(((X(80) - 6) * k, 125 * k, (X(80) + 6) * k, 137 * k), INK)
    arrow(d, k, X(80) - 4, 96, X(72) - 8, 96); arrow(d, k, X(80) + 4, 96, X(88) + 8, 96)


def five(d, k):  # 다섯 칸짜리 요청서: 역할, 맥락, 지시, 형식, 예시
    d.rounded_rectangle((48 * k, 18 * k, 192 * k, 226 * k), 8 * k, "white", INK, 3 * k)
    d.rounded_rectangle((96 * k, 8 * k, 144 * k, 28 * k), 5 * k, BLUE, INK, 2 * k)
    for i in range(5):
        y = 38 + i * 37
        box(d, k, 60, y, 84, y + 26, BLUE)
        for j, w in ((8, 88), (18, 60)): d.line((94 * k, (y + j) * k, (94 + w) * k, (y + j) * k), INK, 2 * k)


def quarter(d, k):  # 16비트 -> 4비트, 넓이 1/4
    c = 28
    for n, x, y in ((4, 14, 64), (2, 168, 92)):
        for i in range(n * n): box(d, k, x + i % n * c, y + i // n * c, x + (i % n + 1) * c, y + (i // n + 1) * c, BLUE if n == 2 else "white")
    arrow(d, k, 134, 120, 160, 120)


def prefer(d, k):  # 두 답 중 고른 쪽만 파랗게
    for x, on in ((22, 0), (130, 1)):
        d.rounded_rectangle((x * k, 50 * k, (x + 88) * k, 166 * k), 6 * k, BLUE if on else "white", INK, 3 * k)
        for j, w in ((22, 60), (42, 60), (62, 40)): d.line(((x + 14) * k, (50 + j) * k, (x + 14 + w) * k, (50 + j) * k), INK, 2 * k)
    d.line((52 * k, 182 * k, 80 * k, 210 * k), INK, 5 * k); d.line((80 * k, 182 * k, 52 * k, 210 * k), INK, 5 * k)
    d.line((158 * k, 196 * k, 170 * k, 210 * k, 192 * k, 180 * k), DEEP, 6 * k, joint="curve")


def route(d, k):  # 열에 일곱은 작은 모델, 셋은 큰 모델
    for i in range(7):
        x, y = 24 + i % 4 * 25, 58 + i // 4 * 26
        d.ellipse(((x - 9) * k, (y - 9) * k, (x + 9) * k, (y + 9) * k), "white", INK, 2 * k)
    for i in range(3):
        x = 24 + i * 25
        d.ellipse(((x - 9) * k, 161 * k, (x + 9) * k, 179 * k), BLUE, INK, 2 * k)
    arrow(d, k, 118, 70, 152, 70); arrow(d, k, 92, 170, 128, 170)
    d.rounded_rectangle((166 * k, 52 * k, 202 * k, 88 * k), 5 * k, "white", INK, 3 * k)
    d.rounded_rectangle((138 * k, 124 * k, 230 * k, 216 * k), 8 * k, BLUE, INK, 3 * k)


if __name__ == "__main__":
    s = {n: list(cells(f"llm-{n}")) for n in (1, 2, 3, 4)}
    for n, i, fn in ((1, 7, idf), (1, 19, analogy), (1, 20, w2v), (1, 21, cosines), (2, 2, five), (2, 5, temps), (2, 6, cot), (2, 7, votes),
                     (2, 11, masks), (2, 15, merges), (2, 19, overlap), (3, 3, quarter), (3, 5, prefer), (3, 7, lowrank), (3, 11, loop), (3, 15, history), (3, 21, error), (4, 7, route)):
        s[n][i] = draw(fn)
    for n in (1, 2, 3): save(f"llm-{n}", s[n])
    save("llm-4", s[4][:8])
