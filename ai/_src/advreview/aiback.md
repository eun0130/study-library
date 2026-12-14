# 적대적 리뷰 로그 — aiback (2026-12-13~14)

빌드: `python build.py aiback` → RESULT OK 325 KB, 11 sections, 40 quizzes. 파트 합계 276,868 → 287,148 바이트(+3.7%).
코드: 레슨 1~10 의 `따라 하는 실습` 전부(코드 블록 38개)를 Python 3.14.3 로 실행. 본문 예상 결과와 전부 일치. 레슨 2·3 은 FastAPI 0.135.3 + Pydantic 2.12.5 와, 스크래치 가상환경의 최신 FastAPI 0.168.0 + Pydantic 2.14.4 + Starlette 1.10.0 두 조합에서 같은 출력. 추가로 레슨 2 의 lifespan 예(`{'y': 6.0}`), 미션 1 의 네 답(200/422/422/200), 레슨 1 모바일 노트의 405 + `allow: GET`, 레슨 1 의 Content-Length 32·30·22, 레슨 9 미션의 시드 1 시뮬레이션(0.87, 0.805), 레슨 10 의 OTel API 스니펫을 실행해 확인. SPEC 의 labenv 경로는 없어 시스템 파이썬 사용.
실행 못 한 것(본문에 이미 "실행 확인 못 함" 표시): Celery, torchrun/DDP, Ray, MLflow, DVC, GitHub Actions, docker, kubectl.

## 범주별 수정 수
- 틀린 정답·해설: 0 (40문항 정답 유일성 확인, 계산 문항 전부 검산)
- 사실 오류: 2 (JWT 만료 경계, 4xx 재시도 예외)
- 낡은 정보: 9
- 코드: 1 (l4 verify 의 `<` → `<=`)
- 빠진 필수 지식 추가: 17
- 지어낸 것: 0 (사례 10건 출처·연도 재확인, 문제 없음)
- 교수법: 2 (l8 바꿔 보기 조각 수 모호, l1 "같은 해" 모호)
- 일관성: 10 (정답 위치 쏠림 10문항)

## 고친 곳
- l1 · "같은 해 의미 규칙은 RFC 9110" → "같은 2022년에 버전과 무관한 공통 의미 규칙이" · 2015 와 2022 중 어느 해인지 모호
- l1 · "4xx 는 다시 보내도 소용없고(429 제외)" → "(408 시간 초과와 429 제외)" + 멱등 키 없는 POST 자동 재시도는 이중 실행 위험 · 408 도 재시도 대상(RFC 9110)
- l1 · Idempotency-Key 초안 "2026-11 기준" → "2026-12 확인 기준" · 09 판 2026-11-21 그대로(datatracker)
- l2 · "FastAPI 0.135, Pydantic 2.12 에서 돌려 봤습니다" → 0.135.3/2.12.5 와 최신 0.168.0/2.14.4 두 조합 확인, httpx2 경고 안내 · 최신은 0.168.0(2026-12-11, fastapi.tiangolo.com release notes), 실제 실행
- l3 · EventSourceResponse "0.135 에서 확인. 버전 확인" → "0.135 와 0.168 에서 실행 확인, 옛 버전에는 없음" · 실행
- l3 · 실습 5단계 "버전 확인: 0.135" → "0.135 이상 필요. 0.168 에서도 같은 출력"
- l4 · OAuth 2.1 고리 "위험한 흐름을 빼고… 2026-11 기준 -17, 2026-10-30" → RFC 9700(2025-01) 추가, 빠지는 흐름 이름(implicit, password), PKCE 필수, "2026-12 확인, -17, 2026-10 판" · datatracker 에서 -17 의 게시일을 날짜까지 확인 못 해 월만 표기
- l4 · verify 의 `claims["exp"] < now` → `<=` + 예상 결과에 이유 한 줄 · RFC 7519 4.1.4 는 exp 시각 이전에만 유효. 출력은 그대로
- l6 · nvidia/cuda 태그 "2026-11 기준" → 두 태그 모두 2026-12 Docker Hub API 로 확인(200), 오래된 태그 삭제 정책과 latest 없음 안내 · NGC 카탈로그
- l6 · 명령 표 "docker run -e KEY=값 … (비밀은 이렇게)" → 값을 명령에 직접 적지 말고 --env-file·시크릿 · 셸 기록·docker inspect 노출
- l7 · HPA tolerance "v1.33 에서 처음 나왔으므로" → "v1.33 알파, v1.35 부터 베타로 기본 켜짐. 최신 안정판 v1.37, v1.38 은 12월 16일 예정" · kubernetes.io feature gates, v1.38 sneak peek(2026-11-23)
- l8 · 바꿔 보기 "첫 조각 30개, 나머지 10개" → "첫 조각 25개, 나머지 세 조각은 5개씩" · 4조각인데 2조각처럼 읽힘
- l10 · `actions/checkout@v4`, `setup-python@v5` → 둘 다 `@v6` · v6 존재 확인(2026-12)
- l10 · 역사 "W3C Trace Context" → "2020 · W3C Trace Context … 2020년 2월 W3C 권고" · 연도 없던 고리
- l10 · gen_ai 규칙 "2026-11 기준 Development, 저장소도 옮겨졌습니다" → "2026-12 확인, 여전히 Development, 2026년 6월 semconv v1.42.0 에서 분리" + 안정판이라는 블로그는 공식 문서와 다름 · opentelemetry.io, github open-telemetry/semantic-conventions-genai
- tail · footer "2026년 11월" → "11~12월"
- 정답 위치: l1 Q4(3→1), l2 Q4(2→4), l4 Q2(2→1), l6 Q3(3→1), l6 Q4(2→1), l8 Q1(2→1), l8 Q4(3→4), l9 Q3(2→1), l10 Q3(2→3), l10 Q4(2→4) · 전에는 1/2/3/4번 정답이 5/17/15/3, Q4 의 1번 정답 0개. 이후 11/10/13/6

## 추가한 내용
- l2 · Content-Type 누락·text/plain 이면 멀쩡한 JSON 도 422(model_attributes_type, 두 버전 실행 확인), 스레드 풀 기본 40개와 run_in_threadpool
- l3 · 스트림 도중 오류(200 이 이미 나가 상태 코드로 못 알림 → error 이벤트와 끝 신호로 성공 판단), request.is_disconnected() 로 끊김 감지, OpenAI Responses API 의 이름 붙은 이벤트
- l4 · JWT 의 iss·aud 검사와 HS256 키 길이, 공급자 API 키를 브라우저·앱에 넣지 않기(Git 에 올라간 키는 폐기), 비용 상한(max_tokens·일일 예산·지출 한도), 복제본 여러 개일 때 메모리 버킷은 한도가 N배(공유 저장소·게이트웨이), X-Forwarded-For 위조
- l5 · 긴 작업의 두 함정: 가시성 시간 초과(Celery Redis 기본 1시간)보다 긴 작업은 중복 시작, acks_late 만으로는 강제 종료된 워커의 작업이 재전달되지 않음(task_reject_on_worker_lost)
- l6 · 빌드 비밀은 ARG 가 아니라 `RUN --mount=type=secret`, -e 값은 docker inspect 로 보임, arm64/amd64 불일치(exec format error, --platform), 다이제스트 고정
- l7 · Secret 은 base64 일 뿐 암호화가 아님(Git 금지, 저장 시 암호화·RBAC·외부 시크릿), 스트리밍 파드 종료 유예(terminationGracePeriodSeconds 기본 30초), scale-to-zero 는 KEDA·Knative, HPA 자체는 v1.37 베타, ingress-nginx 2026-03 은퇴와 Gateway API, DRA(v1.34 정식)
- l8 · GPU 사용률이 낮으면 데이터 읽기 병목부터
- l9 · MLflow 3.7.0 부터 기본 저장소가 ./mlruns → sqlite:///mlflow.db, log_model 의 artifact_path → name, 추적 서버는 기본 로그인 없음
- l10 · CI 보안 세 가지(Secrets, pull_request_target 위험, 액션 SHA 고정은 devbase.html#l4 링크만), 평가 비용을 PR/야간으로 나누기, 계측 라이브러리와 관측 도구의 gen_ai 판 맞추기

중복 검사: 위 주제를 `_src/*.body.html`, aitools, rag, ai-master 에서 Grep. tj-actions·SHA 고정만 devbase l4 에 있어 링크로 처리, 나머지는 다른 책에 없음.

## 풀지 못한 의문
- OAuth 2.1 초안 -17 의 정확한 게시일. datatracker 요약에는 "October 2026" 만 보였고 원래 본문의 10-30 은 확인 못 해 월만 남김.
- MLflow 최신 버전. mlflow.org 설치 명령에 3.18.0 이 보이나 날짜 미확인이라 "3.18 대"로 표기. "3.13 부터 파일 저장소는 환경 변수 없이는 오류"라는 2차 출처 주장은 공식 확인이 안 되어 본문에 넣지 않음.
- DRA 의 v1.34 정식(2025-08)과 W3C Trace Context 권고(2020-02), RFC 9700(2025-01), EventSourceResponse 가 0.135.0 에 처음 들어왔다는 점은 이번 검색으로 재확인하지 못하고 기존 지식으로 적음.
- HPA 설정형 tolerance 가 v1.37 에서 정식이 되었다는 벤더 블로그 주장은 공식 출처로 확인 못 해 "v1.35 베타"까지만 적음.
- Celery 5.x 최신판에서 visibility_timeout 기본값·task_reject_on_worker_lost 동작은 문서 기억 기준. 본문에 "쓰는 버전에서 확인" 표시.
- OpenAI Responses API 의 이벤트 이름(response.output_text.delta, response.completed)은 2026-12 재확인 없이 적음. 본문 사례 출처에 "쓰기 전에 다시 확인" 추가.
- l6 본문의 CUDA 학습서 링크가 상대 경로(cuda.html)가 아니라 claude.ai 아티팩트 주소임. 의도인지 모르고, 링크 구조 변경이라 건드리지 않음.
- l6 예시 Dockerfile 의 `useradd` 가 COPY 뒤에 있어 코드 수정 때마다 다시 실행됨. 모바일 노트의 [6/6] 설명과 맞물려 있어 그대로 둠.
- FastAPI 0.137~0.162 사이 "Breaking Changes" 항목이 15개 있으나 내용은 읽지 못함. 이 책의 코드는 0.168 에서 그대로 돌아 영향 없음만 확인.
