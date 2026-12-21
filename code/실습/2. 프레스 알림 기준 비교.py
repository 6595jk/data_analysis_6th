readings = [
    ("PRESS-01", -0.1764),
    ("PRESS-02", 0.1000),
    ("PRESS-03", 0.0103),
    ("PRESS-04", -0.0126),
    ("PRESS-05", 0.2451),
    ("PRESS-06", 0.2131),
    ("PRESS-07", -0.0220),
    ("PRESS-08", -0.0366),
    ("PRESS-09", 0.0883),
    ("PRESS-10", -0.5406),
    ("PRESS-11", -0.1504),
    ("PRESS-12", -0.0071),
]
current_limit = 0.20
new_limit = 0.15

# 실제 이상 설비 ID입니다. 나머지 설비는 정상입니다.
faults = {"PRESS-10", "PRESS-11", "PRESS-12"}

# 출력 예시
# 0.20 기준  점검 3대 / 발견 1대 / 놓친 설비 ['PRESS-11', 'PRESS-12']
# 0.15 기준  점검 5대 / 발견 2대 / 놓친 설비 ['PRESS-12']
# 추가 점검  이상 ['PRESS-11'] / 정상 ['PRESS-01']

# ── 06_02 풀이 ────────────────────────────────────────────
# 주어진 변수를 사용하세요. 각 목록 안에서 설비 ID의 순서는 자유입니다.

current_check = set()
new_check = set()

# 기존 기준과 새로운 기준의 점검 대상 구하기
for name, value in readings:
    if value > current_limit or value < -current_limit:
        current_check.add(name)

    if value > new_limit or value < -new_limit:
        new_check.add(name)

# 기존 기준에서 발견한 설비와 놓친 설비
current_found = current_check & faults
current_missed = faults - current_check

# 새로운 기준에서 발견한 설비와 놓친 설비
new_found = new_check & faults
new_missed = faults - new_check

# 추가 점검 대상 구하기
additional_check = new_check - current_check

# 추가 점검 대상 중 이상 설비와 정상 설비
additional_faults = additional_check & faults
additional_normal = additional_check - faults

# 결과 출력
print(
    f"{current_limit:.2f} 기준  점검 {len(current_check)}대 / 발견 {len(current_found)}대 / 놓친 설비 {sorted(current_missed)}"
)

print(
    f"{new_limit:.2f} 기준  점검 {len(new_check)}대 / 발견 {len(new_found)}대 / 놓친 설비 {sorted(new_missed)}"
)

print(f"추가 점검  이상 {sorted(additional_faults)} / 정상 {sorted(additional_normal)}")
