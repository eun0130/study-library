"""Add roadmap entry + new-book cards to D:/0.study/ai/index.html (idempotent), refresh book/lesson counts."""
import glob, os, re

AI = "D:/0.study/ai"
p = os.path.join(AI, "index.html")
s = open(p, encoding="utf-8").read()

ROAD = ('<div class="path"><b>★ AI 엔지니어링 로드맵 (18장)</b><p>수학부터 실전 프로젝트까지 18장 순서로 '
        '모든 책의 레슨을 이었습니다. 겹치는 내용은 하나만 고르고, 빈 곳은 새 책 6권으로 채웠습니다. '
        '<a href="roadmap.html">로드맵 열기 →</a></p></div>\n')
NEW = [("devbase", "python", "DEV ENVIRONMENT", "AI 개발 환경", "명령줄·셸, Git·GitHub, Jupyter, 웹 API 부르기, 이산수학, 객체지향 설계, 재현 가능한 프로젝트 폴더"),
       ("dataeng", "mlops", "DATA ENGINEERING", "데이터 엔지니어링", "수집·스크래핑, 정제·데이터 계약, ETL·ELT 직접 짜기, 오케스트레이션, 웨어하우스·DuckDB, 피처, LLM 데이터 파이프라인"),
       ("llmeng", "llm", "LLM ENGINEERING", "LLM 엔지니어링", "PyTorch·TensorFlow·JAX, GPT 내부, 컨텍스트 윈도우, 오픈 LLM, Hugging Face, 분류·NER, 양자화, Ollama, vLLM, 생성 미디어"),
       ("agenteng", "dl", "AGENT ENGINEERING", "에이전트 공학", "에이전트 패턴, 계획·추론, 메모리, LangChain, LangGraph, LlamaIndex, 벡터 DB 원리와 비교, 오케스트레이션, 평가"),
       ("aiback", "algo", "AI BACKEND · INFRA", "AI 백엔드·인프라", "REST, FastAPI, 스트리밍, 인증, 큐, Docker, Kubernetes, 분산 학습·Ray, MLflow·DVC, CI/CD·관측 가능성"),
       ("aisec", "cert", "AI SECURITY · PROJECTS", "AI 보안·실전 프로젝트", "위협 모델링, 인젝션 방어, 가드레일, 레드팀, 프라이버시와 캡스톤 5개(챗봇·RAG·코딩·추천·리서치 에이전트)"),
       ("report", "ml", "DATA REPORTING", "데이터 보고서 실전", "회사 데이터 지도, Excel·Jira·Splunk 에서 숫자 뽑기, 원천 합치기, 보고서용 통계, 품질·결함 지표, 예측을 보고서에, 차트, 임원 한 장 보고서, 주간 보고 자동화")]

if 'href="roadmap.html"' not in s:
    s = s.replace('<div class="path"><b>추천 순서</b>', ROAD + '<div class="path"><b>추천 순서</b>', 1)

cards = []
for i, (slug, col, k, t, d) in enumerate(NEW, 16):
    f = os.path.join(AI, slug + ".html")
    if not os.path.exists(f):
        continue
    n = len(re.findall(r'<section class="lesson" id="l\d+"', open(f, encoding="utf-8").read()))
    cards.append(f'<a class="card" style="--c:var(--{col})" href="{slug}.html"><div class="k">{i} · {k} · {n} LESSONS</div>'
                 f'<div class="t">{t}</div><div class="d">{d}</div></a>')
sec = ('<!--roadmap-new-->\n<h2>9부 · AI 엔지니어링 로드맵 보강</h2>\n<p>18장 로드맵의 빈 곳을 채운 책. 기존 레슨은 다시 설명하지 않고 링크로 잇습니다.</p>\n'
       + "\n".join(cards) + "\n<!--/roadmap-new-->\n")
if "<!--roadmap-new-->" in s:
    s = re.sub(r"<!--roadmap-new-->.*?<!--/roadmap-new-->\n", lambda m: sec, s, flags=re.S)
else:
    s = s.replace("<footer>", sec + "<footer>", 1)

books = [b for b in glob.glob(os.path.join(AI, "*.html")) if os.path.basename(b) not in ("index.html", "roadmap.html")]
total = sum(len(re.findall(r'<section class="lesson" id="l\d+"', open(b, encoding="utf-8").read())) for b in books)
s = re.sub(r"\d+권, \d+레슨", f"{len(books)}권, {total}레슨", s, count=1)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print(len(books), "books", total, "lessons", len(cards), "new cards")
