# ? 1. 매개변수 1개 함수 만들기


def notify_start(sensor_name):
    print(f"{sensor_name} 점검 시작")


notify_start("압축기A")
notify_start("펌프1")


# ? 2. 다중 매개변수로 센서값 계산하기
def print_sensor_info(name, value):
    print(name, value, "도")


print_sensor_info("모터", 78)
print_sensor_info("펌프", 92)

# ? 3. 키워드 인자로 함수 호출하기
# 위에서 정의한 함수 재사용
print_sensor_info(name="모터", value=78)
print_sensor_info(name="펌프", value=92)

# ? 4. 반환값으로 간단 계산기 만들기


def calc_avg(num_list):
    list_len = len(num_list)
    if list_len != 0:
        return sum(num_list) / list_len
    else:
        print("비어있는 리스트입니다.")


list_avg = calc_avg([1, 45, 65, 1, 8, 43, 2])
print(list_avg)
print(list_avg + 5)

# ? 5. 센서 통계 함수 만들기


def sensor_stats(sensor_value_list):
    if not sensor_value_list:  # 리스트가 비어있는지 체크
        print("리스트가 비어있습니다.")
        return

    min_value = sensor_value_list[0]
    max_value = sensor_value_list[0]
    for i in sensor_value_list:
        if i < min_value:
            min_value = i

        if i > max_value:
            max_value = i

    return min_value, max_value, calc_avg(sensor_value_list)


min_v, max_v, avg_v = sensor_stats([])
print(min_v, max_v, avg_v)
