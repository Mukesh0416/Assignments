from input_helpers import safe_int_input_bounded, safe_int_list_input

n = safe_int_input_bounded()  # enter the total number of student

marks = safe_int_list_input(expected_len=n)  # enter the marks

avg = sum(marks) / n  # Average of the marks
count = 0  # initiallizing the count as o

for i in marks:  # iterating over the marks
    if i > avg:  # giving condition :if the mark is greater than average marks
        count += 1  # if condition staifies : count = count+1
print(count)
