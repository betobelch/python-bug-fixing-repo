"""
Exercise 2: add_item

This function should create a new list containing `item`, unless an
existing list is passed in via `basket`, in which case it appends to it.
Calling it with no `basket` argument should always start from an empty list.

Example:
    add_item("apple")            -> ["apple"]
    add_item("banana")           -> ["banana"]   (NOT ["apple", "banana"])
    add_item("kiwi", ["mango"])  -> ["mango", "kiwi"]

There is a classic Python bug in the implementation below. Find it and fix it.
"""


def add_item(item, basket=[]):
    basket.append(item)
    return basket


if __name__ == "__main__":
    print(add_item("apple"))   # should print ['apple']
    print(add_item("banana"))  # should print ['banana'], but doesn't
