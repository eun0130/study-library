def route(text, secret=False):
    if secret:
        return "로컬 오픈 모델(강제)"
    rules = [
        ("영상", "Gemini"), ("유튜브", "Gemini"),
        ("속보", "Grok + 공식 출처"),
        ("여론", "Grok + 공식 출처"),
        ("출처", "Perplexity"), ("조사", "Perplexity"),
        ("구현", "Codex"), ("코드", "Claude Code"),
        ("설계", "Claude"), ("문서", "Claude"),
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