from input_helpers import safe_int_input_bounded, safe_int_list_input

n = safe_int_input_bounded(lower=4)

usage = safe_int_list_input(expected_len=n)

spikes = []

for i in range(3, n):
    avg_prev_3 = (usage[i-1] + usage[i-2] + usage[i-3]) / 3

    if avg_prev_3 > 0 and usage[i] > 2 * avg_prev_3:
        spikes.append(i)

if spikes:
    print(*spikes)
else:
    print(" no spikes")