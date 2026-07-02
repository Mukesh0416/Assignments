from shared_utils import read_int, report_violations

n = read_int()

suspicious = []

for i in range(n):
    user_id, distance, time = map(int, input().split())
    speed = distance / time
    if speed > 900:
        suspicious.append(user_id)

report_violations(suspicious, no_violation_msg="no suspicious user")
