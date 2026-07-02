def count_time_spikes(transaction_times):
    """Count how many transactions take more than 2x the previous one."""
    count = 0
    for i in range(1, len(transaction_times)):
        if transaction_times[i] > 2 * transaction_times[i - 1]:
            count += 1
    return count


if __name__ == "__main__":
    n = int(input())
    transaction_time = [int(input()) for i in range(n)]
    print(count_time_spikes(transaction_time))
