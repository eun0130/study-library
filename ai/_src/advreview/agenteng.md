# 적대적 리뷰 로그: agenteng (에이전트 공학 완전 정복)

- 일자: 2026-12-13
- 범위: `_src/agenteng/00-head.html`, `01~10.html`, `99-tail.html` 전부 읽음
- 빌드: `python build.py agenteng` → `RESULT OK 316 KB` (11 섹션, 퀴즈 40)
- 분량: 파트 합계 266,312 → 275,843 바이트 (+3.6%)
- 레슨 id·수·순서, 퀴즈 수, 클래스, 블록 라벨, data-key 는 바꾸지 않음

## 범주별 수정 수

| 범주 | 수 |
|---|---|
| 1 틀린 정답 | 0 (40문항 모두 정답 유일, 해설 일치) |
| 2 사실 오류 | 4 |
| 3 낡은 정보 | 7 |
| 4 코드 | 0 (10개 실습 모두 실행, 출력이 본문과 일치) |
| 5 빠진 필수 지식 | 9 |
| 6 지어낸 것·출처 | 1 |
| 7 교수법 | 1 |
| 8 일관성·링크 | 3 |

## 고친 곳

### 사실 오류
- l2 훅 · "단계별로 생각하라 한 문장 = Wei 등" → Kojima 등 zero-shot CoT · 그 한 문장은 Kojima 등(2022) 논문이고 Wei 등은 풀이 예시를 보여 주는 few-shot 방식
- l2 역사 1번 고리 · Wei 단독 → Wei(예시)와 Kojima(한 문장)를 구분해 적음 · 위와 같은 이유
- l10 사례 · "초록에 따르면 pass^1 소매 약 61%, 항공 약 35%" → 본문 결과 표의 61.2%, 35.2% 이고 초록은 "50% 미만, 소매 pass^8 25% 미만" · arXiv 2406.12045 초록과 Table 2 대조
- l10 쉬운 예시 · "5번 중 4번은 한 번쯤 틀린다" → "4번 연속 맡기면 약 79% 확률로 한 번 이상 틀린다" · pass^4 = 0.21 의 뜻을 잘못 옮긴 문장

### 낡은 정보 (2026-12 확인)
- head · "2026년 11월 기준" → 12월 재대조 사실과 대상 버전 추가
- l4 버전 확인 · 1.0 이후 상태 없음 → 2.0 전까지 호환 유지 방침, 변경 기록 최신 1.x(1.5), create_agent·init_chat_model·@tool 유효 · docs.langchain.com 변경 기록
- l5 예시 2 해설 · "출력 모양은 버전에 따라 다름" → version="v2" 는 .value/.interrupts 객체, 옛 방식은 "__interrupt__" 키이고 문서가 이전을 권함 · LangGraph interrupts 문서, GraphOutput 레퍼런스
- l5 역사 · LangGraph 1.0(2025-10) 추가, interrupt 블로그 날짜를 "2024-12-14" → "2024년 12월" · 일자는 재확인하지 못함
- l6 훅·핵심 개념 3 · "시작 예제는 다섯 줄" → 지금 공식 시작 튜토리얼은 FunctionAgent 부터 만드는 순서임을 밝힘 · developers.llamaindex.ai Getting started
- l6 사례 · 기본 임베딩 모델명(text-embedding-ada-002)과 권장 명시 모델(text-embedding-3-small) 추가, 출처 주소·확인 연월 갱신
- l9 역사 · AutoGen 이 Microsoft Agent Framework(2025-10 발표, 2026-04 1.0)로 이어지고 유지보수 모드임을 추가 · Microsoft devblogs, AutoGen 저장소 안내

### 지어낸 것·출처
- l4 예시 2 · "힌트가 없으면 스키마를 만들 수 없습니다"(근거 없는 단정) → "공식 문서는 타입 힌트를 필수로 안내"

### 교수법
- l10 훅 · tau-bench 수치가 2024년 모델의 것임을 훅과 사례에 명시 (지금 모델 성능으로 외울 위험)

### 일관성·링크
- l1, l3 더 공부할 것 · "모델 문서에서 찾아보세요" → `llmeng.html#l3`(프롬프트 캐싱) 링크
- l10 통제 수단 · 캐싱에 `llmeng.html#l3` 링크
- l8 역사 · pgvector 0.8.0 공개 시점(2024-10) 추가
- l7 Chroma 기본값 · 재확인 연월, SPANN 은 설정을 줘도 무시된다는 문서 내용 추가

## 추가한 내용 (모두 기존 블록 안)
- l1 더 공부할 것 · MCP 한 줄 + `aitools.html#l4` 링크 (본문은 aitools 4~6강에 있어 링크만)
- l2 `.note` · 추론 모델을 쓸 때 달라지는 것: CoT 문구 불필요, 추론 강도·예산 조절
- l3 `.note` · 컨텍스트 엔지니어링: 정의, context rot, 압축·구조화 메모·서브에이전트·필요할 때 읽기, 캐시 깨짐 함정 (Anthropic 2025-09-29). 창 계산과 캐싱은 `llmeng.html#l3`, 쉬운 설명은 `aitools.html#l10` 링크
- l3 쓰기 정책 · 메모리 오염(인젝션이 장기 기억에 남는 문제) + `aisec.html#l2`
- l4 더 공부할 것 · MCP 도구를 create_agent 에 연결(langchain-mcp-adapters)
- l5 함정 (4) · recursion_limit 기본값이 버전마다 크게 달라 직접 지정해야 함
- l6 표 1행 + `.note` · LlamaIndex 에이전트 API(FunctionAgent, AgentWorkflow, Context, 비동기 실행)
- l8 `.note` · 표 밖의 후보(검색 엔진·클라우드 관리형 벡터 검색)
- l9 핵심 개념 1 · 핸드오프 용어 / 함정 (4) 위임 지시 누락 / `.note` MCP 와 A2A(Agent Card, Task 상태, 언제 쓰나, 함정)
- l10 `.note` · 채점기 3종, 역량 평가 대 회귀 평가, 최종 상태 채점, 0% 과제 점검 (Anthropic 2026-01-09)
- 용어집 · 컨텍스트 엔지니어링, 압축, 핸드오프, MCP, A2A 5개 / 한 장 요약 1줄 / footer 검수일

## 중복 검사 결과
- MCP: aitools l4~l6 에 본문 있음 → 링크만
- 프롬프트 캐싱·컨텍스트 윈도: llmeng l3 에 있음 → 링크만
- 컨텍스트 엔지니어링: aitools l10 은 용어 수준, llm l8 은 언급 수준 → 에이전트 운영 관점 4줄만 l3 에 추가
- A2A: rag l14 에 한 번 언급뿐 → l9 에 한 문단 추가

## 코드 실행
- 10개 레슨 `따라 하는 실습` 코드를 단계 순서대로 이어 붙여 Python 3.14 + numpy 2.4 로 실행. 출력이 본문 예상 결과와 모두 같음(l7 의 recall·스캔 수, l8 의 시뮬레이션 값 포함).
- `모바일 실습 노트` 의 프레임워크 코드(LangChain, LangGraph, LlamaIndex, Chroma, pgvector SQL)는 실행 확인 못 함. API 이름과 import 경로만 공식 문서로 대조함.

## 풀지 못한 의문
- l2 추론 모델 note: "CoT 문구 불필요"는 Microsoft 의 o1 안내에서 확인했고 OpenAI 문서의 해당 문장은 직접 확인하지 못해 본문에 `확인 필요` 표시
- l5: interrupt 블로그 글의 정확한 날짜, recursion_limit 의 정확한 기본값(레퍼런스는 10007, 2차 자료는 25·1000·9999 로 엇갈림) → 본문은 범위로만 적음
- l8: Milvus·Qdrant 저장소 생성 연월, Weaviate 라이선스 세부, pgvector 최신 패치 번호(유통사 표에 0.8.7) 는 원 저장소에서 재확인하지 못함. 본문 값은 그대로 둠
- l9: A2A 1.1 후보판 여부와 AAIF 이관 시점은 출처가 엇갈려 본문에 적지 않음(규격 1.0, Linux Foundation 기부만 적음)
- l1·l3·l9 의 "AI 활용 마스터" 링크는 claude.ai 아티팩트 절대 주소. 다른 링크와 형식이 다르지만 대상 책이 이 묶음 밖이라 그대로 둠
- LangChain 1.0 공개일은 "2025-10" 까지만 확인
