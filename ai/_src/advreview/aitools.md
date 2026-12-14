# 적대적 리뷰 로그: aitools (AI 도구·MCP 완전 정복, 14레슨)

검토일 2026-12-13. 레슨 14개·용어 파일 4개 전부 읽음. 빌드 `python aitools-src/build.py` → 경고 없음(14 sections, 44 quizzes). 분량 순증 3.2%.

## 범주별 고친 수
- 틀린 정답: 0 (퀴즈 44개 모두 정답 유일 확인). 정답 위치 쏠림 교정 1건(전체)
- 사실 오류: 3
- 낡은 정보: 9
- 코드: 0 (모바일 실습 노트 코드 33개 실행, 출력 모두 본문과 일치. l12 예시 1은 가상 비교라 실행 대상 아님. l6 SDK 서버 코드는 SDK 미설치로 실행 확인 못 함, 본문 표기 그대로)
- 빠진 필수 지식: 11
- 지어낸 것: 0 (사례 출처 모두 실재 확인 범위)
- 교수법·일관성: 5

## 고친 곳 (lN · 전 → 후 · 이유)
- 전체 · 정답 위치 2번 27/44 → 1번 14, 2번 14, 3번 16 · 보기 순서만 바꿈(문구·해설 그대로)
- l1 · 코딩 도구 예에 Antigravity 없음, 기준 2026-11 → 추가, 2026-12 · Google 발표(2026-05-19)
- l4 · "sampling·roots 지원 중단 예정" → logging 포함, 서버가 되묻는 방식(input_required) 한 줄 · 2026-07-28 Key Changes(SEP-2577, SEP-2322)
- l4·l5 · 기준월 2026-11 → 2026-12 · modelcontextprotocol.io/specification/latest 가 2026-07-28 판임을 재확인
- l5 · A1 클라이언트 등록 "셋 중 하나" → 동적 등록(RFC 7591) 폐지 예정, CIMD 권장 추가 · Key Changes Deprecated 4
- l5 · 스트림 재개 제거만 적음 → 끊기면 새 id로 다시 보냄 추가 · SEP-2575
- l6 · "Python 3.11 이상" → "3.10 이상", 최신 2.3.0(2026-10-02) · PyPI mcp
- l7 · 지침 파일 표 "Claude Code: CLAUDE.md" → AGENTS.md도 읽음(CLAUDE.md 없을 때, v2.1.277 이상) · code.claude.com/docs/en/memory
- l7 · "Gemini CLI: GEMINI.md" → "Antigravity CLI(옛 Gemini CLI): AGENTS.md 권장, GEMINI.md 호환" + 전환 안내 노트(개인 계정 2026-06-18 종료) · Google Developers Blog 2026-05-19, antigravity.google/docs/rules
- l7 · "지침 파일에 폴더 구조·코드 스타일" → "코드만 읽어서는 알 수 없는 것, 200줄 아래" · Claude Code best practices "What you can stop doing", memory 문서. 실습 제목 `## 구조`도 `## 함정`으로
- l7 · Claude Code 권한 = allow/ask/deny 만 → 권한 모드(수동·계획·자동·bypass), 새 세션 기본이 자동 모드, 거부 규칙은 모든 모드에서 유지, /sandbox · code.claude.com/docs/en/permission-modes, best-practices
- l7 · Codex 권한 → `codex exec` 기본 읽기 전용, `--sandbox workspace-write` · learn.chatgpt.com/docs/non-interactive-mode
- l8 · 훅 "한 변호사" → "변호사들" · l1(두 변호사)과 불일치
- l8 · 역사 순서 2022-11 → 2023-07 → 2023-06 → 2022-11 → 2023-06 → 2023-07 · 연도순 오류, 고리 문장도 다시 이음
- l8 · 실제 사례 2개가 같은 Moffatt v. Air Canada 사건 → 둘째를 Deloitte 호주 보고서(2025-10)로 교체, aisec.html#l10 링크 · 중복 사례. The Register 2025-10-06
- l10 · 하위 에이전트 "넓은 탐색 → 요약만" → 병렬·잡음 분리·독립 리뷰용, 답이 좋아지지는 않음 · best practices 2026-12
- l10 · 맥락 비우기 이유 "비용" → "초점" · 같은 문서
- l10 · METR 2025 결과만 → 2026-02-24 후속(18% 단축·4% 단축, 둘 다 0과 구별 안 됨, 표본 치우침) 추가 · metr.org/blog/2026-02-24-uplift-update
- l10 · "[2]의 첫 두 장 제목" → "두 장 제목" · 첫 장은 다른 제목
- l11 · "다음 레슨에서 권한표" → "레슨 14 캡스톤에서" · 레슨 12·13이 끼어든 뒤 안 고쳐진 문장
- l13 · `codex exec "..."` + "확인 필요" → `codex exec --sandbox workspace-write "..."`, 확인 완료, `--full-auto` 미지원 · 위 Codex 문서. 원래 명령은 읽기 전용이라 테스트 파일을 못 씀
- l14 · 예시 1 라벨(spam)이 설계서 4종과 다름 → "계산을 짧게 하려고 세 라벨만" 한 줄

## 추가한 내용
- l1 노트: 같은 도구도 계정(개인·회사)에 따라 학습 사용·보관이 다름
- l2: 창이 100만 토큰이어도 긴 대화는 비용·품질 문제(llmeng#l3 링크)
- l4: MCP 확장(Tasks, Skills over MCP, MCP Apps)
- l5: resultType과 MRTR(input_required → 다시 요청)
- l6: SSE 전송 폐지 예정, 도구 검색 기본 켜짐, 출력 한도(경고 10,000 / 상한 25,000토큰) 고장표 행
- l7: 훅 종류(명령·HTTP·MCP 도구·prompt·agent)와 강제력 차이, Agent Skills 공개 표준·AAIF 기증(2026-10-22), E5 병렬 세션과 워크트리
- l9: C18 없는 패키지 이름 설치 위험, C31 로그인된 브라우저 맡기기 주의
- l10: 깊이 4 "이제 그만해도 되는 옛 조언"
- l11: 스킬·플러그인 공급망 행, 자동 승인(분류기)은 보증이 아님
- l12: Gemini 코딩 에이전트는 Antigravity
- 용어: MRTR, 권한 모드, Agent Skills

## 풀지 못한 의문 (확인 필요)
- l7 지침 파일 표의 Copilot·Cursor 행(AGENTS.md 지원)은 공식 문서를 직접 열지 못함. 2026-11 기준으로 남김
- l7 Codex `approval_policy` 값 중 "untrusted"가 폐지됐다는 내용은 번역판 문서 요약에서만 봄. 본문에 값 이름을 쓰지 않아 영향 없음
- l12·l13 제품군 강점표(ChatGPT·Grok·Perplexity·Copilot)는 이번에 전부 재확인하지 못함. 2026-11 기준 유지
- l11 MCP 보안 모범 사례(토큰 통과 금지)는 2026-11 확인 표기 그대로
- l9 C31 "브라우저 내장 에이전트" 문장은 제품명·날짜를 쓰지 않음(검색 확인 안 함)
- l6 SDK v2 서버 코드: 실행 확인 못 함(본문에 표기되어 있음). import 줄 `from mcp.server import MCPServer`는 PyPI README와 일치
- 공식 MCP Registry는 2026-12에도 미리보기 상태로 보여 본문에 넣지 않음
- build.py 꼬리말에 "제품 사실 재확인 2026-12-13" 추가함
