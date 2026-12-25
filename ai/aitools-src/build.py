from pathlib import Path
import subprocess, sys

ROOT = Path(__file__).resolve().parent
titles = [
    'AI 도구 지도와 고르는 법', '채팅 앱 뒤에서 일어나는 일',
    '도구 호출의 메시지 흐름', 'MCP란 무엇인가',
    'MCP 동작 원리: 메시지와 수명주기', 'MCP 서버 만들고 연결하기',
    '코딩 AI 도구의 작동 방식', 'AI 활용 사례 ①: 일·학습·글·데이터',
    'AI 활용 사례 ②: 개발·자동화·멀티모달', '핵심 개발자들의 실천 사례',
    '도구 시대의 보안과 신뢰',
    'LLM별 기능 지도: Claude·GPT·Gemini·Grok·오픈 모델',
    '여러 LLM 나눠 쓰기: 작업별 조합 레시피',
    '캡스톤: 나만의 AI 작업 흐름 설계',
]
levels = [1, 1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 5, 5, 6]
N = len(titles)
toc = ''.join(f'<li><a href="#l{i}"><span class="lvd">L{lv}</span>{t}</a></li>\n'
              for i, (t, lv) in enumerate(zip(titles, levels), 1))
head = f'''<header class="top"><div class="wrap">
<a class="back" href="index.html" aria-label="학습서 목록">←</a>
<span class="name">AI 도구·MCP 완전 정복</span>
<span class="prog"><span class="bar"><i id="prog-bar"></i></span><span id="prog-n">0/{N}</span></span>
<button class="btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="toc">목차</button>
</div><nav id="toc" hidden><div class="wrap"><ol>{toc}
<li><a href="#glossary"><span class="lvd">+</span>용어집과 한 장 요약</a></li>
</ol></div></nav></header>
<main class="wrap">
<section class="hero" id="top">
<div class="eyebrow">14 · AI TOOLS · MCP · {N} LESSONS</div>
<h1>AI 도구·MCP 완전 정복</h1>
<p class="lede">사람들이 매일 쓰는 AI 도구가 안에서 어떻게 움직이는지, 모델이 도구를 부르는 메시지가 어떻게 오가는지, MCP(Model Context Protocol) 서버가 어떤 순서로 연결되는지 배웁니다. 활용 사례 32개와 핵심 개발자들의 실천 사례, Claude·ChatGPT/Codex·Gemini·Grok·오픈 모델이 각각 내세우는 기능과 여러 LLM을 나눠 쓰는 조합 레시피로 바로 써먹는 방법까지 다룹니다.</p>
<div class="how">
<div><b>순서</b> 도구 지도·채팅 원리 1~2 → 도구 호출·MCP 개념 3~4 → MCP 메시지·서버 5~6 → 코딩 도구·활용 사례 32개 7~9 → 실천 사례·보안 10~11 → LLM별 기능·나눠 쓰기 12~13 → 캡스톤 14.</div>
<div><b>휴대폰으로 공부하기</b> 설치·PC가 필요한 실습은 레슨마다 <b>모바일 실습 노트</b>로 대신합니다. 코드와 줄별 설명을 읽고, 결과를 먼저 예측한 뒤 <b>정답과 해설</b>을 열어 실행 결과나 시뮬레이션 결과와 비교하세요.</div>
<div><b>결과 표시</b> <b>실행 결과</b>는 실제로 돌려 확인한 출력입니다. <b>시뮬레이션 결과 · 가상 대략값</b>은 모델·서비스마다 달라지는 값을 경향만 보여 주는 가상 예시이며 실제 제품 성능이 아닙니다.</div>
<div><b>PC에서 실행할 때</b> 파이썬 3.10 이상이면 표준 라이브러리 예제는 그대로 돌아갑니다. MCP SDK 예제는 각 레슨에 적힌 설치 명령을 따르세요. MCP SDK 최신판은 파이썬 3.11 이상이 필요합니다(2026-12-25 확인).</div>
<div><b>진도</b> 완료 버튼은 자기 점검 표시입니다. 진도와 읽던 위치는 이 브라우저에 저장됩니다.</div>
</div>
<p class="lede"><b>함께 읽기</b> 토큰·프롬프트·에이전트 개념은 <a href="llm.html">LLM·생성형 AI</a>, RAG를 MCP에 붙이는 법은 <a href="rag.html#l14">RAG 완전 정복 L14</a>, AI 보안 일반은 <a href="mlops.html#l9">MLOps·책임 AI L9</a>에서 다룹니다. 제품 기능은 빠르게 바뀌므로 본문의 제품 사실은 표시한 기준월의 내용입니다.</p>
<div class="ladder" aria-hidden="true"><span class="lv1">L1</span><span class="lv2">L2</span><span class="lv3">L3</span><span class="lv4">L4</span><span class="lv5">L5</span><span class="lv6">L6</span></div>
<div class="ladder-cap"><span>입문</span><span>기초</span><span>응용</span><span>실무</span><span>심화</span><span>전문가</span></div>
</section>
'''
terms = []
for f in ['gloss-1-4.tsv', 'gloss-5-8.tsv', 'gloss-9-12.tsv', 'gloss-12-13.tsv']:
    p = ROOT / f
    if p.exists():
        for line in p.read_text(encoding='utf-8').splitlines():
            if '\t' in line:
                a, b = line.split('\t', 1)
                if a.strip() and a.strip() not in [t[0] for t in terms]:
                    terms.append((a.strip(), b.strip()))
glossary = '<section id="glossary"><h2>용어집과 한 장 요약</h2><dl class="gl">' + ''.join(
    f'<dt>{a}</dt><dd>{b}</dd>' for a, b in terms) + '''</dl>
<div class="note"><b>한 문장 요약</b> 모델은 글을 만들고, 앱은 도구를 실행하며, MCP는 그 도구를 꽂는 공통 규격입니다. 무엇을 맡길지·어디까지 허락할지·결과를 어떻게 확인할지는 사람이 정합니다.</div>
<div class="blk"><div class="lab">레벨별 산출물</div><ul class="plain">
<li>L1: 내 업무에 맞는 도구 3개와 고른 이유, 한 번의 요청에 실려 가는 내용 그림.</li>
<li>L2: 도구 정의 JSON 하나와 MCP 구성도.</li>
<li>L3: initialize부터 tools/call까지 메시지 순서표, 미니 서버 설계.</li>
<li>L4: 코딩 도구 작업 지침 파일 초안, 내가 쓸 활용 사례 5개.</li>
<li>L5: 나의 실천 수칙 10줄, 권한·위험 점검표, 작업별 LLM 라우팅표.</li>
<li>L6: AI 작업 흐름 설계서 한 장(도구·권한·평가·비용·운영).</li>
</ul></div>
<p><a href="#top">처음으로</a> · <a href="index.html">학습서 목록</a></p>
</section></main>
<footer class="wrap"><p>학습 자료 작성일 2026-11-28, 레슨 12·13 추가 2026-11-30, 제품 사실 재확인 2026-12-13. 제품 기능과 사양은 표시한 기준월 기준이며 이후 바뀔 수 있습니다. 사례의 예상 결과와 시뮬레이션 수치는 가상 예시입니다. 출처는 각 레슨의 사례와 역사에 있습니다.</p></footer>
'''
parts = [head] + [(ROOT / f).read_text(encoding='utf-8') for f in
                  ['lessons-1-4.html', 'lessons-5-8.html', 'lessons-9-11.html', 'lessons-12-13.html', 'lessons-14.html']] + [glossary]
body = ROOT / 'body.html'
body.write_text('\n'.join(parts), encoding='utf-8')
subprocess.run([sys.executable, 'C:/Users/tk/.claude/skills/study-artifact/scripts/assemble.py',
                str(body), str(ROOT.parent / 'aitools.html'), '--title', 'AI 도구·MCP 완전 정복',
                '--desc', 'AI 도구 작동 원리, 도구 호출·MCP 메시지 흐름, 활용 사례 32개, 개발자 실천 사례, LLM별 기능과 조합 레시피를 14레슨으로',
                '--key', 'aitools-study-v1', '--accent', '#6a3fb0', '#b89cf0'], check=True)
# 그림 요약 + 내용 보완 (docs/comic-design.md)
comic = ROOT.parent / '_src/comic/aitools.py'
if comic.exists():
    subprocess.run([sys.executable, 'C:/Users/tk/.claude/skills/study-artifact/scripts/comickit.py',
                    str(ROOT.parent / 'aitools.html'), str(comic)], check=True)
