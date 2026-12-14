# 적대적 리뷰 로그 — llmeng (LLM 엔지니어링 완전 정복)

검수일 2026-12-13. 파트 12개 전부 읽음. 수정 43곳, 순증 약 2.4% (246,215 → 252,103 바이트). 빌드 `RESULT OK 293 KB` (11 섹션, 퀴즈 40).

## 범주별 수정 수
- 틀린 정답·해설: 5
- 사실 오류: 3
- 낡은 정보(2026-12 확인): 13
- 코드·출력: 2 (나머지 실습 출력은 전부 본문과 일치)
- 빠진 필수 지식 추가: 12
- 교수법·일관성: 8

## 고친 곳 (lN · 전 → 후 · 이유)
- l1 · 미션 답 「opt.step() 직전이나 backward() 직전에 지운다」 → 「backward() 전에 지운다, backward 와 step 사이에 지우면 기울기가 사라진다」 · 원문대로 하면 학습이 멈춤(사실 오류)
- l1 · 미션 문제 「손실은 줄지만 결과가 이상」 → 「줄다가 출렁이고 2, 1 에 못 닿음」 · 같은 식 넘파이 재현(w 2.72, b 0.03)
- l1 · Keras 예측 해설 「3번 만에는 크게 줄지 않음」 → 「매번 약 36% 감소, 5.07 → 3.22 → 2.05」 · 직접 계산
- l1 · TFLite → 「TFLite(2024-09 LiteRT 로 개명)」 · Google Developers Blog 2024-09-04
- l1 · Transformers v5 「PyTorch 주 프레임워크」 → 「유일한 백엔드, 정식 5.0.0 은 2026-01」 · HF 블로그, GitHub 릴리스
- l2 · 추가 note: 추론 모델 API 는 temperature·top_p 를 안 받는 경우(GPT-5 계열, Claude Opus 4.7), temperature 0 도 재현 보장 아님 · OpenAI 포럼, 이관 안내(2차 출처라 본문에 「API 문서 확인」 표기)
- l3 · 캐시 표 기준 2026-11 → 2026-12 확인, 읽기 「더 낮은 곳도 있음」 → 「대부분 모델」 · Anthropic 가격 문서
- l3 · 함정에 1시간 캐시 손익(2번 호출 1.05, 3번째부터 이득) 추가 · 직접 계산, 공식 문서와 일치
- l3 · Q2 오답 해설(보기는 5번인데 「3번째 이전에」) → 「5번까지 기다릴 필요 없음」 · 보기와 해설 불일치
- l3 · usage 필드 이름 「공식 문서 확인」 → cache_creation_input_tokens, cache_read_input_tokens 명시
- l3 · 더 공부할 것에 컨텍스트 엔지니어링 링크(llm.html#l8) · 중복 금지라 링크만
- l4 · Gemma 4 「2026년」 → 「2026년 4월」(역사, 사례) · Google 블로그, 보도(2026-04-02)
- l4 · 라이선스 표 기준 2026-11 → 2026-12 확인 · DeepSeek-V3 모델 카드 직접 확인(코드 MIT, 모델은 Model License 그대로)
- l5 · safetensors 「2020년대 초」 → 2022
- l5 · v5 역사 「2025-12」 → 「2025-12 발표, 2026-01 정식」, 「PyTorch 중심」 → 「PyTorch 만」
- l5 · apply_chat_template 「버전 확인」 → v5 부터 BatchEncoding 반환 · v5.0.0 릴리스 노트
- l5 · 추가: dtype 함정(v4 기본 float32 → v5 기본 auto, torch_dtype → dtype) · v5.0.0 릴리스 노트
- l5 · 함정에 weights_only 한 줄 + aisec.html#l1 링크
- l5 · Q4 정답 보기 문장(「AutoTokenizer 는 아무 모델의 토크나이저와 섞어 써도」) → 「어떤 모델과 짝지어도 항상 올바른 결과」 · 뜻이 안 통하던 문장
- l5 · 더 공부할 것 TGI 「l9 에서 비교」(l9 에 없었음) → 유지보수 모드 안내 + l9 링크 · 책 안 불일치
- l6 · NER 예시 출력 서울 start 9, end 11 → 8, 10 · 직접 계산(문자 위치)
- l6 · 추가: pipeline 기본 NER 모델은 영어용, 한국어 모델 지정 필요
- l6 · 추가: JSON 부탁 대신 구조화 출력 기능 먼저(링크 llm.html#l4, agenteng.html#l4)
- l6 · 더 공부할 것에 ModernBERT(2024-12, 8,192 토큰) · arXiv 2412.13663, HF 블로그
- l7 · 훅 「4비트로 줄인 나머지」 → 「눈금 하나로 4비트로 줄인」 · 조건 빠짐
- l7 · 추가: AutoGPTQ·AutoAWQ 지원 종료, GPTQModel·llm-compressor 로 이동 · Transformers 문서, vLLM 문서, AutoAWQ README
- l7 · 미션 답 「12명 안팎」 → 「9~12명, 10명 안팎」 · 검산(64~72GB 기준)
- l7 · 결과 확인에 그룹 32 답(32개, 오차 약 0.084) 추가 · 실행
- l8 · Ollama 기본 컨텍스트: 「문서 확인」 → VRAM 단계별 4k/32k/256k, OLLAMA_CONTEXT_LENGTH, 잘림 함정 · docs.ollama.com context-length
- l8 · 「llama.cpp 바탕으로 알려져 있고」 → 2025-05(v0.7) 자체 엔진 추가 · Ollama 블로그
- l8 · 함정 추가: -cloud 모델은 ollama.com 서버에서 계산(2025-09~) · Ollama 블로그 Cloud models
- l8 · Q1 오답 보기 「Ollama 는 클라우드에서 모델을 호스팅한다」 → 학습 프레임워크 보기로 교체 · 클라우드 모델이 생겨 오답이 참이 됨(틀린 정답 위험)
- l8 · 「투기적 디코딩」 → 「추측 디코딩」 · l2 와 용어 통일
- l9 · 엔진 표에 TGI 행(유지보수 모드) · HF TGI 공식 문서
- l9 · --api-key 는 /v1 등만 보호, 프록시·방화벽 필요 · vLLM 보안 문서
- l10 · Q3 오답 「가이던스 0 으로」 → 「15 로 올린다」 · CFG 를 끄면 호출이 절반이라 강한 학습자가 정답이라 주장 가능
- l10 · 플로 매칭 항목에 SD3(2024) 이후 주류라는 점과 원리 유지 설명
- 용어집 · 요약 2줄(현행 도구, -cloud·컨텍스트) 보강, 푸터에 재검수일

## 추가한 내용 목록
추론 모델의 샘플링 인자 제한 / 1시간 캐시 손익 / v5 dtype 기본값 / v5 chat template 반환형 / weights_only / 구조화 출력 / ModernBERT / 양자화 도구 세대교체 / Ollama 기본 컨텍스트와 잘림 / Ollama 클라우드 모델 / TGI 유지보수 모드 / vLLM api-key 범위

## 코드 실행
l1~l10 실습 코드 전부 실행(Python 3.14, numpy 2.4, scikit-learn 1.9). 출력이 본문과 모두 같음.
실행 못 함: l1 2단계 PyTorch 코드(이 PC 에 torch 없음. 같은 수식을 넘파이로 돌려 2.01 0.99 확인). 모바일 실습 노트의 transformers·Ollama·vLLM·diffusers 코드는 원래 「가상 대략값」 표기.

## 손계산 검산 (이상 없음)
softmax 표, top-p 0.899, 캐시 비율 1.24/0.69/0.51, 0.255/0.0666 달러, KV 327,680 바이트·2.68GB, 70B 39.4GB, 대역폭 상한 19.7/177.4, 208 동시 요청, 1,024/328 MiB, ᾱ 표, WER 0.5, 영상 토큰 30,720·900배·3,600배, F1 0.67, MRR 0.58.

## 풀지 못한 의문
- GPT-5 계열과 Claude Opus 4.7 의 샘플링 인자 제한은 포럼·이관 안내(2차 출처)로만 확인. 본문에 「API 문서 확인」으로 표기.
- vLLM gpu-memory-utilization 기본 0.9 는 이번 검색으로 재확인 못 함. 본문의 「버전 확인」 유지.
- Anthropic 캐시 최소 길이 숫자는 확인 못 해 넣지 않음.
- TGI 저장소 보관(archive) 날짜는 2차 출처뿐이라 쓰지 않음.
- l8 훅의 「초당 100토큰」은 출처 없는 일반 서술. 장비마다 달라 그대로 둠.
