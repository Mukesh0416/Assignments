def max_streak_under_limit(expenses, limit):
    """Find the longest consecutive streak of expenses below the limit."""
    max_streak = 0
    current_streak = 0
    for expense in expenses:
        if expense < limit:
            current_streak += 1
            max_streak = max(max_streak, current_streak)
        else:
            current_streak = 0
    return max_streak


if __name__ == "__main__":
    n = int(input())
    expenses = list(map(int, input().split()))
    limit = int(input())
    print(max_streak_under_limit(expenses, limit))
