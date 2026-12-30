# import pandas as pd
# from viewdt import viewdt

# file_path = "data/12_metro_compressor.csv"

# df = pd.read_csv(file_path)

# print(df.shape)

# viewdt(df.head()).show()


import pandas as pd
from viewdt import viewdt as vd

# file_path = "data/12_metro_compressor.csv"

# df = pd.read_csv(file_path, usecols=["측정시각", "오일온도", "모터전류"])

# print(df.shape)

# df20 = pd.read_csv(file_path, nrows=20)

# print(df20.shape)

# file_path_semi = "data/12_metro_compressor_semicolon.csv"

# df_semi = pd.read_csv(
#     file_path_semi, sep=";", usecols=["측정시각", "오일온도", "모터전류"], nrows=50
# )
# print(df_semi.shape)
# vd(df_semi.head(3)).show()
# vd(df_semi.tail(10)).show()

# file_path = "data/12_metro_compressor.csv"
# file_digi = "data/12_metro_digital.csv"

# df = pd.read_csv(file_path)
# df_digi = pd.read_csv(file_digi)

# # print(df.shape)
# # print(df.columns.tolist())
# # print(df.dtypes)
# # print(df.head())
# print(df.describe().round(2))

# cur = df["모터전류"].values
# state = df["가동상태"].values

# print("모터전류 평균:", round(df["모터전류"].mean(), 2))
# print("모터전류 중앙값:", round(df["모터전류"].median(), 2))

# print("가동 평균:", round(cur[state == "가동"].mean(), 2))
# print("정지 평균:", round(cur[state == "정지"].mean(), 2))


# file_path = "data/12_metro_compressor.csv"
# file_digi = "data/12_metro_digital.csv"

# df = pd.read_csv(file_path)
# df_digi = pd.read_csv(file_digi)

# print(df.info(), df_digi.info())
# print(df.describe(), df_digi.describe())

# a = df_digi["저압스위치"].values
# print(a.shape)

file_path = "data/12_metro_small.csv"

df = pd.read_csv(file_path)

print(df.head())
print(df.shape)
df.info()
print(df.describe())

# 탐색 리포트
print("=== 압축기 데이터 탐색 리포트 ===")
print("데이터: 압축기 센서 측정 및 가동상태 기록")
print(f"크기: {df.shape[0]}행 {df.shape[1]}열")
print(f"결측: {df.isna().sum().sum()}건")
print(
    f"모터전류 평균: {df['모터전류'].mean():.2f}, 중앙값: {df['모터전류'].median():.2f}"
)
print("추가 확인: 가동과 정지 상태를 구분하여 모터전류 비교")
