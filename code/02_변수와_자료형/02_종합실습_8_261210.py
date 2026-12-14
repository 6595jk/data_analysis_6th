# ? 1. 교통카드 잔액 갱신하기
# * 현재 잔액은 3,000원입니다.카드 번호와 충전할 금액을 input()으로 각각 입력받으세요.
# * 1. 잔액 변수에 충전 금액을 더하고, 카드 번호와 충전 직후 잔액을 출력하세요.
# * 2. 같은 잔액 변수에서 버스 요금 1,500원을 빼고, 결제 후 잔액을 출력하세요.

###출력 결과(예시)###
# 카드 번호: 0084
# 충전 후 잔액: 8000
# 사용 후 잔액: 6500

card_number = input("카드 번호를 입력하세요: ")
charge_amount = int(input("충전할 금액을 입력하세요: "))
balance = 3000  # 현재 잔액
balance += charge_amount  # 충전 후 잔액 계산
print(f"카드 번호: {card_number}")
print(f"충전 후 잔액: {balance}")

# ? 2. 두 영상의 재생 시간 합치기
# * 두 영상의 길이를 각각 초 단위의 정수로 입력받으세요.
# * 두 길이를 더한 뒤, 전체 재생 시간이 몇 분 몇 초인지 출력하세요.

###출력 결과(예시)###
# 영상 전체 길이: 2분 55초

runtime1 = int(input("첫 번째 영상의 길이를 초 단위로 입력하세요: "))
runtime2 = int(input("두 번째 영상의 길이를 초 단위로 입력하세요: "))
total_runtime = runtime1 + runtime2
minutes = total_runtime // 60  # 전체 재생 시간의 분 계산
seconds = total_runtime % 60  # 전체 재생 시간의 초 계산
print(f"영상 전체 길이: {minutes}분 {seconds}초")


# ? 3. 평균 점수와 수료 여부 구하기
# * 필기 점수와 실습 점수를 각각 입력받으세요.
# * 두 점수에는 소수점이 있을 수 있습니다.
# * 1. 두 점수의 평균을 구해 출력하세요.
# * 2. 평균이 80점 이상이고 실습 점수가 70점 이상이면 수료입니다.
# * 3. 수료 여부를 True 또는 False로 출력하세요.

###출력 결과(예시)###
# 필기 점수: 97.5
# 실습 점수: 62.5
# 점수 평균: 80
# 수료 여부: False

quiz_score = float(input("필기 점수를 입력하세요: "))
lab_score = float(input("실습 점수를 입력하세요: "))
average_score = (quiz_score + lab_score) / 2  # 평균 점수 계산
print(f"점수 평균: {average_score}")
completion_status = average_score >= 80 and lab_score >= 70  # 수료 여부
print(f"수료 여부: {completion_status}")
