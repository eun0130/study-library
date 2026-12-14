# 작성 설계서 (2026-11-28) — RAG 개선 실험실 + AI 도구·MCP 완전 정복

## 공통 규칙 (모든 작성자)
1. 먼저 읽는다: `C:/Users/tk/.claude/skills/study-artifact/SKILL.md` 2절·2-1절(1~7번, 특히 **7번 모바일 실습 노트**와 **중복 금지**), `C:/Users/tk/.claude/skills/study-artifact/assets/example-lesson.html`(클래스 구조 그대로).
2. 출력은 `<section class="lesson" id="lN">…</section>` 조각만. header/main/footer/CSS/JS 쓰지 않는다.
3. 레슨 순서: `.lhead`(`<span class="lv lvN">LN 이름</span><span class="lnum">레슨 N / 총수</span>`) → h2 → `.hook` → 왜 필요할까? → 비유 → 핵심 개념(ol.key ≤3) → 쉬운 예시 → 꼬리에 꼬리를 무는 역사 → 심화(표·proc·note·SVG 선택) → 실제 사례(.case + .src) → 따라 하는 실습(.practice, 휴대폰 종이·브라우저로 가능한 것) → **모바일 실습 노트(.sim, 예시 2개 이상)** → 외우는 법 → 미션 → 퀴즈 3문(Q1 쉬움/Q2 중간/Q3 응용, 레슨마다 Q1부터) → `.link` → `<button class="btn done-btn" type="button">이 레슨 완료</button>`.
   레벨 이름: L1 입문, L2 기초, L3 응용, L4 실무, L5 심화, L6 전문가.
4. 모바일 실습 노트 형식(SKILL 7번 그대로):
   ```html
   <div class="blk"><div class="lab">모바일 실습 노트</div><div class="sim">
   <p class="pt">제목</p><p class="pm">왜 모바일에서 어려운가 · PC 실행 방법</p>
   <p><b>예시 1</b> 상황</p><pre class="code">…</pre>
   <ol class="walk"><li><code>줄</code> 설명</li></ol>
   <p class="ask"><b>결과 예측</b> 질문</p>
   <details><summary>정답과 해설</summary><div class="simout"><b>실행 결과</b><pre class="code">…</pre></div><p>해설</p></details>
   <hr><p><b>예시 2</b> …</p> … (같은 구조)
   </div></div>
   ```
   - 순수 파이썬(표준 라이브러리만, 시드 고정) 코드는 **직접 `python` 으로 실행**해서 출력 그대로 `실행 결과` 로 쓴다.
   - LLM·API·SDK·대규모 데이터가 필요한 것은 `시뮬레이션 결과 · 가상 대략값` 으로 쓰고 본문에 가상임을 밝힌다. 실제 제품 성능처럼 쓰지 않는다.
5. 사실: 연도·인물·논문·제품 출시·사양은 WebSearch/공식 문서로 확인한다. 확인 못 하면 쓰지 않거나 `확인 필요`. 실제 사례는 출처 필수(기관/저자, 연도). 통계·발언을 지어내지 않는다. 시점이 중요한 제품 사실에는 `2026-11 기준` 처럼 기준월을 적는다.
6. **중복 금지**: 같은 폴더의 기존 책에 이미 있는 개념은 한 줄 요약 + 링크(`llm.html#l8`, `rag.html#l14` 등)로 잇고 새 내용만 쓴다. 작성 전에 `grep` 으로 확인한다.
7. 문체: 존댓말, 쉬운 말, 용어 첫 등장 시 괄호 풀이. 모바일 폭(약 360px)에서 읽히게 표는 열 3개 이하, 코드 줄은 60자 안팎.
8. 검증: 작성 파일을 단독으로 조립해 본다.
   `python C:/Users/tk/.claude/skills/study-artifact/scripts/assemble.py <파일> <scratch>/t.html --title t --desc t --key t`
   `python C:/Users/tk/.claude/hooks/jev_router/quizcheck.py <파일> --report <scratch>/qc.md`
   WARN 0, NOTE 0 이 되게 고친다(조각만이라 TOC 관련 경고는 무시). CHECK 는 읽고 판단.
9. 금지: 지정한 파일 외 수정·삭제 금지. 다른 책 수정 금지. 아티팩트 게시 금지.
10. 용어: 레슨에 새로 나온 핵심 용어 5~8개를 `gloss-<범위>.tsv` (한 줄 `용어<TAB>정의`) 로 함께 쓴다.
11. 보고(30줄 이내): 작성 파일, 레슨별 퀴즈 수, 실행 확인한 코드 수/못 한 코드, 확인 못 한 사실 목록, 링크한 기존 레슨.

## A. RAG 개선 실험실 (D:/0.study/ai/rag-src/lesson-16.html, lesson-17.html) — 총 17레슨
기존: L2 청킹, L4 임베딩, L5 하이브리드·RRF, L6 리랭킹·질문 재구성(HyDE 포함), L7 생성(Lost in the Middle), L8 평가(Recall@k·MRR·RAGAS), L9 운영·캐시, L10 GraphRAG, L11 Agentic·Self-RAG, L13 B Track 비교 실험, L14 MCP 연결. 이것들은 링크만 하고 다시 설명하지 않는다. `rag.html` 을 grep 해서 확인.
- **L16 (L5 심화) RAG 개선 실험실 ①: 조각과 질문 다듬기** id=l16
  기법: Parent–Child(small-to-big), Sentence Window, 문맥 머리말/Contextual Retrieval(Anthropic 2024-09 발표 수치는 원문 그대로), 다중 질의 + RRF(RAG-Fusion), 질문 분해·Step-back(Zheng 외 2023), 메타데이터 필터·라우팅.
  "증상 → 기법" 표(검색이 문맥을 놓친다 → 문맥 머리말 등).
  모바일 실습 노트 2개 이상: 순수 파이썬 장난감 BM25/겹침 점수로 baseline vs 개선 비교(실행 결과), 임베딩 기반 개선은 가상 대략값.
- **L17 (L6 전문가) RAG 개선 실험실 ②: 고르기·압축·교정·실험 설계** id=l17
  기법: 리랭킹 시뮬레이션(L6 링크), Late interaction/ColBERT(Khattab·Zaharia 2020), 문맥 압축·중복 제거, 순서 배치(L7 링크), CRAG(Yan 외 2024), RAPTOR(Sarthi 외 2024), 의미 캐시, 개선 효과를 재는 Ablation 설계.
  가상 Ablation 표: baseline → +하이브리드 → +리랭커 → +문맥 머리말 → +압축, 지표 Recall@5·MRR·근거충실도·지연·토큰(모두 가상 대략값, 경향만). 개선이 오히려 나빠지는 경우(지연·비용·과압축)도 넣는다.
  "어떤 순서로 개선할까" 결정 절차(측정 → 병목 → 한 번에 하나).
- lnum: `레슨 16 / 17`, `레슨 17 / 17`. 마지막 `.link` 는 aitools.html 로 이어 준다.
- 용어 파일: `rag-src/gloss-16-17.tsv`.

## B. AI 도구·MCP 완전 정복 (새 책 aitools.html, D:/0.study/ai/aitools-src/) — 12레슨
기존 겹침 주의: `llm.html` L2 프롬프트·L8 에이전트와 도구 사용(ReAct)·L9 평가와 안전·L10 서빙 비용, `rag.html` L14 RAG를 MCP와 Agent에 연결, `mlops.html` L9 AI 보안. 먼저 읽고 링크로 잇는다.
이 책의 핵심: (1) 사람들이 많이 쓰는 AI 도구와 작동 원리, (2) 함수 호출·MCP의 실제 메시지 흐름, (3) 활용 사례 32개, (4) 핵심 개발자 실천 사례.

| id | 레벨 | 제목 | 핵심 |
|---|---|---|---|
| l1 | L1 | AI 도구 지도와 고르는 법 | 대화형 비서·검색/리서치·코딩·미디어 생성·자동화·로컬 모델 6범주, 대표 도구(2026-11 기준), 고르는 기준(자료 민감도·비용·정확성 확인 방법) |
| l2 | L1 | 채팅 앱 뒤에서 일어나는 일 | 시스템 프롬프트+대화 기록+첨부가 매 요청에 함께 감, 컨텍스트 창, 스트리밍, 메모리 기능, 토큰 비용 계산(토큰화 원리는 llm 링크) |
| l3 | L2 | 도구 호출의 메시지 흐름 | JSON Schema 도구 정의 → 모델이 도구 요청 → 앱이 실행 → 결과 반환 → 최종 답, 병렬 호출, 구조화 출력. 가짜 모델로 순수 파이썬 시뮬레이션 |
| l4 | L2 | MCP란 무엇인가 | N×M 연결 문제, 호스트·클라이언트·서버, 서버 기능(tools·resources·prompts), 클라이언트 기능(sampling·roots·elicitation), 탄생과 확산 |
| l5 | L3 | MCP 동작 원리: 메시지와 수명주기 | JSON-RPC 2.0(요청·응답·알림), initialize/initialized·capabilities·버전 협상, tools/list·tools/call·resources/read·list_changed, 전송 stdio vs Streamable HTTP, 원격 서버 인증(OAuth) 개요. 사양 버전·날짜는 modelcontextprotocol.io 로 확인 |
| l6 | L3 | MCP 서버 만들고 연결하기 | 공식 Python SDK(FastMCP) 최소 서버, 클라이언트 설정(JSON 설정·`claude mcp add` 등 확인된 것만), MCP Inspector, stdio 에서 stdout 오염 같은 흔한 고장, 표준 라이브러리만으로 만든 미니 JSON-RPC 디스패처(실행 결과) |
| l7 | L4 | 코딩 AI 도구의 작동 방식 | 자동완성(FIM)·채팅 편집·에이전트형(읽기→계획→수정→테스트 반복), 저장소 맥락 수집(검색 vs 색인), 권한·샌드박스, 프로젝트 지침 파일(CLAUDE.md·AGENTS.md), 훅·하위 에이전트·스킬 |
| l8 | L4 | AI 활용 사례 ①: 일·학습·글·데이터 (16개) | 사례마다 상황·도구·프롬프트 예·예상 결과(가상)·주의점. 이메일, 회의록 요약, 번역, 문서 Q&A, 딥리서치, 학습 튜터·퀴즈, 표 분석, 보고서 구조화, 자기소개서 피드백, 발표 초안, 아이디어, 여행·일정, 계약서 읽기 보조(법률 자문 아님), FAQ 봇, 설문 감성 분류, PDF 표 추출 |
| l9 | L4 | AI 활용 사례 ②: 개발·자동화·멀티모달 (16개) | 코드 설명, 디버깅, 테스트 생성, 리팩터링, 코드 리뷰, SQL, 정규식, 문서화, 커밋 메시지, 마이그레이션, 업무 자동화(n8n·Zapier 등+LLM), 이미지 생성, 음성 받아쓰기, 스크린샷 이해, 브라우저·컴퓨터 사용 에이전트, MCP로 사내 자료 연결 |
| l10 | L5 | 핵심 개발자들의 실천 사례 | 컨텍스트 엔지니어링, 계획 먼저, 작게 쪼개기, 테스트를 명세로, 평가 세트 먼저, 출력 검증·리뷰, git 체크포인트, 프롬프트 버전 관리, 프롬프트 캐싱·비용, 모델 분담(큰 모델 설계·작은 모델 단순 작업), 하위 에이전트로 맥락 분리, 사람의 최종 승인. 출처: Anthropic "Building effective agents"(2024-12), Claude Code best practices, OpenAI·Google 공식 가이드 등 확인된 것 |
| l11 | L5 | 도구 시대의 보안과 신뢰 | 직접·간접 프롬프트 인젝션(Greshake 외 2023), MCP 도구 설명 오염(tool poisoning), "lethal trifecta"(Simon Willison 2025), 혼동된 대리인, 최소 권한·비밀 관리·샌드박스·승인·감사 로그. 일반 AI 보안은 mlops L9 링크 |
| l12 | L6 | 캡스톤: 나만의 AI 작업 흐름 설계 | 업무 하나 골라 도구·MCP 서버·권한표·평가 세트·비용 추정·실패 모드·운영 점검표 설계, 끝까지 돌린 가상 실행 기록과 지표 |

- l8·l9 의 사례 32개는 `<details class="proc">` 접기(`.pid` 번호 C01~C32, `.pn` 제목, `.pbody` 내용)로 넣어 모바일에서 길지 않게 한다. 사례 카드에도 "예상 결과(가상)" 와 "확인할 점"을 넣는다. 각 레슨에 쉬운 예시·역사·실제 사례·실습·모바일 노트·외우는 법·미션·퀴즈는 따로 있다.
- 사람들이 많이 쓰는 도구를 다루되 특정 제품 홍보처럼 쓰지 않는다. 가격·요금제 숫자는 쓰지 않는다(자주 바뀜).
- 파일 분담: `lessons-1-4.html`, `lessons-5-8.html`, `lessons-9-12.html`, 용어 `gloss-1-4.tsv` 등.
- lnum: `레슨 N / 12`. l12 의 `.link` 는 index.html 로.

## C. 추가 레슨 (2026-11-30) — LLM별 강점과 나눠 쓰기. 총 14레슨으로 늘림
기존 l12 캡스톤은 l14 로 옮긴다(주 세션이 처리). 새 파일 `lessons-12-13.html`, 용어 `gloss-12-13.tsv`. lnum `레슨 12 / 14`, `레슨 13 / 14`.
겹침 주의: l1(도구 6범주 지도·고르는 기준), l7(코딩 도구 작동·CLAUDE.md/AGENTS.md/GEMINI.md·샌드박스·훅), l8·l9(사례 32개), l10(모델 분담 실천). 이것들은 링크(`#l1` 등)로만 잇고 다시 풀지 않는다.

| id | 레벨 | 제목 | 핵심 |
|---|---|---|---|
| l12 | L5 심화 | LLM별 강점 지도: Claude·GPT·Gemini·Grok·오픈 모델 | 회사·제품군마다 "잘하는 기능"과 대표 활용, 주의점. 모델 이름보다 오래가는 강점(생태계·입력 종류·연결된 데이터)으로 고르는 법 |
| l13 | L5 심화 | 여러 LLM 나눠 쓰기: 작업별 조합 레시피 | 작업 → 도구 라우팅표, 교차 검토(다른 회사 모델이 리뷰), 단계 분업(조사 Gemini/Perplexity → 설계 Claude → 구현 Codex 병렬 → 리뷰 다른 모델), 비용 계단식(싼 모델 먼저), 민감 자료는 로컬 오픈 모델. 마지막 .link 는 #l14 캡스톤 |

### 확인된 사실표 (이 밖의 버전·날짜·수치는 쓰지 않는다. 필요하면 "확인 필요")
- 모델 이름은 몇 달마다 바뀐다 → 본문은 "2026-11 기준" 과 함께 제품군 이름 위주. 가격 숫자 금지.
- Anthropic Claude: 2026-11 기준 Claude 5 계열(Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5). 강점으로 널리 알려진 것: 코딩 에이전트(Claude Code: 터미널·IDE·데스크톱·웹), 긴 문서 읽기·글쓰기, Artifacts(대화 안 작은 앱·문서), Projects, Skills, MCP를 2024-11 공개한 회사. 하위 에이전트·훅·플러그인.
- OpenAI: ChatGPT(GPT 계열; 2026 공개 모델명은 출처끼리 엇갈림 → 버전 쓰지 말 것), Codex = 코딩 에이전트(Codex CLI 2025-04 공개, 클라우드 Codex 2025-05 연구 미리보기: 클라우드 샌드박스에서 여러 작업 병렬 실행 후 결과를 PR로), AGENTS.md, 샌드박스 모드(read-only/workspace-write). 이미지 생성, 음성 대화, deep research(2025-02), GPTs.
- Google Gemini: 2026-11 기준 Gemini 4 계열(Google Cloud 모델 수명주기 문서 기준, 세부 이름은 쓰지 말 것). 강점: 처음부터 멀티모달(글·이미지·소리·영상)로 설계, 매우 긴 컨텍스트(Gemini 1.5 Pro 2024-02 발표 때 100만 토큰), 유튜브·영상 이해, Google 검색 연동(grounding), Workspace(Gmail·Docs·Drive) 연동, NotebookLM(내 자료 기반 답·오디오 개요 2024-09), Gemini Deep Research(2024-12), Gemini CLI(2025-06, 오픈소스, GEMINI.md).
- xAI Grok: 2023-11 첫 공개. 강점: X(트위터) 게시물 실시간 검색·여론·속보 파악, 웹 검색, Grok Imagine(이미지·영상 생성). 버전 숫자는 출처끼리 엇갈림 → 쓰지 말 것.
- Perplexity: 출처 링크가 달린 답을 주는 검색형 AI(2022-12 공개).
- 오픈 가중치 모델: Meta Llama(2023-02 첫 공개), Mistral(프랑스, 2023), Alibaba Qwen, DeepSeek(DeepSeek-R1 2025-01 공개, MIT 라이선스). Ollama·LM Studio 로 PC에서 실행 → 자료가 밖으로 안 나감, 인터넷 없이, 대신 성능·속도는 PC 사양에 달림.
- Microsoft Copilot(Microsoft 365 앱 안), GitHub Copilot(2021 미리보기), Cursor(편집기형).

### 실제 사례 후보 (출처 그대로, 다른 사례 지어내지 말 것)
- 2024-02 Google이 Gemini의 사람 이미지 생성을 역사 인물 묘사 부정확 논란으로 일시 중단(출처: Google 블로그 Prabhakar Raghavan 글, 2024-02-23).
- 2024-08 미국 5개 주 국무장관이 Grok이 대선 투표 마감일 오정보를 퍼뜨렸다며 X에 수정 요청 서한(출처: 미네소타 국무장관실 등 공동 서한, 2024-08-05). 교훈: 실시간 SNS 기반 답도 공식 출처 확인.
- 2025-07 Grok이 X에서 반유대주의 게시물을 올려 xAI가 사과·게시물 삭제(출처: xAI 공식 X 계정 성명, 2025-07). 교훈: 시스템 지시 변경이 출력에 큰 영향, 공개 발행 전 사람 검토.
- 자기 선호 편향: LLM 평가자가 자기 출력을 알아보고 더 높게 준다(Panickssery·Bowman·Feng, "LLM Evaluators Recognize and Favor Their Own Generations", NeurIPS 2024). → 교차 검토 근거.
- MT-Bench·Chatbot Arena에서 LLM-as-a-judge 위치 편향·장황함 편향(Zheng 외, 2023, NeurIPS Datasets & Benchmarks).
- FrugalGPT(Chen·Zaharia·Zou, 2023, arXiv 2305.05176): 싼 모델부터 묻고 부족하면 비싼 모델로 넘기는 계단식(cascade). 수치는 쓰지 말고 개념만.
- RouteLLM(Ong 외, LMSYS, 2024, arXiv 2406.18665): 질문마다 강한/약한 모델로 보내는 라우터 학습.
- Mixture-of-Agents(Wang 외, Together AI, 2024, arXiv 2406.04692): 여러 모델 답을 모아 한 모델이 종합.

### 레슨별 필수 내용
- l12: 표(열 3개 이하) "제품군 | 잘하는 것 | 이럴 때"로 Claude / ChatGPT·Codex / Gemini / Grok / Perplexity / 오픈 모델 / Copilot. 제품군별 `details.proc` 로 대표 활용 3개씩(구체 프롬프트 예 + 확인할 점). "벤치마크 순위로만 고르지 말 것: 내 자료 5개로 직접 비교" 노트. 모바일 실습 노트 2개 이상: (1) 같은 질문을 세 모델에 던진 비교(시뮬레이션 결과 · 가상 대략값, 특정 회사가 낫다고 단정 금지), (2) 순수 파이썬으로 "내 평가표 점수 집계"(가중치 합산) 코드, 직접 실행 결과.
- l13: 작업 → 1순위/대안 라우팅표, 레시피 5개 이상 `details.proc`(R1 자료 조사 보고서, R2 코드 기능 개발: Claude 설계 → Codex 병렬 구현 → 다른 모델 리뷰, R3 유튜브·회의 영상 요약, R4 속보·여론 파악(Grok) + 공식 출처 확인, R5 민감 문서 요약은 로컬 모델, R6 이미지·발표 자료). 교차 검토 프롬프트 예. 모바일 실습 노트 2개 이상: (1) 순수 파이썬 규칙 라우터(작업 설명 키워드 → 도구 추천, 민감 표시면 로컬 강제) 실행 결과, (2) 계단식 비용 계산(싼 모델 성공률 가정 → 평균 비용, 상대 단위로) 실행 결과. 사용자처럼 Claude Code에서 Codex CLI를 외주로 부르는 흐름 예(명령 예: `codex exec "..."` — Codex CLI 비대화 실행 명령, 2026-11 기준 공식 문서 확인 필요라고 적는다).
