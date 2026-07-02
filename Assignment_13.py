def calculate_balance(transactions):
    """Calculate the final balance from a list of transactions."""
    return sum(transactions)


if __name__ == "__main__":
    n = int(input())
    balance = 0
    for i in range(n):
        balance += int(input())
    print(balance)
