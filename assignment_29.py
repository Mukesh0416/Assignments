from shared_utils import read_int, read_int_list

n = read_int()
transactions = read_int_list()

balance = 0
valid = True

for i in transactions:
    balance += i
    if balance < 0:
        valid = False
        break

print("YES" if valid else "NO")
