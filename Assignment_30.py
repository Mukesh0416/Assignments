def can_sort_with_one_swap(ranks):
    """Check if the list can be sorted by at most one swap."""
    sorted_rank = sorted(ranks)
    diff = [i for i in range(len(ranks)) if ranks[i] != sorted_rank[i]]
    return len(diff) == 0 or len(diff) == 2


if __name__ == "__main__":
    n = int(input())
    ranks = list(map(int, input().split()))
    print("yes" if can_sort_with_one_swap(ranks) else "no")
