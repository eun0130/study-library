"""Concatenate parts of one study book, assemble, and run extra checks.

Usage: python D:/0.study/ai/_src/build.py <slug>
Parts: D:/0.study/ai/_src/<slug>/*.html, concatenated in filename order.
"""
import glob, os, re, subprocess, sys

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
ASM = os.path.expanduser("~/.claude/skills/study-artifact/scripts/assemble.py")

BOOKS = {
    "basic":  ("AI 기초 산수 완전 정복", "자릿값·사칙연산·분수·거듭제곱·어림·방정식·기울기·로그·평균을 AI 관점으로", "#9c4a12", "#f0a06a"),
    "math":   ("AI 수학 완전 정복", "함수·선형대수·미적분·확률통계·정보이론·최적화를 AI 관점으로", "#1c5aa0", "#6aa5ec"),
    "python": ("AI 파이썬 완전 정복", "파이썬 문법부터 NumPy·Pandas·SQL·PyTorch까지", "#2c6a1e", "#8fcf7a"),
    "algo":   ("AI 알고리즘 완전 정복", "자료구조·복잡도·그래프·DP·탐색·근사 최근접", "#8a4b00", "#e3b062"),
    "ml":     ("머신러닝 완전 정복", "회귀·분류·앙상블·비지도·평가·해석가능성", "#0d6a6a", "#55c4bd"),
    "dl":     ("딥러닝 완전 정복", "신경망·역전파·CNN·RNN·Transformer·생성모델", "#7437a6", "#c79bf0"),
    "llm":    ("LLM 생성형AI 완전 정복", "토큰화·임베딩·프롬프트·RAG·파인튜닝·에이전트", "#a3361d", "#f09a85"),
    "apps":   ("비전 강화학습 완전 정복", "컴퓨터비전·강화학습·음성·추천·자율주행 응용", "#4a55a8", "#a9b2f2"),
    "mlops":  ("MLOps 책임AI 완전 정복", "데이터·클라우드·배포·모니터링·보안·규제", "#4d5b66", "#a9bccb"),
    "ontology": ("온톨로지 완전 정복", "RDF·RDFS·SPARQL·OWL·추론·SHACL·지식 그래프·LLM 결합", "#5f6b12", "#c9d46a"),
    "robot":  ("AI 로봇 완전 정복", "센서·운동학·제어·SLAM·경로 계획·ROS 2·조작·로봇 학습·피지컬 AI·안전", "#0f5f86", "#6cc3ea"),
    "defect": ("결함 예측 실전", "결함 예측 모델 제작·평가·불균형·알고리즘 비교·튜닝·해석과 LLM LoRA·QLoRA 학습", "#1d6b4a", "#6fd3a6"),
    "forecast": ("업무 예측 실전", "수요·재고·고객 이탈·설비 고장·납기·가격·인력·품질 예측을 실습으로, 비용 기반 결정과 운영까지", "#7a4a00", "#e8b25c"),
    "cert":   ("AI 자격증 완전 정복", "국내·외 AI 자격증 지도와 유형별 예상문제", "#9a1f5a", "#f08fc0"),
    "devbase": ("AI 개발 환경 완전 정복", "명령줄·Git·GitHub·Jupyter·웹 API·이산수학·객체지향 설계", "#3d5a1a", "#a3d36e"),
    "dataeng": ("데이터 엔지니어링 완전 정복", "수집·정제·전처리·ETL/ELT·오케스트레이션·웨어하우스·피처", "#0a5c7a", "#5ec2e6"),
    "llmeng": ("LLM 엔지니어링 완전 정복", "프레임워크·GPT 내부·컨텍스트·오픈 LLM·Hugging Face·양자화·Ollama·vLLM·생성 미디어", "#8a2d4a", "#f08aa8"),
    "agenteng": ("에이전트 공학 완전 정복", "에이전트 패턴·계획·메모리·LangChain·LangGraph·LlamaIndex·벡터 DB·오케스트레이션·평가", "#5a3f9a", "#b8a2f0"),
    "aiback": ("AI 백엔드·인프라 완전 정복", "REST·FastAPI·스트리밍·인증·큐·Docker·Kubernetes·분산 학습·MLflow·관측 가능성", "#6a4a12", "#e0b46a"),
    "report": ("데이터 보고서 실전", "Excel·Jira·Splunk 데이터로 통계·결함 지표·예측을 임원이 칭찬하는 한 장 보고서로", "#234a8a", "#8fb4f2"),
    "aisec": ("AI 보안·실전 프로젝트 완전 정복", "위협 모델링·인젝션 방어·가드레일·레드팀·프라이버시와 캡스톤 5개", "#9a2a22", "#f2928a"),
}


def main():
    slug = sys.argv[1]
    title, desc, light, dark = BOOKS[slug]
    parts = sorted(glob.glob(os.path.join(SRC, slug, "*.html")))
    if not parts:
        sys.exit(f"no parts in {os.path.join(SRC, slug)}")
    body = "\n".join(open(p, encoding="utf-8").read() for p in parts)
    bpath = os.path.join(SRC, slug + ".body.html")
    with open(bpath, "w", encoding="utf-8", newline="\n") as f:
        f.write(body)
    out = os.path.join(OUT, slug + ".html")
    r = subprocess.run([sys.executable, ASM, bpath, out, "--title", title, "--desc", desc,
                        "--key", f"ai-{slug}-study-v1", "--accent", light, dark,
                        "--extra-css", os.path.join(SRC, "extra.css")],
                       capture_output=True, text=True, encoding="utf-8")
    print(r.stdout, r.stderr)
    bad = r.returncode != 0

    # extra checks
    for m in re.finditer(r'<section class="lesson" id="(l\d+)">(.*?)</section>', body, re.S):
        lid, s = m.group(1), m.group(2)
        nq = s.count('<div class="quiz">')
        need = 5 if slug == "cert" else 4
        if nq < need:
            print(f"WARN {lid}: {nq} quizzes (need {need})"); bad = True
        for o in re.findall(r'<button class="opt"[^>]*>', s):
            if "data-ok" not in o and "data-why=" not in o:
                print(f"WARN {lid}: wrong option without data-why: {o[:80]}"); bad = True
        for o in re.findall(r'data-why="([^"]*)"', s):
            if len(o) < 25:
                print(f"WARN {lid}: data-why too short: {o}"); bad = True
        for lab in ("왜 필요할까?", "비유", "더 공부할 것", "자격증 연결"):
            if lab not in s:
                print(f"WARN {lid}: missing block '{lab}'"); bad = True
        for lab, pat in (("오프닝 훅", 'class="hook"'), ("꼬리에 꼬리를 무는 역사", 'class="chain"'),
                         ("실제 사례", 'class="case"'), ("출처(.src)", 'class="src"'), ("외우는 법", 'class="memo"'),
                         ("쉬운 예시", 'class="ex"'), ("따라 하는 실습", 'class="practice"'),
                         ("실습 단계(ol.steps)", 'class="steps"'), ("바꿔 보기(.try)", 'class="try"')):
            if pat not in s or (lab in ("꼬리에 꼬리를 무는 역사", "실제 사례", "외우는 법", "쉬운 예시", "따라 하는 실습") and lab not in s):
                print(f"WARN {lid}: missing '{lab}'"); bad = True
        if s.count("<li><b>", s.find('class="chain"'), s.find("</ol>", s.find('class="chain"'))) < 3 and 'class="chain"' in s:
            print(f"WARN {lid}: history chain needs 3+ links"); bad = True
        if 'class="mission"' not in s:
            print(f"WARN {lid}: missing mission"); bad = True
        if 'done-btn' not in s:
            print(f"WARN {lid}: missing done-btn"); bad = True
    if re.search(r'<pre class="code">(?:(?!</pre>).)*<(?!/?code)[a-zA-Z]', body, re.S):
        print("WARN unescaped '<' inside pre.code (use &lt;)"); bad = True
    if "\u2014" in body:
        print("NOTE em dash found; prefer plain punctuation")
    # 그림 요약 + 내용 보완 (docs/comic-design.md)
    comic = os.path.join(SRC, "comic", slug + ".py")
    if os.path.exists(comic):
        r = subprocess.run([sys.executable, os.path.join(os.path.dirname(ASM), "comickit.py"), out, comic],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(r.stdout, r.stderr)
        bad = bad or r.returncode != 0
    print("RESULT", "FAIL" if bad else "OK", os.path.getsize(out) // 1024, "KB")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
