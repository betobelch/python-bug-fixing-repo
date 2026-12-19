"""
Exercise 4: factorial

This function should return n! (n factorial) for any non-negative integer n.
By definition, 0! == 1.

Example:
    factorial(0) -> 1
    factorial(1) -> 1
    factorial(5) -> 120

There is a bug in the implementation below (infinite/incorrect recursion
for at least one input). Find it and fix it.
"""


def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    print(factorial(5))  # 120
    print(factorial(0))  # should be 1, currently causes infinite recursion
