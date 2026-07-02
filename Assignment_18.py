def count_above_average(marks):
    """Count how many marks are above the average."""
    avg = sum(marks) / len(marks)
    return sum(1 for m in marks if m > avg)


if __name__ == "__main__":
    n = int(input())
    marks = list(map(int, input().split()))
    print(count_above_average(marks))
