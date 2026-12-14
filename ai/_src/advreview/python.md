# 적대적 리뷰 로그: python (AI 파이썬 완전 정복)

- 리뷰일: 2026-12-13
- 범위: `_src/python/00-head.html` ~ `99-tail.html` 전부 읽음 (레슨 10 + 용어집)
- 실행 환경: Python 3.14.3, NumPy 2.4.4, pandas 3.0.2, scikit-learn 1.9.1, SQLite 3.50.4 (시스템).
  그림 코드는 scratchpad 임시 가상환경(matplotlib 3.11.2, seaborn 0.13.2, pandas 3.1.2, NumPy 2.5.5)에서 실행.
  PyTorch 는 설치돼 있지 않아 실행 확인 못 함.
- 빌드: `RESULT OK 285 KB` (WARN 1건: `report.html#l3` 파일 없음. 작성 중인 새 책이라 지시대로 링크 유지)
- 분량: 파트 합계 236.7KB → 244.9KB (+3.5%)

## 범주별 고친 수

| 범주 | 수 |
|---|---|
| 1 틀린 정답·해설 | 2 |
| 2 사실 오류 | 4 |
| 3 낡은 정보 | 6 |
| 4 코드·출력 불일치 | 3 |
| 5 빠진 필수 지식 추가 | 11 |
| 6 지어낸 것(출처 없는 수치) | 2 |
| 7 교수법(정답 위치 쏠림) | 8문항 재배치 |
| 8 일관성·링크 | 2 |

## 고친 곳 (lN · 전 → 후 · 이유)

### 코드·출력
- l3 실습 2단계 · 예상 결과 `{'민수': 85, '하나': 92}` → `파일이 없어 빈 값으로 시작` / `{}` (+두 번째 실행 때 설명) · 처음 실행하면 파일이 없다. 같은 실습의 "결과 확인" 문단과도 어긋났다 (실행 확인)
- l5 결측치 블록 · `df["score"] = df["score"].fillna(m)` → `filled = df["score"].fillna(m)` · 본문 순서대로 실행하면 다음 groupby 의 y 평균이 본문의 85.0 이 아니라 83.33 으로 나오고, 미션 1 의 "df 에 결측이 하나 있음" 전제도 깨졌다 (pandas 3.0.2·3.1.2 실행 확인)
- l6 실습 3단계 · `boxplot(h, vert=False)` → `boxplot(h, orientation="horizontal")` + 옛 버전 안내 · matplotlib 3.11 에서 `vert` 는 폐기 경고(3.13 에서 제거 예정)가 난다 (실행 확인)

### 틀린 정답·해설
- l1 Q2 해설 · "거짓 취급 값 6가지(0, 0.0, 빈 문자열·리스트·딕셔너리, None)" → 숫자 0, 빈 것(튜플·집합 포함), None · 빈 튜플·빈 집합·False 가 빠져 "6가지"가 틀림
- l1 외우는 법 · "거짓(6가지). 나머지는 참" → 같은 내용으로 수정

### 사실 오류
- l1 형 변환 본문 · falsy 는 6개이고 "나머지는 모두 참" → `False`, 숫자 0, 빈 것(`()`, `set()` 포함), `None` · 사실과 다름
- l1 문법 규칙 · 탭·공백 혼용은 `IndentationError` → 그 하위인 `TabError` 로 정확히
- l8 COALESCE · "(Oracle 은 NVL)" → Oracle NVL, MySQL IFNULL 도 같은 일 · Oracle 도 COALESCE 를 지원하므로 오해 소지
- l8 정수 나눗셈 · "Oracle 은 직접 실행해 확인" → NUMBER 형이라 2.5 로 알려져 있음 + `확인 필요` 유지 (실행 환경 없음)

### 낡은 정보 (2026-12 기준, WebSearch 확인)
- l3 인코딩 · "윈도우 기본값이 달라" → 3.14 까지 cp949, 3.15 부터 기본 UTF-8 (PEP 686. python.org 3.15.0 릴리스 2026-10-09)
- l3 가상환경 예 · "pandas 1.x / 2.x" → "2.x / 3.x" (pandas 3.0.0 은 2026-01-21 출시, pandas 공식 릴리스 노트)
- l3 더 공부할 것 · "conda 와 poetry" → "uv, conda, poetry" + 선택 기준
- l10 GIL · "3.14 공식 지원(2026-11 기준)" → 3.15 에서도 기본값 전환 결정 없음, 초보는 일반 빌드 (PEP 779, 2026-12 기준)
- l10 환경 고정 · 잠금 파일 예시 순서와 uv.lock 명시, 레슨 3 연결
- l5 더 공부할 것 · Copy-on-Write 설명에 "3.0 부터 기본이자 유일한 방식", migration guide 안내
- 99 footer · "Python 3 와 최신 NumPy·pandas" → 실제 확인 버전과 점검일 명시

### 지어낸 것
- l2 왜 필요할까 · "100만 건 검색이 0.01초 … 1분" → 수치 삭제, 레슨 10 실습으로 연결 · 출처 없는 수치
- l5 왜 필요할까 · "AI 프로젝트 시간의 절반 이상" → "모델보다 시간이 더 많이 들곤 합니다" · 출처 없는 통계

### 교수법: 정답 위치 쏠림
전: 1번 6개, 2번 15개, 3번 17개, 4번 0개 (Q4 의 4번 보기가 정답인 적이 한 번도 없었음).
후: 1번 10개, 2번 12개, 3번 14개, 4번 4개. 보기 순서만 바꿨고 문구·해설은 그대로.
- l2 Q4, l6 Q4, l8 Q4: 3번 → 4번 / l4 Q4: 2번 → 4번
- l9 Q2, l10 Q2: 2번 → 1번 / l3 Q3, l4 Q2: 3번 → 1번

## 추가한 내용

- 00 hero 설치 안내: seaborn, openpyxl 추가 (l6 코드가 seaborn 을 쓰는데 빠져 있었음)
- l3 `.proc` "uv 로 같은 일을 한 번에": init/add/run/sync 5줄, 언제·함정, 파이썬 버전 고르기(최신 3.15, 설치 오류 시 3.14). uv 0.12.10 에서 명령 실행 확인
- l3 인코딩: 회사 엑셀에서 나온 옛 CSV 는 cp949
- l4 dtype 목록: NumPy 2 스칼라 표시(`np.float64(3.5)`), `np.NaN`·`np.float_` 제거 (NumPy 2.4 실행 확인)
- l5 `.note` pandas 3 문자열 dtype `str`, `is_string_dtype` (실행 확인)
- l5 `.note` 회사 엑셀·CSV 읽기 한 줄 요약 + `dataeng.html#l2`, `report.html#l3` 링크 (read_excel·cp949 읽기 실행 확인)
- l5 체인 대입 함정: 꺼낸 열 수정·`inplace=True` 가 원본을 못 바꿈, 다시 대입 (pandas 3.1.2 실행 확인)
- l7 타깃 인코딩 표: scikit-learn `TargetEncoder` (1.3+)
- l7 Pipeline 저장: joblib, 버전 일치, 출처 모르는 파일 금지 + `mlops.html#l6`
- l8 `WINDOW` 절 없는 DB·시험에서는 OVER 를 직접 적는다는 설명
- l8 `.note` SQL 인젝션을 파이썬에서 막는 법(`?` 바인딩, sqlite3 실행 확인: 이어 붙이면 2행, 바인딩하면 0행)
- l8 더 공부할 것: `pd.read_sql`, DuckDB → `dataeng.html#l8`
- l9 `.note` `torch.load` 의 `weights_only=True` 기본값(2.6+), safetensors + `mlops.html#l9`
- l10 시드 함정: `np.random.seed` 는 `default_rng()` 생성기에 듣지 않음 (실행 확인)
- 99 한 장 요약: pandas 3 한 줄

## 실행해 본문과 일치한 것 (수정 없음)

l1 전 코드·실습·미션(2418), l2 전 코드·실습, l3 예외·CSV·JSON, l4 전 코드·실습·미션,
l5 loc/iloc·merge·pivot·실습 5단계·미션(85.0)·ChainedAssignmentError 경고,
l6 describe·IQR·상관·실습 수치(166.4/166.0/180.5, 170 으로 바꾸면 165.6)·미션,
l7 get_dummies·z 점수(1.73)·와인 실습(0.98)·손계산(2.236/1.414),
l8 SQLite 실습 5단계·JOIN 행 수(3/5/4/6/10)·rank 대응, l10 실습 4단계.

## 풀지 못한 의문 / 확인 못 한 것

- l9 PyTorch 코드 전부: 실행 확인 못 함. 실습 수치(lr 0.1 → w 3.0, b 1.0 / lr 0.01 → 1.56, 0.94)는 초기값을
  weight -0.0075, bias 0.5364 로 가정한 손 검산과 일치. 초기값 자체는 기억에 의존.
- l9 `weights_only=True` 가 PyTorch 2.6 부터라는 점은 WebSearch 로 다시 확인하지 않음.
- l8 Oracle 의 `10 / 4` 결과: 실행 환경 없음, 본문에 `확인 필요` 로 남김.
- l9 칩 `Azure AI-300`: SPEC 의 자격증 목록에는 없지만 cert 책(l8)이 DP-100 → AI-300 교체를 설명하므로 그대로 둠.
- `report.html#l3`: 대상 책이 아직 없어 빌드 WARN 1건. 책이 나오면 레슨 번호가 맞는지 다시 확인 필요.
- uv 최신 버전 번호: 검색 결과가 엇갈려(0.12.24 이상) 본문에는 "uv 0.12 에서 확인"만 적음.
- matplotlib 3.10 미만에서 `orientation=` 이 없다는 점은 실행하지 못하고 폐기 경고 문구로만 판단.
