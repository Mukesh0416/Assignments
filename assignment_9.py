from input_helpers import safe_int_input_bounded, safe_split_input

n = safe_int_input_bounded()

request_count = {}

violations = set()

for i in range(n):
    user_id, minute = safe_split_input(expected_parts=2)
    key = (user_id, minute)
    request_count[key] = request_count.get(key, 0) + 1
    if request_count[key] > 3:
        violations.add(user_id)

if violations:
    for user_id in sorted(violations):
        print(user_id)
else:
    print('no violations')