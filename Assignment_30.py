from shared_utils import read_int, read_int_list

n = read_int()
ranks = read_int_list()

sorted_rank = sorted(ranks)

diff = []

for i in range(n):
    if ranks[i] != sorted_rank[i]:
        diff.append(i)

if len(diff) == 0 or len(diff) == 2:
    print("yes")
else:
    print("no")
