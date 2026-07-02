from shared_utils import read_int, count_frequency_violations, report_violations

n = read_int()

records = []
for i in range(n):
    user_id, minute = map(int, input().split())
    records.append((user_id, minute))

violator_keys = count_frequency_violations(records, key_fn=lambda r: r, threshold=3)
violations = {k[0] for k in violator_keys}

report_violations(violations, no_violation_msg="no violations", sort=True)
