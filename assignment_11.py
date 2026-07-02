from input_helpers import safe_int_input_bounded, safe_int_list_input

n = safe_int_input_bounded(lower=6)

steps = safe_int_list_input(expected_len=n)

abnormal = []

for i in range(5, n):
    avg_prev_5 = sum(steps[i-5:i]) / 5
    if avg_prev_5 > 0 and steps[i] > 2 * avg_prev_5:
        abnormal.append(i)

if abnormal:
    for idx in abnormal:
        print(idx)
else:
    print('no abnormal')