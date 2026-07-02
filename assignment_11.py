def detect_abnormal_steps(steps):
    """Return indices where step count exceeds 2x the average of previous 5."""
    abnormal = []
    for i in range(5, len(steps)):
        avg_prev_5 = sum(steps[i - 5:i]) / 5
        if steps[i] > 2 * avg_prev_5:
            abnormal.append(i)
    return abnormal


if __name__ == "__main__":
    n = int(input())
    steps = list(map(int, input().split()))
    abnormal = detect_abnormal_steps(steps)
    if abnormal:
        for idx in abnormal:
            print(idx)
    else:
        print('no abnormal')
