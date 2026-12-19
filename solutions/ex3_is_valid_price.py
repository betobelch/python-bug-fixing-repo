"""
Fixes:
1. `price == None` should be `price is None` (identity check is the
   Pythonic/safer way to test for None).
2. `type(price) == str` is a fragile way to check types; more
   importantly, once price is confirmed numeric-looking, if price is 0
   or negative the function fell through and returned None (falsy but
   not False) instead of explicitly returning False.
3. Add an explicit `return False` at the end so every code path
   returns a real boolean, and guard against non-numeric types (e.g.
   strings, bools that aren't intended, etc.) using isinstance.
"""


def is_valid_price(price):
    if price is None:
        return False
    if not isinstance(price, (int, float)) or isinstance(price, bool):
        return False
    if price > 0:
        return True
    return False


if __name__ == "__main__":
    print(is_valid_price(9.99))  # True
    print(is_valid_price(0))     # False
    print(is_valid_price(-5))    # False
    print(is_valid_price(None))  # False
    print(is_valid_price("10"))  # False
