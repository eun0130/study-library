# 적대적 리뷰 로그 — Splunk 완전 정복 (`D:/0.study/splunk/splunk.html`)

검수일 2026-12-13. 범위: `<header class="top">` ~ `</footer>` 본문만. head·style·script 미수정.
기준: ADVREVIEW.md + study-artifact SKILL 2-1 절. 검산 데이터: `D:/0.study/splunk/data/tutorialdata` (109,864줄, 2026-11-15~22).

## 범주별 수정 수
- 틀린 정답·퀴즈: 2 (l5 Q3 문제 재작성, l11 Q3 전제 보정) + 정답 위치 재배치 3 (l1 Q1, l7 Q1, l9 Q1)
- 사실 오류·실습 오류: 9
- 낡은 정보(2026-12 웹 확인): 9
- 예상 결과 검산(데이터 직접 집계): 21곳에 실제 값 기입
- 빠진 필수 지식 추가: 17
- 교수법(2-1 블록): 훅 12, 외우는 법 12
- 분량: 본문 151,630 → 174,432 바이트 (+15.0%)

## 고친 곳 (lN · 전 → 후 · 이유)
- l1 · "2024년 3월 인수 완료" → 3월 18일, 약 280억 달러, 문서 help.splunk.com 이전, 자격증 접수 Cisco 통합(2026-10-20) · Cisco 보도자료, Splunk 자격증 변경 FAQ(2026-10)
- l2 · "2026년 11월 기준 10.x, 확인 필요" → 10.6(2026-09-30), 10.6.1(2026-10-16) · Splunk Enterprise 10.6 릴리스 노트
- l2 · Free 라이선스 설명에 경고 누적·검색 차단·무기한 추가 · About Splunk Free(9.2~10.6)
- l2 · "튜토리얼 날짜는 과거일 수 있음" → 매일 재생성, 내려받은 날 기준 지난 7일 · Search Tutorial "What is in the tutorial data"
- l2 · 실습 2-3에 건수(109,864 / error 427 / Failed password 33,069)와 소스타입 `secure-2` 가능성 대처(`sourcetype=secure*`) 추가
- l3 · Parsing 단계가 "호스트·소스타입을 붙인다" → Input 단계에서 붙이고 Parsing 은 줄 나누기·시각·마스킹 · 데이터 파이프라인 문서
- l4 · "`index=*` 에 _internal 이 함께 나올 수 있음" → `index=*` 는 내부 인덱스 제외, `index=* index=_*` 필요 · eventcount 문서 예시
- l4 · 실습 4-1, 4-2 에 실제 건수(404 690건, 소스타입 39,532/40,088/30,244)
- l5 · 실습 5-1 "괄호를 지우면 결과가 달라질 수 있음" → 검색어에서는 NOT>OR>AND 라 같은 1,642건, where/eval 은 AND 먼저 · Search Manual Boolean expressions
- l5 · Q3 "상위 5개 상품…1만 건에서 잘림"(상황이 성립하지 않음) → "3만 행 표에 sort 를 붙였더니 1만 행" 으로 재작성, 해설 보강
- l5 · top/dedup/미션에 실제 값(WC-SH-G04 2,325 / IP 182개 / 87.194.216.51 17건, 2위 동률 주의)
- l6 · timechart BY action 에 NULL 열 설명과 `usenull=f` 추가 (action 없는 이벤트 19,814건)
- l6 · 실습 6-1, 6-2, 6-4 실제 값(요청수 13,628/12,912/12,992, 방문자 182, 오류율 13.16/13.37/13.32, small 8,340 등)
- l6 · 흔한 실수 추가: stats 뒤에는 BY 필드와 집계 열만 남음, BY 필드 없는 이벤트는 빠짐
- l7 · 실습 7-2 매출 검색에 `status=200` 추가 (실패한 구매 513건이 매출에 섞이던 논리 오류), 실제 값(Manganiello Bros. 209건 8,357.91 등)
- l7 · "파일 이름만으로 룩업이 안 되면 확인 필요" → 파일 이름으로 동작함, 안 되면 공유 범위·앱 확인. 룩업 대소문자 구분 함정 추가
- l7 · 실습 7-4 이벤트 유형을 매크로 대신 명시 검색으로 (이벤트 유형 정의의 제약을 피함)
- l7 · CIM: 애드온(TA)이 별칭·이벤트 유형·태그로 매핑, ES 탐지가 데이터 모델을 읽는다는 연결 추가
- l8 · Classic vs Studio 표에 2026-12 상태 행 추가(PDF 내보내기·사용자 정의 시각화 지원 중단 예고, HTML 대시보드 10.4 제거, Studio 미지원 기능) · 10.4·10.6 Deprecated features
- l8 · "Studio 데이터 소스 이름 확인 필요" → ds.search / ds.chain / ds.savedSearch
- l8 · 실습 8-4 "없으면 빈 결과" → 182개 중 171개가 걸림, 500이면 5개. 경보 설계 점검 4가지, 한 번/결과마다 트리거 추가
- l9 · "매직 6" 뒤에 EVENT_BREAKER 2개(UF), TZ, 설정을 두는 서버(HF/인덱서 vs 서치 헤드), syslog 직접 수신 주의(SC4S) 추가
- l9 · 실습 9-2 시간 범위 "전체 시간" 명시(로그 날짜가 과거라 0건 나옴)
- l9 · 실습 9-3 검색에 `| spath` 추가 (새 소스타입은 JSON 자동 추출이 보장되지 않음)
- l9 · 미션 답: `| delete` 는 숨길 뿐 디스크에서 지우지 않음 추가
- l10 · 명령 유형: streamstats·head 같은 중앙 스트리밍은 서치 헤드에서 돈다는 구분 추가
- l10 · join/append 서브서치 5만 행 한도, stats/eventstats/streamstats 비교 한 줄, TERM(), 값이 구체적일수록 빠른 이유, 인덱스 시점 필드의 비용 추가
- l10 · 데이터 모델 가속 행에 `tstats ... from datamodel=Web by Web.status` 예와 summariesonly 의 누락 범위 추가
- l10 · 실습 10-1, 10-2, 10-4 실제 값. "transaction 과 stats 세션 수 비슷" → 같지 않은 이유(maxpause, 메모리 한도) 명시
- l11 · 라이선스 "세부 확인 필요" → 수집량/워크로드(vCPU·SVC), 100GB 미만 60일 45회 검색 차단, 평가판 30일 5회, vCPU 라이선스 위반 없음 · About license violations, License enforcement FAQ
- l11 · 실습 11-1 "user 상속 + lab 만 허용 → main 0건" 은 실패함(user 역할의 기본 허용 인덱스가 `*`). 상속 없이 search 권한 + lab 으로 수정. Q3 전제·해설도 맞춤
- l11 · 허용 인덱스 vs 기본 인덱스, 상속은 더하기만 됨, Splunk Cloud 의 sc_admin 추가
- l12 · ES 8 용어 "확인 필요" → finding / intermediate finding / detection / analyst queue, event-based·finding-based · ES 8.x Glossary
- l12 · SPL2(Enterprise 10.2+ 리눅스 계열), Edge Processor(Enterprise 10.0+), Federated Search(S3·Snowflake 는 Cloud 전용), AI Assistant for SPL(1.3+ Enterprise 클라우드 연결), AI Toolkit(구 MLTK, 5.6.3 개명) 로 갱신 · 각 공식 문서
- l12 · 탐지 SPL 이 연습 데이터에서 0건인 이유(성공 1,599건이 내부 IP 3개뿐) 설명. 실습 12-1 임계치 5/10/50(전부 182건이라 차이가 안 보임) → 100/200/300/500 (171/45/6/5건)
- l12 · 자격증: Cloud Certified Admin, Defense Engineer·Architect 추가. ES Admin·ITSI Admin·SOAR Developer 는 Legacy 표시. Core User 60문항·60분·130달러, 접수 Cisco 이전 · splunk.com 자격증 페이지
- l12 · 관측성: 로그·지표·트레이스 구분, 메트릭 인덱스와 mstats 한 줄
- glossary · SPL2 설명 갱신, finding/detection, TERM() 추가. footer 버전·검수일·"사본 기준" 의미 명시

## 추가한 내용 목록
- 훅 12개(대부분 연습 데이터에서 직접 센 숫자), 외우는 법 12개
- 필수 지식: 불리언 우선순위, stats 뒤 필드 소실, timechart NULL, 룩업 대소문자, CIM 매핑, 경보 설계 점검, EVENT_BREAKER·TZ·설정 위치·syslog, `| delete` 한계, 중앙 스트리밍, TERM(), 인덱스 시점 필드 비용, 데이터 모델 tstats, 라이선스 위반 규칙, 허용/기본 인덱스, 역할 상속, ES 8 용어, mstats

## 풀지 못한 의문
- Splunk 를 실행하지 못했다. 모든 "사본 기준" 값은 파이썬으로 로그 파일을 직접 세어 얻었다(필드는 줄에서 처음 나오는 `key=value` 로 흉내). 화면 값과 한두 건 다를 수 있다. **실행 확인 못 함.**
- zip 자동 인식 시 secure 소스타입이 `secure-2` 가 되는지 웹으로 확인하지 못했다(본문에 "확인 필요"). `reload_tutorial.bat` 로 넣으면 `secure` 로 고정된다.
- where/eval 에서 AND 가 OR 보다 먼저라는 규칙, user 역할 기본 허용 인덱스 `*`, 상속 없는 역할에 `search` 권한만으로 검색이 되는지는 문서 기억에 근거했고 이번에 재확인하지 못했다.
- 2-1 절 필수 블록 중 `쉬운 예시`, `꼬리에 꼬리를 무는 역사`, `실제 사례`, `따라 하는 실습`(현재 라벨은 `실습`), `모바일 실습 노트` 가 12개 레슨 모두에 없다. 넣으면 순증 15% 한도를 크게 넘어 이번에는 훅·외우는 법만 넣었다. 별도 증보 작업이 필요하다.
- 현재 파일의 `<style>` 에 `.hook`·`.memo` 규칙이 없다. 공용 엔진으로 교체되기 전에는 꾸밈 없이 보인다.
- 미션 라벨 번호가 레슨과 어긋난다(l5 "미션 1", l6 "미션 2", l7 "미션 3", l8 "미션 4", l9~l12 "미션"). 라벨 변경 금지 규칙 때문에 그대로 두었다.
- 자격증 유효 기간·재인증 규칙(2026-03-01 변경)은 정책 문서를 읽지 못해 본문에 넣지 않았다.
- 워크로드·수집량 요금의 실제 가격은 공개 자료를 찾지 못했다(본문 "확인 필요").

## 검증
- html.parser 검사: 태그 짝 0 오류, 중복 id 0, 깨진 앵커 0, 퀴즈 레슨당 3개·정답 1개씩, 정답 위치 1번 11 / 2번 13 / 3번 12, `pre` 안 날 `<` 0, 긴 줄표 0.
- assemble.py 빌드는 파트 원본이 없어 돌리지 않았다.
