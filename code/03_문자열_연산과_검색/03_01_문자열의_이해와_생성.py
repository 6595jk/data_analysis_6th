# 삼중 따옴표

print("""가동점검표
1.온도 확인
2.압력 확인""")

# 설비 라벨

code = "PUMP_A"
status = "정상"
runtime = 1200
check = "2025-01-15"


print(code + "/" + status + "/" + check)

print(
    "설비:"
    + code
    + "\n상태:"
    + status
    + "\n가동시간:"
    + str(runtime)
    + "\n점검일:"
    + check
)
