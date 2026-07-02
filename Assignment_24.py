def min_consecutive_diff(arr):
    """Find the minimum absolute difference between consecutive sorted elements."""
    arr = sorted(arr)
    m = abs(arr[1] - arr[0])
    for i in range(len(arr) - 1):
        if arr[i + 1] - arr[i] < m:
            m = arr[i + 1] - arr[i]
    return m


if __name__ == "__main__":
    n = int(input())
    a = list(map(int, input().split()))
    print(min_consecutive_diff(a))
