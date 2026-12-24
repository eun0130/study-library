"""데이터 보고서 그림 장: 생성 그림 + 개수·비율·눈금이 뜻인 칸은 직접 그린다."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY
from dataeng_sheets import cross, tick, paper, RED, PALE

FTL = (6, 4, 5, 2, 2, 5, 2, 1, 5, 12, 6, 10)                      # 실습 데이터의 주간 FTL 버그
ERR = (253, 285, 263, 258, 242, 256, 248, 252, 516, 552, 558, 573)  # 주간 FTL 오류


def base(d, k, y=206, x0=14, x1=226): line(d, k, x0, y, x1, y, w=3)


def dashbox(d, k, x0, y0, x1, y1, n=5):
    for a in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)): dash(d, k, *a, w=3, n=n)


def cells_(d, k, n, col, x, y, s, blue=0, gap=3):  # n칸을 col 열로, 앞의 blue 칸은 파랑
    for i in range(n):
        a, b = x + i % col * (s + gap), y + i // col * (s + gap); rect(d, k, a, b, a + s, b + s, BLUE if i < blue else "white")


def ratio26(d, k):  # 3.6 과 9.3
    base(d, k)
    for x, v, f in ((52, 3.6, "white"), (138, 9.3, BLUE)): rect(d, k, x, 206 - v * 18, x + 52, 206, f)
    dash(d, k, 30, 206 - 3.6 * 18, 212, 206 - 3.6 * 18, f=GREY, n=12)


def pyramid(d, k):  # 결론 1, 근거 3, 데이터 6
    for r, n in enumerate((1, 3, 6)):
        w = 32; x = 120 - n * w / 2
        for i in range(n): rect(d, k, x + i * w, 46 + r * 52, x + (i + 1) * w, 98 + r * 52, BLUE if r == 0 else "white", 3)


def growth(d, k):  # 1 -> 3 (왼쪽), 30 -> 45 (오른쪽). 새로 는 것이 파랑
    base(d, k)
    for x, old, new, c in ((16, 1, 0, 1), (44, 1, 2, 1), (92, 30, 0, 3), (164, 30, 15, 3)):
        for i in range(old + new): rect(d, k, x + i % c * 17, 204 - (i // c + 1) * 12, x + i % c * 17 + 15, 204 - i // c * 12, BLUE if i >= old else "white", 1)
    line(d, k, 74, 40, 74, 214, w=1, f=GREY)


def join(d, k):  # 이슈 셋: 위 둘은 한 팀, 아래 하나는 다른 팀
    for i, y in enumerate((36, 98, 176)):
        f = BLUE if i < 2 else "white"; rect(d, k, 16, y, 92, y + 38, f); line(d, k, 28, y + 19, 80, y + 19, w=2)
        arrow(d, k, 96, y + 19, 138, (74, 98, 195)[i])
    for y, f in ((60, BLUE), (169, "white")): d.rounded_rectangle((150 * k, y * k, 226 * k, (y + 52) * k), 10 * k, f, INK, 3 * k)


def leftone(d, k):  # 여섯 명, 다섯 명은 한 묶음, 한 명만 남는다
    for i in range(6): person(d, k, 28 + i * 36 + (8 if i == 5 else 0), 90, BLUE if i == 5 else "white")
    dashbox(d, k, 9, 62, 190, 142, 12); arrow(d, k, 216, 188, 216, 152, DEEP)


def twelve(d, k):  # 시트 12장
    for i in range(12): paper(d, k, 42 + i % 4 * 52, 48 + i // 4 * 72, BLUE if i == 0 else "white", 40, 54)


def onerow(d, k):  # 한 행만 칠한 표, 그 안의 한 칸은 진하게
    for r in range(6):
        for c in range(4): rect(d, k, 20 + c * 50, 30 + r * 30, 70 + c * 50, 60 + r * 30, DEEP if (r, c) == (3, 1) else BLUE if r == 3 else GREY if r == 0 else "white")


def total(d, k):  # 4, 3, 3 과 합계 10
    base(d, k)
    for x, n, f in ((24, 4, "white"), (70, 3, "white"), (116, 3, "white"), (178, 10, BLUE)):
        for i in range(n): rect(d, k, x, 204 - (i + 1) * 17, x + 36, 204 - i * 17, f)
    dash(d, k, 164, 26, 164, 214, f=GREY)


def lead(d, k):  # 1일 등록, 3일 착수, 5일 해결
    X = lambda v: 28 + (v - 1) * 46; line(d, k, 14, 120, 228, 120, w=3)
    for v in range(1, 6): line(d, k, X(v), 112, X(v), 128, w=2)
    rect(d, k, X(1), 58, X(5), 84); rect(d, k, X(3), 156, X(5), 182, BLUE)
    for v, f in ((1, "white"), (3, BLUE), (5, INK)): dot(d, k, X(v), 120, 9, f)


def window(d, k):  # 같은 길이의 창이 사흘 뒤로 밀린다
    line(d, k, 12, 120, 228, 120, w=3)
    for i in range(32): line(d, k, 18 + i * 6.6, 120, 18 + i * 6.6, 132 if i % 7 else 140, w=1)
    rect(d, k, 18, 62, 18 + 28 * 6.6, 92); rect(d, k, 18 + 3 * 6.6, 160, 18 + 31 * 6.6, 190, BLUE)  # 28일 = 4주
    arrow(d, k, 20, 214, 48, 214, DEEP)


def host(d, k):  # HOST 버그 25건의 해결 일수 (점 하나 = 1건)
    base(d, k, 196); seen = {}
    for v in (1, 2, 3, 3, 3, 3, 3, 4, 4, 5, 5, 5, 5, 7, 8, 8, 9, 9, 10, 14, 17, 18, 20, 22, 35):
        seen[v] = seen.get(v, 0) + 1; dot(d, k, 14 + v * 6, 200 - seen[v] * 14, 6, BLUE if v >= 14 else "white")


def firstk(d, k):  # 셋 중 첫 묶음만 파일에 담긴다
    for i in range(3):
        for j in range(4): rect(d, k, 20, 30 + i * 64 + j * 11, 92, 41 + i * 64 + j * 11, BLUE if i == 0 else "white")
    arrow(d, k, 100, 52, 146, 52); rect(d, k, 158, 24, 218, 84, "white", 3)
    for j in range(4): rect(d, k, 164, 32 + j * 11, 212, 43 + j * 11, BLUE)
    for y in (116, 180): cross(d, k, 122, y, 10)


def weekend(d, k):  # 월→목 3일, 금→다음 수 5일. 회색은 주말
    X = lambda i: 12 + i * 21.8
    for y, s, e in ((58, 0, 3), (142, 4, 9)):
        for i in range(10): rect(d, k, X(i), y, X(i) + 19, y + 34, GREY if i in (5, 6) else "white")
        line(d, k, X(s) + 9.5, y + 17, X(e) + 9.5, y + 17, w=5, f=DEEP)
        for i, f in ((s, "white"), (e, DEEP)): dot(d, k, X(i) + 9.5, y + 17, 6, f)


def asks(d, k):  # 수 하나, 시간 흐름, 순위
    for i in range(4): rect(d, k, 20 + i * 15, 50, 30 + i * 15, 92, BLUE)
    line(d, k, 16, 92, 84, 92, w=2)
    line(d, k, 130, 34, 130, 94, 224, 94, w=2); line(d, k, 134, 82, 156, 78, 176, 80, 196, 50, 218, 42, w=4, f=DEEP)
    for i, w in enumerate((150, 88, 64)): rect(d, k, 40, 126 + i * 30, 40 + w, 148 + i * 30, BLUE if i == 0 else "white")
    line(d, k, 40, 120, 40, 216, w=3)


def jump(d, k):  # 주간 FTL 오류 12주와 평소(앞 8주) 선
    base(d, k); s = .29
    for i, v in enumerate(ERR): rect(d, k, 16 + i * 17.5, 206 - v * s, 30 + i * 17.5, 206, BLUE if i > 7 else "white")
    y = 206 - sum(ERR[:8]) / 8 * s; dash(d, k, 12, y, 228, y, f=DEEP, w=3, n=14)


def missing(d, k):  # 이번 주 하루 건수, 토·일은 빠짐. 점선은 지난주 하루 평균
    base(d, k)
    for i, v in enumerate((78, 79, 78, 89, 96)): rect(d, k, 16 + i * 30, 206 - v * 1.6, 40 + i * 30, 206, BLUE)
    for i in (5, 6): dashbox(d, k, 16 + i * 30, 206 - 118, 40 + i * 30, 203)
    y = 206 - 558 / 7 * 1.6; dash(d, k, 10, y, 230, y, f=DEEP, w=3, n=14)


def tab(d, k, x, y, c, r, f, s=13):
    for i in range(c * r): rect(d, k, x + i % c * s, y + i // c * s, x + i % c * s + s, y + i // c * s + s, f)


def three(d, k):  # 표 셋이 한 표로
    F = ("white", BLUE, GREY)
    for i, f in enumerate(F): tab(d, k, 18, 22 + i * 72, 3, 4, f); arrow(d, k, 66, 48 + i * 72, 112, 100 + i * 20)
    for i, f in enumerate(F): tab(d, k, 122 + i * 34, 82, 2, 6, f, 17)


def zero(d, k):  # 여섯 칸: 2, 1, 3, 2, 0, 0
    for i, n in enumerate((2, 1, 0, 3, 2, 0)):
        x, y = 18 + i % 3 * 70, 48 + i // 3 * 76
        if n: rect(d, k, x, y, x + 62, y + 66, "white", 3)
        else: dashbox(d, k, x, y, x + 62, y + 66)
        for j in range(n): dot(d, k, x + 31 + (j - (n - 1) / 2) * 18, y + 33, 7, BLUE)


def november(d, k):  # 2026년 11월: 1일은 일요일, 30일은 월요일. 가운데 네 주만 흰색
    for i in range(30):
        c = i + 6; x, y = 16 + c % 7 * 30, 26 + c // 7 * 32; rect(d, k, x, y, x + 27, y + 28, BLUE if i in (0, 29) else "white")


def mean8(d, k):  # 2, 3, 3, 4, 28. 점선 평균 8, 파랑이 가운데 값
    base(d, k); s = 6.4
    for i, v in enumerate((2, 3, 3, 4, 28)): rect(d, k, 22 + i * 42, 206 - v * s, 52 + i * 42, 206, BLUE if i == 2 else "white")
    dash(d, k, 12, 206 - 8 * s, 228, 206 - 8 * s, f=DEEP, w=3, n=14)


def slow1(d, k):  # 빠른 순서로 세운 10건, 마지막 하나
    base(d, k)
    for i, v in enumerate((14, 20, 26, 32, 40, 48, 58, 70, 86, 168)): rect(d, k, 16 + i * 21, 206 - v, 33 + i * 21, 206, BLUE if i == 9 else "white")
    dash(d, k, 203, 24, 203, 216, f=DEEP, w=3, n=11)


def control(d, k):  # FTL 주간 버그와 평소 평균 3.375, 상한 8.92
    Y = lambda v: 204 - v * 13.6; X = lambda i: 20 + i * 18.2
    base(d, k, 206); line(d, k, 12, Y(3.375), 228, Y(3.375), w=1, f=GREY); dash(d, k, 12, Y(8.92), 228, Y(8.92), f=RED, w=3, n=14)
    line(d, k, *[a for i, v in enumerate(FTL) for a in (X(i), Y(v))], w=2)
    for i, v in enumerate(FTL): dot(d, k, X(i), Y(v), 7 if v > 8.92 else 5, DEEP if v > 8.92 else "white")


def overlap2(d, k):  # 3% (0.6~5.4), 5% (2.0~8.0)
    X = lambda v: 22 + v * 23; line(d, k, 14, 196, 228, 196, w=3)
    for i in range(9): line(d, k, X(i), 190, X(i), 202, w=2)
    d.rectangle((X(2.0) * k, 44 * k, X(5.4) * k, 188 * k), PALE)
    for y, a, m, b, f in ((78, .6, 3, 5.4, "white"), (142, 2.0, 5, 8.0, BLUE)):
        line(d, k, X(a), y, X(b), y, w=4)
        for v in (a, b): line(d, k, X(v), y - 12, X(v), y + 12, w=4)
        dot(d, k, X(m), y, 10, f)


def flow(d, k):  # 10 + 5 - 4 = 11
    cells_(d, k, 10, 5, 12, 40, 17); cells_(d, k, 5, 5, 136, 50, 17, 5); arrow(d, k, 132, 58, 119, 58)
    for i in range(4): x = 136 + i * 20; rect(d, k, x, 100, x + 17, 117, GREY); cross(d, k, x + 8.5, 108.5, 7, 3)
    line(d, k, 12, 134, 228, 134, w=3); cells_(d, k, 11, 6, 58, 156, 18)


def reopen(d, k): cells_(d, k, 25, 5, 38, 38, 30, 8)  # 25건 중 8건


def dora(d, k):  # 셋과 둘
    for i in range(3): d.rounded_rectangle(((18 + i * 72) * k, 46 * k, (78 + i * 72) * k, 104 * k), 8 * k, BLUE, INK, 3 * k); arrow(d, k, 30 + i * 72, 75, 60 + i * 72, 75)
    for i in range(2):
        x = 54 + i * 72; d.rounded_rectangle((x * k, 134 * k, (x + 60) * k, 192 * k), 8 * k, "white", INK, 3 * k)
        line(d, k, x + 10, 163, x + 20, 151, x + 30, 175, x + 40, 151, x + 50, 163, w=3)


def halved(d, k):  # 8/25 와 8/50
    cells_(d, k, 25, 5, 10, 124, 14, 8, 2); cells_(d, k, 50, 5, 146, 44, 14, 8, 2); arrow(d, k, 100, 164, 136, 164)


def sixten(d, k):  # 10곳 중 6곳
    for i in range(10):
        x, y = 34 + i % 5 * 43, 88 + i // 5 * 66; dot(d, k, x, y, 17, BLUE if i < 6 else "white"); (tick if i < 6 else cross)(d, k, x, y, 8)


def burn(d, k):  # 잔량 19: 주 5건, 2.5건 감소, 3건 증가
    X = lambda w: 26 + w * 24; Y = lambda v: 200 - v * 4.4
    line(d, k, 26, 16, 26, 200, 230, 200, w=3)
    line(d, k, X(0), Y(19), X(3.8), Y(0), w=4, f=DEEP); line(d, k, X(0), Y(19), X(7.6), Y(0), w=3); line(d, k, X(0), Y(19), X(7), Y(40), w=4, f=RED)
    dot(d, k, X(0), Y(19), 7, "white")


def eighty(d, k):  # 열 명 중 여덟은 위험 1위로, 둘은 흩어진 곳으로
    for i in range(10): person(d, k, 26 + i % 5 * 24 if i < 8 else 170 + (i - 8) * 40, (40 + i // 5 * 62) if i < 8 else 46, BLUE if i < 8 else "white")
    arrow(d, k, 72, 146, 72, 172); rect(d, k, 40, 180, 104, 218, BLUE, 3)
    for i, x in enumerate((152, 184, 216)): rect(d, k, x - 12, 186, x + 12, 210)
    arrow(d, k, 170, 92, 156, 176); arrow(d, k, 210, 92, 214, 176)


def threeten(d, k):  # 열 번 중 세 번
    for i in range(10): dot(d, k, 34 + i % 5 * 43, 88 + i // 5 * 66, 17, BLUE if i < 3 else "white")


def lucky(d, k):  # 모듈 20개, 문제 8개(파랑), 아무렇게나 짚은 10개(굵은 테) 중 4개 적중
    bad = {0, 3, 6, 9, 11, 14, 17, 18}; pick = {0, 1, 6, 7, 8, 11, 12, 15, 17, 19}
    assert len(bad & pick) == 4 and len(pick) == 10
    for i in range(20):
        x, y = 16 + i % 5 * 43, 30 + i // 5 * 48; rect(d, k, x, y, x + 34, y + 36, BLUE if i in bad else "white")
        if i in pick: d.rectangle(((x - 4) * k, (y - 4) * k, (x + 38) * k, (y + 40) * k), None, DEEP, 5 * k)


def cutaxis(d, k):  # 50, 55: 0부터 / 45부터
    for x0, lo, s in ((14, 0, 2.9), (132, 45, 15.9)):
        line(d, k, x0, 30, x0, 200, x0 + 96, 200, w=3)
        for i, v in enumerate((50, 55)): rect(d, k, x0 + 12 + i * 42, 200 - (v - lo) * s, x0 + 42 + i * 42, 200, BLUE if i else "white")
    line(d, k, 124, 186, 140, 180, w=3, f=RED); line(d, k, 124, 194, 140, 188, w=3, f=RED)


def pair(d, k):  # 위 선, 아래 막대
    line(d, k, 30, 18, 30, 104, 216, 104, w=3); line(d, k, 40, 90, 76, 78, 112, 82, 150, 52, 204, 30, w=4, f=DEEP)
    line(d, k, 30, 122, 30, 216, w=3)
    for i, w in enumerate((160, 100, 60)): rect(d, k, 30, 128 + i * 30, 30 + w, 150 + i * 30, BLUE if i == 0 else "white")


def onehot(d, k):  # 한 선만 색 (파란 선은 FTL 의 마지막 8주, 회색은 모양만)
    X = lambda i: 26 + i * 27; Y = lambda v: 200 - v * 13.6; line(d, k, 20, 20, 20, 204, 226, 204, w=3)
    for s in ((1, 3, 4, 2, 5, 3, 2, 2), (3, 2, 2, 3, 0, 2, 4, 2), (1, 1, 1, 2, 1, 3, 0, 3)): line(d, k, *[a for i, v in enumerate(s) for a in (X(i), Y(v))], w=3, f=GREY)
    line(d, k, *[a for i, v in enumerate(FTL[4:]) for a in (X(i), Y(v))], w=6, f=DEEP)


def dual(d, k):  # 같은 막대, 같은 오류 값. 오른쪽 축만 600 / 2000
    for x0, top in ((12, 600), (130, 2000)):
        line(d, k, x0, 44, x0, 200, x0 + 98, 200, x0 + 98, 44, w=3)
        for i, v in enumerate(FTL[6:]): rect(d, k, x0 + 6 + i * 15, 200 - v * 11, x0 + 17 + i * 15, 200)
        line(d, k, *[a for i, v in enumerate(ERR[6:]) for a in (x0 + 11 + i * 15, 200 - v / top * 156)], w=5, f=DEEP)


def bug(d, k, x, y, r, f):
    for t in (-.5, 0, .5):
        for s in (-1, 1): line(d, k, x, y + t * r, x + s * r * .95, y + t * r * 1.5, w=2)
    d.ellipse(((x - r * .6) * k, (y - r * .75) * k, (x + r * .6) * k, (y + r * .85) * k), f, INK, 3 * k); line(d, k, x, y - r * .7, x, y + r * .8, w=2)
    d.ellipse(((x - r * .32) * k, (y - r) * k, (x + r * .32) * k, (y - r * .5) * k), INK)


def bugs4(d, k):  # 한 변 2배 = 작은 칸 넷
    rect(d, k, 14, 136, 78, 200); bug(d, k, 46, 168, 26, BLUE)
    rect(d, k, 98, 72, 226, 200, "white", 3); dash(d, k, 162, 72, 162, 200, f=GREY); dash(d, k, 98, 136, 226, 136, f=GREY); bug(d, k, 162, 136, 52, BLUE)


def onepage(d, k):  # 결론 1, 근거 3, 리스크 1, 요청 1
    rect(d, k, 38, 12, 202, 228, "white", 3); rect(d, k, 50, 24, 190, 62, BLUE)
    for i in range(3): rect(d, k, 50 + i * 48, 74, 94 + i * 48, 134); line(d, k, 58 + i * 48, 94, 86 + i * 48, 94, w=2); line(d, k, 58 + i * 48, 110, 80 + i * 48, 110, w=2)
    dashbox(d, k, 50, 146, 190, 176, 9); rect(d, k, 50, 188, 190, 216, DEEP)


def stillhigh(d, k):  # 19, 13.5, 8 과 기준 5
    base(d, k); s = 9
    for i, v in enumerate((19, 13.5, 8)): rect(d, k, 26 + i * 68, 206 - v * s, 74 + i * 68, 206, BLUE if i == 2 else "white")
    dash(d, k, 12, 206 - 5 * s, 228, 206 - 5 * s, f=RED, w=4, n=14)


def twoways(d, k):  # 위: 150 중 131 닫힘(회색), 19 남음 / 아래: 8 + 11
    for i in range(150): x, y = 15 + i % 25 * 8.5, 24 + i // 25 * 12; rect(d, k, x, y, x + 7, y + 9, BLUE if i >= 131 else GREY, 1)
    line(d, k, 14, 110, 226, 110, w=1, f=GREY)
    cells_(d, k, 8, 4, 22, 140, 16, 8); cells_(d, k, 11, 4, 134, 130, 16, 11)
    line(d, k, 104, 158, 122, 158, w=3); line(d, k, 113, 149, 113, 167, w=3)


def chance(d, k):  # 3주의 여덟 가지. 두 번 이상 는 넷에 테두리
    P = [(a, b, c) for a in (1, 0) for b in (1, 0) for c in (1, 0)]
    for i, p in enumerate(sorted(P, key=lambda q: -sum(q))):
        x, y = 16 + i // 4 * 112, 18 + i % 4 * 53; hot = sum(p) >= 2
        rect(d, k, x, y, x + 98, y + 44, PALE if hot else "white", 4 if hot else 1)
        for j, u in enumerate(p): X = x + 19 + j * 30; arrow(d, k, X, y + (34 if u else 10), X, y + (14 if u else 30), DEEP if u else "#8a8a8a")


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"report-{n}")) for n in range(1, 5))
    for i, f in ((2, ratio26), (3, pyramid), (7, growth), (10, join), (15, leftone), (18, twelve), (19, onerow), (23, total)): a[i] = draw(f)
    for i, f in ((2, lead), (4, window), (5, host), (6, firstk), (7, weekend), (11, asks), (12, jump), (15, missing), (16, three), (18, zero), (23, november)): b[i] = draw(f)
    for i, f in ((2, mean8), (3, slow1), (4, control), (5, overlap2), (10, flow), (11, reopen), (12, dora), (15, halved), (18, sixten), (20, burn), (21, eighty), (22, threeten), (23, lucky)): c[i] = draw(f)
    for i, f in ((2, cutaxis), (3, pair), (4, onehot), (5, dual), (7, bugs4), (11, onepage), (15, stillhigh), (18, twoways), (23, chance)): e[i] = draw(f)
    for n, t in (("report-1", a), ("report-2", b), ("report-3", c), ("report-4", e)): save(n, t)
