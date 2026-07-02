def find_suspicious_users(records):
    """Return user IDs where distance/time speed exceeds 900."""
    suspicious = []
    for user_id, distance, time in records:
        speed = distance / time
        if speed > 900:
            suspicious.append(user_id)
    return suspicious


if __name__ == "__main__":
    n = int(input())
    records = []
    for i in range(n):
        user_id, distance, time = map(int, input().split())
        records.append((user_id, distance, time))
    suspicious = find_suspicious_users(records)
    if suspicious:
        for user in suspicious:
            print(user)
    else:
        print("no suspicious user")
