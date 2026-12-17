# 실습 1
print("======== 실습 1 ========")

sensor = ("모터온도", 78)

print(sensor)
print(sensor[0])
print(sensor[1])

name, value = sensor

print(name, value)

# 실습 2
print("======== 실습 2 ========")

sensors = [("모터온도", 78), ("베어링진동", 85), ("회전속도", 98), ("펌프압력", 95)]

for name, value in sensors:
    print(name, value)

for name, value in sensors:
    if value > 90:
        print(name, "경고")

# 실습 3
print("======== 실습 3 ========")

sensors = [
    ("모터온도", 78, (3, 5)),
    ("베어링진동", 85, (7, 2)),
    ("회전속도", 98, (8, 4)),
    ("펌프압력", 95, (5, 6)),
]

for name, value, location in sensors:
    x, y = location
    print(name, x, y)

print("x가 5 이하인 센서")

for name, value, location in sensors:
    x, y = location
    if x <= 5:
        print(name)

# 실습4
print("======== 실습 4 ========")

logs = ["S01", "S02", "S01", "S03", "S02"]

unique = set(logs)

print(sorted(unique))
print(f"종류 수: {len(unique)}")

# 실습5
print("======== 실습 5 ========")

line_a = {"S01", "S02", "S03", "S05"}
line_b = {"S03", "S04", "S05"}

total = line_a.union(line_b)
common = line_a.intersection(line_b)
only_a = line_a.difference(line_b)
only_b = line_b.difference(line_a)

print(f"전체: {total}")
print(f"공통: {common}")
print(f"A만: {only_a}")
print(f"B만: {only_b}")

# 실습 6
print("======== 실습 6 ========")

yesterday = {"S01", "S02", "S03"}
today = {"S02", "S03", "S05"}

new = today.difference(yesterday)
continuous = today.intersection(yesterday)

print(f"신규 이상: {new}")
print(f"지속 이상: {continuous}")
