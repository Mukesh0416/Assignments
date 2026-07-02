def total_distance(distances):
    """Calculate the total distance."""
    return sum(distances)


if __name__ == "__main__":
    n = int(input())
    distance = list(map(int, input().split()))
    print(total_distance(distance))
