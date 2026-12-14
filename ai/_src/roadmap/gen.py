"""roadmap.json -> D:/0.study/ai/roadmap.html + _src/roadmap/MAP.md (curriculum record).

Usage: python D:/0.study/ai/_src/roadmap/gen.py
Checks every lesson ref exists (WARN otherwise). Lesson titles come from the built books.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
AI = os.path.dirname(os.path.dirname(HERE))
ROOT = os.path.dirname(AI)
EXT_LOCAL = {"master": "ai-master/ai-master.html", "cuda": "cuda/index.html"}
data = json.load(open(os.path.join(HERE, "roadmap.json"), encoding="utf-8"))
books = data["books"]
warn = 0


def titles(slug):
    if slug in EXT_LOCAL:
        p = os.path.join(ROOT, EXT_LOCAL[slug])
    else:
        p = os.path.join(AI, books[slug][0])
    if not os.path.exists(p):
        return None
    s = open(p, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r'<section class="lesson" id="(l\d+)">.*?<h2[^>]*>(.*?)</h2>', s, re.S):
        out[m.group(1)] = re.sub(r"<[^>]+>", "", m.group(2)).strip()
    return out


T = {b: titles(b) for b in books}


def ref(r):
    global warn
    b, l = r.split("#")
    if b not in books:
        print("WARN unknown book", r); warn += 1
        return None
    t = (T[b] or {}).get(l)
    if T[b] is not None and t is None:
        print("WARN missing lesson", r); warn += 1
    if T[b] is None:
        print("PENDING book not built:", r)
    f, name = books[b][0], books[b][1]
    ext = len(books[b]) > 2 and books[b][2] == "ext"
    href = f if ext else f"{f}#{l}"
    return dict(b=b, l=l, n=int(l[1:]), href=href, ext=ext, book=name, title=t or "(작성 중)",
                new=len(books[b]) > 2 and books[b][2] == "new")


def a(x, cls):
    e = html.escape
    tgt = ' target="_blank" rel="noopener"' if x["ext"] else ""
    tag = '<span class="nw">새</span>' if x["new"] else ""
    ck = "" if x["ext"] else f' data-k="ai-{x["b"]}-study-v1" data-l="{x["l"]}"'
    return (f'<a class="{cls}" href="{e(x["href"])}"{tgt}{ck}>{tag}<span class="bk">{e(x["book"])} {x["n"]}</span>'
            f'<span class="lt">{e(x["title"])}</span><span class="ck" aria-hidden="true"></span></a>')


parts, md = [], ["# AI 엔지니어링 로드맵 — 레슨 매핑 (자동 생성: gen.py)", ""]
n_items = n_new = 0
for ch in data["chapters"]:
    rows = []
    md += [f"## {ch['no']}. {ch['title']}"]
    for it in ch["items"]:
        n_items += 1; n_new += bool(it.get("new"))
        mains = [x for x in map(ref, it["main"]) if x]
        mores = [x for x in map(ref, it.get("more", [])) if x]
        note = f'<p class="nt">{html.escape(it["note"])}</p>' if it.get("note") else ""
        more = ('<div class="more"><span class="ml">선택 심화</span>' + "".join(a(x, "lk sub") for x in mores) + "</div>") if mores else ""
        rows.append(f'<li class="it"><div class="nm">{html.escape(it["name"])}</div>'
                    + "".join(a(x, "lk") for x in mains) + more + note + "</li>")
        fm = lambda xs: ", ".join(f'{x["b"]}#{x["l"]} {x["title"]}' for x in xs)
        md.append(f"- **{it['name']}**{' (새)' if it.get('new') else ''}: {fm(mains)}"
                  + (f" | 선택: {fm(mores)}" if mores else "") + (f" | {it['note']}" if it.get("note") else ""))
    dual = ""
    if ch.get("practice"):
        x = ref(ch["practice"])
        dual += '<div class="dual"><span class="dl">실무 결과물</span>' + a(x, "lk") + "</div>"
        md.append(f"- 실무 결과물: {x['b']}#{x['l']} {x['title']}")
    if ch.get("certs"):
        chips = "".join(f'<a class="cc" href="{html.escape(ref(r)["href"])}">{html.escape(n)}</a>' for n, r in ch["certs"])
        dual += f'<div class="dual"><span class="dl">자격증 연결</span><div class="ccs">{chips}</div></div>'
        md.append("- 자격증: " + ", ".join(n for n, _ in ch["certs"]))
    md.append("")
    parts.append(f'<details class="ch" id="ch{ch["no"]}"><summary><span class="no">{ch["no"]}</span>'
                 f'<span class="ct">{html.escape(ch["title"])}</span><span class="cp"></span></summary>'
                 f'<ol class="its">{"".join(rows)}</ol>{dual}</details>')

ph = "".join(f'<li><b>{html.escape(t)}</b>자격증: {html.escape(c)}<br>{html.escape(r)}</li>' for t, c, r in data.get("phases", []))
md += ["## 실무 + 자격증 4단계"] + [f"- {t}: {c} / {r}" for t, c, r in data.get("phases", [])] + [""]

el = []
md += ["## 로드맵 밖 선택 과목"]
for b, why in data["electives"]:
    f, name = books[b][0], books[b][1]
    ext = len(books[b]) > 2 and books[b][2] == "ext"
    tgt = ' target="_blank" rel="noopener"' if ext else ""
    el.append(f'<li><a href="{html.escape(f)}"{tgt}>{html.escape(name)}</a> · {html.escape(why)}</li>')
    md.append(f"- {name}: {why}")

head = open(os.path.join(AI, "index.html"), encoding="utf-8").read()
style = re.search(r"<style>(.*?)</style>", head, re.S).group(1)
css = style + """
.lg{font-size:13.5px;color:var(--muted);margin:0 0 14px}
.bar{height:8px;background:var(--line);border-radius:99px;overflow:hidden;margin:6px 0 2px}
.bar i{display:block;height:100%;width:0;background:var(--ml)}
details.ch{background:var(--surface);border:1px solid var(--line);border-radius:14px;margin:10px 0;overflow:hidden}
details.ch>summary{list-style:none;cursor:pointer;display:flex;gap:10px;align-items:center;padding:13px 14px;font-weight:700}
details.ch>summary::-webkit-details-marker{display:none}
details.ch>summary:focus-visible{outline:3px solid var(--ml);outline-offset:-3px}
.no{font-family:"IBM Plex Mono",monospace;font-size:13px;color:var(--ml);min-width:22px}
.ct{flex:1}
.cp{font-size:12.5px;color:var(--muted);font-weight:400}
ol.its{list-style:none;margin:0;padding:0 12px 12px}
li.it{border-top:1px solid var(--line);padding:10px 2px}
.nm{font-weight:700;font-size:15px;margin-bottom:6px}
a.lk{display:flex;gap:8px;align-items:baseline;text-decoration:none;color:var(--ink);padding:7px 10px;border-radius:9px;background:var(--bg);margin:4px 0;min-height:40px;font-size:14.5px}
a.lk:focus-visible{outline:3px solid var(--ml)}
a.lk.sub{background:transparent;border:1px dashed var(--line);color:var(--muted);font-size:13.5px}
.bk{font-family:"IBM Plex Mono",monospace;font-size:11.5px;color:var(--muted);white-space:nowrap}
.lt{flex:1}
.nw{font-size:11px;font-weight:700;color:#fff;background:var(--llm);border-radius:6px;padding:1px 6px}
.ck{min-width:16px;color:var(--ml);font-weight:700}
a.lk.done .ck::after{content:"\\2713"}
a.lk.done .lt{color:var(--muted)}
.more{margin-top:4px}
.ml{font-size:12px;color:var(--muted)}
.nt{font-size:13px;margin:6px 0 0}
.dual{border-top:1px solid var(--line);padding:10px 14px 12px}
.dl{display:block;font-size:12px;font-weight:700;color:var(--muted);margin-bottom:4px}
.ccs{display:flex;flex-wrap:wrap;gap:6px}
a.cc{font-size:13px;text-decoration:none;color:var(--cert);border:1px solid var(--cert);border-radius:99px;padding:4px 10px;min-height:32px;display:inline-flex;align-items:center}
ol.ph{margin:0;padding-left:1.2em;color:var(--muted);font-size:14px}
ol.ph li{margin:6px 0}
ol.ph b{display:block;color:var(--ink)}
ul.el{padding-left:1.1em;color:var(--muted);font-size:14.5px}
ul.el a{color:var(--ink);font-weight:700}
"""
js = """
(function(){
  var cache={};
  function st(k){ if(!(k in cache)){ try{cache[k]=JSON.parse(localStorage.getItem(k)||'{}');}catch(e){cache[k]={};} } return cache[k]; }
  var all=0,done=0;
  document.querySelectorAll('details.ch').forEach(function(d){
    var seen={},a=0,b=0;
    d.querySelectorAll('a.lk:not(.sub)[data-k]').forEach(function(x){
      var id=x.dataset.k+x.dataset.l; var ok=!!st(x.dataset.k)[x.dataset.l];
      if(ok) x.classList.add('done');
      if(!seen[id]){ seen[id]=1; a++; if(ok) b++; }
    });
    d.querySelectorAll('a.lk.sub[data-k]').forEach(function(x){ if(st(x.dataset.k)[x.dataset.l]) x.classList.add('done'); });
    d.querySelector('.cp').textContent = a ? (b+'/'+a) : '';
    all+=a; done+=b;
  });
  var p=document.getElementById('pg'); if(p) p.textContent=done+' / '+all+' 레슨 완료 (주 레슨 기준)';
  var i=document.querySelector('.bar i'); if(i&&all) i.style.width=(100*done/all)+'%';
  var h=location.hash; if(h){ var d=document.querySelector(h); if(d&&d.tagName==='DETAILS') d.open=true; }
})();
"""
page = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>AI 엔지니어링 로드맵</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>{css}</style>
</head>
<body>
<main>
<p><a href="index.html">← 학습서 목록</a></p>
<h1>AI 엔지니어링 로드맵</h1>
<p>18장 {n_items}개 항목을 학습서 레슨에 하나씩 이었습니다. 같은 내용이 여러 책에 있으면 <b>주 레슨</b> 하나만 고르고, 나머지는 점선의 <b>선택 심화</b>로 두었습니다. <span class="nw">새</span> 표시는 이 로드맵을 위해 새로 쓴 레슨입니다.</p>
<p class="lg">순서: 00 → 18. 장을 누르면 펼쳐집니다. 완료 표시(✓)는 이 묶음의 학습서에서 누른 '완료'를 그대로 읽습니다. 바깥 학습서(활용 마스터·CUDA)는 새 창으로 열리고 완료 표시가 없습니다.</p>
<div class="path"><b>실무 + 자격증 4단계</b><ol class="ph">{ph}</ol><p>장마다 끝에 '실무 결과물'(직접 만들 것)과 '자격증 연결'(그 장이 나오는 시험)이 있습니다. 시험 범위·일정은 공식 안내로 확인하세요.</p></div>
<div class="bar"><i></i></div><p class="lg" id="pg"></p>
{''.join(parts)}
<h2>로드맵 밖 선택 과목</h2>
<ul class="el">{''.join(el)}</ul>
<footer>매핑 원본: _src/roadmap/roadmap.json · 2026-11-30 작성. 하루 1레슨이면 주 레슨 기준 약 반년.</footer>
</main>
<script>{js}</script>
</body>
</html>
"""
open(os.path.join(AI, "roadmap.html"), "w", encoding="utf-8", newline="\n").write(page)
open(os.path.join(HERE, "MAP.md"), "w", encoding="utf-8", newline="\n").write("\n".join(md) + "\n")
print(f"items {n_items}, new {n_new}, warn {warn}")
sys.exit(1 if warn else 0)
