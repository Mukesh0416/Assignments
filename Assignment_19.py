from input_helpers import safe_int_input_bounded, safe_split_input

n = safe_int_input_bounded()  # enter the number of deliveries
delayed_del = []  # create a empty list where delayed orders will be saved

for i in range(n):  # iterating through the range of delivery orders
    expected, actual = safe_split_input(expected_parts=2)  # providing two delivery duration
    if actual - expected > 15:  # providing condition: if the difference is greater than 15 minutes
        delayed_del.append(i)  # if the condition satisfies then update the empty list

if delayed_del:  # if the delayed order list has atleast one value than the condition is true else false
    for i in delayed_del:
        print(i)  # print the indices of delayed orders
else:
    print('No Delay')
