from input_helpers import safe_int_input_bounded, safe_int_input

n = safe_int_input_bounded()

Response_time = [safe_int_input() for i in range(n)]

seen = set()

for i in Response_time:
    if i in seen:
        print(i)
        break
    seen.add(i)
else:
    print(-1)