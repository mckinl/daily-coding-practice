"""Day 5: word frequency（词频统计）.

Count how often each word appears in a piece of text, using a plain
dictionary: split the text into words, normalise them (lowercase,
strip surrounding punctuation), then tally each word in a dict.
"""

import string


def word_frequency(text):
    """Return a dict mapping each word in `text` to its count.

    Words are compared case-insensitively, and surrounding punctuation
    (e.g. commas, periods) is stripped.
    """
    counts = {}
    for raw in text.split():
        word = raw.strip(string.punctuation).lower()
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(text, n=3):
    """Return the `n` most frequent words as (word, count) pairs.

    Ties are broken alphabetically so the result is deterministic.
    """
    counts = word_frequency(text)
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:n]


# --- 自测 ---
assert word_frequency("") == {}
assert word_frequency("hello") == {"hello": 1}
assert word_frequency("Hello hello HELLO") == {"hello": 3}
assert word_frequency("one, two. two; one! one?") == {"one": 3, "two": 2}
assert word_frequency("a a b") == {"a": 2, "b": 1}
assert top_words("cat dog cat bird dog cat", 2) == [("cat", 3), ("dog", 2)]
assert top_words("b a b a", 2) == [("a", 2), ("b", 2)]
assert top_words("", 3) == []


if __name__ == "__main__":
    sample = "The cat sat on the mat. The cat was happy, and the dog was happy too."
    print(word_frequency(sample))
    print(top_words(sample, 3))
