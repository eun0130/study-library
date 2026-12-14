# 10권 「온톨로지 완전 정복」 집필 명세 (slug: ontology)

공통 규칙은 `D:/0.study/ai/_src/SPEC.md` 를 그대로 따른다. 이 문서는 그 위에 얹는 책별 설계다.
두 문서가 다르면 이 문서가 우선한다.

- 조각 위치: `D:/0.study/ai/_src/ontology/` (`00-head.html`, `01.html`~`10.html`, `99-tail.html`)
- 빌드: `python D:/0.study/ai/_src/build.py ontology` → `D:/0.study/ai/ontology.html`
- 구조 참고(읽기 전용): `D:/0.study/ai/_src/ml/00-head.html`, `ml/03.html`, `ml/99-tail.html`
- 책 제목: `온톨로지 완전 정복` · eyebrow: `10 · ONTOLOGY · KNOWLEDGE GRAPH`

## 독자와 목표
중학생 수준 초보자가 "온톨로지가 뭔지 한 문장으로 말하기"에서 출발해,
직접 RDF/OWL 을 쓰고 추론·검증하고, LLM 과 묶어 쓰는 설계 판단까지 올라간다.
이 책의 척추: **데이터에 뜻을 붙인다 → 기계가 그 뜻으로 새 사실을 끌어낸다 → 틀린 데이터를 걸러 낸다 → 사람·LLM 이 함께 쓴다.**

## 레슨 설계 (id·제목·레벨 고정. 목차와 교차 링크가 이 표에 의존한다)

| id | 레벨 | 제목 | 꼭 다룰 것 |
|---|---|---|---|
| l1 | L1 입문 | 온톨로지란 무엇인가 | 철학의 존재론에서 컴퓨터 과학의 온톨로지로. Gruber(1993) 정의 "개념화의 명시적 명세", Studer 외(1998) "공유된 개념화의 형식적·명시적 명세". 용어 목록 → 분류체계(택소노미) → 시소러스 → 온톨로지 스펙트럼. 온톨로지 vs 데이터베이스 스키마 vs 지식 그래프. 구성 요소: 클래스·개체(인스턴스)·속성·공리 |
| l2 | L1 입문 | 트리플과 RDF | 주어·서술어·목적어. IRI, 리터럴(자료형·언어 태그), 빈 노드. Turtle 문법(접두어, `a`, `;` `,`). 그래프로 그리기. 직렬화 형식(Turtle, JSON-LD, N-Triples, RDF/XML). 표(행·열)와 트리플의 변환 |
| l3 | L2 기초 | RDFS: 클래스와 속성의 뼈대 | `rdfs:Class`, `rdfs:subClassOf`, `rdfs:subPropertyOf`, `rdfs:domain`, `rdfs:range`, `rdfs:label`/`comment`. RDFS 추론 규칙 손으로 따라가기. **domain/range 는 제약이 아니라 추론 규칙**이라는 함정 |
| l4 | L2 기초 | SPARQL: 그래프에 질문하기 | SELECT·WHERE 트리플 패턴, 변수, FILTER, OPTIONAL, UNION, ORDER BY/LIMIT, 집계(GROUP BY·COUNT), 속성 경로(`/`, `*`, `+`), ASK·CONSTRUCT·DESCRIBE. SQL 과 비교. 공개 엔드포인트(Wikidata) |
| l5 | L3 중급 | OWL: 뜻을 더 정밀하게 | 클래스 표현(교집합·합집합·여집합), 제약(`someValuesFrom`, `allValuesFrom`, 개수 제약), `equivalentClass`, `disjointWith`, 속성 특성(함수형·역·대칭·추이). **개방 세계 가정(OWA)** 과 **유일 이름 가정 없음**. `owl:sameAs`. 필요조건 vs 필요충분조건(정의된 클래스) |
| l6 | L3 중급 | 추론기와 기술 논리 | TBox/ABox, 추론 과제(일관성·만족가능성·포섭·개체 분류). 기술 논리 표기 맛보기(ALC, ⊓ ⊔ ¬ ∃ ∀ ⊑), OWL 2 DL 의 바탕 SROIQ. 표현력과 계산 비용의 맞교환. OWL 2 프로파일 EL·QL·RL 을 언제 쓰나. 추론기(HermiT, Pellet, ELK). 정방향(구체화) vs 역방향(질의 재작성) |
| l7 | L4 실무 | 온톨로지 설계 방법론 | 역량 질문(Competency Question). Noy·McGuinness 「Ontology Development 101」 7단계. 재사용(schema.org, SKOS, Dublin Core, FOAF, PROV-O, 상위 온톨로지 BFO). 이름 짓기·IRI 설계. 흔한 설계 실수(클래스 vs 개체, is-a 남용, 부분-전체를 subClassOf 로). 도구 Protégé. 온톨로지 설계 패턴 |
| l8 | L4 실무 | SHACL 과 품질 검증 | OWL 로는 "빠진 값"을 못 잡는 이유(OWA). SHACL 노드 셰이프·속성 셰이프, `sh:minCount`, `sh:datatype`, `sh:class`, `sh:pattern`, 검증 보고서. OWL(추론) vs SHACL(검증) 역할 분담. 품질 점검 도구(OOPS!, ROBOT report), 버전·변경 관리 |
| l9 | L5 심화 | 지식 그래프와 현장 | 지식 그래프 = 온톨로지(스키마) + 사실(데이터). Google Knowledge Graph(2012), Wikidata, DBpedia, 링크드 데이터 4원칙. RDF 그래프 vs 속성 그래프(Cypher, GQL), RDF-star/RDF 1.2 현황. 관계형 DB 연결(R2RML, OBDA/가상 그래프). 분야 사례: Gene Ontology, SNOMED CT, schema.org, 자동차(COVESA VSS 등). 기업용 "온톨로지"(Palantir Foundry 식 용법)와 W3C 식의 차이 |
| l10 | L6 전문가 | 온톨로지와 LLM, 그리고 운영 | LLM 의 약점(환각·최신성·근거)과 온톨로지의 약점(구축 비용)을 서로 메우기. GraphRAG, 자연어→SPARQL, 온톨로지로 출력 제약·검증(SHACL 가드레일), LLM 으로 온톨로지 초안 만들기와 사람 검수, 지식 그래프 임베딩(TransE) 맛보기, 온톨로지 정렬(매칭). 거버넌스: 소유자, 버전, 폐기(deprecation), 평가 지표. 끝에 "무엇을 온톨로지로 만들지 말아야 하나" 판단 기준 |

레슨 간 역사 사슬은 한 줄기로 잇는다: 철학·AI 지식 표현(l1) → 웹과 RDF(l2) → RDFS(l3) → SPARQL(l4) → DAML+OIL·OWL(l5) → 기술 논리 계보(l6) → 방법론·Protégé(l7) → SHACL(l8) → 링크드 데이터·지식 그래프(l9) → LLM 결합(l10).
각 레슨 마지막 고리는 위 표의 다음 레슨 주제로 넘긴다.

## 사실 씨앗 (주 세션 기억 기준. 본문에 쓰기 전에 WebSearch 로 공식 출처 확인 필수)
- Gruber, 1993, "A Translation Approach to Portable Ontology Specifications", Knowledge Acquisition
- Studer·Benjamins·Fensel, 1998, "Knowledge Engineering: Principles and Methods"
- Berners-Lee·Hendler·Lassila, 2001-05, Scientific American "The Semantic Web"
- W3C 권고: RDF 1999 → RDF 1.0 2004 → RDF 1.1 2014-02 / RDFS 2004 / SPARQL 1.0 2008-01, 1.1 2013-03 / OWL 2004-02, OWL 2 2009-10 / SKOS 2009-08 / R2RML 2012-09 / JSON-LD 1.0 2014-01 / SHACL 2017-07. RDF 1.2·SPARQL 1.2·SHACL 1.2 는 진행 상태를 w3.org 에서 확인(2026-11 기준으로 적는다)
- DAML+OIL 2001, Cyc(Lenat, 1984), WordNet(Princeton, Miller), KL-ONE(Brachman)
- Grüninger·Fox 1995 역량 질문 / Noy·McGuinness 2001 Ontology Development 101 / Protégé(Stanford)
- SROIQ: Horrocks·Kutz·Sattler 2006 / ALC: Schmidt-Schauß·Smolka 1991
- 링크드 데이터 원칙(Berners-Lee 2006), DBpedia 2007, schema.org 2011-06, Google Knowledge Graph 2012-05 "things, not strings", Wikidata 2012-10
- Gene Ontology(Ashburner 외, Nature Genetics 2000), SNOMED CT, BFO(ISO/IEC 21838-2:2021), GQL(ISO/IEC 39075:2024)
- GraphRAG: Edge 외(Microsoft Research), 2024, "From Local to Global"; TransE: Bordes 외 2013
위 항목도 확인 못 하면 쓰지 않는다. 목록에 없는 사례·수치는 반드시 검색으로 확인한 것만 쓴다.

## 이 책만의 조정 (SPEC 과 다른 점)
1. **퀴즈 Q4**: `<small>` 표기는 `Q4 실전 유형`, 보기 4개. 온톨로지는 자격증 직접 출제가 드물다. `.q` 끝의 괄호는 실제로 맞을 때만 `(정보처리기사 유형)` 등으로 쓰고, 아니면 `(실무 면접 유형)` 또는 `(설계 리뷰 유형)` 으로 쓴다.
2. **자격증 연결** 블록(라벨 문자열 그대로 필수): 과장하지 않는다. SPEC 의 시험 이름 목록에서 실제 접점이 있는 것만 칩 1~3개(예: `정보처리기사` 데이터 모델링·지식 표현, `SQLD` 모델링 비교, `ADsP`/`빅데이터분석기사` 데이터 이해·메타데이터, `Azure AI Engineer`/`Google ML Engineer` 지식 기반 RAG). 접점이 약하면 "직접 출제는 드뭅니다. 맞닿는 개념은 …" 이라고 한 줄로 솔직히 쓴다. 특정 시험에 나온다고 단정하려면 공식 출제 기준에서 확인한다.
3. **실습 환경**: 파이썬 `rdflib`, `owlrl`, `pyshacl` 세 가지만 쓴다. hero `.how` 의 실습 줄: `pip install rdflib owlrl pyshacl`. 그림으로 보고 싶으면 Protégé(무료)를 안내하되 실습 필수 도구로 삼지 않는다.
   - 검증용 파이썬: `D:/0.study/ontology/.venv/Scripts/python.exe` (rdflib 7.6.0, owlrl, pyshacl 설치됨. 추가 설치 금지). SPEC 의 labenv 경로 대신 이것을 쓴다.
   - Turtle 은 파이썬 문자열 안에 넣어 `Graph().parse(data=…, format="turtle")` 로 읽는다. 외부 파일·인터넷 불필요. 예제 IRI 접두어는 `@prefix ex: <http://example.org/> .`
   - 출력 순서가 실행마다 달라질 수 있으면 `sorted()` 나 `ORDER BY` 로 고정한 뒤 예상 결과를 적는다.
   - l4·l9 는 Wikidata 질의 서비스(브라우저) 실습을 "바꿔 보기"나 보조 단계로 넣어도 된다. 그 경우 "관찰할 점"으로 적는다.
   - 임시 스크립트는 프롬프트에서 지정한 자기 lab 폴더 안에만 만든다.
4. **예제 세계 통일**: 책 전체가 같은 작은 세계를 쓴다. 동네 동물병원 **가상 예시**: 클래스 `ex:Animal` ⊃ `ex:Dog`, `ex:Cat` / `ex:Person` ⊃ `ex:Vet` / 속성 `ex:hasOwner`, `ex:treatedBy`, `ex:name`, `ex:age` / 개체 `ex:choco`(개), `ex:nabi`(고양이), `ex:mina`(보호자), `ex:drKim`(수의사). 레슨마다 필요한 만큼만 확장한다. 다른 장면이 더 쉬우면 `쉬운 예시` 블록에서는 바꿔도 된다.
5. **교차 링크**: 관련 있는 곳에만. `algo.html#l9`(지식 표현), `python.html#l8`(SQL), `llm.html#l6`(RAG), `llm.html#l8`(에이전트), `llm.html#l9`(평가·안전), `mlops.html#l2`(데이터 거버넌스). hero 의 읽기 전/후 안내: 선행 `python.html`, 후속 `llm.html`.
6. Turtle·SPARQL 코드도 `<pre class="code"><code>` 에 넣고 `<` `>` `&` 를 이스케이프한다(IRI 의 `<…>` 를 특히 주의).
7. 함정(`.trap`)으로 꼭 넣을 쌍: 클래스 vs 개체 / subClassOf vs 부분-전체 / domain·range vs 제약 / OWA vs CWA / OWL vs SHACL / 온톨로지 vs 지식 그래프 / RDF 그래프 vs 속성 그래프.

## 금지 (SPEC 금지에 더해)
- `D:/0.study/ai/_src/ontology/` 안의 **자기 담당 파일**과 자기 lab 폴더 외에는 만들거나 고치지 않는다. 다른 에이전트가 같은 폴더의 다른 파일을 동시에 쓰고 있다.
- `D:/0.study/ontology/` 는 읽기·파이썬 실행만. 그 안에 파일을 만들지 않는다. pip/uv 설치 금지.
- 삭제 명령 금지.

## 빌드와 보고
담당 파일을 다 쓴 뒤 `python D:/0.study/ai/_src/build.py ontology` 를 실행한다.
다른 에이전트 담당 레슨이 아직 없어서 나오는 WARN(깨진 앵커, 목차 누락 등)은 무시하고, **자기 담당 레슨 id 의 WARN 만** 모두 고친다.
보고(8줄 이내): 담당 파일별 크기, 자기 레슨 WARN 남은 수, 실습 코드 실행 확인 여부(레슨별), `확인 필요`로 남긴 항목, 검색으로 씨앗과 다르게 확인된 사실, 명세에서 벗어난 점.
