"""
Fix: range(start, end) is exclusive of `end`, but the spec says the sum
should be inclusive of both endpoints. Use range(start, end + 1).
"""


def sum_range(start, end):
    total = 0
    for i in range(start, end + 1):
        total += i
    return total


if __name__ == "__main__":
    print(sum_range(1, 5))  # 15
