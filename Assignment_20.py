from shared_utils import read_int, read_int_list, max_consecutive_streak

n = read_int()
expenses = read_int_list()
Limit = read_int()

result = max_consecutive_streak(expenses, condition=lambda e: e < Limit)

print(result)
