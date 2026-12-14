# 책: "AI 활용 마스터" (slug ai-master) — 12 레슨, 기준일 2026-11-26
대상: 중학생 수준 초보 → 전문가. 한국어 존댓말, 쉬운 말, 용어 첫 등장 시 괄호 풀이.

## 레슨 목록 (id · 레벨 · 제목 · 다룰 것)
l1 · L1 · AI 지도: AI·머신러닝·딥러닝·생성형 AI·LLM — 포함 관계, 규칙 vs 학습, 학습/추론, 대표 서비스(ChatGPT·Claude·Gemini 등), 할 수 있는 것/못 하는 것
l2 · L1 · LLM은 어떻게 글을 쓰나 — 토큰, 다음 토큰 예측, 확률·temperature, 컨텍스트 창, 사전학습→지시학습→RLHF, 환각(hallucination)과 대처
l3 · L2 · 프롬프트 엔지니어링 실전 — 역할·맥락·과업·형식·예시(few-shot), 단계적 사고, 프롬프트 체이닝, 나쁜/좋은 프롬프트 비교, 프롬프트 템플릿 라이브러리 만들기
l4 · L2 · 나에게 맞추기 1: 지시·메모리·RAG — 맞춤 지시(Custom Instructions, Claude Projects, ChatGPT GPTs, 메모리), CLAUDE.md 같은 규칙 파일, RAG(검색 증강 생성)로 내 문서 지식베이스 만들기(청크·임베딩·벡터 검색), NotebookLM 류 도구
l5 · L3 · 나에게 맞추기 2: 파인튜닝 — 프롬프트 vs RAG vs 파인튜닝 결정표, 데이터셋(JSONL 대화 쌍) 만들기, LoRA·QLoRA, 오픈 모델(Llama·Qwen·Gemma 등)과 도구(Hugging Face, Unsloth 등), 로컬 실행(Ollama), 평가·과적합, 비용
l6 · L3 · AI 에이전트의 원리 — 챗봇 vs 에이전트, 에이전트 루프(생각→도구 호출→관찰→반복), 도구 사용(function calling), MCP(Model Context Protocol), 메모리·계획, 실패 모드(무한 루프·환각 도구 호출)
l7 · L4 · 나만의 에이전트 만들기 — 노코드(GPTs, n8n/Zapier류), 코딩형: Claude Code 서브에이전트(.claude/agents/*.md 프론트매터 name/description/tools/model), 스킬(SKILL.md), 훅, Claude Agent SDK / OpenAI Agents SDK, 에이전트 설계서(역할·도구·금지·출력형식) 템플릿, 다양한 에이전트 예시(리서처, 리뷰어, 번역가, 일정비서, 데이터분석가 등)
l8 · L4 · 에이전트 병렬 활용 — 오케스트레이터-워커 패턴, 팬아웃/팬인, 파이프라인, 역할 분담(상위 모델 설계·하위 모델 실행), git worktree로 충돌 없는 병렬 코딩, 검증 에이전트(적대적 리뷰), 비용·토큰 관리, 언제 병렬이 손해인지
l9 · L5 · 논문과 특허 — 논문: 주제 탐색, 문헌 조사(Semantic Scholar·Google Scholar·Elicit 류), 구조(IMRaD), 인용 검증(가짜 인용 위험), 학술지 AI 사용 정책(저자 자격 없음·사용 공개), 동료 검토 대응. 특허: 아이디어 정리, 선행기술 조사(KIPRIS·Google Patents), 명세서·청구항 구조, AI 발명자 불인정(DABUS 사건), 변리사 검토 필수, 비밀유지(공개 서비스에 미공개 발명 입력 주의)
l10 · L5 · 동영상과 영화 제작 — 파이프라인: 기획→대본→스토리보드→이미지/영상 생성(텍스트·이미지→영상)→음성(TTS)·자막→편집; 일관된 캐릭터 유지 기법, 샷 리스트 프롬프트, 대표 도구 군(Sora·Veo·Runway·Kling·Midjourney 등 — 버전·가용성은 2026-11 기준 확인), 숏폼/유튜브/단편영화 워크플로, 저작권·초상권·딥페이크 규제, 실제 사례
l11 · L5 · 음악 제작 — 작사·작곡 보조(LLM으로 가사·코드 진행), 생성 도구(Suno·Udio 등), 스템 분리·마스터링 보조, DAW와 결합, 저작권(미국 저작권청 입장, 한국 저작권 등록 안내 — 확인된 것만), 음반사 소송 등 실제 사례, 유통 플랫폼 정책
l12 · L6 · 전문가처럼 운영하기 — 나만의 AI 팀 설계(캡스톤), 업무 자동화 지도, 평가(eval) 세트 만들기, 보안(프롬프트 인젝션·데이터 유출·권한 최소화), 윤리·저작권·개인정보, 비용 관리, 꾸준한 업데이트 습관, 포트폴리오; 다음 단계 로드맵

## 레슨 HTML 구조 (반드시 지킴)
기준 예시: C:/Users/tk/.claude/skills/study-artifact/assets/example-lesson.html 을 먼저 Read 하고 클래스 구조를 똑같이 쓴다.
규칙 원문: C:/Users/tk/.claude/skills/study-artifact/SKILL.md 의 "2. 본문 작성"과 "2-1" 절을 Read 하고 전부 지킨다.
레슨마다 순서:
`<section class="lesson" id="lN">` → `.lhead`(`<span class="lv lvK">LK 이름</span><span class="lnum">레슨 N / 12</span>`; 레벨 이름: L1 입문, L2 기초, L3 중급, L4 실전, L5 고급, L6 전문가)
→ h2 → p.hook → 왜 필요할까?(.why-box) → 비유(.analogy) → 핵심 개념(ol.key ≤3, .term)
→ 쉬운 예시(.ex) → 꼬리에 꼬리를 무는 역사(ol.chain 3~6고리, 마지막 고리는 다음 레슨으로 연결)
→ 심화 블록 2~4개(.tbl>table, details.proc, .chips, .note, pre.code, figure>.svgbox>svg 중 적절히. "다양한 예시와 활용 사례"를 풍부하게: 실전 프롬프트 템플릿, 단계별 워크플로, 사례별 활용법)
→ 실제 사례(.case + small.src 출처 필수) → 따라 하는 실습(.practice 구조 그대로) → 외우는 법(.memo)
→ 미션(.mission, 힌트1·힌트2·details.ans) → 퀴즈 3개(.quiz, Q1 쉬움/Q2 중간/Q3 응용; 정답 .opt 하나에 data-ok, 오답마다 data-why; .fb 안 .why 해설 + 기억에 남는 한 줄)
→ 연결 고리(.link) → `<button class="btn done-btn" type="button">이 레슨 완료 표시</button>` → `</section>`
- 미션 3개 중 1개꼴 게임형(범인 찾기·틀린 곳 찾기·역할극).
- SVG 쓰면 색은 var(--a1), var(--ink), var(--muted), var(--line), var(--surface) 같은 CSS 변수만.
- HTML 특수문자 이스케이프(&lt; &gt; &amp;). pre.code 안 < > 도 이스케이프.
- 이모지 금지.

## 사실성 규칙 (가장 중요)
- 사례·통계·연도·인물·판결·도구 이름·기능은 WebSearch 로 확인한 것만. 확인 못 하면 쓰지 않거나 "확인 필요".
- 도구·모델 이름은 빨리 바뀜: 본문에 "2026년 11월 기준"을 붙이고, 특정 버전 숫자보다 도구 군 이름 위주.
- 지어낸 설명용 장면은 "가상 예시"라고 밝힘.
- 실습 코드: 외부 API 키 불필요, 표준 라이브러리 또는 numpy 정도, 시드 고정. 반드시 python 으로 실행해 출력이 본문 "예상 결과"와 같은지 확인. 챗봇 실습은 "관찰할 점".
- 법·정책(저작권, 특허, 학술지 정책)은 출처 기관과 연도 명시. 법률 자문 아님을 한 줄 .note 로.

## 출력
- 각 레슨을 D:/0.study/ai-master/_src/parts/NN-lN.html 로 Write (NN=두 자리 순번, 예 03-l3.html). 레슨 section 만, header/hero 없음.
- 레슨당 분량: 대략 250~400줄 HTML. 얕게 쓰지 말 것.
- 다른 파일 수정 금지. assemble 실행 금지(조정자가 함).
- 보고(200자 이내 레슨당 1줄): 파일 경로, 확인 못 해 "확인 필요"로 둔 항목, 실행한 코드 확인 여부.
