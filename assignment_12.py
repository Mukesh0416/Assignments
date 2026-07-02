from shared_utils import read_int, count_frequency_violations, report_violations

n = read_int()

records = []
for i in range(n):
    user_id, hour = map(int, input().split())
    records.append((user_id, hour))

violator_keys = count_frequency_violations(records, key_fn=lambda r: r, threshold=3)
violators = {k[0] for k in violator_keys}

if violators:
    print(*sorted(violators))
else:
    print("NO violations")
