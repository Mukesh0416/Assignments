try:
    n = int(input())
    if n <= 0:
        raise ValueError("Number of entries must be positive")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    Response_time = [int(input()) for i in range(n)]
except ValueError:
    print("Invalid input: expected an integer for each response time")
    exit(1)

seen = set()

for i in Response_time:
    if i in seen:
        print(i)
        break
    seen.add(i)
else:
    print(-1)
