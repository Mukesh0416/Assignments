from input_helpers import safe_int_input_bounded, safe_int_input

n = safe_int_input_bounded()

total_fine = 0

for i in range(n):
    days_late = safe_int_input()
    total_fine += 2 * days_late

print("total_fine:", total_fine)