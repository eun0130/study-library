"""Splunk 그림 장: 생성 그림 + 개수·비율·순서가 뜻인 칸은 직접 그린다. 결과는 페이지 옆 splunk/img 에 둔다."""
import pathlib
import sheets
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY, RED
from dataeng_sheets import cross, tick, paper

sheets.OUT = pathlib.Path(__file__).parents[3] / "splunk" / "img"  # save() 가 이 자리를 쓴다
PALE, PINK = "#e6eef9", "#f3d3ce"


def hole(d, k, x0, y0, x1, y1, n=5, f=INK):  # 점선 네모
    for a in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)): dash(d, k, *a, w=2, n=n, f=f)


def eleven(d, k):  # 가게 셋의 실패 4, 2, 5 -> 한 목록 11줄
    for r, n in enumerate((4, 2, 5)):
        y = 40 + r * 74; d.polygon([(a * k, b * k) for a, b in ((8, y - 4), (26, y - 20), (44, y - 4))], BLUE, INK); rect(d, k, 12, y - 4, 40, y + 18)
        for i in range(n): paper(d, k, 58 + i * 15, y + 7, "white", 12, 22)
    arrow(d, k, 136, 120, 156, 120); rect(d, k, 166, 22, 228, 220, PALE)
    for i in range(11): line(d, k, 176, 36 + i * 17, 218, 36 + i * 17, w=3)


def pooled(d, k):  # 218, 272, 234, 224 는 기준 300 아래, 합친 948 은 위
    u = .2; v = (218, 272, 234, 224); y = 214
    line(d, k, 10, y, 230, y, w=3)
    for i, n in enumerate(v): rect(d, k, 16 + i * 32, y - n * u, 40 + i * 32, y, "white")
    for n in v: rect(d, k, 172, y - n * u, 212, y, BLUE); y -= n * u
    dash(d, k, 8, 214 - 300 * u, 232, 214 - 300 * u, w=4, f=RED, n=13)


def partial(d, k):  # 어제 하루 24칸이 다 참, 오늘은 24칸 중 15칸
    for x, n in ((44, 24), (140, 15)):
        for i in range(24): rect(d, k, x + i % 4 * 14, 196 - i // 4 * 28, x + 14 + i % 4 * 14, 224 - i // 4 * 28, BLUE if i < n else "white", 1)


def shelves(d, k):  # 10, 6, 4 상자 -> 날짜별 선반
    f = (BLUE, "white", DEEP)
    for r, n in enumerate((10, 6, 4)):
        for i in range(n): rect(d, k, 10 + i % 5 * 18, 34 + r * 62 + i // 5 * 18, 26 + i % 5 * 18, 50 + r * 62 + i // 5 * 18, f[r])
    arrow(d, k, 108, 120, 130, 120)
    for s, row in enumerate(((0, 0, 0, 1, 1, 2), (0, 0, 0, 0, 1, 1, 2), (0, 0, 0, 1, 1, 2, 2))):  # 6 + 7 + 7 = 20
        y = 84 + s * 62; line(d, k, 142, y, 232, y, w=4)
        for i, c in enumerate(row): rect(d, k, 146 + i % 5 * 17, y - 17 - i // 5 * 17, 161 + i % 5 * 17, y - 2 - i // 5 * 17, f[c])
    for x in (142, 232): line(d, k, x, 40, x, 214, w=3)


def midnight(d, k):  # 어제와 오늘 버킷에 걸친 24시간
    for i in range(4):
        x = 12 + i * 56; on = i > 1; rect(d, k, x, 96, x + 48, 156, BLUE if on else "white", 3); line(d, k, x, 110, x + 48, 110, w=2)
    line(d, k, 158, 72, 158, 60, 214, 60, 214, 72, w=4, f=DEEP); dash(d, k, 176, 34, 176, 200, w=3, f=RED, n=9)


def fields5(d, k):  # 다섯 줄 중 두 줄에만 연체 칸
    for i in range(5):
        y = 20 + i * 42; rect(d, k, 16, y, 224, y + 32); line(d, k, 28, y + 16, 146, y + 16, w=3)
        if i in (1, 3): rect(d, k, 164, y + 5, 214, y + 27, BLUE)


def below(d, k):  # 17.9% 와 49.9%, 20% 선
    for x, w, p, f in ((20, 118, .179, "white"), (166, 50, .499, BLUE)):  # 왼쪽은 전체 로그라 넓다
        rect(d, k, x, 30, x + w, 210); rect(d, k, x, 210 - 180 * p, x + w, 210, BLUE)
    dash(d, k, 8, 174, 232, 174, w=4, f=RED, n=13); cross(d, k, 79, 90, 11); tick(d, k, 191, 70, 11)


def receipts(d, k):  # 카페 4(뺌), 편의점 5, 이름 없는 1
    for i in range(10):
        x, y = 34 + i % 5 * 43, 78 + i // 5 * 84; paper(d, k, x, y, "white" if i < 4 else BLUE if i < 9 else PALE, 32, 48)
        if i < 4: cross(d, k, x, y, 13)
    hole(d, k, 14 + 4 * 43 + 1, 134, 32 + 4 * 43 + 23, 190, f=DEEP)


def labelled(d, k):  # 필드 있는 상자 셋 중 값이 다른 둘만 남고, 필드 없는 상자는 빠진다
    for i, (lab, keep) in enumerate(((GREY, 0), (BLUE, 1), (BLUE, 1), (None, 0))):
        x = 12 + i * 56; rect(d, k, x, 84, x + 46, 136, "white", 3)
        if lab: rect(d, k, x + 9, 98, x + 37, 118, lab)
        (tick if keep else cross)(d, k, x + 23, 172, 11)


def regroup(d, k):  # A (B C) 와 (A B) C
    for y, (a, b) in ((74, (1, 2)), (170, (0, 1))):
        xs = (54, 120, 186); d.rounded_rectangle(((xs[a] - 28) * k, (y - 32) * k, (xs[b] + 28) * k, (y + 32) * k), 26 * k, PALE, DEEP, 4 * k)
        for i, x in enumerate(xs): dot(d, k, x, y, 17, (BLUE, "white", GREY)[i])


def hours(d, k):  # 1, 2, 2, 3, 4, 12 와 평균 4, 중앙값 2.5
    line(d, k, 14, 214, 226, 214, w=3)
    for i, v in enumerate((1, 2, 2, 3, 4, 12)): rect(d, k, 20 + i * 34, 214 - v * 15.5, 46 + i * 34, 214, BLUE if v == 12 else "white")
    dash(d, k, 12, 214 - 62, 228, 214 - 62, w=4, f=RED, n=13)


def mini(d, k, x, y, rows, cols, f=lambda r, c: "white", w=22, h=16):
    for r in range(rows):
        for c in range(cols): rect(d, k, x + c * w, y + r * h, x + (c + 1) * w, y + (r + 1) * h, f(r, c))


def statseval(d, k):  # 위: 6줄 -> 2줄. 아래: 4줄 그대로, 열 하나 더
    mini(d, k, 20, 14, 6, 3); arrow(d, k, 100, 62, 132, 62); mini(d, k, 146, 46, 2, 3, lambda r, c: BLUE)
    line(d, k, 14, 124, 226, 124, w=1, f=GREY)
    mini(d, k, 20, 146, 4, 3); arrow(d, k, 100, 178, 132, 178); mini(d, k, 146, 146, 4, 4, lambda r, c: BLUE if c == 3 else "white", w=20)


def twoof15(d, k):
    for i in range(15): x, y = 36 + i % 5 * 42, 66 + i // 5 * 54; dot(d, k, x, y, 15, RED if i in (6, 13) else "white")


def twice(d, k):  # 월: 가 나 다, 화: 나 다 라 -> 넷
    f = (BLUE, DEEP, GREY, "white")
    for y, w in ((36, (0, 1, 2)), (96, (1, 2, 3))):
        for c in w: person(d, k, 48 + c * 48, y, f[c])
        rect(d, k, 12, y - 8, 28, y + 14, PALE)
    arrow(d, k, 120, 146, 120, 166)
    for c in range(4): person(d, k, 48 + c * 48, 188, f[c])


def nomatch(d, k):  # 코드 다섯 중 하나만 짝이 없어 빈칸
    for i in range(5):
        y = 18 + i * 42; bad = i == 3; rect(d, k, 20, y, 74, y + 32, "white" if not bad else PINK)
        (dash if bad else line)(d, k, 78, y + 16, 122, y + 16)
        if bad: hole(d, k, 126, y, 218, y + 32, 7)
        else: rect(d, k, 126, y, 218, y + 32, BLUE); line(d, k, 140, y + 16, 200, y + 16, w=3)


def lost15(d, k):  # 15 중 11 이 빠진다 (73%)
    for i in range(15):
        x, y = 36 + i % 5 * 42, 66 + i // 5 * 54
        if i < 4: dot(d, k, x, y, 15, BLUE)
        else: [d.arc(((x - 15) * k, (y - 15) * k, (x + 15) * k, (y + 15) * k), a, a + 18, INK, 2 * k) for a in range(0, 360, 36)]


def mail(d, k, x, y, on):
    if on: rect(d, k, x - 20, y - 13, x + 20, y + 13, BLUE); line(d, k, x - 20, y - 13, x, y + 3, x + 20, y - 13, w=2)
    else: hole(d, k, x - 20, y - 13, x + 20, y + 13, 4)


def throttle(d, k):  # 세 번 넘었지만 편지는 하나
    line(d, k, 14, 214, 228, 214, w=3); xs = (56, 122, 188)
    p = [14, 196]
    for x in xs: p += [x - 22, 192, x, 100, x + 22, 192]
    line(d, k, *p, 228, 196, w=3, f=DEEP); dash(d, k, 10, 146, 230, 146, w=4, f=RED, n=13)
    for i, x in enumerate(xs): mail(d, k, x, 54, i == 0)


def letters4(d, k):  # 한 장으로 이어진 편지 넷, 자르는 곳 셋
    rect(d, k, 84, 12, 156, 228)
    for i in range(4):
        for j in range(3): line(d, k, 96, 24 + i * 54 + j * 12, 144 - (j == 2) * 20, 24 + i * 54 + j * 12, w=2)
        if i:
            y = 12 + i * 54; dash(d, k, 66, y, 176, y, w=3, f=RED, n=9)
            dot(d, k, 190, y - 7, 6, "white"); dot(d, k, 190, y + 7, 6, "white"); line(d, k, 185, y - 4, 168, y + 6, w=3); line(d, k, 185, y + 4, 168, y - 6, w=3)


def linesbytes(d, k):  # 줄 수 36 36.5 27.5, 용량 65.4 23.6 10.9
    for x, v in ((34, (36, 36.5, 27.5)), (142, (65.5, 23.6, 10.9))):
        y = 220
        for n, f in zip(v, (BLUE, "white", GREY)): rect(d, k, x, y - n * 2, x + 64, y, f); y -= n * 2
    line(d, k, 98, 148, 142, 89, w=2)


def brothers(d, k):  # stats, eventstats, streamstats
    mini(d, k, 14, 20, 1, 2, lambda r, c: BLUE, 24, 40)
    mini(d, k, 88, 20, 5, 3, lambda r, c: BLUE if c == 2 else "white", 20, 40)
    mini(d, k, 170, 20, 5, 1, w=16, h=40)
    for r in range(5): rect(d, k, 186, 20 + r * 40, 186 + 8 * (r + 1), 60 + r * 40, BLUE)
    hole(d, k, 14, 60, 62, 220, 7, GREY)


def fivecut(d, k):  # 8칸 중 5칸만 붙고 3칸은 빈칸
    for i in range(8):
        y = 14 + i * 26 + (8 if i > 4 else 0); rect(d, k, 24, y, 100, y + 22); line(d, k, 36, y + 11, 88, y + 11, w=2)
        if i < 5: rect(d, k, 104, y, 210, y + 22, BLUE)
        else: hole(d, k, 104, y, 210, y + 22, 7)
    dash(d, k, 10, 147, 230, 147, w=4, f=RED, n=13)


def copies(d, k):  # 휴대폰, 노트북에는 앨범, USB 에는 압축 파일
    d.rounded_rectangle((18 * k, 66 * k, 72 * k, 166 * k), 8 * k, "white", INK, 3 * k); rect(d, k, 26, 80, 64, 150, BLUE)
    rect(d, k, 90, 76, 172, 140, "white", 3); rect(d, k, 98, 84, 164, 132, BLUE); line(d, k, 82, 150, 180, 150, w=6)
    for x0, x1, y0, y1 in ((26, 64, 80, 150), (98, 164, 84, 132)):
        dot(d, k, x0 + 12, y0 + 14, 5, "white"); line(d, k, x0 + 4, y1 - 6, (x0 + x1) / 2, y0 + 26, x1 - 4, y1 - 6, w=2)
    rect(d, k, 196, 70, 218, 84); rect(d, k, 190, 84, 224, 160, GREY, 3)
    for y in range(92, 154, 10): line(d, k, 203, y, 211, y + 4, w=2)
    tick(d, k, 45, 196, 11); tick(d, k, 131, 196, 11)


def fivedoors(d, k):  # 카드 하나가 다섯 동에서 실패
    rect(d, k, 92, 196, 148, 228, BLUE); line(d, k, 100, 206, 140, 206, w=4)
    for i in range(5):
        x = 26 + i * 47; line(d, k, 120, 196, x, 128, w=2); rect(d, k, x - 17, 30, x + 17, 116, "white", 3)
        for j in range(4): rect(d, k, x - 9 + j % 2 * 11, 42 + j // 2 * 20, x - 2 + j % 2 * 11, 52 + j // 2 * 20, PALE, 1)
        rect(d, k, x - 6, 94, x + 6, 116); cross(d, k, x, 136, 7)


def risk(d, k):  # 쌓인 점수가 선을 넘은 것은 하나
    line(d, k, 14, 214, 226, 214, w=3)
    for i, n in enumerate((2, 4, 3, 8)):
        for j in range(n): rect(d, k, 22 + i * 52, 194 - j * 20, 58 + i * 52, 212 - j * 20, DEEP if i == 3 else "white")
    dash(d, k, 10, 104, 230, 104, w=4, f=RED, n=13)


def tradeoff(d, k):  # 낮은 기준: 정상 셋이 걸림. 높은 기준: 공격 하나를 놓침
    pts = ((22, 150, 0), (38, 176, 0), (52, 120, 0), (68, 160, 0), (84, 112, 0), (34, 66, 1), (74, 96, 1), (56, 48, 1))
    for x0, y in ((8, 136), (128, 82)):
        rect(d, k, x0, 26, x0 + 104, 206)
        for x, py, bad in pts: dot(d, k, x0 + x, py + (4 if not bad else 0), 8, RED if bad else "white")
        line(d, k, x0, y, x0 + 104, y, w=4, f=DEEP)
    arrow(d, k, 120, 146, 120, 78, DEEP)


def slopes(d, k):  # 시간당 4번과 2번, 기준 20 (가로 12시간)
    line(d, k, 26, 20, 26, 212, 228, 212, w=3); X = lambda h: 26 + h * 16; Y = lambda n: 212 - n * 3.6
    line(d, k, X(0), Y(0), X(12), Y(48), w=5, f=RED); line(d, k, X(0), Y(0), X(12), Y(24), w=5, f=DEEP); dash(d, k, 26, Y(20), 228, Y(20), w=4, n=12)
    dot(d, k, X(5), Y(20), 7, RED); dot(d, k, X(10), Y(20), 7, BLUE)


if __name__ == "__main__":
    s = [list(cut(f"splunk-{n}")) for n in range(1, 5)]
    for t, fs in zip(s, (((2, eleven), (7, pooled), (15, partial), (18, shelves), (23, midnight)),
                         ((2, fields5), (7, below), (10, receipts), (12, labelled), (15, regroup), (18, hours), (19, statseval), (21, twoof15), (23, twice)),
                         ((5, nomatch), (7, lost15), (10, throttle), (18, letters4), (23, linesbytes)),
                         ((5, brothers), (7, fivecut), (10, copies), (18, fivedoors), (20, risk), (21, tradeoff), (23, slopes)))):
        for i, f in fs: t[i] = draw(f)
    for n, t in enumerate(s, 1): save(f"splunk-{n}", t)
