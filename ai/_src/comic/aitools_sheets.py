"""AI 도구·MCP 그림 장: 생성 그림 + 개수·비율·순서가 뜻인 칸은 직접 그린다."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, RED, DEEP, GREY


def bars(vals, top, cols=None):  # 값 목록을 바닥에서 세운 막대로
    def f(d, k):
        n = len(vals); s = 212 / n
        for i, v in enumerate(vals):
            x = 14 + i * s; rect(d, k, x + s * .14, 208 - 170 * v / top, x + s * .86, 208, (cols or [BLUE] * n)[i])
        line(d, k, 10, 208, 230, 208)
    return f


def paper(d, k, x, y, w, h, f="white", n=3):
    rect(d, k, x, y, x + w, y + h, f)
    for i in range(n): line(d, k, x + w * .2, y + h * (i + 1) / (n + 1), x + w * .8, y + h * (i + 1) / (n + 1), w=2)


def six(d, k):  # 여섯 범주
    for i in range(6):
        x, y = 16 + i % 3 * 72, 44 + i // 3 * 82
        rect(d, k, x, y, x + 64, y + 70); cx, cy = x + 32, y + 35
        if i == 0: d.rounded_rectangle(((cx - 18) * k, (cy - 14) * k, (cx + 18) * k, (cy + 8) * k), 7 * k, BLUE, INK, 2 * k); d.polygon([(v * k) for v in (cx - 8, cy + 8, cx + 2, cy + 8, cx - 10, cy + 18)], INK)
        if i == 1: dot(d, k, cx - 4, cy - 4, 12, BLUE); line(d, k, cx + 5, cy + 5, cx + 17, cy + 17, w=4)
        if i == 2: line(d, k, cx - 8, cy - 13, cx - 21, cy, cx - 8, cy + 13); line(d, k, cx + 8, cy - 13, cx + 21, cy, cx + 8, cy + 13); line(d, k, cx + 4, cy - 15, cx - 4, cy + 15, f=DEEP)
        if i == 3: rect(d, k, cx - 21, cy - 16, cx + 21, cy + 16); d.polygon([v * k for v in (cx - 18, cy + 14, cx - 5, cy - 5, cx + 4, cy + 6, cx + 10, cy - 1, cx + 19, cy + 14)], BLUE); dot(d, k, cx + 10, cy - 8, 4, BLUE)
        if i == 4: line(d, k, cx - 16, cy + 12, cx, cy - 12, cx + 16, cy + 12, cx - 16, cy + 12, w=2); [dot(d, k, *p, 7, BLUE) for p in ((cx - 16, cy + 12), (cx, cy - 12), (cx + 16, cy + 12))]
        if i == 5: rect(d, k, cx - 17, cy - 16, cx + 17, cy + 8, BLUE); line(d, k, cx - 25, cy + 14, cx + 25, cy + 14, w=4)


def grow(d, k):  # 15, 40, 65 토큰: 한 칸 = 5토큰, 진한 칸 = 새로 보낸 5
    for i, n in enumerate((3, 8, 13)):
        for j in range(n):
            rect(d, k, 30 + i * 68, 206 - (j + 1) * 13, 74 + i * 68, 206 - j * 13, GREY if j < 2 else DEEP if j == n - 1 else BLUE)
    line(d, k, 14, 208, 226, 208)


def bundle(d, k):  # 지시, 기록, 첨부, 새 질문을 묶은 끈
    for i, (h, f) in enumerate(((26, GREY), (72, BLUE), (34, "white"), (22, DEEP))):
        y = 30 + sum((26, 72, 34, 22)[:i]) + i * 6; rect(d, k, 56, y, 184, y + h, f)
        for j in range(int(h // 24)): line(d, k, 70, y + 13 + j * 22, 122, y + 13 + j * 22, w=2, f="white" if i == 3 else INK)
    d.rounded_rectangle((42 * k, 18 * k, 198 * k, 214 * k), 10 * k, None, INK, 4 * k)


def fourcards(d, k):  # 질문, 모델, 앱, 모델. 파랑 = 모델 호출
    for i in range(4):
        x = 12 + i * 56; paper(d, k, x, 84, 46, 70, BLUE if i % 2 else "white")
        if i < 3: line(d, k, x + 47, 119, x + 55, 119, w=3)
        if i % 2: d.polygon([v * k for v in (x + 23, 162, x + 14, 178, x + 32, 178)], DEEP)


def ids(d, k):  # 요청 둘, 결과 순서는 뒤집혀 도착, 같은 표식끼리 잇는다
    for i in range(2):
        y = 74 + i * 82; oy = 156 - i * 82
        paper(d, k, 20, y - 26, 58, 52, n=2); paper(d, k, 162, oy - 26, 58, 52, BLUE, n=2)
        for x, yy in ((78, y), (162, oy)):
            if i == 0: dot(d, k, x, yy, 9, DEEP)
            else: d.rectangle(((x - 8) * k, (yy - 8) * k, (x + 8) * k, (yy + 8) * k), RED, INK, 2 * k)
        line(d, k, 88, y, 152, oy, w=3, f=DEEP if i == 0 else RED)


def resend(d, k):  # 왼쪽: 하나씩 4번(2,3,4,5칸), 오른쪽: 한꺼번에 2번(2,5칸). 한 칸 250토큰
    for i, n in enumerate((2, 3, 4, 5)):
        for j in range(n): rect(d, k, 12 + i * 32, 196 - (j + 1) * 26, 38 + i * 32, 196 - j * 26, GREY if j < 2 else BLUE)
    dash(d, k, 149, 40, 149, 212)
    for i, n in enumerate((2, 5)):
        for j in range(n): rect(d, k, 162 + i * 34, 196 - (j + 1) * 26, 188 + i * 34, 196 - j * 26, GREY if j < 2 else BLUE)
    line(d, k, 8, 198, 232, 198)


def links(d, k):  # 앱 2 x 도구 3: 직접 6개, 가운데를 거치면 5개
    for ox, hub in ((0, 0), (122, 1)):
        A, B = [(ox + 22, 84), (ox + 22, 156)], [(ox + 96, 52), (ox + 96, 120), (ox + 96, 188)]
        if hub:
            for p in A + B: line(d, k, *p, ox + 58, 120, w=3)
            dot(d, k, ox + 58, 120, 11, DEEP)
        else:
            for p in A:
                for q in B: line(d, k, *p, *q, w=2)
        for p in A: rect(d, k, p[0] - 11, p[1] - 14, p[0] + 11, p[1] + 14, BLUE)
        for q in B: dot(d, k, *q, 11, "white")
    dash(d, k, 120, 30, 120, 212)


def host(d, k):  # 호스트 안의 클라이언트 셋이 서버를 하나씩 맡는다
    d.rounded_rectangle((14 * k, 26 * k, 112 * k, 214 * k), 12 * k, "white", INK, 3 * k)
    for y in (62, 120, 178):
        dot(d, k, 72, y, 17, BLUE); line(d, k, 90, y, 172, y); rect(d, k, 174, y - 21, 220, y + 21, GREY)
        for t in (-8, 4): line(d, k, 182, y + t, 204, y + t, w=2)


def tests(d, k):  # 위: 9 통과 1 실패, 아래: 10 통과
    for g, y0 in enumerate((34, 144)):
        for i in range(10):
            x, y = 28 + i % 5 * 38, y0 + i // 5 * 34; bad = g == 0 and i == 9
            rect(d, k, x, y, x + 30, y + 26, RED if bad else BLUE)
            if bad: line(d, k, x + 9, y + 7, x + 21, y + 19, f="white"); line(d, k, x + 21, y + 7, x + 9, y + 19, f="white")
            else: line(d, k, x + 8, y + 13, x + 13, y + 19, x + 22, y + 7)
    arrow(d, k, 120, 106, 120, 128)


def fim(d, k):  # 앞 글과 뒤 글 사이 빈 줄을 채운다
    rect(d, k, 40, 22, 200, 218)
    for i, w in enumerate((110, 84, 0, 0, 100, 64)):
        y = 48 + i * 29
        if w: line(d, k, 58, y, 58 + w, y, w=4)
    rect(d, k, 56, 92, 184, 150, BLUE); line(d, k, 70, 104, 70, 138, w=4, f=DEEP)
    arrow(d, k, 214, 52, 214, 100, DEEP); arrow(d, k, 214, 190, 214, 142, DEEP)


def doors(d, k):  # 여덟 문이 다 열림. 빨강 셋은 되돌리기 어려운 것
    for i in range(8):
        x, y = 16 + i % 4 * 54, 30 + i // 4 * 98
        rect(d, k, x, y, x + 42, y + 80, "#333333")
        d.polygon([v * k for v in (x, y, x + 22, y + 10, x + 22, y + 90, x, y + 80)], RED if i >= 5 else BLUE, INK, 2 * k); dot(d, k, x + 17, y + 50, 2)


def fouracts(d, k):  # 줄이기, 바꾸기, 찾기, 만들기
    line(d, k, 120, 20, 120, 220, w=1, f=GREY); line(d, k, 20, 120, 220, 120, w=1, f=GREY)
    paper(d, k, 22, 34, 34, 66, n=5); arrow(d, k, 62, 67, 76, 67); paper(d, k, 86, 54, 24, 26, BLUE, 2)
    paper(d, k, 134, 44, 30, 46, n=3); arrow(d, k, 170, 67, 184, 67); d.ellipse((194 * k, 46 * k, 224 * k, 88 * k), BLUE, INK, 2 * k)
    for i in range(3): line(d, k, 202, 58 + i * 9, 216, 58 + i * 9, w=2)
    paper(d, k, 28, 138, 60, 74, n=5); dot(d, k, 72, 176, 17, BLUE); line(d, k, 84, 188, 100, 204, w=5)
    dash(d, k, 146, 148, 146, 206); dash(d, k, 146, 206, 190, 206); rect(d, k, 152, 142, 200, 200, BLUE); line(d, k, 176, 156, 176, 186, w=4); line(d, k, 161, 171, 191, 171, w=4)


def swapped(d, k):  # 두 칸이 바뀌어도 아래 합계 줄은 그대로
    for r in range(4):
        for c in range(3):
            x, y = 34 + c * 58, 36 + r * 42
            rect(d, k, x, y, x + 58, y + 42, GREY if c == 0 or r == 3 else "white")
            line(d, k, x + 14, y + 21, x + 44, y + 21, w=3)
    for y in (78, 120): rect(d, k, 92, y, 150, y + 42, RED); line(d, k, 106, y + 21, 136, y + 21, w=3, f="white")
    arrow(d, k, 80, 92, 80, 142, RED); arrow(d, k, 162, 148, 162, 98, RED)
    line(d, k, 110, 184, 118, 192, 134, 172, w=4, f=DEEP)


def four_one(d, k):  # 예시 넷: 맞는 둘 통과, 틀린 하나 막힘, 틀린 하나 통과
    line(d, k, 132, 24, 132, 216, w=6, f=DEEP)
    for i, y in enumerate((48, 96, 144, 192)):
        f, ok = (BLUE, 1) if i < 2 else (RED, i == 3)
        rect(d, k, 22, y - 15, 74, y + 15, f)
        if ok:
            d.rectangle((126 * k, (y - 17) * k, 138 * k, (y + 17) * k), "white"); arrow(d, k, 82, y, 158, y); rect(d, k, 172, y - 15, 224, y + 15, f)
        else: arrow(d, k, 82, y, 116, y)


def pipe(d, k):  # 다섯 칸 중 AI 는 한 칸, 넷째는 사람
    for i in range(5):
        x = 8 + i * 46; rect(d, k, x, 96, x + 36, 140, BLUE if i == 1 else "white")
        if i < 4: line(d, k, x + 37, 118, x + 45, 118)
    line(d, k, 72, 96, 72, 82); dot(d, k, 72, 78, 5, BLUE); dot(d, k, 66, 115, 3); dot(d, k, 78, 115, 3); line(d, k, 65, 128, 79, 128, w=2)
    d.polygon([v * k for v in (22, 104, 22, 132, 36, 118)], INK)
    rect(d, k, 109, 108, 127, 128, GREY); dot(d, k, 164, 110, 7, "white"); d.pieslice((152 * k, 119 * k, 176 * k, 153 * k), 180, 360, "white", INK, 2 * k); line(d, k, 199, 118, 207, 127, 221, 108, w=4)


def edge(d, k):  # 원 = 맞는 것의 경계. 바로 바깥 점(빨강)이 구멍을 찾고 먼 점은 소용없다
    dot(d, k, 104, 124, 66, BLUE); d.pieslice((36 * k, 56 * k, 172 * k, 192 * k), -38, -8, "white")
    dot(d, k, 104, 124, 58, BLUE)
    for x, y in ((88, 112), (116, 142)): dot(d, k, x, y, 7, "white")
    dot(d, k, 180, 94, 8, RED); arrow(d, k, 172, 97, 150, 106, RED)
    for x, y in ((214, 34), (222, 204)): dot(d, k, x, y, 7, GREY)


def trips(d, k):  # 왕복 3번과 1번
    def pair(y0, n):
        for x in (24, 196): dot(d, k, x + 10, y0, 13, BLUE if x > 100 else "white")
        for i in range(n):
            y = y0 - (n - 1) * 13 + i * 26; arrow(d, k, 56, y - 5, 178, y - 5); arrow(d, k, 184, y + 6, 62, y + 6, DEEP)
    pair(74, 3); line(d, k, 20, 134, 220, 134, w=1, f=GREY); pair(180, 1)


def metr(d, k):  # 기준 100, 예상 76, 실제 119
    bars((100, 76, 119), 125, (GREY, BLUE, RED))(d, k); y = 208 - 170 * 100 / 125; dash(d, k, 12, y, 228, y, n=16)


def stool(d, k):  # 다리 둘은 넘어지고 셋은 선다
    im = [(66, 0), (176, 1)]
    for x, ok in im:
        if ok:
            for a, b in ((-26, -34), (0, 0), (26, 34)): line(d, k, x + a, 112, x + b, 196, w=6, f=RED)
            rect(d, k, x - 42, 96, x + 42, 113, BLUE)
        else:
            d.polygon([v * k for v in (28, 128, 98, 96, 106, 112, 36, 144)], BLUE, INK, 2 * k)
            line(d, k, 48, 140, 44, 196, w=6, f=DEEP); line(d, k, 92, 120, 110, 172, w=6, f=DEEP)
    line(d, k, 14, 200, 226, 200)


def combos(d, k):  # 묶음 1,3,7,15,31 가운데 세 다리가 찬 0,0,3,7,20 (빨강)
    for i, (a, b) in enumerate(((1, 0), (3, 0), (7, 3), (15, 7), (31, 20))):
        x = 16 + i * 44; s = 5.6
        rect(d, k, x, 208 - a * s, x + 32, 208, BLUE)
        if b: rect(d, k, x, 208 - b * s, x + 32, 208, RED)
    line(d, k, 10, 208, 230, 208)


def onlyfix(d, k):  # 꽃은 지우고, 고칠 줄 두 곳에 동그라미
    rect(d, k, 40, 20, 200, 220)
    for i in range(7): line(d, k, 58, 76 + i * 21, 58 + (118, 96, 110, 82, 116, 100, 70)[i], 76 + i * 21)
    for t in range(5):
        a = t * 1.2566; dot(d, k, 170 + 9 * math.cos(a), 46 + 9 * math.sin(a), 5, BLUE)
    line(d, k, 150, 28, 190, 64, w=4, f=GREY); line(d, k, 190, 28, 150, 64, w=4, f=GREY)
    for x0, y0, x1 in ((88, 84, 146), (104, 147, 184)): d.ellipse((x0 * k, y0 * k, x1 * k, (y0 + 27) * k), None, RED, 4 * k)


def judge(d, k):  # 판정값 0, 1, 3, 10 일 때 400, 500, 700, 1400. 점선 = 모두 큰 모델 1000
    bars((400, 500, 700, 1400), 1450, (BLUE, BLUE, BLUE, RED))(d, k)
    for i, t in enumerate((400,) * 4):
        x = 14 + i * 53 + 53 * .14; line(d, k, x, 208 - 170 * 400 / 1450, x + 53 * .72, 208 - 170 * 400 / 1450, w=2)
    y = 208 - 170 * 1000 / 1450; dash(d, k, 8, y, 232, y, w=3, n=16)


def seven(d, k):  # 일곱 칸
    rect(d, k, 52, 14, 188, 226)
    for i in range(7):
        y = 24 + i * 28.4; rect(d, k, 62, y, 178, y + 22, BLUE if i in (3, 6) else "white"); line(d, k, 72, y + 11, 72 + (70, 54, 82, 60, 48, 76, 64)[i], y + 11)


def alarm(d, k):  # 정확도가 선 아래로 내려가면 멈춤
    line(d, k, 20, 28, 20, 210, 224, 210); dash(d, k, 20, 136, 224, 136, w=3, f=RED, n=15)
    P = [(38, 72), (72, 62), (106, 82), (140, 96), (174, 164)]
    line(d, k, *[v for p in P for v in p], w=4, f=DEEP)
    for p in P[:4]: dot(d, k, *p, 6, BLUE)
    d.regular_polygon(((174 * k, 164 * k), 19 * k), 8, 22, RED, INK); line(d, k, 164, 164, 184, 164, w=5, f="white")


if __name__ == "__main__":
    a, b, c, e, f = (list(cut(f"aitools-{n}")) for n in range(1, 6))
    for i, g in ((3, six), (10, grow), (11, bundle), (18, fourcards), (20, ids), (23, resend)): a[i] = draw(g)
    for i, g in ((2, links), (3, host), (7, bars((24, 25, 22, 19, 16, 13, 10), 26, (GREY, RED) + (BLUE,) * 5))): b[i] = draw(g)
    for i, g in ((2, tests), (3, fim), (6, bars((1.96, 12.47), 13.5, (GREY, BLUE))), (7, doors), (11, fouracts), (15, swapped), (18, four_one), (19, pipe), (23, edge)): c[i] = draw(g)
    for i, g in ((2, trips), (6, metr), (10, stool), (15, combos)): e[i] = draw(g)
    for i, g in ((5, onlyfix), (7, judge), (11, seven), (13, alarm)): f[i] = draw(g)
    for n, t in enumerate((a, b, c, e, f[:16]), 1): save(f"aitools-{n}", t)
