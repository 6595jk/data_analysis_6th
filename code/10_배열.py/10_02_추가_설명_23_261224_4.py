import numpy as np

data = np.array([70, 72, 71, 95, 73])  # 70 71 72 73 95
print(data.mean())  # 76.2 제곱오차를 최소화하는 값
print(np.median(data))  # 72.0 절대오차를 최소화하는 값

대푯값 = 73
errors = data - 대푯값
print(errors)
print("절대오차:", np.abs(errors).sum())
31, 28, 27, 28, 31

print("제곱오차:", round((errors**2).sum(), 2))
498, 454, 446.8, 463, 519

####################################################################


def read_data(path):
    return np.loadtxt(path, delimiter=",", skiprows=1, dtype=str)


def get_col_stats(data, col_idx):
    selected_col = data[:, col_idx].astype(int)
    avg = selected_col.mean()
    median = np.median(selected_col)
    std = selected_col.std()
    return round(avg, 2), round(median, 2), round(std, 2)


def check_low_rpm(data):
    rpm = data[:, 3].astype(int)
    low_rpm = rpm < 2000
    return data[:, 0][low_rpm], rpm[low_rpm]


def get_rpm_variation(data):
    rpm = data[:, 3].astype(int)
    rpm_goal = data[:, 5].astype(int)
    return rpm_goal - rpm


def print_data_summary(data, name):
    avg, median, std = get_col_stats(data, 3)
    low_time, low_rpm = check_low_rpm(data)
    print(f"""{name}
평균: {avg}, 중앙값: {median}, 표준편차: {std}
저속 경과초: {low_time}
저속 회전수: {low_rpm}
회전수 2000 미만 데이터 개수: {low_rpm.size}
""")


mct_a = read_data("data/10_mct_A.csv")
mct_b = read_data("data/10_mct_B.csv")

print_data_summary(name="mct_a", data=mct_a)
print_data_summary(name="mct_b", data=mct_b)

a_variation = get_rpm_variation(mct_a)
b_variation = get_rpm_variation(mct_b)

print(
    round(a_variation.mean(), 2),
    round(np.median(a_variation), 2),
    round(a_variation.std(), 2),
)
print(
    round(b_variation.mean(), 2),
    round(np.median(b_variation), 2),
    round(b_variation.std(), 2),
)
