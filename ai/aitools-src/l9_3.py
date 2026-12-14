inbox = ["배송 언제 와요?", "환불해 주세요",
         "비밀번호 바꾸는 법"]

def fake_llm(msg):  # 실제 LLM 대신 쓰는 가짜 분류기
    if "환불" in msg:
        return "refund"
    if "배송" in msg:
        return "shipping"
    return "faq"

AUTO = {"shipping", "faq"}
for m in inbox:
    label = fake_llm(m)
    act = "답장 초안 자동" if label in AUTO else "사람 승인 대기"
    print(f"{label:8} -> {act}")