servers = {
    "files": {"tools": ["read_file"]},
    "calendar": {"tools": ["list_events", "add_event"]},
}
# 서버 하나마다 클라이언트 하나(1:1)
clients = {name: srv for name, srv in servers.items()}
catalog = []
for cname, srv in clients.items():
    for t in srv["tools"]:
        catalog.append(f"{cname}.{t}")
print("모델이 보는 도구:", catalog)
call = "calendar.add_event"
cname, tool = call.split(".")
needs_ok = tool.startswith(("add", "delete"))
print("담당 클라이언트:", cname)
print("사용자 승인 필요:", needs_ok)