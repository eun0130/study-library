# 학습서 "AI-Native 추적성과 KPI" 작성 명세

독자: 반도체 펌웨어 회사의 SE(소프트웨어 엔지니어링) 파트 담당자. Polarion/codebeamer 없이 Jira·Confluence·GitHub 로 추적성 체계를 만들고, AI-DLC 를 과제에 적용하며, KPI 를 다시 설계하려 한다.
전체 10 레슨. id 는 l1~l10, `.lnum` 은 "레슨 n / 10".

## 절대 규칙
1. **사실은 아래 "사실 시트"에 있는 것만 쓴다.** 회사 이름, 숫자, 연도, 인용문을 시트 밖에서 가져오지 않는다. 시트에 없는 것을 예로 들 때는 반드시 `<b>가상 예시</b>` 로 시작한다.
2. 시트에 [요약만] 표시가 있는 사실은 본문에 쓸 때 "(2차 요약 기준, 원문 확인 필요)" 를 붙인다. [벤더] 표시는 "벤더 발표" 또는 "자사 발표" 라고 밝힌다.
3. "설계 제안" 으로 표시된 내용은 이 학습서의 제안이다. 본문에서 "제안", "권장" 이라고 쓰고 표준이나 타사 사례처럼 쓰지 않는다.
4. 형식은 `C:/Users/tk/.claude/skills/study-artifact/assets/example-lesson.html` 을 먼저 읽고 클래스 구조를 그대로 따른다. 레슨마다 필수 블록 순서: `.lhead` → `h2` → `p.hook` → 왜 필요할까?(`.why-box`) → 비유(`.analogy`) → 핵심 개념 3가지(`ol.key`, 3개 이하) → 쉬운 예시(`.ex`) → 심화(표 `.tbl>table`, `.note` 등) → 꼬리에 꼬리를 무는 역사(`ol.chain`, 고리 3~5개) → 실제 사례(`.case` 1~2개, `<small class="src">출처: …</small>` 필수) → 따라 하는 실습(`.practice`) → 외우는 법(`.memo`) → 미션(`.mission`, 힌트1·힌트2·`details.ans`) → 퀴즈 3개(`.quiz`, 정답 `data-ok` 1개, 오답마다 `data-why`) → `.link` 연결 고리 → `button.btn.done-btn`.
   - 블록 라벨 문자열은 예시 파일과 똑같이: `왜 필요할까?` `비유` `핵심 개념 3가지` `쉬운 예시` `꼬리에 꼬리를 무는 역사` `실제 사례` `따라 하는 실습` `외우는 법` `미션 n` `퀴즈`.
   - 역사 고리의 연도·인물도 사실 시트의 것만. 부족하면 고리를 3개로 줄이고, 연도 없이 "도구 이전 → 전용 도구 → 자작 체계" 같은 흐름으로 쓴다(이때 연도·인물을 지어내지 않는다).
5. 문체: 존댓말, 쉬운 말, 짧은 문장. 용어는 첫 등장 때 괄호로 풀이. em-dash(—) 와 화살표(→) 를 문장 안에 쓰지 않는다(표·코드 안은 허용). 이모지 금지. "단순히", "사실", "매우" 같은 군말 금지.
6. 실습 코드는 Python 3 표준 라이브러리만 쓴다. **실제로 실행해서 출력이 본문의 "예상 결과"와 같은지 확인한다.** `<pre class="code">` 안에서는 `<` `>` `&` 를 `&lt;` `&gt;` `&amp;` 로 쓴다. 실행 확인용 임시 파일은 지정된 scratch 폴더에만 만든다.
7. 표는 열 3개 이하를 기본으로 한다(모바일). 열이 4개 필요하면 `.tbl` 안에 둔다.
8. 수식은 `<pre class="code">` 가 아니라 `.note` 또는 표 안에 `<code>` 로 쓴다(`.practice` 밖에서는 pre.code 스타일이 없다).
9. 산출물: 지정된 파일 하나에 `<section class="lesson" id="lN">…</section>` 들만 순서대로 쓴다. header, main, style, script 는 쓰지 않는다.
10. 마지막에 보고: 파일 경로, 레슨별 퀴즈 수, 실습 코드 실행 결과(실제 출력), 시트 밖 사실을 썼는지 여부(썼으면 목록). 400자 이내.

## 사실 시트 (확인 등급 포함)

### A. ALM 도구 기능
- A1 codebeamer 공식 문서(PTC, r3.2): association 은 "marked as Suspected in case the associated item is modified." Reverse 는 원 항목이 바뀔 때, Bi-directional 은 어느 쪽이든 바뀔 때. suspect 는 배지에서 바로 해소할 수 있다. 출처: support.ptc.com/help/codebeamer/r3.2 (ug_associations)
- A2 codebeamer Traceability Report: "a table that correlates any number of sets of any trackers or tracker types in a desired order." 출처: support.ptc.com/help/codebeamer/r2.2
- A3 Polarion(Siemens 블로그): "The link should always point from child to parent." LiveDoc 에 Auto-Suspect 옵션이 있다(21 R2 릴리스 노트). 정확한 suspect 발동 조건의 공식 문서 본문은 이번 조사에서 확인하지 못했다. 출처: blogs.sw.siemens.com/polarion
- A4 Polarion·codebeamer 의 baseline, coverage browser, review hub, 전자서명: 공식 문서 본문을 이번 조사에서 확인하지 못했다. 본문에는 "일반 개념"으로만 설명하고 "공식 문서 확인 필요"로 적는다.
- A5 Jira(Atlassian 공식): JQL `linkedIssues(issueKey, linkType)` 로 연결된 이슈를 찾는다. commit 메시지나 PR 제목에 work item key 를 넣으면 개발 패널에 연결된다. smart commit 은 관리자가 켜야 한다. 출처: support.atlassian.com, confluence.atlassian.com (Jira 문서)
- A6 Jira 기본 기능에 suspect link 와 baseline 이 있다는 문서는 찾지 못했다. "없다"고 명시한 공식 문서도 찾지 못했다. Atlassian Community 공개 서한에 링크는 "little more than a labeled directed arrow" 라는 표현이 있다 [요약만].
- A7 마켓플레이스 앱 [벤더]: Xray "Full traceability across requirements, tests, executions & defects". Requira "suspect links flag everything it affects", "immutable baselines". 출처: marketplace.atlassian.com
- A8 오픈소스: Sphinx-Needs("Bringing X-as-Code engineering to the Sphinx framework"), Doorstop("Requirements management using version control"), StrictDoc(기술 문서·요구 관리), OpenFastTrace("a requirement management and tracing suite"), Reqflow(문서 간 요구 추적). 출처: 각 프로젝트 저장소·문서
- A9 GitHub 공식 문서: required status checks(통과해야 merge), rulesets(브랜치·태그 규칙), CODEOWNERS("Code owners are automatically requested for review when someone opens a pull request that modifies code that they own"), PR template. 출처: docs.github.com
- A10 Automotive SPICE: 2005 HIS(독일 OEM 모임)가 첫 발표, 2015 v3.0, 2017 v3.1, 2023-11 v4.0(VDA QMC). SWE.1 성과에 "Consistent bidirectional traceability is established between software requirements and system requirements" 가 있다(UL Solutions 해설 자료 기준, 원문 대조 필요). 같은 자료: consistency 는 리뷰로 확립한다.
- A11 ISO 26262-8 11절: 도구가 오류를 넣거나 놓칠 가능성(TI)과 그 오류를 잡을 수단(TD)으로 도구 신뢰 수준(TCL)을 정한다 [요약만].

### B. AI-DLC, loop, agent 운영
- B1 AI-DLC 는 AWS 가 2025년 발표. 원전 3단계 Inception · Construction · Operations. 저장소 `awslabs/aidlc-workflows` README(2026-11 조회, 버전 2.11.4): "5 phases and 33 stages", "Human approval gates", audit trail [벤더].
- B2 Microsoft Learn: inner loop = "the iterative process that a developer performs when writing, building, and debugging code", version control 에 들어가기 전. outer loop = PR 로 공유한 뒤의 리뷰·자동 검사·보안 점검, 피드백이 분~시간 단위. 출처: learn.microsoft.com (2025-10)
- B3 Augment Code [벤더]: inner = pre-commit, outer = push 이후 전부. agent 때문에 outer loop 가 병목이 된다고 주장(2026-07).
- B4 GitHub Copilot coding agent 공식 문서 [벤더]: "Draft pull requests created by Copilot cloud agent must be reviewed and merged by a human." 작업을 시킨 사람은 그 PR 을 승인할 수 없다. 출처: docs.github.com
- B5 GitHub Agentic Workflows(gh-aw) [벤더]: "Agents read by default. Every write is checked before it lands."
- B6 Claude Code Action 보안 문서 [벤더]: "Claude does not create pull requests automatically". 실행은 write 권한 사용자로 제한.
- B7 Uber uReview(Uber 블로그 2025-08-12) [자사 발표]: "analyzes over 90% of the weekly ~65,000 diffs", 개발자가 코멘트의 75% 를 유용하다고 표시.
- B8 Stripe Minions(Stripe 블로그 2026-02-09) [자사 발표]: "Over a thousand pull requests merged each week at Stripe are completely minion-produced", "while they're human-reviewed, they contain no human-written code". CI 재시도는 최대 2회.
- B9 Meta Diff Risk Score(Meta 블로그 2025-08-06) [자사 발표]: 변경 위험 점수로 코드 동결 기간에도 "10,000+ code changes" 를 반영.
- B10 Kiro 공식 문서 [벤더]: spec 은 requirements.md · design.md · tasks.md. 요구는 EARS 표기 "WHEN [condition/event] THE SYSTEM SHALL [expected behavior]". GitHub Spec Kit [벤더]: "Every architectural decision traces back to specific requirements" (주장이며 강제 방법은 문서에서 확인 못 함).
- B11 NIST AI RMF 1.0 은 2023-01-26 공개, "intended for voluntary use". 출처: nist.gov
- B12 임베디드 agent 인터뷰 연구(arXiv 2601.10220, 2026-01, 4개 회사 시니어 10명): "We need to certify agentic systems, but it's unclear how to do that when models keep changing". 실무 사례로 프롬프트 버전 관리와 사람 검토를 들었다.
- B13 AGENTS.md: agent 용 지시 파일 관례. Linux Foundation 산하 Agentic AI Foundation 이 관리한다고 사이트에 적혀 있다.

### C. 생산성 연구와 지표 틀
- C1 METR 무작위 대조 실험(2025-07-10): 숙련 오픈소스 개발자 16명, 이슈 246건. AI 를 쓰면 "19% longer". 시작 전 예상은 24% 빨라짐, 끝난 뒤에도 20% 빨라졌다고 믿음. 출처: metr.org
- C2 METR 후속(2026-02-24): 57명, 과제 800개 이상. 원 참가자 추정 −18%(신뢰구간 −38%~+9%, 음수가 빨라짐), 신규 참가자 −4%(−15%~+9%). METR 는 AI 없이 일하기 싫어 참여를 꺼리는 선택 편향 때문에 "an unreliable signal" 이라 평가.
- C3 Cui 외(Microsoft·Accenture·Fortune 100 한 곳, 개발자 4,867명, 현장 실험 3건): Copilot 사용 집단의 완료 과제 "26.08% increase (SE: 10.3%)". 연구자 일부가 Microsoft 소속. 30~40% 는 도구를 써 보지도 않음.
- C4 Peng 외(arXiv 2302.06590, 2023-02): JavaScript HTTP 서버 구현 과제 하나에서 Copilot 집단이 "55.8% faster". GitHub 관련 연구.
- C5 Google 내부 무작위 실험(arXiv 2410.12944, 2024-10): 96명, 약 21% 빨라짐, "our confidence interval is large" [자사 발표].
- C6 DORA 2024(Google Cloud): AI 도입이 25% 늘 때 처리량 1.5% 감소, 안정성 7.2% 감소로 추정. 응답자 39% 가 AI 생성 코드를 거의 또는 전혀 신뢰하지 않음.
- C7 DORA 2025: "AI adoption is now linked to higher software delivery throughput." 그리고 "AI's primary role is as an amplifier, magnifying an organization's existing strengths and weaknesses."
- C8 DORA 지표 5개: 처리량 3개(리드타임, 배포 빈도, 복구 시간)와 불안정성 2개(변경 실패율, 재작업율). 재작업율 = 장애 때문에 계획 없이 나간 배포의 비율. 출처: dora.dev (2026-01 갱신)
- C9 Faros AI(2025-07, 개발자 1만 명 이상, 1,255개 팀) [벤더]: AI 를 많이 쓰는 팀은 과제 21% 더 완료, PR 98% 더 merge, 그런데 PR 리뷰 시간 91% 증가, PR 크기 154% 증가, 개발자당 버그 9% 증가. 회사 수준에서는 유의한 개선 없음.
- C10 Uplevel(약 800명, 관찰 연구) [벤더]: Copilot 접근 집단의 버그율 +41%. 인과가 아니라고 스스로 밝힘.
- C11 Stanford Denisov-Blanch 발표(2025-07, 10만 명 이상): 산출 30~40% 증가처럼 보이지만 재작업을 빼면 순이득 15~20%, 복잡한 기존 코드에서는 0~10% (발표 요약 기준, 논문 확인 못 함).
- C12 Stack Overflow 2025 설문: AI 정확도를 불신 46%, 신뢰 33%. 66% 가 "almost right, but not quite" 를 불만으로 꼽음.
- C13 GitClear(2020~2024, 변경 2억 1,100만 줄): 인접 코드를 5줄 이상 복제한 블록 빈도가 8배 [분석 도구 벤더]. 2주 내 churn 3.1%(2020)에서 5.7%(2024) [요약만].
- C14 DX Core 4 [벤더]: speed, effectiveness, quality, business impact. DX AI 측정: utilization, impact, cost.

### D. 기업 발표
- D1 Google: 신규 코드의 25% 이상을 AI 가 작성(2024-10 발언), 75%(2026-04 Semafor 보도, 정의 미공개, 독립 검증 어려움) [자사 발표].
- D2 Microsoft Nadella(2025-04): 저장소 코드의 "maybe 20%, 30%" [자사 발표].
- D3 Meta(the-decoder 2026-09-08 보도): AI 도구 사용량을 엔지니어 평가에 쓰던 것을 중단. 내부 순위표를 노린 토큰 대량 소비(tokenmaxxing) 가 원인. 지금 기준은 "the quality, speed, and complexity of the work".
- D4 Shopify(2025-03): "Reflexive AI usage is now a baseline expectation". 성과·동료 평가 설문에 AI 사용 문항 추가.
- D5 Zapier: 직원 AI 활성 사용률 63%(2023 말), 77%(2024 말), 이후 97% [자사 발표].
- D6 Airbnb: 테스트 파일 약 3,500개 이전을 예상 1.5년에서 6주로 [자사 발표].
- D7 AMD(IEEE Spectrum 2026-08 임원 기고) [자사 발표]: AI 로 생산성 30% 향상, 리뷰·시험을 통과한 AI 생성 코드 비율 20% 돌파, 2027 목표 25%. 30% 의 측정 기준은 글에 없음.
- D8 Nvidia(Cursor 블로그 2026-02) [Cursor 측 발표]: 개발자 3만 명 이상이 매일 사용, commit 된 코드 3배 이상, 버그율 유지. Nvidia 의 독립 검증은 확인 못 함.
- D9 삼성전자 DS(삼성 반도체 기술 블로그, 2026-10 추정) [자사 발표]: 사내 AI 코딩 agent "Code Mate". 사내 개발자 1만 명 이상 사용, 온프레미스("development data is never transmitted externally"), 일부 사례에서 3~4일 작업이 하루로. 대상은 "semiconductor facility and process software" 이며 펌웨어 언급은 없음.
- D10 삼성전자 DX: 2025-06 Cline 베타(Korea Times). 2026-05 보안 교육 이수자에게 외부 AI 사용 권한(헤럴드경제).
- D11 SK hynix: 사내 생성형 AI 플랫폼 GaiA(2025-08 아시아경제). 2026-11 MTN 보도: ChatGPT 파일럿을 "우선 소프트웨어 개발에 활용될 계획". **SSD 펌웨어 개발의 AI 적용 방식과 생산성 KPI 는 공개 자료를 찾지 못했다.**
- D12 Micron, WD/SanDisk, Kioxia, Solidigm, Marvell, Qualcomm, Intel, NXP, Renesas: 펌웨어 개발 AI 적용 수치는 공개 자료를 찾지 못했다.
- D13 국내 AI-DLC(바이라인네트워크 2026-07-22, AWS 간담회): 현대해상 "요구 사항 정의부터 개발까지 6시간", LG유플러스 "코딩 자체는 30~40분". 비율로 환산한 생산성 수치는 없음 [벤더 행사 발표].
- D14 MISRA 연구(arXiv 2506.23535, IEEE Access 2025): MISRA C++:2008 기준, "none of the evaluated LLMs generated MISRA-compliant code despite clear prompts". 평가 대상 ChatGPT, Gemini, DeepSeek, Meta AI, Copilot.
- D15 AI 생성 임베디드 C 코드의 Coverity 결함 밀도를 독립적으로 잰 공개 자료는 찾지 못했다. intacs·VDA 의 생성형 AI 공식 입장도 찾지 못했다.

### E. 일반 지식(써도 됨)
- Goodhart 의 법칙: "측정이 목표가 되면 좋은 측정이 아니게 된다". 영국 경제학자 Charles Goodhart 가 1975년에 낸 생각이고, 지금 널리 쓰는 문장은 Marilyn Strathern(1997) 의 표현이다.
- Amdahl 의 법칙(Gene Amdahl, 1967): 전체 중 빨라지는 부분의 비율이 전체 속도 향상의 한계를 정한다.
- Cohen's kappa(Jacob Cohen, 1960): 두 판정자의 일치도에서 우연히 맞을 확률을 뺀 값. κ = (po − pe) / (1 − pe).
- git 은 내용을 hash 로 식별한다. commit hash 가 들어간 주소(permalink)는 그 시점 내용을 그대로 가리킨다.

## 레슨 명세

### 담당 A — 파일 lessons-a.html (l1~l4)

**l1 (L1 입문) Polarion과 codebeamer가 대신 해 주던 일**
- 훅: 추적성 100% 인 과제에서 요구가 바뀌었는데 시험은 그대로였다면, 그 100% 는 무엇을 뜻하는가.
- 핵심 3: ① 추적성(traceability) = 요구·설계·코드·시험이 링크로 이어짐 ② 일관성(consistency) = 이어진 양쪽의 내용이 서로 맞음 ③ ALM 도구가 해 주던 네 가지 = 종류가 있는 링크, suspect 표시, baseline(시점 고정), 추적표·커버리지 보고.
- 심화 표: 네 기능 / 하는 일 / 근거(A1~A4). A4 는 "공식 문서 확인 필요" 표기.
- 역사: A10 연도만 사용.
- 사례: A1 (codebeamer suspect 정의 인용).
- 실습(종이): 요구 3개·시험 3개 표에서 요구 하나를 바꿨을 때 어떤 링크가 suspect 인지 손으로 표시. 가상 예시.
- 미션(게임형, 틀린 곳 찾기): 추적표에서 "링크는 있지만 내용이 안 맞는" 줄 찾기.

**l2 (L1 입문) Jira·Confluence·GitHub에 있는 것과 없는 것**
- 핵심 3: ① Jira 링크는 방향과 이름이 있는 화살표 ② 개발 패널은 issue key 로 commit·PR 을 묶음 ③ suspect 와 baseline 은 직접 만들거나 앱·오픈소스로 채워야 함.
- 심화 표 1: 기능 / 기본 제공(A5, A9) / 빈 곳. 심화 표 2: 빈 곳을 채우는 선택지 세 가지(마켓플레이스 앱 A7, 오픈소스 A8, 자작) 와 장단점. 장단점은 "제안"으로.
- `.note`: A6 을 정직하게(없다고 명시한 공식 문서도 못 찾았다).
- 사례: A9 CODEOWNERS 인용, A7 은 벤더 문구임을 밝힘.
- 실습: JQL 한 줄 써 보기 `issue in linkedIssues("FW-101", "verifies")` (FW-101, 링크 이름은 가상 예시. 결과는 "관찰할 점").

**l3 (L2 초급) 자작 체계의 뼈대: 원본 하나, 번호, 링크 종류**
- 설계 제안(전부 "제안"으로 표기):
  - 원본은 git 하나. 요구·설계·시험 명세는 git 의 markdown/yaml. Jira 는 상태와 승인 판정. Confluence 는 읽기용 발행본.
  - 번호: `REQ-`, `ARC-`, `IT-`(통합시험), Jira key.
  - 링크 종류 4개: `satisfies`(설계가 요구를 만족), `implements`(PR·코드가 요구·설계를 구현), `verifies`(시험이 요구를 검증), `evidences`(시험 결과가 시험과 commit 을 증명).
  - 링크 레코드 필드: from, to, type, from_hash, to_hash, commit, author(human 또는 agent 이름), verified_by.
  - 강제 수단: PR 제목에 Jira key(required status check), commit trailer `Refs: REQ-123`, 요구 파일에 CODEOWNERS, PR template (A9).
- `.note`: 자작 도구도 ISO 26262 를 적용하는 과제에서는 도구 신뢰 평가 대상이 될 수 있다(A11, 요약만).
- 사례: A8 중 Doorstop·Sphinx-Needs 가 "요구를 버전 관리 안에 둔다"는 같은 생각 위에 있음.
- 실습(Python): PR 제목 5개 목록에서 Jira key 정규식 `[A-Z][A-Z0-9]+-\d+` 가 없는 것을 찾아 출력. 실행 확인.

**l4 (L3 중급) suspect와 baseline을 직접 만드는 알고리즘**
- 설계 제안:
  - 링크를 만들 때 양쪽 내용의 hash 를 저장. suspect = 지금 hash 와 저장된 hash 가 다름.
  - 공백·줄바꿈만 바뀐 것은 정규화해서 suspect 로 치지 않음.
  - suspect 해소는 사람의 확인 기록(누가, 언제, 판단)이 있어야 함. agent 는 해소안을 제안만.
  - baseline = git tag + `{번호: hash}` 목록 파일. drift = baseline 목록과 현재의 차이.
  - 커버리지 = 요구에서 시험 결과까지 링크를 따라 도달 가능한지.
- 실습(Python, 약 40줄, hashlib): 요구 3개, 시험 3개, 링크 3개 딕셔너리. 요구 하나의 문장을 바꾸고 suspect 목록과 커버리지 비율을 출력. 공백만 바꿨을 때 suspect 가 아님도 보여 줌. 실행 확인 필수.
- 사례: A1 의 Reverse / Bi-directional 을 "어느 쪽이 바뀔 때 표시하나"의 실제 설계 선택지로 소개.
- 미션: 하위(시험)가 바뀌었을 때도 상위(요구)를 suspect 로 표시해야 하는가. 답안에 양방향의 장단점.

### 담당 B — 파일 lessons-b.html (l5~l7)

**l5 (L3 중급) inner loop와 outer loop: 만드는 쪽과 확인하는 쪽**
- 핵심 3: ① inner loop = 개발자와 코드 agent 가 commit 전에 도는 고리(B2) ② outer loop = PR 이후의 리뷰·검사·승인 고리(B2) ③ 두 고리는 "증거 묶음"으로 만난다.
- 설계 제안 — inner loop 가 PR 에 실어 보내는 증거 묶음: 요구 번호, 변경 요약, 단위시험 결과, 링크 초안, AI 사용 표시(어떤 agent, 어떤 규칙 파일 버전). outer loop 는 이 묶음만 보고 판정하고 코드를 고치지 않는다.
- 독립성 원칙(제안): 만든 agent 와 검사하는 agent 는 운영 주체(개발팀 / SE 파트), 규칙 파일, 가능하면 모델까지 다르게. 같은 실수를 같이 통과시키지 않기 위함.
- 심화 표: 구분 / inner loop / outer loop (주체, 시점, 속도, 산출물, 권한).
- 사례: B4(Copilot: 사람이 리뷰·merge, 시킨 사람은 승인 불가), B8(Stripe: agent 가 쓴 PR 도 사람이 리뷰). B3 은 벤더 주장으로.
- 역사: B1, B2 의 연도만. AI-DLC 2025.
- 실습(문서 작성): PR 설명 템플릿의 증거 묶음 칸 채우기. 가상 예시.
- 미션(역할극): 개발자가 "내 agent 가 이미 검사했다"고 할 때 SE 담당자의 답.

**l6 (L4 실무) outer loop agent 만들기·관리하기와 governance**
- 설계 제안 — 만드는 순서 5단계: ① 언제 도는지(PR 마다, 매일 밤, baseline 찍을 때) ② 규칙 검사 먼저(번호·링크 존재·hash suspect. 결과가 매번 같음) ③ AI 판정은 그다음(시험이 그 요구를 정말 검증하는지. 근거 문장을 인용하게 함) ④ 판정을 지워지지 않게 기록(Pass / Fail / Unknown, Jira 와 git) ⑤ 사람이 서명.
- 설계 제안 — 관리: 규칙·프롬프트를 SE 파트 저장소에 코드로 두고 CODEOWNERS 로 변경 승인. 모델 버전 고정. 골든셋(사람이 미리 판정한 사례 50~100건)으로 규칙·모델을 바꿀 때마다 일치도(Cohen's kappa) 측정. 처음에는 Warning(관찰), 기준을 넘으면 Enforce(차단). 제품 코드에는 읽기 권한만(B5). 사람이 판정을 뒤집은 기록(override)을 남김.
- 설계 제안 — 세 층 governance 표: 과제(PL: 게이트 운영, suspect 해소, 서명) / SE 파트(규칙·골든셋 소유, 감사, KPI 계산) / 조직(허용 도구·데이터 반출 정책, KPI 정의, 지표를 개인 평가에 쓰지 않는 원칙).
- 사례: B7(Uber uReview 수치), B12(인증 불확실성 인용). B11 은 한 줄.
- 쉬운 예시: 골든셋 10건 중 8건 일치 같은 작은 숫자. kappa 계산 예를 실제 숫자로(가상 예시, 계산이 맞는지 검산).
- 실습(Python): 사람 판정과 agent 판정 리스트 각 10개에서 일치율과 Cohen's kappa 계산. 실행 확인.
- 미션: 모델 버전이 바뀐 날 해야 할 일 순서 정하기.

**l7 (L4 실무) 전통 KPI 열 개를 AI 시대에 다시 읽기**
- 훅: Meta 는 왜 AI 사용량을 평가에서 뺐을까(D3).
- 핵심 3: ① AI 는 "했다는 표시"를 싸게 만든다 ② 100% KPI 는 하한 게이트로 남기고 ③ 그 옆에 "진짜인지" 재는 짝 지표를 둔다(전부 제안).
- 심화 표(.tbl, 열 3개: 기존 KPI / AI 가 바꾸는 것 / 짝 지표 제안). 열 줄:
  1. 요구사항 review 율 / review 수행 표시를 agent 가 쉽게 채움 / 사람 승인 기록 비율, review 지적 밀도
  2. 품질 속성 달성율 100% / 달성 판정이 문서상 선언에 그칠 수 있음 / 측정 가능한 합격기준과 시험 증거가 링크된 속성 비율
  3. 추적성 100% / 링크는 agent 가 대량 생성 / 유효 추적율, suspect 체류 시간
  4. code review 수행율 100% / PR 이 커지고 리뷰가 얕아짐(C9) / PR 크기 중앙값, 리뷰 대기 시간, 사람 승인 구분
  5. SW architecture maturity 5점 / 설계서와 코드가 따로 감 / 의존성 규칙 위반 수, 설계 대비 drift
  6. 코딩 스타일 위반수 / 위반을 지우는 대신 억제 주석으로 가릴 수 있음(D14 를 근거로 AI 코드가 저절로 규칙을 지키지 않음) / 억제 주석 수, 승인된 deviation 수
  7. 잠재결함수 0 (Coverity) / 0 을 맞추려 무시 처리 / 무시 처리 비율, 신규 유입 밀도. D15 를 정직하게 적음
  8. Integration Test Coverage 100% / 실행만 하고 확인은 안 하는 시험 / 요구 기반 커버리지, 일부러 결함을 넣었을 때 잡는 비율(mutation score)
  9. Test Case Pass 율 100% / 예전 결과를 다시 씀 / 현재 commit 에 묶인 결과 비율, 불안정 시험 비율
  10. 결함해결율 100% / 닫기만 하고 다시 열림 / 재오픈율, 유출 결함 비율
- 사례: D3(Meta), C9(Faros, 벤더).
- 역사: Goodhart 1975, Strathern 1997(E).
- 실습(종이·표): 우리 과제 KPI 하나를 골라 "게이트 / 짝 지표 / 데이터 출처" 세 칸 채우기.
- 미션(게임형, 범인 찾기): 모든 KPI 가 100% 인데 현장 결함이 나온 가상 과제에서 어느 지표가 속았는지.

### 담당 C — 파일 lessons-c.html (l8~l10 + 부록)

**l8 (L5 심화) 밖에서는 무엇을 재나: 연구와 기업 발표 읽는 법**
- 훅: C1(예상 24% 빨라짐, 체감 20% 빨라짐, 실제 19% 느려짐).
- 핵심 3: ① 누가 잰 숫자인가(독립 / 자사 / 벤더) ② 무엇을 잰 숫자인가(코드 양, 과제 수, 결과 품질) ③ 반도체 펌웨어의 공개 수치는 거의 없다(D11, D12, D15).
- 심화 표 1 "통제 실험·연구": C1~C5, C9~C11 (연구 / 결과 / 주의점).
- 심화 표 2 "지표 틀": C8 DORA, C14 DX.
- 심화 표 3 "기업 발표": D1~D9 (회사 / 재는 것 / 등급).
- 심화 표 4 "반도체·임베디드": D9~D15, B12. "공개 자료 없음" 을 그대로 적는다.
- `.note`: C6 과 C7 이 1년 사이 방향이 바뀌었다는 점, C2 의 선택 편향.
- 사례: C1, D9.
- 역사: C4(2023) → C6(2024) → C1(2025-07) → C7(2025) → C2(2026-02) 순서로 "숫자가 계속 뒤집혔다".
- 실습: 기사 한 줄("AI 로 생산성 30% 향상", D7)을 세 질문(누가, 무엇을, 무엇과 비교)으로 뜯어보기.
- 미션(내기형): 경영진이 "경쟁사는 코드의 75% 를 AI 가 쓴다는데 우리 KPI 도 그걸로 하자"고 할 때 답하기(D1, D3 근거).

**l9 (L5 심화) 새 KPI 수식과 모으는 방법**
- 전부 "설계 제안". 세 묶음 표(.tbl, 열 3개: 지표 / 수식 / 얻으려는 것).
  - 추적성: T1 링크 존재율 = 링크 있는 요구 ÷ 전체 요구. T2 유효 추적율 = (hash 일치하고 검증 통과한 링크를 가진 요구) ÷ 전체 요구. T3 끝까지 이어진 비율 = 요구에서 현재 commit 의 시험 결과까지 닿는 요구 ÷ 전체 요구. T4 고아 변경율 = 요구 번호 없는 merge ÷ 전체 merge. T5 suspect 체류 시간 = 표시부터 해소까지의 중앙값(일).
  - 일관성: C1 불일치율 = 검사에서 Fail 인 항목 ÷ 검사 항목. C2 baseline drift = 승인 없이 바뀐 항목 ÷ baseline 항목. C3 판정 일치도 = 골든셋에서의 Cohen's kappa. C4 override 율 = 사람이 뒤집은 판정 ÷ 전체 판정.
  - 생산성: P1 리드타임 = 요구 승인부터 시험 통과 merge 까지의 중앙값. P2 검증 완료 처리량 = 주당 (T3 을 만족하고 시험 통과한 요구 수). P3 리뷰 대기 시간과 PR 크기 중앙값. P4 재작업율 = merge 후 21일 안에 다시 고친 줄 ÷ merge 한 줄. P5 유출 결함율 = 출시 후 발견 결함 ÷ 전체 결함. P6 비용 = AI 사용 비용 ÷ 검증 완료 요구 수.
- 규칙(제안): 코드 줄 수, 토큰 사용량, AI 코드 비율은 KPI 로 쓰지 않고 참고값으로만(D3). 속도 지표는 품질 지표와 짝으로(C8 의 처리량·불안정성 묶음과 같은 생각). 팀 단위로만 보고 개인 평가에 쓰지 않음. 처음 3개월은 목표 없이 기준선만.
- 수집 알고리즘(제안, 5단계 `.cap` 또는 ol): 매일 밤 ① git 에서 번호·링크·hash 읽기 ② GitHub API 로 PR(제목, 크기, 리뷰 시간, merge 시각) ③ Jira API 로 상태·승인·결함 ④ 그래프로 묶어 T·C·P 계산 ⑤ 결과를 JSON 으로 git 에 commit 하고 Confluence 에 발행.
- 실습(Python): 요구 6개의 작은 데이터(링크 유무, hash 일치, 시험 결과 유무)로 T1, T2, T3 계산. 실행 확인. T1 은 높고 T2·T3 은 낮게 나오게 데이터 구성.
- 사례: C8(DORA 가 처리량과 불안정성을 함께 봄), D3.
- 역사: E 의 Cohen 1960, C8.
- 미션: T1 = 100%, T2 = 60% 인 과제의 보고서 한 줄을 어떻게 쓸까.

**l10 (L6 전문가) 시뮬레이션으로 기대치 보기, 그리고 모르는 것 관리**
- 핵심 3: ① 코딩이 빨라져도 전체는 코딩 비율만큼만 빨라진다(Amdahl, E) ② 리뷰가 그대로면 대기열만 쌓인다 ③ 시뮬레이션 숫자는 가정의 결과이며 예측이 아니다.
- 본문에 시뮬레이터 링크: `<a href="simulator.html">AI-Native KPI 시뮬레이터 열기</a>`. 세 시나리오(AI 없음 / inner loop 만 / inner + outer loop).
- 시뮬레이터 실제 출력(이 값만 사용. 기본 가정, 26주, 마지막 4주 평균):
  - 기본: merge 건수 16.2 / 17.1 / 19.7 건/주. 검증 완료 처리량 13.1 / 12.6 / 18.0. 링크 존재율 92% / 96% / 100%. 유효 추적율 76% / 76% / 98%. 숨은 불일치 68 / 90 / 8건.
  - "느려지는 경우"(속도 배수 0.85, C1 기반): merge 16.2 / 14.9 / 16.7.
  - "빨라지는 경우"(속도 배수 2.25, C4 기반): merge 16.2 / 19.7 / 23.4, inner loop 만일 때 리드타임 2.1주.
  - "리뷰가 막히는 경우": inner loop 만일 때 merge 12.4, 리드타임 21주 이상.
  - 읽는 법: inner loop 만 쓰면 merge 는 6% 늘지만 검증 완료 처리량은 4% 줄어든다(기본 가정에서). 이 숫자는 가정에서 나온 것임을 반복.
- 쉬운 예시: Amdahl 계산. 코딩이 전체의 40%, AI 로 코딩이 2배 빨라지면 전체는 1 ÷ (0.6 + 0.4/2) = 1.25배. 검산.
- blindspot 표(제안): 자작 도구의 신뢰 근거(A11) / suspect 자작 필요(A6) / 100% KPI 가 링크 존재만 뜻할 위험 / 벤더 수치 편향(C 묶음) / 펌웨어 특수성과 공개 수치 부재(D11~D15) / inner 와 outer 가 같은 모델일 때 같은 실수.
- unknowns 표(질문 / 왜 중요한가): 적용 표준과 등급, Jira Cloud 인지 Data Center 인지와 앱 설치 가능 여부, 요구 원본의 현재 위치, 현재 KPI 기준선, 사내 허용 AI 도구와 코드 반출 정책, 경쟁사 내부 KPI(공개 자료 없음).
- 도입 순서(제안): 1개 과제·1개 모듈에서 관찰(Warning) 3개월 → 기준선 → 짝 지표 목표 → Enforce.
- 실습: 시뮬레이터에서 프리셋 4개를 차례로 눌러 표의 값 확인, "리뷰에 쓰는 시간 비율" 을 올려 리드타임 변화 관찰. 결과는 "관찰할 점".
- 사례: C9(Faros: PR 은 늘었는데 회사 수준 개선은 없음, 벤더), C1.
- 역사: Amdahl 1967 → DORA(C8) → AI-DLC 2025(B1).
- 미션: 경영진 보고용 "기대치 한 문장" 쓰기(범위와 가정을 포함).

**부록 (같은 파일 끝)**: `<section class="lesson" id="glossary">` — `.lhead` 에 `<span class="lv lv3">부록</span>`, `<h2>용어집 · 한 장 요약 · 출처</h2>`, `<h3>한 장 요약</h3>` `ul.plain` 10줄 이내, `<h3>용어집</h3>` `dl.gl` 20개 안팎(추적성, 일관성, suspect, baseline, drift, inner loop, outer loop, 증거 묶음, 골든셋, Cohen's kappa, override, Warning/Enforce, 유효 추적율, 고아 변경, 재작업율, 유출 결함, 검증 완료 처리량, Goodhart 의 법칙, Amdahl 의 법칙, TCL), `<h3>출처와 확인 등급</h3>` — 사실 시트 A~D 의 출처를 `ul.plain` 으로 묶어 나열하고 각 항목 끝에 (본문 확인 / 2차 요약 / 벤더·자사 발표) 를 표시. 마지막에 `<button class="btn done-btn" type="button">용어집 확인 완료</button>`.
