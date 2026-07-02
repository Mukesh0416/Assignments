from input_helpers import safe_int_input_bounded, safe_int_input

n = safe_int_input_bounded()

transaction_time = [safe_int_input() for i in range(n)]

count = 0

for num in range(1, n):
    if transaction_time[num] > 2 * transaction_time[num-1]:
        count += 1

print(count)