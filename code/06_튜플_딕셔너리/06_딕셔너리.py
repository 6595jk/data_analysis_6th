print("====== 실습 1 ======")

sensors = {"온도": 78, "진동": 0.5}

# 키로 값 꺼내기
print(sensors["온도"])

# 새로운 키 추가
sensors["압력"] = 95

# 기존 값 수정
sensors["온도"] = 80

print(sensors)

# 없는 키 안전하게 조회
print(sensors.get("유량", 0))

# 키 존재 확인
print("온도" in sensors)


print("====== 실습 2 ======")

sensors = {"온도": 78, "진동": 0.5}
new_data = {"온도": 80, "압력": 95}

# 데이터 갱신
sensors.update(new_data)

# 특정 키 삭제
del sensors["진동"]

print(sensors)
print(f"센서 수: {len(sensors)}")


print("====== 실습 3 ======")

sensors = {"온도": 78, "유량": 57, "압력": 95}

# 평균 구하기
avg = sum(sensors.values()) / len(sensors)

# 최댓값을 저장할 변수
max_value = 0
max_name = ""

# 최댓값 센서 찾기
for name, value in sensors.items():
    if value > max_value:
        max_value = value
        max_name = name

print(f"평균: {avg:.1f}")
print(f"최댓값 센서: {max_name} {max_value}")


print("====== 실습 4 ======")

names = ["온도", "진동", "압력"]
values = [78, 0.5, 95]

# 딕셔너리로 변환
sensors = dict(zip(names, values))

print(sensors)

# 이름과 값 출력
for name, value in sensors.items():
    print(f"{name}: {value}")


print("====== 실습 5 ======")

values = {"온도": 95, "진동": 0.5, "압력": 88}
limits = {"온도": 90, "진동": 1.0, "압력": 90}

warning = []

for name, value in values.items():
    if value > limits[name]:
        warning.append(name)

print(f"경고 센서: {warning}")


print("====== 실습 6 ======")

plant = {
    "1번모터": {"온도": 78, "상태": "정상"},
    "2번펌프": {"압력": 95, "상태": "경고"},
}

# 특정 설비의 측정값 출력
print(plant["2번펌프"]["압력"])

# 경고 상태인 설비 찾기
for name, info in plant.items():
    if info["상태"] == "경고":
        print(f"{name} 점검 필요")


print("====== 실습 7 ======")

rows = ["온도,78", "압력,95", "진동,0.5"]

sensors = {}

for row in rows:
    name, value = row.split(",")
    sensors[name] = float(value)

print(sensors)


print("====== 실습 8 ======")

values = {"온도": 98, "압력": 102, "유량": 93, "회전속도": 89}
limits = {"온도": 90, "압력": 100, "유량": 95, "회전속도": 90}

# 평균 구하기
avg = sum(values.values()) / len(values)

# 빈 셋 생성
danger = set()

# 임계값 초과 센서 찾기
for name, value in values.items():
    if value > limits[name]:
        danger.add(name)

print(f"평균: {avg:.1f}")
print(f"위험 센서: {sorted(danger)}")
