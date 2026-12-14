WEATHER = {"서울": "맑음 18도", "부산": "흐림 20도"}

def get_weather(city):
    return WEATHER.get(city, "자료 없음")

def fake_model(messages):
    last = messages[-1]
    if isinstance(last["content"], str):
        return {"stop": "tool_use", "content": [  # 한 번에 2개
            {"type": "tool_use", "id": "t1",
             "name": "get_weather", "input": {"city": "서울"}},
            {"type": "tool_use", "id": "t2",
             "name": "get_weather", "input": {"city": "부산"}}]}
    got = {r["tool_use_id"]: r["content"]
           for r in last["content"]}
    text = f"서울 {got['t1']}, 부산 {got['t2']}"
    return {"stop": "end_turn",
            "content": [{"type": "text", "text": text}]}

messages = [{"role": "user",
             "content": "서울과 부산 날씨?"}]
reply = fake_model(messages)
messages.append({"role": "assistant",
                 "content": reply["content"]})
calls = reply["content"]
print("요청 수:", len(calls))
results = [{"type": "tool_result", "tool_use_id": b["id"],
            "content": get_weather(**b["input"])}
           for b in reversed(calls)]  # 일부러 거꾸로 회신
print("회신 순서:", [r["tool_use_id"] for r in results])
messages.append({"role": "user", "content": results})
final = fake_model(messages)
print("최종 답:", final["content"][0]["text"])