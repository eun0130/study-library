# 학습서 서재 (study library)

모바일 HTML 학습서 원본과 생성물. 퀘스트 모드(미션·별·오답노트·간격 복습·보스전·속성 과외) 포함.

- `ai/` AI 완전 정복 — 23권 247레슨 + 로드맵 (`_src/build.py <slug>`)
- `ai-master/` AI 활용 마스터 (`_src/build.sh`)
- `splunk/`, `ai-dlc/`, `ai-native-kpi/` 단독 학습서
- 웹으로 보기: https://eun0130.github.io/study-library/

조립 엔진은 study-artifact 스킬(별도 저장소 `study-artifact-skill`).
적대적 내용 리뷰 기록: `ai/_src/advreview/`. 설계: `ai/docs/`.

## GitHub Pages

`python ghpages.py` 가 main 에서 `gh-pages` 브랜치를 만든다. 아티팩트 링크(claude.ai)는 저장소 안 상대 경로로 바뀐다. 학습서를 고친 뒤 main push → `python ghpages.py`.
