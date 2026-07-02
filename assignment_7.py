from input_helpers import safe_int_input_bounded, safe_split_input

n = safe_int_input_bounded()

suspicious = []

for i in range(n):
    user_id, distance, time = safe_split_input(expected_parts=3)

    if time == 0:
        raise SystemExit("Error: time cannot be zero (division by zero).")

    speed = distance / time

    if speed > 900:
        suspicious.append(user_id)

if suspicious:
    for user in suspicious:
        print(user)
else:
    print("no suspicious user")