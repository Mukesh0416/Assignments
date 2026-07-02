from input_helpers import safe_int_input_bounded, safe_int_list_input

n = safe_int_input_bounded()

arr = safe_int_list_input(expected_len=n)

current_sum = max_sum = arr[0]

for i in range(1, n):
    current_sum = max(arr[i], current_sum + arr[i])
    max_sum = max(max_sum, current_sum)

print(max_sum)