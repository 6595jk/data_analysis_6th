# # ? 1. range로 숫자 흐름 출력하기
# print("=====1번=====")
# iter_range = int(input("반복 횟수 입력:"))

# for i in range(1, iter_range + 1):
#     print(i)

# for i in range(2, iter_range + 1, 2):
#     print(i)

# for i in range(iter_range, 0, -1):
#     print(i)

# # ? 2. 반복으로 1부터 N까지 합계 구하기
# print("=====2번=====")
# total = 0
# for i in range(1, iter_range + 1):
#     total += i
# print("합:", total)

# # ? 3. 중첩 반복으로 구구단 출력하기
# print("=====3번=====")
# for dan in range(2, 10):
#     for i in range(1, 10):
#         print(f"{dan} x {i} = {dan*i}")
#     print("=" * 10)

# # ? 4. 기준을 초과하는 값 개수 세기
# print("=====4번=====")
# m_count = int(input("측정 횟수 입력: "))
# count = 0
# for i in range(m_count):
#     if i > 80:
#         count += 1
# print("초과 개수:", count)


# temps = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]

# total = 0
# high_total = 0
# high = []

# # 전체 평균 구하기
# for t in temps:
#     total += t

# avg = total / len(temps)

# # 30 초과 값만 새 리스트에 추가
# for t in temps:
#     if t > 30:
#         high.append(t)

# # 고온 평균 구하기
# for t in high:
#     high_total += t

# high_avg = high_total / len(high)

# print(f"전체 평균: {avg:.1f}")
# print(f"고온 개수: {len(high)}")
# print(f"고온 평균: {high_avg:.1f}")


# 값을 가공해 새 리스트 만들기

temp_c = [25, 26, 24, 28, 27]
temp_f = []

for t in temp_c:
    temp_f.append(float(f"{t * 1.8 + 32:.1f}"))

print(temp_f)
