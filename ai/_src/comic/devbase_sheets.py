"""AI 개발 환경 그림 장: 생성 그림 + 개수·비율·순서가 뜻인 칸은 직접 그린다."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY
from dataeng_sheets import cross, tick, paper, PALE


def poly(d, k, pts, f="white", w=2): d.polygon([(x * k, y * k) for x, y in pts], f, INK, w * k)


def clicks(d, k):  # 화살표 스무 개와 명령 한 줄
    for i in range(20):
        x, y = 16 + i % 5 * 21, 34 + i // 5 * 44
        poly(d, k, [(x + a, y + b) for a, b in ((0, 0), (0, 22), (5, 17), (9, 25), (12, 23), (8, 15), (15, 15))])
    line(d, k, 126, 30, 126, 210, w=1, f=GREY)
    rect(d, k, 140, 84, 230, 150, "white", 3); line(d, k, 150, 104, 158, 111, 150, 118, w=3); line(d, k, 166, 118, 214, 118, w=5, f=DEEP)


def folder(d, k, x, y, f="white", w=54, h=38):
    poly(d, k, ((x, y), (x + w * .38, y), (x + w * .48, y + 7), (x + w, y + 7), (x + w, y + h), (x, y + h)), f)


def upone(d, k):  # me 아래 study(지금)와 data. 한 층 올라갔다 내려온다
    line(d, k, 120, 68, 120, 96, w=2); line(d, k, 52, 124, 52, 96, 188, 96, 188, 124, w=2)
    folder(d, k, 90, 28, w=60, h=40); folder(d, k, 22, 124, PALE, 60, 40); folder(d, k, 158, 124, BLUE, 60, 40)
    arrow(d, k, 38, 112, 80, 52, DEEP); arrow(d, k, 160, 52, 202, 112, DEEP)
    dot(d, k, 52, 184, 7, INK); line(d, k, 40, 212, 52, 192, 64, 212, w=3)


def fourfold(d, k):  # 폴더 넷에 다섯씩. 하나만 지우려다 넷을 지운다
    for i in range(4):
        x, y = 20 + i % 2 * 104, 26 + i // 2 * 100; folder(d, k, x, y, BLUE if i == 0 else "white", 92, 78)
        for j in range(5): dot(d, k, x + 16 + j * 15, y + 44, 5, "white" if i == 0 else INK)
        if i: cross(d, k, x + 78, y + 64, 7)
    for a in ((10, 16, 226, 16), (226, 16, 226, 216), (226, 216, 10, 216), (10, 216, 10, 16)): dash(d, k, *a, w=4, f="#d98880", n=16)


def threeofsix(d, k):  # 여섯 줄 중 2, 4, 6번째만
    for i in range(6): rect(d, k, 16, 20 + i * 34, 106, 44 + i * 34, BLUE if i % 2 else "white")
    arrow(d, k, 116, 118, 136, 118)
    for i in range(3): rect(d, k, 144, 74 + i * 34, 228, 98 + i * 34, BLUE)


def ninecells(d, k):  # 셋씩 세 묶음
    for g in range(3):
        for i in range(3): rect(d, k, 12 + g * 76 + i * 21, 122, 33 + g * 76 + i * 21, 156, BLUE if g == 0 else "white")
    for n, x0 in ((1, 43), (3, 119), (5, 195)):
        for i in range(n): x = x0 + (i - (n - 1) / 2) * 13; dot(d, k, x, 72, 6, BLUE if n == 1 else "white"); line(d, k, x - 6, 98, x, 80, x + 6, 98, w=2)


def onetwofour(d, k):  # 1, 2, 4 칸짜리 막대
    line(d, k, 14, 200, 226, 200, w=3)
    for x, n in ((28, 1), (96, 2), (164, 4)):
        for i in range(n): rect(d, k, x, 198 - (i + 1) * 40, x + 48, 198 - i * 40, BLUE)


def flag(d, k, x, y, f): line(d, k, x, y, x, y - 48, w=3); poly(d, k, ((x, y - 48), (x + 28, y - 38), (x, y - 26)), f)


def forward(d, k):  # 가지 없이 한 줄. main 깃발이 두 번째에서 세 번째로
    line(d, k, 38, 160, 200, 160, w=3)
    for x in (38, 119, 200): dot(d, k, x, 160, 15, BLUE if x == 200 else "white")
    for a in ((119, 142, 119, 96), (119, 96, 145, 106), (145, 106, 119, 116)): dash(d, k, *a, w=2, f=GREY, n=5)
    flag(d, k, 200, 144, DEEP); arrow(d, k, 134, 74, 184, 74, DEEP)


def halves(d, k):  # 16, 8, 4, 2, 1 (범인은 11번)
    for r, (a, b) in enumerate(((1, 16), (9, 16), (9, 12), (11, 12), (11, 11))):
        for i in range(1, 17): dot(d, k, 15 + (i - 1) * 14, 32 + r * 44, 5, "white" if not a <= i <= b else DEEP if r == 4 else BLUE)


def markers(d, k):  # 표시 세 줄과 내용 두 줄 -> 한 줄
    rect(d, k, 12, 28, 116, 212)
    for i in range(5):
        y = 50 + i * 35; m = i % 2 == 0; line(d, k, 24, y, 88 if m else 98, y, w=7 if m else 3, f=DEEP if m else INK)
        if m: cross(d, k, 101, y, 6, 3)
    arrow(d, k, 122, 120, 140, 120); rect(d, k, 150, 60, 230, 180); line(d, k, 164, 120, 216, 120, w=4)


def one25(d, k):  # 25개 중 하나 (4%)
    for i in range(25):
        x, y = 34 + i % 5 * 43, 34 + i // 5 * 43; paper(d, k, x, y, DEEP if i == 12 else "white", 28, 34)


def sixorders(d, k):  # 1칸 2칸 3칸 막대로 적은 셀 순서 여섯. 첫 줄만 맞다
    for r, p in enumerate(((1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1))):
        y = 14 + r * 37
        for c, n in enumerate(p):
            x = 16 + c * 56; rect(d, k, x, y, x + 46, y + 28, BLUE if r == 0 else "white")
            for i in range(n): dot(d, k, x + 23 + (i - (n - 1) / 2) * 12, y + 14, 4, INK)
        (tick if r == 0 else cross)(d, k, 208, y + 14, 9 if r == 0 else 6)


def gaps(d, k):  # 간격 1, 2, 4
    line(d, k, 14, 134, 226, 134, w=3); u = 27
    for i, x in enumerate((24, 24 + u, 24 + 3 * u, 24 + 7 * u)): dot(d, k, x, 134, 10, "white" if i < 3 else BLUE)
    for a, b in ((0, 1), (1, 3), (3, 7)): rect(d, k, 24 + a * u + 2, 164, 24 + b * u - 2, 178, PALE)


def waits(d, k):  # 10초 넷 사이에 0.5, 1, 2초
    u = 200 / 43.5; x = 20
    for i, w in enumerate((.5, 1, 2, 0)): rect(d, k, x, 84, x + 10 * u, 140, BLUE); x += (10 + w) * u
    x = 20 + 10 * u
    for w in (.5, 1, 2): line(d, k, x + w * u / 2, 160, x + w * u / 2, 190, w=max(2, round(w * u)), f="#d98880"); x += (10 + w) * u


def venn(d, k):  # 11, 7, 8
    for x in (90, 150): d.ellipse(((x - 78) * k, 42 * k, (x + 78) * k, 198 * k), None, INK, 3 * k)
    for n, x0, c, f in ((11, 27, 3, "white"), (7, 104, 2, BLUE), (8, 180, 2, "white")):
        for i in range(n): dot(d, k, x0 + 4 + i % c * 16 + (8 if i // c * c + c > n and n % c == 1 and c == 2 else 0), 88 + i // c * 20, 6, f)


def notboth(d, k):  # 열 명 중 일곱과 둘
    for x0, n in ((16, 7), (134, 2)):
        for i in range(10): person(d, k, x0 + 20 + i % 2 * 48, 24 + i // 2 * 42, BLUE if i >= 10 - n else "white")
    line(d, k, 120, 14, 120, 226, w=2, f=GREY)


def outfits(d, k):  # 윗옷 셋, 바지 넷, 선 열둘
    A, B_ = (48, 120, 192), (34, 91, 148, 205)
    for a in A:
        for b in B_: line(d, k, a, 78, b, 158, w=2, f=GREY)
    for x in A: poly(d, k, [(x + p, 58 + q) for p, q in ((-14, -30), (-30, -18), (-24, -4), (-16, -8), (-16, 22), (16, 22), (16, -8), (24, -4), (30, -18), (14, -30), (0, -24))], BLUE)
    for x in B_: poly(d, k, [(x + p, 186 + q) for p, q in ((-14, -28), (14, -28), (17, 28), (4, 28), (0, -8), (-4, 28), (-17, 28))])


def pigeons(d, k):  # 칸 넷, 비둘기 다섯
    def bird(x, y, f): d.ellipse(((x - 19) * k, (y - 9) * k, (x + 13) * k, (y + 11) * k), f, INK, 2 * k); dot(d, k, x + 13, y - 11, 8, f); poly(d, k, ((x + 20, y - 13), (x + 28, y - 10), (x + 20, y - 7)), INK); poly(d, k, ((x - 17, y - 2), (x - 30, y - 9), (x - 27, y + 5)), f)
    for i in range(4):
        x, y = 18 + i % 2 * 104, 18 + i // 2 * 104; rect(d, k, x, y, x + 100, y + 100, "white", 3)
        for yy, f in (((34, BLUE), (76, BLUE)) if i == 3 else ((70, "white"),)): bird(x + 48, y + yy, f)


def tree(d, k):  # 점 여섯, 선 다섯
    P = ((120, 36), (64, 110), (176, 110), (34, 190), (94, 190), (176, 190))
    for a, b in ((0, 1), (0, 2), (1, 3), (1, 4), (2, 5)): line(d, k, *P[a], *P[b], w=4, f=DEEP)
    for x, y in P: dot(d, k, x, y, 15, "white")


def plugs(d, k):  # 기구 셋의 선 끝 플러그가 모두 벽 콘센트를 향한다
    rect(d, k, 196, 14, 230, 226, PALE, 3)
    for i, y in enumerate((52, 120, 188)):
        rect(d, k, 202, y - 20, 224, y + 20, "white")
        for q in (-8, 8): dot(d, k, 213, y + q, 3, INK)
        line(d, k, 66, y, 136, y, w=4); rect(d, k, 136, y - 15, 162, y + 15, BLUE)
        for q in (-8, 8): line(d, k, 162, y + q, 180, y + q, w=5)
    poly(d, k, ((26, 58), (38, 28), (56, 28), (68, 58)), "white", 3); line(d, k, 47, 58, 47, 74, w=4); line(d, k, 32, 74, 62, 74, w=4)
    rect(d, k, 20, 98, 72, 142, "white", 3); line(d, k, 30, 98, 30, 88, 62, 88, 62, 98, w=3); line(d, k, 32, 120, 60, 120, w=3)
    dot(d, k, 46, 188, 26, "white"); line(d, k, 46, 172, 46, 204, w=3); line(d, k, 30, 188, 62, 188, w=3); dot(d, k, 46, 188, 5, INK)


def parts(d, k):  # 스물넷과 아홉(3 + 4 + 2)
    for i in range(24): rect(d, k, 12 + i % 4 * 27, 38 + i // 4 * 28, 33 + i % 4 * 27, 60 + i // 4 * 28)
    line(d, k, 128, 26, 128, 214, w=1, f=GREY)
    for c, (n, f) in enumerate(((3, BLUE), (4, PALE), (2, DEEP))):
        for i in range(n): rect(d, k, 142 + c * 31, 178 - i * 28, 165 + c * 31, 200 - i * 28, f)


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"devbase-{n}")) for n in range(1, 5))
    a[18] = e[9]
    for i, f in ((0, clicks), (4, upone), (7, fourfold), (10, threeofsix), (12, ninecells), (15, onetwofour), (20, forward), (23, halves)): a[i] = draw(f)
    for i, f in ((5, markers), (14, one25), (15, sixorders), (18, gaps), (23, waits)): b[i] = draw(f)
    for i, f in ((2, venn), (7, notboth), (9, outfits), (11, pigeons), (13, tree), (17, plugs), (23, parts)): c[i] = draw(f)
    for n, t in (("devbase-1", a), ("devbase-2", b), ("devbase-3", c), ("devbase-4", e[:8])): save(n, t)
