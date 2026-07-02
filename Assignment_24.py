from shared_utils import read_int, read_int_list

n = read_int()
a = read_int_list()

a.sort()
m = abs(a[1] - a[0])

for i in range(n - 1):
    if a[i + 1] - a[i] < m:
        m = a[i + 1] - a[i]

print(m)
