from input_helpers import safe_int_input_bounded, safe_int_input

n = safe_int_input_bounded()

balance = 0

for i in range(n):
    balance += safe_int_input()
print(balance)
