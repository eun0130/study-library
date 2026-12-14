# 적대적 리뷰 로그: AI-DLC 완전 정복

- 대상: `D:/0.study/ai-dlc/ai-dlc.html` (본문만 Edit. head, style, script 미변경)
- 검토일: 2026-12-13. 기준: ADVREVIEW.md + study-artifact SKILL.md 2-1 절
- 실제 구성: 레슨 11개(l1~l11) + 용어집 1개 = 12섹션. 퀴즈 33개
- 검증: `html.parser` 검사 RESULT OK (태그 짝 0, 중복 id 0, 깨진 앵커 0, 퀴즈마다 보기 3·정답 1)
- 분량: 137,575 → 145,065바이트 (+7,490, 파일 전체의 약 5.4%)

## 범주별 수정 수

| 범주 | 수 |
|---|---|
| 틀린 정답(퀴즈) | 0 (33개 모두 정답 유일. 정답 위치 1번 10·2번 11·3번 12로 고름) |
| 사실 오류 | 5 |
| 낡은 정보 | 5 |
| 코드 | 0 (실행 코드 없음) |
| 빠진 필수 지식 추가 | 9 |
| 지어낸 것·출처 없는 수치 | 4 |
| 공식처럼 쓴 해석 표시 | 6 |
| 일관성 | 1 |

## 확인한 출처 (2026-12-13)

- AWS DevOps 블로그 "AI-Driven Development Life Cycle: Reimagining Software Engineering", Raja SP, 2025-07-31 (본문 직접 확인)
- `awslabs/aidlc-workflows`: README, CHANGELOG, `docs/guide/04-phases-and-stages.md`, `05-scopes-and-depth.md`, `10-state-and-audit.md`, `glossary.md`, `13-customization.md`
- AWS for Industries 블로그 "AI-Driven Development Lifecycle for Financial Services", 2026-05-26
- Google Cloud DORA 2025 발표 글, dora.dev 지표 변천, IBM DORA 설명
- Atlassian KB·커뮤니티(필수 필드 validator), Analytics India Magazine(Wipro)

## 고친 곳

### 사실 오류
- l1 · "사내망 Claude Code + 사내 GitHub만으로 완결, 저장소·키·기록이 네트워크 밖으로 안 나감" → 워크플로우는 사내 git으로 돌지만 모델 호출 때 프롬프트·코드 일부가 모델 쪽으로 전송됨, 승인 경로 확인 · 보안상 틀린 단정
- l1 · "4단계 협업 루프"인데 동작을 다섯 개 나열 → 의도 뒤 ①~④로 번호 정리 + "4단계는 이 책의 정리, 원전은 계획→질문→사람 검증 뒤 구현 패턴" · 글자 수 불일치, 공식 용어 아님 (AWS 블로그)
- l2 · Unit of Work 대응 "(에픽·스토리)" → "(에픽. 원전 블로그의 대응)" · 블로그 원문 "Epics are replaced by Units of Work"
- l6 · "DO-178C, ECSS, IEC 62443 인증 환경에서 requirements-as-code로 이미 검증된 관행" → 표준이 요구하는 것은 추적성·형상관리이지 방식이 아님, 도구 예(Doorstop, Sphinx-Needs), 심사원 합의 필요 · 표준이 이 방식을 인정한 것처럼 읽힘
- l7 · "Jira 기본 기능만으로는 전환 시 필드 강제 불가" → Data Center 기준이며 Jira Cloud는 Field Required Validator 기본 제공 · 판에 따라 다름 (Atlassian KB, 커뮤니티)

### 낡은 정보
- l1 · 안정판 2.11.4(2026-11-13) → 2.12.0(2026-12-09), 2.0 정식판 2026-06-18, 2.12.0 팀 방식 추가 · CHANGELOG
- l2 · "최신 워크플로우(2.11.4, 2026년 11월)" → 2.12.0, 구성 동일(5단계 33스테이지 재확인) · docs/guide/04
- l5 · 근거 ④ "2026년 11월 기준 2.11.4" → 2026년 12월 기준 2.12.0, 호환 깨지는 변경 포함
- 용어집 · DORA 지표 4개 → 2024년 재작업률 추가로 5개, 복구시간 이름 보강 · dora.dev
- footer · 기준 2.11.4 → 2.12.0, 적용 설계가 AWS 공식이 아님을 명시

### 지어낸 것·출처 없는 수치
- l5 · Mantle "약 10만 줄 Rust" → 출처에서 확인 못 함(확인 필요). 40명 1년 → 6명 76일은 확인(AWS for Industries 2026-05-26, 도구는 Kiro)
- l5 · Wipro "3개월치 작업을 20시간으로" → 20시간 워크숍 보도만 확인, "3개월치" 환산은 확인 필요
- l5 · re:Invent 2025 "생산성 10~15배" → 세션 원문 확인 못 함(확인 필요)
- l5 · 유럽 금융기관 12명 15기능 → 3명 35기능: 확인됨. 출처와 익명 기관임을 덧붙임

### 공식처럼 쓴 해석 표시
- l2 · "적응형 심도(adaptive rigor)" → 이 책이 붙인 이름, 공식은 adaptive workflows·scope·depth
- l2 · Intent 대응 "(에픽·피처)" → 이 책의 해석
- l2 · Mob Elaboration 대응 "(백로그 그루밍, 스프린트 계획)" → 이 책의 해석. 정의를 블로그 원문(팀 전체가 AI 질문·제안을 검증)에 맞춤. 2.x 가이드 용어집에는 이 용어 없음
- l2 · Bolt "작업 단위 하나를 도는 주기" → 2.x 용어집은 "작업 단위 하나 이상을 묶은 Construction 납품 조각"(`bolt-plan.md`)
- 용어집 · Bolt, Mob Elaboration 같은 내용 반영, "1~3일"은 이 책의 보정
- footer · D1~D5, C1~C7, 첫 5일, 전환 기준 수치는 이 책의 적용 설계

### 표현 정밀화
- l5 · DORA "AI 사용률 90%" → 업무에 AI를 쓴다는 응답 90%, 설문 기간, 보고서 정식 이름. "30% 거의 또는 전혀" → 조금만(23%)·전혀(7%)
- l10 · "AI 도입이 안정성을 낮춘다고 일관되게 보고" → 2024·2025 2년 연속 상관 보고 (인과 아님)
- l1 · 공개일 2025-07-31, 저자, 글 제목 명시. Q1 해설도 맞춤

## 추가한 내용 (필수 지식)

1. l2 · 사람이 멈춰 서는 곳: 스테이지별 사람 승인 게이트(실제 사람 메시지 필요), 단계 경계 검증 게이트 3개(자동 추적성 검사), "자동으로 계속" 설정의 위험
2. l2 · scope 예시: bugfix 9/33, classic 18/33(기본값), enterprise 33/33
3. l5 · 벤더 숫자 읽는 법: 단일 과제·워크숍, 비교 기준이 추정치, Kiro 성과와 AI-DLC 절차 구분
4. l5 · DORA도 설문 상관이며 AI-DLC 팀만 잰 것이 아님 (비교의 공정성)
5. l5 · 방법론 비교 표: 애자일·스크럼, 스펙 주도 개발(Kiro spec, GitHub Spec Kit), V 모델·ASPICE
6. l5 · 보안: 룰 파일·문서 프롬프트 인젝션, 최소 권한, 비밀값, 지어낸 패키지 이름
7. l6 · AI 채점 함정 3개: 비결정성(모델·프롬프트 버전 기록), 자기 채점 편향, 모델 변경 시 재측정
8. l10 · 골든셋 10건의 통계 한계(8/10의 95% Wilson 구간 약 49~94%, 직접 계산), 사람 승인 품질 지표
9. l11 · 반문 2행: 규제 과제의 도구 적격성(ISO 26262-8, DO-330), 승인 도장 찍기 위험

## 2-1 절 필수 블록 누락 (기록만, 신규 작성 안 함)

l1~l11 전 레슨에 아래 여섯 블록이 모두 없다 (클래스 `hook`, `ex`, `chain`, `case`, `practice`, `memo` 0건).
- `.hook` 오프닝 훅
- `쉬운 예시` (`.ex`)
- `꼬리에 꼬리를 무는 역사` (`ol.chain`)
- `실제 사례` (`.case`, 출처 필수)
- `따라 하는 실습` (`.practice`)
- `외우는 법` (`.memo`)

hero 에 실행 환경 안내 줄도 없다. 현재 구조는 왜 필요할까 → 비유 → 핵심 개념 → 조금 더 깊이 → 미션 → 퀴즈 → 연결 고리.

## 풀지 못한 의문

- Mantle "약 10만 줄 Rust", Wipro "3개월치", re:Invent "10~15배": 원 출처 미확인. DVT214 세션 영상 원문 대조 필요
- AI-DLC 백서(whitepaper) 원문은 받지 못했다. Bolt·Unit 정의는 블로그와 2.x 용어집으로만 대조
- "초기 공개판에서 Operations 가 placeholder" 는 1.x 저장소 기록으로 직접 확인하지 못했다 (현 문서의 `classic` = "V1-style Inception + Construction" 과는 부합)
- 2.x 문서 전체(2,700여 파일)를 다 읽지 않았다. "Mob Elaboration 없음", "ASPICE·ISO 26262 대응표 없음"은 가이드 6개 문서와 CHANGELOG 검색 기준
- Jira Cloud/Data Center validator 차이는 KB·커뮤니티 글 기준. 사내 판에서 확인 필요
- l3~l4, l7~l11 의 사내 수치(L5 19건, 75%, 10%, 주차 계획 등)는 조직 내부 설계라 외부 검증 대상이 아님. 책 안 일관성만 확인
- 프롬프트는 "12레슨"이라 했으나 번호 붙은 레슨은 11개 (용어집 포함 12섹션)
