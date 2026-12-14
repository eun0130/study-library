# AI 엔지니어링 로드맵 커리큘럼 (2026-11-30 확정)

18장 로드맵(사용자 제공)을 기존 학습서 레슨에 매핑하고, 빈 곳은 새 책 6권으로 채운다.
- 매핑 원본(단일 출처): `_src/roadmap/roadmap.json` → `python _src/roadmap/gen.py` → `roadmap.html`, `_src/roadmap/MAP.md`
- 원칙: 로드맵 항목마다 **주 레슨(main)** 하나 이상 + 선택 심화(more). 같은 내용이 여러 책에 있으면 주 레슨 하나만 지정하고 나머지는 "선택"으로 둔다.
- 기존 책은 그대로 둔다(진도 기록 보존). 새 책은 기존 레슨을 다시 설명하지 않고 한 줄 요약 + 링크로 잇는다.

## 기존 책의 겹치는 곳 (주 레슨 / 대체 레슨)
- LLM 기초: llm l2 / master l1~2 (쉬운 판)
- 프롬프트: llm l4 / master l3
- 에이전트 입문: llm l8 / master l6 / aitools l3
- RAG 입문: rag 책 / llm l6, master l4
- 파인튜닝: llm l7 + defect l9~10 / master l5
- 확산·멀티모달: dl l9, llm l10 (둘 다 짧은 소개)

## 새 책 공통 규칙 (SPEC.md 에 더해)
1. 먼저 `_src/SPEC.md` 전부, `~/.claude/skills/study-artifact/SKILL.md` 의 2-1 절(7번 모바일 실습 노트 포함), `assets/example-lesson.html` 을 읽는다.
2. 각 레슨의 "선행"으로 적힌 기존 레슨은 h2·핵심 개념만 Grep 으로 확인하고, 그 개념은 다시 풀지 않는다. 첫 블록 근처에 `<p class="note">먼저 읽기: <a href="xxx.html#lN">…</a> 에서 ○○를 배웠습니다. 여기서는 그다음 단계…</p>` 한 줄.
3. 설치·PC·GPU·API 키·서버가 필요한 실습은 `따라 하는 실습`을 브라우저·종이·표준 라이브러리 파이썬으로 할 수 있는 것으로 두고, 실제 도구 실습은 `모바일 실습 노트`(`.sim`, 예시 2개 이상)로 쓴다. 실제 돌린 결과만 `실행 결과`, 나머지는 `시뮬레이션 결과 · 가상 대략값`.
4. `따라 하는 실습` 코드는 **실제로 실행해 출력 확인** 후 그대로 적는다(표준 라이브러리 + numpy/pandas/scikit-learn 까지. 그 밖은 `pip install` 가능하면 설치해 확인, 안 되면 "실행 확인 못 함").
5. 라이브러리 API·버전·가격·라이선스는 2026-11 기준 공식 문서로 확인(WebSearch/WebFetch). 확인 못 하면 `확인 필요`. 버전에 따라 바뀌는 API 는 "버전 확인" 한 줄.
6. 빌드: `python D:/0.study/ai/_src/build.py <slug>` 가 `RESULT OK` 가 될 때까지. 그 뒤 `python ~/.claude/hooks/jev_router/quizcheck.py D:/0.study/ai/_src/<slug>.body.html --report D:/0.study/ai/_src/quizcheck/<slug>.md` 실행, WARN 을 고친다.
7. hero 의 "읽기 전에/뒤에" 줄에 `roadmap.html` (AI 엔지니어링 로드맵) 링크를 넣는다.

## 새 책 6권 — 레슨 계획 (id 고정: roadmap.json 이 이 id 를 가리킨다)

### devbase · AI 개발 환경 완전 정복 (로드맵 01·02·03)
- l1 명령줄 첫걸음: 경로·파일·디렉터리, 셸이란 (L1)
- l2 셸 실전: 파이프·리다이렉션·권한·프로세스·환경 변수·ssh (L2)
- l3 Git 기초: 저장소·커밋·브랜치·되돌리기 (L2)
- l4 GitHub 협업: 원격·PR·리뷰·충돌 해결·Actions 맛보기 (L3) — 선행 master l8 worktree 는 링크만
- l5 Jupyter·Colab 실전: 셀 실행 순서 함정, 재현성, 노트북→스크립트 (L2) — 선행 python l10
- l6 Python 으로 웹 API 부르기: HTTP 요청·JSON·상태 코드·재시도·API 키 보관 (L3) — 선행 python l3, 뒤 aitools l3
- l7 이산수학 1: 집합·명제 논리·진리표·불리언 (L2)
- l8 이산수학 2: 경우의 수·조합·비둘기집·그래프·관계 (L3) — 선행 algo l6 은 링크
- l9 객체지향 설계: 캡슐화·상속 vs 합성·인터페이스·dataclass·scikit-learn 의 fit/predict 약속 (L4) — 선행 python l3
- l10 캡스톤: 재현 가능한 AI 프로젝트 폴더 (git+가상환경+노트북+스크립트+README) (L5)

### dataeng · 데이터 엔지니어링 완전 정복 (로드맵 04)
- l1 데이터 엔지니어링 지도: 역할·흐름·배치와 스트림 (L1) — 선행 mlops l3 개념 링크
- l2 데이터 수집 1: 파일·API·DB·로그·CDC (L2)
- l3 데이터 수집 2: 웹 스크래핑·robots.txt·저작권·개인정보 (L3)
- l4 데이터 정제 심화: 데이터 계약·스키마 검증·중복·품질 지표 (L3) — 선행 python l5·l6, mlops l2
- l5 전처리 심화: 텍스트·날짜·범주·LLM 학습/RAG 용 정리 (L3) — 선행 python l7
- l6 ETL·ELT 직접 짜기: sqlite 로 추출·변환·적재, 멱등성 (L4)
- l7 파이프라인 오케스트레이션: 스케줄·DAG·재시도·백필 (Airflow·Dagster·Prefect 비교) (L4)
- l8 데이터 웨어하우스: 스타 스키마·OLAP·DuckDB·레이크하우스 포맷(Parquet·Iceberg·Delta) (L5)
- l9 피처 엔지니어링 심화: 시간 누수·윈도 집계·피처 스토어 실전 (L5) — 선행 ml l8, mlops l5
- l10 LLM 시대 데이터 파이프라인 + 캡스톤: 문서 수집→정제→청킹 준비, 데이터 품질 대시보드 (L6) — 뒤 rag l3

### llmeng · LLM 엔지니어링 완전 정복 (로드맵 06 TF · 07 · 08 · 09 · 12 일부)
- l1 딥러닝 프레임워크 지도: PyTorch·TensorFlow/Keras·JAX 같은 모델 세 번 쓰기 (L2) — 선행 python l9
- l2 GPT 내부 한 바퀴: 디코더 전용·인과 마스크·KV 캐시·샘플링(temperature·top-p) (L3) — 선행 dl l8, llm l5
- l3 컨텍스트 윈도우 공학: 토큰 예산·긴 문맥 성능 저하·프롬프트 캐싱·요약/압축 (L4) — 선행 aitools l2
- l4 오픈소스 LLM 지도: 오픈 웨이트 vs 오픈소스·라이선스·모델 카드·고르는 법 (L3)
- l5 Hugging Face Hub 와 Transformers: pipeline·tokenizer·model·datasets (L3)
- l6 NLP 과제 실전: 텍스트 분류·개체명 인식(NER)·시맨틱 검색, 고전 모델 vs LLM (L4) — 선행 llm l1·l3, defect l11
- l7 양자화 실전: int8·int4·GPTQ·AWQ·GGUF, 메모리 손계산 (L5) — 선행 dl l10
- l8 로컬 실행: Ollama·llama.cpp, 하드웨어 고르기 (L4)
- l9 서빙 엔진: vLLM·PagedAttention·연속 배칭·처리량 손계산 (L5) — 선행 llm l10, mlops l6
- l10 생성형 미디어 엔지니어링: 확산 원리 심화·오디오(TTS·음성 인식)·비디오·VLM (L6) — 선행 dl l9, apps l3

### agenteng · 에이전트 공학 완전 정복 (로드맵 11 · 12 · 13)
- l1 에이전트 아키텍처 패턴: 워크플로 vs 에이전트, 라우팅·체이닝·병렬·평가자 (L3) — 선행 llm l8, master l6
- l2 계획과 추론: ReAct·Plan-and-Execute·Reflection·추론 모델 (L4)
- l3 에이전트 메모리: 단기(컨텍스트)·장기(벡터/파일)·에피소드·요약 (L4) — 선행 master l4
- l4 LangChain 핵심: 모델·프롬프트·체인(LCEL)·도구 (L3)
- l5 LangGraph: 상태 그래프·노드/엣지·체크포인트·사람 승인 (L4)
- l6 LlamaIndex: 데이터 커넥터·인덱스·쿼리 엔진, LangChain 과 비교 (L4) — 선행 rag l2
- l7 벡터 DB 원리와 Chroma: HNSW·IVF·거리 척도·메타데이터 필터 (L4) — 선행 algo l10, rag l4
- l8 벡터 DB 고르기: Pinecone·Weaviate·Milvus·Qdrant·pgvector 비교·운영 (L5)
- l9 오케스트레이션과 멀티 에이전트: 상태·재시도·타임아웃·병렬·감독자 (L5) — 선행 master l7·l8
- l10 에이전트 평가와 비용 통제: 궤적 평가·LLM 심판·예산·실패 분석 (L6) — 선행 llm l9

### aiback · AI 백엔드·인프라 완전 정복 (로드맵 14 · 15 · 16)
- l1 HTTP 와 REST API 설계 (L2) — 선행 devbase l6
- l2 FastAPI 첫 서버 (Flask 와 비교), Pydantic 검증 (L3)
- l3 스트리밍 응답: SSE·WebSocket·LLM 토큰 스트리밍 (L4)
- l4 인증·권한·속도 제한: API 키·OAuth 2.0·JWT·비밀 관리 (L4)
- l5 백그라운드 작업과 큐: 작업 큐·Celery/RQ·재시도·멱등성 (L4)
- l6 Docker: 이미지·컨테이너·Dockerfile·GPU 컨테이너 (L3)
- l7 Kubernetes 와 모델 서빙 배포: 파드·디플로이먼트·오토스케일 (L5) — 선행 mlops l6
- l8 GPU 인프라·분산 학습·Ray: 데이터/모델 병렬·FSDP·Ray (L5) — 선행 cuda, dl l10
- l9 실험 추적과 버전: MLflow·DVC 실습 (L4) — 선행 mlops l5
- l10 CI/CD 와 LLMOps 관측 가능성: 테스트·평가 게이트·트레이싱·OpenTelemetry (L6) — 선행 mlops l6·l7

### aisec · AI 보안·실전 프로젝트 완전 정복 (로드맵 17 · 18)
- l1 AI 위협 모델링: 자산·공격면·공급망·모델 탈취 (L3) — 선행 mlops l9 (개념은 링크)
- l2 프롬프트 인젝션 방어 실습: 직접/간접·도구 오염·방어 계층 (L4) — 선행 aitools l11, llm l9
- l3 가드레일 설계: 입력/출력 필터·구조화 출력·정책 엔진 (L4)
- l4 AI 레드팀 운영: 범위·시나리오·자동화 도구·보고 (L5)
- l5 프라이버시 공학과 거버넌스 실행: PII 마스킹·데이터 최소화·AI 관리 체계 실행 (L5) — 선행 mlops l8·l10
- l6 캡스톤 1 AI 챗봇: 요구사항→프롬프트→대화 상태→평가 (L4)
- l7 캡스톤 2 RAG 지식 어시스턴트: 권한·출처 표시·평가 (L5) — 선행 rag 책
- l8 캡스톤 3 AI 코딩 어시스턴트: 컨텍스트 수집·도구·샌드박스·검증 (L5) — 선행 aitools l7
- l9 캡스톤 4 추천 엔진: 협업 필터링→임베딩→LLM 재정렬, 오프라인/온라인 평가 (L5) — 선행 ml l9, apps l7
- l10 캡스톤 5 AI 리서치 에이전트: 검색·읽기·종합·인용 검증 (L6) — 선행 agenteng
