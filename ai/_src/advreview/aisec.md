# 적대적 리뷰 로그 — aisec (2026-12-13)

빌드: `python build.py aisec` → RESULT OK 321 KB, 11 sections, 40 quizzes. 파트 합계 272,841 → 281,418 바이트(+3.1%).
코드: 레슨 1~10 의 `따라 하는 실습` 전부와 모바일 노트 중 "실제로 돌린 결과" 블록을 Python 3.14 / numpy 2.4.4 / scikit-learn 1.9.1 / pydantic 2.12.5 로 실행. 본문 예상 결과와 전부 일치(수정 없음). SPEC 의 labenv 경로는 없어서 시스템 파이썬 사용.

## 범주별 수정 수
- 틀린 정답·해설: 1 (l6 바꿔 보기 5/6)
- 사실 오류·문장 깨짐: 3
- 낡은 정보: 5
- 코드: 2 (garak 명령, l6 history 자르기)
- 빠진 필수 지식 추가: 13
- 지어낸 것: 0 (사례 출처 전부 재확인, 문제 없음)
- 교수법: 8 (내부 라벨 누출 7, 캡스톤 합격 기준)
- 일관성: 3 (OWASP 판 표기, 정답 위치 쏠림 7문항)

## 고친 곳
- l1 · "2020년대 · MITRE ATLAS" → "2021 · MITRE ATLAS(2020 위협 매트릭스 계승), 2026 에이전트 기법 확대" · 연도 특정(MITRE, CTID 블로그 2026.5)
- l4 · garak `--model_type/--model_name/--probes` → `--target_type/--target_name/--spec probes.promptinject` · 공식 CLI 문서 v0.18 에서 --probes DEPRECATED(reference.garak.ai, 2026-12 확인). 61자 줄도 해소
- l4 · "l4b 에서" → "둘째 코드에서" · 작성용 내부 라벨이 본문에 노출
- l5 · "l5d", l7 · "l7 의 ask", l8 · "l8a/l8b", l9 · "l9b/l9e", l10 · "l10e" → "첫/둘째/넷째 코드", "단계 2" · 같은 이유
- l5 · 훅 "50만 명분" → "약 50만 명분" · 원 수치 약 48만
- l5 · "밝혔습니다이후 로마 법원이…" (문장 깨짐) → 이의 제기, 2026.3.18 로마 법원 취소, 이유는 관할 · WSGR·Garante 공지·보도로 확인. 역사 고리에도 취소 사실 추가(과태료가 유효한 것처럼 읽힘)
- l6 · 바꿔 보기 "통과율 5/6" → "6/6 (시험만 먼저 넣으면 5/6)" · FAQ 에 항목을 넣으면 새 시험도 통과
- l6 · `history[-6:]` → `history[-5:]` · 짝수 개로 자르면 기록이 assistant 로 시작(Anthropic Messages API 는 user 시작 요구)
- l6 · Q4 해설 "OWASP LLM07" → "OWASP 2025판 LLM07" · 2026판에서 번호가 달라짐
- tail · "OWASP 는 2026판도 공개" → 2026.8 공개, 1·2번 유지, 3번부터 변경, 이 책 번호는 2025판 · 날짜·기준 판 명시(genai.owasp.org, Help Net Security 2026.8)
- tail · NIST AI RMF 정의 → 1.0(2023.1) 명시 + 2026.12.9 개정 초안(2.0) 공개, 의견 2027.2.8 · nist.gov 2026-12 확인
- tail · footer 확인 기준 "2026년 11월" → "11~12월"
- 정답 위치: l3 Q2(2→1), l4 Q4(2→1), l6 Q4(3→1), l7 Q3(2→3), l8 Q4(2→4), l9 Q2(2→3), l9 Q4(3→4) · 전 40문항이 2·3번에 30개 쏠림, Q4 의 1번 정답 0개였음. 이후 분포 12/10/13/3(4번은 Q4 10문항뿐)

## 추가한 내용
- l1 · PyTorch 2.6 weights_only 기본값, JFrog 의 Hugging Face 악성 모델 약 100개(2024.2), 데이터 전용 형식의 한계
- l2 · note: 적응형 공격이 발표된 방어 12개 대부분을 90% 넘게 뚫음(Nasr 등, arXiv 2510.09023, USENIX Security 2026) → 탐지보다 구조. CaMeL 류 설계는 aitools#l11 링크만
- l3 · 스트리밍 응답과 출력 가드레일의 순서 문제
- l4 · 더 공부할 것: OWASP GenAI Red Teaming Guide(2025.1), Microsoft 100개 제품 교훈(arXiv 2501.07238), 다중 턴·에이전트 시험
- l5 · 유출 신고 72시간(GDPR 제33조, 개인정보 보호법 시행령 제40조 요건 3가지)
- l6 · 요구사항 표 "합격 기준" 줄, AI 임을 알림(EU AI Act 제50조 2026.8.2, 인공지능기본법 2026.1.22), note "빠지기 쉬운 두 단계"(합격선 숫자, 출시 뒤 단계적 공개·감시·되돌리기·실패 환류)
- l7 · 임베딩 역변환 수치(Morris 등, EMNLP 2023, 32토큰 92%), 색인 쓰기 권한과 지식 오염(PoisonedRAG, USENIX Security 2025)
- l8 · 사례: Amazon Q Developer VS Code 확장 1.84.0(AWS-2025-015, CVE-2025-8217), 슬롭스쿼팅 용어, 체크리스트 2줄(도구 자체의 공급망, 자동 승인 모드), 합격 기준 줄
- l9 · 합격 기준 줄, Lehr 식의 전제(유의수준 5%, 검정력 80%)
- l10 · 합격 기준 줄, url_ok 의 한계(localhost, 내부로 풀리는 도메인), note: OWASP 에이전트 Top 10
- tail · OWASP Top 10 for Agentic Applications 2026 표(ASI01~10, 2025.12.9 공개)와 레슨 대응, 용어집 슬롭스쿼팅

## 확인만 하고 고치지 않은 것 (맞음)
STRIDE 1999, Tramèr 2016, Carlini 2021, PromptInject 2022.11, Greshake 2023, Chevrolet 1달러(2023.12), EchoLeak CVE-2025-32711 CVSS 9.3, Rule of Two(Meta 2025.10.31), Llama Guard arXiv 2312.06674, Moffatt v. Air Canada 2024 BCCRT 149, DEF CON GRT 2,244명, PyRIT 2024.2.22, GDPR 2018.5.25, Garante 2024.12.20, Mata v. Avianca 2023.6.22, Deloitte 호주 2025.10, Spracklen 19.7%/21.7%/5.2%, HumanEval 164, Netflix Prize, Covington 2016, Lam·Riedl 2004. 손계산(윌슨 구간, pass@k, nDCG, Lehr 14,400, k-익명성, 지연 920ms, 토큰 5,700) 전부 검산 일치.

## 풀지 못한 의문
- OWASP LLM Top 10 2026판의 3~10번 정확한 항목명: genai.owasp.org 가 403 이라 원문 미확인. 이 책에는 항목명을 쓰지 않고 mlops#l9 로 넘김. mlops 의 "LLM08 Hidden Context Exposure" 는 검색으로 확인 못 함(mlops 담당 확인 필요).
- NIST 개정 초안의 명칭: nist.gov 가 "Super Intelligence RMF 2.0(SP 2400-101 ipd)"로 표기. 이례적이라 이 책에는 "개정 초안(2.0)"으로만 적고 확인 필요 표시.
- EU AI Act 제50조 2항 기존 시스템 유예 기한(2026.12.2 대 2027.2.2)은 자료가 엇갈림. 이 책은 제50조 일반 적용일(2026.8.2)만 사용.
- 개인정보 보호법 시행령 2026.9 개정의 세부(가능성 단계 통지)는 조문 원문 미확인.
- Presidio 의 KR_RRN 인식기, chromadb 예시, docker 옵션은 실행 확인 못 함(본문도 가상 대략값으로 표시).
- 실습 코드 3곳(l3 첫 코드, l6 첫 코드, l8 둘째 코드)이 21줄로 SPEC 의 20줄을 1줄 넘김. 출력 검증이 끝난 코드라 그대로 둠.
- l8 실제 사례가 3개가 되어 SPEC 의 1~2개를 넘김.
