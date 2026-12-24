"""결함 예측 그림 장: 생성 그림 + 개수·비율·순서가 뜻인 칸은 직접 그린다."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY
from dataeng_sheets import cross, tick, paper, RED


def ring(d, k, x, y, r, f=DEEP, w=3): d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), None, f, w * k)


def picks(d, k):  # 20개씩: 무작위는 결함 3, 점수 순은 9
    line(d, k, 120, 26, 120, 214, w=1, f=GREY)
    for x0, n in ((14, (2, 9, 15)), (132, range(9))):
        for i in range(20): rect(d, k, x0 + i % 4 * 25, 24 + i // 4 * 39, x0 + i % 4 * 25 + 18, 24 + i // 4 * 39 + 28, BLUE if i in n else "white")


def churn(d, k):  # 바뀐 양(파랑)은 같고 파일 크기만 다르다
    for x0, y0, x1 in ((24, 132, 84), (116, 26, 220)):
        rect(d, k, x0, y0, x1, 206, w=3); rect(d, k, x0 + 8, 158, x0 + 52, 198, BLUE)
        for y in range(y0 + 12, 150, 16): line(d, k, x0 + 10, y, x1 - 10, y, w=1)


def ten(d, k):  # 10개 중 3개를 짚고(동그라미) 1개만 진짜. 놓친 결함 1개
    for i in range(10):
        x, y = 32 + i % 5 * 44, 78 + i // 5 * 84
        paper(d, k, x, y, BLUE if i in (1, 8) else "white", 28, 38)
        if i in (1, 3, 5): ring(d, k, x, y, 27, w=4)


def strat(d, k):  # 결함 비율 15%를 똑같이: 40개 중 6 -> 20개 중 3씩
    for i in range(40): dot(d, k, 34 + i % 10 * 19, 24 + i // 10 * 18, 7, BLUE if i in (3, 11, 18, 24, 32, 37) else "white")
    arrow(d, k, 96, 96, 66, 122); arrow(d, k, 144, 96, 174, 122)
    for x0, b in ((18, (2, 9, 16)), (134, (5, 8, 14))):
        rect(d, k, x0 - 6, 132, x0 + 94, 218)
        for i in range(20): dot(d, k, x0 + 8 + i % 5 * 18, 144 + i // 5 * 20, 7, BLUE if i in b else "white")


def half(d, k):  # 0~1 눈금, 0.5 이상만 파랑
    line(d, k, 16, 150, 224, 150); [line(d, k, x, 142, x, 158) for x in (16, 224)]
    for v in (.05, .16, .27, .38, .55, .68, .87): dot(d, k, 16 + 208 * v, 126, 10, BLUE if v >= .5 else "white")
    dash(d, k, 106, 52, 106, 196, w=5, f=DEEP, n=9)
    arrow(d, k, 112, 70, 170, 70, f=DEEP)


def found(d, k):  # 결함 90개 중 10개
    for i in range(90): dot(d, k, 30 + i % 10 * 20, 40 + i // 10 * 20, 7, BLUE if i < 10 else "white")


def five(d, k):  # .451 .031 .073 .139 .229 -> .923
    for i, v in enumerate((.451, .031, .073, .139, .229)):
        x = 10 + i * 45; rect(d, k, x, 82 - 62 * v, x + 38, 82, BLUE, 1); line(d, k, x, 20, x, 82, x + 38, 82, x + 38, 20)
    arrow(d, k, 120, 96, 120, 122)
    rect(d, k, 78, 222 - 88 * .923, 162, 222, BLUE, 1); line(d, k, 78, 134, 78, 222, 162, 222, 162, 134)


def eight(d, k):  # 8개를 찍어 4개 맞고, 결함 6개는 놓침
    rect(d, k, 16, 24, 138, 214, "white", 4)
    for i in range(8): dot(d, k, 50 + i % 2 * 54, 50 + i // 2 * 46, 15, BLUE if i % 2 == 0 else "white")
    for i in range(6): dot(d, k, 172 + i % 2 * 40, 72 + i // 2 * 46, 15, BLUE)


def effort(d, k):  # .278 -> .456 (눈금 전체 = 1)
    for x, v, f in ((40, .278, "white"), (144, .456, BLUE)):
        rect(d, k, x, 24, x + 56, 214); rect(d, k, x, 214 - 190 * v, x + 56, 214, f if f == BLUE else "#d9d9d9")
    arrow(d, k, 104, 150, 132, 150)


def jit(d, k):  # 노력 5칸 중 1칸, 벌레 20 중 7
    for i in range(5): rect(d, k, 20 + i * 40, 30, 60 + i * 40, 70, DEEP if i == 0 else "white")
    arrow(d, k, 120, 78, 120, 96)
    for i in range(20): dot(d, k, 40 + i % 5 * 40, 118 + i // 5 * 30, 10, BLUE if i < 7 else "white")


def batches(d, k):  # 30개씩 볼 때 찾은 결함 16 13 13 6 4 3, 본전 3.3
    line(d, k, 12, 212, 230, 212)
    for i, v in enumerate((16, 13, 13, 6, 4, 3)): rect(d, k, 20 + i * 35, 212 - v * 11.5, 46 + i * 35, 212, BLUE if v > 3.4 else "white")
    dash(d, k, 12, 212 - 3.33 * 11.5, 230, 212 - 3.33 * 11.5, w=3, f=RED, n=14)


def smote(d, k):  # 결함 두 점(파랑) 사이 선 위에 빈 새 점 셋
    dash(d, k, 50, 180, 190, 60, n=12)
    for t in (.3, .52, .74): dot(d, k, 50 + 140 * t, 180 - 120 * t, 10, "white")
    dot(d, k, 50, 180, 15, BLUE); dot(d, k, 190, 60, 15, BLUE)


def shrink(d, k):  # 72% -> 31%
    for x, v in ((36, .72), (148, .31)):
        rect(d, k, x, 24, x + 56, 214); rect(d, k, x, 214 - 190 * v, x + 56, 214, BLUE)
    arrow(d, k, 102, 120, 136, 120)


def laps(d, k):  # 한 선수가 다섯 번 뛴 거리와 평균 선
    v = (140, 168, 124, 156, 137)
    for i, n in enumerate(v):
        y = 34 + i * 42; line(d, k, 14, y + 20, 226, y + 20, w=1, f=GREY); line(d, k, 20, y + 6, 20 + n, y + 6, w=3); person(d, k, 28 + n, y - 8, BLUE)
    dash(d, k, 28 + sum(v) / 5, 12, 28 + sum(v) / 5, 226, w=4, f=DEEP, n=12)


def folds(d, k):  # 네 묶음이 돌아가며 시험지(파랑)
    for r in range(4):
        for c in range(4): rect(d, k, 24 + c * 50, 26 + r * 50, 66 + c * 50, 62 + r * 50, BLUE if r == c else "white")


def targets(d, k):  # 평균은 비슷, 흔들림만 다르다
    for x, s in ((62, 9), (178, 31)):
        for r in (50, 34, 17): ring(d, k, x, 120, r, INK, 2)
        for a in range(6):
            t = math.radians(a * 60 + 20); dot(d, k, x + s * math.cos(t), 120 + s * math.sin(t), 5, BLUE)


def simple(d, k):  # 5겹 AUC 순위 (눈금 0.5~0.8): 로지스틱 .750, 나이브 .735, 숲 .694, 부스팅 .688, kNN .661, SVM .651, 트리 .569
    for i, v in enumerate((.750, .735, .694, .688, .661, .651, .569)):
        y = 28 + i * 29; line(d, k, 20, y, 220, y, w=1, f=GREY); dot(d, k, 20 + (v - .5) / .3 * 200, y, 12 if i == 0 else 8, BLUE if i == 0 else "white")
    line(d, k, 20, 16, 20, 222)


def duel(d, k):  # 조각별 차이 -8 28 31 -4 26 (1/1000)
    line(d, k, 14, 158, 228, 158)
    for i, v in enumerate((-8, 28, 31, -4, 26)):
        x = 24 + i * 42; y = 158 - v * 3.6; rect(d, k, x, min(y, 158), x + 28, max(y, 158), BLUE if v > 0 else RED)


def six(d, k):  # 시간 셋(막대 길이) x 물 둘(높이)
    for c in range(3):
        x = 22 + c * 72
        rect(d, k, x, 20, x + 52, 32); rect(d, k, x, 20, x + (c + 1) * 52 / 3, 32, DEEP)
        for r, h in enumerate((16, 36)):
            y = 112 + r * 88; rect(d, k, x + 4, y - h, x + 48, y, BLUE, 1); line(d, k, x + 4, y - 50, x + 4, y, x + 48, y, x + 48, y - 50)


def nested(d, k):  # 바깥 5칸(시험 1칸 파랑), 나머지 4칸을 안에서 3칸으로 다시 나눔(하나가 검증)
    for i in range(5): rect(d, k, 14 + i * 43, 34, 57 + i * 43, 84, BLUE if i == 4 else "white", 3)
    line(d, k, 14, 90, 44, 138, w=2); line(d, k, 186, 90, 156, 138, w=2)
    for i in range(3): rect(d, k, 44 + i * 37.3, 142, 44 + (i + 1) * 37.3, 186, GREY if i == 2 else "white", 3)


def future(d, k):  # 과거 네 칸으로 배우고 다음 칸으로 시험
    for i in range(4): paper(d, k, 32 + i * 38, 96, "white", 30, 44)
    paper(d, k, 206, 96, BLUE, 34, 50); dash(d, k, 173, 50, 173, 190, w=4, f=DEEP, n=9)
    arrow(d, k, 14, 160, 222, 160)


def pairs(d, k):  # 622짝 중 21짝
    hit = {(i * 29 + 11) for i in range(21)}
    for i in range(622):
        x, y = 16 + i % 26 * 8.4, 18 + i // 26 * 8.6
        d.rectangle((x * k, y * k, (x + 5.6) * k, (y + 5.6) * k), DEEP if i in hit else "#dddddd")


def leak(d, k):  # 섞은 시험은 100개 중 33개, 5차만 보면 20개 중 1개
    line(d, k, 148, 40, 148, 200, w=1, f=GREY)
    for i in range(100): dot(d, k, 16 + i % 10 * 13, 58 + i // 10 * 13.5, 5, BLUE if i < 33 else "white")
    for i in range(20): dot(d, k, 166 + i % 4 * 18, 84 + i // 4 * 18, 7, BLUE if i < 1 else "white")


def ranks(d, k):  # 두 지표의 1등이 묻는 방법에 따라 바뀐다: 불순도 loc .247 > devs, 순열 devs .065 > loc .018
    line(d, k, 120, 30, 120, 210, w=1, f=GREY)
    for x0, a, b in ((20, 150, 116), (136, 42, 150)):
        line(d, k, x0 - 6, 206, x0 + 92, 206); rect(d, k, x0, 206 - a, x0 + 36, 206); rect(d, k, x0 + 48, 206 - b, x0 + 84, 206, BLUE)


def dedupe(d, k):  # 넷 중 셋이 같은 문장 -> 둘
    for i in range(4): paper(d, k, 32 + i * 58, 66, BLUE if i != 2 else "white", 42, 54)
    arrow(d, k, 120, 104, 120, 134)
    paper(d, k, 88, 180, BLUE, 42, 54); paper(d, k, 152, 180, "white", 42, 54)


def jsonl(d, k):  # 한 줄에 (지시, 답) 한 쌍
    for i in range(4):
        y = 24 + i * 52; rect(d, k, 14, y, 226, y + 40); rect(d, k, 24, y + 8, 132, y + 32)
        line(d, k, 34, y + 20, 122, y + 20); arrow(d, k, 138, y + 20, 152, y + 20); rect(d, k, 166, y + 8, 216, y + 32, BLUE)


def mask(d, k):  # 끝만 다른 두 문장 -> 가리면 같은 문장
    for x0, m in ((12, 0), (138, 1)):
        for r in range(2):
            y = 64 + r * 74; rect(d, k, x0, y, x0 + 90, y + 40); line(d, k, x0 + 10, y + 20, x0 + 48, y + 20, w=4)
            rect(d, k, x0 + 56, y + 10, x0 + 82, y + 30, INK if m else (BLUE, RED)[r])
    arrow(d, k, 108, 120, 126, 120)


def notbug(d, k):  # 버그 리포트 셋 중 하나는 버그가 아니다
    for i in range(3):
        x = 42 + i * 78; rect(d, k, x - 31, 70, x + 31, 168, "white", 3)
        if i < 2:
            for s in (-1, 1):
                for a in (-12, 0, 12): line(d, k, x, 118 + a, x + s * 22, 118 + a * 1.7, w=2)
            d.ellipse(((x - 12) * k, 102 * k, (x + 12) * k, 138 * k), BLUE, INK, 3 * k); dot(d, k, x, 98, 7)
        else: cross(d, k, x, 118, 16, 5)


def lora(d, k):  # 16칸 = 세로 4칸 x 가로 4칸
    for i in range(16): rect(d, k, 12 + i % 4 * 24, 72 + i // 4 * 24, 36 + i % 4 * 24, 96 + i // 4 * 24)
    arrow(d, k, 114, 120, 126, 120)
    for i in range(4): rect(d, k, 138, 72 + i * 18, 156, 90 + i * 18, BLUE); rect(d, k, 162 + i * 18, 72, 180 + i * 18, 90, BLUE)


def gb(d, k):  # 넓이 780 : 48
    rect(d, k, 12, 40, 172, 200, "white", 3); s = 160 * (48 / 780) ** .5; rect(d, k, 186, 200 - s, 186 + s, 200, BLUE, 3)


def share(d, k):  # 56칸 중 1칸 = 1.8%
    for i in range(56): rect(d, k, 22 + i % 8 * 24.5, 34 + i // 8 * 24.5, 46.5 + i % 8 * 24.5, 58.5 + i // 8 * 24.5, BLUE if i == 29 else "white")


def two(d, k):  # 바뀐 파일 10개 중 2개를 먼저
    for i in range(10): paper(d, k, 32 + i % 5 * 44, 78 + i // 5 * 84, BLUE if i < 2 else "white", 32, 46)


def regress(d, k):  # 100개 중 20개 -> 그중 4개
    for i in range(100): dot(d, k, 16 + i % 10 * 12.5, 58 + i // 10 * 13.5, 5, BLUE if i < 20 else "white")
    arrow(d, k, 142, 118, 158, 118)
    for i in range(20): dot(d, k, 178 + i % 4 * 15, 90 + i // 4 * 15, 5, BLUE if i < 4 else "white")


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"defect-{n}")) for n in (1, 2, 3, 4))
    for t, m in ((a, {2: picks, 6: churn, 18: ten, 19: strat, 20: half, 21: found, 23: five}),
                 (b, {2: eight, 4: effort, 6: jit, 7: batches, 12: smote, 15: shrink, 17: laps, 18: folds, 19: targets, 21: simple, 23: duel}),
                 (c, {2: six, 3: nested, 4: future, 6: pairs, 7: leak, 12: ranks, 18: dedupe, 19: jsonl, 21: mask, 22: notbug}),
                 (e, {2: lora, 6: gb, 7: share, 18: two, 23: regress})):
        for i, fn in m.items(): t[i] = draw(fn)
    for n, t in enumerate((a, b, c, e), 1): save(f"defect-{n}", t)
