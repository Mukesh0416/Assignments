from input_helpers import safe_int_input_bounded, safe_int_list_input, safe_int_input

n = safe_int_input_bounded()

expenses = safe_int_list_input(expected_len=n)

Limit = safe_int_input()

max_streak = 0
current_streak = 0

for expense in expenses:
    if expense < Limit:
        current_streak += 1
        max_streak = max(max_streak, current_streak)
    else:
        current_streak = 0
print(max_streak)