"""
Exercise 1: sum_range

This function should return the sum of all integers from `start` to `end`,
INCLUSIVE of both endpoints.

Example:
    sum_range(1, 5) -> 1 + 2 + 3 + 4 + 5 = 15

There is a bug in the implementation below. Find it and fix it.
"""


def sum_range(start, end):
    total = 0
    for i in range(start, end):
        total += i
    return total


if __name__ == "__main__":
    print(sum_range(1, 5))  # should print 15, currently prints 10
