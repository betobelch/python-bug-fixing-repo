"""
Exercise 5: word_count

This function should take a string of text and return a dictionary
mapping each lowercase word to the number of times it appears.
Punctuation should be ignored, and matching should be case-insensitive.

Example:
    word_count("The cat sat. The CAT ran!")
    -> {"the": 2, "cat": 2, "sat": 1, "ran": 1}

There is a bug in the implementation below. Find it and fix it.
"""

import string


def word_count(text):
    counts = {}
    words = text.split()
    for word in words:
        word = word.lower()
        counts[word] += 1
    return counts


if __name__ == "__main__":
    print(word_count("The cat sat. The CAT ran!"))
    # Expected: {'the': 2, 'cat': 2, 'sat': 1, 'ran': 1}
    # Actually raises a KeyError, and also doesn't strip punctuation
