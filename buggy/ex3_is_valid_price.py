"""
Exercise 3: is_valid_price

This function should return True if `price` is a positive number
(int or float) and False otherwise (including for None, strings,
negative numbers, or zero).

Example:
    is_valid_price(9.99)   -> True
    is_valid_price(0)      -> False
    is_valid_price(-5)     -> False
    is_valid_price(None)   -> False
    is_valid_price("10")   -> False

There is a bug in the implementation below. Find it and fix it.
"""


def is_valid_price(price):
    if price == None:
        return False
    if type(price) == str:
        return False
    if price > 0:
        return True


if __name__ == "__main__":
    print(is_valid_price(9.99))  # True
    print(is_valid_price(0))     # should be False, but raises/returns None
