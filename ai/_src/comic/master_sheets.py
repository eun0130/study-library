"""AI 활용 마스터 그림 장: 생성 그림 + 개수·비율·순서가 뜻인 칸은 직접 그린다. 결과는 ai-master/img 에 둔다."""
import math, pathlib
import sheets
from sheets import *
from ml_sheets import dot, line, dash, arrow, rect, DEEP, GREY, RED
from rag_sheets import page, x_, frame, bot, SOFT
sheets.OUT = pathlib.Path("D:/0.study/ai-master/img")


def tick(d, k, x, y, r=9): line(d, k, x - r, y, x - r / 4, y + r * .8, x + r, y - r, w=5, f=DEEP)


def smile(d, k, x, y, r=20, up=True, f="white"):
    dot(d, k, x, y, r, f)
    for s in (-1, 1): dot(d, k, x + s * r * .38, y - r * .2, 1.6)
    b = ((x - r * .45) * k, (y + (.0 if up else .3) * r) * k, (x + r * .45) * k, (y + (.6 if up else .9) * r) * k)
    d.arc(b, 20 if up else 200, 160 if up else 340, INK, 2 * k)


def tri(d, k, x, y, r, f="white"): d.polygon([(x * k, (y - r) * k), ((x + r) * k, (y + r) * k), ((x - r) * k, (y + r) * k)], f, INK, 2 * k)


# ── 1장: 레슨 1~3
def margin(d, k):  # 5 : 0 과 2 : 1
    line(d, k, 120, 20, 120, 220, w=2, f=GREY)
    for x0, a, b in ((60, 5, 0), (180, 2, 1)):
        for i in range(a): dot(d, k, x0 - 24, 188 - i * 32, 13, BLUE)
        for i in range(b): dot(d, k, x0 + 24, 188 - i * 32, 13, "white")
        line(d, k, x0 - 46, 208, x0 - 4, 208); line(d, k, x0 + 4, 208, x0 + 46, 208)


def doubt(d, k):  # 답 가운데 자신 없는 줄에 스스로 표시
    bot(d, k, 44, 130); page(d, k, 92, 26, 126, 188, "white", 0)
    for i in range(6):
        y = 52 + i * 27; line(d, k, 108, y, 200, y, w=3)
        if i in (2, 4): d.rounded_rectangle((100 * k, (y - 11) * k, 210 * k, (y + 11) * k), 8 * k, None, RED, 4 * k)


def spinner(d, k):  # 2/3 과 1/3 룰렛
    d.pieslice((40 * k, 50 * k, 200 * k, 210 * k), -90, 150, BLUE, INK, 3 * k); d.pieslice((40 * k, 50 * k, 200 * k, 210 * k), 150, 270, "white", INK, 3 * k)
    d.polygon([(108 * k, 24 * k), (132 * k, 24 * k), (120 * k, 58 * k)], RED, INK, 2 * k)


def temps(d, k):  # 80/20 과 58.6/41.4
    line(d, k, 120, 24, 120, 214, w=2, f=GREY)
    for x0, a in ((24, .8), (140, .586)):
        line(d, k, x0 - 8, 208, x0 + 84, 208)
        for i, v in enumerate((a, 1 - a)): rect(d, k, x0 + i * 40, 208 - v * 210, x0 + 32 + i * 40, 208, BLUE if i == 0 else "white")


def three(d, k):  # 세 번 뽑기: 같은 때와 갈린 때
    for y, r in ((70, (1, 1, 1)), (170, (1, 0, 1))):
        for i, v in enumerate(r):
            x = 48 + i * 54
            dot(d, k, x, y, 21, BLUE) if v else rect(d, k, x - 19, y - 19, x + 19, y + 19)
    tick(d, k, 212, 70); x_(d, k, 212, 170, 8); line(d, k, 20, 120, 220, 120, w=2, f=GREY)


def form4(d, k):  # 네 칸을 채운 종이
    rect(d, k, 46, 16, 194, 224, w=3)
    for i in range(4):
        y = 30 + i * 47; rect(d, k, 60, y, 180, y + 38, BLUE); line(d, k, 72, y + 14, 160, y + 14, w=2); line(d, k, 72, y + 25, 136, y + 25, w=2)


def branch(d, k):  # 빈칸은 여러 갈래, 채우면 하나
    line(d, k, 14, 158, 226, 158, w=2, f=GREY)
    rect(d, k, 16, 62, 52, 98)
    for i in range(3):
        y = 30 + i * 50; line(d, k, 52, 80, 112, y, w=2); dot(d, k, 118, y, 8)
        for j in (-1, 0, 1): line(d, k, 126, y, 196, y + j * 16, w=2); dot(d, k, 202, y + j * 16, 5)
    rect(d, k, 16, 174, 52, 210, BLUE); arrow(d, k, 56, 192, 184, 192); dot(d, k, 204, 192, 11, BLUE)


# ── 2장: 레슨 4~6
def tenpairs(d, k):  # 열 줄, 마흔다섯 짝
    p = [(120 + 88 * math.cos(math.radians(i * 36 - 90)), 120 + 88 * math.sin(math.radians(i * 36 - 90))) for i in range(10)]
    for i in range(10):
        for j in range(i): line(d, k, *p[i], *p[j], w=1, f=GREY)
    line(d, k, *p[1], *p[6], w=5, f=RED)
    for i, (x, y) in enumerate(p): dot(d, k, x, y, 13, BLUE if i in (1, 6) else "white")


def pick1(d, k):  # 네 장 중 하나
    for i in range(4): page(d, k, 14 + i * 56, 34 if i else 24, 44, 60, "white" if i else BLUE)
    arrow(d, k, 36, 94, 36, 142); bot(d, k, 40, 186); arrow(d, k, 72, 186, 116, 186); rect(d, k, 128, 162, 218, 208); line(d, k, 140, 178, 204, 178, w=2); line(d, k, 140, 192, 184, 192, w=2)


def hold2(d, k):  # 8장 공부, 2장 숨김
    for i in range(8): page(d, k, 14 + i % 4 * 35, 44 + i // 4 * 74, 28, 56, BLUE, 3)
    line(d, k, 162, 24, 162, 216, w=2, f=GREY)
    for i in range(2):
        x, y = 184, 44 + i * 74; rect(d, k, x, y, x + 34, y + 56, GREY)
        d.arc(((x + 10) * k, (y + 14) * k, (x + 24) * k, (y + 32) * k), 180, 360, INK, 2 * k); rect(d, k, x + 7, y + 23, x + 27, y + 40)


def twins(d, k):  # 쌍둥이가 양쪽에
    rect(d, k, 12, 40, 148, 200); rect(d, k, 164, 40, 228, 200)
    fs = (BLUE, "white", SOFT)
    for i, f in enumerate(fs): tri(d, k, 44, 70 + i * 50, 15, f)
    for i in (1,): tri(d, k, 104, 70 + i * 50, 15, fs[i])
    tri(d, k, 196, 70, 15, BLUE); tri(d, k, 196, 170, 15, SOFT)
    for y in (70, 170): dash(d, k, 66, y + 2, 174, y + 2, w=4, f=RED)


def mem(d, k):  # 780 대 48
    line(d, k, 20, 214, 220, 214); rect(d, k, 40, 24, 104, 214); rect(d, k, 140, 214 - 190 * 48 / 780, 204, 214, BLUE)


def sixsteps(d, k):  # 날씨 3 + 더하기 2 + 답 1 = 6칸, 딱 맞는 울타리
    for i in range(6):
        x = 18 + i * 34; y = 172 - i * 22; rect(d, k, x, y, x + 34, 204, BLUE if i < 3 else SOFT if i < 5 else "white")
        cx = x + 17
        if i < 3: line(d, k, cx, y + 8, cx, y + 20, w=3, f=INK); dot(d, k, cx, y + 23, 4, RED)
        elif i < 5: line(d, k, cx - 7, y + 16, cx + 7, y + 16); line(d, k, cx, y + 9, cx, y + 23)
        else: tick(d, k, cx, y + 16, 8)
    line(d, k, 226, 24, 226, 204, w=6, f=RED)


# ── 3장: 레슨 7~9
def card4(d, k):  # 역할, 도구, 금지, 형식
    rect(d, k, 24, 24, 216, 216, w=3); line(d, k, 120, 24, 120, 216); line(d, k, 24, 120, 216, 120)
    dot(d, k, 72, 58, 14, BLUE); d.arc((46 * k, 76 * k, 98 * k, 132 * k), 180, 360, INK, 3 * k)
    line(d, k, 148, 94, 178, 62, w=8, f=DEEP); d.arc((168 * k, 40 * k, 200 * k, 72 * k), 0, 270, INK, 5 * k)
    d.ellipse((46 * k, 142 * k, 98 * k, 194 * k), "white", RED, 6 * k); line(d, k, 55, 151, 89, 185, w=6, f=RED)
    page(d, k, 148, 138, 42, 60, BLUE)


def lanes(d, k):  # 혼자 6칸, 셋이 2칸
    def b(x, y): rect(d, k, x, y, x + 32, y + 26, BLUE)
    for i in range(6): b(22 + i * 33, 34)
    line(d, k, 22, 78, 218, 78, w=2, f=GREY)
    for r in range(3):
        for i in range(2): b(22 + i * 33, 98 + r * 38)
    dash(d, k, 90, 92, 90, 208, w=3, f=DEEP)


def workers(d, k):  # 1, 3, 4, 6명: 일 + 조정
    line(d, k, 16, 214, 226, 214)
    for i, (n, a) in enumerate(((1, 60), (3, 20), (4, 15), (6, 10))):
        x = 26 + i * 52; u = 2.7; rect(d, k, x, 214 - a * u, x + 36, 214, BLUE); rect(d, k, x, 214 - (a + 5 * n) * u, x + 36, 214 - a * u, RED)


def fifteen(d, k):  # 1 대 15
    dot(d, k, 40, 120, 11, BLUE); line(d, k, 74, 60, 74, 180, w=2, f=GREY)
    for i in range(15): dot(d, k, 108 + i % 3 * 42, 40 + i // 3 * 40, 11, BLUE)


def cites5(d, k):  # 5편: 2편 확인, 1편 연도 틀림, 2편 없음
    for i in range(5):
        x = 10 + i * 46
        if i < 3: page(d, k, x, 60, 36, 70, BLUE if i < 2 else "white")
        else: d.rectangle((x * k, 60 * k, (x + 36) * k, 130 * k), "white", GREY, 2 * k); line(d, k, x + 8, 82, x + 28, 82, w=2, f=GREY); line(d, k, x + 8, 100, x + 28, 100, w=2, f=GREY)
        tick(d, k, x + 18, 166) if i < 2 else x_(d, k, x + 18, 166, 8)


def inventor(d, k):  # 발명자 칸: 사람은 되고 로봇은 안 된다
    line(d, k, 120, 24, 120, 216, w=2, f=GREY)
    for x in (62, 178): d.rounded_rectangle(((x - 40) * k, 30 * k, (x + 40) * k, 140 * k), 6 * k, "white", INK, 3 * k)
    smile(d, k, 62, 72, 22, True, BLUE); d.arc((34 * k, 98 * k, 90 * k, 170 * k), 180, 360, INK, 3 * k); d.rectangle((24 * k, 137 * k, 100 * k, 139 * k), "white"); line(d, k, 24, 140, 100, 140)
    bot(d, k, 178, 90, "white"); tick(d, k, 62, 182, 18); x_(d, k, 178, 182, 15)


def claims(d, k):  # 요소를 더할수록 좁아지는 땅
    for i, (r, f) in enumerate(((104, "white"), (80, SOFT), (54, BLUE), (24, "white"))): d.ellipse(((120 - r) * k, (120 - r) * k, (120 + r) * k, (120 + r) * k), f, INK, (5 if i == 2 else 2) * k)
    for x, y in ((120, 28), (62, 84)): x_(d, k, x, y, 8)  # 이미 공개된 것은 바깥 두 테두리에만


# ── 4장: 레슨 10~12
def shots(d, k):  # 4 : 3 : 3
    rect(d, k, 20, 44, 220, 84); x = 20
    for y in (96,): arrow(d, k, 120, 92, 120, 122)
    for i, n in enumerate((4, 3, 3)):
        w = n * 18; rect(d, k, x, 138, x + w, 190, BLUE)
        for j in range(1, n): line(d, k, x + j * 18, 178, x + j * 18, 190, w=2)
        x += w + 10


def onein4(d, k):
    for i in range(4):
        x, y = 22 + i % 2 * 104, 22 + i // 2 * 104; rect(d, k, x, y, x + 92, y + 92, BLUE if i == 3 else "white"); smile(d, k, x + 46, y + 42, 22, i == 3)
        (tick if i == 3 else x_)(d, k, x + 78, y + 78, 8)


def song(d, k):  # 4 8 8 8 8 4 마디
    x = 14
    for i, n in enumerate((4, 8, 8, 8, 8, 4)):
        w = n * 5.3; h = (40, 70, 110, 70, 110, 40)[i]; rect(d, k, x, 170 - h, x + w, 170, BLUE if i in (2, 4) else SOFT if i in (1, 3) else "white"); x += w
    line(d, k, 14, 190, 226, 190, w=2)
    for i in range(41): line(d, k, 14 + i * 5.3, 184 if i % 4 else 178, 14 + i * 5.3, 190, w=1)


def tests(d, k):  # 10개 중 6개, 8개
    for c, n in ((66, 6), (174, 8)):
        rect(d, k, c - 42, 16, c + 42, 224, w=3)
        for i in range(10):
            x, y = c - 18 + i % 2 * 36, 38 + i // 2 * 41; dot(d, k, x, y, 12, BLUE if i < n else "white")
            if i >= n: x_(d, k, x, y, 5)


def venn3(d, k):
    from PIL import ImageChops
    cs = ((84, 88), (156, 88), (120, 150)); r = 58; im = d._image; ms = []
    for x, y in cs:
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), 255); ms.append(m)
    im.paste(RED, mask=ImageChops.multiply(ImageChops.multiply(ms[0], ms[1]), ms[2]))
    for x, y in cs: d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), None, INK, 3 * k)
    d.arc((58 * k, 62 * k, 82 * k, 90 * k), 180, 360, INK, 3 * k); rect(d, k, 54, 76, 86, 100, BLUE)
    page(d, k, 160, 60, 26, 36, BLUE, 3); rect(d, k, 102, 166, 138, 190, BLUE); line(d, k, 102, 166, 120, 180, 138, 166, w=2)


def growing(d, k):  # 단계마다 다시 읽는 양
    line(d, k, 14, 210, 226, 210)
    for i in range(5):
        for j in range(i + 1): y = 210 - (j + 1) * 32; rect(d, k, 20 + i * 42, y, 54 + i * 42, y + 32, BLUE if j == i else "white")


# ── 5장: 레슨 13~15
def noise(d, k):  # 실습 값: 90% 남김, 10% 남김
    for y0, v in ((22, (-.08, .16, .88, .85, .65, .88, .35, .13)), (136, (-.25, .48, .10, .01, -.57, .12, 1.05, .40))):
        for i, a in enumerate(v):
            t = min(1, max(0, (a + .6) / 1.65)); c = tuple(round(p + (q - p) * t) for p, q in zip((59, 111, 181), (255, 255, 255)))
            rect(d, k, 16 + i * 26, y0, 42 + i * 26, y0 + 82, c)


def contrast(d, k):  # 큰 제목과 가는 본문
    rect(d, k, 30, 20, 210, 220); d.rectangle((48 * k, 44 * k, 180 * k, 76 * k), INK)
    for i in range(5): line(d, k, 48, 112 + i * 19, 190 if i < 4 else 130, 112 + i * 19, w=2, f="#777777")


def align(d, k):
    rect(d, k, 30, 20, 210, 220); dash(d, k, 62, 28, 62, 212, w=3, f=DEEP, n=14)
    for i, w in enumerate((110, 70, 124, 90)): rect(d, k, 62, 42 + i * 44, 62 + w, 66 + i * 44, BLUE)


def near(d, k):  # 안쪽 8, 바깥 24 / 안쪽 20, 바깥 9
    line(d, k, 120, 16, 120, 224, w=2, f=GREY)
    for x, a, b in ((22, 8, 24), (138, 20, 9)):
        y = 30
        for i in range(4):
            d.rectangle((x * k, y * k, (x + 50) * k, (y + 9) * k), DEEP); y += 9 + a; d.rectangle((x * k, y * k, (x + 80) * k, (y + 9) * k), BLUE); y += 9 + b


def onebox(d, k):  # 여덟 칸 가운데 하나만
    for i in range(8): x, y = 18 + i % 4 * 53, 62 + i // 4 * 62; rect(d, k, x, y, x + 45, y + 50, BLUE if i == 5 else "white")
    line(d, k, 118, 190, 96, 156, w=7, f=INK); line(d, k, 118, 190, 126, 202, w=7, f=RED)


def crop(d, k):  # 16:9 에서 9:16
    w, h = 208, 117; x, y = 16, 62; rect(d, k, x, y, x + w, y + h, GREY); c = h * 9 / 16
    rect(d, k, 120 - c / 2, y, 120 + c / 2, y + h, BLUE); frame(d, k, 120 - c / 2, y, 120 + c / 2, y + h); smile(d, k, 120, y + 50, 17); d.arc((98 * k, (y + 70) * k, 142 * k, (y + 130) * k), 180, 360, INK, 3 * k)
    for p in (62, 178): dash(d, k, p, y + 10, p, y + h - 10, w=2)


def cards5(d, k):
    marks = (lambda x, y: dot(d, k, x, y, 12, "white"), lambda x, y: tri(d, k, x, y, 11), lambda x, y: rect(d, k, x - 11, y - 11, x + 11, y + 11), lambda x, y: d.polygon([(x * k, (y - 13) * k), ((x + 13) * k, y * k), (x * k, (y + 13) * k), ((x - 13) * k, y * k)], "white", INK, 2 * k), lambda x, y: smile(d, k, x, y, 13))
    for i in range(5):
        x = 8 + i * 46; rect(d, k, x, 66, x + 40, 176, SOFT); rect(d, k, x, 66, x + 40, 86, DEEP); marks[i](x + 20, 120); line(d, k, x + 7, 154, x + 33, 154, w=2); line(d, k, x + 7, 164, x + 25, 164, w=2)


def ratio(d, k):  # 옅은 글자와 진한 글자
    for y, f in ((24, "#dddddd"), (126, "#1F3A5F")):
        rect(d, k, 24, y, 176, y + 90)
        for i, w in enumerate((116, 90, 104)): d.rectangle((40 * k, (y + 18 + i * 22) * k, (40 + w) * k, (y + 28 + i * 22) * k), f)
    x_(d, k, 204, 69, 9); tick(d, k, 204, 171, 11)


def band(d, k):  # 사진 위 어두운 띠
    rect(d, k, 20, 36, 220, 204, SOFT); dot(d, k, 180, 66, 13, "white"); d.polygon([(22 * k, 130 * k), (80 * k, 62 * k), (130 * k, 130 * k)], "white", INK, 2 * k)
    d.rectangle((22 * k, 130 * k, 218 * k, 180 * k), "#4a4a4a")
    for y, w in ((144, 140), (160, 100)): d.rectangle((40 * k, y * k, (40 + w) * k, (y + 8) * k), "white")


def raster(d, k):  # 계단 진 원과 매끈한 원
    s = 13
    for i in range(8):
        for j in range(8):
            if math.hypot(i - 3.5, j - 3.5) < 4: d.rectangle(((10 + i * s) * k, (68 + j * s) * k, (10 + i * s + s) * k, (68 + j * s + s) * k), BLUE, INK, k)
    line(d, k, 122, 40, 122, 200, w=2, f=GREY); dot(d, k, 180, 120, 48, BLUE)
    for a in (0, 90, 180, 270): x, y = 180 + 48 * math.cos(math.radians(a)), 120 + 48 * math.sin(math.radians(a)); rect(d, k, x - 4, y - 4, x + 4, y + 4)


# ── 6장: 레슨 16~18
def memos(d, k):  # 메모 1 -> 가, 메모 2·3 -> 나
    for i, y in enumerate((22, 96, 162)): page(d, k, 18, y, 60, 52, BLUE if i == 0 else SOFT, 3)
    arrow(d, k, 86, 48, 146, 48); arrow(d, k, 86, 122, 146, 146); arrow(d, k, 86, 188, 146, 164)
    rect(d, k, 158, 20, 222, 76, BLUE); rect(d, k, 158, 126, 222, 182, SOFT)


def token(d, k):  # 값 하나, 화면 셋
    rect(d, k, 98, 20, 142, 64, BLUE, 3)
    for x in (44, 120, 196):
        line(d, k, 120, 64, x, 104, w=2); d.rounded_rectangle(((x - 28) * k, 106 * k, (x + 28) * k, 216 * k), 7 * k, "white", INK, 3 * k)
        rect(d, k, x - 20, 118, x + 20, 136, BLUE); line(d, k, x - 18, 152, x + 18, 152, w=2); line(d, k, x - 18, 164, x + 8, 164, w=2); rect(d, k, x - 14, 184, x + 14, 202, BLUE)


def span(d, k):  # 0~100 막대 위 55~99
    for y, v in ((60, 55), (150, 99)):
        rect(d, k, 20, y, 220, y + 40); rect(d, k, 20, y, 20 + 2 * v, y + 40, BLUE)
        for i in range(5): dot(d, k, 34 + i * 20, y - 18, 7)


def outpaint(d, k):  # 가운데 45%만 원본
    w, h = 212, 212 * 9 / 16; x, y = 14, 60; c = w * .45; rect(d, k, x, y, x + w, y + h, SOFT)
    for i in range(9):
        for sx in ([x + 6 + i * 12] if i < 4 else [x + w - 54 + (i - 4) * 12]): line(d, k, sx, y + h - 6, sx + 8, y + 6, w=1, f=DEEP)
    rect(d, k, 120 - c / 2, y, 120 + c / 2, y + h, "white", 3); rect(d, k, 102, y + 40, 134, y + 84, BLUE); d.arc((126 * k, (y + 48) * k, 148 * k, (y + 74) * k), 270, 90, INK, 3 * k); line(d, k, 82, y + 86, 158, y + 86)
    arrow(d, k, 66, 200, 24, 200); arrow(d, k, 174, 200, 216, 200)


def edited(d, k):  # 배경만 바꾸랬는데 얼굴도 달라짐
    for x, bg in ((8, "white"), (134, BLUE)): rect(d, k, x, 62, x + 98, 182, bg, 3)
    arrow(d, k, 109, 122, 127, 122)
    for x, new in ((57, 0), (183, 1)):
        dot(d, k, x, 116, 29, "white"); d.arc(((x - 40) * k, 148 * k, (x + 40) * k, 216 * k), 192, 348, INK, 3 * k)
        for s in (-1, 1):
            dot(d, k, x + s * 11, 112, 2)
            if new: d.ellipse(((x + s * 11 - 9) * k, 103 * k, (x + s * 11 + 9) * k, 121 * k), None, RED, 3 * k)
        if new: line(d, k, x - 2, 112, x + 2, 112, w=3, f=RED); line(d, k, x - 9, 131, x + 9, 131, w=3, f=RED)
        else: d.arc(((x - 11) * k, 116 * k, (x + 11) * k, 136 * k), 20, 160, INK, 3 * k)


def order(d, k):  # 1,300 대 2,125 (파랑 = 5초 검사, 흰색 = 20초 검사)
    u = 200 / 2125
    for y, ps in ((54, ((500, BLUE), (800, "white"))), (146, ((2000, "white"), (125, BLUE)))):
        x = 20
        for v, f in ps: rect(d, k, x, y, x + v * u, y + 44, f); x += v * u


def upscale(d, k):  # 한 변 2.42배
    s = 62; b = s * 2.42; rect(d, k, 12, 200 - s, 12 + s, 200, BLUE); x = 232 - b + 4
    d.rectangle((x * k, (200 - b) * k, (x + b) * k, 200 * k), "white", INK, 3 * k); dash(d, k, x, 200 - s, x + s, 200 - s); dash(d, k, x + s, 200 - s, x + s, 200)


def hundred(d, k):  # 100칸 중 10칸
    for i in range(100): x, y = 20 + i % 10 * 20, 20 + i // 10 * 20; rect(d, k, x, y, x + 20, y + 20, DEEP if i < 10 else SOFT if i < 40 else "white", 1)
    frame(d, k, 18, 18, 222, 102, INK, 3)


def rubric(d, k):  # 5 5 5 5 1 과 최저선 3
    line(d, k, 16, 214, 226, 214)
    for i, v in enumerate((5, 5, 5, 5, 1)): rect(d, k, 22 + i * 41, 214 - v * 35, 54 + i * 41, 214, BLUE if v > 1 else RED)
    dash(d, k, 14, 109, 228, 109, w=4, f=INK, n=12)


DRAWN = {1: {3: margin, 5: doubt, 9: spinner, 10: temps, 11: three, 17: form4, 19: branch},
         2: {2: tenpairs, 4: pick1, 12: hold2, 13: twins, 15: mem, 23: sixsteps},
         3: {1: card4, 9: lanes, 14: workers, 15: fifteen, 17: cites5, 20: inventor, 22: claims},
         4: {1: shots, 5: onein4, 11: song, 17: tests, 19: venn3, 23: growing},
         5: {1: noise, 4: contrast, 5: align, 6: near, 12: onebox, 14: crop, 19: cards5, 20: ratio, 21: band, 22: raster},
         6: {1: memos, 3: token, 7: span, 9: outpaint, 12: edited, 13: order, 14: upscale, 15: hundred, 22: rubric}}

if __name__ == "__main__":
    for n, fs in DRAWN.items():
        S = list(cut(f"master-{n}"))
        for t in S:  # 칸 끝에 남은 회색 칸막이 선만 지운다
            g = t.convert("L")
            for y in [*range(10), *range(C - 10, C)]:
                if sum(120 < g.getpixel((x, y)) < 246 for x in range(C)) > C * .5: t.paste("white", (0, max(0, y - 1), C, min(C, y + 2)))
        for i, f in fs.items(): S[i] = draw(f)
        save(f"master-{n}", S)
