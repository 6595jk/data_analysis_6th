# 10_02 실습 6. 센서별 평균과 표준편차 구하기
#
# 1. 각 행은 1회, 3회, 10회, 21회 측정 기록입니다. 열 순서는 회전수, 토크입니다.
# 2. 네 번의 측정에 대해 센서별 평균이 나오도록 계산 방향을 지정하세요.
# 3. 같은 방향으로 센서별 표준편차를 구하세요. NumPy 기본값(ddof=0)을 사용하세요.
# 4. 평균과 표준편차를 소수 첫째 자리까지 반올림해 한 줄씩 출력하세요.
# 5. 각 결과에 값이 두 개씩 나오는 이유를 설명하세요.
#
# 예상 결과
# [3315.    43.8]
# [1942.7   60. ]

import numpy as np

data = np.array(
    [
        [4603, 2],
        [4967, 21],
        [3632, 147],
        [58, 5],
    ]
)

# 이 아래에 풀이를 작성하세요.

data = np.array(
    [
        [4603, 2],
        [4967, 21],
        [3632, 147],
        [58, 5],
    ]
)

avg = data.mean(axis=0)
std = data.std(axis=0)

print(avg.round(1))
print(std.round(1))


# 10_02 실습 7. 파일에서 회전수를 불러와 통계 내기
#
# 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 회전수 열만 불러오세요.
# 2. 전체 회전수의 평균을 구하세요.
# 3. 표준편차를 구하세요. NumPy 기본값(ddof=0)을 사용하세요.
# 4. 최솟값과 최댓값을 구하세요.
# 5. 평균, 표준편차, 최솟값과 최댓값을 아래처럼 출력하세요.
#    다른 값에 비해 최솟값이 유난히 작은 이유를 생각해 보세요.
#
# 예상 결과
# 4212.6
# 1144.9
# 58.0 4987.0

file_path = "data/10_mct_tool.csv"

# 이 아래에 풀이를 작성하세요.

import numpy as np

file_path = "data/10_mct_tool.csv"

rpm = np.loadtxt(file_path, delimiter=",", skiprows=1, usecols=4)

avg = rpm.mean()
std = rpm.std()
min_rpm = rpm.min()
max_rpm = rpm.max()

print(round(avg, 1))
print(round(std, 1))
print(min_rpm, max_rpm)


# 10_02 실습 8. 걸러낸 값들만 모아 통계 내기
#
# 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 토크 열만 불러오세요.
# 2. 토크가 10을 초과하는 값만 골라내세요.
# 3. 선택한 값을 원래 순서대로 출력하세요.
# 4. 선택한 값의 개수와 평균을 한 줄에 출력하세요.
# 5. 전체 토크의 평균도 출력하고 선택한 값의 평균과 얼마나 차이 나는지 확인하세요.
#
# 예상 결과
# [ 21. 147. 146.  21.]
# 4 83.8
# 10.7
#
# 평균 차이는 반올림 전의 값으로 비교하고, 평균은 출력할 때 소수 첫째 자리까지 표시하세요.

file_path = "data/10_mct_tool.csv"

# 이 아래에 풀이를 작성하세요.

import numpy as np

file_path = "data/10_mct_tool.csv"

tq = np.loadtxt(file_path, delimiter=",", skiprows=1, usecols=5)

selected = tq[tq > 10]

count = selected.size
selected_avg = selected.mean()
total_avg = tq.mean()

print(selected)
print(count, round(selected_avg, 1))
print(round(total_avg, 1))


# 10_02 실습 9. 불러오기부터 통계까지 한 흐름으로
#
# 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 회전수와 토크 두 열을 함께 불러오세요.
# 2. 불러온 배열의 형태와 자료형을 한 줄에 출력하세요.
# 3. 회전수 열만 따로 꺼내세요.
# 4. 회전수가 2000 미만인 시점의 회전수만 골라내세요.
# 5. 선택한 시점의 개수와 평균 회전수를 한 줄에 출력하고, 다음 줄에 전체 평균을 출력하세요.
#    두 평균은 소수 첫째 자리까지 표시하세요.
#
# 예상 결과
# (40, 2) float64
# 4 933.0
# 4212.6

file_path = "data/10_mct_tool.csv"

# 이 아래에 풀이를 작성하세요.

import numpy as np

file_path = "data/10_mct_tool.csv"

data = np.loadtxt(file_path, delimiter=",", skiprows=1, usecols=(4, 5))

print(data.shape, data.dtype)

rpm = data[:, 0]

selected = rpm[rpm < 2000]

count = selected.size
selected_avg = selected.mean()
total_avg = rpm.mean()

print(count, round(selected_avg, 1))
print(round(total_avg, 1))


import numpy as np

file_path_a = "data/10_mct_A.csv"
file_path_b = "data/10_mct_B.csv"


data_a = np.loadtxt(file_path_a, delimiter=",", skiprows=1, usecols=(0, 3))
data_b = np.loadtxt(file_path_a, delimiter=",", skiprows=1, usecols=(0, 3))

time_a = data_a[:, 0]
rpm_a = data_a[:, 1]

time_b = data_b[:, 0]
rpm_b = data_b[:, 1]

mask_a = rpm_a <= 2000
mask_b = rpm_b <= 2000

print("회전수:", rpm_a[mask_a])
print("경과초:", time_a[mask_a])

print("회전수:", rpm_b[mask_b])
print("경과초:", time_b[mask_b])
