import numpy as np
import pandas as pd

def make_defect_data(n=2000, seed=42):
    """가상 예시: 파일 단위 코드 지표와 결함 여부(1=결함)."""
    rng = np.random.default_rng(seed)
    loc = np.round(rng.lognormal(5.0, 0.8, n)).astype(int) + 10      # 코드 줄 수
    cc = np.round(loc / 25 + rng.poisson(2, n)).astype(int) + 1      # 순환 복잡도
    churn = rng.poisson(loc * 0.08)                                  # 최근 3개월 바뀐 줄 수
    devs = rng.integers(1, 9, n)                                     # 고친 개발자 수
    age = rng.integers(1, 61, n)                                     # 파일 나이(개월)
    past = rng.poisson(0.3 + churn / 150)                            # 과거 버그 수정 횟수
    z = (-3.6 + 0.05 * cc + 0.006 * churn + 0.22 * devs + 0.7 * past
         - 0.02 * age + 1.3 * ((churn > 30) & (devs >= 6))      # 많이 바뀌고 여럿이 고친 파일
         + rng.normal(0, 0.4, n))
    defect = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    return pd.DataFrame({"loc": loc, "cc": cc, "churn": churn, "devs": devs,
                         "age": age, "past_bugs": past, "defect": defect})

if __name__ == "__main__":
    df = make_defect_data()
    print(df.shape, round(df.defect.mean(), 3))
    print(df.describe().round(1).T[["mean", "min", "max"]])
