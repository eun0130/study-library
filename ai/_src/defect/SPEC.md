# 책: "결함 예측 실전" (slug defect) — 「AI 완전 정복」 묶음 12번 책, 12 레슨, 기준일 2026-11-27
목표: 읽는 사람이 끝나면 (1) 소프트웨어 결함 예측 모델을 처음부터 만들고 여러 알고리즘을 비교·튜닝·해석하고, (2) 작은 LLM을 LoRA/QLoRA로 직접 학습·평가하고, (3) 두 가지를 결합할 수 있게 한다.
선수 지식: 같은 묶음의 python.html, ml.html, llm.html(레슨 7 파인튜닝). 본문에서 필요할 때 <a href="ml.html">ml.html</a> 처럼 상대 링크로 안내.
대상: 중학생도 따라올 수 있게 쉬운 말 → 마지막엔 전문가 수준. 한국어 존댓말.

## 레슨 목록 (id · 레벨 · 제목 · 다룰 것)
l1 · L1 · 결함 예측이란 — 문제 정의(어느 파일·커밋이 버그를 품었나), 단위(파일·모듈 / 커밋 단위 JIT), 왜 하는가(테스트·리뷰 자원 배분), 비용 관점, 전체 프로젝트 흐름 지도
l2 · L1 · 데이터와 지표 — 코드 지표(LOC, McCabe 순환 복잡도, Halstead, CK 객체지향 지표), 프로세스 지표(churn, 개발자 수, 과거 버그), 라벨 만들기(SZZ 알고리즘), 공개 데이터셋(NASA MDP, PROMISE, Defects4J, JIT 데이터셋 등 — 이름·내용은 확인한 것만), 데이터 품질 문제
l3 · L2 · 첫 모델 — pandas 탐색, 학습/시험 분할(stratify), 로지스틱 회귀, predict_proba, 혼동 행렬
l4 · L2 · 평가 지표 — 불균형에서 정확도 함정, precision/recall/F1, MCC, ROC-AUC·PR-AUC, 임계값 조정, 노력 고려 지표(effort-aware: 코드 20% 검사로 찾은 결함 비율)
l5 · L3 · 불균형 처리 — class_weight, 무작위 언더/오버샘플링(numpy로 직접 구현), SMOTE 원리(설명 + 선택: imbalanced-learn), 분할 전에 리샘플링하면 생기는 누수
l6 · L3 · 알고리즘 비교 — 로지스틱, 결정 트리, 랜덤 포레스트, HistGradientBoosting, SVM, kNN, 나이브 베이즈; StratifiedKFold 교차 검증, 파이프라인(StandardScaler), 기본값에선 트리가 꼭 이기지 않음
l7 · L4 · 하이퍼파라미터 튜닝 — GridSearchCV, RandomizedSearchCV, 중첩 교차 검증, Optuna(설명·선택 설치), 시간 순서 분할(미래 데이터 누수), 프로젝트 간(cross-project) 예측의 어려움
l8 · L4 · 해석과 보고 — 계수, feature_importances_, permutation_importance, partial dependence, SHAP(설명·선택 설치), 개발자가 받아들이는 설명 방식, 모델 카드
l9 · L5 · LLM 학습 1: 데이터 준비 — 버그 리포트·커밋 메시지를 지시-응답 JSONL로, 토크나이저·토큰 수, 데이터 정제·중복 제거·라벨 검수, 학습/검증/시험 분리, 개인정보·비밀 제거
l10 · L5 · LLM 학습 2: LoRA·QLoRA 직접 해 보기 — LoRA 원리(W + BA, rank r, alpha), numpy로 아주 작은 LoRA 학습 실습(CPU, 실행 확인), Colab GPU용 QLoRA 스크립트(transformers·peft·trl·bitsandbytes, 작은 공개 모델 예 Qwen 0.5B급 — 라이브러리 API는 공식 문서로 확인, 실행 못 했으면 "실행 확인 못 함"), 하이퍼파라미터(r, alpha, lr, epoch, batch), 과적합·평가 손실, 비용·시간
l11 · L5 · 텍스트로 결함 찾기 — 커밋 메시지·버그 리포트로 "버그 수정 커밋인가" 분류: TF-IDF+로지스틱 기준선(실행), 임베딩, 파인튜닝 LLM 비교 관점, 지표 모델과 텍스트 모델 결합(스태킹/특징 합치기)
l12 · L6 · 실전 배포와 캡스톤 — 파이프라인(데이터 수집→학습→평가→배포), CI/코드 리뷰 도구 통합, 드리프트·재학습(<a href="mlops.html">mlops.html</a> 연결), 실패 사례에서 배우기, 캡스톤 프로젝트 명세(내 회사/오픈소스 저장소에 적용하는 체크리스트), 포트폴리오

## 공용 가상 데이터 (l3~l8, l12 실습은 반드시 이 함수를 그대로 복사해 쓴다)
D:/0.study/ai/_src/defect/gen.py 의 make_defect_data(n=2000, seed=42) 를 Read 해서 코드 블록에 그대로 넣는다(파일 import 말고 함수 정의를 복사해 단독 실행 가능하게).
특성: loc, cc, churn, devs, age, past_bugs, 라벨 defect(약 15%). 본문에 "가상 예시 데이터"라고 밝힌다.
참고로 조정자가 확인한 값(train_test_split test_size=0.3, random_state=0, stratify=y):
LogisticRegression ROC-AUC 0.747 recall 0.111 / class_weight=balanced 0.748, 0.667 / RandomForest(random_state=0) 0.725, 0.167 / HistGradientBoosting(random_state=0) 0.717, 0.267.
→ "기본값 트리가 로지스틱을 못 이길 수 있다, 튜닝·불균형 처리가 중요하다"는 교훈에 활용. 숫자는 직접 실행한 값만 본문에 쓴다.
텍스트 실습(l9, l11)은 템플릿+고정 시드로 만든 가상 커밋 메시지를 코드 안에서 생성한다.

## 레슨 HTML 구조 (반드시 지킴)
기준 예시: C:/Users/tk/.claude/skills/study-artifact/assets/example-lesson.html 을 먼저 Read 하고 클래스 구조를 똑같이 쓴다.
규칙 원문: C:/Users/tk/.claude/skills/study-artifact/SKILL.md 의 "2. 본문 작성"과 "2-1" 절을 Read 하고 전부 지킨다.
레슨 순서: `<section class="lesson" id="lN">` → `.lhead`(`<span class="lv lvK">LK 이름</span><span class="lnum">레슨 N / 12</span>`; L1 입문, L2 기초, L3 중급, L4 실전, L5 고급, L6 전문가)
→ h2 → p.hook → 왜 필요할까?(.why-box) → 비유(.analogy) → 핵심 개념(ol.key ≤3) → 쉬운 예시(.ex) → 꼬리에 꼬리를 무는 역사(ol.chain 3~6, 마지막 고리는 다음 레슨으로)
→ 심화 블록 2~4개(.tbl, details.proc, pre.code, .note, .chips, figure>.svgbox>svg 중) → 실제 사례(.case + small.src 필수)
→ 따라 하는 실습(.practice 구조 그대로; 핵심 실습 — 레슨의 중심. 코드 40~90줄 가능) → 외우는 법(.memo) → 미션(.mission 힌트1·2·모범답안; 3개 중 1개꼴 게임형)
→ 퀴즈 3(.quiz, data-ok 하나, 오답마다 data-why, .fb .why 해설) → .link → `<button class="btn done-btn" type="button">이 레슨 완료 표시</button>` → `</section>`
- SVG 색은 CSS 변수만(var(--a1) 등). HTML 특수문자 이스케이프, pre.code 안 < > & 도. 이모지 금지.

## 사실성·코드 규칙 (가장 중요)
- 연구·사례·인물·연도·데이터셋은 WebSearch 로 확인한 것만. 확인 못 하면 쓰지 않거나 "확인 필요". 예시 후보(확인 후 사용): McCabe 1976, Halstead 1977, Chidamber & Kemerer 1994, Śliwerski·Zimmermann·Zeller SZZ 2005, Nagappan & Ball 2005/2006(Microsoft), Menzies 등 2007 TSE, Zimmermann 등 2009 cross-project, Kamei 등 2013 JIT, Shepperd 등 2013 NASA 데이터 품질, Lewis 등 2013 Google 사례(ICSE), Hu 등 LoRA 2021, Dettmers 등 QLoRA 2023.
- 모든 실습 코드는 numpy, pandas, scikit-learn 만으로 돌아가야 한다(선택 라이브러리는 "선택" 표시 + 실행 안 되는 경우 안내). 시드 고정. 반드시 python 으로 실제 실행해 출력 숫자를 본문 "예상 결과"에 그대로 적는다. sklearn 버전 차이로 끝자리가 다를 수 있다고 한 줄 표기.
- GPU 필요 코드는 "실행 확인 못 함(Colab GPU용)"이라고 표시하고, 라이브러리 함수·인자 이름은 공식 문서로 확인.

## 출력
- D:/0.study/ai/_src/defect/parts/NN-lN.html (예 01-l1.html, 10-l10.html). 레슨 section 만. 레슨당 충실히(얕게 쓰지 말 것).
- 다른 파일 수정 금지(gen.py 포함). assemble 금지.
- 보고(레슨당 1줄, 200자 이내): 경로, 실행 확인 여부, "확인 필요" 항목.

## 추가 규칙 (묶음 빌드 검사 — 반드시 지킴)
- 퀴즈는 레슨당 **4개**(Q1 쉬움, Q2 중간, Q3 응용, Q4 응용 또는 함정). 오답 data-why 는 25자 이상.
- 퀴즈 뒤, .link 앞에 두 블록 추가:
  `<div class="blk"><div class="lab">자격증 연결</div><div class="chips"><span class="chip">이름</span>…</div><p>어떤 문제로 나오는지 1~2문장</p></div>`
  (예: ADsP, 빅데이터분석기사, AWS ML Engineer, Google ML Engineer, 소프트웨어 테스트 자격 ISTQB 등 실제 관련 있는 것만)
  `<div class="blk"><div class="lab">더 공부할 것</div><ul class="more"><li><b>주제</b> 설명(필요하면 ml.html#lN 같은 상대 링크)</li>…</ul></div>` 2~4개
- 긴 줄표(—, em dash) 쓰지 않는다.
