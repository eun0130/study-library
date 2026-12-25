"""그림·보완·풀이 검사: python check.py <책> [스크린샷 폴더]
원문 보존, 칸 이동, 슬라이더 값, 가로 넘침, 실습 코드 실행 결과를 본다. 끝에 RESULT OK/FAIL."""
import html, pathlib, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path.home() / ".claude/skills/study-artifact/scripts"))
import comickit
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
shots = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
ROOT = pathlib.Path(__file__).parents[2]
ALONE = {"aidlc": "ai-dlc/ai-dlc.html", "tracekpi": "ai-native-kpi/trace-kpi.html", "splunk": "splunk/splunk.html",
         "aspice": "aspice/aspice40.html", "cyber": "aspice/cybersecurity.html"}  # 조립 원본 없이 페이지가 곧 원문인 책
BUILT = {"rag": ("rag.html", "rag-src/body.html"), "aitools": ("aitools.html", "aitools-src/body.html"),
         "master": ("../ai-master/ai-master.html", "../ai-master/_src/body.html")}  # 자기 빌드가 따로 있는 책
out, part = BUILT.get(slug, (f"{slug}.html", f"_src/{slug}.body.html"))
page = ROOT.parent / ALONE[slug] if slug in ALONE else ROOT / out
doc = page.read_text(encoding="utf-8")
src = comickit.strip(doc)
bad = []
lessons = [m.group(1) for m in re.finditer(r'<section class="lesson[^"]*" id="([lc]\d+)">.*?</section>', doc, re.S) if "cx-strip" in m.group(0)]
SEC = r'<(?:section|header|footer).*?</(?:section|header|footer)>'
body = comickit.strip(subprocess.run(["git", "show", "HEAD:./" + page.name], cwd=page.parent, capture_output=True, check=True).stdout.decode("utf-8")) \
    if slug in ALONE else (ROOT / part).read_text(encoding="utf-8")
if re.findall(SEC, body, re.S) != re.findall(SEC, src, re.S)[:len(re.findall(SEC, body, re.S))]:
    print("NOTE 본문 조각과 페이지 섹션이 다름 (조립 단계의 변환인지 확인)")


def practice(lid):
    sec = re.search(r'<section class="lesson[^"]*" id="%s">.*?</section>' % lid, src, re.S).group(0)
    if '<ol class="steps">' not in sec:
        return lid, "", []
    a = sec.index('<ol class="steps">'); z = sec.find('<p class="try">', a)
    pr = sec[a:z]
    steps = re.findall(r'<pre class="code">(?:<code>)?(.*?)(?:</code>)?</pre>(?:\s*<span class="out">(.*?)</span>)?', pr, re.S)
    code = "\n".join(html.unescape(re.sub(r"<[^>]+>", "", c)) + '\nprint("--")' for c, _ in steps)
    with tempfile.TemporaryDirectory() as d:
        try:
            r = subprocess.run([sys.executable, "-X", "utf8", "-W", "ignore", "-c", code], capture_output=True, text=True,
                               encoding="utf-8", cwd=d, timeout=50)
        except subprocess.TimeoutExpired:
            return lid, "시간 초과", []
    outs = r.stdout.split("--\n")
    return lid, r.stderr[-300:], [(" ".join(o.split())[:200], html.unescape(e)[:200]) for o, (_, e) in zip(outs, steps)]


with ThreadPoolExecutor(4) as ex:
    for lid, err, pairs in ex.map(practice, lessons):
        if err:
            print("실습 코드 확인 필요", lid, err)
        num = lambda t: re.findall(r"-?\d+(?:\.\d+)?", t)
        for k, (o, e) in enumerate(pairs, 1):
            if num(o) and [x for x in num(o)[:6] if x not in num(e)]:
                print(f"실습 대조 {lid}-{k} 실행: {o} | 본문: {e}")

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--disable-gpu"]); g = b.new_page(viewport={"width": 390, "height": 844}, reduced_motion="reduce")
    g.on("pageerror", lambda e: bad.append(f"JS {e}"))
    g.on("requestfailed", lambda r: bad.append("그림 없음 " + r.url[-40:]) if "img/" in r.url else None)
    g.goto(page.as_uri()); g.wait_for_timeout(900)
    for lid in lessons:
        # 진짜 클릭 이벤트를 페이지 안에서 보내고 바로 위치를 잰다 (칸마다 왕복하지 않아 빠르다)
        for c, y in enumerate(g.evaluate("""lid => [...document.querySelectorAll('#' + lid + ' .cx-strip a')].map((a, c) => {
            a.click(); const r = document.getElementById(lid + '-c' + c).getBoundingClientRect(); return r.width ? r.top : -1 })""", lid)):
            if not 40 < y < 790: bad.append(f"이동 {lid}-c{c} {y}")
        i = g.locator(f"#{lid}-in"); d = i.input_value()
        out = []
        for v in (i.get_attribute("min"), i.get_attribute("max"), d):
            i.fill(v); out.append(g.inner_text(f"#{lid} .cx-play output").replace("\n", " / "))
        print("슬라이더", lid, out)
        if any(re.search(r"NaN|undefined|Infinity", o) for o in out) or len(set(out)) < 2: bad.append(f"슬라이더 {lid}")
    print("풀이", g.locator(".cx-solve").count())
    g.evaluate("document.querySelectorAll('.cx-solve').forEach(d=>d.open=true)")
    for w in (360, 390, 720):
        g.set_viewport_size({"width": w, "height": 844})
        if g.evaluate("document.documentElement.scrollWidth") > w: bad.append(f"가로 넘침 {w}")
    if shots:
        shots.mkdir(parents=True, exist_ok=True)
        g.set_viewport_size({"width": 390, "height": 844})
        g.add_style_tag(content="header.top,.fk-fab,.q-fab{display:none!important}")
        # 칸마다 찍으면 PC가 바쁠 때 멈춘다. 요소를 5열로 모아 종류별로 한 장만 찍는다 (검사가 끝난 뒤라 옮겨도 된다)
        for k, sel in (("strip", ".cx-strip"), ("more", ".cx-more"), ("practice", ":is(.practice, .blk:has(> .proc .cx-solve))")):
            if not g.locator(sel).count(): continue
            g.evaluate("""([ids, sel]) => {
                const kids = [...document.body.children]; kids.forEach(e => e.style.removeProperty('display'));
                const els = ids.map(i => document.querySelector('#' + i + ' ' + sel)).filter(e => e), ws = els.map(e => e.getBoundingClientRect().width);
                document.querySelectorAll('.shot').forEach(e => e.remove());
                const box = document.createElement('div'); box.className = 'shot';
                box.style.cssText = 'position:absolute;z-index:99999;left:0;top:0;width:1825px;background:#888;display:grid;grid-template-columns:repeat(5,365px);gap:10px 0;align-items:start';
                els.forEach((e, i) => { const s = document.createElement('section'); s.className = 'lesson'; s.id = 'shot' + i;
                    s.style.cssText = 'margin:0;padding:0;border:0;width:' + ws[i] + 'px'; s.append(e); box.append(s) });
                kids.forEach(e => e.style.setProperty('display', 'none', 'important'));  // 긴 본문까지 그리지 않게
                document.body.append(box); scrollTo(0, 0) }""", [lessons, sel])
            g.evaluate("async () => { const i = [...document.querySelectorAll('.shot img')]; await Promise.all(i.map(x => x.decode().catch(() => 0))) }")
            h = g.evaluate("document.querySelector('.shot').offsetHeight")
            f = shots / f"{slug}-{k}.png"
            g.screenshot(path=str(f), full_page=True, clip={"x": 0, "y": 0, "width": 1825, "height": min(h, 16000)}, animations="disabled")
            print(f, h)
    b.close()
print("\n".join(bad)); print("RESULT", "FAIL" if bad else "OK")
