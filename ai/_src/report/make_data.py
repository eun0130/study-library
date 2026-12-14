# make_data.py : 가상 예시 "가온전자 펌웨어팀" 12주치 데이터
# 결과: jira_issues.csv, test_results.csv, splunk_errors.csv
# (현재 폴더에 저장. 데이터 보고서 실전 l2 의 1~5단계와 같은 코드)

# 1단계: 설정
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)       # 시드 고정
START = pd.Timestamp("2026-09-21")    # 1주차 월요일
WEEKS = 12
END = START + pd.Timedelta(days=7 * WEEKS - 1)
COMPS = ["BOOT", "FTL", "NAND", "HOST", "POWER"]
BASE = {"BOOT": 1.5, "FTL": 3.5, "NAND": 3,
        "HOST": 2.5, "POWER": 1}       # 주당 평소 결함 수
REOPEN = {"BOOT": .05, "FTL": .08, "NAND": .06,
          "HOST": .30, "POWER": .05}   # 재오픈 확률
PRI = ["Highest", "High", "Medium", "Low"]

def bug_rate(comp, w):                # w = 0~11
    if comp == "FTL" and w >= 9:      # 최근 3주 증가
        return BASE[comp] * (2.0 + 0.5 * (w - 9))
    return BASE[comp]

# 2단계: Jira 이슈 한 건을 만드는 함수
def one_issue(kind, comp, w):
    c = START + pd.Timedelta(
        days=int(7 * w + rng.integers(0, 5)))
    r = c + pd.Timedelta(
        days=int(rng.gamma(2.0, 4.0)) + 1)
    done = r <= END
    pri = rng.choice(PRI, p=[.08, .27, .45, .20])
    ro = int(kind == "Bug" and done
             and rng.random() < REOPEN[comp])
    st = "Closed" if done else rng.choice(
        ["Open", "In Progress"])
    return [kind, pri, comp, st, c.date(),
            r.date() if done else None, ro]

# 3단계: jira_issues.csv
rows = []
for w in range(WEEKS):
    for comp in COMPS:
        nb = rng.poisson(bug_rate(comp, w))
        nt = rng.poisson(0.8)
        for kind, n in (("Bug", nb), ("Task", nt)):
            rows += [one_issue(kind, comp, w)
                     for _ in range(n)]

cols = ["type", "priority", "component", "status",
        "created", "resolved", "reopened"]
jira = pd.DataFrame(rows, columns=cols)
jira = jira.sort_values("created", kind="stable")
jira = jira.reset_index(drop=True)
jira.insert(0, "key", [f"FW-{1001 + i}"
                       for i in range(len(jira))])
jira.to_csv("jira_issues.csv", index=False)

# 4단계: test_results.csv (주 단위, ISO 주)
tests = []
for w in range(WEEKS):
    iso = (START + pd.Timedelta(days=7 * w)).isocalendar()
    for comp in COMPS:
        run = int(rng.integers(180, 260))
        p = 0.03 * bug_rate(comp, w) / BASE[comp]
        tests.append([f"{iso.year}-W{iso.week:02d}", comp,
                      run, int(rng.binomial(run, p))])
pd.DataFrame(tests, columns=["week", "component",
             "tests_run", "tests_failed"]).to_csv(
    "test_results.csv", index=False)

# 5단계: splunk_errors.csv (일 단위)
errs = []
for d in range(7 * WEEKS):
    day = (START + pd.Timedelta(days=d)).date()
    for comp in COMPS:
        lam = BASE[comp] * 10
        if comp == "FTL" and d >= 7 * 8:  # 9주차부터
            lam *= 2.2
        errs.append([day, comp, int(rng.poisson(lam))])
pd.DataFrame(errs, columns=["_time", "component",
             "error_count"]).to_csv(
    "splunk_errors.csv", index=False)

print("jira_issues.csv", len(jira), "행")
print("test_results.csv", len(tests), "행")
print("splunk_errors.csv", len(errs), "행")
