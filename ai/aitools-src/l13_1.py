def route(text, secret=False):
    if secret:
        return "로컬 오픈 모델(강제)"
    rules = [
        ("영상", "영상을 받는 도구"),
        ("속보", "SNS 검색 도구 + 공식 출처"),
        ("여론", "SNS 검색 도구 + 공식 출처"),
        ("출처", "출처 다는 검색"), ("조사", "출처 다는 검색"),
        ("구현", "코딩 에이전트"), ("코드", "코딩 에이전트"),
        ("설계", "대화형 비서"), ("문서", "대화형 비서"),
    ]
    for kw, tool in rules:
        if kw in text:
            return tool
    return "사람이 정하기"

for t, s in [("유튜브 영상 요약", False),
             ("신제품 여론 파악", False),
             ("계약서 문서 요약", True),
             ("점심 메뉴 추천", False)]:
    print(t, "->", route(t, s))