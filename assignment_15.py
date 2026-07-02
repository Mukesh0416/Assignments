def calculate_total_fine(days_late_list, rate=2):
    """Calculate total fine: rate * days_late for each entry."""
    return sum(rate * days for days in days_late_list)


if __name__ == "__main__":
    n = int(input())
    days_late_list = [int(input()) for _ in range(n)]
    print("total_fine:", calculate_total_fine(days_late_list))
