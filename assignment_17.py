from input_helpers import safe_int_input_bounded, safe_int_list_input

n = safe_int_input_bounded()

distance = safe_int_list_input(expected_len=n)

print(sum(distance))