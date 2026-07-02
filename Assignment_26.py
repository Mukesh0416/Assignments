def first_duplicate(arr):
    """Return the first duplicate value in the list, or -1 if none."""
    seen = set()
    for val in arr:
        if val in seen:
            return val
        seen.add(val)
    return -1


if __name__ == "__main__":
    n = int(input())
    response_time = [int(input()) for i in range(n)]
    print(first_duplicate(response_time))
