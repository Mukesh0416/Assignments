from shared_utils import read_int, read_int_list, max_consecutive_streak

n = read_int()
errors = read_int_list()
T = read_int()

result = max_consecutive_streak(errors, condition=lambda e: e > T)

print(result)
