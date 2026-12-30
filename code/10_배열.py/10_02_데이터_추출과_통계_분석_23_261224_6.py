import numpy as np

# numpy 인덱싱
# 1차원 인덱싱
temp = np.array([70, 72, 71, 95, 73, 68])
print(temp[0])
print(temp[-1])

# 1차원 슬라이싱
print(temp[1:4])
print(temp[0:5:2])

# 2차원 인덱싱
data = np.linspace(1, 20, 20).reshape(4, 5)
print(data[1, 2])
print(data[2])

# 2차원 슬라이싱
print(data[0:2, 2])
print(data[1, 2:])

# 배열 연산 (스칼라)
temp_1 = np.array([30, 42, 31])
temp_2 = np.array([41, 22, 54])
print(temp_1 + temp_2)
print(temp_1 - 30)

# 브로드캐스팅
table = np.array([[72, 2.3], [95, 6.8]])  # (2, 2)
base = np.array([70, 2.0])  # (1, 2)
print(table - base)

# 비교 연산 & 불리언 배열 & 불리언 인덱싱
vals = np.array([70, 95, 71, 88, 73])
bool_arr = vals > 85
print(vals[bool_arr])
print(np.where(bool_arr, 1, 0))

print("====")
print(vals > 70)
print(vals < 90)
print((vals > 70) & (vals < 90))
print(vals[(vals > 70) & (vals < 90)])

# 합계와 평균
s = np.array([70, 72, 71, 95, 73])
print(s.sum())
print(s.mean())  # 76.2
print(np.median(s))  # 72.0 극단값에 대해 robust하다
print(s.max(), s.min())  # 95 70 값이 분포하는 전체 범위를 파악할 수 있다.
print(round(s.var(), 2))
print(round(s.std(), 2))
print("=====")
stable = np.array([70, 71, 70, 72, 71]) + 4
unstable = np.array([60, 85, 65, 95, 70])
print(stable.mean(), unstable.mean())
print(round(stable.std(), 2), round(unstable.std(), 2))

# 넘파이 파일 가져오기
rpm = np.loadtxt(
    "data/10_mct_tool.csv",
    delimiter=",",
    skiprows=1,
    usecols=4,
)

print(rpm)
print("=====================")
