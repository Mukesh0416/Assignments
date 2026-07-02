from input_helpers import safe_int_input_bounded, safe_int_list_input

n = safe_int_input_bounded()

ranks = safe_int_list_input(expected_len=n)

sorted_rank = sorted(ranks)

diff = []

for i in range(n):
    if ranks[i] != sorted_rank[i]:
        diff.append(i)

if len(diff) == 0 or len(diff) == 2:
    print("yes")
else:
    print("no")
