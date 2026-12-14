# AI 엔지니어링 로드맵 — 레슨 매핑 (자동 생성: gen.py)

## 00. 준비 운동 (선택)
- **기초 산수**: basic#l1 수와 자릿값: AI는 숫자만 안다, basic#l10 총정리: 손으로 뉴런 하나 계산하기 | 수학이 두려울 때만. 레슨 1~10 전부

## 01. 수학 및 기초
- **선형대수**: math#l2 벡터와 행렬 첫걸음: 데이터를 숫자 표로, math#l3 내적·노름·유사도, 행렬곱과 역행렬, math#l8 고유값·SVD·PCA: 데이터의 주된 방향 찾기
- **미적분학**: math#l4 미분과 연쇄법칙: 학습의 계산 도구 | 선택: dl#l3 역전파 계산과 기울기 문제
- **확률 및 통계**: math#l6 확률과 베이즈 정리, 기댓값과 분포, math#l7 통계와 가설검정: 표본으로 전체를 판단하기 | 선택: math#l9 정보이론과 추정: 손실함수가 그 모양인 이유
- **최적화**: math#l5 경사하강법: 내리막으로 학습하기, math#l10 최적화 심화: 제약, 옵티마이저, 수치 안정성, 자동미분
- **이산수학** (새): devbase#l7 이산수학 1: 집합·명제 논리·진리표·불리언, devbase#l8 이산수학 2: 경우의 수·조합·비둘기집·그래프·관계 | 선택: algo#l6 그래프
- 실무 결과물: math#l5 경사하강법: 내리막으로 학습하기
- 자격증: ADsP, 빅데이터분석기사, ADP

## 02. 프로그래밍 기초
- **Python**: python#l1 변수·자료형·제어문, python#l2 함수와 컬렉션, python#l3 클래스·모듈·예외·파일
- **SQL**: python#l8 SQL 핵심 | 선택: cert#l3 SQLD: 데이터 모델링과 SQL 기본·활용
- **자료구조 및 알고리즘**: algo#l1 알고리즘과 빅오, algo#l2 배열·연결 리스트·스택·큐, algo#l3 해시·트리·힙, algo#l4 정렬과 이진 탐색, algo#l5 재귀·분할 정복·백트래킹, algo#l6 그래프, algo#l7 동적 계획법과 그리디 | 선택: algo#l8 AI 탐색: A*·minimax·MCTS, algo#l9 메타휴리스틱과 지식 표현, algo#l10 대규모 알고리즘
- **객체지향 프로그래밍** (새): python#l3 클래스·모듈·예외·파일, devbase#l9 객체지향 설계: 캡슐화·상속 vs 합성·인터페이스·dataclass, 그리고 fit/predict 약속 | 클래스 문법은 python l3, 설계 원칙은 새 레슨
- **Git 및 GitHub** (새): devbase#l3 Git 기초: 저장소·커밋·브랜치·되돌리기, devbase#l4 GitHub 협업: 원격·PR·리뷰·충돌 해결·Actions 맛보기 | 선택: master#l8 에이전트 병렬 활용
- **Linux 및 명령줄** (새): devbase#l1 명령줄 첫걸음: 경로, 파일, 디렉터리, 셸, devbase#l2 셸 실전: 파이프·리다이렉션·권한·프로세스·환경 변수·ssh
- 실무 결과물: devbase#l10 캡스톤: 재현 가능한 AI 프로젝트 폴더
- 자격증: SQLD

## 03. AI를 위한 Python
- **NumPy**: python#l4 NumPy
- **Pandas**: python#l5 Pandas
- **Matplotlib**: python#l6 시각화와 EDA
- **Scikit-learn**: python#l7 전처리와 Pipeline | 알고리즘 자체는 05장 머신러닝
- **Jupyter Notebook** (새): devbase#l5 Jupyter·Colab 실전: 셀 순서 함정, 재현성, 노트북에서 스크립트로 | 선택: python#l10 성능·재현성·품질
- **Python API** (새): devbase#l6 Python 으로 웹 API 부르기: 요청·JSON·상태 코드·재시도·API 키 | 선택: aitools#l3 도구 호출의 메시지 흐름
- 실무 결과물: python#l7 전처리와 Pipeline
- 자격증: 빅데이터분석기사 실기, AICE

## 04. 데이터 엔지니어링
- **데이터 수집** (새): dataeng#l2 데이터 수집 1: 파일·API·DB·로그·CDC, dataeng#l3 데이터 수집 2: 웹 스크래핑·robots.txt·저작권·개인정보
- **데이터 정제** (새): python#l5 Pandas, dataeng#l4 데이터 정제 심화: 데이터 계약·스키마 검증·중복·품질 지표 | 선택: mlops#l2 데이터 품질과 거버넌스
- **데이터 전처리** (새): python#l7 전처리와 Pipeline, dataeng#l5 전처리 심화: 텍스트·날짜·범주·LLM 학습/RAG 용 정리
- **ETL 및 ELT 파이프라인** (새): mlops#l3 빅데이터 처리와 저장, dataeng#l6 ETL·ELT 직접 짜기: sqlite 로 추출·변환·적재, 멱등성, dataeng#l7 파이프라인 오케스트레이션: 스케줄·DAG·재시도·백필 | 개념은 mlops l3, 직접 짜기는 새 레슨
- **데이터 웨어하우징** (새): dataeng#l8 데이터 웨어하우스: 스타 스키마·OLAP·DuckDB·레이크하우스 포맷 | 선택: mlops#l3 빅데이터 처리와 저장
- **피처 엔지니어링** (새): ml#l8 특성 공학 · 불균형 · 튜닝, dataeng#l9 피처 엔지니어링 심화: 시간 누수·윈도 집계·피처 스토어 실전 | 선택: mlops#l5 실험 관리와 피처 스토어
- 실무 결과물: dataeng#l10 LLM 시대 데이터 파이프라인과 캡스톤: 수집→정제→청킹, 품질 대시보드
- 자격증: 빅데이터분석기사, ADP, Databricks

## 05. 머신러닝
- **지도 학습**: ml#l1 머신러닝 개요
- **비지도 학습**: ml#l7 비지도 학습
- **강화학습**: apps#l4 강화학습 기초와 MDP, apps#l5 벨만 방정식과 Q-learning, apps#l6 심층 강화학습: DQN·정책경사·PPO | 선택: robot#l9 로봇 학습: 모방학습·강화학습·sim2real
- **회귀 및 분류**: ml#l3 선형 회귀와 정규화, ml#l4 로지스틱 회귀와 분류 평가, ml#l5 kNN · 나이브 베이즈 · SVM, ml#l6 결정 트리와 앙상블
- **군집화**: ml#l7 비지도 학습 | 비지도 학습과 같은 레슨. 한 번만 읽기
- **모델 평가**: ml#l2 과적합과 편향-분산, ml#l4 로지스틱 회귀와 분류 평가 | 선택: defect#l4 평가 지표: 정확도의 함정, defect#l6 알고리즘 비교와 교차 검증
- **하이퍼파라미터 튜닝**: ml#l8 특성 공학 · 불균형 · 튜닝 | 선택: defect#l7 하이퍼파라미터 튜닝
- 실무 결과물: defect#l12 실전 배포와 캡스톤
- 자격증: ADsP, AICE, ADP, AWS ML Engineer

## 06. 딥러닝
- **신경망**: dl#l1 퍼셉트론과 활성화 함수, dl#l2 순전파·손실·역전파 직관, dl#l3 역전파 계산과 기울기 문제, dl#l4 옵티마이저와 학습률, dl#l5 규제와 정규화
- **CNN**: dl#l6 CNN | 선택: apps#l1 이미지와 비전 과제, apps#l2 객체 검출: IoU·mAP·NMS, apps#l3 분할·ViT·CLIP
- **RNN 및 LSTM**: dl#l7 RNN·LSTM·어텐션
- **트랜스포머**: dl#l8 Transformer
- **PyTorch**: python#l9 PyTorch 기초
- **TensorFlow** (새): llmeng#l1 딥러닝 프레임워크 지도 | PyTorch와 비교해 배우기
- **GPU 컴퓨팅**: cuda#l1 GPU는 왜 빠를까, cuda#l3 스레드 · 블록 · 그리드, cuda#l7 메모리 계층과 공유 메모리 | 선택: aiback#l8 GPU 인프라·분산 학습·Ray: 데이터 병렬·모델 병렬·FSDP
- 실무 결과물: dl#l10 전이 학습과 경량화
- 자격증: AICE, Google ML Engineer, NVIDIA

## 07. 자연어 처리
- **토큰화**: llm#l1 텍스트를 숫자로: 전처리와 TF-IDF, llm#l5 BERT·GPT와 사전학습
- **단어 임베딩**: llm#l3 임베딩: 뜻을 숫자 좌표로
- **어텐션 메커니즘**: dl#l7 RNN·LSTM·어텐션, dl#l8 Transformer | 06장 트랜스포머와 같은 레슨
- **트랜스포머 아키텍처**: dl#l8 Transformer, llmeng#l2 GPT 내부 한 바퀴 | dl l8 은 06장에서 읽음. 여기선 GPT 내부만
- **텍스트 분류** (새): llmeng#l6 NLP 과제 실전 | 선택: defect#l11 텍스트로 결함 찾기: 커밋 메시지 분류
- **개체명 인식** (새): llmeng#l6 NLP 과제 실전
- **시맨틱 검색**: rag#l4 임베딩과 벡터 검색 | 선택: llmeng#l6 NLP 과제 실전
- 실무 결과물: llmeng#l6 NLP 과제 실전
- 자격증: NVIDIA Gen AI

## 08. 대규모 언어 모델
- **LLM 기초**: llm#l2 LLM과 생성형 AI란 무엇인가 | 선택: master#l1 AI 지도: AI, 머신러닝, 딥러닝, 생성형 AI, LLM, master#l2 LLM은 어떻게 글을 쓰나 | 활용 마스터 l1~2 는 쉬운 판. 둘 중 하나
- **GPT 아키텍처** (새): llm#l5 BERT·GPT와 사전학습, llmeng#l2 GPT 내부 한 바퀴
- **오픈소스 LLM** (새): llmeng#l4 오픈소스 LLM 지도 | 선택: aitools#l12 LLM별 강점 지도: Claude·GPT·Gemini·Grok·오픈 모델
- **프롬프트 엔지니어링**: llm#l4 프롬프트 엔지니어링 | 선택: master#l3 프롬프트 엔지니어링 실전 | llm l4 이론, master l3 실전. 겹치면 master 쪽 사례만
- **컨텍스트 윈도우** (새): llmeng#l3 컨텍스트 윈도우 공학 | 선택: aitools#l2 채팅 앱 뒤에서 일어나는 일
- **토큰화**: llm#l5 BERT·GPT와 사전학습 | 07장과 같은 내용. 건너뛰기
- **파인튜닝**: llm#l7 파인튜닝과 PEFT, defect#l9 LLM 학습 1: 데이터 준비, defect#l10 LLM 학습 2: LoRA와 QLoRA 직접 해 보기 | 선택: master#l5 나에게 맞추기 2: 파인튜닝
- **모델 양자화** (새): dl#l10 전이 학습과 경량화, llmeng#l7 양자화 실전 | 선택: llm#l10 서빙·비용·멀티모달
- 실무 결과물: defect#l10 LLM 학습 2: LoRA와 QLoRA 직접 해 보기
- 자격증: AWS AI Practitioner, Google Gen AI Leader, AWS GenAI Pro

## 09. 생성형 AI
- **텍스트 생성**: master#l2 LLM은 어떻게 글을 쓰나, llmeng#l2 GPT 내부 한 바퀴
- **이미지 생성**: dl#l9 생성 모델 | 선택: master#l13 AI 디자인 지도, master#l14 이미지 프롬프트 문법, master#l17 고급 이미지 편집과 나만의 스타일
- **오디오 생성** (새): llmeng#l10 생성형 미디어 엔지니어링 | 선택: master#l11 음악 제작, apps#l7 음성·추천 딥러닝
- **비디오 생성** (새): llmeng#l10 생성형 미디어 엔지니어링 | 선택: master#l10 동영상과 영화 제작
- **확산 모델**: dl#l9 생성 모델, llmeng#l10 생성형 미디어 엔지니어링
- **멀티모달 AI**: llm#l10 서빙·비용·멀티모달 | 선택: rag#l10 GraphRAG와 멀티모달 RAG
- **비전-언어 모델** (새): apps#l3 분할·ViT·CLIP, llmeng#l10 생성형 미디어 엔지니어링
- 실무 결과물: llmeng#l10 생성형 미디어 엔지니어링
- 자격증: AWS AI Practitioner, NVIDIA Gen AI

## 10. RAG 시스템
- **문서 처리**: rag#l1 RAG는 왜 필요한가, rag#l2 준비와 질문의 두 파이프라인, rag#l3 문서 수집과 청킹 | 선택: rag#l15 멀티모달 캡스톤과 평가 설계 | llm l6 은 RAG 맛보기. rag 책을 읽으면 생략
- **임베딩**: rag#l4 임베딩과 벡터 검색 | 기초는 07장 llm l3
- **벡터 데이터베이스**: rag#l4 임베딩과 벡터 검색 | 선택: agenteng#l7 벡터 DB 원리와 Chroma: HNSW·IVF·거리 척도·메타데이터 필터
- **청킹 전략**: rag#l3 문서 수집과 청킹, rag#l16 RAG 개선 실험실 ①: 조각과 질문 다듬기
- **검색 전략**: rag#l6 리랭킹과 질문 재구성, rag#l10 GraphRAG와 멀티모달 RAG, rag#l11 Agentic RAG와 설계 선택
- **리랭킹**: rag#l6 리랭킹과 질문 재구성 | 선택: rag#l17 RAG 개선 실험실 ②: 고르기·압축·교정·실험 설계
- **하이브리드 검색**: rag#l5 키워드와 하이브리드 검색
- **RAG 평가**: rag#l8 RAG 품질을 평가하는 법, rag#l13 B Track RAG 비교 실험 | 선택: rag#l9 권한과 최신성을 지키는 운영, rag#l12 작은 RAG 설계와 논문 읽기, rag#l14 RAG를 MCP와 Agent에 연결하기
- 실무 결과물: rag#l12 작은 RAG 설계와 논문 읽기
- 자격증: AWS GenAI Pro, Azure AI-103

## 11. AI 에이전트
- **에이전트 아키텍처** (새): llm#l8 에이전트와 도구 사용, agenteng#l1 에이전트 아키텍처 패턴 | 선택: master#l6 AI 에이전트의 원리
- **도구 호출**: aitools#l3 도구 호출의 메시지 흐름 | 선택: aitools#l2 채팅 앱 뒤에서 일어나는 일
- **함수 호출**: aitools#l3 도구 호출의 메시지 흐름 | 도구 호출과 같은 것(이름만 다름). 한 번만 읽기
- **에이전트 메모리** (새): agenteng#l3 에이전트 메모리: 단기·장기·에피소드·요약 | 선택: master#l4 나에게 맞추기 1: 지시·메모리·RAG
- **계획 및 추론** (새): agenteng#l2 계획과 추론: ReAct·Plan-and-Execute·Reflection
- **멀티 에이전트 시스템**: master#l8 에이전트 병렬 활용, agenteng#l9 오케스트레이션과 멀티 에이전트: 상태·재시도·타임아웃·병렬·감독자 | 선택: master#l7 나만의 에이전트 만들기
- **MCP**: aitools#l4 MCP란 무엇인가, aitools#l5 MCP 동작 원리: 메시지와 수명주기, aitools#l6 MCP 서버 만들고 연결하기 | 선택: rag#l14 RAG를 MCP와 Agent에 연결하기
- **에이전트 오케스트레이션** (새): agenteng#l9 오케스트레이션과 멀티 에이전트: 상태·재시도·타임아웃·병렬·감독자, agenteng#l10 에이전트 평가와 비용 통제: 궤적·LLM 심판·예산·실패 분석
- 실무 결과물: agenteng#l10 에이전트 평가와 비용 통제: 궤적·LLM 심판·예산·실패 분석
- 자격증: Azure AI-103, AWS GenAI Pro

## 12. AI 프레임워크 및 라이브러리
- **LangChain** (새): agenteng#l4 LangChain 핵심: 모델·프롬프트·체인(LCEL)·도구
- **LangGraph** (새): agenteng#l5 LangGraph: 상태 그래프·체크포인트·사람 승인
- **LlamaIndex** (새): agenteng#l6 LlamaIndex: 데이터 커넥터·인덱스·쿼리 엔진
- **Hugging Face** (새): llmeng#l5 Hugging Face Hub 와 Transformers
- **Transformers** (새): llmeng#l5 Hugging Face Hub 와 Transformers | 선택: defect#l10 LLM 학습 2: LoRA와 QLoRA 직접 해 보기 | Hugging Face 와 같은 레슨
- **vLLM** (새): llmeng#l9 서빙 엔진: vLLM
- **Ollama** (새): llmeng#l8 로컬 실행: Ollama·llama.cpp
- 실무 결과물: agenteng#l5 LangGraph: 상태 그래프·체크포인트·사람 승인
- 자격증: NVIDIA Gen AI, Databricks

## 13. 벡터 데이터베이스 및 스토리지
- **원리 (ANN·HNSW)** (새): algo#l10 대규모 알고리즘, agenteng#l7 벡터 DB 원리와 Chroma: HNSW·IVF·거리 척도·메타데이터 필터
- **Chroma** (새): agenteng#l7 벡터 DB 원리와 Chroma: HNSW·IVF·거리 척도·메타데이터 필터
- **Pinecone · Weaviate · Milvus · Qdrant** (새): agenteng#l8 벡터 DB 고르기: Pinecone·Weaviate·Milvus·Qdrant·pgvector
- **PostgreSQL + pgvector** (새): agenteng#l8 벡터 DB 고르기: Pinecone·Weaviate·Milvus·Qdrant·pgvector
- 실무 결과물: agenteng#l8 벡터 DB 고르기: Pinecone·Weaviate·Milvus·Qdrant·pgvector
- 자격증: AWS GenAI Pro

## 14. AI 백엔드 및 API 개발
- **REST API** (새): aiback#l1 HTTP 와 REST API 설계
- **FastAPI · Flask** (새): aiback#l2 FastAPI 첫 서버와 Pydantic 검증
- **스트리밍 응답 · WebSocket** (새): aiback#l3 스트리밍 응답: SSE · WebSocket · LLM 토큰 스트리밍
- **인증** (새): aiback#l4 인증·권한·속도 제한: API 키·OAuth 2.0·JWT·비밀 관리
- **백그라운드 작업** (새): aiback#l5 백그라운드 작업과 큐: 작업 큐·Celery/RQ·재시도·멱등성
- 실무 결과물: aiback#l5 백그라운드 작업과 큐: 작업 큐·Celery/RQ·재시도·멱등성
- 자격증: Azure AI-103

## 15. MLOps 및 LLMOps
- **실험 추적 · 모델 버전 관리** (새): mlops#l5 실험 관리와 피처 스토어, aiback#l9 실험 추적과 버전: MLflow · DVC 실습
- **MLflow · DVC** (새): aiback#l9 실험 추적과 버전: MLflow · DVC 실습
- **모델 모니터링**: mlops#l7 모니터링과 드리프트 | 선택: forecast#l11 예측을 운영하기, defect#l12 실전 배포와 캡스톤
- **CI/CD 파이프라인** (새): mlops#l6 배포 전략, aiback#l10 CI/CD 와 LLMOps 관측 가능성: 평가 게이트·트레이싱·OpenTelemetry
- **모델 평가 (LLM)**: llm#l9 평가와 안전, agenteng#l10 에이전트 평가와 비용 통제: 궤적·LLM 심판·예산·실패 분석 | 선택: rag#l8 RAG 품질을 평가하는 법
- **관측 가능성** (새): aiback#l10 CI/CD 와 LLMOps 관측 가능성: 평가 게이트·트레이싱·OpenTelemetry
- 실무 결과물: aiback#l10 CI/CD 와 LLMOps 관측 가능성: 평가 게이트·트레이싱·OpenTelemetry
- 자격증: AWS ML Engineer, Google ML Engineer, Databricks

## 16. AI 인프라 및 배포
- **Docker** (새): aiback#l6 Docker: 이미지·컨테이너·Dockerfile·GPU 컨테이너
- **Kubernetes · 모델 서빙** (새): mlops#l6 배포 전략, aiback#l7 Kubernetes 와 모델 서빙 배포: 파드·디플로이먼트·오토스케일 | 선택: llmeng#l9 서빙 엔진: vLLM
- **클라우드 컴퓨팅 · AWS / Azure / GCP**: mlops#l4 클라우드 AI 서비스 | 선택: cert#l6 클라우드 입문 3종: AWS AI Practitioner, Azure AI-901, Google Gen AI Leader, cert#l8 클라우드 실무: AWS ML Engineer, Azure AI-103·AI-300, cert#l9 전문가급: Google ML Engineer, AWS GenAI Pro, Databricks, NVIDIA
- **GPU 인프라 · 분산 학습 · Ray** (새): aiback#l8 GPU 인프라·분산 학습·Ray: 데이터 병렬·모델 병렬·FSDP | 선택: cuda#l10 라이브러리와 생태계
- 실무 결과물: aiback#l7 Kubernetes 와 모델 서빙 배포: 파드·디플로이먼트·오토스케일
- 자격증: AWS AI Practitioner, AWS ML Engineer

## 17. AI 보안 및 거버넌스
- **모델 보안** (새): mlops#l9 AI 보안, aisec#l1 AI 위협 모델링: 자산, 공격면, 공급망, 모델 탈취
- **프롬프트 인젝션 방어** (새): aitools#l11 도구 시대의 보안과 신뢰, aisec#l2 프롬프트 인젝션 방어 실습 | 선택: llm#l9 평가와 안전
- **가드레일** (새): aisec#l3 가드레일 설계: 입출력 필터, 구조화 출력, 정책 엔진
- **AI 레드팀 활동** (새): aisec#l4 AI 레드팀 운영: 범위, 시나리오, 자동화, 보고
- **데이터 프라이버시** (새): mlops#l8 공정성·설명가능성·프라이버시, aisec#l5 프라이버시 공학과 거버넌스 실행
- **책임 있는 AI**: mlops#l8 공정성·설명가능성·프라이버시 | 프라이버시와 같은 레슨
- **AI 거버넌스**: mlops#l10 규제와 표준 | 선택: cert#l10 거버넌스 자격과 학습 계획: AIGP, ISO 42001, CPMAI, 시험장 전략, aisec#l5 프라이버시 공학과 거버넌스 실행
- 실무 결과물: aisec#l4 AI 레드팀 운영: 범위, 시나리오, 자동화, 보고
- 자격증: AIGP, ISO/IEC 42001

## 18. 실전 AI 프로젝트
- **AI 챗봇** (새): aisec#l6 캡스톤 1: AI 챗봇
- **RAG 지식 어시스턴트** (새): aisec#l7 캡스톤 2: RAG 지식 어시스턴트 | 선택: rag#l12 작은 RAG 설계와 논문 읽기
- **AI 코딩 어시스턴트** (새): aisec#l8 캡스톤 3: AI 코딩 어시스턴트 | 선택: aitools#l7 코딩 AI 도구의 작동 방식
- **추천 엔진** (새): aisec#l9 캡스톤 4: 추천 엔진 | 선택: ml#l9 시계열 · 추천 · 이상 탐지, apps#l7 음성·추천 딥러닝
- **AI 리서치 에이전트** (새): aisec#l10 캡스톤 5: AI 리서치 에이전트
- **더 해 볼 프로젝트**: defect#l12 실전 배포와 캡스톤, forecast#l12 캡스톤: 내 업무 예측 프로젝트
- 실무 결과물: aisec#l10 캡스톤 5: AI 리서치 에이전트
- 자격증: 학습 계획·시험장 전략

## 실무 + 자격증 4단계
- 1단계 · 기초 (01~05장): ADsP → SQLD → 빅데이터분석기사 필기·실기 / 결과물: 재현 가능한 프로젝트 폴더, 결함 예측 모델
- 2단계 · 딥러닝·LLM (06~10장): AICE → AWS AI Practitioner 또는 Google Gen AI Leader / 결과물: LoRA 미세조정, 작은 RAG
- 3단계 · 엔지니어링 (11~16장): AWS ML Engineer · AWS GenAI Pro · Azure AI-103 중 회사 클라우드 하나 / 결과물: 에이전트 평가, FastAPI 서빙, CI/CD
- 4단계 · 보안·실전 (17~18장): AIGP 또는 ISO/IEC 42001 (거버넌스 담당이면) / 결과물: 레드팀 보고서, 캡스톤 5개 포트폴리오

## 로드맵 밖 선택 과목
- 온톨로지: 지식 그래프 (10장 RAG 의 GraphRAG 와 함께)
- AI 로봇: 피지컬 AI (05장 강화학습 뒤)
- 업무 예측 실전: 업무 예측 실전 (05장 뒤)
- 결함 예측 실전: 결함 예측 실전 (05·08장 뒤)
- 데이터 보고서 실전: 데이터 보고서 실전: Excel·Jira·Splunk 로 임원 보고서 (02장 Python 뒤, 결함·업무 예측과 함께)
- AI 자격증: 자격증 대비 (언제든)
- AI 활용 마스터: AI 활용 마스터: 이미지·영상·음악 활용, 논문·특허 (09장과 함께)
