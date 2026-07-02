from shared_utils import read_int, read_int_list

n = read_int()
marks = read_int_list()

avg = sum(marks) / n
count = 0

for i in marks:
    if i > avg:
        count += 1
print(count)
