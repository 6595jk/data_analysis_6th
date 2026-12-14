# ? 4. 센서 로그 리포트 만들기
# [센서 sensor_2] 상태 warning, 측정값 0.79
sensor_data = "  5 , sensor_2 , WARNING , 0.78912  "
data_list = sensor_data.strip().split(" , ")
print(data_list)
sensor_log = f"[센서 {data_list[1]}] 상태 {data_list[2].lower()}, 측정값 {float(data_list[3]):.2f}"
print(sensor_log)
