import numpy as np

temp = np.array([70.1, np.nan, 71.2, np.nan])

# isnan() 결측값이 있는 위치를 True로 표시
print(np.isnan(temp))  # -> bool배열

# nanmean, nanstd
print(np.mean(temp), np.std(temp))  # 배열에 nan이 포함되어 있으면 nan 반환
print(np.nanmean(temp), np.nanstd(temp))  # nan이 있어도 무시하고 통계 계산 진행

# 백분위수(percentile)를 이용한 사분위수(quartile) 표현
vib = np.array([2.0, 2.2, 2.5, 2.8, 3.0, 6.5])
q1 = float(np.percentile(vib, 25))  # 1사분위수
q2 = round(float(np.percentile(vib, 50)), 2)  # 2사분위수 -> 중앙값
q3 = float(np.percentile(vib, 75))  # 3사분위수
print(q1, q2, q3)

iqr = q3 - q1  # * InterQuartile Range

# iqr을 이용해 이상치 "후보" 기준 설정하기
upper = q3 + (1.5 * iqr)
lower = q1 - (1.5 * iqr)
error_cand = vib[(vib > upper) | (vib < lower)]
print(error_cand)  # [6.5]

# z-score = (값 - 평균) / 표준편차
m = np.mean(vib)
s = np.std(vib)
z = (vib - m) / s
print(z)
print(vib[np.abs(z) > 2])  # 표준편차 2 범위 밖에 있는 값 [6.5]

# 시그마 규칙을 이용한 이상값 후보 선정
upper = m + 2 * s
lower = m - 2 * s

print(vib[(vib > upper) | (vib < lower)])  # 표준편차 2 범위 밖에 있는 값 [6.5]

# 상관계수 corrcoef
temp = np.array([70, 72, 74, 76, 78])
vib = np.array([2.0, 2.2, 2.5, 2.7, 3.0])

print(np.corrcoef(temp, vib))

data = np.array(
    [
        [70.0, 72.0, 74.0],
        [2.0, 2.2, 2.5],
    ]
)

print(np.round(np.mean(data, axis=1), 2))

vib = np.array([2.0, 2.1, 2.0, 5.0, 5.2, 5.1])
print(vib - np.mean(vib))
# [-1.56666667 -1.46666667 -1.56666667  1.43333333  1.63333333  1.53333333]
cs = np.cumsum(vib - np.mean(vib))
print(np.round(cs, 2))  # [-1.57 -3.03 -4.6  -3.17 -1.53  0.  ]

# z-score를 이용한 종합 이상 점수 구하기
data = np.genfromtxt(
    "data/11_hydraulic_cooler.csv", delimiter=",", skip_header=1, usecols=(1, 3, 4)
).T

m = np.nanmean(data, axis=1, keepdims=True)
s = np.nanstd(data, axis=1, keepdims=True)
z = np.abs((data - m) / s)
# print(z)

score = np.sum(z, axis=0)
# print(score)  # [[-1.57 -3.03 -4.6  -3.17 -1.53  0.  ]]

print(np.argmax(score))
print(score[49])
8.49
