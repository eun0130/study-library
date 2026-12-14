# 적대적 리뷰 로그 — ml (머신러닝 완전 정복)

검토일 2026-12-13. 파트 12개 전부 읽음. 빌드 `RESULT OK 288 KB` (11 sections, 40 quizzes).
분량: 230,674 → 249,562 바이트 (순증 8.2%). 레슨 id·퀴즈 수·라벨·data-key·정답 위치 변경 없음.
실행 환경: scikit-learn 1.9.1, numpy 2.4.4, pandas 3.0.2 (scratchpad `lab_ml/run_all.py`).

## 범주별 고친 수
- 틀린 정답·해설: 1
- 사실 오류: 4
- 낡은 정보(2026-12 확인): 5
- 코드: 0 (10개 레슨 실습 코드 전부 실행, 본문 출력과 모두 일치)
- 빠진 필수 지식 추가: 21
- 지어낸 것(출처 없는 수치): 1
- 교수법: 3
- 일관성·링크: 다른 책 링크 12개 신설(defect, forecast, dataeng, python, mlops, llm), 깨진 링크 없음

## 고친 곳 (lN · 전 → 후 · 이유)
- l1 · "전체 작업 시간의 절반 이상이 전처리" → "흔히 가장 많은 시간이 드는 단계(비율은 조사마다 다름)" · 출처 없는 수치
- l2 · LOOCV "분산이 작지만 계산이 오래" → "편향이 작지만 계산이 오래 걸리고 점수가 흔들리기 쉬움(분산 큼)" · 표준 교재(ISLR 5장)·시험 정답과 반대였음
- l3 핵심 2 · R² "0~1" → "학습 데이터에서 0~1, 시험 데이터에서는 음수 가능" · 사실 오류
- l3 Q3 해설 · "R²는 0과 1 사이이므로" → "1을 넘을 수 없으므로" · 위와 일관
- l4 사례 · "개발사는 예측의 정밀도(보정…)" → "고위험 분류자의 실제 재범 비율(정밀도에 해당)" + mlops#l8 링크 · 정밀도와 보정을 한 낱말처럼 섞어 씀
- l5 · 서포트 벡터 "마진 경계 위 샘플" → 소프트 마진에서는 마진 안쪽·오분류 샘플도 포함 · 같은 레슨 실습(C=0.01 에서 119개)과 모순
- l6 왜 필요할까 · "가장 강한 모델은 대부분 트리 앙상블" → "오랫동안 가장 강한 기본 선택, 지금도 운영에서 가장 널리 씀" + 현황 블록 안내 · 2025년 이후 표 데이터 기초 모델 등장(WebSearch 2026-12)
- l6 더 공부할 것 · XGBoost `early_stopping` → `early_stopping_rounds` · 인자 이름 오기
- l7 표 · UMAP "전체 구조를 더 잘 지킴" → 초기화를 같게 주면 차이가 크지 않다는 연구 병기 · Kobak·Linderman, Nature Biotechnology 2021
- l8 역사 · SMOTE "그런데 조정할 하이퍼파라미터가 너무 많았습니다" → 설정값 조합 문제로 다시 씀 · 앞 고리와 이어지지 않던 문장
- l10 쉬운 예시 · "세 친구" → "두 친구 철수와 영희" + 몫 계산(각 1만 5천 원) · 등장인물 수 불일치, 답 없음
- l10 사례 제목 · "눈 배경으로 허스키를 맞힌 분류기" → "눈 배경을 보고 늑대라고 답한 분류기" · 논문 내용과 반대
- 99 footer · 검토일·실행 확인 버전 추가

## 추가한 내용
- l1 more: 머신러닝을 쓰지 않아도 되는 경우와 기준선
- l2 표: 그룹 k-겹, 시계열 분할 행 / note: 어떤 분할을 쓸까 / 누수 목록에 선택 누수(특성 선택·결측 채우기·오버샘플링도 폴드 안에서), Pipeline / note: 누수를 의심할 신호 / more: GroupKFold·StratifiedGroupKFold
- l3: 단계적 선택의 실무 한계 / 표준화도 학습 세트로만 / note: scikit-learn alpha 눈금(Ridge 와 Lasso 가 다름)
- l4: 임계값은 검증 데이터로, TunedThresholdClassifierCV(1.5+) / note: LogisticRegression 기본 L2(C=1), penalty 인자 1.8 폐기 예정 / PR-AUC 기준선은 양성 비율 / 마이크로 평균 = 정확도
- l5: 나이브 베이즈 확률이 치우치는 이유 / note: 세 알고리즘의 2026년 자리, SVC(probability=True) 1.9 폐기 예정
- l6: max_features 기본값(분류 sqrt, 회귀 1.0) / 표: HistGradientBoosting 행 / proc: 표 데이터 모델의 현재 위치(GBDT, TabPFN v2·3·3.5, 라이선스, 고르는 법) / 조기 종료로 트리 수 정하기
- l7: note: t-SNE·UMAP 그림을 믿기 전에 / 엘보가 흐릴 때 / KMeans n_init "auto" / sklearn HDBSCAN, 임베딩 군집 흐름
- l8: TargetEncoder 교차 적합, 고카디널리티 범주 / note: 샘플링부터 하지 않는다(순서, 확률 부풀림) / 튜닝의 cv 도 그룹·시계열 분할 / 실습 바꿔 보기·결과에 평균 예측 확률 0.03 대 0.08
- l9: TimeSeriesSplit gap·지연 특성 / note: 요즘 선택지(GBDT+지연 특성, 시계열 기초 모델) / 추천 평가는 시간 분할·A/B / score_samples 부호 / 라벨이 있을 때의 이상 탐지 평가
- l10: proc: 해석 도구의 한계 다섯 가지(모델 설명일 뿐, 상관 특성·ALE, 배경 데이터, Fooling LIME and SHAP, 해석 가능 모델) / 보정: 등위 회귀 데이터 조건, 모델별 어긋남, CalibratedClassifierCV·FrozenEstimator(cv="prefit" 제거), 재보정 시점 / A/B: 순차 검정, SRM
- 99: 한 장 요약 2줄 보강, 용어 3개(GBDT, 표 데이터 기초 모델, 그룹 k-겹), 체크리스트에 defect·forecast·dataeng 링크

## 확인한 것
- 손계산 전부 검산(회귀·R²·혼동행렬·AUC·소프트맥스·kNN·나이브 베이즈·SVM·지니·엔트로피·AdaBoost·k-평균·실루엣·연결법·DBSCAN·연관 규칙·SMOTE·가중치·지수평활·섀플리·Brier·표본 크기·심슨): 오류 없음
- 퀴즈 40개: 정답 유일성 확인, 정답 위치 변경 없음
- scikit-learn 1.9.1 실행 확인: penalty·probability 폐기 경고, cv="prefit" 오류, FrozenEstimator·TunedThresholdClassifierCV·TargetEncoder·HDBSCAN·StratifiedGroupKFold 존재, TimeSeriesSplit gap, score_samples 음수
- WebSearch/WebFetch(2026-12): TabPFN-3 기술 보고서 arXiv 2605.13986 초록, 위키백과 TabPFN 항목, scikit-learn 1.9 릴리스 노트

## 풀지 못한 의문
- TabPFN-3.5(2026-09) 출시와 2.5 판 이후 가중치의 비상업 라이선스는 위키백과로만 확인. 본문에 "2차 자료", "공식 라이선스 문서 확인 필요"로 표시함
- TabPFN-3 의 성능 수치는 개발사 자체 보고. 독립 검증은 찾지 못해 본문에 그렇게 밝힘
- scikit-learn 최신 판 번호: 검색 결과가 1.10 문서 존재와 "개발 중"을 함께 보여 확정 못 함. 본문은 실행해 본 1.9.1 기준으로만 적음
- TunedThresholdClassifierCV 도입 판(1.5), n_init "auto" 도입 판은 기억에 따른 것. 존재와 현재 기본값은 1.9.1 에서 확인, 도입 판 번호는 릴리스 노트 대조 안 함(n_init 은 판 번호를 본문에 쓰지 않음)
- Elor·Averbuch-Elor(2022), van den Goorbergh 외(2022), Kobak·Linderman(2021), Slack 외(2020), Rudin(2019), Grinsztajn 외(2022), Hollmann 외(2025)는 기억에 따른 인용이며 이번에 원문을 다시 열지 않음
- 시계열 기초 모델(Chronos, TimesFM)은 이름과 2024년 등장만 언급. 2026-12 최신 판과 성능은 확인하지 않음
