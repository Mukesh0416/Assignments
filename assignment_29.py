def is_valid_transaction_sequence(transactions):
    """Check if running balance never goes negative."""
    balance = 0
    for t in transactions:
        balance += t
        if balance < 0:
            return False
    return True


if __name__ == "__main__":
    n = int(input())
    transactions = list(map(int, input().split()))
    print('YES' if is_valid_transaction_sequence(transactions) else 'NO')
