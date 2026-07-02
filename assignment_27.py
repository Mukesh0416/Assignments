def has_window_exceeding_sum(arr, k, s):
    """Check if any window of size k has a sum exceeding s."""
    if k > len(arr):
        return False
    window_sum = sum(arr[:k])
    if window_sum > s:
        return True
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        if window_sum > s:
            return True
    return False


if __name__ == "__main__":
    n, k, s = map(int, input().split())
    arr = list(map(int, input().split()))
    print("YES" if has_window_exceeding_sum(arr, k, s) else "NO")
