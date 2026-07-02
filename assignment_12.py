from collections import defaultdict
from input_helpers import safe_int_input_bounded, safe_split_input

n = safe_int_input_bounded()

booking_count = defaultdict(int)

for i in range(n):
    user_id, hour = safe_split_input(expected_parts=2)
    booking_count[(user_id, hour)] += 1

violators = set()
for (user_id, hour), count in booking_count.items():
    if count > 3:
        violators.add(user_id)

if violators:
    print(*sorted(violators))
else:
    print('NO violations')