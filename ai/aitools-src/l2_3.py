import json
answer = "서울은 맑고 18도입니다."
chunks = [answer[i:i + 4]
          for i in range(0, len(answer), 4)]
shown = ""
for c in chunks:
    msg = json.dumps({"delta": c}, ensure_ascii=False)
    print("data:", msg)
    shown += c
print("화면:", shown)
print("조각 수:", len(chunks))