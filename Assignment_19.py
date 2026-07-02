from shared_utils import read_int, report_violations

n = read_int()
delayed_del = []

for i in range(n):
    expected, actual = map(int, input().split())
    if actual - expected > 15:
        delayed_del.append(i)

report_violations(delayed_del, no_violation_msg="No Delay")
