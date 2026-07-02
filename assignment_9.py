def find_rate_violations(requests):
    """Return sorted user IDs that exceed 3 requests in the same minute."""
    request_count = {}
    violations = set()
    for user_id, minute in requests:
        key = (user_id, minute)
        request_count[key] = request_count.get(key, 0) + 1
        if request_count[key] > 3:
            violations.add(user_id)
    return sorted(violations)


if __name__ == "__main__":
    n = int(input())
    requests = []
    for i in range(n):
        user_id, minute = map(int, input().split())
        requests.append((user_id, minute))
    violations = find_rate_violations(requests)
    if violations:
        for user_id in violations:
            print(user_id)
    else:
        print('no violations')
