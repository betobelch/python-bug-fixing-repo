"""
Fixes:
1. The loop condition `low < high` should be `low <= high`, otherwise
   a search space of exactly one element (low == high) is skipped
   without ever being checked (e.g. searching for the last element).
2. On a "go right" step, `low = mid` should be `low = mid + 1`, and on
   a "go left" step, `high = mid` should be `high = mid - 1`. Without
   the +1/-1, `mid` can stay stuck at the same value forever, causing
   an infinite loop whenever the target isn't found immediately.
"""


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


if __name__ == "__main__":
    print(binary_search([1, 3, 5, 7, 9, 11], 7))   # 3
    print(binary_search([1, 3, 5, 7, 9, 11], 1))   # 0
    print(binary_search([1, 3, 5, 7, 9, 11], 11))  # 5
    print(binary_search([1, 3, 5, 7, 9, 11], 12))  # -1
