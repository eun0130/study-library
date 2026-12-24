"""생성 그림(4칸 × n줄) -> ai/img/*.webp. 칸 테두리를 잘라 내고, 숫자가 정확해야 하는 칸은 직접 그린다."""
import math, pathlib
from PIL import Image, ImageDraw
RAW = pathlib.Path("D:/0.study/comic/art")  # 생성 원본 PNG (저장소 밖)
OUT = pathlib.Path(__file__).parents[2] / "img"
C, INSET, INK, BLUE = 240, 10, "#111111", "#a3c1e6"


def cells(name, first=0, count=24):
    im = Image.open(RAW / f"{name}.png").convert("RGB")
    w, h = im.width / 4, im.height / 6
    for c in range(first, first + count):
        x, y = c % 4 * w, c // 4 * h
        yield im.crop((round(x) + INSET, round(y) + INSET, round(x + w) - INSET, round(y + h) - INSET)).resize((C, C), Image.LANCZOS)


def cut(name):
    """줄 높이가 고르지 않은 장: 회색 칸막이 줄을 찾아 자르고, 비율을 지켜 흰 칸에 앉힌다"""
    im = Image.open(RAW / f"{name}.png").convert("RGB"); g = im.convert("L"); W, H = im.size

    def edges(size, n, dark):
        out = [0]
        for i in range(1, n):
            c = round(size * i / n); out.append(max(range(c - size // 20, c + size // 20), key=dark))
        return out + [size]
    ys = edges(H, 6, lambda y: sum(1 for x in range(0, W, 3) if g.getpixel((x, y)) < 225))
    for r in range(6):
        xs = edges(W, 4, lambda x: sum(1 for y in range(ys[r] + 8, ys[r + 1] - 8, 3) if g.getpixel((x, y)) < 225))
        for c in range(4):
            t = im.crop((xs[c] + 7, ys[r] + 7, xs[c + 1] - 7, ys[r + 1] - 7)); t.thumbnail((C, C), Image.LANCZOS)
            o = Image.new("RGB", (C, C), "white"); o.paste(t, ((C - t.width) // 2, (C - t.height) // 2)); yield o


def pies(items):
    """items: (가운데 x, y, 반지름, 조각 수, 칠할 조각) 또는 (x, y, 글자 모양 '+' '=')"""
    k = 4
    im = Image.new("RGB", (C * k, C * k), "white"); d = ImageDraw.Draw(im)
    for it in items:
        if len(it) == 3:
            x, y, s = it; x *= k; y *= k; r = 9 * k
            if s == "+":
                d.line((x - r, y, x + r, y), INK, 3 * k); d.line((x, y - r, x, y + r), INK, 3 * k)
            else:
                d.line((x - r, y - 5 * k, x + r, y - 5 * k), INK, 3 * k); d.line((x - r, y + 5 * k, x + r, y + 5 * k), INK, 3 * k)
            continue
        x, y, r, n, m = it; box = [(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k]
        for i in range(n):
            d.pieslice(box, -90 + i * 360 / n, -90 + (i + 1) * 360 / n, BLUE if i < m else "white", INK, 2 * k)
        d.ellipse(box, outline=INK, width=3 * k)
    return im.resize((C, C), Image.LANCZOS)


def draw(fn):
    """fn(d, k): 240칸 좌표에 k 를 곱해 4배 크기로 그린 뒤 줄인다"""
    im = Image.new("RGB", (C * 4, C * 4), "white"); fn(ImageDraw.Draw(im), 4)
    return im.resize((C, C), Image.LANCZOS)


def bulbs(d, k):  # 65 = 01000001
    for i, on in enumerate("01000001"):
        x, y = (22 + i * 28) * k, 118 * k
        d.rectangle((x - 5 * k, y + 8 * k, x + 5 * k, y + 19 * k), "white", INK, 2 * k)
        d.ellipse((x - 11 * k, y - 13 * k, x + 11 * k, y + 11 * k), BLUE if on == "1" else "white", INK, 2 * k)
        if on == "1":
            for dx in (-9, 0, 9):
                d.line((x + dx * k, y - 20 * k, x + dx * 1.6 * k, y - 31 * k), INK, 2 * k)


def person(d, k, x, y, fill="white"):
    d.ellipse(((x - 9) * k, (y - 9) * k, (x + 9) * k, (y + 9) * k), fill, INK, 2 * k)
    d.arc(((x - 15) * k, (y + 11) * k, (x + 15) * k, (y + 41) * k), 180, 360, INK, 2 * k)


def doubling(d, k):  # 1 -> 2 -> 4
    rows = [(30, [120]), (106, [64, 176]), (184, [36, 92, 148, 204])]
    for (y0, a), (y1, b) in zip(rows, rows[1:]):
        for i, x in enumerate(b):
            d.line((a[i // 2] * k, (y0 + 32) * k, x * k, (y1 - 14) * k), INK, 2 * k)
    for y, xs in rows:
        for x in xs:
            person(d, k, x, y, BLUE if y == 30 else "white")


def blocks(d, k):  # 3개 + 3개 = 6개
    def pile(x, n, base):
        for i in range(n):
            y = base - i * 20
            d.rounded_rectangle(((x - 25) * k, (y - 18) * k, (x + 25) * k, y * k), 4 * k, BLUE, INK, 2 * k)
    pile(42, 3, 200); pile(112, 3, 200); pile(202, 6, 200)
    d.line((70 * k, 170 * k, 84 * k, 170 * k), INK, 3 * k); d.line((77 * k, 163 * k, 77 * k, 177 * k), INK, 3 * k)
    d.line((148 * k, 170 * k, 166 * k, 170 * k), INK, 3 * k); d.polygon([(166 * k, 163 * k), (174 * k, 170 * k), (166 * k, 177 * k)], INK)


def clocks(d, k):  # 조금 어긋난 두 시계
    for x, deg in ((64, -60), (176, -42)):
        d.ellipse(((x - 46) * k, 74 * k, (x + 46) * k, 166 * k), "white", INK, 3 * k)
        for i in range(12):
            a = math.radians(i * 30)
            d.line(((x + 39 * math.cos(a)) * k, (120 + 39 * math.sin(a)) * k, (x + 43 * math.cos(a)) * k, (120 + 43 * math.sin(a)) * k), INK, 2 * k)
        d.line((x * k, 120 * k, x * k, 98 * k), INK, 3 * k)
        a = math.radians(deg)
        d.line((x * k, 120 * k, (x + 34 * math.cos(a)) * k, (120 + 34 * math.sin(a)) * k), "#3b6fb5", 4 * k)


def bars(d, k):  # 100, 120, 96
    d.line((24 * k, 204 * k, 220 * k, 204 * k), INK, 3 * k)
    for x, v, f in ((58, 100, "white"), (122, 120, BLUE), (186, 96, "white")):
        d.rectangle(((x - 20) * k, (204 - v * 1.3) * k, (x + 20) * k, 204 * k), f, INK, 2 * k)
    y = (204 - 130) * k
    for x in range(30, 214, 12):
        d.line((x * k, y, (x + 6) * k, y), INK, k)


def table(d, k):  # 다섯 줄이 빠진 표
    for r in range(10):
        d.rectangle((40 * k, (22 + r * 20) * k, 200 * k, (42 + r * 20) * k), BLUE if r >= 5 else "white", INK, 2 * k)
    for x in (80, 120, 160):
        d.line((x * k, 22 * k, x * k, 222 * k), INK, 2 * k)
    d.rounded_rectangle((34 * k, 16 * k, 206 * k, 122 * k), 6 * k, None, "#3b6fb5", 4 * k)


def save(out, tiles):
    sheet = Image.new("RGB", (4 * C, len(tiles) // 4 * C), "white")
    for i, t in enumerate(tiles):
        sheet.paste(t, (i % 4 * C, i // 4 * C))
    OUT.mkdir(exist_ok=True)
    sheet.save(OUT / f"{out}.webp", quality=72, method=6)
    print(out, (OUT / f"{out}.webp").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    b0 = list(cells("sheet1", 16, 8)); b0[3] = draw(bulbs); save("basic-0", b0)
    b1 = list(cells("basic-1"))
    b1[8] = pies([(120, 120, 88, 8, 3)])                                                       # 피자 3/8
    b1[10] = pies([(68, 66, 42, 3, 1), (120, 66, "+"), (172, 66, 42, 6, 1), (70, 176, "="), (128, 176, 42, 2, 1)])  # 1/3 + 1/6 = 1/2
    b1[13] = draw(bars)
    save("basic-1", b1)
    b2 = list(cells("basic-2")); b2[6] = draw(clocks); save("basic-2", b2)
    b3 = list(cells("basic-3")); b3[1] = draw(doubling); b3[4] = draw(blocks); b3[14] = draw(table); save("basic-3", b3)
