from collections import defaultdict


def find_booking_violators(bookings):
    """Return sorted user IDs that book more than 3 times in the same hour."""
    booking_count = defaultdict(int)
    for user_id, hour in bookings:
        booking_count[(user_id, hour)] += 1
    violators = set()
    for (user_id, hour), count in booking_count.items():
        if count > 3:
            violators.add(user_id)
    return sorted(violators)


if __name__ == "__main__":
    n = int(input())
    bookings = []
    for i in range(n):
        user_id, hour = map(int, input().split())
        bookings.append((user_id, hour))
    violators = find_booking_violators(bookings)
    if violators:
        print(*violators)
    else:
        print('NO violations')
