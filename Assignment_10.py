from input_helpers import safe_int_input_bounded, safe_int_list_input

n = safe_int_input_bounded()

calls = safe_int_list_input(expected_len=n)

calls.sort()

waiting_time = 0
total_wait = 0

for duration in calls:
    total_wait += waiting_time
    waiting_time += duration

print(total_wait // n)
