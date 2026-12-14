# 적대적 리뷰 로그: AI-Native 추적성과 KPI (kpi)

- 리뷰 날짜: 2026-12-13 (웹 확인 기준 연월 2026-12)
- 대상: `D:/0.study/ai-native-kpi/trace-kpi.html` (13개 section: pre, l1~l10, glossary, setup), `simulator.html`
- 기준: `ADVREVIEW.md`, `ai-native-kpi/src/spec.md`, study-artifact SKILL 2-1 절

## 원본과 결과물의 관계 (확인한 것)

- 조립 스크립트는 없음. 파일 비교로 확인:
  - `body.html` = `head.html` + `lessons-a.html` + `lessons-b.html` + `lessons-c.html` + `setup.html` + `foot.html` (각 파트가 그대로 부분 문자열로 1번씩 들어 있음)
  - `trace-kpi.html` = `<head>`·`<style>` + `body.html` + `<script>` (body.html 전체가 부분 문자열로 들어 있음)
  - `simulator.html` = `sim-head.html` + `model.js`(마지막 `module.exports` 줄만 빠짐) + `ui.js`
- 줄바꿈이 섞여 있음: `trace-kpi.html` 은 전부 CRLF, `body.html` 은 파트마다 LF/CRLF 혼재. 반영할 때 대상 파일의 줄바꿈을 그대로 유지함.
- 반영 방법: 파트 파일(head, lessons-a/b/c, setup)을 Edit 로 고친 뒤, 고치기 전 파트 문자열을 `body.html` 과 `trace-kpi.html` 에서 찾아(각 1회 일치 확인) 고친 파트로 바꿈. 반영 뒤 5개 파트가 두 파일에 각각 1번씩 들어 있음을 다시 확인.
- 건드리지 않은 것: `*.bak-*`, `<head>`, `<style>`, `<script>`, `foot.html`, `model.js`, `ui.js`, `sim-head.html`, `simulator.html`, 공용 자산.

## 범주별 수정 수

| 범주 | 수 |
|---|---|
| 1 틀린 정답·퀴즈 | 2 (l5 Q3 보기 재작성, 정답 위치 쏠림 9문항 재배치) |
| 2 사실 오류 | 3 |
| 3 낡은 정보 | 7 |
| 4 코드 | 1 수정, 6개 실행 확인 |
| 5 빠진 필수 지식 | 9 |
| 6 출처 보강 | 5 |
| 7 교수법 | 1 |
| 8 일관성 | 1 |

## 고친 곳 (lN · 전 → 후 · 이유)

### 사실 오류
- l1 역사 · "2005 HIS가 Automotive SPICE 첫 발표" → "2005 AUTOSIG(SPICE User Group 자동차 분과)가 발표, HIS는 2007년부터 협력사 심사에 사용" · VDA QMC 안내와 PAM 개정 이력은 첫 발표 주체를 AUTOSIG 로 적음. HIS 2007 은 위키백과 기준으로 표기.
- l5 사례·힌트·Q3 · Copilot 문서 인용 "Draft pull requests created by Copilot cloud agent must be reviewed and merged by a human", "시킨 사람은 승인할 수 없다" → 현재 문서 문장 "your approval of a Copilot pull request won't count toward the required number", "Another reviewer must approve the pull request before it can be merged" 로 교체하고 "승인 필수 규칙을 켠 저장소에서만 작동"이라는 조건을 명시 · 2026-12 docs.github.com "Review output from Copilot" 페이지에 옛 인용문이 없음. 조건 없는 "승인할 수 없다"는 과장.
- l10 프리셋 표 · "속도 배수 0.85 (C1 기반)", "2.25 (C4 기반)" → "METR 2025 실험의 19% 느려짐에서 1 ÷ 1.19", "Peng 외 2023 의 55.8% 빨라짐에서 1 ÷ (1 − 0.558)" · C1·C4 는 spec.md 사실 시트의 내부 번호인데, 본문 l9 에서는 C1 = 불일치율, C4 = override 율이라 학습자가 KPI 로 오독함. 환산식도 검산해 적음.

### 낡은 정보 (2026-12 기준)
- pre, l3, l10(blindspot 표), setup(요청서 위험), glossary 출처 · "Jira 10.3 지원은 2026-12-05 에 끝납니다" → "이미 끝났습니다(2026-12-13 재확인), 11.3 LTS(지원 종료 2027-12-03)로 올릴 계획이 먼저" · Atlassian End of Support Policy 와 10.3 릴리스 노트에서 날짜 확인. 리뷰 시점에 이미 지남. (5곳)
- l1 역사 · ASPICE 4.1 미리보기판(2026-04, 확정 여부 확인 필요) 한 줄 추가 · vda-qmc.de 에 PAM 4.1 Preview 게시.
- setup 구성 A · sphinx-needs 9.4.0, sphinx-test-reports 4.1.0 이 새로 나옴 → 새 판으로 다시 빌드해 같은 결과임을 적고, 판 고정 권고 추가.

### 코드
- l4 실습 `coverage()` · 링크마다 세던 분자를 요구마다 세도록 수정(`reqs = sorted(set(...))`) · 한 요구에 시험 링크가 둘이면 분자가 2로 세어져 100% 를 넘는 잠재 오류. 본문 데이터의 출력(2/3 = 66%)은 그대로.
- 실행 확인(Python 3.14.3): l3 정규식, l4 suspect·커버리지, l6 kappa, l9 T1~T3 모두 본문 "예상 결과"와 일치. setup 의 Sphinx-Needs 예제도 scratchpad venv 에서 다시 빌드(경고 없음), `coverage.py` 출력과 hash 3개가 본문과 일치.
- 검산: l6 쉬운 예시 κ = 0.28/0.48 = 0.583, 실습 κ = 0.34/0.54 = 0.63, l10 Amdahl 1.25배 모두 맞음.

### 퀴즈
- l5 Q3 · 정답 "agent가 만든 draft PR은 사람이 리뷰하고 merge해야 한다" → "승인이 필수인 저장소에서는 시킨 사람 말고 다른 사람이 승인해야 merge된다", 오답·해설도 현재 문서에 맞춤.
- 정답 위치 · 1번 4 / 2번 19 / 3번 7 → 10 / 10 / 10 · l1 Q1, l2 Q1, l4 Q1, l5 Q2, l9 Q1, l10 Q1 은 1번으로, l4 Q3, l9 Q3, l10 Q3 은 3번으로 보기 순서만 옮김. 문항 수·문구·해설은 그대로. 30문항 모두 `data-ok` 1개, 오답마다 `data-why` 있음.

### 일관성
- l8 미션 모범답안 · "정의가 공개되지 않았고" → "'AI 가 만들고 엔지니어가 승인한 신규 코드'라는 설명뿐이고 세는 방법이 공개되지 않았으며" · 표 3 의 Google 행 보강과 맞춤.

## 추가한 내용 (필수 지식·출처)

- l1 `.note` · 표준이 요구하는 추적 구간: ASPICE 4.0 의 구간(요구·아키텍처·상세 설계·검증 수단·검증 결과)과 추적성·일관성이 한 실천 항목으로 묶인 점, ISO 26262-8 6절의 안전 요구 추적성. "원문 대조 필요" 표기.
- l2 실습 결과 확인 · JQL `linkedIssues` 함정 2개(방향 문구·대소문자, 한 단계만 찾음).
- l3 실습 결과 확인 · 정규식이 "UTF-8", "SHA-256" 도 통과시키는 오탐(실행 확인).
- l4 실습 결과 확인 · 뼈대 코드의 한계 3개(8글자 hash 충돌, fail 결과도 닿은 것으로 셈, 뜻이 같은 고쳐 쓰기).
- l6 관리 표 2행 · 입력 방어(프롬프트 주입), 반복성(판정이 갈리면 Unknown).
- l6 `.note` · kappa 함정 3개: Landis·Koch 눈금, 쏠림(100건 예시 κ 약 −0.05, 검산함), "사람 Fail 인데 agent Pass" 건수를 따로 세기, 표본 50~100건의 오차.
- l7 `.note` · 짝 지표도 속는다(굿하트의 법칙이 한 단계 아래에서 되풀이).
- l7 6번 근거 · MISRA C:2025(2025-03)와 AI 생성 코드 언급(벤더 해설 기준, 원문 확인 필요).
- l8 표 2 · DORA 지표 영문 정식 이름과 리드타임 구간, SPACE 행 신설(Forsgren 외, ACM Queue 2021), DX Core 4 와의 관계.
- l8 `.note`·역사 · DORA 2025 는 처리량만 양의 관계로 바뀌었고 안정성은 여전히 음의 관계("AI adoption does continue to have a negative relationship with software delivery stability"), AI 코드 불신 39% → 30%.
- l8 표 1·표 3 · METR 후속의 과제 선택 편향(30~50%), Google 75% 의 조건("엔지니어가 승인한", Cloud Next 발언), Shopify 메모 날짜(사내 2025-03, 공개 2025-04-07).
- l9 `.note` · 수식의 한계 6개(작은 분모, 분모 줄이기, T2 가 C3 에 기대는 점, 중앙값이 가리는 것, DORA 지표와 구간·이름 차이, P5 의 시간 지연).
- l9 사례 · dora.dev 안내서의 사용 경고(목표값 일괄 지시는 Goodhart, 지표 하나만 보기, 팀 간 비교).
- l10 쉬운 예시 · Amdahl 한계값(1 ÷ 0.6 = 약 1.67배).
- l10 프리셋 표 · "리뷰가 막히는 경우"의 조건값과 inner + outer 결과(merge 15.5, 리드타임 19주대)를 model.js 실행값으로 보충.
- l7·glossary 출처 · Meta 보도의 원 출처(The Information 이 본 사내 메모, 공식 발표 아님).
- setup · Jira Data Center 의 PAT 로 토큰 인증을 먼저 시험해 보라는 안내와 CI 비밀값 보관.
- glossary 출처 목록 · 위 추가 항목의 출처와 확인 등급 6줄 갱신.
- 분량: body.html 115,568자 → 121,787자, 순증 5.4%.

## 웹으로 확인한 것 (2026-12)

- Atlassian End of Support Policy: Jira Software 10.3 EOS 2026-12-05, 11.3 EOS 2027-12-03.
- dora.dev/guides/dora-metrics (2026-01-05 갱신): 지표 5개의 이름·정의·묶음이 본문과 일치.
- Google Cloud 블로그 DORA 2025 발표문: 처리량 양의 관계, 안정성 음의 관계, 90% 사용, 30% 불신.
- metr.org 2026-02-24: 57명, 800개 이상, −18%(−38%~+9%), −4%(−15%~+9%), "an unreliable signal" 모두 본문과 일치.
- the-decoder 2026-09-08: Meta 인용문 "the quality, speed, and complexity of the work" 일치.
- Semafor 2026-04-24: Google 75% 일치.
- vda-qmc.de: ASPICE 첫 발표 2005 AUTOSIG, 4.0 표지 2023-11-29, 4.1 Preview 2026-04.
- PyPI: Sphinx 9.2.0, sphinx-needs 9.4.0, sphinx-test-reports 4.1.0.

## model.js 와 본문 대조

- `node` 로 프리셋 5개를 돌린 값이 l10 표와 모두 일치: 기본 merge 16.2 / 17.1 / 19.7, 검증 완료 13.1 / 12.6 / 18.0, 존재율 92 / 96 / 100, 유효 76 / 76 / 98, 숨은 불일치 68 / 90 / 8. 느림 16.2 / 14.9 / 16.7. 빠름 16.2 / 19.7 / 23.4, 리드타임 2.1주. 100% 기준선 유효 81 / 79 / 98, 숨은 83 / 98 / 8. 리뷰 막힘 inner 12.4, 리드타임 21.5주.
- 계산식 오류는 찾지 못함. model.js 는 고치지 않음.
- 적어 둘 점: "링크 존재율"은 (유효 + 숨은 불일치 + suspect) ÷ 누적 merge 로, 빠진 링크만 뺀 값. 본문 설명과 어긋나지 않음. 속도 배수 0.85 와 2.25 는 환산값(0.84, 2.26)을 반올림한 것.

## 풀지 못한 의문 (확인 필요)

- ASPICE 4.0 PAM 원문의 SWE.1 성과 문구와 "추적성·일관성이 한 BP"라는 요약, ISO 26262-8 6절·11절 문구: 표준 원문을 열지 못함. 본문에 "원문 대조 필요"로 둠.
- MISRA C:2025 의 AI 생성 코드 문구: 도구 벤더 해설로만 확인.
- DORA 2025 보고서 본문(팀 유형 7개, AI 역량 모델 7개 이름): 발표문만 확인해 본문에 넣지 않음.
- JQL `linkedIssues` 의 두 번째 인자 동작(방향 문구, 대소문자): Jira Data Center 10.3 실물에서 확인하지 못함. 본문에 "우리 판에서 확인 필요".
- Xray Data Center 의 PAT 인증, Traceability Report 세부, 가격: 여전히 미확인(설치 환경 없음).
- spec.md 사실 시트 중 웹으로 다시 보지 않은 것: Stripe Minions, Uber uReview, AMD·Nvidia·삼성·SK hynix 보도, Faros·Uplevel·Stanford·GitClear 수치, AI-DLC 저장소 버전, arXiv 2601.10220 인용문. 기억과 어긋나는 점은 없었으나 2026-12 재확인은 하지 않음.
- hero 문구 "10개 레슨"과 `.lnum` "레슨 n / 10" 은 진도 표시 0/13 과 숫자가 다르지만(먼저 읽기 1 + 부록 2 포함), 레슨 수 표기는 건드리지 않음.
- `foot.html` 의 "2026-11-24 기준" 문구는 본문 밖이라 그대로 둠. 이번 리뷰로 일부 사실은 2026-12 기준이 됨.

## 검증 결과

- `html.parser` 검사(`trace-kpi.html`, `src/body.html`): 안 닫힌 태그 0, 짝 안 맞는 태그 0, 중복 id 0, 깨진 `#` 앵커 0, lesson section 13, 퀴즈 30(정답 1개씩, 오답 해설 누락 0). RESULT OK.
- 빌드 명령은 따로 없음(조립 스크립트 없음). 게시·quizcheck·Jev 호출 안 함.
