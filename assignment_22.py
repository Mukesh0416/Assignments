def longest_increasing_run(traffic):
    """Find the length of the longest strictly increasing contiguous run."""
    if not traffic:
        return 0
    max_len = 1
    current_len = 1
    for i in range(1, len(traffic)):
        if traffic[i] > traffic[i - 1]:
            current_len += 1
            max_len = max(max_len, current_len)
        else:
            current_len = 1
    return max_len


if __name__ == "__main__":
    n = int(input())
    traffic = list(map(int, input().split()))
    print(longest_increasing_run(traffic))
