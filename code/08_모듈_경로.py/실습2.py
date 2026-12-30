# # 08_01 실습 3. os로 폴더 목록 살펴보기
# #
# # 1. os 모듈을 가져오세요.
# # 2. getcwd로 현재 작업 폴더의 경로를 출력하세요.
# # 3. listdir로 data 폴더의 항목 목록을 가져와 변수에 저장하세요.
# # 4. for문으로 모든 항목의 이름을 하나씩 출력하세요.
# #    이어서 이름이 .csv로 끝나는 항목만 다시 출력하세요.
# #
# # 예상 결과
# # 현재 작업 경로, data 폴더의 전체 목록, .csv 파일 목록 순으로 출력됩니다.

# import os

# # 현재 작업 폴더 경로 출력
# print(os.getcwd())

# # data 폴더의 항목 목록 가져오기
# files = os.listdir("data")

# # 전체 항목 출력
# for name in files:
#     print(name)

# # .csv로 끝나는 항목만 출력
# for name in files:
#     if name.endswith(".csv"):
#         print(name)


# # 08_01 실습 4. os로 파일 존재 확인하기
# #
# # 1. os 모듈을 가져오세요.
# # 2. os.path.join으로 폴더명 "data"와 파일명 "08_press.csv"를 연결하세요.
# # 3. os.path.exists로 해당 경로가 존재하는지 확인하고 결과를 출력하세요.
# # 4. if문으로 결과에 따라 "파일 있음" 또는 "파일 없음"을 출력하세요.
# #
# # 예상 결과
# # 파일이 있으면 첫 줄에 True, 둘째 줄에 "파일 있음"이 출력됩니다.
# # 파일이 없으면 첫 줄에 False, 둘째 줄에 "파일 없음"이 출력됩니다.

# print("========================")

# import os

# # 폴더명과 파일명 연결
# path = os.path.join("data", "08_press.csv")

# # 파일 경로 존재 여부 확인
# exists = os.path.exists(path)

# # 존재 여부 출력
# print(exists)

# # 조건에 따른 결과 출력
# if exists:
#     print("파일 있음")
# else:
#     print("파일 없음")


# # 08_01 실습 5. datetime으로 점검 기록 남기기
# #
# # 1. os와 datetime 모듈을 가져오세요.
# # 2. listdir로 data 폴더의 전체 항목 수를 구하세요.
# # 3. datetime.datetime.now()로 현재 시각을 구해 변수에 저장하세요.
# # 4. f-string으로 항목 수와 점검 시각을 한 줄에 출력하세요.
# #
# # 출력 형식
# # 항목 N개, 점검 시각 YYYY-MM-DD HH:MM:SS.ffffff


# print("========================")

# import os
# import datetime

# # data 폴더의 전체 항목 수 구하기
# files = os.listdir("data")
# count = len(files)

# # 현재 시각 구하기
# now = datetime.datetime.now()

# # 결과 출력
# print(f"항목 {count}개, 점검 시각 {now}")


# # 08_01 실습 6. 폴더에서 csv 파일만 골라내기
# #
# # 1. os 모듈을 가져오고 listdir로 data 폴더의 목록을 구하세요.
# # 2. 빈 리스트를 만들고 for문과 if문으로 .csv로 끝나는 이름만 모으세요.
# # 3. 모은 파일마다 os.path.join으로 폴더명과 파일명을 연결하세요.
# # 4. 첫 줄에 [CSV]를 출력하고, 다음 줄부터 각 경로 앞에 -를 붙여 출력하세요.
# #
# # 출력 예시
# # [CSV]
# #  - data/08_press.csv
# #  - data/09_ict_inspection.csv

# print("========================")

# import os

# # data 폴더의 전체 항목 목록 가져오기
# files = os.listdir("data")

# # CSV 파일 이름을 저장할 빈 리스트 생성
# csv_files = []

# # .csv로 끝나는 이름만 리스트에 추가
# for name in files:
#     if name.endswith(".csv"):
#         csv_files.append(name)

# # CSV 파일 경로 출력
# print("[CSV]")

# for name in csv_files:
#     path = os.path.join("data", name)
#     print(f" - {path}")


# 08_02 실습 1. open으로 파일 읽기
#
# 1. open으로 data/08_press.csv를 읽기 모드("r"), utf-8로 여세요.
# 2. read로 파일 전체를 읽어 출력한 뒤 close로 파일을 닫으세요.
# 3. 같은 파일을 다시 열어 readlines로 읽고 결과를 출력하세요.
# 4. 두 결과의 차이를 비교하고 close로 파일을 닫으세요.
#
# 예상 결과
# read는 파일 전체를 하나의 문자열로 반환합니다.
# readlines는 각 줄을 문자열로 담은 리스트를 반환합니다.

# print("========================")

# import os

# print(os.getcwd())
# print(os.listdir())
# print(os.path.exists("data"))
# print(os.path.exists("data/08_press.csv"))

# # read로 파일 전체 읽기
# file = open("data/08_press.csv", "r", encoding="utf-8")

# content = file.read()
# print(content)

# file.close()


# # readlines로 파일 읽기
# file = open("data/08_press.csv", "r", encoding="utf-8")

# lines = file.readlines()
# print(lines)

# file.close()

# 08_02 실습 2. with open으로 파일에 쓰기
#
# 1. with open으로 08_out.txt를 쓰기 모드("w"), utf-8로 여세요.
# 2. write로 "프레스 점검 시작"과 "이상 없음"을 차례로 쓰세요.
#    각 문장 끝에는 줄바꿈 기호(\n)를 넣으세요.
# 3. with 블록을 끝내 파일이 자동으로 닫히도록 하세요.
# 4. 파일을 읽기 모드("r")로 다시 열어 저장한 내용을 출력하세요.
#
# 예상 결과
# 프레스 점검 시작
# 이상 없음

# print("========================")


# # 파일에 내용 쓰기
# with open("08_out.txt", "w", encoding="utf-8") as file:
#     file.write("프레스 점검 시작\n")
#     file.write("이상 없음\n")

# # 파일을 다시 열어 저장된 내용 출력
# with open("08_out.txt", "r", encoding="utf-8") as file:
#     content = file.read()
#     print(content)


# # 08_02 실습 3. a 모드로 기록 이어붙이기
# #
# # 1. with open으로 08_log.txt를 추가 모드("a"), utf-8로 여세요.
# # 2. write로 "추가 기록"을 쓰고 줄바꿈 기호(\n)를 넣으세요.
# # 3. 읽기 모드("r")로 다시 열어 파일 전체를 출력하세요.
# # 4. 코드를 한 번 더 실행해 기존 내용이 남아 있는지 확인하세요.
# #    쓰기 모드("w")와 어떤 차이가 있는지 비교하세요.
# #
# # 예상 결과
# # 실행할 때마다 기존 내용 뒤에 "추가 기록"이 한 줄씩 쌓입니다.

# print("========================")

# # 추가 모드로 파일에 기록하기
# with open("08_log.txt", "a", encoding="utf-8") as file:
#     file.write("추가 기록\n")

# # 읽기 모드로 파일 전체 출력하기
# with open("08_log.txt", "r", encoding="utf-8") as file:
#     content = file.read()
#     print(content)


# 08_02 실습 4. csv.reader로 CSV 읽기
#
# 1. csv 모듈을 가져오세요.
# 2. with open으로 data/08_press.csv를 읽기 모드("r"), utf-8로 여세요.
# 3. csv.reader로 reader 객체를 만드세요.
# 4. for문으로 헤더부터 마지막 데이터 행까지 한 행씩 꺼내 출력하세요.
#
# 예상 결과
# 각 행이 리스트로 출력됩니다. 첫 줄은 다음과 같습니다.
# ['설비ID', '시각', '진동X', '진동Y', '전류', '상태']


# print("========================")

# import csv

# with open("data/08_press_20_261221_3.csv", "r", encoding="utf-8") as file:
#     reader = csv.reader(file)

#     for row in reader:
#         print(row)


# # 08_02 실습 5. csv.writer로 CSV 쓰기
# #
# # 1. csv 모듈을 가져오세요.
# # 2. with open으로 08_summary.csv를 쓰기 모드("w")로 여세요.
# #    encoding="utf-8", newline=""을 지정하세요.
# # 3. csv.writer로 writer 객체를 만드세요.
# # 4. writerow로 아래 헤더를 먼저 쓰고 데이터 두 행을 차례로 쓰세요.
# #
# # 예상 파일 내용
# # 설비ID,상태
# # PRESS-10,1
# # PRESS-11,1

# header = ["설비ID", "상태"]
# rows = [["PRESS-10", 1], ["PRESS-11", 1]]

# print("========================")

# import csv

# header = ["설비ID", "상태"]
# rows = [["PRESS-10", 1], ["PRESS-11", 1]]

# with open("08_summary.csv", "w", encoding="utf-8", newline="") as file:
#     writer = csv.writer(file)

#     writer.writerow(header)

#     for row in rows:
#         writer.writerow(row)


# # 08_02 실습 6. CSV 읽어 조건 저장하기
# #
# # 1. csv 모듈을 가져오고 data/08_press.csv를 utf-8로 여세요.
# # 2. csv.reader로 첫 행인 헤더를 읽어 따로 보관하세요.
# # 3. 나머지 행 중 여섯 번째 열인 상태가 문자열 "1"인 행만 리스트에 모으세요.
# # 4. csv.writer로 08_fail.csv에 헤더와 모은 행을 순서대로 쓰세요.
# #    원본의 여섯 열을 모두 유지하세요.
# #
# # 예상 결과
# # 08_fail.csv에 헤더와 PRESS-10, PRESS-11, PRESS-12의 데이터가
# # 한 행씩 저장되어 총 4행이 됩니다.


# print("========================")

# import csv

# fail_rows = []

# # CSV 파일 읽기 및 이상 데이터 추출
# with open("data/08_press_20_261221_3.csv", "r", encoding="utf-8") as file:
#     reader = csv.reader(file)
#     header = next(reader)

#     for row in reader:
#         if row[5] == "1":
#             fail_rows.append(row)

# # 추출한 데이터를 새로운 CSV 파일에 저장
# with open("08_fail.csv", "w", encoding="utf-8", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(header)

#     for row in fail_rows:
#         writer.writerow(row)


# 09_01 실습 1. 트레이스백으로 오류 원인 찾기
#
# 세 프로그램이 모두 중간에 멈춥니다. 각 파일을 따로 실행해 원인을 찾으세요.
#
# 1. 아래 세 코드 블록을 각각 temp.py, mean.py, sensor.py에 저장하세요.
#    줄 번호가 바뀌지 않도록 각 파일의 첫 줄부터 코드 세 줄만 붙여 넣으세요.
# 2. 파일을 하나씩 실행해 트레이스백에서 예외 이름과 발생 줄 번호를 찾으세요.
# 3. 오류가 발생한 줄의 코드를 확인하고 원인을 한 문장으로 설명하세요.
#
# 기록 양식
# 파일명    | 예외 이름 | 발생 줄 번호 | 원인
# temp.py   |          |              |
# mean.py   |          |              |
# sensor.py |          |              |

# text = "스물"
# temp = int(text)
# print(temp)

# total = 100
# count = 0
# print(total / count)

# print(sensor_id)
# sensor_id = "A2"
# print(sensor_id)


# 파일명    | 예외 이름         | 발생 줄 번호 | 원인
# temp.py   | ValueError        | 2번 줄       | 문자열 "스물"을 정수로 변환할 수 없음
# mean.py   | ZeroDivisionError | 3번 줄       | 숫자를 0으로 나눌 수 없음
# sensor.py | NameError         | 1번 줄       | 변수를 정의하기 전에 사용함


# 09_01 실습 2. 온도 입력 오류 처리하기
#
# 온도 기록기는 정수만 받습니다. 입력에 실패해도 마지막 안내가 나오게 하세요.
#
# 1. 실행할 때마다 "온도: "를 표시하고 값을 한 번만 입력받으세요.
# 2. 입력한 문자열을 int로 변환하고, 성공하면 "온도는" 뒤에 정수를 출력하세요.
# 3. 변환에 실패하면 try-except로 처리하고 "정수를 입력하세요"를 출력하세요.
# 4. 어느 경우든 마지막 줄에 "프로그램 계속"을 한 번만 출력하세요.
# 5. 25, 23.5, 덥다를 각각 입력해 결과를 확인하세요.
#
# 실행 예시 3회
# 온도: 25
# 온도는 25
# 프로그램 계속
#
# 온도: 23.5
# 정수를 입력하세요
# 프로그램 계속
#
# 온도: 덥다
# 정수를 입력하세요
# 프로그램 계속

# print("========================")

# text = input("온도: ")

# try:
#     temp = int(text)
#     print("온도는", temp)

# except ValueError:
#     print("정수를 입력하세요")

# print("프로그램 계속")


# # 09_01 실습 3. 측정값에 따라 다른 안내 출력하기
# #
# # 100을 측정값으로 나눌 때 발생하는 두 예외를 각각 처리하세요.
# #
# # 1. "측정값: "을 표시하고 값을 한 번 입력받으세요. 소수도 허용합니다.
# # 2. 0이 아닌 수를 입력하면 100을 그 수로 나눈 결과를 출력하세요.
# # 3. 숫자로 바꿀 수 없는 경우와 0으로 나누는 경우에 서로 다른 안내를 출력하세요.
# # 4. 성공 여부와 관계없이 마지막 줄에 "계산 종료"를 한 번만 출력하세요.
# # 5. 2.5, 결측, 0을 각각 입력해 결과와 마지막 줄을 확인하세요.
# #
# # 실행 예시 3회
# # 측정값: 2.5
# # 40.0
# # 계산 종료
# #
# # 측정값: 결측
# # 숫자가 아닙니다
# # 계산 종료
# #
# # 측정값: 0
# # 0으로 나눌 수 없습니다
# # 계산 종료

# print("========================")

# text = input("측정값: ")

# try:
#     value = float(text)
#     print(100 / value)

# except ValueError:
#     print("숫자가 아닙니다")

# except ZeroDivisionError:
#     print("0으로 나눌 수 없습니다")

# print("계산 종료")


# 09_02 실습 1. 오류가 나도 파일이 닫힐까?
#
# 검사 파일의 첫 줄을 읽다가 오류가 나면 파일이 닫히는지 확인합니다.
# 이 실습은 별도 파일에서 실행하세요.
#
# 1. data/09_ict_inspection.csv를 UTF-8로 열고 파일 객체를 f에 저장하세요.
# 2. 정수 하나를 입력받아 첫 줄에서 해당 인덱스의 글자를 출력하세요.
# 3. finally에서 파일을 닫고 f.closed를 출력해 닫혔는지 확인하세요.
# 4. 인덱스 0과 999를 각각 입력해 두 번 실행하세요.
# 5. IndexError는 처리하지 말고, 두 실행에서 파일이 닫혔는지 비교하세요.
#
# 확인할 결과
# 0을 입력하면 첫 글자 "검"과 "파일 닫힘: True"가 나옵니다.
# 999를 입력하면 "파일 닫힘: True"와 IndexError가 모두 보입니다.

print("========================")

f = open("data/09_ict_inspection_22_261222_5.csv", "r", encoding="utf-8")

try:
    line = f.readline()
    index = int(input("인덱스: "))
    print(line[index])

finally:
    f.close()
    print("파일 닫힘:", f.closed)


# 09_02 실습 2. 검사 파일의 측정값 합계 구하기
#
# 파일이 없거나 일부 측정값을 읽을 수 없는 날에도 합계를 표시합니다.
#
# 1. 파일명만 입력받아 data 폴더에서 해당 CSV를 읽으세요.
# 2. 첫 줄은 헤더입니다. 둘째 줄부터 세 번째 칸인 측정값을 합산하세요.
# 3. 측정값 칸이 없거나 실수로 바꿀 수 없으면 그 행만 빼세요. 음수는 포함하세요.
# 4. 파일이 없으면 "파일 없음"을 출력하고 합계는 0.00으로 표시하세요.
# 5. 아래 두 파일명으로 각각 실행하고 합계를 소수 둘째 자리까지 출력하세요.
#
# 실행 예시 2회
# 파일명: 09_ict_inspection_dirty.csv
# 합계: 27594.74
#
# 파일명: 09_없는파일.csv
# 파일 없음
# 합계: 0.00

print("========================")

import csv

filename = input("파일명: ")
total = 0

try:
    with open("data/" + filename, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)

        for row in reader:
            try:
                value = float(row[2])
                total += value

            except (ValueError, IndexError):
                continue

except FileNotFoundError:
    print("파일 없음")

print(f"합계: {total:.2f}")
