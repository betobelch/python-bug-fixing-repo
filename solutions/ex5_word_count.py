"""
Fixes:
1. `counts[word] += 1` raises KeyError the first time a word is seen,
   since the key doesn't exist yet. Use `counts.get(word, 0) + 1` or
   a `collections.Counter` / `dict.setdefault`.
2. The spec says punctuation should be ignored, but the original never
   stripped it (e.g. "sat." and "ran!" would keep their punctuation).
   Strip punctuation from each word before counting.
"""

import string


def word_count(text):
    counts = {}
    words = text.split()
    for word in words:
        word = word.lower().strip(string.punctuation)
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


if __name__ == "__main__":
    print(word_count("The cat sat. The CAT ran!"))
    # {'the': 2, 'cat': 2, 'sat': 1, 'ran': 1}
