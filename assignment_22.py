from input_helpers import safe_int_input_bounded, safe_int_list_input

n = safe_int_input_bounded()

traffic = safe_int_list_input(expected_len=n)

max_len = 1
current_len = 1

for i in range(1, n):
    if traffic[i] > traffic[i-1]:
        current_len += 1
        max_len = max(max_len, current_len)
    else:
        current_len = 1

print(max_len)