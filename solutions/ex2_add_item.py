"""
Fix: mutable default arguments are created ONCE when the function is
defined, not on every call, so the same list gets reused and mutated
across calls. Use `None` as the sentinel default and create a fresh
list inside the function body when no basket is given.
"""


def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket


if __name__ == "__main__":
    print(add_item("apple"))   # ['apple']
    print(add_item("banana"))  # ['banana']
