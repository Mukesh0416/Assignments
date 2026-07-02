try:
    n = int(input())
    if n <= 0:
        raise ValueError("Number of entries must be positive")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    arr = [int(input()) for i in range(n)]
except ValueError:
    print("Invalid input: expected an integer for each entry")
    exit(1)

free_space = 0
max_count = 0

for num in arr:
    if num == 0:
        free_space += 1
        max_count = max(max_count, free_space)
    else:
        free_space = 0

print("output:", max_count)
