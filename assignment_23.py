from shared_utils import read_int, read_int_list

n = read_int()
arr = read_int_list()

current_sum = max_sum = arr[0]

for i in range(1, n):
    current_sum = max(arr[i], current_sum + arr[i])
    max_sum = max(max_sum, current_sum)

print(max_sum)
