tools = {
    "read_mail":  {"private": 1, "untrusted": 1, "send": 0},
    "web_fetch":  {"private": 0, "untrusted": 1, "send": 1},
    "notes_read": {"private": 1, "untrusted": 0, "send": 0},
}

def legs(names):
    return tuple(int(any(tools[n][k] for n in names))
                 for k in ("private", "untrusted", "send"))

for combo in (["notes_read"],
              ["read_mail", "notes_read"],
              ["read_mail", "web_fetch"]):
    p, u, s = legs(combo)
    tag = "위험: 세 다리" if p and u and s else "세 다리 아님"
    print(combo, (p, u, s), tag)