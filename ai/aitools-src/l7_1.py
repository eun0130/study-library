# 가상 저장소: 파일 이름 -> 내용
REPO = {
    "app/cart.py": "def total(items): return sum(i.price for i in items)",
    "app/coupon.py": "def apply_coupon(total, code): ...",
    "tests/test_cart.py": "from app.cart import total",
    "README.md": "장바구니 예제 프로젝트",
}

def search(query):
    words = query.lower().split()
    scored = []
    for path, body in REPO.items():
        text = (path + " " + body).lower()
        score = sum(text.count(w) for w in words)
        if score:
            scored.append((score, path))
    return sorted(scored, reverse=True)

print(search("total cart"))
print(search("쿠폰 할인"))