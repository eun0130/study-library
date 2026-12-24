"""AI 보안 그림 장: 생성 그림 + 개수·비율·순서가 뜻인 칸은 직접 그린다."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY

RED = "#d98880"


def six(d, k):  # STRIDE 여섯 칸
    for i in range(6):
        y = 22 + i * 34
        rect(d, k, 40, y, 66, y + 24, BLUE); line(d, k, 45, y + 12, 51, y + 18, 61, y + 6, w=3); line(d, k, 82, y + 12, 200, y + 12, w=3, f=GREY)


def risk(d, k):  # 16, 15, 8
    line(d, k, 24, 208, 216, 208)
    for i, v in enumerate((16, 15, 8)): rect(d, k, 40 + i * 60, 208 - v * 10, 80 + i * 60, 208, DEEP if i == 0 else "white")


def hide(d, k):  # 아홉 명은 모여 있고 하나는 멀리, 늘어난 잣대 안에 숨는다
    d.rounded_rectangle((14 * k, 84 * k, 228 * k, 156 * k), 10 * k, "#d5e2f3", DEEP, 2 * k)
    for i in range(9): dot(d, k, 34 + i % 3 * 15, 105 + i // 3 * 15, 6, "white")
    dot(d, k, 206, 120, 11, RED)
    arrow(d, k, 120, 182, 16, 182, DEEP); arrow(d, k, 120, 182, 226, 182, DEEP)
    for x in (14, 228): line(d, k, x, 172, x, 192, w=3, f=DEEP)


def dots(n, cols, on, f=BLUE, r=12):
    def g(d, k):
        rows = n // cols; s = min(204 / cols, 204 / rows); x0, y0 = 120 - s * (cols - 1) / 2, 120 - s * (rows - 1) / 2
        for i in range(n): dot(d, k, x0 + i % cols * s, y0 + i // cols * s, min(r, s * .38), f if i in on else "white")
    return g


def layers(d, k):  # 위: 구멍이 어긋난 두 겹(막힘), 아래: 구멍이 겹친 두 겹(통과)
    for y, holes in ((62, (44, 80)), (178, (178, 178))):
        for x, h in zip((96, 150), holes):
            line(d, k, x, y - 46, x, h - 9, w=7); line(d, k, x, h + 9, x, y + 46, w=7)
    arrow(d, k, 16, 44, 138, 44, DEEP); arrow(d, k, 16, 178, 222, 178, RED)
    line(d, k, 8, 120, 232, 120, w=1, f=GREY)


def page(d, k, x, y, w=52, h=64, f="white", bar=True):
    rect(d, k, x, y, x + w, y + h, f)
    if bar:
        for i in range(3): line(d, k, x + 9, y + 15 + i * 15, x + w - 9, y + 15 + i * 15, w=2, f=GREY)


def bot(d, k, x, y):
    d.rounded_rectangle(((x - 24) * k, (y - 18) * k, (x + 24) * k, (y + 18) * k), 10 * k, BLUE, INK, 3 * k)
    for a in (-9, 9): dot(d, k, x + a, y, 2, INK)
    line(d, k, x, y - 18, x, y - 28); dot(d, k, x, y - 31, 3, INK)


def retry(d, k):  # 틀린 답 <-> 모델, 계속 틀리면 사람에게
    bot(d, k, 50, 78); page(d, k, 156, 42, bar=False)
    line(d, k, 170, 60, 194, 90, w=5, f=RED); line(d, k, 194, 60, 170, 90, w=5, f=RED)
    arrow(d, k, 82, 62, 146, 62); arrow(d, k, 146, 92, 82, 92)
    arrow(d, k, 182, 114, 182, 150, DEEP); person(d, k, 182, 172, BLUE)
    d.arc((168 * k, 156 * k, 196 * k, 186 * k), 180, 360, DEEP, 3 * k); rect(d, k, 165, 169, 171, 179, DEEP, 1); rect(d, k, 193, 169, 199, 179, DEEP, 1)


def gantt(d, k):  # 직렬 50+800+120, 병렬 max(50,800)+120. 50은 보이게 조금 넓혔다
    x = 18
    rect(d, k, x, 40, x + 10, 64, RED); rect(d, k, x + 10, 40, x + 170, 64); rect(d, k, x + 170, 40, x + 194, 64, BLUE)
    line(d, k, 8, 108, 232, 108, w=1, f=GREY)
    rect(d, k, x, 132, x + 10, 156, RED); rect(d, k, x, 162, x + 160, 186); rect(d, k, x + 160, 162, x + 184, 186, BLUE)
    dash(d, k, x + 194, 28, x + 194, 210, f=GREY, n=16); dash(d, k, x + 184, 124, x + 184, 210, f=DEEP, w=3, n=8)


def report(d, k):  # 여섯 칸, 마지막 칸 강조
    rect(d, k, 50, 14, 190, 226, "white", 3)
    for i in range(6):
        rect(d, k, 62, 26 + i * 32, 178, 52 + i * 32, BLUE if i == 5 else "white"); line(d, k, 74, 39 + i * 32, 150, 39 + i * 32, w=2, f=GREY)


def trip(d, k):  # 사용자 <-> 서버 <-> 바깥 모델. 서버 오른쪽에는 표식(동그라미)만 오간다
    person(d, k, 28, 104)
    rect(d, k, 88, 74, 128, 164, "#e9e9e9")
    for y in (92, 112, 132): line(d, k, 96, y, 120, y, w=2)
    for x, y, r in ((196, 112, 17), (214, 122, 15), (180, 124, 13), (198, 130, 15)): dot(d, k, x, y, r, "white")
    for x, y, r in ((196, 112, 14), (214, 122, 12), (180, 124, 10), (198, 130, 13)): d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), "white")
    arrow(d, k, 48, 92, 82, 92); arrow(d, k, 82, 146, 48, 146); arrow(d, k, 134, 92, 166, 92, DEEP); arrow(d, k, 166, 146, 134, 146, DEEP)
    for y in (66, 172): rect(d, k, 50, y - 9, 78, y + 9, "white"); line(d, k, 55, y, 73, y, w=2)
    for y in (66, 172): dot(d, k, 150, y, 10, BLUE)


def frame(d, k, a, b, c, e, f=None):
    d.rounded_rectangle((a * k, b * k, c * k, e * k), 8 * k, f, INK, 2 * k)


def groups(d, k):  # 2, 1, 1, 2명
    for a, b, c, xs, y in ((10, 14, 114, (38, 86), 44), (126, 14, 230, (178,), 44), (10, 126, 114, (62,), 156), (126, 126, 230, (154, 202), 156)):
        frame(d, k, a, b, c, b + 98, "#f6d9d5" if len(xs) == 1 else None)
        for x in xs: person(d, k, x, y, RED if len(xs) == 1 else "white")


def same(d, k):  # 두 명, 같은 병 표시
    frame(d, k, 24, 44, 216, 200)
    for x in (76, 164):
        person(d, k, x, 76)
        rect(d, k, x - 16, 138, x + 16, 170, "white"); rect(d, k, x - 4, 142, x + 4, 166, RED, 1); rect(d, k, x - 12, 150, x + 12, 158, RED, 1); d.rectangle(((x - 3) * k, 151 * k, (x + 3) * k, 157 * k), RED)


def split(d, k):  # 같은 16명: 한 묶음 -> 네 묶음 -> 열여섯 묶음
    for j, (x0, n) in enumerate(((6, 1), (86, 2), (166, 4))):
        for i in range(16): dot(d, k, x0 + 10 + i % 4 * 16, 96 + i // 4 * 16, 5, BLUE if n == 4 else "white")
        s = 64 / n
        for a in range(n):
            for b in range(n): d.rectangle(((x0 + 2 + a * s) * k, (88 + b * s) * k, (x0 + 2 + (a + 1) * s) * k, (88 + (b + 1) * s) * k), None, INK, 2 * k)
    for x in (71, 151): arrow(d, k, x, 168, x + 12, 168, DEEP)


def turns(d, k):  # 6턴, 한 턴 = 입력 800 + 출력 150
    line(d, k, 12, 200, 228, 200)
    for i in range(6): x = 20 + i * 35; rect(d, k, x, 200 - 104, x + 26, 200); rect(d, k, x, 200 - 104 - 19.5, x + 26, 200 - 104, BLUE)


def passk(d, k):  # 10번 중 3번 통과(파랑), 그중 3번을 뽑음(테두리)
    for i in range(10): dot(d, k, 32 + i % 5 * 44, 90 + i // 5 * 62, 15, BLUE if i in (2, 5, 9) else "white")
    d.rounded_rectangle((10 * k, 64 * k, 142 * k, 116 * k), 14 * k, None, DEEP, 4 * k)


def five(d, k):  # 상자 다섯, 하나는 없는 상자
    for i in range(5):
        x = 14 + i * 44
        if i == 3:
            for a in ((x, 100, x + 34, 100), (x + 34, 100, x + 34, 140), (x + 34, 140, x, 140), (x, 140, x, 100)): dash(d, k, *a, w=3, f=RED, n=4)
        else: rect(d, k, x, 100, x + 34, 140, BLUE); line(d, k, x, 112, x + 34, 112, w=2); line(d, k, x + 17, 100, x + 17, 112, w=2)


def ndcg(d, k):  # 1, 0.63, 0.5
    line(d, k, 24, 208, 216, 208)
    for i, v in enumerate((1, .631, .5)): rect(d, k, 40 + i * 60, 208 - v * 170, 80 + i * 60, 208, BLUE if i == 2 else "white")
    dash(d, k, 24, 123, 216, 123, f=GREY, n=14)


def scale(d, k):  # 새 계정 10개(무게 0.1씩) = 옛 손님 1명: 수평
    line(d, k, 120, 60, 120, 206, w=4); line(d, k, 84, 208, 156, 208, w=5); line(d, k, 44, 66, 196, 66, w=4); dot(d, k, 120, 62, 7, "white")
    for x in (44, 196):
        line(d, k, x, 66, x - 34, 150, w=2); line(d, k, x, 66, x + 34, 150, w=2)
        d.chord(((x - 38) * k, 128 * k, (x + 38) * k, 172 * k), 0, 180, "white", INK, 3 * k)
    for i in range(10): dot(d, k, 44 + (i % 5 - 2) * 11, 143 - i // 5 * 11, 5, "white")
    d.ellipse((186 * k, 102 * k, 206 * k, 122 * k), BLUE, INK, 2 * k); d.chord((180 * k, 124 * k, 212 * k, 174 * k), 180, 360, BLUE, INK, 2 * k)


def forty(d, k):  # 출처 4칸, 초안 5칸
    for x, n in ((18, 4), (130, 5)):
        rect(d, k, x, 36, x + 92, 204, "white", 3)
        for i in range(n): rect(d, k, x + 14, 50 + i * 30, x + 78, 70 + i * 30, RED if i == 4 else BLUE)


def cites(d, k):  # 인용 100, 200, 300개 중 맞는 것 70, 100, 130
    line(d, k, 20, 214, 220, 214)
    for i, (n, g) in enumerate(((100, 70), (200, 100), (300, 130))):
        x = 34 + i * 62; rect(d, k, x, 214 - n * .64, x + 44, 214); rect(d, k, x, 214 - g * .64, x + 44, 214, BLUE)


if __name__ == "__main__":
    own = {"aisec-1": {4: six, 5: risk, 7: hide, 13: dots(20, 5, {13}), 15: layers, 20: retry, 21: gantt, 23: dots(50, 10, set(range(45, 50)), RED)},
           "aisec-2": {3: dots(20, 5, {3, 11, 17}), 5: report, 11: trip, 12: groups, 13: same, 15: split, 21: turns},
           "aisec-3": {12: passk, 14: five, 20: ndcg, 23: scale},
           "aisec-4": {3: forty, 7: cites}}
    for name, m in own.items():
        t = list(cut(name))
        for i, fn in m.items(): t[i] = draw(fn)
        save(name, t[:8] if name == "aisec-4" else t)
