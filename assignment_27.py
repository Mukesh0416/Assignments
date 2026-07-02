from shared_utils import read_int_list

n, k, s = map(int, input().split())
arr = read_int_list()

window_sum = sum(arr[:k])

found = False
if window_sum > s:
    found = True
else:
    for i in range(k, n):
        window_sum = window_sum - arr[i - k] + arr[i]
        if window_sum > s:
            found = True
            break

print("YES" if found else "NO")
