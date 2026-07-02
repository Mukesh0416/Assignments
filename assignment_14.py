from shared_utils import read_int, read_int_list

n = read_int()
arr = read_int_list()

evens = [x for x in arr if x % 2 == 0]
odds = [x for x in arr if x % 2 != 0]

result = []

i = j = 0

evens_turns = len(evens) and j >= len(odds)

while i < len(evens) or j < len(odds):

    if evens_turns and i < len(evens):
        result.append(evens[i])
        i += 1

    elif not evens_turns and j < len(odds):
        result.append(odds[j])
        j += 1
    evens_turns = True

result.extend(evens[i:])
result.extend(odds[j:])

print(*result)
