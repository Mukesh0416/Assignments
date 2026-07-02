try:
    n = int(input())  # enter the total number of students
    if n <= 0:
        raise ValueError("Number of students must be positive")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    marks = list(map(int, input().split()))  # enter the marks
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(marks) < n:
    print(f"Error: expected {n} marks but got {len(marks)}")
    exit(1)

avg = sum(marks) / n  # average of the marks
count = 0

for i in marks:
    if i > avg:
        count += 1

print(count)
