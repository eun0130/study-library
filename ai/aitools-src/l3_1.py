WEATHER = {"서울": "맑음 18도", "부산": "흐림 20도"}
TOOLS = [{"name": "get_weather",
          "description": "도시의 현재 날씨를 돌려준다",
          "input_schema": {
              "type": "object",
              "properties": {"city": {"type": "string"}},
              "required": ["city"]}}]

def get_weather(city):
    return WEATHER.get(city, "자료 없음")

def fake_model(messages, tools):
    last = messages[-1]
    if isinstance(last["content"], str):  # 첫 질문
        return {"stop": "tool_use", "content": [
            {"type": "tool_use", "id": "t1",
             "name": "get_weather",
             "input": {"city": "서울"}}]}
    res = last["content"][0]["content"]  # 도구 결과
    return {"stop": "end_turn", "content": [
        {"type": "text", "text": f"서울은 {res}입니다."}]}

messages = [{"role": "user", "content": "서울 날씨?"}]
for step in range(1, 5):            # 최대 4번
    reply = fake_model(messages, TOOLS)
    messages.append({"role": "assistant",
                     "content": reply["content"]})
    print(step, "모델 멈춤 이유:", reply["stop"])
    if reply["stop"] != "tool_use":
        print("최종 답:", reply["content"][0]["text"])
        break
    results = []
    for b in reply["content"]:
        out = get_weather(**b["input"])     # 앱이 실행
        print("  앱 실행:", b["name"], b["input"], "->", out)
        results.append({"type": "tool_result",
                        "tool_use_id": b["id"],
                        "content": out})
    messages.append({"role": "user", "content": results})
print("메시지 수:", len(messages))
print("역할 순서:", [m["role"][0] for m in messages])