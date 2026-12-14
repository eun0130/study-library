# 적대적 리뷰 로그: dataeng (데이터 엔지니어링 완전 정복)

검수일 2026-12-13. 파트 12개 전부 읽음. 빌드 `RESULT OK 287 KB` (WARN 은 아직 빌드 전인 report.html 링크뿐).
분량: 232,774 → 245,880 바이트 (+5.6%). 레슨 id·수, 퀴즈 수(40), 클래스, 라벨, data-key 변경 없음.

## 범주별 고친 수
- 틀린 정답·해설: 1 (미션 모범답안)
- 사실 오류·불완전: 2
- 낡은 정보(2026-12): 7
- 코드: 실습 36블록 + 변형·모바일 예시 전부 실행, 출력 불일치 0. "실행 확인 못 함" 1건 해소
- 빠진 필수 지식 추가: 11
- 교수법·형식: 퀴즈 정답 위치 재배치 13문항 (a3 b17 c18 d2 → a12 b11 c12 d5)

## 고친 곳
- l5 · 미션 답 "서울 NFD 길이 6" → "길이 5(서 2 + 울 3)" · 실행 검산(len=5). "한글"은 6 이 맞아 훅·퀴즈는 그대로
- l3 · 야놀자·여기어때 "민사 결과 확인 필요" → 서울고법 2021나2034740, 10억 배상(부정경쟁행위) 추가 · 비즈한국 2024-04-01, 2022-08 보도. 확정 일자만 확인 필요로 남김
- l6 · 변형 "(실행 확인 못 함)" → 실행 확인 [('11-01', 4, 7000)]
- l7 · 논리 날짜 설명 한 가지 → Airflow 2(구간 시작)와 3(cron 기본 CronTriggerTimetable, 논리 날짜 = 실행 시각) 구분 · Airflow 3.4 문서 Timetables
- l7 · catchup 설명 → Airflow 3 기본값 False 명시
- l7 · 도구 현황 없음 → Airflow 3.4.0(2026-11), Airflow 2 EOL 2026-04-22, Prefect 의 Dagster Labs 인수 발표(2026-07-13) · airflow.apache.org, dagster.io 블로그
- l7 · 역사 "2025년 3.0" → "2025년 4월 3.0(2.x 는 2026년 4월 지원 종료)"
- l6 · dbt "Fishtown(현 dbt Labs)" → Fivetran 합병(2026-06-01 완료), dbt Core v2.0 알파(Fusion 핵심, Apache 2.0) · Fivetran 보도자료
- l5 · cl100k_base "OpenAI 계열 사전" → "GPT-4·3.5 세대 사전, GPT-4o 이후는 o200k_base"
- l8 · 레이크하우스 버전 언급 없음 → Iceberg 1.11.0·v3, Delta 4.x, DuckDB 2.0 LTS 저장 형식 호환 단절 · iceberg.apache.org, delta.io, duckdb.org
- l2 · Debezium op 4개만 → t(truncate) 등 있음 한마디
- 99 · 요약 2줄(인코딩, 논리 날짜·시간대), 용어 1개(mojibake), 푸터 검수일

## 추가한 내용
- l2 `.proc` 회사 파일 함정 5가지: CP949/utf-8-sig, 앞자리 0(dtype=str), 병합 셀·여러 줄 머리글, 날짜·시간대, Jira 같은 이름 열 → report.html#l2, #l6 링크
- l2 워터마크 경계(같은 시각 누락 → 겹쳐 읽고 upsert), HTTP 429·Retry-After
- l3 `.proc` 한국 기준: 저작권법 제93조, 부정경쟁방지법, 공정이용 안내서(2026-02-26), 개인정보위 2024-07 안내서(정당한 이익), 개인정보 보호법 AI 특례(2027-03-09 시행 예정), EU 옵트아웃
- l3 더 공부할 것: AI 크롤러 이름표(GPTBot, ClaudeBot, Google-Extended)
- l5 `.proc` 인코딩 먼저·Excel 날짜 일련번호·시간대 없는 시각(자정 근처 하루 밀림) → report 링크
- l6 `.note` upsert 한계 2가지(삭제 미반영, 늦게 온 옛 값 덮어쓰기와 WHERE 조건, sqlite 실행 확인)
- l7 `.note` cron 시간대(UTC 3시 = 한국 12시), 더 공부할 것: 자산 기반 스케줄
- l8 `.proc` 2026-12 현황과 고르는 기준(카탈로그 포함), 더 공부할 것: Polars 2.0
- l9 merge_asof 같은 시각 일치(allow_exact_matches=False, 실행 확인)
- l10 표 행 "권한" + `.note` 사내 문서 형식 변환·권한 메타데이터 → rag.html#l9 링크

## 실행 환경
시스템 Python 3.14.3, pandas 3.0.2, duckdb 2.0.1, pandera 0.36.0, pydantic 2.12.5, tiktoken 0.12.0, datasketch 2.0.0.
SPEC 의 labenv 경로는 없어져 시스템 파이썬으로 실행. 임시 스크립트는 scratchpad `lab_dataeng/` 에만 둠.

## 풀지 못한 의문 (확인 필요)
- 야놀자·여기어때 민사 판결 확정 일자와 대법원 사건번호
- Polars 2.0 정식 출시일(2차 보도 2026-10-06, 공식 글 미확인), Delta Lake 최신 번호(4.3/4.4 출처 엇갈림), dbt Core 2.0 정식 여부
- Dagster 1.13.x·Prefect 3.9.x 세부 번호는 2차 출처라 본문에는 "대"로만 적음. 인수 완료 여부 미확인
- 개인정보 보호법 AI 특례의 시행령 세부 요건
- Jira CSV 의 같은 이름 열 동작은 버전·설정 의존(본문에 확인 필요 표시)
- Airflow·Prefect·Feast·Spark(Iceberg 시간 여행) 예시는 서버가 필요해 실행 못 함(본문에 이미 가상값 표시)
- report.html 이 아직 없어 #l2, #l6 링크는 빌드 WARN. report 게시 뒤 재확인 필요
- SPEC.md 의 검증용 파이썬 경로가 낡음(공용 파일이라 고치지 않음)
