# 적대적 리뷰 로그: devbase (AI 개발 환경 완전 정복, 10레슨)

검토일 2026-12-13~14. 파트 12개(00-head, 01~10, 99-tail) 전부 읽음. 빌드 `python _src/build.py devbase` → `RESULT OK 325 KB` (11 sections, 40 quizzes). 분량 순증 2.8% (277,017 → 284,889 바이트).

## 범주별 고친 수
- 틀린 정답: 0 (퀴즈 40개 정답 유일 확인). 정답 위치 쏠림 교정 9문항(1번 4/40 → 13/40)
- 사실 오류: 6
- 낡은 정보: 3
- 코드: 3 (실습·모바일 노트 코드 전부 실행. Git 2.53, Python 3.14.3, numpy 2.4.4, pandas 3.0.2, scikit-learn 1.9.1, Git Bash)
- 빠진 필수 지식: 13
- 지어낸 것: 0 (사례 9건의 연도·수치 기억 대조, 어긋남 없음)
- 교수법·일관성: 5

## 고친 곳 (lN · 전 → 후 · 이유)
- l1 · "대소문자를 구분(Linux·Mac)" → Linux 는 구분, Windows·Mac 기본 파일 시스템은 구분 안 함 · Mac(APFS 기본)은 구분하지 않음. 서버에서만 실패하는 흔한 사고
- l1 · man 행 → "Git Bash 에는 man 이 없음, --help 사용" · Git for Windows 에 man 미포함
- l2 · 모바일 노트 run.sh 크기 17 → 20 · 실행 확인(wc -c = 20)
- l3 · "2.6.12-rc3 는 전부 Git 으로 만들어졌습니다" → "Git 으로 관리해 내놓은 첫 커널 릴리스" · 커널 코드가 Git 으로 "만들어진" 것이 아님
- l5 · Colab 메뉴 "세션 다시 시작 후 모두 실행" → "세션 다시 시작 및 모두 실행(Restart session and run all), 문구는 시기에 따라 다를 수 있음" · 한글 메뉴 문구를 웹에서 확정하지 못해 단서 추가
- l5 · 수치 출처 "확장판 논문(2021)" → "MSR 2019 논문과 그 확장판(2021)" · 863,878·24.11%·4.03% 는 MSR 2019 초록의 값
- l6 · 실습 클라이언트 `urlopen(req)` → `urlopen(req, timeout=5)` · 본문이 timeout 필수라 가르치는데 실습 코드에 없었음. 출력 동일(실행 확인)
- l6 · 바꿔 보기 "계산식을 1.0 으로" → "기본값 0.5 를 1.0 으로" · 식 전체를 상수로 바꾸라는 뜻으로 읽혀 해설(1·2·4초)과 어긋남
- l6 · 결과 확인 "5번째 시도까지 성공이 안 오므로" → "성공은 5번째 시도에야 오는데" · 5번째에는 성공함
- l7 · 훅 "거짓이면 무엇이든 참이다" → "가정이 거짓이면 그 약속은 무조건 참이다" · 원문은 조건문의 진리값을 잘못 말함
- l7 · pandas "괄호를 빼면 오류가 나니" → 이 예에서는 오류 없이 전부 True 인 틀린 결과, 조건이 이어지면 ValueError · 실행 확인. 조용히 틀리는 쪽이 실제 동작
- l8 · Git 3.0 "출시일 미정, 2026-11 기준" → "2026-12 기준 미출시, 2027년 봄 목표 보도" · Phoronix 2026-11-30(2.98-rc0), GitLab 블로그 2026-09-28, git-scm BreakingChanges
- l8 · 암기법 "P 는 Position 의 P" → "P 는 Permutation, C 는 Combination. 자리·고르기로 연상" · 약자의 실제 뜻과 다름
- l9 · "SOLID 의 첫 글자들"(S·O·D 만 나열) → "SOLID 다섯 원칙 중 셋(S·O·D)" · 첫 세 글자가 아님
- l9 · `class MeanRegressor(BaseEstimator, RegressorMixin)` → `(RegressorMixin, BaseEstimator)` + 설명 한 줄 · scikit-learn 개발자 가이드의 믹스인 순서. 출력 동일([4. 4. 4.], -0.07 실행 확인)
- l10 · 점검표 "비밀이 이력에 없는가 (git ls-files)" → ls-files(현재 추적) + `git log --all --oneline -- .env`(이력) · ls-files 는 이력을 보여 주지 않음
- l4·l5·l6·l7·l8·l10 · 정답 위치를 1번으로 옮긴 9문항(l4 Q1·Q4, l5 Q3, l6 Q1, l7 Q2, l8 Q1·Q4, l10 Q2·Q4) · 1번 4, 2번 15, 3번 16, 4번 5 → 13·11·11·5. 보기 줄 순서만 바꿈
- head·tail · aiback.html 글자만 있던 곳에 링크 · 파일이 실제로 있음
- tail · 바닥글에 "사실 검토 2026-12-14"

## 추가한 내용 (빠진 필수 지식)
- l1: PowerShell 차이(touch 없음, ls -Force, 5.1 의 `>` 는 UTF-16 저장), rm -r 전 pwd·ls 확인
- l2: 환경 변수의 PowerShell(`$env:NAME`)·cmd(`set`) 문법
- l3: `git rm --cached` 로 추적만 끊기, `git add .` 뒤 status 확인
- l3: AI 코딩 도구와 Git 필수 습관 한 줄(맡기기 전 커밋, diff 읽고 커밋, 위험 명령은 승인) + aitools.html#l10 링크
- l4: 비밀번호 인증 폐지(2021-08), Git Credential Manager 브라우저 로그인, fine-grained 토큰·만료
- l4: pull 이 "divergent branches" 로 멈출 때 --no-rebase / --rebase
- l4: 룰셋(rulesets) 언급, Actions `permissions:` 최소 권한, 포크 PR 과 비밀, pull_request_target 주의, checkout v6.0.2 확인 시점
- l5: 노트북 출력에 찍힌 키·고객 데이터도 파일에 저장됨
- l6: 키가 새는 다른 길 4가지(프런트엔드 코드, .env 평문·.env.example, print·로그, GitHub 푸시 보호의 범위) + aiback.html#l4
- l6: SDK 내장 재시도와 겹침, POST 멱등 키(Idempotency-Key) + aiback.html#l1 링크(중복 서술 대신)
- l6: 포트 8765 충돌 시 대처(검증 PC 에서 실제로 다른 프로그램이 쓰고 있어 엉뚱한 401 이 옴)
- l7: SQL NULL 의 3값 논리 한 줄 + python.html#l8
- l8: 생일 역설과 √N, n비트 해시의 충돌 안전성 약 2^(n/2)
- l10: PowerShell Activate.ps1·실행 정책, python3, 잠금 파일, GitHub 100MB 제한, `git rm -r --cached .venv`

## 풀지 못한 의문 (확인 못 한 것)
- actions/checkout 의 2026-12 최신 주 버전: 검색으로는 v6.0.2(2026-01)까지만 확인. 본문에 "확인 필요" 표기
- Colab 한글 메뉴의 정확한 문구: 공식 문서에서 확인 못 함(영문 "Disconnect and delete runtime" 만 FAQ 로 확인)
- GitHub 룰셋·100MB 제한·푸시 보호 세부는 2026-12 문서를 직접 열지 못하고 검색 요약과 기존 지식으로 적음
- l5 nbconvert 출력 모양, l2 ssh 접속 줄, l4 Actions 실행 결과, l6 requests 예시는 원문대로 "실행 확인 못 함"·가상 대략값 유지
- l6 실습 5단계의 `kill %1` 은 대화형 셸 전용이라 스크립트로는 PID 로 대신 확인
- l4 본문의 "AI 활용 마스터 레슨 8" 은 외부 아티팩트 주소 링크(2곳). 열어 보지 않음
- 검증 파이썬 labenv 경로가 사라져 시스템 파이썬으로 실행. numpy 는 2.4.4(본문 2.5.5)였으나 기울기 2.996 동일
