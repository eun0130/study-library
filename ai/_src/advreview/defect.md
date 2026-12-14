# 적대적 리뷰 로그: defect (결함 예측 실전)

- 리뷰일: 2026-12-14 (fable)
- 대상: `D:/0.study/ai/_src/defect/00-head.html`, `01-l1.html` ~ `12-l12.html`, `99-tail.html` (빌드가 읽는 최상위 파트)
- 빌드: `python D:/0.study/ai/_src/build.py defect` → `RESULT OK 345 KB` (13 섹션, 퀴즈 48)
- 분량: body 277,323 → 305,816 바이트 (+10.3%, 한도 15% 이내)
- 실행 환경: Python 3.14, numpy 2.4.4, pandas 3.0.2, scikit-learn 1.9.1

## 범주별 수정 수
| 범주 | 수 |
|---|---|
| 1 틀린 정답(정답 위치 쏠림 포함) | 13 (정답 내용 오류 0, 위치 재배치 13문항) |
| 2 사실 오류·부정확 | 3 |
| 3 낡은 정보(2026-12 확인) | 5 |
| 4 코드(실행 검산) | 기존 12개 블록 전부 재실행 일치, 새 블록 3개 추가·실행 |
| 5 빠진 필수 지식 | 17 |
| 6 지어낸 것·확인 필요 해소 | 3 |
| 7 교수법 | 1 |
| 8 일관성·링크 | 4 |

## 코드 실행 검산
- l1, l2, l3, l4, l5(본문+SMOTE), l6, l7, l8, l9, l10(numpy), l11, l12: 본문 "예상 결과"와 전부 일치. 고칠 숫자 없음.
- 부가 주장도 실행 확인: l2 바꿔 보기(CC 5, 5), l4 "시험으로 골랐다면 0.27", l6 바꿔 보기(recall 0.677, 트리 0.670), l6 미션(RF 500그루 0.694±0.032), l6 SVC 경고 문구.
- 새 코드: l4 5단계(Popt·비용 임계값), l7 5단계(라벨 누수 0.75→0.922), l9 6단계(messages JSONL 저장). 파일에서 다시 뽑아 실행해 출력 일치 확인.
- 실행 못 함: l9 토크나이저 예, l10 QLoRA 스크립트(GPU·peft·trl 미설치), imbalanced-learn SMOTE 호출. 본문에 "실행 확인 못 함" 표시 유지. 인자 이름은 공식 문서로 확인.

## 고친 곳 (lN · 전 → 후 · 이유/출처)
- l2 · ApacheJIT "규모 수치는 확인 필요" → 커밋 106,674개(유발 28,239 / 정상 78,435) · arXiv 2203.00101 초록
- l2 · SZZ 변형 "구체 이름은 확인 필요" → AG-SZZ, MA-SZZ, RA-SZZ, PyDriller 안내 · 확인 필요 해소(함수 이름만 확인 필요로 남김)
- l5 · "리샘플링 5가지… AUC에 영향 없음"(역사·사례 두 곳) → "arXiv판 초록은 AUC 영향 없음, 학술지판은 최적화 SMOTE를 따로 다룸(원문 확인 필요)" · arXiv 1801.10269 초록은 "4가지 기법"이라 적음. 판본 혼용 정정
- l5 · imbalanced-learn 버전 없음 → 0.14.2, scikit-learn 1.4.2 이상 · PyPI 2026-12
- l6 · "sklearn 1.9에서 곧 제거된다는 경고" → "1.9에서 폐기 예정, 1.11에서 제거, 대안 CalibratedClassifierCV(SVC(), ensemble=False)" · 1.9.1 실행 경고문
- l8 · Jiarpakdee "권호 확인 필요", "dblp 기재 기준" → IEEE TSE 48(1), 2022, pp. 166-185 · Crossref
- l10 · "TRL 문서(v1.19 기준)" → TRL v1.20.0, PEFT v0.22.0 문서로 재확인(PEFT 0.22는 Python 3.11 이상) · huggingface.co/docs, PyPI 2026-12
- l10 · "레슨 9에서 만든 train.jsonl, val.jsonl(messages)" → 레슨 9에 실제로 그 파일을 만드는 6단계를 추가하고 문구 일치 · 기존 레슨 9는 파일을 만들지 않았고 형식도 instruction/input/output 이라 스크립트가 그대로는 안 돌았음
- l10 · 어댑터 병합 "PEFT 문서에서 확인" → AutoPeftModelForCausalLM, merge_and_unload 는 결과를 다시 받아야 함, 4비트 병합 주의 · PEFT 0.22 문서
- 99 · "대개 프로세스 지표가 더 강한 신호" (출처 없음) → Rahman·Devanbu, ICSE 2013 출처 표기 · Crossref
- 99 · 작성일 → 검수 2026-12-14 추가
- l1, l2, l3, l5, l6, l10 · 정답 위치가 2번에 쏠림(48문항 중 31개, l6·l10은 4문항 전부 2번) → 13문항 보기 순서 재배치(a 16, b 19, c 13). 보기 문구·해설은 그대로

## 추가한 내용 (필수 지식)
- 00 · 회사 데이터 안내가 어느 레슨에 있는지, report.html#l9 링크
- l2 · 블록 "회사 데이터로 학습표 만들기": 절차 7단계(Jira+Git+테스트 결과, 기준일, 영향 버전, 제외 목록), 라벨 누수 네 가지(미래를 센 특성, 덜 익은 라벨, 섞어 나누기, 같은 것이 양쪽에)
- l2 · NASA MDP 알려진 문제(중복 행, 소스 비공개, 오래된 시스템), PROMISE Java 라벨 약점
- l2 · 사례 추가: Herbold 등 2022 (SZZ 버그 수정 판정의 절반만 실제 수정, Apache 38개 프로젝트 398개 릴리스)
- l4 · 표 2행(20% 노력 재현율, Popt), Popt 읽는 법과 함정, 임계값 정하는 세 길(비용, 처리 능력, 목표 재현율), TunedThresholdClassifierCV, 실습 5단계(Popt 0.615/0.703/0.499, 비용 임계값 0.13)
- l5 · 가중치·리샘플링 뒤 확률이 부풀어 보정이 깨짐(실측 0.145 대 0.425, 실제 0.15)
- l6 · 회사 데이터에서는 GroupKFold·시간 분할
- l7 · 전이의 한계(Zhou 등 TOSEM 2018, ManualDown), 접기 "회사 데이터 시간 분할 5가지"(릴리스 단위, gap, 새 프로젝트 대처), 실습 5단계 라벨 누수 시연
- l8 · 사람이 아니라 코드를 말하기, 상관 지표 정리, report.html#l9 링크
- l9 · 회사 데이터 반출 주의(aisec.html#l5 링크), messages JSONL 저장 단계
- l10 · 2026-12 기준 달라진 점(모델 이름만 넘기는 QLoRA, 문서 예제 Qwen3-0.6B, 기본값, assistant_only_loss), Colab 반출 경고, 분류에 생성 모델이 필요한가
- l11 · LLM 제로샷 행, "이슈 키가 있으면 그것이 라벨"(텍스트 분류기는 보조), tangled 커밋
- l12 · 접기 "현장이 쓰게 만드는 일곱 가지"(섀도 운영, 시범 팀, 경고 상한, 차단 금지, 개인 평가 금지, 성공 기준 합의), 접기 "모델이 낡는 네 가지 이유"(라벨 지연, 피드백 고리, 프로세스 변화, McIntosh·Kamei 2018), 펌웨어·임베디드 주의 5가지, 캡스톤 표 5행 보강, report.html#l9·#l8 링크
- 99 · 한 장 요약 5줄, 용어 6개(Popt, 보정, 기준일, 성숙 기간, 프로젝트 간 예측, PSI)
- 중복 회피: 비용 임계값 상세는 forecast.html#l10, 보정 기본은 ml.html#l10, PSI 일반론은 mlops.html#l7, 개인정보는 aisec.html#l5 로 링크만. 보고서 작성 내용은 쓰지 않고 report.html#l9 링크만.

## 사실 확인 출처 (2026-12)
- PyPI JSON: trl 1.20.0, peft 0.22.0(2026-11-19), imbalanced-learn 0.14.2(2026-06-07)
- huggingface.co/docs/trl/sft_trainer (v1.20.0), huggingface.co/docs/peft/package_reference/lora (v0.22.0)
- arXiv 1801.10269, 2203.00101, 1911.08938 / Springer EMSE 10.1007/s10664-021-10092-4
- Crossref: 10.1109/TSE.2020.2982385, 10.1109/TSE.2017.2693980, 10.1145/3183339, 10.1109/ICSE.2019.00075, 10.1109/ICSE.2013.6606589

## 풀지 못한 의문 (확인 못 한 것)
- 세션 웹 검색 한도 소진으로 아래는 기억과 서지 확인만으로 썼고 본문에 "확인 필요"를 남김: McIntosh·Kamei 2018 의 세부 수치(요지만 적음), Tantithamthavorn TSE 최종판 초록 문구, Jiarpakdee "상관 지표" 논문 권호, PyDriller 현재 함수 이름.
- Yatish 2019, Gray 2011, AG/MA/RA-SZZ 는 서지(제목·연도)만 확인하거나 기억 기준이며 수치는 싣지 않음.
- 기존 본문의 연구 수치(Kamei 35%, Menzies 71%/25%, Zimmermann 21/622, Herzig 33.8%, Machalica 99.9% 등)는 이번에 웹으로 다시 대조하지 못함. 기억과 어긋나는 것은 없었음.
- l10 QLoRA 스크립트는 GPU 실행 확인 못 함(문서 인자 대조만).
- `defect/parts/*.html` 은 리뷰 전 사본 그대로임. 빌드는 최상위 `defect/*.html` 만 읽으므로 고치지 않았으나, parts 로 다시 덮어쓰면 이번 수정이 사라짐.
- report.html 은 작성 중이라 #l9, #l8 내용이 바뀌면 링크 문구 재확인 필요(현재 report.body.html 에 두 id 존재).
