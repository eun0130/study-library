"""AI 백엔드 그림 장: 생성 그림 + 개수·크기·순서가 뜻인 칸은 직접 그린다."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY

RED = "#d98880"


def cross(d, k, x, y, r=8): line(d, k, x - r, y - r, x + r, y + r, w=5, f=RED); line(d, k, x - r, y + r, x + r, y - r, w=5, f=RED)
def tick(d, k, x, y, f=DEEP): line(d, k, x - 8, y, x - 2, y + 7, x + 9, y - 8, w=4, f=f)


def rows(d, k):  # 왼쪽: 두 번 눌러도 한 칸, 오른쪽: 두 줄
    for x, n in ((14, 1), (134, 2)):
        for i in range(2): arrow(d, k, x + 28 + i * 36, 34, x + 28 + i * 36, 78, DEEP)
        for r in range(4):
            y = 92 + r * 30; rect(d, k, x, y, x + 92, y + 30, BLUE if r < n else "white")
            if r < n: tick(d, k, x + 46, y + 15)
    line(d, k, 120, 24, 120, 216, w=1, f=GREY)


def blankline(d, k):  # 헤더 줄들, 빈 줄, 본문
    rect(d, k, 40, 18, 200, 222)
    for i, w in enumerate((104, 126, 90, 116)): line(d, k, 56, 40 + i * 20, 56 + w, 40 + i * 20, w=4)
    dash(d, k, 48, 124, 192, 124, w=3, f=DEEP, n=11); arrow(d, k, 8, 124, 36, 124, DEEP)
    rect(d, k, 56, 146, 184, 206, BLUE)


def lost(d, k):  # 위: 요청이 가다 사라짐. 아래: 일은 끝났는데 답장이 사라짐
    for y, done in ((62, 0), (178, 1)):
        person(d, k, 30, y - 14); rect(d, k, 186, y - 34, 226, y + 30, BLUE if done else "white")
        for q in (-20, -8): line(d, k, 194, y + q, 218, y + q, w=2)
        if done:
            arrow(d, k, 56, y - 18, 178, y - 18, DEEP); tick(d, k, 206, y + 13)
            line(d, k, 180, y + 14, 128, y + 14, w=3); cross(d, k, 114, y + 14)
        else:
            line(d, k, 56, y - 18, 106, y - 18, w=3); cross(d, k, 120, y - 18)
    line(d, k, 8, 120, 232, 120, w=1, f=GREY)


def three(d, k):  # 글이 든 요청은 통과, 빈 요청과 숫자 자리가 틀린 요청은 막힘
    rect(d, k, 128, 12, 140, 228, "#d8d8d8")
    d.rectangle((126 * k, 26 * k, 142 * k, 74 * k), "white")
    for i in range(3):
        y = 50 + i * 72; rect(d, k, 14, y - 22, 84, y + 22)
        if i == 0: line(d, k, 24, y - 7, 74, y - 7, w=4, f=DEEP); line(d, k, 24, y + 7, 60, y + 7, w=4, f=DEEP); arrow(d, k, 92, y, 176, y, DEEP); tick(d, k, 200, y)
        else:
            if i == 2: line(d, k, 24, y - 7, 74, y - 7, w=4, f=DEEP); d.polygon([(p * k, q * k) for p, q in ((40, y + 14), (49, y - 1), (58, y + 14))], RED, INK)
            line(d, k, 92, y, 112, y, w=3); cross(d, k, 160, y)


def seats(d, k):  # 자리 40개와 41번째 사람
    rect(d, k, 12, 16, 176, 224, "white")
    for i in range(40): dot(d, k, 30 + i % 5 * 32, 32 + i // 5 * 25, 9, BLUE)
    person(d, k, 206, 106, RED)


def first(d, k):  # 5.4초: 한 번에, 스트리밍(0.4초부터)
    X = lambda t: 18 + t * 36
    for y, s in ((78, 0), (164, 1)):
        rect(d, k, X(0), y - 20, X(5.4), y + 20)
        if s:
            rect(d, k, X(.4), y - 20, X(5.4), y + 20, BLUE)
            for i in range(1, 14): line(d, k, X(.4 + i * 5 / 14), y - 20, X(.4 + i * 5 / 14), y + 20, w=1)
        else: rect(d, k, X(5.4) - 6, y - 20, X(5.4) + 4, y + 20, BLUE)
    arrow(d, k, X(.4), 116, X(.4), 140, DEEP); arrow(d, k, X(5.4), 30, X(5.4), 54, DEEP); line(d, k, 14, 206, 226, 206)


def events(d, k):  # 줄 묶음 셋, 사이의 빈 줄
    rect(d, k, 42, 12, 198, 228)
    for i in range(3):
        y = 32 + i * 72
        for j, w in enumerate((60, 118)): line(d, k, 58, y + j * 20, 58 + w, y + j * 20, w=5, f=DEEP if j else INK)
        if i < 2: d.rectangle((52 * k, (y + 34) * k, 188 * k, (y + 56) * k), "#d5e2f3"); arrow(d, k, 10, y + 45, 40, y + 45, DEEP)


def bucket(d, k):  # 요청 여섯 중 넷 통과
    for i in range(6):
        x = 28 + i * 37; dot(d, k, x, 40, 13, BLUE if i < 4 else "white"); (tick if i < 4 else cross)(d, k, x, 74)
    d.polygon([(p * k, q * k) for p, q in ((62, 112), (178, 112), (162, 220), (78, 220))], "white", INK, 3 * k)
    for i in range(4): d.ellipse(((92 + i % 2 * 34 - 13 + 11) * k, (134 + i // 2 * 38) * k, (92 + i % 2 * 34 + 13 + 11) * k, (160 + i // 2 * 38) * k), None, GREY, 2 * k)


def backoff(d, k):  # 1, 2, 4, 8
    for i, v in enumerate((1, 2, 4, 8)):
        y = 34 + i * 48; rect(d, k, 20, y, 20 + v * 24, y + 28, DEEP if v == 8 else BLUE)
    line(d, k, 20, 18, 20, 222)


def boundary(d, k):  # 창 경계 양쪽에 몰린 요청 (한 점 = 5번)
    line(d, k, 8, 170, 232, 170); dash(d, k, 120, 24, 120, 208, f=RED, w=4, n=12)
    for s in (-1, 1):
        for i in range(12): dot(d, k, 120 + s * (13 + i % 3 * 15), 158 - i // 3 * 17, 6.5, BLUE)
        line(d, k, 120 + s * 108, 160, 120 + s * 108, 180)


def six(d, k):  # 워커 둘, 세 묶음
    for r in range(2):
        y = 76 + r * 80; person(d, k, 26, y - 14, BLUE)
        for c in range(3): rect(d, k, 56 + c * 58, y - 24, 110 + c * 58, y + 24, "white" if c else "#d5e2f3")
    for c in range(3): line(d, k, 58 + c * 58, 206, 108 + c * 58, 206, w=4, f=DEEP)


def clump(d, k):  # 같은 12건: 고르게 / 한꺼번에
    for y in (72, 190): line(d, k, 10, y, 230, y)
    for i in range(12): dot(d, k, 20 + i * 18, 60, 7, BLUE); dot(d, k, 24 + i % 3 * 17, 178 - i // 3 * 17, 7, RED)
    line(d, k, 8, 98, 232, 98, w=1, f=GREY)


def slab(d, k, y0, y1, f="white", x0=40, x1=200): rect(d, k, x0, y0, x1, y1, f)


def layers(d, k):  # 120, 800, 2 MB (맨 위 층은 보이게 굵게)
    slab(d, k, 194, 222); slab(d, k, 42, 194); slab(d, k, 30, 42, DEEP); arrow(d, k, 224, 36, 206, 36, DEEP)


def hidden(d, k):  # 기본 120, 압축 300, 푼 것 500, 가림막. 압축 파일은 아래에 그대로
    slab(d, k, 200, 224); slab(d, k, 140, 200); slab(d, k, 40, 140, "#d5e2f3"); slab(d, k, 30, 40, GREY)
    rect(d, k, 88, 150, 152, 190, RED)
    for y in range(154, 188, 8): line(d, k, 116, y, 124, y + 4, w=2)
    cross(d, k, 120, 16, 7); arrow(d, k, 232, 170, 206, 170, RED)


def plusone(d, k):  # 원하는 3(점선 틀), 지금 2, 새로 하나
    for i in range(3):
        x = 12 + i * 76; rect(d, k, x, 40, x + 64, 100)
        if i < 2: rect(d, k, x, 140, x + 64, 200, BLUE)
        else:
            for a in ((x, 140, x + 64, 140), (x + 64, 140, x + 64, 200), (x + 64, 200, x, 200), (x, 200, x, 140)): dash(d, k, *a, w=3, f=DEEP, n=5)
            line(d, k, x + 20, 170, x + 44, 170, w=6, f=DEEP); line(d, k, x + 32, 158, x + 32, 182, w=6, f=DEEP)
    line(d, k, 12, 120, 228, 120, w=1, f=GREY)


def backlog(d, k):  # 3분에 720건까지 쌓이고 12분 걸려 빠짐
    X, Y = lambda m: 20 + m * 13.4, lambda q: 206 - q / 720 * 150
    d.polygon([(a * k, b * k) for a, b in ((X(0), Y(0)), (X(3), Y(720)), (X(15), Y(0)))], BLUE, INK, 3 * k)
    line(d, k, 20, 24, 20, 206, 230, 206); dash(d, k, X(3), Y(720), X(3), 206, f=DEEP, w=3, n=8); dot(d, k, X(3), Y(720), 7, RED)


def avg4(d, k):  # 네 조각(각 10개) -> 평균 넷 -> 전체 평균
    for i in range(4):
        x = 12 + i * 57
        for j in range(10): dot(d, k, x + 8 + j % 5 * 9.5, 34 + j // 5 * 12, 3.6, "white")
        arrow(d, k, x + 27, 60, x + 27, 92, INK); dot(d, k, x + 27, 108, 13, BLUE); line(d, k, x + 27, 123, 120, 174, w=2)
    dot(d, k, 120, 192, 22, DEEP)


def bytes16(d, k):  # 2 + 2 + 12
    for i in range(16):
        c, r = i % 4, i // 4; x, y = 30 + c * 46, 26 + r * 48
        rect(d, k, x, y, x + 42, y + 42, "white" if i < 2 else BLUE if i < 4 else DEEP)


def eighth(d, k):  # 112 GB 한 덩어리와 14 GB 여덟
    rect(d, k, 20, 24, 74, 216, BLUE); arrow(d, k, 84, 120, 110, 120, DEEP)
    for i in range(8): x, y = 124 + i % 2 * 54, 24 + i // 2 * 50; rect(d, k, x, y, x + 46, y + 42); rect(d, k, x, y + 14, x + 46, y + 42, BLUE)


def steps(d, k):  # 1, 2, 4, 8, 16장: 계산(파랑)과 통신(빨강)
    line(d, k, 14, 212, 228, 212)
    for i, n in enumerate((1, 2, 4, 8, 16)):
        x = 20 + i * 42; a, c = 800 / n * .235, 200 * (n - 1) / n * .235
        rect(d, k, x, 212 - a, x + 32, 212, BLUE)
        if c: rect(d, k, x, 212 - a - c, x + 32, 212 - a, RED)


def ruler2(d, k):  # 데이터 2행과 3행
    for x, n in ((22, 2), (134, 3)):
        rect(d, k, x, 40, x + 84, 66, "#d8d8d8")
        for r in range(n): rect(d, k, x, 66 + r * 34, x + 84, 100 + r * 34, RED if r == 2 else BLUE)
        for r in range(n + 1): line(d, k, x + 42, 40 if r == 0 else 66 + (r - 1) * 34, x + 42, 66 + r * 34, w=2)
    for a in (-8, 8): line(d, k, 104, 204 + a, 136, 204 + a, w=4)
    line(d, k, 110, 222, 130, 186, w=4, f=RED)


def copies(d, k):  # 위: 통째로 다시, 아래: 열 조각 중 하나만 다시
    line(d, k, 8, 118, 232, 118, w=1, f=GREY)
    for j, x in enumerate((20, 144)):
        rect(d, k, x, 16, x + 76, 102, "white" if j == 0 else BLUE); line(d, k, x + 12, 58, x + 64, 58, w=5, f=RED if j else INK)
        for i in range(10):
            a, b = x + i % 2 * 39, 132 + i // 2 * 19
            if j == 0: rect(d, k, a, b, a + 37, b + 17)
            elif i == 5: rect(d, k, a, b, a + 37, b + 17, BLUE)
    for y in (58, 178): arrow(d, k, 106, y, 134, y, DEEP)


def share(d, k):  # 0.3, 0.2, 1.8, 0.2초 폭포
    m = 84; x = 15; rect(d, k, 15, 24, 225, 48, "#d8d8d8")
    for i, v in enumerate((.3, .2, 1.8, .2)): rect(d, k, x, 70 + i * 38, x + v * m, 98 + i * 38, DEEP if v > 1 else "white"); x += v * m


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"aiback-{n}")) for n in range(1, 5))
    for i in (0, 1, 3, 21, 22):  # 장 바깥 테두리·칸막이 줄이 따라온 자리
        c[i].paste("white", (0, 0, C, 6) if i < 4 else (0, C - 6, C, C))
    a[23], c[20] = e[14], e[20]
    for t, fs in ((a, {2: rows, 4: blankline, 7: lost, 10: three, 15: seats, 18: first, 20: events}),
                  (b, {2: bucket, 6: backoff, 7: boundary, 10: six, 15: clump, 18: layers, 23: hidden}),
                  (c, {2: plusone, 7: backlog, 10: avg4, 12: bytes16, 13: eighth, 15: steps, 18: ruler2, 23: copies}), (e, {2: share})):
        for i, f in fs.items(): t[i] = draw(f)
    for n, t in (("aiback-1", a), ("aiback-2", b), ("aiback-3", c), ("aiback-4", e[:8])): save(n, t)
