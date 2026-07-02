from input_helpers import safe_int_input_bounded, safe_int_list_input, safe_int_input

n = safe_int_input_bounded()

errors = safe_int_list_input(expected_len=n)

T = safe_int_input()

max_streak = 0
current_streak = 0

for e in errors:
    if e > T:
        current_streak += 1
        max_streak = max(max_streak, current_streak)
print(max_streak)