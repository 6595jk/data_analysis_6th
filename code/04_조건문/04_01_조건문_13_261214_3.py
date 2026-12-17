# 조건문
temp = 70
if temp > 80:
    print("온도 주의")
    print("점검")
elif temp > 70:
    print("약간 주의")
elif temp > 60:
    print("asdf")
elif temp < 20:
    print("저온 주의")
else:
    print("정상")
print("측정 종료")

# temp가 80일 때
#   들여쓰기 o
# => 측정 종료

#   들여쓰기 x
# => 점검
# => 측정 종료


# temp가 81일 때
#   들여쓰기 o
# => 온도주의
# => 점검
# => 측정 종료

#   들여쓰기 x
# => 온도주의
# => 점검
# => 측정 종료

# match-case문과 if문 비교
status = "WARNING"
match status:
    case "NORMAL":
        print("정상")
    case "WARN" | "WARNING":
        print("주의")
    case _:
        print("미등록")

if status == "NORMAL":
    print("정상")
elif status == "WARN" or status == "WARNING":
    print("주의")
else:
    print("미등록")

# 삼항연산자와 if문 비교
temp = 85

status = "위험" if temp > 80 else "정상"

if temp > 80:
    status = "위험"
else:
    status = "정상"
