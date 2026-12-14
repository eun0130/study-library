log = [("월", 0.92, 0), ("화", 0.90, 1),
       ("수", 0.78, 0), ("목", 0.91, 3)]
for day, acc, blocked in log:
    alerts = []
    if acc < 0.85:
        alerts.append("정확도 하락")
    if blocked >= 2:
        alerts.append("차단 급증")
    print(day, acc, blocked, ", ".join(alerts) or "정상")