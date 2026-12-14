# ? 1. 단어 바꾸기
print("====1번====")
info = "설비 정상 가동"
print(info.replace("정상", "점검"))

# ? 2. 공백 기준으로 나누기
print("====2번====")
code = "PUMP A 03"
print(code.split())

# ? 3. 쉼표 기준으로 나누기
print("====3번====")
text = "a,b,c,d"
print(text.split(","))

# ? 4. 나누는 횟수 제한하기
print("====4번====")
print(text.split(",", 1))

# ? 5. 리스트 합치기
print("====5번====")
my_list = ["2025", "01", "15"]
print("-".join(my_list))  # 2025-01-15

# ? 6. sep으로 이어 출력하기
print("====6번====")
print("2025", "1", "15")
print("2025", "1", "15", sep="-")
print("2025", "1", "15", sep=",")

# ? 7. 구분자 통째로 바꾸기
print("====7번====")
date = "2025/01/15"
print("-".join(date.split("/")))  # 2025-01-15

# ? 8. CSV 한 줄에서 값 꺼내 정리하기
print("====8번====")
csv = "1, NORMAL ,25.3"
split_csv = csv.split(",")  # ["1", " NORMAL ", "25.3"]
print(split_csv[1].strip().lower())  # normal
