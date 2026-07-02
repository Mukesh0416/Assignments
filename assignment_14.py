try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of elements must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    arr = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(arr) < n:
    print(f"Error: expected {n} values but got {len(arr)}")
    exit(1)

evens = [x for x in arr if x % 2 == 0]
odds = [x for x in arr if x % 2 != 0]

result = []

i = j = 0

# decides which group starts first
evens_turns = len(evens) >= len(odds)

while i < len(evens) or j < len(odds):
    if evens_turns and i < len(evens):
        result.append(evens[i])
        i += 1
        evens_turns = False
    elif not evens_turns and j < len(odds):
        result.append(odds[j])
        j += 1
        evens_turns = True
    else:
        break

# append remaining elements
result.extend(evens[i:])
result.extend(odds[j:])

print(*result)
