"""LLM 엔지니어링 그림 장: 생성 그림 + 개수·비율·모양이 뜻인 칸은 직접 그린다."""
import random
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY
from dataeng_sheets import cross, tick, paper, PALE, RED


def backtrace(d, k):  # 앞으로 계산한 기록을 거꾸로 되짚는다
    xs = (36, 92, 148, 204)
    for a, b in zip(xs, xs[1:]): arrow(d, k, a + 20, 92, b - 25, 92)
    for i, x in enumerate(xs): rect(d, k, x - 18, 74, x + 18, 110, BLUE if i == 3 else "white")
    line(d, k, 204, 114, 204, 166, w=4, f=DEEP)
    for a, b in zip(xs[::-1], xs[::-1][1:]): line(d, k, a, 166, b, 166, w=4, f=DEEP)
    arrow(d, k, 36, 166, 36, 122, DEEP)


def crowd(d, k):  # 가게 셋 중 한 곳에 사람이 모인다
    for x, f in ((44, "white"), (120, BLUE), (196, "white")):
        rect(d, k, x - 27, 62, x + 27, 108, f); d.polygon([((x + a) * k, b * k) for a, b in ((-33, 62), (-23, 40), (23, 40), (33, 62))], "white", INK, 2 * k)
        rect(d, k, x - 8, 80, x + 8, 108)
    for x, y in ((92, 134), (120, 134), (148, 134), (78, 164), (106, 164), (134, 164), (162, 164), (92, 194), (120, 194), (148, 194), (36, 142), (206, 142)): dot(d, k, x, y, 9, BLUE if 70 < x < 170 else "white")


def breakeven(d, k):  # 0에서 가파르게 / 높은 데서 완만하게, 가운데서 만난다
    line(d, k, 26, 22, 26, 208, 226, 208, w=3)
    line(d, k, 26, 208, 212, 53, w=4)                      # 그냥
    line(d, k, 26, 171, 212, 78, w=4, f=DEEP)              # 컴파일: 0.4 높이에서 0.6배 기울기
    dot(d, k, 137, 115.5, 9, BLUE); dash(d, k, 137, 126, 137, 206, f=GREY)


def words4(d, k):  # 0.657 0.242 0.089 0.012
    line(d, k, 18, 206, 224, 206, w=3)
    for i, v in enumerate((.657, .242, .089, .012)): rect(d, k, 28 + i * 50, 206 - v * 270, 62 + i * 50, 206, BLUE if i == 0 else "white")


def mask(d, k):  # 4×4, 오른쪽 위를 가림
    for r in range(4):
        for c in range(4): rect(d, k, 32 + c * 44, 32 + r * 44, 76 + c * 44, 76 + r * 44, BLUE if c <= r else "#555555")


def cache(d, k):  # 1+2+3+4 = 10 과 4
    for r in range(4):
        for c in range(r + 1): rect(d, k, 16 + c * 26, 58 + r * 30, 38 + c * 26, 82 + r * 30)
        rect(d, k, 186, 58 + r * 30, 208, 82 + r * 30, BLUE)
    dash(d, k, 146, 40, 146, 196, f=GREY)


def temps(d, k):  # T = 0.5 와 2.0
    for x0, p in ((14, (.867, .117, .016, 0)), (130, (.474, .287, .174, .064))):
        line(d, k, x0 - 4, 200, x0 + 100, 200, w=3)
        for i, v in enumerate(p):
            if v: rect(d, k, x0 + i * 24, 200 - v * 185, x0 + 19 + i * 24, 200, BLUE)


def hundred(d, k):  # 100개 중 하나
    for i in range(100): dot(d, k, 30 + i % 10 * 20, 30 + i // 10 * 20, 6, DEEP if i == 67 else "white")


def budget(d, k):  # 1000, 500, 1500, 2000, 3000
    y = 22
    for v, f in ((1000, GREY), (500, "white"), (1500, "white"), (2000, "white"), (3000, BLUE)):
        h = v * .0245; rect(d, k, 60, y, 180, y + h, f); y += h


def prefix(d, k):  # 셋까지 같고 넷째부터 다르다
    for r in range(2):
        for i in range(6):
            x, y = 16 + i * 36, 54 + r * 86; rect(d, k, x, y, x + 28, y + 46, BLUE if i < 3 else "white")
            if r and i >= 3: cross(d, k, x + 14, y + 23, 7, 3)
            elif i >= 3: line(d, k, x + 7, y + 23, x + 21, y + 23, w=3)
    dash(d, k, 120, 34, 120, 206, w=4, f=DEEP, n=12)


def tenbooks(d, k):  # 같은 규정집 10권
    for i in range(10):
        x, y = 14 + i % 5 * 44, 50 + i // 5 * 76; rect(d, k, x, y, x + 36, y + 56, BLUE); line(d, k, x + 8, y, x + 8, y + 56, w=2)
        for q in (18, 28): line(d, k, x + 15, y + q, x + 29, y + q, w=2)


def ucurve(d, k):
    line(d, k, 26, 26, 26, 204, 222, 204, w=3); P = []
    for i in range(41): t = i / 20 - 1; P += [36 + i * 4.4, 142 - 88 * t * t]
    line(d, k, *P, w=5, f=DEEP)


def abc(d, k):  # 탈락, 보류, 통과
    for i, x in enumerate((44, 120, 196)):
        rect(d, k, x - 30, 54, x + 30, 140, BLUE if i == 2 else "white")
        for y in (76, 94, 112): line(d, k, x - 16, y, x + 16, y, w=2)
    cross(d, k, 44, 176, 13); line(d, k, 113, 162, 113, 190, w=6); line(d, k, 127, 162, 127, 190, w=6); tick(d, k, 196, 176, 14)


def moe(d, k):  # 함께 쓰는 1.6 과 전문가 5.64 여덟, 그중 둘
    rect(d, k, 24, 28, 216, 28 + 1.6 * 15, DEEP)
    for i in range(8):
        x, y = 24 + i % 4 * 50, 72 + i // 4 * 72; rect(d, k, x, y, x + 42, y + 60, BLUE if i in (1, 6) else "white")


def padding(d, k):  # 8, 10, 12, 100 토큰
    for r, n in enumerate((8, 10, 12, 100)):
        y = 44 + r * 40; rect(d, k, 20, y, 220, y + 32); rect(d, k, 20, y, 20 + n * 2, y + 32, BLUE)


def ten(d, k):  # 실제 10, 예측 8, 맞음 6
    for i in range(10): dot(d, k, 26 + i * 21, 74, 8, BLUE if i < 6 else "white")
    for i in range(8):
        x = 26 + i * 21; dot(d, k, x, 150, 8, BLUE if i < 6 else "white")
        if i < 6: line(d, k, x, 84, x, 140, w=2, f=GREY)
        else: cross(d, k, x, 176, 7, 3)


def near(d, k):  # 질문 점과 가장 가까운 문서
    rect(d, k, 16, 20, 224, 220)
    for x, y in ((48, 58), (76, 44), (188, 60), (62, 176), (92, 194), (196, 186), (174, 200)): paper(d, k, x, y, "white", 18, 24)
    paper(d, k, 146, 112, BLUE, 22, 28); dot(d, k, 104, 126, 8, DEEP); dash(d, k, 114, 123, 132, 117, w=3, n=3)


def span(d, k):  # 정답 구간과 짧게 자른 구간
    for i in range(7): rect(d, k, 15 + i * 30, 98, 45 + i * 30, 130, PALE if 1 <= i <= 5 else "white")
    line(d, k, 45, 86, 45, 72, 195, 72, 195, 86, w=5, f=DEEP); line(d, k, 45, 142, 45, 156, 135, 156, 135, 142, w=5, f=RED)
    tick(d, k, 120, 48, 11); cross(d, k, 74, 184, 10); cross(d, k, 106, 184, 10)


def quarter(d, k):  # 14GB : 3.5GB
    for i in range(4): rect(d, k, 36, 36 + i * 42, 106, 78 + i * 42)
    arrow(d, k, 116, 183, 142, 183, DEEP); rect(d, k, 152, 162, 222, 204, BLUE)


def outlier(d, k):  # 눈금 간격 5.7, 작은 값 셋은 0 위에
    m = 204 / 40; line(d, k, 18, 150, 228, 150, w=3)
    for i in range(8): x = 18 + i * 5.714 * m; line(d, k, x, 138, x, 162, w=3)
    for i in range(3): dot(d, k, 18 + (i - 1) * 3, 122 - i * 20, 8, BLUE)
    dot(d, k, 222, 122, 9, DEEP)


def fourfold(d, k):  # 7비트 : 6 : 5비트 제곱 오차 (칸 폭 3.9/63, /31, /15)
    line(d, k, 22, 208, 222, 208, w=3); s = [(1 / q) ** 2 for q in (63, 31, 15)]
    for i, v in enumerate(s): rect(d, k, 34 + i * 62, 208 - 176 * v / s[2], 80 + i * 62, 208, BLUE if i == 2 else "white")


def fit8(d, k):  # 8 중 4, 1.07, 1
    m = 23; b = 212; line(d, k, 66, b - 8 * m, 66, b, 174, b, 174, b - 8 * m, w=4); y = b - 2
    for v, f in ((4, BLUE), (1.07, DEEP), (1, "white")): rect(d, k, 69, y - v * m, 171, y, f); y -= v * m


def offload(d, k):  # 5.6ms 와 4.4 + 10ms
    m = 14; rect(d, k, 18, 58, 18 + 5.56 * m, 98, BLUE)
    rect(d, k, 18, 140, 18 + 4.44 * m, 180, BLUE); rect(d, k, 18 + 4.44 * m, 140, 18 + 14.44 * m, 180, "#f3d3ce")
    line(d, k, 18, 40, 18, 198, w=3)


def static(d, k):  # 10, 50, 20, 90
    for i, n in enumerate((10, 50, 20, 90)):
        y = 34 + i * 46; rect(d, k, 24, y, 24 + n * 2.1, y + 30, BLUE)
        if n < 90:
            for a in ((24 + n * 2.1, y, 213, y), (24 + n * 2.1, y + 30, 213, y + 30)): dash(d, k, *a, f=GREY, n=int((90 - n) / 5))
    dash(d, k, 213, 22, 213, 212, w=3, f=DEEP, n=12)


def paged(d, k):  # 위: 한 요청이 큰 칸을 통째로. 아래: 작은 블록 여러 개
    for i, n in enumerate((100, 700)): y = 26 + i * 36; rect(d, k, 20, y, 220, y + 26); rect(d, k, 20, y, 20 + 200 * n / 2048, y + 26, GREY)
    arrow(d, k, 120, 98, 120, 122, DEEP)
    for i in range(32):
        x, y = 24 + i % 8 * 24, 132 + i // 8 * 24; rect(d, k, x, y, x + 20, y + 20, BLUE if i < 11 else "white", 1)


def slo(d, k):  # p95 2.1 2.6 4.0 14.5, 목표 5
    line(d, k, 20, 210, 224, 210, w=3); m = 12.6
    for i, v in enumerate((2.1, 2.6, 4, 14.5)): rect(d, k, 32 + i * 48, 210 - v * m, 66 + i * 48, 210, (("white", "white", BLUE, "#f3d3ce")[i]))
    dash(d, k, 20, 210 - 5 * m, 226, 210 - 5 * m, w=4, f=DEEP, n=14)


def fading(d, k):  # 신호 .947, .28, .006
    r = random.Random(3)
    for j, s in enumerate((.947, .28, .006)):
        x, y = 12 + j * 74, 78; rect(d, k, x, y, x + 68, y + 84); g = round(255 - s * 238)
        c = "#%02x%02x%02x" % (g, g, g); line(d, k, x + 14, y + 66, x + 14, y + 38, x + 34, y + 18, x + 54, y + 38, x + 54, y + 66, x + 14, y + 66, w=4, f=c)
        for _ in range(round((1 - s * s) ** .5 * 150)):
            a, b = r.uniform(x + 4, x + 64), r.uniform(y + 4, y + 80); d.ellipse(((a - 1) * k, (b - 1) * k, (a + 1) * k, (b + 1) * k), INK)


def wer(d, k):  # 맞음, 대체, 맞음, 맞음, 삽입
    for i in range(5):
        x = 12 + i * 44; ok = i in (0, 2, 3)
        if i < 4: rect(d, k, x, 52, x + 38, 86)
        rect(d, k, x, 118, x + 38, 152, BLUE if ok else "#f3d3ce")
        (tick if ok else cross)(d, k, x + 19, 182, 9)
        if i < 4: line(d, k, x + 19, 90, x + 19, 114, w=2, f=GREY)


def squares(d, k):  # 한 변 1 : 30
    rect(d, k, 24, 16, 228, 220, PALE); rect(d, k, 10, 213, 16.8, 219.8, DEEP, 1)


if __name__ == "__main__":
    a, b, c, e = (list(cut(f"llmeng-{n}")) for n in range(1, 5))
    a[4], b[12], e[7] = e[12], e[16], e[8]  # 넷째 장의 다른 안이 문구에 더 맞는 칸
    for i, f in ((3, backtrace), (6, crowd), (7, breakeven), (10, words4), (11, mask), (12, cache), (13, temps), (15, hundred), (18, tenbooks), (19, budget), (21, prefix), (22, ucurve)): a[i] = draw(f)
    for i, f in ((2, abc), (7, moe), (15, padding), (20, ten), (21, near), (23, span)): b[i] = draw(f)
    for i, f in ((0, quarter), (2, outlier), (7, fourfold), (11, fit8), (15, offload), (18, static), (19, paged), (21, slo)): c[i] = draw(f)
    for i, f in ((3, fading), (4, wer), (5, squares)): e[i] = draw(f)
    for n, t in (("llmeng-1", a), ("llmeng-2", b), ("llmeng-3", c), ("llmeng-4", e[:8])): save(n, t)
