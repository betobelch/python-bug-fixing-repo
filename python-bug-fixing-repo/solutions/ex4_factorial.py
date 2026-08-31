"""
Fix: the base case only checked `n == 1`, so calling factorial(0) never
hits a base case and recurses forever (n, n-1, n-2, ... going negative)
until it blows the recursion limit. The base case must cover n == 0
(and n == 1, which is already correctly handled by 0's case since
1 * factorial(0) == 1).
"""


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    print(factorial(5))  # 120
    print(factorial(0))  # 1
