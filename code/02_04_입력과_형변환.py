# 태어난 연도
year = int(input("태어난 해를 입력하세요: "))
age = 2026 - year + 1
print(f"당신의 나이는 {age}세입니다.")

# 거주 국가
country = input("국가를 입력하세요: ")
city = input("도시를 입력하세요: ")
print(f"당신은 {country}의 {city}에 거주하고 있습니다.")

# 두 수의 합, 차, 곱 구하기
num1 = int(input("첫 번째 숫자를 입력하세요: "))
num2 = int(input("두 번째 숫자를 입력하세요: "))

print(f"두 수의 합은 {num1 + num2}입니다.")
print(f"두 수의 차는 {num1 - num2}입니다.")
print(f"두 수의 곱은 {num1 * num2}입니다.")

# 온도 비교
temp1 = float(input("첫 번째 온도를 입력하세요: "))

print(temp1 > 80)  # 80보다 큰지 비교
