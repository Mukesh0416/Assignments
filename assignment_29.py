from input_helpers import safe_int_input_bounded, safe_int_list_input

n = safe_int_input_bounded()
transactions = safe_int_list_input(expected_len=n)

balance = 0
valid = True

for i in transactions:
    balance += i
    if balance < 0:
        valid = False
        break

print('YES' if valid else 'NO')