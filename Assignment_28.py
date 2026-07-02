from shared_utils import read_int, max_consecutive_streak

n = read_int()

arr = [int(input()) for i in range(n)]

max_count = max_consecutive_streak(arr, condition=lambda num: num == 0)

print("output :", max_count)
