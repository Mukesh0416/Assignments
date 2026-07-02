try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

total_fine = 0

for i in range(n):
    try:
        days_late = int(input())
        if days_late < 0:
            raise ValueError("Days late cannot be negative")
    except ValueError as e:
        print(f"Invalid input at entry {i+1}: {e}")
        exit(1)

    total_fine += 2 * days_late

print("total_fine:", total_fine)
