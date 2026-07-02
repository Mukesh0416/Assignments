def format_percentages(percentages):
    """Return percentages as a space-separated string."""
    return " ".join(str(p) for p in percentages)


if __name__ == "__main__":
    n = int(input())
    percentages = list(map(int, input().split()))
    print(format_percentages(percentages))
