# AI 학습서 묶음 — 집필 명세 (모든 책 공통)

독자: 중학생 수준에서 출발해 전문가(L6)까지 올라가려는 한국어 독자. 휴대폰으로 읽는다.
목적: 개념 이해 + AI 자격증 이론 대비. 퀴즈의 정답·오답 해설이 이 책의 핵심 가치다.

## 먼저 읽을 파일
1. `C:/Users/tk/.claude/skills/study-artifact/assets/example-lesson.html` — 레슨 한 개의 기준 구조. 클래스 이름을 그대로 쓴다.
2. `D:/0.study/ai-dlc/ai-dlc.html` 의 `<body>` 시작부터 첫 `<section class="lesson"` 직전까지(header·toc·hero), 그리고 `id="glossary"` 섹션부터 `</footer>`까지. Grep/Read offset으로 그 부분만 읽는다. 전체를 읽지 않는다.

## 산출물 (파일 조각으로 나눠 쓴다)
`D:/0.study/ai/_src/<slug>/` 아래:
- `00-head.html` : `<header class="top">…</header>` + `<main class="wrap">` 여는 태그 + hero 섹션
- `01.html` ~ `10.html` : 레슨 하나씩 (`<section class="lesson" id="l1">` … `id="l10"`)
- `99-tail.html` : glossary 섹션 + `</main>` + `<footer class="wrap">…</footer>`

CSS·JS·`<html>`·`<head>`·`<body>` 태그는 쓰지 않는다. 조립은 스크립트가 한다.
빌드: `python D:/0.study/ai/_src/build.py <slug>` → `D:/0.study/ai/<slug>.html`.
`RESULT OK`가 나올 때까지 WARN을 고쳐 다시 빌드한다.

## header / hero 규칙
- `.back` 은 `<a class="back" href="index.html" aria-label="학습서 목록">←</a>`
- `.name` 은 책 제목, `#prog-n` 초기값 `0/11` (레슨 10 + 용어집 1)
- `<nav id="toc" hidden>` 에 l1~l10 과 `#glossary` 전부. `.lvd` 에 L1~L6, 용어집은 `+`
- hero: `.eyebrow`, `h1`(책 제목), `.lede`(2~3문장), `.how`(공부 방법·미션·진도 3줄), `.ladder`, `.ladder-cap`
- hero 안에 "이 책을 읽기 전에 / 읽은 뒤에" 한 줄: 선행·후속 책을 상대 링크(`math.html` 등)로 안내

## 레슨 구조 (순서 고정, 라벨 문자열은 정확히 이대로)
1. `.lhead` : `<span class="lv lvN">LN 이름</span><span class="lnum">레슨 n / 10</span>` (L1 입문, L2 기초, L3 중급, L4 실무, L5 심화, L6 전문가)
2. `<h2>` 레슨 제목
3. `.blk` 라벨 `왜 필요할까?` → `.why-box`
4. `.blk` 라벨 `비유` → `.analogy` (일상 비유 하나. 비유의 한계도 한 문장)
5. `.blk` 라벨 `핵심 개념 3가지` → `ol.key` (3개 이하, 용어는 `<span class="term">`)
6. 심화 `.blk` 2~4개 (라벨 자유). 여기가 본문의 무게중심이다. 쓸 수 있는 부품:
   - `.tbl>table` (열 2~3개, 휴대폰 폭)
   - `<div class="formula">수식<small>말로 풀이</small></div>` — 수식은 유니코드 평문(Σ, ∂, √, ², ᵀ, ‖x‖). LaTeX·MathJax 금지
   - `<pre class="code"><code>…</code></pre>` — `<` `>` `&` 는 반드시 `&lt;` `&gt;` `&amp;`. 한 줄 60자 이내, 15줄 이내
   - 손으로 따라가는 숫자 예제 (작은 수로 단계별 계산). 레슨마다 최소 1개
   - `details.proc` (`summary` 안 `.pid`·`.pn`, 본문 `.pbody`), `.chips>.chip`, `.note`, `ul.plain`
   - `figure>.svgbox>svg` 는 꼭 필요할 때만. 색은 `var(--accent)`, `var(--ink)`, `var(--muted)`, `var(--line)` 만. viewBox 폭 320
   - `<div class="trap"><b>자주 틀리는 함정</b>…</div>` — 시험에서 헷갈리는 쌍(예: 정밀도 vs 재현율)을 레슨마다 1~2개
7. `.blk` 라벨 `미션 n` → `.mission` (`.mt` 제목, 문제, `details` 힌트 1, 힌트 2, `details.ans` 모범 답안). 답안에 풀이 과정을 적는다
8. `.blk` 라벨 `퀴즈` → `.quiz` 4개. `<small>` 표기: `Q1 쉬움`, `Q2 중간`, `Q3 응용`, `Q4 자격증 유형`
   - Q1~Q3 은 보기 3개, Q4 는 보기 4개 (실제 필기시험 형식. "옳지 않은 것은?" 형태도 섞는다)
   - 정답 `button.opt` 에 `data-ok` 정확히 1개. 정답 위치를 문제마다 바꾼다
   - 오답마다 `data-why="…"` : **왜 틀렸는지 + 그 보기가 실제로는 무엇을 가리키는지** 1~2문장(40자 이상). "틀렸습니다" 같은 빈 말 금지. 큰따옴표는 쓰지 않는다(속성이 깨진다). 작은따옴표나 「」 사용
   - `.fb` 안 `.why` : 정답인 이유 + 기억법 또는 시험 팁, 2~3문장
   - Q4 는 기출을 베끼지 않는다. 출제 유형만 본뜬 창작 문제. `.q` 끝에 `(○○ 유형)` 으로 어느 시험 스타일인지 적는다
9. `.blk` 라벨 `자격증 연결` → `.chips` 에 이 레슨이 나오는 시험 이름 칩 2~5개 + 한 줄 설명(어떤 식으로 묻는지)
   - 시험 이름은 아래 목록에서만 고른다. 문항 수·합격선·응시료 같은 숫자는 쓰지 않는다(자격증 책이 담당)
10. `.blk` 라벨 `더 공부할 것` → `<ul class="more">` 3~5개. `<li><b>키워드</b> 왜 중요한지, 무엇을 찾아보면 되는지 한 문장</li>`. 이 레슨에서 다 못 다룬 다음 단계 주제
11. `.blk` → `.link` 연결 고리 (다음 레슨, 또는 다른 책의 관련 레슨 상대 링크 `ml.html#l4`)
12. `<button class="btn done-btn" type="button">이 레슨 완료 표시</button>`

레슨 하나 분량: HTML 9~13KB. 얕게 훑지 말고, 시험에 나오는 정의·공식·비교표를 빠짐없이.

## 추가 규칙 (2026-11-24 사용자 지시, 모든 레슨 필수) — 재미·암기·역사·사실
이미 쓴 레슨에도 소급 적용한다. 라벨 문자열·클래스는 정확히 이대로. 예시는 `C:/Users/tk/.claude/skills/study-artifact/assets/example-lesson.html` 에 있다.

A. **오프닝 훅** : `<h2>` 바로 아래 `<p class="hook">…</p>` 1~2문장. 뜻밖의 사실, 직관을 깨는 질문, 수수께끼. 꾸며낸 사실 금지.
B. **꼬리에 꼬리를 무는 역사** : `핵심 개념 3가지` 블록 바로 뒤.
   `<div class="blk"><div class="lab">꼬리에 꼬리를 무는 역사</div><ol class="chain"><li><b>연도 · 인물/사건</b>풀려던 문제와 해결. <em>그런데</em> 남은 새 문제.</li>…</ol></div>`
   고리 3~6개. 앞 고리의 남은 문제가 다음 고리의 출발점. 마지막 고리는 다음 레슨 주제로 잇는다. 책 전체가 한 줄기 이야기로 읽히게.
C. **실제 사례** : 심화 블록들 뒤, 미션 앞.
   `<div class="blk"><div class="lab">실제 사례</div><div class="case"><b>제목</b>누가·언제·무엇을·결과·교훈 2~4문장<small class="src">출처: 기관/논문 저자, 연도</small></div></div>` 1~2개.
D. **외우는 법** : 미션 블록 바로 앞.
   `<div class="blk"><div class="lab">외우는 법</div><div class="memo"><p><b>구호</b> 풀이</p>…</div></div>` 1~3개. 두문자·한 줄 구호·이미지 연상·헷갈리는 쌍 구분법. 글자 수·순서가 실제와 맞는지 검산. 억지 두문자 금지.
E. **재미** : 미션 10개 중 3~4개는 게임형(범인 찾기, 틀린 곳 찾기, 내기, 역할극)으로. 퀴즈 `.why` 끝에 기억에 남는 한 줄. 이모지·유행어 금지, 농담이 정의를 흐리면 뺀다.
F. **거짓 없이** : 역사의 연도·인물·논문, 사례의 회사·수치·인용은 실제로 확인된 것만.
   - 확실하지 않으면 WebSearch 로 확인한다. 확인 못 하면 쓰지 않거나 범위("1980년대")로 쓰거나 `확인 필요` 표시.
   - 사례·통계·발언·일화를 지어내지 않는다. 설명용으로 만든 예는 **가상 예시** 라고 밝힌다.
   - 근거가 약한 유명 일화는 "전해지는 이야기"로 표시하거나 뺀다. 숫자는 출처 값 그대로, 어림이면 "약".
   - 이 규칙은 훅·비유·퀴즈 보기·해설 등 본문 전체에 적용된다. 이미 쓴 레슨에 출처 없는 수치·일화가 있으면 고치거나 지운다.
레슨 분량 목표는 11~16KB 로 늘어난다.

## 추가 규칙 2 (2026-11-24 사용자 지시, 모든 레슨 필수) — 쉬운 예시·따라 하는 실습
예시는 `C:/Users/tk/.claude/skills/study-artifact/assets/example-lesson.html` 의 `class="ex"`, `class="practice"`.

G. **쉬운 예시** : `핵심 개념 3가지` 블록 바로 뒤(역사 앞).
   `<div class="blk"><div class="lab">쉬운 예시</div><div class="ex"><p>…</p></div></div>`
   일상 장면 + 작은 숫자 + 단계별 따라가기 + 끝에 "이것이 곧 ○○입니다"로 용어와 연결. 지어낸 장면은 **가상 예시** 표시.
   심화 블록의 표·공식 뒤에 숫자를 넣은 예가 없으면 한두 줄 추가한다. 어려운 문장은 더 쉬운 말로 고친다.
H. **따라 하는 실습** : `실제 사례` 블록 뒤, `외우는 법` 앞.
   `<div class="blk"><div class="lab">따라 하는 실습</div><div class="practice"><p class="pt">제목</p><p class="pm">준비물: … · 약 N분</p><ol class="steps"><li>할 일 <pre class="code"><code>…</code></pre><span class="out">예상 결과: …</span></li>…</ol><p class="try"><b>바꿔 보기</b> …</p><details><summary>결과 확인</summary><p>…</p></details></div></div>`
   - 단계 3~6개, 바꿔 보기 1~2개. 10~20분 분량. 미션과 겹치지 않게(실습은 따라 하기, 미션은 스스로 풀기).
   - 코드 실습: import 포함, 그대로 복사해 실행 가능, 외부 파일·API 키·인터넷 다운로드 불필요(sklearn 내장 데이터나 직접 만든 작은 배열 사용), 난수 시드 고정, 한 블록 20줄 이내·한 줄 60자 이내. 단계가 이어지면 앞 단계 변수를 그대로 쓴다.
   - **코드는 쓰기 전에 반드시 실행해 출력을 확인하고, 본문의 예상 결과에 실제 출력을 적는다.** 검증용 파이썬:
     "C:/Users/tk/AppData/Local/Temp/claude/30c1997b379dc832/ab69c89e-88fa-4e1f-889b-fd88da6342c2/scratchpad/labenv/Scripts/python.exe"
     (numpy 2.5, pandas 3.1, scikit-learn 1.9, matplotlib 3.11, torch 2.15 CPU 설치됨. 추가 설치 금지). `-c` 또는 표준입력으로 실행한다. 임시 스크립트가 필요하면 scratchpad 의 `lab_<slug>/` 폴더 안에만 만든다(에이전트끼리 파일 이름이 겹쳐 덮어쓴 사고가 있었다).
     버전에 따라 달라질 수 있는 값(소수 끝자리, 정확도)은 "약"을 붙이거나 소수 둘째 자리까지만 적는다.
   - 코드가 맞지 않는 주제는 종이 계산, 표 채우기, 챗봇에 프롬프트 넣어 비교하기, 공식 문서에서 항목 찾기, 점검표 작성 같은 실습으로 한다. 챗봇·웹 실습은 결과가 매번 다르므로 "예상 결과" 대신 "관찰할 점"을 적는다.
   - 실행 못 한 코드는 본문에 "실행 확인 못 함"이라고 적는다.
I. hero 의 `.how` 에 한 줄 추가: `<div><b>실습</b> 코드는 브라우저의 Google Colab 이나 내 PC 파이썬에서 그대로 실행합니다. 필요한 설치: pip install …</div>` (책에 맞게).

## glossary (99-tail)
`<section class="lesson" id="glossary">` : `.lhead`(부록), `h2` "용어집과 한 장 요약", `h3` 한 장 요약(`ul.plain` 10~14줄),
`h3` 공식·비교표 모음(`.tbl`), `h3` 용어집(`dl.gl`, 30개 이상, 영어 용어는 `<span class="mono">`),
`h3` 전체 학습 체크리스트(`ul.plain`: 이 책 뒤에 공부할 것), `button.btn.done-btn`.
footer: 학습용 요약 자료임, 작성일 2026-11-24, 자격증 출제 범위는 바뀔 수 있으니 공식 안내 확인.

## 문체·정확성
- 존댓말, 쉬운 말. 전문 용어는 첫 등장 때 괄호로 풀이하고 영어 원어를 병기
- 한 문단 3문장 이내. 긴 대시(—) 쓰지 않는다. 이모지 쓰지 않는다
- 사실이 불확실하면 지어내지 말고 본문에 `확인 필요` 라고 적는다. 수식·계산은 직접 검산한다
- 미션·퀴즈의 숫자 답은 반드시 다시 계산해 맞는지 확인한다

## 자격증 이름 목록 (칩에 쓰는 표기)
국내: `ADsP`, `ADP`, `빅데이터분석기사`, `SQLD`, `AICE`, `정보처리기사`
국외: `AWS AI Practitioner`, `AWS ML Engineer`, `Azure AI-900`, `Azure AI Engineer`, `Azure DP-100`,
`Google ML Engineer`, `Google Gen AI Leader`, `Databricks ML`, `NVIDIA Gen AI`, `IAPP AIGP`, `ISO/IEC 42001`

## 책 목록과 레슨 id (교차 링크용)
- `math.html` AI 수학: l1 함수·그래프 / l2 벡터·행렬 / l3 내적·노름·유사도 / l4 미분·연쇄법칙 / l5 경사하강법 / l6 확률·베이즈 / l7 통계·가설검정 / l8 고유값·SVD·PCA / l9 정보이론·MLE / l10 최적화 심화
- `python.html` 파이썬: l1 변수·제어 / l2 함수·컬렉션 / l3 클래스·예외·파일 / l4 NumPy / l5 Pandas / l6 시각화·EDA / l7 전처리·Pipeline / l8 SQL / l9 PyTorch / l10 성능·재현성
- `algo.html` 알고리즘: l1 빅오 / l2 배열·리스트·스택·큐 / l3 해시·트리·힙 / l4 정렬·이진탐색 / l5 재귀·분할정복·백트래킹 / l6 그래프 / l7 DP·그리디 / l8 AI 탐색(A*·minimax·MCTS) / l9 메타휴리스틱·지식표현 / l10 근사 최근접·확률 자료구조·NP
- `ml.html` 머신러닝: l1 ML 개요 / l2 과적합·편향분산 / l3 선형회귀·정규화 / l4 로지스틱·분류평가 / l5 kNN·나이브베이즈·SVM / l6 트리·앙상블 / l7 군집·차원축소·연관규칙 / l8 특성공학·불균형·튜닝 / l9 시계열·추천·이상탐지 / l10 해석가능성·실험설계
- `dl.html` 딥러닝: l1 퍼셉트론·활성화 / l2 순전파·손실·역전파 직관 / l3 역전파 계산·기울기 소실 / l4 옵티마이저 / l5 규제·정규화 / l6 CNN / l7 RNN·LSTM·어텐션 / l8 Transformer / l9 생성모델 / l10 전이학습·경량화
- `llm.html` LLM·생성형 AI: l1 토큰화·TF-IDF / l2 LLM이란 / l3 임베딩 / l4 프롬프트 / l5 BERT·GPT·사전학습 / l6 RAG / l7 파인튜닝·LoRA / l8 에이전트·도구 / l9 평가·안전 / l10 서빙·비용·멀티모달
- `apps.html` 비전·강화학습: l1 이미지와 비전 과제 / l2 검출 IoU·mAP·NMS / l3 분할·ViT·CLIP / l4 MDP / l5 벨만·Q-learning / l6 DQN·정책경사·PPO / l7 음성·추천 딥러닝 / l8 자율주행 인지·엣지 AI / l9 시뮬레이션·sim2real·오프라인 RL / l10 안전·검증·최신 흐름
- `mlops.html` MLOps·책임 AI: l1 AI 프로젝트 생애주기 / l2 데이터 품질·거버넌스 / l3 빅데이터 처리·저장 / l4 클라우드 AI 서비스 / l5 실험관리·피처스토어 / l6 배포 전략 / l7 모니터링·드리프트 / l8 공정성·설명가능성·프라이버시 / l9 AI 보안 / l10 규제·표준
- `cert.html` 자격증: l1 자격증 지도 / l2 ADsP / l3 SQLD / l4 빅데이터분석기사 / l5 AICE / l6 클라우드 입문 3종 / l7 ADP / l8 클라우드 실무(AWS ML Engineer·Azure) / l9 Google·Databricks·NVIDIA / l10 거버넌스 자격·학습 계획

## 금지
- `D:/0.study/ai/_src/<자기 slug>/` 와 빌드 산출물 외의 파일을 만들거나 고치지 않는다. 삭제 명령(rm 등)을 쓰지 않는다
- SPEC.md, build.py, extra.css, 다른 책의 폴더를 수정하지 않는다
- 외부 스크립트·이미지·폰트 링크를 넣지 않는다

## 보고 형식 (5줄 이내)
빌드 결과 줄(`RESULT …`), 레슨 수·퀴즈 수, 파일 크기, `확인 필요`로 남긴 항목, 명세에서 벗어난 점.
