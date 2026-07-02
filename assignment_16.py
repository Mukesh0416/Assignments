from input_helpers import safe_int_input_bounded, safe_split_input

n = safe_int_input_bounded()

events = []

for i in range(n):
    entry, exit_time = safe_split_input(expected_parts=2)
    events.append((entry, 1))
    events.append((exit_time, -1))

events.sort(key=lambda x: (x[0], -x[1]))

current = 0
max_crowd = 0

for time, change in events:
    current += change
    max_crowd = max(max_crowd, current)

print(max_crowd)