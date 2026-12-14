SCHEMA = {"required": ["city"],
          "properties": {"city": {"type": "string"}}}

def check(args):
    for key in SCHEMA["required"]:
        if key not in args:
            return f"필수 인자 '{key}' 없음"
    for key in args:
        if key not in SCHEMA["properties"]:
            return f"모르는 인자 '{key}'"
    return None

attempts = [{"town": "서울"}, {"city": "서울"}]  # 모델 1차, 2차
for n, args in enumerate(attempts, 1):
    err = check(args)
    if err:
        print(n, "거절:", err, "-> is_error 결과로 회신")
    else:
        print(n, "통과: get_weather 실행")
        break