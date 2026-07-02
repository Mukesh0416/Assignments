from shared_utils import read_int

n = read_int()

Response_time = [int(input()) for i in range(n)]

seen = set()

for i in Response_time:
    if i in seen:
        print(i)
        break
    seen.add(i)
else:
    print(-1)
