def detect_spikes(usage):
    """Return indices where usage exceeds 2x the average of the previous 3 values."""
    spikes = []
    for i in range(3, len(usage)):
        avg_prev_3 = (usage[i - 1] + usage[i - 2] + usage[i - 3]) / 3
        if usage[i] > 2 * avg_prev_3:
            spikes.append(i)
    return spikes


if __name__ == "__main__":
    n = int(input())
    usage = list(map(int, input().split()))
    spikes = detect_spikes(usage)
    if spikes:
        print(*spikes)
    else:
        print(" no spikes")
