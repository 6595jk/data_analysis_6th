# ? 1. 조건 하나로 나이 판정하기
print("=====1번=====")
age = int(input("나이를 입력해주세요:"))
if age >= 19:
    print("성인입니다")
else:
    print("미성년자입니다")

# ? 2. 설비 온도 상태 판정하기
print("=====2번=====")
temp = int(input("온도를 입력해주세요: "))

if temp > 80:
    print("위험")
elif temp > 60:
    print("주의")
else:
    print("정상")

# ? 3. 경계값 네 개로 판정 검증하기
print("=====3번=====")
"""
60 => 정상
61 => 주의
80 => 주의 -> 위험
81 => 위험
"""

# ? 4. 두 조건을 모두 만족하는지 검증하기
print("=====4번=====")
set_id = "admin"
set_password = "1234"
input_id = input("ID를 입력해주세요: ")
input_password = input("비밀번호를 입력해주세요: ")

if (input_id == set_id) and (input_password == set_password):
    print("로그인 성공")
else:
    print("로그인 실패")


# ? 5. 세 값으로 설비 종합 상태 판정하기
print("=====5번=====")
temp = float(input("온도: "))
vibe = float(input("진동: "))
current = float(input("전류: "))

if temp > 80 or vibe > 4.0:
    print("위험: 즉시 정지")
elif current > 60 and temp > 70:
    print("주의: 부하 점검")
elif vibe > 2.5:
    print("주의: 진동 관찰")
else:
    print("정상")


# ? 6. 등급 판정이 어긋나는 입력 찾기
print("=====6번=====")
# 이 설비의 기준은 90 이상 위험, 70 이상 주의, 나머지 정상이다.
# 코드가 정상이라면 89, 69에서 출력이 바뀌어야 함
# 아래 코드는 69에서만 출력이 바뀜
# (70보다 크거나 같으면 주의, 69이하의 값은 정상)
temp = int(input("온도: "))
if temp >= 90:
    print("위험")
elif temp >= 70:
    print("주의")
else:
    print("정상")

# ? 7. 설비 로그 한 줄 분류하기
print("=====7번=====")
"""
 st= warning  => 주의
ST=WARNING SIGNS => 미등록
ST=   => 미입력
XST=WARN => 형식오류
"""

input_log = input("로그 메세지: ").strip().upper()

if input_log.startswith("ST="):
    trimmed_log = input_log[3:].strip()
    if trimmed_log == "NORMAL":
        print("정상")
    elif trimmed_log == "WARN" or trimmed_log == "WARNING":
        print("주의")
    elif trimmed_log == "":
        print("미입력")
    else:
        print("미등록")
else:
    print("형식오류")
