from input_helpers import safe_int_input_bounded, safe_split_input

n = safe_int_input_bounded()

tot_time = 0

for i in range(n):
    j_time, l_time = safe_split_input(expected_parts=2)
    tot_time += (l_time - j_time)

print(tot_time)