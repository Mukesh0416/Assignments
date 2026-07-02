try:
    n = int(input())
    if n < 2:
        raise ValueError("Need at least 2 transaction times")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    transaction_time = [int(input()) for i in range(n)]
except ValueError:
    print("Invalid input: expected an integer for each transaction time")
    exit(1)

count = 0

for num in range(1, n):
    if transaction_time[num - 1] == 0:
        continue  # skip comparison when previous time is zero to avoid misleading results
    if transaction_time[num] > 2 * transaction_time[num - 1]:
        count += 1

print(count)
