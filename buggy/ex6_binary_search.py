"""
Exercise 6: binary_search

Given a sorted list `arr` and a `target` value, return the index of
`target` in `arr`, or -1 if it is not present.

Example:
    binary_search([1, 3, 5, 7, 9, 11], 7)  -> 3
    binary_search([1, 3, 5, 7, 9, 11], 1)  -> 0
    binary_search([1, 3, 5, 7, 9, 11], 12) -> -1

There is a bug in the implementation below that causes it to miss
some valid targets (or loop forever on others). Find it and fix it.
"""


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low < high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid
        else:
            high = mid
    return -1


if __name__ == "__main__":
    print(binary_search([1, 3, 5, 7, 9, 11], 7))   # should be 3
    print(binary_search([1, 3, 5, 7, 9, 11], 1))   # should be 0, likely hangs/misses
