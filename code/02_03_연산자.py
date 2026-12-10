a, b = 17, 5

print(a + b)  # 22
print(a - b)  # 12
print(a * b)  # 85
print(a / b)  # 3.4
print(a // b)  # 3
print(a % b)  # 2
print(a**b)  # 1419857

english = 90
math = 80
korean = 100
total = english + math + korean
average = total / 3
print("평균:", average)

a = 10
b = 20
c = 30
area = a * b
volume = a * b * c
print("면적:", area)
print("부피:", volume)

temp = 25
temp2 = 10

print(temp == temp2)  # False
print(temp != temp2)  # True
print(temp > temp2)  # True
print(temp < temp2)  # False
print(temp >= temp2)  # True
print(temp <= temp2)  # False

print(True and True)  # True
print(True and False)  # False
print(85 > 80 and 85 < 100)  # True

print(True or True)  # True
print(True or False)  # True
print(False or False)  # False

print(not True)  # False
print(not False)  # True

temp = 85

if temp >= 60 and temp < 90:
    temp = True
    print("온도 정상")

else:
    temp = False
    print("온도 비정상")

Pressure = 5

if Pressure > 3 and Pressure < 7:
    Pressure = True
    print("압력 정상")
else:
    Pressure = False
    print("압력 비정상")

if temp == True and Pressure == True:
    print("설비 정상")

else:
    print("설비 비정상")


runtime_minutes = 500

runtime_hours = str(runtime_minutes // 60) + "시간" + str(runtime_minutes % 60) + "분"
print("runtime_hours:", runtime_hours)
