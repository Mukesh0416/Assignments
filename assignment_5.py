from input_helpers import safe_int_input_bounded, safe_int_list_input

n = safe_int_input_bounded()

percentages = safe_int_list_input(expected_len=n)

for i in range(n):
    print(percentages[i], end=" ")