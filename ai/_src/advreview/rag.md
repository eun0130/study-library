# 적대적 리뷰 로그: rag (RAG 완전 정복, 17레슨)

- 검수일: 2026-12-13
- 읽은 범위: `lessons-1-4/5-8/9-12.html`, `lesson-13~17.html`, `gloss-16-17.tsv`, `btrack-sources.html`, `build.py` 전부
- 빌드: `python D:/0.study/ai/rag-src/build.py` → `rag.html` 309 KB(이전 292 KB, 순증 약 5.8%), 17 sections, 51 quizzes, 경고 0
- 깨진 내부·상대 링크 0, 레슨 번호 표기 17개 모두 `/ 17`

## 범주별 수정 수
| 범주 | 수 |
|---|---|
| 1 퀴즈(문항·해설·정답 위치) | 문항 1, 오답 해설 50, 정답 위치 재배치 12레슨 |
| 2 사실 오류 | 2 |
| 3 낡은 정보·최신 보완(2026-12 확인) | 6 |
| 4 코드 실행 검증 | 6개 블록 실행, 본문과 전부 일치(수정 0) |
| 5 빠진 필수 지식 추가 | 10곳 |
| 6 지어낸 것 | 0 (논문·연도·수치 대조, 이상 없음) |
| 7 교수법·문체 | 긴 줄표 5곳 |
| 8 일관성 | 2 (RRF 상수, late interaction 정의) |

## 고친 곳
- l1 · Q3 문항 "A가 취소 기간만 말할 때 상담 시각 질문에는?" → "문서 C에는 '평일 운영'만 적혀 있습니다. '상담 시작 시각은?' 질문에는?" · 문항은 A를 말하는데 오답 해설은 C를 근거로 들어 어긋남
- l1~l17 · 정답 위치가 12개 레슨에서 Q1=1번, Q2=2번, Q3=3번으로 고정(l17은 전부 2번) → 1·2·3번 각 17문항으로 재배치 · 위치만 보고 맞힐 수 있었음. 보기 순서만 바꿈(문항 수·data-key 그대로)
- l5~l12 · 오답 `data-why` 48개가 한 줄짜리("관련성 판단에도 오류가 있습니다." 등) → "왜 틀렸나 + 그 보기가 실제로 가리키는 것" 두 문장으로 다시 씀 · SPEC 의 오답 해설 규칙(40자 이상, 빈 말 금지)
- l16 Q1, l17 Q1·Q2 · 오답 해설 3개 보강(같은 이유)
- l17 · "Late interaction은 질문과 문서를 단어 벡터 여러 개로 따로 저장" → "문서를 토큰마다 벡터로 미리 저장, 질문은 검색 때 토큰 벡터로 바꿔 비교" · 질문은 저장하지 않음, 단위는 단어가 아니라 토큰(ColBERT 원논문 arXiv 2004.12832). 용어집 `gloss-16-17.tsv` 같은 항목도 수정
- l5 · RRF 상수를 c=1 손계산값으로만 소개 → "원 논문 실험값 60, 많은 구현의 기본값" 추가 · l16 코드(k=60)와 설명이 따로 놀았음(Cormack 외 2009)
- l6 미션·l8 미션·l13 출처·l16 미션·l17 note · 긴 줄표(—) → `·` 또는 `:` · 문체 규칙
- build.py · footer 에 "내용 검수와 최신 정보 보완 2026-12-13" 추가

## 추가한 내용 (모두 기존 블록 구조 안, 라벨은 이 책이 이미 쓰는 `조금 더 깊이`)
- l3 note: 청크 크기는 토큰 기준·임베딩 최대 입력 길이, PDF 표·다단·스캔 추출 뒤 원본 대조
- l4 note: 임베딩 모델 계열(OpenAI text-embedding-3, Gemini Embedding 2, Cohere Embed v4, Voyage, BGE-M3, Qwen3-Embedding; 2026-12 확인), MTEB는 출발점, 함정 3가지(질문/문서 입력 종류, 차원 줄이기, 모델별 점수 분포). 벡터 DB·HNSW 는 agenteng#l7·l8 링크만
- l5 새 `조금 더 깊이`: 한국어 BM25 는 형태소 분석(nori)부터, RRF 60과 가중 결합, 학습형 희소 검색(SPLADE·BGE-M3). 벡터 DB별 하이브리드는 agenteng#l8 링크
- l6 새 `조금 더 깊이`: 대화형 RAG 의 독립 질문 재작성, 리랭커 계열(Cohere Rerank·Voyage rerank·Jina Reranker·BGE-reranker-v2-m3·Qwen3-Reranker)과 선택 기준
- l7 새 `조금 더 깊이`: 근거 넣는 형식(문서 경계·ID·질문은 끝에), API 인용 기능(Anthropic Citations)과 남는 검사
- l8 새 `조금 더 깊이`: Ragas 지표 4개 표(Response Relevancy 의 옛 이름 포함), 0.4 계열, LLM 심사 고정, 평가 세트 만드는 법. nDCG 는 llmeng#l6, 에이전트 평가는 agenteng#l10 링크
- l9: 색인 오염(PoisonedRAG), 임베딩 역추적(Morris 외), 삭제 반영 범위, OWASP LLM08. 상세는 aisec#l7·mlops#l9 링크
- l10: GraphRAG 3.x 의 DRIFT·basic 검색, LazyGraphRAG, ColPali(페이지 이미지 검색), ViDoRe V3 의 한계 보고. 지식 그래프 기초는 ontology#l10 링크
- l11: 긴 문맥과 RAG 를 가르는 질문 3가지(20만 토큰 기준·프롬프트 캐싱 조건·권한과 출처), 색인 없는 agentic 검색. 캐싱 계산은 llmeng#l3 링크
- l16: Contextual Retrieval 색인 비용(문서 100만 토큰당 1.02달러, 예시 조건), late chunking, 장난감 BM25 의 띄어쓰기 한계
- 용어집 4개: 형태소 분석, 독립 질문, DRIFT 검색, ColPali

## 확인한 출처 (2026-12-13)
- Anthropic Contextual Retrieval(2024-09-19): 5.7→3.7/2.9/1.9%, 50~100토큰, 20만 토큰·500쪽, 1.02달러. `/news/`·`/research/` 두 주소 모두 열림
- Microsoft GraphRAG GitHub releases: v3.3.0 이 최신. 공식 문서 query overview: local·global·DRIFT·basic
- Google 블로그: Gemini Embedding 2 정식 출시(멀티모달, 128~3072차원)
- OpenAI 문서: text-embedding-3 계열 유지, dimensions 매개변수
- Ragas: 0.4.3 (2차 자료 2건 일치, 공식 릴리스 페이지는 직접 못 봄)
- ColPali arXiv 2407.01449(ICLR 2025), ViDoRe V3 arXiv 2601.08620
- 논문 연도·저자·수치(DPR, RAG, RRF, BERT 재정렬, Lost in the Middle, Ragas, Greshake, GraphRAG, Self-RAG, HyDE, Step-back, RAG-Fusion, ColBERT, RECOMP, CRAG, RAPTOR): 본문과 일치
- B Track 저장소 표본 대조: config.py(포트 8765, text-embedding-3-small, gpt-6-luna, jev-latest, 청크 500/100~2000, K 5/20, 후보 15·20·25·30), mcp_server.py(도구명, 8780), capstone config(embeddinggemma-2) 일치

## 코드 실행
- l16 예시 1~3, l17 예시 1~3 을 시스템 파이썬으로 실행. 출력이 본문 `실행 결과`와 글자까지 같음
- l5·l8 손계산(RRF 5/6·7/12·1/2·1/4, 바꿔 보기 1·2/3·1/4·1/4, Recall·Precision·MRR) 검산, 이상 없음

## 풀지 못한 의문 / 확인 필요
- 리랭커 최신 판 번호: 2차 자료끼리 달라(Cohere Rerank 4 대 5, Voyage rerank-2.5 대 3, Jina v3 대 v3.5) 본문에는 계열 이름만 쓰고 `확인 필요` 표시
- Voyage 임베딩 최신 판(4 계열 언급은 2차 자료 1건뿐): 판 번호 없이 계열 이름만 씀
- Ragas 0.4.x: 공식 릴리스 페이지 직접 확인 못 함
- Anthropic Citations 공개 시점(2025-01), PoisonedRAG·Morris 외·late chunking 의 arXiv 번호: 이번에 웹으로 다시 열어 보지 않고 기억으로 적음
- l13~l15 의 파일·행 번호 인용은 표본(설정 상수)만 대조. 행 번호 전수 대조는 안 함
- `data-why` 40자 미만 9개 남음(l1~l4, l13~l15 쪽, 30자대). 내용은 맞아 그대로 둠
- `verify.py` 는 15레슨 기준의 옛 검사라 돌리지 않음(17레슨으로 고치는 일은 이번 범위 밖)
- 책 구조가 SPEC 과 다름(퀴즈 3문·`자격증 연결`·`더 공부할 것` 블록 없음). 퀴즈 수·블록 라벨을 바꾸지 말라는 규칙에 따라 그대로 둠
