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


# def get_check_set(data, limit):
#     check_set = set()
#     for press, value in data:
#         if value > limit or value < -limit:
#             check_set.add(press)
#     return check_set


# def get_real_check(check_set, faults):
#     find = check_set & faults
#     miss = faults - check_set
#     return find, miss


# current_check = get_check_set(readings, current_limit)
# new_check = get_check_set(readings, new_limit)

# current_find, current_miss = get_real_check(current_check, faults)
# new_find, new_miss = get_real_check(new_check, faults)

# # 새 기준에서 추가된 점검 대상
# additional_check = new_check - current_check

# # 추가 점검 대상 중 이상 설비와 정상 설비
# additional_fault = additional_check & faults
# additional_normal = additional_check - faults

# output_log = f"""{current_limit:.2f} 기준  점검 {len(current_check)}대 / 발견 {len(current_find)}대 / 놓친 설비 {sorted(current_miss)}
# {new_limit:.2f} 기준  점검 {len(new_check)}대 / 발견 {len(new_find)}대 / 놓친 설비 {sorted(new_miss)}
# 추가 점검  이상 {additional_fault} / 정상 {additional_normal}
# """

# print(output_log)


def get_check_set(data, limit):
    check_set = set()
    for press, value in data:
        if value > limit or value < -limit:
            check_set.add(press)
    return check_set


def print_check_info(target_dict, limit, faults):
    check = target_dict[limit]  # 점검 대상
    find = check & faults  # 점검 대상 중 이상 설비 발견 (교집합)
    miss = faults - check  # 놓친 이상 설비 (차집합)
    print(
        f"{limit:.2f} 기준  점검 {len(check)}대 / 발견 {len(find)}대 / 놓친 설비 {sorted(miss)}"
    )


targets = {
    current_limit: get_check_set(readings, current_limit),
    new_limit: get_check_set(readings, new_limit),
}

print_check_info(targets, current_limit, faults)
print_check_info(targets, new_limit, faults)

# 3행 출력
add = targets[new_limit] - targets[current_limit]  # 기준을 0.20에서 0.15로 낮췄을 때
wrong = add & faults  # 추가된 점검 대상 ID 중 이상 (교집합)
normal = add - faults  # 추가된 점검 대상 ID 중 정상 (차집합)
print(f"추가 점검  이상 {sorted(wrong)} / 정상 {sorted(normal)}")
