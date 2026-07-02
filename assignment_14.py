def separate_even_odd(arr):
    """Separate evens and odds, interleaving starting with whichever group exists."""
    evens = [x for x in arr if x % 2 == 0]
    odds = [x for x in arr if x % 2 != 0]

    result = []
    i = j = 0
    evens_turn = len(evens) > 0

    while i < len(evens) or j < len(odds):
        if evens_turn and i < len(evens):
            result.append(evens[i])
            i += 1
        elif not evens_turn and j < len(odds):
            result.append(odds[j])
            j += 1
        evens_turn = not evens_turn

    result.extend(evens[i:])
    result.extend(odds[j:])
    return result


if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(*separate_even_odd(arr))
