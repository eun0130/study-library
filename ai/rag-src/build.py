from pathlib import Path
import subprocess, sys

ROOT = Path(__file__).resolve().parent
titles = [
    'RAG는 왜 필요한가', '준비와 질문의 두 파이프라인',
    '문서 수집과 청킹', '임베딩과 벡터 검색',
    '키워드와 하이브리드 검색', '리랭킹과 질문 재구성',
    '근거를 읽고 답하는 생성 단계', 'RAG 품질을 평가하는 법',
    '권한과 최신성을 지키는 운영', 'GraphRAG와 멀티모달 RAG',
    'Agentic RAG와 설계 선택', '작은 RAG 설계와 논문 읽기',
    'B Track RAG 비교 실험', 'RAG를 MCP와 Agent에 연결하기',
    '멀티모달 캡스톤과 평가 설계',
    'RAG 개선 실험실 ①: 조각과 질문 다듬기', 'RAG 개선 실험실 ②: 고르기·압축·교정·실험 설계',
]
levels = [1,1,2,2,3,3,4,4,4,5,5,6,4,5,6,5,6]
toc = ''.join(f'<li><a href="#l{i}"><span class="lvd">L{level}</span>{title}</a></li>\n'
              for i, (title, level) in enumerate(zip(titles, levels), 1))
head = '''<header class="top"><div class="wrap">
<a class="back" href="index.html" aria-label="학습서 목록">←</a>
<span class="name">RAG 완전 정복</span>
<span class="prog"><span class="bar"><i id="prog-bar"></i></span><span id="prog-n">0/17</span></span>
<button class="btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="toc">목차</button>
</div><nav id="toc" hidden><div class="wrap"><ol>''' + toc + '''
<li><a href="#btrack-sources"><span class="lvd">+</span>B Track 자료 지도와 읽기 기준</a></li>
<li><a href="#glossary"><span class="lvd">+</span>용어집과 한 장 요약</a></li>
</ol></div></nav></header>
<main class="wrap">
<section class="hero" id="top">
<div class="eyebrow">13 · RETRIEVAL AUGMENTED GENERATION · 17 LESSONS</div>
<h1>RAG 완전 정복</h1>
<p class="lede">RAG(검색 증강 생성)는 질문에 필요한 자료를 찾아 언어 모델의 답변에 근거로 제공하는 방식입니다. 문서를 준비하는 순간부터 검색·답변·평가·운영까지, 하나의 시스템으로 이해합니다. 자료를 찾았다는 사실만으로 답이 참이 되는 것은 아닙니다. 무엇을 찾고 어떻게 사용했는지 확인하는 과정까지 배웁니다.</p>
<div class="how">
<div><b>개념편 1~12</b> 입문 1~2 → 기초 3~4 → 응용 5~6 → 실무 7~9 → 심화 10~11 → 전문가 12. 하루 한 레슨씩 읽어 보세요.</div>
<div><b>B Track 적용편 13~15</b> <a href="#l13">RAG 비교 실험(L4)</a> → <a href="#l14">MCP·Agent 연결(L5)</a> → <a href="#l15">멀티모달 캡스톤(L6)</a>. 개념편을 마친 뒤 실제 코드에 다시 적용하는 과정입니다. 강의 요약과 현재 구현의 차이도 배웁니다.</div>
<div><b>개선 실험실 16~17</b> <a href="#l16">조각과 질문 다듬기(L5)</a> → <a href="#l17">고르기·압축·교정·실험 설계(L6)</a>. RAG 품질을 올리는 기법을 증상별로 고르고, 휴대폰에서는 <b>모바일 실습 노트</b>의 코드 설명·결과 예측·시뮬레이션 결과로 실험을 따라갑니다.</div>
<div><b>준비물과 시간</b> 브라우저·메모장·종이·계산기면 충분합니다. 각 실습은 약 10~20분이며, 읽기와 퀴즈를 포함하면 한 레슨에 약 25~40분을 잡으세요. 설치나 API 키는 필요 없습니다.</div>
<div><b>학습 방법</b> 쉬운 예시를 따라 하고 실습 결과를 적은 뒤, 미션은 힌트부터 열어 보세요. 퀴즈 3문 중 2문 이상과 해당 레벨 산출물을 스스로 완성하면 다음 단계로 넘어갑니다.</div>
<div><b>진도</b> 완료 버튼은 자기 점검 표시입니다. 자동 합격 판정은 아니며, 진도와 읽던 위치는 이 브라우저에 저장됩니다. 퀴즈 선택은 새로고침하면 초기화됩니다.</div>
</div>
<p class="lede"><b>함께 읽기</b> <a href="llm.html">LLM·생성형 AI</a>에서 토큰과 모델의 기초를, <a href="ontology.html">온톨로지</a>에서 지식 그래프를 더 공부할 수 있습니다. 이 책의 작은 문서·점수·회사 정책은 별도 표시한 가상 예시이며 실제 제품의 성능 수치가 아닙니다.</p>
<div class="ladder" aria-hidden="true"><span class="lv1">L1</span><span class="lv2">L2</span><span class="lv3">L3</span><span class="lv4">L4</span><span class="lv5">L5</span><span class="lv6">L6</span></div>
<div class="ladder-cap"><span>입문</span><span>기초</span><span>응용</span><span>실무</span><span>심화</span><span>전문가</span></div>
<figure><div class="svgbox"><svg viewBox="0 0 600 310" role="img" aria-labelledby="rag-flow-title rag-flow-desc">
<title id="rag-flow-title">RAG의 준비 단계와 질문 단계</title><desc id="rag-flow-desc">자료 수집과 분할 뒤 색인을 준비합니다. 질문에 맞는 근거를 검색하고 정리하여 모델에 전달하고 답변과 출처를 확인합니다.</desc>
<g fill="var(--surface)" stroke="var(--line)" stroke-width="2">
<rect x="20" y="42" width="170" height="62" rx="10"></rect><rect x="215" y="42" width="170" height="62" rx="10"></rect><rect x="410" y="42" width="170" height="62" rx="10"></rect>
<rect x="20" y="174" width="170" height="62" rx="10"></rect><rect x="215" y="174" width="170" height="62" rx="10"></rect><rect x="410" y="174" width="170" height="62" rx="10"></rect>
</g><g fill="var(--ink)" font-size="18" text-anchor="middle">
<text x="105" y="80">수집·분할</text><text x="300" y="80">임베딩·색인</text><text x="495" y="80">검색 저장소</text>
<text x="105" y="212">질문·검색</text><text x="300" y="212">근거 선택</text><text x="495" y="212">답변·출처</text>
<text x="202" y="80">→</text><text x="397" y="80">→</text><text x="202" y="212">→</text><text x="397" y="212">→</text>
</g><g fill="var(--muted)" font-size="16"><text x="20" y="25">준비 단계 · 문서가 바뀌면 갱신</text><text x="20" y="156">질문 단계 · 사용자가 볼 권한이 있는 근거만</text><text x="20" y="278">색인은 검색에 사용합니다. 모든 RAG에 벡터가 필수인 것은 아닙니다.</text></g>
</svg></div><figcaption class="cap">기본 흐름입니다. 실제 구현에서는 리랭킹·질문 재작성·반복 검색 등을 필요에 따라 추가합니다.</figcaption></figure>
</section>
'''
terms = [
('RAG', 'Retrieval Augmented Generation. 필요한 자료를 검색해 생성 모델의 답변 근거로 제공하는 방식.'),
('LLM', '대규모 언어 모델. 입력 문맥에 이어질 텍스트를 생성하는 모델로, 출력의 사실성이 자동 보장되지는 않습니다.'),
('코퍼스', '검색 대상으로 삼는 문서와 자료의 집합.'),
('청크', '검색·전달에 적합하도록 나눈 문서 조각. 원문 위치와 제목을 함께 보존하면 해석에 도움이 됩니다.'),
('메타데이터', '문서 ID, 제목, 버전, 작성일, 권한, 원문 위치처럼 내용에 붙이는 정보.'),
('임베딩', '텍스트나 이미지를 비교 가능한 숫자 벡터로 나타낸 표현.'),
('벡터 검색', '같은 임베딩 공간에서 질의와 가까운 벡터를 찾는 검색.'),
('ANN', 'Approximate Nearest Neighbor. 속도와 메모리를 고려해 가까운 이웃을 근사적으로 찾는 방법.'),
('BM25', '단어의 출현과 희소성, 문서 길이 등을 이용해 관련성을 점수화하는 키워드 검색 방식.'),
('하이브리드 검색', '키워드 검색과 벡터 검색 등 서로 다른 검색 방식을 결합하는 방식.'),
('RRF', 'Reciprocal Rank Fusion. 서로 다른 검색 결과의 순위를 사용해 결과를 합치는 방법.'),
('리랭커', '1차 검색 후보를 질문과 더 정밀하게 비교하여 순서를 다시 매기는 모델 또는 단계.'),
('top k', '상위 몇 개를 선택할지 정하는 수. 1차 후보 수와 최종 전달 수는 따로 정할 수 있습니다.'),
('컨텍스트', '모델이 답을 만들 때 읽는 질문·지시·대화·검색 근거 등의 입력 문맥.'),
('Groundedness', '답변의 주장이 제공된 근거에 뒷받침되는 정도. 원문 자체가 틀리면 현실의 정답과 다를 수 있습니다.'),
('Recall@k', '정답 관련 문서 중 상위 k개 결과에서 찾은 비율. 어떤 단위를 관련 문서로 셀지 먼저 정해야 합니다.'),
('MRR', '질문마다 첫 관련 결과의 순위 역수를 구해 평균한 값. 해당 결과가 없으면 0으로 둡니다.'),
('ACL', 'Access Control List. 누가 어떤 자료에 접근할 수 있는지 정한 권한 목록.'),
('프롬프트 인젝션', '신뢰할 수 없는 입력이나 문서에 섞인 지시가 모델의 원래 작업을 바꾸려는 공격.'),
('GraphRAG', '개체·관계 등의 그래프 구조를 검색과 답변에 활용하는 RAG 계열. Microsoft GraphRAG는 커뮤니티 요약도 사용합니다.'),
('멀티모달 RAG', '텍스트뿐 아니라 이미지·표·음성 등의 자료를 검색하고 답변 근거로 사용하는 방식.'),
('Agentic RAG', '모델이나 에이전트가 검색 계획·도구·추가 검색 여부 등을 선택하는 방식.'),
('파인튜닝', '추가 학습으로 모델의 가중치를 바꾸는 과정. 외부 근거를 제공하는 RAG와 함께 쓸 수도 있습니다.'),
('Ablation', '기능을 하나씩 빼거나 추가하며 그 기능의 실제 효과를 비교하는 실험.'),
('HyDE', '가상 문서를 생성·임베딩하여 실제 원문 검색에 사용하는 방법. 가상 문서는 최종 답변의 출처가 아닙니다.'),
('Parent–Child 검색', '작은 조각으로 검색하고 연결된 큰 문맥을 전달하는 설계. B Track 요약에 등장하지만 rag-sim의 현재 청킹 경로에는 구현되지 않았습니다.'),
('질문 분해', '여러 요구가 담긴 질문을 하위 질문으로 나누는 과정. 표현 재작성이나 동의어 확장과 구분합니다.'),
('Tool Calling', '모델이 도구 이름과 인수를 요청하고 앱이 도구를 실행해 결과를 돌려주는 흐름.'),
('MCP', 'Model Context Protocol. 앱과 도구·자료 제공 서버를 연결하는 규약. 연결 자체가 검색 품질·권한 검증을 보장하지는 않습니다.'),
('Noul', '로컬 Jev 리랭커가 질문과 후보의 관련성을 판정받는 데 사용하는 타입. 코드에서 받은 값과 실제 운영에서의 정답률은 구분해야 합니다.'),
('MMR', 'Maximal Marginal Relevance. 관련성과 이미 선택한 결과와의 중복을 함께 고려해 다양한 결과를 고르는 방법.'),
('캡션 누출', '캡션을 보고 평가 질문을 만들어 캡션 신호에 유리해지는 문제. 캡션을 보지 않고 만든 질문을 따로 둡니다.'),
]
glossary = '<section id="glossary"><h2>용어집과 한 장 요약</h2><dl class="gl">' + ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in terms) + '''</dl>
<div class="note"><b>전체를 기억하는 여섯 동사</b> 모으기 → 나누기 → 찾기 → 골라 주기 → 답하기 → 검증하기. 운영에서는 권한과 최신성을 이 흐름 전체에 적용합니다.</div>
<div class="blk"><div class="lab">문제가 생겼을 때 볼 곳</div><ol class="key">
<li>근거가 없다면 원본 수집·분할·권한·질문 표현·검색 후보부터 확인합니다.</li>
<li>근거는 있는데 답이 틀리면 최종 문맥·상충 문서·생성 지시·인용 연결을 확인합니다.</li>
<li>정확해도 느리거나 비싸면 단계별 지연·토큰·검색 횟수를 측정한 뒤 필요 없는 단계를 줄입니다.</li>
</ol></div>
<div class="blk"><div class="lab">레벨별 산출물</div><ul class="plain">
<li>L1: RAG와 두 파이프라인을 자기 말로 설명한 메모.</li>
<li>L2: 원문 위치가 있는 청크와 벡터 비교 계산.</li>
<li>L3: 키워드·벡터 순위 결합 결과와 재정렬 근거.</li>
<li>L4: 근거 제한 프롬프트, 평가표, 권한·갱신 점검표.</li>
<li>L5: 기본 RAG·그래프·에이전트 방식의 선택 이유.</li>
<li>L6: 종합 설계 한 장, 원논문 3줄 요약, 새 연구 질문 하나.</li>
</ul></div>
<p>원문 링크는 각 레슨의 사례와 역사에 있습니다. 다음 학습은 <a href="ontology.html">온톨로지와 지식 그래프</a>, <a href="mlops.html">MLOps·책임 AI</a>로 이어갈 수 있습니다.</p>
<p><a href="#top">처음으로</a> · <a href="index.html">학습서 목록</a></p>
</section></main>
<footer class="wrap"><p>학습 자료 작성일 2026-11-27. 인용한 논문과 공식 문서를 바탕으로 개념을 설명합니다. L6는 전문가 사고를 연습하는 단계이며 이 책의 완료만으로 전문 자격을 뜻하지 않습니다. 레슨의 역사 연결은 교육용 문제 흐름으로, 각 기술의 유일한 발명 계보를 뜻하지 않습니다.</p></footer>
'''
original = [(ROOT/f'lessons-{a}-{b}.html').read_text(encoding='utf-8').replace(' / 12', ' / 17') for a,b in [(1,4),(5,8),(9,12)]]
applied = [(ROOT/f'lesson-{i}.html').read_text(encoding='utf-8').replace(' / 15', ' / 17') for i in range(13,18)]
gl = ROOT/'gloss-16-17.tsv'
if gl.exists():
    terms += [tuple(l.split('	',1)) for l in gl.read_text(encoding='utf-8').splitlines() if '	' in l]
    glossary = '<section id="glossary"><h2>용어집과 한 장 요약</h2><dl class="gl">' + ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in terms) + glossary[glossary.index('</dl>'):]
glossary = glossary.replace('학습 자료 작성일 2026-11-27.', '학습 자료 작성일 2026-11-27, B Track 적용편·개선 실험실 추가 2026-11-28, 내용 검수와 최신 정보 보완 2026-12-13.')
parts = [head] + original + applied + [(ROOT/'btrack-sources.html').read_text(encoding='utf-8'), glossary]
body = ROOT/'body.html'
body.write_text('\n'.join(parts), encoding='utf-8', newline='\n')
subprocess.run([sys.executable, 'C:/Users/tk/.claude/skills/study-artifact/scripts/assemble.py',
                str(body), str(ROOT.parent/'rag.html'), '--title', 'RAG 완전 정복',
                '--desc', '개념부터 B Track 코드 적용까지 17레슨·실습 17개·퀴즈 51문으로 배우는 검색 증강 생성',
                '--key', 'rag-study-v1', '--accent', '#0d6a6a', '#55c4bd'], check=True)
# 그림 요약 + 내용 보완 (docs/comic-design.md)
comic = ROOT.parent/'_src/comic/rag.py'
if comic.exists():
    subprocess.run([sys.executable, 'C:/Users/tk/.claude/skills/study-artifact/scripts/comickit.py', str(ROOT.parent/'rag.html'), str(comic)], check=True)
