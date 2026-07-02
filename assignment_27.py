from input_helpers import safe_split_input, safe_int_list_input

n, k, s = safe_split_input(expected_parts=3)

if n < 1 or k < 1 or k > n:
    raise SystemExit("Error: invalid parameters (need 1 <= k <= n).")

arr = safe_int_list_input(expected_len=n)

window_sum = sum(arr[:k])

if window_sum > s:
    print("YES")
else:
    found = False
    for i in range(k, n):
        window_sum = window_sum - arr[i-k] + arr[i]
        if window_sum > s:
            print("YES")
            found = True
            break
    if not found:
        print("NO")
