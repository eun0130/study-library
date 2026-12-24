"""딥러닝 그림 장: 생성 그림 + 숫자·모양이 뜻인 칸은 직접 그린다 -> ai/img/dl-1..4.webp"""
import math
from PIL import ImageChops
from sheets import *
DARK = "#3b6fb5"


def L(d, k, pts, c=INK, w=3):
    d.line([(x * k, y * k) for x, y in pts], c, w * k, joint="curve")


def box(d, k, x0, y0, x1, y1, f="white", w=2):
    d.rectangle((x0 * k, y0 * k, x1 * k, y1 * k), f, INK, w * k)


def dot(d, k, x, y, r=9, f=BLUE):
    d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), f, INK, 2 * k)


def arrow(d, k, x0, y0, x1, y1, c=INK, w=3, h=9):
    a = math.atan2(y1 - y0, x1 - x0)
    L(d, k, [(x0, y0), (x1 - h * .8 * math.cos(a), y1 - h * .8 * math.sin(a))], c, w)
    d.polygon([(x1 * k, y1 * k)] + [((x1 - h * 1.5 * math.cos(a + s)) * k, (y1 - h * 1.5 * math.sin(a + s)) * k) for s in (.45, -.45)], c)


def axes(d, k, x0=30, y0=200, x1=214, y1=34):
    L(d, k, [(x0, y1), (x0, y0), (x1, y0)], INK, 2)


def bars_at(d, k, base, items, w):  # (x, 높이, 색)
    for x, h, f in items:
        box(d, k, x - w, base - h, x + w, base, f)


def tiles(name):
    """생성된 장의 칸 줄이 고르지 않아(최대 20px 어긋남) 실제 회색 줄을 찾아 그 사이를 자른다"""
    im = Image.open(RAW / f"{name}.png").convert("RGB"); g = im.convert("L")
    def lines(size, n, strip):
        out = []
        for i in range(n + 1):
            c = min(max(i * size / n, 0), size - 1)
            r = range(max(0, round(c) - 26), min(size, round(c) + 27))
            v = {p: sum(q < 243 for q in strip(p)) for p in r}  # 칸 줄은 거의 모든 점이 흰색이 아니다
            out.append(max(v, key=v.get))
        return out
    xs = lines(im.width, 4, lambda x: g.crop((x, 0, x + 1, im.height)).getdata())
    ys = lines(im.height, 6, lambda y: g.crop((0, y, im.width, y + 1)).getdata())
    return [im.crop((xs[c] + 5, ys[r] + 5, xs[c + 1] - 4, ys[r + 1] - 4)).resize((C, C), Image.LANCZOS) for r in range(6) for c in range(4)]


# --- 레슨 1~3
def step(d, k):  # 계단 함수
    axes(d, k, 30, 190)
    L(d, k, [(32, 188), (120, 188)], DARK, 6); L(d, k, [(120, 80), (212, 80)], DARK, 6)
    for y in range(84, 188, 12):
        L(d, k, [(120, y), (120, y + 6)], INK, 1)
    dot(d, k, 120, 80, 7, DARK)


def xor(d, k):  # 대각선으로 놓인 두 부류, 직선 하나로 못 가른다
    for x, y, f in ((60, 60, DARK), (180, 180, DARK), (60, 180, "white"), (180, 60, "white")):
        dot(d, k, x, y, 17, f)
    L(d, k, [(28, 132), (212, 96)], INK, 3)
    for s in (-1, 1):
        L(d, k, [(108, 114 - 13 * s), (132, 114 + 13 * s)], "#c0504d", 5)


def activ(d, k):  # 왼쪽 ReLU, 오른쪽 시그모이드
    for x in (64, 176):
        L(d, k, [(x - 46, 170), (x + 46, 170)], INK, 2); L(d, k, [(x, 60), (x, 182)], INK, 2)
    L(d, k, [(18, 170), (64, 170), (110, 74)], DARK, 5)
    for x in range(130, 222, 12):
        L(d, k, [(x, 86), (x + 6, 86)], INK, 1)
    L(d, k, [(176 + t, 170 - 84 / (1 + math.exp(-t / 8))) for t in range(-46, 47, 2)], DARK, 5)


def bend(d, k):  # 겹친 직선 두 장 -> 직선, 꺾임 -> 꺾인 선
    for x, y in ((24, 120), (132, 120)):
        L(d, k, [(x, 60), (x, 190), (x + 88, 190)], INK, 2)
    L(d, k, [(28, 184), (108, 70)], INK, 5); L(d, k, [(136, 172), (174, 172), (216, 70)], DARK, 5)
    dot(d, k, 174, 172, 7, "white")


def net(d, k):  # 2-2-1 망
    a, b, c = [(44, 74), (44, 166)], [(124, 74), (124, 166)], (204, 120)
    for p in a:
        for q in b:
            L(d, k, [p, q], INK, 2)
    for q in b:
        L(d, k, [q, c], INK, 2)
    for p in a:
        dot(d, k, *p, 19, "white")
    for p in b + [c]:
        dot(d, k, *p, 19, BLUE)


def batches(d, k):  # 32묶음, 마지막은 작다
    for i in range(32):
        x, y = 24 + i % 8 * 25, 62 + i // 8 * 32
        if i < 31:
            box(d, k, x, y, x + 18, y + 22, BLUE)
        else:
            box(d, k, x, y + 16, x + 18, y + 22, DARK)


def descend(d, k):  # 왼쪽 비탈의 공, 오른쪽(w 증가)으로 가야 내려간다
    f = lambda x: 184 - ((x - 160) / 100) ** 2 * 120
    L(d, k, [(x, f(x)) for x in range(56, 226, 3)], INK, 4)
    dot(d, k, 96, f(96) - 13, 11, BLUE)
    arrow(d, k, 50, 212, 200, 212, DARK, 4, 11)


def shrink(d, k):  # 넓이가 매번 4분의 1
    x = 22
    for s in (92, 46, 23, 11.5, 5.8, 2.9):
        d.rectangle((x * k, (176 - s) * k, (x + s) * k, 176 * k), BLUE, INK, (2 if s > 5 else 1) * k)
        x += s + 4
    L(d, k, [(16, 176), (226, 176)], INK, 2)


def clip(d, k):  # 같은 방향, 절반 길이
    arrow(d, k, 34, 176, 154, 56, INK, 4, 12); arrow(d, k, 114, 196, 174, 136, DARK, 6, 12)
    for t in range(4, 50, 14):
        L(d, k, [(176 + t, 134 - t), (182 + t, 128 - t)], "#999999", 2)


# --- 레슨 4~6
def bounce(d, k):  # 바닥 3, 위치 5 -> 0.6 -> 5.88
    X = lambda w: 120 + (w - 3) * 32; Y = lambda w: 200 - (w - 3) ** 2 * 13
    L(d, k, [(X(w / 10), Y(w / 10)) for w in range(-5, 66)], INK, 4)
    p = [(X(w), Y(w) - 11) for w in (5, .6, 5.88)]
    arrow(d, k, p[0][0] - 8, p[0][1] - 4, p[1][0] + 13, p[1][1] + 6, DARK, 3)
    arrow(d, k, p[1][0] + 12, p[1][1] - 5, p[2][0] - 14, p[2][1] + 2, DARK, 3)
    for (x, y), f in zip(p, ("white", BLUE, DARK)):
        dot(d, k, x, y, 9, f)


def samestep(d, k):  # 가파른 비탈과 완만한 비탈, 걸음(가로 폭)은 같다
    for x, h in ((24, 120), (134, 34)):
        L(d, k, [(x, 176 - h), (x + 84, 176)], INK, 4)
        dot(d, k, x + 20, 176 - h + h * 20 / 84 - 14, 9, BLUE)
        arrow(d, k, x + 20, 202, x + 62, 202, DARK, 4, 10)
        for dx in (20, 62):
            L(d, k, [(x + dx, 194), (x + dx, 210)], INK, 2)


def zigzag(d, k):  # 위: 벽 사이 지그재그, 아래: 관성으로 펴진 길
    for y, amp, c in ((74, 34, INK), (176, 9, DARK)):
        L(d, k, [(22, y - 42), (218, y - 42)], "#999999", 2); L(d, k, [(22, y + 42), (218, y + 42)], "#999999", 2)
        n = 9 if amp > 20 else 5
        pts = [(28 + i * 150 / (n - 1), y + amp * (-1) ** i * (1 if amp > 20 else .9 ** i)) for i in range(n)]
        L(d, k, pts, c, 4); arrow(d, k, *pts[-1], 210, y, c, 4, 10)


def schedule(d, k):  # 짧게 올리고 코사인으로 내린다
    axes(d, k)
    L(d, k, [(32, 196), (66, 60)] + [(66 + i, 196 - 68 * (1 + math.cos(math.pi * i / 142))) for i in range(0, 143, 3)], DARK, 5)


def l1l2(d, k):  # 위 L2 0.9배씩, 아래 L1 같은 폭으로 0까지
    for base, hs, f in ((108, [.3 * .9 ** i for i in range(5)], "white"), (214, [.3, .2, .1, 0, 0], BLUE)):
        L(d, k, [(24, base), (216, base)], INK, 3)
        bars_at(d, k, base, [(44 + i * 38, h * 270, f) for i, h in enumerate(hs) if h], 13)


def dropout(d, k):  # 2 4 6 8 -> 4 0 12 0
    L(d, k, [(16, 196), (104, 196)], INK, 3); L(d, k, [(138, 196), (228, 196)], INK, 3)
    bars_at(d, k, 196, [(28 + i * 22, v * 11, "white") for i, v in enumerate((2, 4, 6, 8))], 8)
    bars_at(d, k, 196, [(150 + i * 22, v * 11, BLUE) for i, v in enumerate((4, 0, 12, 0)) if v], 8)
    for i in (1, 3):
        x = 150 + i * 22
        L(d, k, [(x - 6, 178), (x + 6, 190)], INK, 2); L(d, k, [(x - 6, 190), (x + 6, 178)], INK, 2)
    arrow(d, k, 110, 120, 132, 120, INK, 3, 8)


def early(d, k):  # 검증 손실의 바닥에 깃발
    axes(d, k)
    f = lambda x: 160 - 100 * (1 - (x - 36) / 74) ** 2 if x < 110 else 160 - 70 * ((x - 110) / 100) ** 1.5
    L(d, k, [(x, f(x)) for x in range(36, 211, 2)], INK, 4)
    L(d, k, [(110, 160), (110, 96)], INK, 3); d.polygon([(110 * k, 96 * k), (146 * k, 108 * k), (110 * k, 120 * k)], DARK)
    dot(d, k, 110, 160, 7, BLUE)


def diff(d, k):  # 1 3 2 0 4, 두 칸짜리 창
    L(d, k, [(24, 196), (216, 196)], INK, 3)
    bars_at(d, k, 196, [(44 + i * 38, v * 32, BLUE if i > 2 else "white") for i, v in enumerate((1, 3, 2, 0, 4)) if v], 14)
    d.rounded_rectangle((138 * k, 54 * k, 216 * k, 206 * k), 6 * k, None, DARK, 4 * k)


def pool(d, k):  # 3 0 / 1 0 -> 3
    for i, r in enumerate((28, 0, 11, 0)):
        x, y = 24 + i % 2 * 62, 58 + i // 2 * 62
        box(d, k, x, y, x + 62, y + 62)
        if r:
            dot(d, k, x + 31, y + 31, r * .9, DARK if r > 20 else "white")
    arrow(d, k, 152, 120, 170, 120, INK, 3, 8)
    box(d, k, 174, 91, 232, 149); dot(d, k, 203, 120, 25, DARK)


def field(d, k):  # 1칸 <- 3칸 <- 5칸
    s = 36; X = lambda n, i: 120 + (i - (n - 1) / 2) * s
    for (n, y), (m, z) in (((1, 50), (3, 118)), ((3, 118), (5, 186))):
        for i in range(n):
            for j in range(3):
                L(d, k, [(X(n, i), y + 14), (X(m, i + j), z - 14)], "#999999", 2)
    for n, y, f in ((1, 50, DARK), (3, 118, BLUE), (5, 186, "white")):
        for i in range(n):
            box(d, k, X(n, i) - 15, y - 15, X(n, i) + 15, y + 15, f)


def errors(d, k):  # 15.3 대 26.2
    L(d, k, [(40, 204), (200, 204)], INK, 3)
    bars_at(d, k, 204, [(84, 15.3 * 6, BLUE), (156, 26.2 * 6, "white")], 24)


# --- 레슨 7~10
def gnmt(d, k):  # 8층 + 8층, 사이에 어텐션
    for x, f in ((56, "white"), (184, BLUE)):
        for i in range(8):
            box(d, k, x - 32, 206 - i * 21 - 16, x + 32, 206 - i * 21, f)
    d.arc((56 * k, 14 * k, 184 * k, 74 * k), 180, 352, DARK, 4 * k)
    arrow(d, k, 183, 34, 184, 42, DARK, 3, 8)


def soften(d, k):  # 0.9997 / 0.665, 0.245, 0.090
    for x, vs, f in ((22, (.9997, .0003, 0), "white"), (142, (.665, .245, .090), BLUE)):
        L(d, k, [(x - 4, 200), (x + 80, 200)], INK, 3)
        bars_at(d, k, 200, [(x + 12 + i * 26, max(v * 150, 2), f) for i, v in enumerate(vs)], 10)
    arrow(d, k, 108, 124, 132, 124, INK, 3, 9)


def causal(d, k):  # 대각선 위를 가린 4x4
    for r in range(4):
        for c in range(4):
            x, y = 40 + c * 40, 40 + r * 40
            box(d, k, x, y, x + 40, y + 40, BLUE if c <= r else "white")
            if c > r:
                for t in (10, 20, 30):
                    L(d, k, [(x + t - 8, y + 34), (x + t + 6, y + 6)], "#999999", 2)
    d.rectangle((40 * k, 40 * k, 200 * k, 200 * k), None, INK, 3 * k)


def last99(d, k):  # 771 중 99 (12.8%)
    w = 192 * 99 / 771
    box(d, k, 24, 90, 216, 150, "white", 3); box(d, k, 216 - w, 90, 216, 150, DARK, 3)
    x = 24 + (192 - w) / 2; d.arc(((x - 11) * k, 98 * k, (x + 11) * k, 126 * k), 180, 360, INK, 3 * k)
    box(d, k, x - 15, 112, x + 15, 138, BLUE)
    arrow(d, k, 216 - w / 2, 54, 216 - w / 2, 84, DARK, 4, 10)


def quant(d, k):  # 매끈한 선과 계단
    axes(d, k)
    f = lambda x: 190 - 140 / (1 + math.exp(-(x - 120) / 26))
    L(d, k, [(x, f(x)) for x in range(34, 212, 3)], "#999999", 3)
    pts = []; q = lambda x: 190 - round((190 - f(x)) / 28) * 28
    for x in range(34, 212):
        if pts and pts[-1][1] != q(x):
            pts.append((x, pts[-1][1]))
        pts.append((x, q(x)))
    L(d, k, pts, DARK, 4)


def files(d, k):  # 40, 32(값+위치), 16
    L(d, k, [(24, 204), (216, 204)], INK, 3)
    bars_at(d, k, 204, [(56, 160, "white"), (120, 128, BLUE), (184, 64, "white")], 22)
    box(d, k, 98, 140, 142, 204, "white")
    for x in range(24, 216, 12):
        L(d, k, [(x, 44), (x + 6, 44)], INK, 1)


def foggy(src):  # 내려가는 등산객: 넷째 칸 왼쪽 절반을 키우고 안개를 더한다
    im = draw(lambda d, k: [d.ellipse((x * k, y * k, (x + w) * k, (y + h) * k), "#e3e6ea") for x, y, w, h in
              ((4, 34, 70, 34), (36, 20, 74, 44), (150, 40, 84, 40), (128, 58, 70, 30), (168, 96, 70, 30), (6, 176, 78, 34), (40, 192, 70, 30))])
    p = src.crop((6, 56, 112, 206)); p = p.resize((round(p.width * 1.5), round(p.height * 1.5)), Image.LANCZOS)
    full = Image.new("RGB", (C, C), "white"); full.paste(p, (42, 8))
    return ImageChops.multiply(im, full)


OWN = {"dl-1": {3: step, 5: xor, 6: activ, 7: bend, 12: net, 15: batches, 19: descend, 20: shrink, 21: clip},
       "dl-2": {1: bounce, 4: samestep, 5: zigzag, 6: schedule, 11: l1l2, 12: dropout, 14: early, 17: diff, 19: pool, 22: field, 23: errors},
       "dl-3": {7: gnmt, 12: soften, 13: causal},
       "dl-4": {1: last99, 5: quant, 6: files}}
SWAP = {("dl-2", 9): 14, ("dl-2", 15): 15, ("dl-2", 20): 16}  # 어긋난 칸 -> dl-4 에 함께 그린 다른 안

if __name__ == "__main__":
    spare = tiles("dl-4")
    for name, own in OWN.items():
        t = tiles(name)[:8] if name == "dl-4" else tiles(name)
        for (n, i), alt in SWAP.items():
            if n == name:
                t[i] = spare[alt]
        if name == "dl-2":
            t[0] = foggy(t[3])
            # 생성 그림에 들어간 물음표를 지운다
            ImageDraw.Draw(t[8]).rectangle((172, 44, 206, 102), "white")
        for i, fn in own.items():
            t[i] = draw(fn)
        save(name, t)
