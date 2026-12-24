"""자격증 그림 장: 생성 그림 + 개수·비율·모양이 뜻인 칸은 직접 그린다."""
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY
from mlops_sheets import hundred, vbars


def weeks(d, k):  # 40시간 = 하루 1시간 5칸 x 8주
    for r in range(8):
        for c in range(5): rect(d, k, 50 + c * 28, 14 + r * 27, 74 + c * 28, 34 + r * 27, BLUE)


def crowds(d, k):  # 10명 중 준비한 사람 8명·2명 -> 합격률 66%·24%
    for x, n, v in ((14, 8, 66), (130, 2, 24)):
        for i in range(10): dot(d, k, x + 10 + i % 5 * 19, 34 + i // 5 * 24, 8, BLUE if i < n else "white")
        arrow(d, k, x + 48, 76, x + 48, 94); rect(d, k, x + 26, 216 - v * 1.6, x + 70, 216, DEEP)
    line(d, k, 10, 216, 230, 216)


def baskets(d, k):  # {A,B} {A,C} {A,B,C} {B} {A,B}: 동그라미 A, 네모 B, 세모 C. A가 든 네 장바구니 중 B도 든 셋이 파랑 바탕
    for i, s in enumerate(("AB", "AC", "ABC", "B", "AB")):
        y = 26 + i * 40; both, a = "A" in s and "B" in s, "A" in s
        d.rounded_rectangle((44 * k, y * k, 196 * k, (y + 34) * k), 7 * k, BLUE if both else "white", INK if a else GREY, (4 if a else 2) * k)
        for j, c in enumerate(s):
            x, m = 72 + j * 44, y + 17
            if c == "A": dot(d, k, x, m, 9, "white")
            elif c == "B": rect(d, k, x - 9, m - 9, x + 9, m + 9)
            else: d.polygon([(p * k, q * k) for p, q in ((x, m - 11), (x + 11, m + 9), (x - 11, m + 9))], "white", INK, 2 * k)


def big(d, k, x, y, fill):  # 상반신 한 명
    d.ellipse(((x - 19) * k, (y - 19) * k, (x + 19) * k, (y + 19) * k), "white", INK, 3 * k)
    d.pieslice(((x - 32) * k, (y + 25) * k, (x + 32) * k, (y + 115) * k), 180, 360, fill, INK, 3 * k)


def three(d, k):  # 셋 중 둘 합격
    for i in range(3):
        x = 42 + i * 78; big(d, k, x, 104 if i < 2 else 116, BLUE if i < 2 else "white")
        if i < 2: line(d, k, x - 12, 62, x - 3, 72, x + 15, 48, f=DEEP, w=5)
        else: line(d, k, x - 11, 58, x + 11, 80, w=4); line(d, k, x + 11, 58, x - 11, 80, w=4)


def cutoff(d, k):  # 과목별 득점률 90%·30%·67% 와 40% 선
    vbars((90, 30, 200 / 3), 100, (BLUE, "#d98880", BLUE), 22)(d, k)
    dash(d, k, 18, 208 - 72, 224, 208 - 72, f=DEEP, w=4, n=12)


def split(d, k):  # 4열 표 -> 3열 + 2열. 파란 열은 두 표를 잇는 값이라 양쪽에 있고, 진한 열은 그 값에 딸린 것이라 작은 표로 옮긴다
    def tab(x, y, fills, rows, w=26, h=17):
        for r in range(rows):
            for c, f in enumerate(fills): rect(d, k, x + c * w, y + r * h, x + c * w + w, y + r * h + h, f)
    tab(68, 18, ("white", BLUE, DEEP, "white"), 5); arrow(d, k, 96, 110, 68, 134); arrow(d, k, 144, 110, 172, 134)
    tab(24, 146, ("white", BLUE, "white"), 5, 24, 15); tab(152, 146, (BLUE, DEEP), 2, 24, 15)


def order(d, k):  # 여섯 단계 중 다섯째
    for i in range(6): rect(d, k, 18 + i * 34, 176 - i * 27, 52 + i * 34, 212, BLUE if i == 4 else "white")
    arrow(d, k, 22, 146, 138, 54, f=DEEP)


def missing(d, k):  # 다섯 중 3 + 1, 하나는 어느 쪽도 아님
    for x0, n in ((14, 3), (130, 1)):
        d.rounded_rectangle((x0 * k, 40 * k, (x0 + 96) * k, 136 * k), 12 * k, "white", INK, 3 * k)
        for i in range(n): dot(d, k, x0 + (26 + i % 2 * 44 if n > 1 else 48), (68 + i // 2 * 42) if n > 1 else 88, 13, BLUE)
    for a in range(0, 360, 40): d.arc((103 * k, 166 * k, 137 * k, 200 * k), a, a + 24, INK, 3 * k)


def rings(d, k):  # 크게 겹치는 세 원. 셋이 함께 겹친 곳이 파랑
    P, r = ((120, 96), (92, 144), (148, 144)), 70
    pts = [(x, y) for x in range(0, 241) for y in range(0, 241) if all((x - a) ** 2 + (y - b) ** 2 <= r * r for a, b in P)]
    for x, y in pts: d.rectangle((x * k - k, y * k - k, x * k + k, y * k + k), BLUE)
    for a, b in P: d.ellipse(((a - r) * k, (b - r) * k, (a + r) * k, (b + r) * k), None, INK, 3 * k)


def fit(name, i, r=.86):  # 오른쪽이 잘리던 칸: 원본 칸을 거의 통째로 줄여 앉힌다
    im = Image.open(RAW / f"{name}.png").convert("RGB"); w, h = im.width / 4, im.height / 6; x, y = i % 4 * w, i // 4 * h
    t = im.crop((round(x) + 3, round(y) + 3, round(x + w) - 4, round(y + h) - 3)); n = round(C * r)
    o = Image.new("RGB", (C, C), "white"); o.paste(t.resize((n, n), Image.LANCZOS), ((C - n) // 2,) * 2); return o


def calm():  # 차분히 코드를 치는 사람(12번째 칸 오른쪽) + 초시계(5번째 칸)
    im = Image.open(RAW / "cert-2.png").convert("RGB"); o = Image.new("RGB", (C, C), "white")
    m = im.crop((891, 597, 1022, 729)); ImageDraw.Draw(m).polygon([(0, 0), (23, 0), (23, 58), (8, 58), (0, 100)], "white")
    w = im.crop((140, 286, 247, 415)); ImageDraw.Draw(w).rectangle((0, 0, 26, 30), "white")
    o.paste(m.resize((172, 173), Image.LANCZOS), (62, 64)); o.paste(w.resize((70, 84), Image.LANCZOS), (14, 8)); return o


def sixty(d, k):  # 환자 60명 중 30명을 놓침(흰색)
    for i in range(60): dot(d, k, 30 + i % 10 * 20, 60 + i // 10 * 24, 8, BLUE if i < 30 else "white")
    dash(d, k, 16, 120, 224, 120, f=DEEP, w=3, n=12)


def mail(d, k, x, y, f):
    rect(d, k, x, y, x + 30, y + 20, f); line(d, k, x, y, x + 15, y + 11, x + 30, y, w=2)


def spam(d, k):  # 거른 통: 스팸 8 + 멀쩡한 4 / 놓친 스팸 2
    for i in range(12): mail(d, k, 38 + i % 4 * 43, 34 + i // 4 * 30, BLUE if i < 8 else "white")
    d.rounded_rectangle((22 * k, 20 * k, 214 * k, 128 * k), 10 * k, None, INK, 3 * k)
    for i in range(2): mail(d, k, 80 + i * 48, 172, BLUE)


def outlier(d, k):  # 20 22 24 26 120: 중앙값 24(파란 점), 평균 42.4(빨간 세모)
    X = lambda v: 24 + (v - 16) * 1.85
    line(d, k, 12, 120, 230, 120)
    for v in (20, 22, 24, 26, 120): dot(d, k, X(v), 120 if v == 120 else 120 - (v % 4 == 2) * 16, 8, DEEP if v == 24 else "white")
    x = X(42.4); d.polygon([(p * k, q * k) for p, q in ((x, 130), (x + 13, 154), (x - 13, 154))], "#d98880", INK, 2 * k)
    arrow(d, k, X(24), 172, x + 4, 172, f="#d98880")


def filled(d, k):  # 위: 적힌 다섯 명, 아래: 가운데 값으로 다섯을 더 채움
    for y, n in ((92, 0), (212, 5)):
        line(d, k, 20, y, 220, y)
        for i in range(5): dot(d, k, 40 + i * 40, y - 11, 9, "white")
        for i in range(n): dot(d, k, 120, y - 30 - i * 17, 9, BLUE)


def fourteen(d, k):  # 50칸 중 14칸
    for i in range(50): rect(d, k, 20 + i % 10 * 20, 70 + i // 10 * 20, 40 + i % 10 * 20, 90 + i // 10 * 20, BLUE if i < 14 else "white")


def half(d, k):  # 24% + 28% = 52%
    b = (30 * k, 30 * k, 210 * k, 210 * k); a = -90
    for p, f in ((24, BLUE), (28, DEEP), (48, "white")): d.pieslice(b, a, a + p * 3.6, f, INK, 3 * k); a += p * 3.6


def options(d, k):  # 보기 넷 중 둘을 지움
    for i in range(4):
        y = 24 + i * 50; keep = i in (1, 2)
        d.rounded_rectangle((30 * k, y * k, 210 * k, (y + 40) * k), 8 * k, BLUE if keep else "white", INK if keep else GREY, 3 * k)
        if not keep: line(d, k, 104, y + 8, 136, y + 32, w=5, f="#d98880"); line(d, k, 136, y + 8, 104, y + 32, w=5, f="#d98880")


def tail(d, k):  # 종 모양의 오른쪽 자락. 점(2.0)이 기준선(2.03) 바로 앞
    X = lambda t: 24 + (t + 3) * 32; Y = lambda t: 190 - 140 * math.exp(-t * t / 2)
    p = [X(2.03), 190] + [c for i in range(20) for c in (X(2.03 + i * .05), Y(2.03 + i * .05))] + [X(3), 190]
    d.polygon([v * k for v in p], "#d98880")
    line(d, k, *[c for i in range(61) for c in (X(-3 + i * .1), Y(-3 + i * .1))]); line(d, k, 14, 190, 230, 190)
    line(d, k, X(2.03) + 1, 110, X(2.03) + 1, 200, w=4, f="#d98880"); dot(d, k, X(2.0) - 10, 190, 8, BLUE)


def spans(d, k):  # 95% 신뢰구간: 16봉지 48.80~55.20, 100봉지 50.81~53.19, 세로선 50
    X = lambda g: 120 + (g - 52) * 26
    dash(d, k, X(50), 30, X(50), 210, f="#d98880", w=4, n=14)
    for y, a, b, f in ((84, 48.80, 55.20, "white"), (156, 50.81, 53.19, BLUE)):
        line(d, k, X(a), y, X(b), y, w=5); line(d, k, X(a), y - 12, X(a), y + 12, w=4); line(d, k, X(b), y - 12, X(b), y + 12, w=4); dot(d, k, X(52), y, 10, f)


def fares(d, k):  # 쓴 만큼 오르는 요금과 그대로인 요금
    line(d, k, 26, 20, 26, 212, 226, 212)
    line(d, k, 26, 130, 220, 130, w=5); line(d, k, 26, 212, 220, 32, w=5, f=DEEP)
    dot(d, k, 26 + 82 * 194 / 180, 130, 10, BLUE)


def areas(d, k):  # 비중 44 와 12 (너비), 정답률 60%·50% 에 10%p 더하기(진한 색)
    for x, w, v in ((16, 154, 60), (184, 42, 50)):
        rect(d, k, x, 40, x + w, 208); rect(d, k, x, 208 - v * 1.68, x + w, 208, BLUE); rect(d, k, x, 208 - (v + 10) * 1.68, x + w, 208 - v * 1.68, DEEP)


def slices(d, k):  # 긴 막대 하나를 일곱으로 나눠 일곱 주에
    for i in range(7):
        rect(d, k, 22 + i * 28, 40, 50 + i * 28, 78, BLUE)
        rect(d, k, 22 + i * 28, 140, 50 + i * 28, 206); rect(d, k, 22 + i * 28, 140, 50 + i * 28, 154, GREY); rect(d, k, 27 + i * 28, 164, 45 + i * 28, 196, BLUE)
    arrow(d, k, 120, 92, 120, 122)


def longer(d, k):  # 28주와 35주 (한 칸 = 7주). 늘어난 한 칸은 진한 색
    for y, n in ((70, 4), (140, 5)):
        for i in range(n): rect(d, k, 20 + i * 40, y, 60 + i * 40, y + 36, DEEP if i == 4 else BLUE)
    dash(d, k, 180, 52, 180, 194, f=INK, w=3, n=10)


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"cert-{n}")) for n in range(1, 5))
    for i, f in ((2, weeks), (7, crowds), (11, vbars((20, 20, 60), 62, ("white", "white", BLUE))), (13, baskets), (14, three), (15, cutoff),
                 (19, split), (20, order), (23, missing)): a[i] = draw(f)
    a[8] = e[10]
    for i, f in ((0, sixty), (2, spam), (6, hundred(0, 44)), (10, outlier), (15, filled), (19, fourteen), (22, half), (23, options)): b[i] = draw(f)
    for i, f in ((4, tail), (7, spans), (11, lambda d, k: None), (15, fares), (22, vbars((44, 44, 12), 46, (BLUE, BLUE, DEEP))), (23, areas)): c[i] = draw(f)
    c[11] = pies([(120, 120, 88, 24, 2)])                                                     # 24시간 중 2시간
    c[12] = e[14]
    e[3], e[7] = draw(slices), draw(longer)
    b[3], b[4], b[12], b[16] = fit("cert-2", 3), calm(), fit("cert-2", 12), draw(rings)
    for n, t in (("cert-1", a), ("cert-2", b), ("cert-3", c), ("cert-4", e[:8])): save(n, t)
