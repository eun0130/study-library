POS = ["좋", "만족", "친절", "빠르"]
NEG = ["별로", "느리", "불친절", "아쉽"]

def keyword_label(text):
    p = sum(w in text for w in POS)
    n = sum(w in text for w in NEG)
    if p > n:
        return "긍정"
    if n > p:
        return "부정"
    return "중립"

answers = [
    "배송이 빠르고 포장도 좋아요",
    "상담원이 불친절했어요",
    "좋긴 한데 가격이 아쉽네요",
    "빠르지 않아서 실망했습니다",
    "그냥 그래요",
]
for a in answers:
    print(keyword_label(a), "|", a)