"""Keyword coverage: roadmap leaf -> lessons that mention keywords (count)."""
import re, json, sys, os
BOOKS = {"ai/aitools.html":"aitools","ai/algo.html":"algo","ai/apps.html":"apps","ai/basic.html":"basic",
 "ai/cert.html":"cert","ai/defect.html":"defect","ai/dl.html":"dl","ai/forecast.html":"forecast","ai/llm.html":"llm",
 "ai/math.html":"math","ai/ml.html":"ml","ai/mlops.html":"mlops","ai/ontology.html":"ontology","ai/python.html":"python",
 "ai/rag.html":"rag","ai/robot.html":"robot","ai-master/ai-master.html":"master","cuda/index.html":"cuda","ai-dlc/ai-dlc.html":"aidlc"}
R = "D:/0.study/"
les = {}
for p, b in BOOKS.items():
    s = open(R+p, encoding="utf-8").read()
    for m in re.finditer(r'<section class="lesson" id="(l\d+)">(.*?)</section>', s, re.S):
        t = re.sub(r"<[^>]+>", " ", m.group(2)); les[f"{b}#{m.group(1)}"] = t.lower()
kw = json.load(open(sys.argv[1], encoding="utf-8"))
out = {}
for leaf, words in kw.items():
    sc = []
    for k, t in les.items():
        n = sum(t.count(w.lower()) for w in words)
        if n: sc.append((n, k))
    sc.sort(reverse=True)
    out[leaf] = sc[:5]
    print(leaf, "|", " ".join(f"{k}:{n}" for n, k in sc[:5]) or "NONE")
