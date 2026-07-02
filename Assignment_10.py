from shared_utils import read_int, read_int_list

n = read_int()
calls = read_int_list()

calls.sort()

waiting_time = 0
total_wait = 0

for duration in calls:
    total_wait += waiting_time
    waiting_time += duration

print(total_wait // n)
