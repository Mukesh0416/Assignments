from shared_utils import read_int

n = read_int()

balance = 0

for i in range(n):
    balance += int(input())
print(balance)
