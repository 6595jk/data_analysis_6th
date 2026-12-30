# 08_01 실습 1. import 세 방식으로 모듈 가져오기
#
# math 모듈의 sqrt(16)과 ceil(4.2)를 다음 세 방식으로 호출하세요.
#
# 1. import로 모듈 전체를 가져와 모듈명을 붙여 호출하세요.
# 2. from ... import로 두 함수만 가져와 모듈명 없이 호출하세요.
# 3. import ... as로 모듈에 별명을 붙이고 그 별명으로 호출하세요.
# 4. 각 방식의 결과를 한 줄씩 출력하고 세 결과가 같은지 확인하세요.
#
# 예상 결과
# 4.0 5
# 4.0 5
# 4.0 5


# 1. import로 모듈 전체 가져오기
import math

print(math.sqrt(16), math.ceil(4.2))


# 2. from ... import로 필요한 함수만 가져오기
from math import sqrt, ceil

print(sqrt(16), ceil(4.2))


# 3. import ... as로 모듈에 별명 붙이기
import math as m

print(m.sqrt(16), m.ceil(4.2))


print("===================")
import random
import math

value = random.randint(1, 100)

print(value)
print(math.sqrt(value))
